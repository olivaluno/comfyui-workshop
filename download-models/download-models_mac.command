#!/bin/bash
# Finds a Python on this Mac and starts download_models.py.
cd "$(dirname "$0")" || exit 1
PY=""
for p in "$HOME"/ComfyUI-Installs/*/standalone-env/bin/python3 \
         "$HOME"/Documents/ComfyUI/.venv/bin/python3 \
         /opt/homebrew/bin/python3 /usr/local/bin/python3; do
  if [ -x "$p" ]; then PY="$p"; break; fi
done
# /usr/bin/python3 only works when Apple's command line tools are installed.
if [ -z "$PY" ] && xcode-select -p >/dev/null 2>&1; then PY=/usr/bin/python3; fi
if [ -z "$PY" ]; then
  echo "No Python found. Install ComfyUI Desktop and open it once, then try again."
  exit 1
fi
"$PY" download_models.py "$@"
