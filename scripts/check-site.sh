#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="${BASH_SOURCE[0]%/*}"
cd "$SCRIPT_DIR/.."

PYTHON_BIN=""
for candidate in python python3 py python.exe py.exe; do
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c "import mkdocs" >/dev/null 2>&1; then
    PYTHON_BIN="$candidate"
    break
  fi
done

if [ -z "$PYTHON_BIN" ]; then
  echo "No Python interpreter with MkDocs is available. Install MkDocs or activate the course environment." >&2
  exit 1
fi

export PYTHONDONTWRITEBYTECODE=1
"$PYTHON_BIN" -m mkdocs build --strict
"$PYTHON_BIN" -m pytest
