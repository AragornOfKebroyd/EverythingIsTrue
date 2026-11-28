#!/usr/bin/env bash
set -euo pipefail

BACKEND_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname -- "$BACKEND_DIR")"
VENV_PYTHON="$REPO_ROOT/.venv/bin/python"

if [[ ! -x "$VENV_PYTHON" ]]; then
  printf 'Virtual environment not found. Run ./backend/setup.sh first.\n' >&2
  exit 1
fi

exec "$VENV_PYTHON" -m uvicorn main:app --app-dir "$BACKEND_DIR" --reload --host 127.0.0.1 --port 8000
