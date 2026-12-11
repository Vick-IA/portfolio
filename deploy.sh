#!/bin/sh
# Régénère le site statique (freeze.py) et le publie sur Cloudflare.
set -e
cd "$(dirname "$0")"
venv/bin/python freeze.py
WRANGLER_HIDE_BANNER=true CI=1 npx wrangler deploy < /dev/null
