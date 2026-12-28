"""Regression tests for Backend Reliability Audit & Fix (BR-01 through BR-14)."""

from __future__ import annotations

import hashlib
import importlib.util
import logging
import os
import sqlite3
import subprocess
import sys
import threading
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from app import security
from app.database import Base, normalize_database_url
from app.services import auth_service


def _run_py(backend_dir: Path, code: str, env: dict[str, str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(cwd or backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )


def _sqlite_table_names(db_path: Path) -> set[str]:
    if not db_path.exists():
        return set()
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        ).fetchall()
        return {r[0] for r in rows}
    finally:
        conn.close()


_TEST_PG_URL = "postgresql://testuser:testpass@localhost:5432/sagedawn_test"


def _base_env(backend_dir: Path, db_path: Path, **overrides: str | None) -> dict[str, str]:
    env = {
        **os.environ,
        "DATABASE_URL": f"sqlite:///{db_path.as_posix()}",
        "PYTHONPATH": str(backend_dir),
    }
    env.pop("ENVIRONMENT", None)
    for k, v in overrides.items():
        if v is None:
            env.pop(k, None)
        else:
            env[k] = v
    return env


def _create_empty_sqlite_session(db_path: Path):
    eng = create_engine(f"sqlite:///{db_path.as_posix()}", future=True)
    Base.metadata.create_all(bind=eng)
    return eng, sessionmaker(bind=eng, future=True)


# ---------------------------------------------------------------------------
# BR-01: Shared PROD_LIKE_ENVS parity across security, main, community_seed
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("app_env", "environment_var", "expected_prod"),
    [
        ("production", None, True),
        ("prod", None, True),
        ("staging", None, True),
        (None, "staging", True),
        (None, "prod", True),
        ("development", None, False),
        ("test", None, False),
        ("local", None, False),
    ],
)
def test_br01_prod_like_envs_shared_helper_and_hsts_parity(
    client: TestClient,
    monkeypatch,
    app_env: str | None,
    environment_var: str | None,
    expected_prod: bool,
):
    assert auth_service.PROD_LIKE_ENVS is security.PROD_LIKE_ENVS

    if app_env is None:
        monkeypatch.delenv("APP_ENV", raising=False)
    else:
        monkeypatch.setenv("APP_ENV", app_env)
    if environment_var is None:
        monkeypatch.delenv("ENVIRONMENT", raising=False)
    else:
        monkeypatch.setenv("ENVIRONMENT", environment_var)

    assert security.is_prod_like_env() is expected_prod

    resp = client.get("/api/health")
    assert resp.status_code == 200
    if expected_prod:
        assert resp.headers.get("strict-transport-security") == "max-age=31536000; includeSubDomains"
    else:
        assert "strict-transport-security" not in resp.headers


@pytest.mark.parametrize(
    ("app_env", "environment_var"),
    [("prod", None), ("staging", None), (None, "prod"), (None, "staging")],
)
def test_br01_staging_and_prod_skip_create_all_and_dev_starter_users(
    tmp_path: Path,
    backend_dir: Path,
    app_env: str | None,
    environment_var: str | None,
):
    # 1. Lifespan leaves AUTO_CREATE_TABLES defaulting to false in prod-like envs
    empty_db = tmp_path / "empty_prod_like.db"
    env = _base_env(
        backend_dir,
        empty_db,
        DATABASE_URL=_TEST_PG_URL,
        APP_ENV=app_env,
        ENVIRONMENT=environment_var,
        AUTO_CREATE_TABLES=None,
        SEED_ON_STARTUP=None,
        JWT_SECRET_KEY="x" * 40,
        COOKIE_SECURE="true",
        FRONTEND_URL="https://sagedawn-edu.vercel.app",
    )
    proc = _run_py(
        backend_dir,
        "from unittest.mock import MagicMock\n"
        "from fastapi.testclient import TestClient\n"
        "from app import main as app_main\n"
        "create_mock = MagicMock()\n"
        "seed_mock = MagicMock()\n"
        "app_main.Base.metadata.create_all = create_mock\n"
        "app_main.seed_database = seed_mock\n"
        "with TestClient(app_main.app) as c:\n"
        "    assert c.get('/api/health').status_code == 200\n"
        "assert create_mock.call_count == 0\n"
        "assert seed_mock.call_count == 0\n",
        env,
    )
    assert proc.returncode == 0, proc.stderr

    # 2. community_seed skips dev STARTER_USERS (initialize SQLite in dev, then toggle prod-like env)
    seed_db = tmp_path / "community_prod_like.db"
    env_seed = _base_env(backend_dir, seed_db, APP_ENV="development", ENVIRONMENT=None)
    target_env_key = "APP_ENV" if app_env is not None else "ENVIRONMENT"
    target_env_val = app_env if app_env is not None else environment_var
    proc_seed = _run_py(
        backend_dir,
        "import os\n"
        "from app.database import Base, SessionLocal, engine\n"
        "from app.seed import _seed_core_curriculum\n"
        "from app.community_seed import STARTER_USERS, seed_community\n"
        "from app.models import User\n"
        "Base.metadata.create_all(bind=engine)\n"
        "os.environ.pop('APP_ENV', None)\n"
        "os.environ.pop('ENVIRONMENT', None)\n"
        f"os.environ[{target_env_key!r}] = {target_env_val!r}\n"
        "with SessionLocal() as s:\n"
        "    _seed_core_curriculum(s, force=False)\n"
        "    seed_community(s, force=False)\n"
        "    ids = [u['id'] for u in STARTER_USERS]\n"
        "    assert s.query(User).filter(User.id.in_(ids)).count() == 0\n",
        env_seed,
    )
    assert proc_seed.returncode == 0, proc_seed.stderr


# ---------------------------------------------------------------------------
# BR-02 & BR-04: entrypoint.sh ordering, RUN_SEED_ON_BOOT, no double-seeding
# ---------------------------------------------------------------------------
def _install_uvicorn_stub(bin_dir: Path, log_file: Path) -> None:
    bin_dir.mkdir(parents=True, exist_ok=True)
    stub = bin_dir / "uvicorn"
    stub.write_text(
        "#!/usr/bin/env sh\n"
        f'printf "SEED_ON_STARTUP=%s ARGS=%s\\n" "${{SEED_ON_STARTUP:-<unset>}}" "$*" > "{log_file.as_posix()}"\n',
        encoding="utf-8",
    )
    stub.chmod(0o755)


def _install_entrypoint_stubs(bin_dir: Path, order_log: Path) -> None:
    bin_dir.mkdir(parents=True, exist_ok=True)
    alembic_stub = bin_dir / "alembic"
    alembic_stub.write_text(
        "#!/usr/bin/env sh\n"
        f'printf "ALEMBIC %s\\n" "$*" >> "{order_log.as_posix()}"\n'
        "exit 0\n",
        encoding="utf-8",
    )
    alembic_stub.chmod(0o755)

    python_stub = bin_dir / "python"
    python_stub.write_text(
        "#!/usr/bin/env sh\n"
        'case "$*" in\n'
        '    *"-m app.seed"*)\n'
        f'        printf "SEED %s\\n" "$*" >> "{order_log.as_posix()}"\n'
        "        exit 0\n"
        "        ;;\n"
        "esac\n"
        f'exec "{sys.executable}" "$@"\n',
        encoding="utf-8",
    )
    python_stub.chmod(0o755)

    uvicorn_stub = bin_dir / "uvicorn"
    uvicorn_stub.write_text(
        "#!/usr/bin/env sh\n"
        f'printf "UVICORN SEED_ON_STARTUP=%s ARGS=%s\\n" "${{SEED_ON_STARTUP:-<unset>}}" "$*" >> "{order_log.as_posix()}"\n',
        encoding="utf-8",
    )
    uvicorn_stub.chmod(0o755)


def test_br02_entrypoint_validates_before_migrating_or_seeding(tmp_path: Path, backend_dir: Path):
    bad_db = tmp_path / "should_not_exist.db"
    stub_dir = tmp_path / "stub_bin"
    order_log = tmp_path / "order.log"
    _install_entrypoint_stubs(stub_dir, order_log)

    bad_env = _base_env(
        backend_dir,
        bad_db,
        DATABASE_URL=_TEST_PG_URL,
        APP_ENV="production",
        AUTO_CREATE_TABLES="false",
        JWT_SECRET_KEY="dev-insecure-secret-change-in-production",
        COOKIE_SECURE="false",
        PATH=f"{stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc_bad = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=bad_env,
        capture_output=True,
        text=True,
    )
    assert proc_bad.returncode != 0
    assert "JWT_SECRET_KEY" in proc_bad.stderr
    assert not order_log.exists(), "alembic/seed/uvicorn must not run when validation fails"

    # Staging with valid JWT secret but COOKIE_SECURE=false must also abort before migration/uvicorn
    staging_bad_db = tmp_path / "staging_should_not_exist.db"
    staging_bad_env = _base_env(
        backend_dir,
        staging_bad_db,
        DATABASE_URL=_TEST_PG_URL,
        APP_ENV="staging",
        AUTO_CREATE_TABLES="false",
        JWT_SECRET_KEY="s" * 40,
        COOKIE_SECURE="false",
        FRONTEND_URL="https://sagedawn-edu.vercel.app",
        CORS_ORIGINS="https://sagedawn-edu.vercel.app",
        PATH=f"{stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc_staging_bad = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=staging_bad_env,
        capture_output=True,
        text=True,
    )
    assert proc_staging_bad.returncode != 0
    assert "COOKIE_SECURE" in proc_staging_bad.stderr
    assert not order_log.exists(), "alembic/seed/uvicorn must not run when staging COOKIE_SECURE=false"

    # Valid production env: validate -> migrate -> seed (once) -> exec env SEED_ON_STARTUP=false uvicorn
    prod_ok_env = _base_env(
        backend_dir,
        tmp_path / "unused_prod.db",
        DATABASE_URL=_TEST_PG_URL,
        APP_ENV="production",
        AUTO_CREATE_TABLES="false",
        JWT_SECRET_KEY="z" * 40,
        COOKIE_SECURE="true",
        FRONTEND_URL="https://sagedawn-edu.vercel.app",
        CORS_ORIGINS="https://sagedawn-edu.vercel.app",
        PATH=f"{stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc_prod_ok = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=prod_ok_env,
        capture_output=True,
        text=True,
    )
    assert proc_prod_ok.returncode == 0, proc_prod_ok.stderr
    steps = order_log.read_text(encoding="utf-8").splitlines()
    assert len(steps) == 3, steps
    assert steps[0] == "ALEMBIC upgrade head"
    assert steps[1] == "SEED -m app.seed"
    assert steps[2].startswith("UVICORN SEED_ON_STARTUP=false ")
    assert "--forwarded-allow-ips=127.0.0.1" in steps[2]

    # Real SQLite migrate + seed end-to-end under development env
    dev_stub_dir = tmp_path / "dev_stub_bin"
    stub_log = tmp_path / "uvicorn.log"
    _install_uvicorn_stub(dev_stub_dir, stub_log)
    ok_db = tmp_path / "valid_entrypoint.db"
    ok_env = _base_env(
        backend_dir,
        ok_db,
        APP_ENV="development",
        AUTO_CREATE_TABLES="false",
        PATH=f"{dev_stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc_ok = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=ok_env,
        capture_output=True,
        text=True,
    )
    assert proc_ok.returncode == 0, proc_ok.stderr
    assert "alembic_version" in _sqlite_table_names(ok_db)
    conn = sqlite3.connect(ok_db)
    try:
        assert conn.execute("SELECT COUNT(*) FROM subjects").fetchone()[0] == 3
    finally:
        conn.close()
    logged = stub_log.read_text(encoding="utf-8")
    assert "SEED_ON_STARTUP=false" in logged
    assert "--forwarded-allow-ips=127.0.0.1" in logged


def test_br04_run_seed_on_boot_false_and_seed_on_startup_false_and_showcase_flag(
    tmp_path: Path, backend_dir: Path
):
    # RUN_SEED_ON_BOOT=false runs migrations but skips seeding (real SQLite in development)
    skip_db = tmp_path / "skip_seed.db"
    stub_dir = tmp_path / "stub_bin"
    stub_log = tmp_path / "uvicorn.log"
    _install_uvicorn_stub(stub_dir, stub_log)

    env_skip = _base_env(
        backend_dir,
        skip_db,
        APP_ENV="development",
        AUTO_CREATE_TABLES="false",
        RUN_SEED_ON_BOOT="false",
        PATH=f"{stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=env_skip,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    assert "alembic_version" in _sqlite_table_names(skip_db)
    conn = sqlite3.connect(skip_db)
    try:
        assert conn.execute("SELECT COUNT(*) FROM subjects").fetchone()[0] == 0
    finally:
        conn.close()
    assert "SEED_ON_STARTUP=false" in stub_log.read_text(encoding="utf-8")

    # Lifespan respects SEED_ON_STARTUP=false even in development
    lifespan_db = tmp_path / "lifespan_no_seed.db"
    env_ls = _base_env(
        backend_dir,
        lifespan_db,
        APP_ENV="development",
        AUTO_CREATE_TABLES="true",
        SEED_ON_STARTUP="false",
    )
    proc_ls = _run_py(
        backend_dir,
        "from fastapi.testclient import TestClient\n"
        "from app.main import app\n"
        "from app.database import SessionLocal\n"
        "from app.models import Subject\n"
        "with TestClient(app) as c:\n"
        "    assert c.get('/api/health').status_code == 200\n"
        "with SessionLocal() as s:\n"
        "    assert s.query(Subject).count() == 0\n",
        env_ls,
    )
    assert proc_ls.returncode == 0, proc_ls.stderr

    # SEED_COMMUNITY_SHOWCASE=false skips starter community exams/resources/ratings/comments
    # (initialize SQLite in development, then toggle APP_ENV=production before seeding)
    sc_db = tmp_path / "no_showcase.db"
    env_sc = _base_env(
        backend_dir,
        sc_db,
        APP_ENV="development",
        SEED_COMMUNITY_SHOWCASE="false",
    )
    proc_sc = _run_py(
        backend_dir,
        "import os\n"
        "from app.database import Base, SessionLocal, engine\n"
        "from app.seed import seed_database\n"
        "from app.models import CommunityComment, CommunityRating, CommunityResource, Exam\n"
        "Base.metadata.create_all(bind=engine)\n"
        "os.environ['APP_ENV'] = 'production'\n"
        "with SessionLocal() as s:\n"
        "    seed_database(s, force=False)\n"
        "    assert s.query(Exam).filter(Exam.source_type == 'community').count() == 0\n"
        "    assert s.query(CommunityResource).count() == 0\n"
        "    assert s.query(CommunityRating).count() == 0\n"
        "    assert s.query(CommunityComment).count() == 0\n",
        env_sc,
    )
    assert proc_sc.returncode == 0, proc_sc.stderr


@pytest.mark.parametrize(
    ("flag_value", "expected_subjects"),
    [
        ("true", 3),
        ("TRUE", 3),
        (" true ", 3),
        ("1", 3),
        ("yes", 3),
        ("on", 3),
        ("", 3),
        ("   ", 3),
        ("false", 0),
        ("FALSE", 0),
        ("0", 0),
        ("no", 0),
        ("off", 0),
    ],
)
def test_br04_run_seed_on_boot_truthiness_parity(
    tmp_path: Path, backend_dir: Path, flag_value: str, expected_subjects: int
):
    db_file = tmp_path / "boot_flag.db"
    stub_dir = tmp_path / "stub_bin"
    order_log = tmp_path / "order.log"
    _install_entrypoint_stubs(stub_dir, order_log)

    env = _base_env(
        backend_dir,
        db_file,
        DATABASE_URL=_TEST_PG_URL,
        APP_ENV="production",
        AUTO_CREATE_TABLES="false",
        RUN_SEED_ON_BOOT=flag_value,
        JWT_SECRET_KEY="w" * 40,
        COOKIE_SECURE="true",
        FRONTEND_URL="https://sagedawn-edu.vercel.app",
        CORS_ORIGINS="https://sagedawn-edu.vercel.app",
        PATH=f"{stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    steps = order_log.read_text(encoding="utf-8").splitlines()
    assert steps[0] == "ALEMBIC upgrade head"
    if expected_subjects > 0:
        assert steps[1] == "SEED -m app.seed"
        assert steps[2].startswith("UVICORN SEED_ON_STARTUP=false ")
    else:
        assert len(steps) == 2, steps
        assert steps[1].startswith("UVICORN SEED_ON_STARTUP=false ")


@pytest.mark.parametrize(
    ("flag_value", "helper_body", "expected_rc", "expected_stderr"),
    [
        (
            None,
            'echo "ImportError: cannot import name is_env_truthy" >&2; exit 1',
            1,
            "ImportError",
        ),
        (
            "true",
            'echo "ImportError: cannot import name is_env_truthy" >&2; exit 1',
            1,
            "ImportError",
        ),
        (
            "true",
            'echo "SyntaxError: simulated syntax error" >&2; exit 2',
            2,
            "SyntaxError",
        ),
        (
            "true",
            'echo "maybe"; exit 0',
            1,
            "Unexpected RUN_SEED_ON_BOOT evaluation output.",
        ),
    ],
)
def test_br04_entrypoint_fails_closed_on_boot_flag_helper_error(
    tmp_path: Path,
    backend_dir: Path,
    flag_value: str | None,
    helper_body: str,
    expected_rc: int,
    expected_stderr: str,
):
    db_file = tmp_path / "boot_helper_fail.db"
    stub_dir = tmp_path / "stub_bin"
    uvicorn_log = tmp_path / "uvicorn.log"
    seed_log = tmp_path / "seed.log"
    alembic_log = tmp_path / "alembic.log"
    _install_uvicorn_stub(stub_dir, uvicorn_log)

    alembic_stub = stub_dir / "alembic"
    alembic_stub.write_text(
        f'#!/usr/bin/env sh\necho "ALEMBIC_RAN $*" > "{alembic_log.as_posix()}"\nexit 0\n',
        encoding="utf-8",
    )
    alembic_stub.chmod(0o755)

    python_stub = stub_dir / "python"
    python_stub.write_text(
        "#!/usr/bin/env sh\n"
        'case "$*" in\n'
        "    *is_env_truthy*)\n"
        f"        {helper_body}\n"
        "        ;;\n"
        '    *"-m app.seed"*)\n'
        f'        echo "SEED_RAN" > "{seed_log.as_posix()}"\n'
        "        exit 0\n"
        "        ;;\n"
        "esac\n"
        f'exec "{sys.executable}" "$@"\n',
        encoding="utf-8",
    )
    python_stub.chmod(0o755)

    env = _base_env(
        backend_dir,
        db_file,
        DATABASE_URL=_TEST_PG_URL,
        APP_ENV="production",
        AUTO_CREATE_TABLES="false",
        RUN_SEED_ON_BOOT=flag_value,
        JWT_SECRET_KEY="w" * 40,
        COOKIE_SECURE="true",
        FRONTEND_URL="https://sagedawn-edu.vercel.app",
        CORS_ORIGINS="https://sagedawn-edu.vercel.app",
        PATH=f"{stub_dir}:{backend_dir / '.venv/bin'}:{os.environ['PATH']}",
    )
    proc = subprocess.run(
        ["sh", str(backend_dir / "entrypoint.sh")],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == expected_rc
    assert expected_stderr in proc.stderr
    assert alembic_log.exists(), "Expected validate_production_security and alembic to run before boot flag check"
    assert not seed_log.exists(), "python -m app.seed must not run when RUN_SEED_ON_BOOT evaluation fails"
    assert not uvicorn_log.exists(), "uvicorn must not start when RUN_SEED_ON_BOOT evaluation fails"


# ---------------------------------------------------------------------------
# BR-03: seed.py __main__ respects AUTO_CREATE_TABLES=false
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("app_env", ["production", "staging", "development"])
def test_br03_seed_cli_respects_auto_create_tables_false(tmp_path: Path, backend_dir: Path, app_env: str):
    db_file = tmp_path / f"no_create_{app_env}.db"
    env = _base_env(backend_dir, db_file, APP_ENV=app_env, AUTO_CREATE_TABLES="false")
    proc = subprocess.run(
        [sys.executable, "-m", "app.seed"],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0
    assert _sqlite_table_names(db_file) == set()


# ---------------------------------------------------------------------------
# BR-05 & BR-06: engine.dispose() on shutdown + /api/health vs /api/health/ready
# ---------------------------------------------------------------------------
def test_br05_lifespan_disposes_engine_on_shutdown(monkeypatch):
    from app import main as app_main

    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("SEED_ON_STARTUP", "false")
    dispose_mock = MagicMock()
    monkeypatch.setattr(app_main.engine, "dispose", dispose_mock)
    with TestClient(app_main.app) as c:
        assert c.get("/api/health").status_code == 200
        assert dispose_mock.call_count == 0
    assert dispose_mock.call_count == 1


def test_br05_lifespan_disposes_engine_on_pre_yield_seed_failure(monkeypatch):
    from app import main as app_main

    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("AUTO_CREATE_TABLES", "false")
    monkeypatch.setenv("SEED_ON_STARTUP", "true")
    dispose_mock = MagicMock()
    monkeypatch.setattr(app_main.engine, "dispose", dispose_mock)
    monkeypatch.setattr(app_main, "seed_database", MagicMock(side_effect=RuntimeError("seed boom")))

    with pytest.raises(RuntimeError, match="seed boom"):
        with TestClient(app_main.app):
            pytest.fail("lifespan should not yield when seed_database fails")

    assert dispose_mock.call_count == 1


def test_br06_health_liveness_unchanged_and_readiness_checks_db(client: TestClient):
    from app import main as app_main

    # Healthy DB -> 200 on both endpoints
    ok_live = client.get("/api/health")
    assert ok_live.status_code == 200
    assert ok_live.json() == {"status": "ok", "service": "sagedawn-backend"}

    ok_ready = client.get("/api/health/ready")
    assert ok_ready.status_code == 200
    assert ok_ready.json() == {"status": "ok", "service": "sagedawn-backend", "database": "ok"}

    # DB failure -> liveness stays 200, readiness returns 503 with zero secret/exception leakage
    with patch.object(app_main.engine, "connect", side_effect=RuntimeError("postgres://u:supersecretpw@host/db")):
        live_down = client.get("/api/health")
        assert live_down.status_code == 200
        assert live_down.json() == {"status": "ok", "service": "sagedawn-backend"}

        ready_down = client.get("/api/health/ready")
        assert ready_down.status_code == 503
        assert ready_down.json() == {
            "status": "unavailable",
            "service": "sagedawn-backend",
            "database": "error",
        }
        assert "supersecretpw" not in ready_down.text
        assert "RuntimeError" not in ready_down.text

    fake_conn = MagicMock()
    fake_conn.__enter__.return_value = fake_conn
    fake_conn.__exit__.return_value = False
    fake_conn.execute.side_effect = RuntimeError("postgres://u:supersecretpw2@host/db")
    with patch.object(app_main.engine, "connect", return_value=fake_conn):
        ready_exec_down = client.get("/api/health/ready")
        assert ready_exec_down.status_code == 503
        assert ready_exec_down.json() == {
            "status": "unavailable",
            "service": "sagedawn-backend",
            "database": "error",
        }
        assert "supersecretpw2" not in ready_exec_down.text
        assert "RuntimeError" not in ready_exec_down.text


# ---------------------------------------------------------------------------
# BR-07: validate_production_security() diagnostics without secret leakage
# ---------------------------------------------------------------------------
def test_br07_validate_production_security_warnings_without_leaking_secrets(monkeypatch, caplog):
    caplog.set_level(logging.WARNING, logger="sagedawn.auth")

    # BR-17: Unrecognized APP_ENV typo fails closed without echoing raw value
    monkeypatch.setenv("APP_ENV", "producton")
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    with pytest.raises(RuntimeError, match="Invalid APP_ENV value") as exc_env:
        auth_service.validate_production_security()
    assert "producton" not in str(exc_env.value)
    assert "producton" not in caplog.text

    # BR-15: Unset/empty DATABASE_URL and SQLite DATABASE_URL fail closed in production without leaking secrets
    caplog.clear()
    secret_jwt = "ultra-secret-jwt-value-do-not-log-123456"
    secret_db_pw = "ultra-secret-db-password-do-not-log"
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("JWT_SECRET_KEY", secret_jwt)
    monkeypatch.setenv("COOKIE_SECURE", "true")
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(RuntimeError, match="DATABASE_URL must be explicitly configured"):
        auth_service.validate_production_security()

    monkeypatch.setenv("DATABASE_URL", "")
    with pytest.raises(RuntimeError, match="DATABASE_URL must be explicitly configured"):
        auth_service.validate_production_security()

    monkeypatch.setenv("DATABASE_URL", f"sqlite:///path/{secret_db_pw}.db")
    with pytest.raises(RuntimeError, match="SQLite DATABASE_URL is not permitted") as exc_sqlite:
        auth_service.validate_production_security()
    assert secret_db_pw not in str(exc_sqlite.value)
    assert secret_db_pw not in caplog.text

    # Prod fallbacks/coercions warn without leaking DB password or JWT secret
    caplog.clear()
    monkeypatch.setenv("DATABASE_URL", f"postgresql://u:{secret_db_pw}@localhost:5432/sagedawn")
    monkeypatch.delenv("CORS_ORIGINS", raising=False)
    monkeypatch.delenv("FRONTEND_URL", raising=False)
    monkeypatch.setenv("COOKIE_SAMESITE", "bogus")
    monkeypatch.setenv("ACCESS_TOKEN_EXPIRE_MINUTES", "notanint")
    monkeypatch.setenv("REFRESH_TOKEN_EXPIRE_DAYS", "0")

    auth_service.validate_production_security()
    joined = "\n".join(r.message for r in caplog.records)
    assert "CORS_ORIGINS is unset" in joined
    assert "FRONTEND_URL is unset or empty" in joined
    assert "Invalid COOKIE_SAMESITE" in joined
    assert "Invalid integer for ACCESS_TOKEN_EXPIRE_MINUTES" in joined
    assert "REFRESH_TOKEN_EXPIRE_DAYS must be >= 1" in joined
    assert secret_jwt not in joined
    assert secret_db_pw not in joined

    # Empty/invalid CORS_ORIGINS checks
    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "   ")
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    auth_service.validate_production_security()
    joined2 = "\n".join(r.message for r in caplog.records)
    assert "CORS_ORIGINS is empty" in joined2
    assert secret_db_pw not in joined2

    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "not-a-valid-origin")
    auth_service.validate_production_security()
    assert any("yielded no valid http(s) origins" in r.message for r in caplog.records)


def test_br07_cors_origins_partial_wildcard_and_credential_warnings(monkeypatch, caplog):
    caplog.set_level(logging.WARNING, logger="sagedawn.auth")
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("DEV_AUTH_ENABLED", raising=False)
    monkeypatch.setenv("JWT_SECRET_KEY", "q" * 40)
    monkeypatch.setenv("COOKIE_SECURE", "true")
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@localhost:5432/sagedawn")
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    monkeypatch.setenv("COOKIE_SAMESITE", "lax")
    monkeypatch.setenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")
    monkeypatch.setenv("REFRESH_TOKEN_EXPIRE_DAYS", "7")

    # 1. Valid CORS_ORIGINS emits zero warnings
    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "https://sagedawn-edu.vercel.app")
    auth_service.validate_production_security()
    assert caplog.records == []

    # 2. Literal '*' still raises RuntimeError
    monkeypatch.setenv("CORS_ORIGINS", "*")
    with pytest.raises(RuntimeError, match="CORS_ORIGINS must not contain '\\*'"):
        auth_service.validate_production_security()

    # 3. Mixed valid + malformed entries warn without leaking dropped value
    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "https://sagedawn-edu.vercel.app,ftp://CANARY_DROP/x,not-a-url")
    auth_service.validate_production_security()
    msg_drop = "\n".join(r.message for r in caplog.records)
    assert "2 invalid entries that were dropped" in msg_drop
    assert "CANARY_DROP" not in msg_drop
    assert "not-a-url" not in msg_drop

    # 4. Wildcard-host entry warns without echoing raw origin
    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "https://sagedawn-edu.vercel.app,https://*")
    auth_service.validate_production_security()
    msg_wc = "\n".join(r.message for r in caplog.records)
    assert "1 wildcard-host entry" in msg_wc
    assert "https://*" not in msg_wc

    # 5. Credentialed entry warns without leaking canary credentials
    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "https://sagedawn-edu.vercel.app,https://user:CANARY_CORS_PW@good.com")
    auth_service.validate_production_security()
    msg_cred = "\n".join(r.message for r in caplog.records)
    assert "1 entry with embedded credentials" in msg_cred
    assert "CANARY_CORS_PW" not in msg_cred
    assert "user" not in msg_cred

    # 6. Combined malformed + wildcard + credentialed (still non-empty cors_origins) emits all 3 warnings
    caplog.clear()
    monkeypatch.setenv("CORS_ORIGINS", "not-a-url,https://*,https://user:CANARY_COMBO@good.com")
    auth_service.validate_production_security()
    msg_combo = "\n".join(r.message for r in caplog.records)
    assert "1 invalid entry that was dropped" in msg_combo
    assert "1 wildcard-host entry" in msg_combo
    assert "1 entry with embedded credentials" in msg_combo
    assert "CANARY_COMBO" not in msg_combo


# ---------------------------------------------------------------------------
# BR-08: force=True rejected in PROD_LIKE_ENVS; explicit cleanup in non-prod
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("prod_env", ["production", "prod", "staging"])
def test_br08_force_seed_rejected_in_prod_like_envs(tmp_path: Path, backend_dir: Path, monkeypatch, prod_env: str):
    from app.community_seed import seed_community
    from app.exam_seed import seed_exams
    from app.models import Subject
    from app.seed import _seed_core_curriculum, seed_database

    db_file = tmp_path / f"force_guard_{prod_env}.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        monkeypatch.setenv("APP_ENV", "development")
        with Sess() as s:
            seed_database(s, force=False)
            assert s.query(Subject).count() == 3

        # CLI --force exits non-zero in prod-like env
        cli_proc = subprocess.run(
            [sys.executable, "-m", "app.seed", "--force"],
            cwd=str(backend_dir),
            env=_base_env(
                backend_dir,
                db_file,
                DATABASE_URL=_TEST_PG_URL,
                APP_ENV=prod_env,
                AUTO_CREATE_TABLES="false",
            ),
            capture_output=True,
            text=True,
        )
        assert cli_proc.returncode != 0
        assert "Refusing destructive seed --force" in cli_proc.stderr

        # Programmatic force=True raises RuntimeError in all 4 functions
        monkeypatch.setenv("APP_ENV", prod_env)
        monkeypatch.delenv("ENVIRONMENT", raising=False)
        with Sess() as s:
            for fn in (seed_database, _seed_core_curriculum, seed_exams, seed_community):
                with pytest.raises(RuntimeError, match="Refusing destructive"):
                    fn(s, force=True)
                s.rollback()
            assert s.query(Subject).count() == 3
    finally:
        eng.dispose()


def test_br08_non_prod_force_deletes_attempts_and_progress_without_fk_pragma(tmp_path: Path, monkeypatch):
    from app.models import Lesson, QuizAttempt, UserLessonProgress
    from app.seed import _seed_core_curriculum

    db_file = tmp_path / "force_no_fk.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        monkeypatch.setenv("APP_ENV", "development")
        with Sess() as s:
            assert s.execute(text("PRAGMA foreign_keys")).scalar() == 0
            _seed_core_curriculum(s, force=False)
            first_lesson_id = s.query(Lesson.id).first()[0]
            s.add(
                QuizAttempt(
                    id="qa-force-test",
                    lesson_id=first_lesson_id,
                    client_session_id="sess-1",
                    score=1.0,
                    total=1.0,
                    answers_json={},
                )
            )
            s.add(
                UserLessonProgress(
                    id="ulp-force-test",
                    lesson_id=first_lesson_id,
                    client_session_id="sess-1",
                    is_completed=True,
                )
            )
            s.commit()

        with Sess() as s:
            _seed_core_curriculum(s, force=True)
            assert s.query(QuizAttempt).count() == 0
            assert s.query(UserLessonProgress).count() == 0
            assert s.query(Lesson).count() == 97
    finally:
        eng.dispose()


# ---------------------------------------------------------------------------
# BR-09: force=False is strictly insert-only + legacy dep guard + slug skip
# ---------------------------------------------------------------------------
def test_br09_force_false_preserves_edits_custom_rows_legacy_deps_and_handles_slug_collisions(
    tmp_path: Path, monkeypatch, caplog
):
    from app.community_seed import COMMUNITY_EXAMS, STARTER_COMMENTS, STARTER_RESOURCES, seed_community
    from app.exam_seed import EXAM_CATALOG, seed_exams
    from app.models import (
        CommunityComment,
        CommunityResource,
        Exam,
        ExamQuestion,
        Lesson,
        LessonResource,
        QuizAttempt,
        QuizQuestion,
        SavedSimulation,
        SgkExercise,
        Subject,
        UserLessonProgress,
    )
    from app.seed import seed_database

    caplog.set_level(logging.WARNING)
    monkeypatch.setenv("APP_ENV", "development")
    db_file = tmp_path / "insert_only.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        with Sess() as s:
            seed_database(s, force=False)

            sub = s.query(Subject).filter_by(id="math").one()
            sub.name = "Toán Chỉnh Sửa"

            lesson = s.query(Lesson).filter_by(id="math-11-geometry-3d").one()
            lesson.title = "Bài học tùy chỉnh"
            lesson.theory_markdown = "Nội dung tùy chỉnh"

            s.add(
                SgkExercise(
                    id="ex-custom-keep",
                    lesson_id=lesson.id,
                    source_label="Custom",
                    prompt_markdown="Prompt",
                    hint_markdown="",
                    solution_markdown="Sol",
                    sort_order=99,
                )
            )
            s.add(
                QuizQuestion(
                    id="q-custom-keep",
                    lesson_id=lesson.id,
                    question_type="multiple_choice",
                    prompt_markdown="Q?",
                    options=["A", "B", "C", "D"],
                    correct_index=0,
                    explanation_markdown="Exp",
                    sort_order=99,
                )
            )

            exam = s.query(Exam).filter_by(id=EXAM_CATALOG[0]["id"]).one()
            exam.title = "Đề thi đã chỉnh"
            exam.duration_minutes = 77
            exam.is_published = False
            s.add(
                ExamQuestion(
                    id="eq-custom-keep",
                    exam_id=exam.id,
                    sort_order=999,
                    question_type="multiple_choice",
                    part_number=1,
                    chapter="Ch1",
                    prompt_markdown="Custom Q?",
                    options_json=["A", "B", "C", "D"],
                    correct_answer_json={"index": 1},
                    points=1.0,
                )
            )

            # Legacy math-11-ctst-1 with dependent QuizAttempt -> MUST be kept
            s.add(
                Lesson(
                    id="math-11-ctst-1",
                    subject_id="math",
                    grade=11,
                    book_series="CTST",
                    chapter="Old",
                    title="Old 11",
                )
            )
            s.flush()
            s.add(
                QuizAttempt(
                    id="qa-legacy-keep",
                    lesson_id="math-11-ctst-1",
                    client_session_id="sess-old",
                    score=1.0,
                    total=1.0,
                    answers_json={},
                )
            )

            # Legacy math-12-ctst-1 with UserLessonProgress -> MUST be kept
            s.add(
                Lesson(
                    id="math-12-ctst-1",
                    subject_id="math",
                    grade=12,
                    book_series="CTST",
                    chapter="Old",
                    title="Old 12",
                )
            )
            s.flush()
            s.add(
                UserLessonProgress(
                    id="ulp-legacy-keep",
                    lesson_id="math-12-ctst-1",
                    client_session_id="sess-old",
                    is_completed=True,
                )
            )

            # Flip is_system=False on unowned starter resource/sim (should be restored to True)
            starter_res = s.query(LessonResource).filter_by(id="res-m11-1").one()
            starter_res.is_system = False
            starter_sim = s.query(SavedSimulation).filter_by(id="sim-preset-bai01-phase").one()
            starter_sim.is_system = False

            # Delete starter community comment (must NOT resurrect on re-seed)
            deleted_com_id = STARTER_COMMENTS[0]["id"]
            s.query(CommunityComment).filter_by(id=deleted_com_id).delete()

            # Simulate slug collision on a missing official exam, missing community exam, and missing community resource
            col_exam = EXAM_CATALOG[1]
            s.query(ExamQuestion).filter_by(exam_id=col_exam["id"]).delete()
            s.query(Exam).filter_by(id=col_exam["id"]).delete()
            s.flush()
            s.add(
                Exam(
                    id="exam-slug-holder",
                    slug=col_exam["slug"],
                    title="Holder",
                    subject_id="math",
                    grade=12,
                )
            )

            col_com_exam = COMMUNITY_EXAMS[0]
            s.query(ExamQuestion).filter_by(exam_id=col_com_exam["id"]).delete()
            s.query(Exam).filter_by(id=col_com_exam["id"]).delete()
            s.flush()
            s.add(
                Exam(
                    id="com-exam-slug-holder",
                    slug=col_com_exam["slug"],
                    title="Com Holder",
                    subject_id="math",
                    grade=12,
                    source_type="community",
                )
            )

            col_res = STARTER_RESOURCES[0]
            s.query(CommunityComment).filter_by(resource_id=col_res["id"]).delete()
            s.query(CommunityResource).filter_by(id=col_res["id"]).delete()
            s.flush()
            s.add(
                CommunityResource(
                    id="com-res-slug-holder",
                    slug=col_res["slug"],
                    title="Res Holder",
                    resource_kind="document",
                    subject_id="math",
                    grade=12,
                )
            )
            s.commit()

        with Sess() as s:
            seed_database(s, force=False)
            seed_exams(s, force=False)
            seed_community(s, force=False)

            assert s.query(Subject).filter_by(id="math").one().name == "Toán Chỉnh Sửa"
            re_lesson = s.query(Lesson).filter_by(id="math-11-geometry-3d").one()
            assert re_lesson.title == "Bài học tùy chỉnh"
            assert re_lesson.theory_markdown == "Nội dung tùy chỉnh"
            assert s.query(SgkExercise).filter_by(id="ex-custom-keep").first() is not None
            assert s.query(QuizQuestion).filter_by(id="q-custom-keep").first() is not None

            re_exam = s.query(Exam).filter_by(id=EXAM_CATALOG[0]["id"]).one()
            assert re_exam.title == "Đề thi đã chỉnh"
            assert re_exam.duration_minutes == 77
            assert re_exam.is_published is False
            assert s.query(ExamQuestion).filter_by(id="eq-custom-keep").first() is not None

            assert s.query(Lesson).filter_by(id="math-11-ctst-1").first() is not None
            assert s.query(QuizAttempt).filter_by(id="qa-legacy-keep").first() is not None
            assert s.query(Lesson).filter_by(id="math-12-ctst-1").first() is not None
            assert s.query(UserLessonProgress).filter_by(id="ulp-legacy-keep").first() is not None

            assert s.query(LessonResource).filter_by(id="res-m11-1").one().is_system is True
            assert s.query(SavedSimulation).filter_by(id="sim-preset-bai01-phase").one().is_system is True
            assert s.query(CommunityComment).filter_by(id=deleted_com_id).first() is None

            assert s.query(Exam).filter_by(id=col_exam["id"]).first() is None
            assert s.query(Exam).filter_by(id=col_com_exam["id"]).first() is None
            assert s.query(CommunityResource).filter_by(id=col_res["id"]).first() is None
            assert any("Skipping seed exam" in r.message for r in caplog.records)
            assert any("Skipping starter community resource" in r.message for r in caplog.records)
    finally:
        eng.dispose()


# ---------------------------------------------------------------------------
# BR-10: Single-transaction rollback & loud ImportError on missing seed module
# ---------------------------------------------------------------------------
def test_br10_seed_database_rolls_back_all_steps_and_fails_loudly_on_import_error(
    tmp_path: Path, monkeypatch
):
    from app.models import Exam, Lesson, Subject, User
    from app.seed import seed_database

    db_file = tmp_path / "atomic_rollback.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        monkeypatch.setenv("APP_ENV", "development")
        monkeypatch.setenv("ADMIN_EMAILS", "atomic-admin@sagedawn.local")

        with patch("app.community_seed.seed_community", side_effect=RuntimeError("boom-mid-seed")):
            with Sess() as s:
                with pytest.raises(RuntimeError, match="boom-mid-seed"):
                    seed_database(s, force=False)
                # Session must remain usable after rollback (no PendingRollbackError)
                assert s.query(Subject).count() == 0
                assert s.query(Lesson).count() == 0
                assert s.query(User).count() == 0
                assert s.query(Exam).count() == 0

        # Missing first-party seed module must fail loudly instead of silently passing
        monkeypatch.setitem(sys.modules, "app.exam_seed", None)
        with Sess() as s:
            with pytest.raises(ImportError):
                seed_database(s, force=False)
    finally:
        eng.dispose()


# ---------------------------------------------------------------------------
# BR-11: Deterministic, race-safe _seed_super_admins
# ---------------------------------------------------------------------------
def test_br11_seed_super_admins_deterministic_and_concurrent(tmp_path: Path, monkeypatch):
    from app.models import User
    from app.seed import _seed_super_admins

    admin_email = "bootstrap-boss@sagedawn.local"
    expected_id = f"usr-admin-{hashlib.sha256(admin_email.encode('utf-8')).hexdigest()[:12]}"
    monkeypatch.setenv("ADMIN_EMAILS", admin_email)

    db_file = tmp_path / "concurrent_admin.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        barrier = threading.Barrier(2)
        errors: list[BaseException] = []

        def worker():
            try:
                with Sess() as s:
                    barrier.wait(timeout=5)
                    _seed_super_admins(s)
            except BaseException as exc:  # pragma: no cover - captured for assertion
                errors.append(exc)

        t1 = threading.Thread(target=worker)
        t2 = threading.Thread(target=worker)
        t1.start()
        t2.start()
        t1.join(timeout=10)
        t2.join(timeout=10)

        assert not errors, f"Concurrent _seed_super_admins failed: {errors}"
        with Sess() as s:
            admins = s.query(User).filter(User.email == admin_email).all()
            assert len(admins) == 1
            assert admins[0].id == expected_id
            assert admins[0].role == "admin"
            # Re-seed never unbans an existing admin
            admins[0].is_active = False
            s.commit()

        with Sess() as s:
            _seed_super_admins(s)
            assert s.query(User).filter(User.id == expected_id).one().is_active is False
    finally:
        eng.dispose()


@pytest.mark.parametrize(
    ("error_msg", "should_raise"),
    [
        ("NOT NULL constraint failed: users.email", True),
        ("NOT NULL constraint failed: users.id", True),
        ("CHECK constraint failed: users.email", True),
        ("UNIQUE constraint failed: users.email", False),
    ],
)
def test_br11_seed_super_admins_integrity_error_filtering(
    tmp_path: Path, monkeypatch, error_msg: str, should_raise: bool
):
    from sqlalchemy.exc import IntegrityError

    from app.models import User
    from app.seed import _seed_super_admins

    admin_email = "race-check@sagedawn.local"
    monkeypatch.setenv("ADMIN_EMAILS", admin_email)
    db_file = tmp_path / "br11_integrity.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        with Sess() as s:
            real_flush = s.flush
            injected = False

            def nested_only_flush(*args, **kwargs):
                nonlocal injected
                if not injected and s.in_nested_transaction():
                    injected = True
                    raise IntegrityError("INSERT INTO users ...", {}, Exception(error_msg))
                return real_flush(*args, **kwargs)

            monkeypatch.setattr(s, "flush", nested_only_flush)
            if should_raise:
                with pytest.raises(IntegrityError, match=error_msg):
                    _seed_super_admins(s)
                assert injected is True
                assert s.query(User).filter(User.email == admin_email).count() == 0
            else:
                _seed_super_admins(s)
                assert injected is True
    finally:
        eng.dispose()


@pytest.mark.parametrize(
    ("admin_email", "statement", "orig_msg", "should_raise"),
    [
        (
            "unique@users.email",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "NOT NULL constraint failed: users.email",
            True,
        ),
        (
            "unique@users.email",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "CHECK constraint failed: users.email",
            True,
        ),
        (
            "unique@users.email",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "NOT NULL constraint failed: users.full_name",
            True,
        ),
        (
            "duplicate@example.com",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "NOT NULL constraint failed: users.email",
            True,
        ),
        (
            "duplicate@example.com",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "CHECK constraint failed: users.email",
            True,
        ),
        (
            "duplicate@example.com",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "NOT NULL constraint failed: users.full_name",
            True,
        ),
        (
            "race-check@sagedawn.local",
            "INSERT INTO users (id, email) -- unique users.email",
            None,
            True,
        ),
        (
            "race-check@sagedawn.local",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            "NOT NULL constraint failed: users.email; see duplicate row",
            True,
        ),
        (
            "race-check@sagedawn.local",
            "INSERT INTO users (id, email, full_name) VALUES (?, ?, ?)",
            'duplicate key value violates unique constraint "ix_users_email"',
            False,
        ),
    ],
)
def test_br11_seed_super_admins_integrity_error_ignores_params_stmt_and_bare_duplicate(
    tmp_path: Path,
    monkeypatch,
    admin_email: str,
    statement: str,
    orig_msg: str | None,
    should_raise: bool,
):
    from sqlalchemy.exc import IntegrityError

    from app.models import User
    from app.seed import _seed_super_admins

    deterministic_id = f"usr-admin-{hashlib.sha256(admin_email.encode('utf-8')).hexdigest()[:12]}"
    display_name = admin_email.split("@")[0]
    params = (deterministic_id, admin_email, display_name)
    monkeypatch.setenv("ADMIN_EMAILS", admin_email)
    db_file = tmp_path / "br11_integrity_pollution.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        with Sess() as s:
            real_flush = s.flush
            injected = False

            def nested_only_flush(*args, **kwargs):
                nonlocal injected
                if not injected and s.in_nested_transaction():
                    injected = True
                    orig = Exception(orig_msg) if orig_msg is not None else None
                    raise IntegrityError(statement, params, orig)
                return real_flush(*args, **kwargs)

            monkeypatch.setattr(s, "flush", nested_only_flush)
            if should_raise:
                with pytest.raises(IntegrityError) as exc_info:
                    _seed_super_admins(s)
                if orig_msg is None:
                    assert exc_info.value.orig is None
                    assert "unique users.email" in str(exc_info.value)
                else:
                    assert orig_msg in str(exc_info.value.orig)
                assert injected is True
                assert s.query(User).filter(User.email == admin_email).count() == 0
            else:
                _seed_super_admins(s)
                assert injected is True
    finally:
        eng.dispose()


def test_br11_seed_super_admins_raises_on_id_collision_different_email(
    tmp_path: Path, monkeypatch, caplog
):
    from app.models import User
    from app.seed import _seed_super_admins

    caplog.set_level(logging.ERROR, logger="sagedawn.seed")
    admin_email = "real-admin@example.com"
    colliding_email = "other-person@evil.example"
    deterministic_id = f"usr-admin-{hashlib.sha256(admin_email.encode('utf-8')).hexdigest()[:12]}"
    monkeypatch.setenv("ADMIN_EMAILS", admin_email)

    db_file = tmp_path / "br11_id_collision.db"
    eng, Sess = _create_empty_sqlite_session(db_file)
    try:
        with Sess() as s:
            s.add(
                User(
                    id=deterministic_id,
                    email=colliding_email,
                    full_name="Other Person",
                    role="student",
                    auth_provider="google",
                )
            )
            s.commit()

        with Sess() as s:
            with pytest.raises(RuntimeError, match=f"ID collision for {deterministic_id}"):
                _seed_super_admins(s)

        with Sess() as s:
            assert s.query(User).filter(User.email == admin_email).first() is None
            holder = s.query(User).filter(User.id == deterministic_id).one()
            assert holder.email == colliding_email

        err_logs = "\n".join(r.message for r in caplog.records)
        assert deterministic_id in err_logs
        assert colliding_email not in err_logs
        assert admin_email not in err_logs
    finally:
        eng.dispose()


# ---------------------------------------------------------------------------
# BR-12: Case-insensitive email dedup, linked_exam_id check, rating sync
# ---------------------------------------------------------------------------
def test_br12_community_seed_email_dedup_linked_exam_and_rating_sync(tmp_path: Path, monkeypatch):
    from app import community_seed
    from app.models import CommunityRating, CommunityResource, User
    from app.seed import _seed_core_curriculum

    # 1. Case-insensitive starter email dedup in dev
    dev_db = tmp_path / "br12_dev.db"
    eng_dev, SessDev = _create_empty_sqlite_session(dev_db)
    try:
        monkeypatch.setenv("APP_ENV", "development")
        with SessDev() as s:
            _seed_core_curriculum(s, force=False)
            s.add(
                User(
                    id="usr-existing-mixed-case",
                    email="Teacher.Minh@sagedawn.local",
                    full_name="Existing Minh",
                    role="teacher",
                    auth_provider="google",
                )
            )
            s.commit()
            patched_resources = [dict(r) for r in community_seed.STARTER_RESOURCES]
            patched_resources[0]["linked_exam_id"] = "does-not-exist-exam"
            with patch.object(community_seed, "STARTER_RESOURCES", patched_resources):
                community_seed.seed_community(s, force=False)

            matched = s.query(User).filter(User.email.ilike("teacher.minh@sagedawn.local")).all()
            assert len(matched) == 1
            assert matched[0].id == "usr-existing-mixed-case"

            bad_link_res = s.query(CommunityResource).filter_by(id=patched_resources[0]["id"]).one()
            assert bad_link_res.linked_exam_id is None
    finally:
        eng_dev.dispose()

    # 2. Rating aggregate sync in prod with pre-existing usr-seed-* users (0 drift)
    prod_db = tmp_path / "br12_prod.db"
    eng_prod, SessProd = _create_empty_sqlite_session(prod_db)
    try:
        monkeypatch.setenv("APP_ENV", "production")
        with SessProd() as s:
            _seed_core_curriculum(s, force=False)
            for u_data in community_seed.STARTER_USERS:
                s.add(User(**u_data))
            s.commit()
            community_seed.seed_community(s, force=False)

            for res in s.query(CommunityResource).all():
                rats = s.query(CommunityRating).filter_by(resource_id=res.id).all()
                expected_count = len(rats)
                expected_avg = round(sum(r.stars for r in rats) / expected_count, 2) if expected_count else 0.0
                assert res.rating_count == expected_count
                assert res.avg_rating == expected_avg
    finally:
        eng_prod.dispose()

    # 3. Fresh prod (0 starter users) -> 0 ratings and 0.0 avg
    prod_empty = tmp_path / "br12_prod_empty.db"
    eng_pe, SessPE = _create_empty_sqlite_session(prod_empty)
    try:
        monkeypatch.setenv("APP_ENV", "production")
        with SessPE() as s:
            _seed_core_curriculum(s, force=False)
            community_seed.seed_community(s, force=False)
            assert s.query(CommunityRating).count() == 0
            assert all(r.rating_count == 0 and r.avg_rating == 0.0 for r in s.query(CommunityResource).all())
    finally:
        eng_pe.dispose()


# ---------------------------------------------------------------------------
# BR-13 & BR-14 (Unit Test / Mocked PG — no live PostgreSQL server claim)
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("dialect_name", "url", "expected_connect_args", "expect_lock"),
    [
        ("postgresql", "postgresql+psycopg2://ci:ci@localhost:5432/db", {"connect_timeout": 10}, True),
        ("sqlite", "SQLITE:///tmp/sample.db", {}, False),
    ],
)
def test_br13_br14_alembic_env_pg_advisory_lock_and_connect_timeout_mocked(
    backend_dir: Path,
    dialect_name: str,
    url: str,
    expected_connect_args: dict,
    expect_lock: bool,
):
    """Unit test with mocked dialect/connection verifying env.py PG lock, connect_timeout, logging & compare_type."""
    env_path = backend_dir / "alembic" / "env.py"
    spec = importlib.util.spec_from_file_location(f"alembic_env_test_{dialect_name}", env_path)
    assert spec and spec.loader

    fake_conn = MagicMock()
    fake_conn.dialect.name = dialect_name
    fake_conn.__enter__.return_value = fake_conn
    fake_conn.__exit__.return_value = False

    fake_engine = MagicMock()
    fake_engine.connect.return_value = fake_conn

    fake_config = MagicMock()
    fake_config.config_file_name = "alembic.ini"
    fake_config.config_ini_section = "alembic"
    fake_config.get_main_option.return_value = url
    fake_config.get_section.return_value = {"sqlalchemy.url": url}

    fake_ctx = MagicMock()
    fake_ctx.config = fake_config
    fake_ctx.is_offline_mode.return_value = False
    fake_ctx.begin_transaction.return_value.__enter__.return_value = None
    fake_ctx.begin_transaction.return_value.__exit__.return_value = False

    file_cfg_mock = MagicMock()
    efc_mock = MagicMock(return_value=fake_engine)

    with (
        patch("alembic.context", fake_ctx),
        patch("logging.config.fileConfig", file_cfg_mock),
        patch("sqlalchemy.engine_from_config", efc_mock),
    ):
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

    file_cfg_mock.assert_called_once_with("alembic.ini", disable_existing_loggers=False)
    assert efc_mock.call_args.kwargs["connect_args"] == expected_connect_args
    assert fake_ctx.configure.call_args.kwargs["compare_type"] is True
    assert fake_ctx.configure.call_args.kwargs["render_as_batch"] is (dialect_name == "sqlite")

    if expect_lock:
        executed_calls = fake_conn.execute.call_args_list
        assert len(executed_calls) == 1
        sql_arg, params_arg = executed_calls[0].args
        assert "pg_advisory_xact_lock(:lock_id)" in str(sql_arg)
        assert params_arg == {"lock_id": module.MIGRATION_LOCK_ID}
    else:
        assert fake_conn.execute.call_count == 0


# ---------------------------------------------------------------------------
# BR-14: URL normalization, alembic check, idempotent upgrade, create_all stamp
# ---------------------------------------------------------------------------
def test_br14_case_insensitive_url_normalization_preserves_credential_case():
    assert normalize_database_url("POSTGRES://MyUser:P%40ssWord@DbHost:5432/MyDB?sslmode=require") == (
        "postgresql+psycopg2://MyUser:P%40ssWord@DbHost:5432/MyDB?sslmode=require"
    )
    assert normalize_database_url("POSTGRESQL://MyUser:p%ss@Host/Db") == (
        "postgresql+psycopg2://MyUser:p%ss@Host/Db"
    )
    assert normalize_database_url("SQLITE:///./MyDir/TestDB.db") == "sqlite:///./MyDir/TestDB.db"


def test_br14_alembic_uppercase_pg_offline_check_idempotent_and_create_all_upgrade(
    tmp_path: Path, repo_root: Path, backend_dir: Path
):
    alembic_ini = backend_dir / "alembic.ini"

    # 1. Uppercase POSTGRES:// with %40 password succeeds in offline --sql
    pg_env = _base_env(
        backend_dir,
        tmp_path / "unused.db",
        APP_ENV="production",
        DATABASE_URL="POSTGRES://ci:p%40ss@localhost:5432/sagedawn_ci?sslmode=require",
        JWT_SECRET_KEY="ci-only-dummy-secret-value-at-least-32-bytes",
    )
    pg_proc = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head", "--sql"],
        cwd=str(repo_root),
        env=pg_env,
        capture_output=True,
        text=True,
    )
    assert pg_proc.returncode == 0, pg_proc.stderr
    assert "CREATE TABLE users" in pg_proc.stdout
    assert "0007_security_hardening" in pg_proc.stdout

    # 2. Double upgrade head is idempotent + alembic check reports 0 diffs
    mig_db = tmp_path / "parity.db"
    mig_env = _base_env(backend_dir, mig_db, AUTO_CREATE_TABLES="false")
    for _ in range(2):
        up = subprocess.run(
            [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head"],
            cwd=str(repo_root),
            env=mig_env,
            capture_output=True,
            text=True,
        )
        assert up.returncode == 0, up.stderr

    chk = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "check"],
        cwd=str(repo_root),
        env=mig_env,
        capture_output=True,
        text=True,
    )
    assert chk.returncode == 0, f"{chk.stdout}\n{chk.stderr}"
    assert "No new upgrade operations detected." in (chk.stdout + chk.stderr)

    # 3. Upgrading a seeded Base.metadata.create_all() DB preserves row counts and stamps 0007_security_hardening
    legacy_db = tmp_path / "create_all_legacy.db"
    legacy_env = _base_env(backend_dir, legacy_db, APP_ENV="development", AUTO_CREATE_TABLES="false")
    seed_proc = _run_py(
        backend_dir,
        "from app.database import Base, SessionLocal, engine\n"
        "from app.seed import seed_database\n"
        "Base.metadata.create_all(bind=engine)\n"
        "with SessionLocal() as s:\n"
        "    seed_database(s, force=False)\n",
        legacy_env,
    )
    assert seed_proc.returncode == 0, seed_proc.stderr

    def _counts(path: Path) -> dict[str, int]:
        conn = sqlite3.connect(path)
        try:
            tables = [
                r[0]
                for r in conn.execute(
                    "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' AND name != 'alembic_version'"
                ).fetchall()
            ]
            return {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in sorted(tables)}
        finally:
            conn.close()

    before = _counts(legacy_db)
    up_legacy = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head"],
        cwd=str(repo_root),
        env=legacy_env,
        capture_output=True,
        text=True,
    )
    assert up_legacy.returncode == 0, up_legacy.stderr
    assert _counts(legacy_db) == before

    conn = sqlite3.connect(legacy_db)
    try:
        ver = conn.execute("SELECT version_num FROM alembic_version").fetchall()
    finally:
        conn.close()
    assert ver == [("0007_security_hardening",)]
