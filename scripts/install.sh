#!/usr/bin/env bash
# Install script for Unix-like shells. Run from project root.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

if ! command -v python3 >/dev/null 2>&1 && ! command -v python >/dev/null 2>&1; then
  echo "Python not found. Install Python 3.10+ and retry." >&2
  exit 1
fi
PY=python3
if ! command -v python3 >/dev/null 2>&1; then PY=python; fi

if [ -d .venv ]; then
  echo ".venv exists. Reuse or remove it to recreate."
else
  echo "Creating virtualenv .venv..."
  $PY -m venv .venv
fi

source .venv/bin/activate
python -m pip install --upgrade pip

if ! python -m pip install -r requirements.txt; then
  echo "Full install failed. Installing minimal dependencies..."
  python -m pip install flask requests pytest
  echo "If you need PySide6, install it manually: python -m pip install PySide6"
fi

python -m pytest -q || true

echo "Install script finished. Run 'source .venv/bin/activate' and 'python server.py' to start."
