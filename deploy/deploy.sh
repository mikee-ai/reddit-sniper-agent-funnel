#!/usr/bin/env bash
# Deploy redditsniper.mikee.ai to a VPS over ssh+rsync.
#
# Edit the two vars below for your host, then run:
#   ./deploy/deploy.sh
#
# What it does:
#   1. Rebuilds all pages, PDFs, example zip, agent zip into ./public/
#   2. rsyncs ./public/ to the remote path on the VPS
#   3. Reloads nginx
set -euo pipefail

REMOTE_USER="${REMOTE_USER:-mikee}"
REMOTE_HOST="${REMOTE_HOST:-mikee.ai}"
REMOTE_PATH="${REMOTE_PATH:-/var/www/redditsniper.mikee.ai}"

cd "$(dirname "$0")/.."

if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install --quiet --upgrade pip wheel
  .venv/bin/pip install --quiet markdown reportlab pyyaml jinja2
fi

echo "==> rebuilding site"
.venv/bin/python3 build/build.py
.venv/bin/python3 build/build_pdfs.py
.venv/bin/python3 build/build_example.py
.venv/bin/python3 build/build_extras.py
.venv/bin/python3 build/package_agent.py

echo "==> rsyncing to ${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_PATH}"
ssh "${REMOTE_USER}@${REMOTE_HOST}" "sudo mkdir -p ${REMOTE_PATH} && sudo chown ${REMOTE_USER}:${REMOTE_USER} ${REMOTE_PATH}"
rsync -avz --delete --human-readable \
  --exclude '.git/' \
  ./public/ "${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_PATH}/"

echo "==> reloading nginx"
ssh "${REMOTE_USER}@${REMOTE_HOST}" "sudo nginx -t && sudo systemctl reload nginx"

echo "==> done · https://redditsniper.mikee.ai"
