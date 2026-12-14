#!/usr/bin/env bash
set -e
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== 1/3 Khoi tao & Seed Backend (FastAPI) ==="
cd "$ROOT_DIR/backend"
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
.venv/bin/python -m pip install -r requirements.txt -q
.venv/bin/python -m app.seed

echo "=== 2/3 Cai dat Frontend (React + Vite) ==="
cd "$ROOT_DIR/frontend"
if [ ! -d "node_modules" ]; then
  npm install
fi

echo "=== 3/3 Khoi dong Backend (:8000) & Frontend (:5173) ==="
cd "$ROOT_DIR/backend"
.venv/bin/python -m uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

trap 'kill $BACKEND_PID 2>/dev/null || true' EXIT
cd "$ROOT_DIR/frontend"
npm run dev

