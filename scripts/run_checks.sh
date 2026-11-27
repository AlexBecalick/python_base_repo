#!/usr/bin/env bash
# What CI runs. Use the active env (conda or .venv).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

ruff check .
ruff format --check .
mypy src/
pytest -q
