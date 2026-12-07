from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance

IMAGE_PATH = Path(__file__).parent / "WhatsApp Image 2026-09-20 at 5.13.19 PM.jpeg"
OUTPUT_PATH = Path(__file__).parent / "portrait.txt"

ASCII_CHARS = "@#%s*+=-:. "
WIDTH = 84
ASPECT_RATIO = 0.495
CONTRAST_FACTOR = 1.28


def image_to_ascii(
    image_path: Path,
    width: int = WIDTH,
    aspect_ratio: float = ASPECT_RATIO,
    contrast_factor: float = CONTRAST_FACTOR,
) -> str:
    img = Image.open(image_path).convert("L")
    img = ImageEnhance.Contrast(img).enhance(contrast_factor)

    orig_w, orig_h = img.size
    target_h = max(1, int(round(width * (orig_h / orig_w) * aspect_ratio)))
    img = img.resize((width, target_h), Image.Resampling.LANCZOS)

    # Invert luminance so dark features map to dense characters and light background stays clean
    pixels = np.asarray(img, dtype=np.float32)
    inverted = 255.0 - pixels
    ramp = ASCII_CHARS[::-1]
    indices = np.clip(
        (inverted / 255.0) * (len(ramp) - 1), 0, len(ramp) - 1
    ).astype(np.int32)

    lines = ["".join(ramp[idx] for idx in row) for row in indices]
    return "\n".join(lines) + "\n"


def main() -> None:
    ascii_art = image_to_ascii(IMAGE_PATH)
    OUTPUT_PATH.write_text(ascii_art, encoding="utf-8", newline="\n")
    print(f"Saved ASCII portrait to {OUTPUT_PATH} ({WIDTH} cols)")


if __name__ == "__main__":
    main()
