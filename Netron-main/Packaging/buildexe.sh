#!/usr/bin/env bash
# buildexe.sh — package Netron into a single self-contained executable.
#
#   ./Packaging/buildexe.sh              # -> dist/Netron  (dist/Netron.exe on Windows)
#   ./Packaging/buildexe.sh /path/python # use a specific interpreter
#
# Note: PyInstaller cannot cross-compile. On Linux this produces a Linux
# executable; a real Windows .exe must be built on Windows (or Wine).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# The app imports tkinter (Common/Gui/Gui.py), so PyInstaller must run on a
# Python whose tkinter actually loads. Pick the first one that does.
pick_python() {
  for candidate in "${1:-}" python3 /usr/bin/python3 \
      "$HOME"/.local/share/mise/installs/python/*/bin/python3; do
    [ -n "$candidate" ] && [ -x "$candidate" ] || continue
    if "$candidate" -c 'import tkinter' >/dev/null 2>&1; then
      printf '%s\n' "$candidate"
      return 0
    fi
  done
  return 1
}

PYTHON="$(pick_python "${1:-}")" || {
  echo "error: no Python with working tkinter found" >&2
  exit 1
}
echo "==> Using $PYTHON ($("$PYTHON" -V 2>&1))"

VENV=".venv-build"
[ -x "$VENV/bin/python" ] || "$PYTHON" -m venv "$VENV"
"$VENV/bin/python" -m pip install -q --upgrade pip pyinstaller

echo "==> Building executable"
"$VENV/bin/pyinstaller" --onefile --name Netron --clean --noconfirm Netron.py

if [ -f dist/Netron.exe ]; then
  echo "==> Done: $(pwd)/dist/Netron.exe"
else
  echo "==> Done: $(pwd)/dist/Netron (Linux executable)"
fi
