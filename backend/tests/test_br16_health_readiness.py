"""BR-16 tests: liveness (/api/health) vs readiness (/api/health/ready) probes."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

SECRET_URL = "postgresql://admin:TopSecretPass123@db.internal:5432/prod"
FORBIDDEN_LEAK_TOKENS = (
    "TopSecretPass123",
    "db.internal",
    "postgresql://",
    "Traceback",
)


def _assert_no_secret_leak(resp, caplog_text: str) -> None:
    headers_blob = "\n".join(f"{k}: {v}" for k, v in resp.headers.items())
    for token in FORBIDDEN_LEAK_TOKENS:
        assert token not in resp.text, f"Leaked {token!r} in response body"
        assert token not in headers_blob, f"Leaked {token!r} in response headers"
        assert token not in caplog_text, f"Leaked {token!r} in logs"


def test_liveness_returns_200_no_store_and_zero_db_calls(client: TestClient, caplog):
    from app import main as app_main

    caplog.set_level(logging.DEBUG, logger="sagedawn.main")

    with patch.object(
        app_main.engine,
        "connect",
        side_effect=RuntimeError(SECRET_URL),
    ) as connect_mock:
        resp = client.get("/api/health")

    assert resp.status_code == 200
    assert resp.json() == {"status": "ok", "service": "sagedawn-backend"}
    assert resp.headers.get("cache-control") == "no-store"
    assert connect_mock.call_count == 0
    _assert_no_secret_leak(resp, caplog.text)


def test_readiness_returns_200_no_store_when_db_healthy(client: TestClient):
    resp = client.get("/api/health/ready")
    assert resp.status_code == 200
    assert resp.json() == {
        "status": "ok",
        "service": "sagedawn-backend",
        "database": "ok",
    }
    assert resp.headers.get("cache-control") == "no-store"


@pytest.mark.parametrize("failure_stage", ["connect", "execute"])
def test_readiness_returns_503_no_store_without_leaking_secrets(
    client: TestClient,
    caplog,
    failure_stage: str,
):
    from app import main as app_main

    caplog.set_level(logging.DEBUG, logger="sagedawn.main")

    if failure_stage == "connect":
        ctx = patch.object(app_main.engine, "connect", side_effect=RuntimeError(SECRET_URL))
    else:
        fake_conn = MagicMock()
        fake_conn.__enter__.return_value = fake_conn
        fake_conn.__exit__.return_value = False
        fake_conn.execute.side_effect = RuntimeError(SECRET_URL)
        ctx = patch.object(app_main.engine, "connect", return_value=fake_conn)

    with ctx:
        resp = client.get("/api/health/ready")

    assert resp.status_code == 503
    assert resp.json() == {
        "status": "unavailable",
        "service": "sagedawn-backend",
        "database": "error",
    }
    assert resp.headers.get("cache-control") == "no-store"
    _assert_no_secret_leak(resp, caplog.text)

    warn_records = [r for r in caplog.records if r.name == "sagedawn.main" and r.levelno == logging.WARNING]
    assert len(warn_records) == 1
    assert warn_records[0].getMessage() == "Readiness check failed: database unreachable (RuntimeError)"
    assert warn_records[0].exc_info is None


def test_security_headers_middleware_preserves_cache_control_no_store(client: TestClient):
    from app import main as app_main

    auth_headers = {
        "Authorization": "Bearer dummy-token",
        "X-Client-Session": "11111111-1111-4111-8111-111111111111",
        "Cookie": "sagedawn_refresh=dummy-refresh; sd_csrf=dummy-csrf",
    }

    for path in ("/api/health", "/api/health/ready"):
        resp = client.get(path, headers=auth_headers)
        assert resp.status_code == 200
        assert resp.headers.get("cache-control") == "no-store"
        assert resp.headers.get("x-content-type-options") == "nosniff"
        assert resp.headers.get("referrer-policy") == "strict-origin-when-cross-origin"
        assert resp.headers.get("x-frame-options") == "DENY"

    with patch.object(app_main.engine, "connect", side_effect=RuntimeError(SECRET_URL)):
        resp_503 = client.get("/api/health/ready", headers=auth_headers)
        assert resp_503.status_code == 503
        assert resp_503.headers.get("cache-control") == "no-store"
        assert resp_503.headers.get("x-content-type-options") == "nosniff"
        assert resp_503.headers.get("referrer-policy") == "strict-origin-when-cross-origin"
        assert resp_503.headers.get("x-frame-options") == "DENY"


def test_openapi_documents_liveness_and_readiness_probes():
    from app.main import app

    paths = app.openapi()["paths"]
    live_op = paths["/api/health"]["get"]
    ready_op = paths["/api/health/ready"]["get"]

    assert "liveness" in live_op["summary"].lower()
    assert "zero database" in live_op["description"].lower()
    assert "/api/health/ready" in live_op["description"]

    assert "readiness" in ready_op["summary"].lower()
    assert "select 1" in ready_op["description"].lower()
    assert "503" in ready_op["responses"]


def test_deploy_configs_use_readiness_probe_and_no_startup_deadlock(repo_root: Path):
    render_text = (repo_root / "render.yaml").read_text(encoding="utf-8")
    assert "/api/health" in render_text
    assert "/api/health/ready" in render_text
    try:
        import yaml  # type: ignore

        parsed_render = yaml.safe_load(render_text)
        assert parsed_render["services"][0]["healthCheckPath"] == "/api/health/ready"
    except ImportError:
        assert "healthCheckPath: /api/health/ready" in render_text

    railway_data = json.loads((repo_root / "railway.json").read_text(encoding="utf-8"))
    assert railway_data["deploy"]["healthcheckPath"] == "/api/health/ready"
    assert railway_data["deploy"]["healthcheckTimeout"] >= 10

    entrypoint_text = (repo_root / "backend" / "entrypoint.sh").read_text(encoding="utf-8")
    idx_validate = entrypoint_text.index("validate_production_security()")
    idx_migrate = entrypoint_text.index("alembic upgrade head")
    idx_seed = entrypoint_text.index("python -m app.seed")
    idx_uvicorn = entrypoint_text.index("exec env SEED_ON_STARTUP=false uvicorn")
    assert idx_validate < idx_migrate < idx_seed < idx_uvicorn
