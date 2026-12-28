#!/usr/bin/env sh
set -eu

python -c "from app.services.auth_service import validate_production_security; validate_production_security()"
alembic upgrade head
run_seed_on_boot="$(python -c "from app.security import is_env_truthy; print('true' if is_env_truthy('RUN_SEED_ON_BOOT', True) else 'false')")"
case "$run_seed_on_boot" in
    true) python -m app.seed ;;
    false) ;;
    *) echo "Unexpected RUN_SEED_ON_BOOT evaluation output." >&2; exit 1 ;;
esac

exec env SEED_ON_STARTUP=false uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}" --proxy-headers --forwarded-allow-ips="${FORWARDED_ALLOW_IPS:-127.0.0.1}"
