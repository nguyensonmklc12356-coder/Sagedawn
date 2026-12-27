#!/usr/bin/env sh
set -eu

python -c "from app.services.auth_service import validate_production_security; validate_production_security()"
alembic upgrade head
if python -c "import sys; from app.security import is_env_truthy; sys.exit(0 if is_env_truthy('RUN_SEED_ON_BOOT', True) else 1)"; then
    python -m app.seed
fi

exec env SEED_ON_STARTUP=false uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}" --proxy-headers --forwarded-allow-ips="${FORWARDED_ALLOW_IPS:-127.0.0.1}"
