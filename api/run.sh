#!/usr/bin/env bash
# Start the email-gate API in background on :9082.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"

if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install --quiet --upgrade pip wheel
  .venv/bin/pip install --quiet -r requirements.txt
fi

# Load .env if it exists (for RS_ADMIN_TOKEN)
if [ -f .env ]; then set -a; . ./.env; set +a; fi

# kill any existing instance
if [ -f logs/api.pid ] && kill -0 "$(cat logs/api.pid)" 2>/dev/null; then
  kill "$(cat logs/api.pid)" || true
  sleep 1
fi

nohup .venv/bin/uvicorn server:app --host 127.0.0.1 --port 9082 \
  > logs/api.log 2>&1 &
echo $! > logs/api.pid
echo "API PID $(cat logs/api.pid)"
sleep 2
curl -sI http://127.0.0.1:9082/api/health | head -3
