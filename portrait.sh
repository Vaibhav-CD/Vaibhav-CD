#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "vaibz@github:~$ ./portrait.sh"
cat "${SCRIPT_DIR}/portrait.txt"
echo "vaibz@github:~$ whoami Vaibhav C D"
