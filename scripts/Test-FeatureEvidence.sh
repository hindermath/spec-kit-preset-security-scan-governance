#!/usr/bin/env bash
set -euo pipefail
exec python3 -I "$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)/gate.py" "$@"
