#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed arc-raiders-hub
# xe9n-e7a0
