#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

python -m build --wheel core

mkdir -p web/static/wheels
rm -f web/static/wheels/*.whl
mv core/dist/*.whl web/static/wheels/
rm -rf core/dist

python core/scripts/gen_schema.py
(cd web && npm run gen:types)

