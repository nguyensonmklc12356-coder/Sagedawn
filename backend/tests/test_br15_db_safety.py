"""BR-15: Production database safety, URL validation/normalization, and zero-leakage tests."""

from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from app import database
from app.database import (
    BASE_DIR,
    _extract_safe_scheme,
    normalize_database_url,
    validate_and_normalize_database_url,
    validate_database_config,
)

PROD_ENVS = ("production", "staging", "prod")
DEV_ENVS = ("development", "test", "local")
EXPECTED_DEV_SQLITE = f"sqlite:///{(BASE_DIR / 'sagedawn.db').as_posix()}"

SECRET_USER = "SecretDbUser88"
SECRET_PASS = "TopSecretPass99"
SECRET_HOST = "internal-db-secret.example.com"
SECRET_DB = "secret_prod_db"
SECRET_QUERY = "sslrootcert=/secret/ca.pem"


def _assert_no_secrets(message: str, *extras: str) -> None:
    forbidden = (
        SECRET_USER,
        SECRET_PASS,
        "TopSecretPass99",
        SECRET_HOST,
        SECRET_DB,
        SECRET_QUERY,
        "garbage_no_scheme",
        "bad\x00scheme",
        "foo.db",
        "x.db",
        "sagedawn.db",
        "secret",
        *extras,
    )
    for token in forbidden:
        assert token not in message, f"Sensitive token {token!r} leaked in error: {message!r}"


def _clean_env(backend_dir: Path, **overrides: str | None) -> dict[str, str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("DATABASE_URL", "APP_ENV", "ENVIRONMENT", "JWT_SECRET_KEY")
    }
    env["PYTHONPATH"] = str(backend_dir)
    for key, value in overrides.items():
        if value is not None:
            env[key] = value
    return env


@pytest.mark.parametrize("app_env", PROD_ENVS)
@pytest.mark.parametrize("raw_url", [None, "", "   ", "\t\n"])
def test_prod_like_rejects_missing_or_blank_database_url(monkeypatch, app_env, raw_url):
    monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    if raw_url is None:
        monkeypatch.delenv("DATABASE_URL", raising=False)
    else:
        monkeypatch.setenv("DATABASE_URL", raw_url)

    with pytest.raises(RuntimeError) as exc_info:
        validate_database_config()

    msg = str(exc_info.value)
    assert "DATABASE_URL" in msg
    assert "PostgreSQL" in msg
    assert "sqlite" not in msg.lower()


@pytest.mark.parametrize("app_env", PROD_ENVS)
@pytest.mark.parametrize(
    "sqlite_url",
    [
        "sqlite:///x.db",
        "sqlite:///:memory:",
        "SQLITE:///x.db",
        "sqlite:foo.db",
        f"sqlite:///srv/{SECRET_PASS}/x.db",
        f"SQLITE:foo_{SECRET_PASS}.db",
    ],
)
def test_prod_like_rejects_sqlite_urls_without_leakage(monkeypatch, app_env, sqlite_url):
    monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    monkeypatch.setenv("DATABASE_URL", sqlite_url)

    with pytest.raises(RuntimeError) as exc_info:
        validate_database_config()

    msg = str(exc_info.value)
    assert "SQLite" in msg
    assert "PostgreSQL" in msg
    _assert_no_secrets(msg, sqlite_url)


@pytest.mark.parametrize("app_env", PROD_ENVS)
@pytest.mark.parametrize(
    ("raw_url", "expected"),
    [
        (
            f"postgres://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}?sslmode=require",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}?sslmode=require",
        ),
        (
            f"POSTGRES://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
        ),
        (
            f"postgresql://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
        ),
        (
            f"POSTGRESQL://{SECRET_USER}:P%40ssWord@{SECRET_HOST}/{SECRET_DB}",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}/{SECRET_DB}",
        ),
        (
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
        ),
        (
            f"POSTGRESQL+PSYCOPG2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
        ),
        (
            f"postgresql+psycopg://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
            f"postgresql+psycopg://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
        ),
        (
            f"  POSTGRESQL+PSYCOPG://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}  ",
            f"postgresql+psycopg://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}",
        ),
        (
            f"postgresql://{SECRET_USER}:P%40ssWord@[::1]:5432/{SECRET_DB}",
            f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@[::1]:5432/{SECRET_DB}",
        ),
    ],
)
def test_prod_like_accepts_and_normalizes_valid_postgres_urls(
    monkeypatch, app_env, raw_url, expected
):
    monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    monkeypatch.setenv("DATABASE_URL", raw_url)

    assert validate_database_config() == expected


@pytest.mark.parametrize("prod_like", [True, False])
@pytest.mark.parametrize(
    "bad_pg_url",
    [
        "postgres://",
        "postgresql://",
        f"postgresql:///{SECRET_DB}",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@:5432/{SECRET_DB}",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}:5432/",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}:5432///",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}",
        f"postgres://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/   ",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}:notaport/{SECRET_DB}",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}:99999/{SECRET_DB}",
        f"postgresql://{SECRET_USER}:{SECRET_PASS}@[::1/{SECRET_DB}",
        f"postgresql+psycopg://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/",
        f"postgresql+psycopg2://{SECRET_USER}:{SECRET_PASS}@/{SECRET_DB}",
    ],
)
def test_malformed_postgres_urls_rejected_without_leakage(prod_like, bad_pg_url):
    with pytest.raises(RuntimeError) as exc_info:
        validate_and_normalize_database_url(bad_pg_url, prod_like=prod_like)

    msg = str(exc_info.value)
    assert "Invalid PostgreSQL DATABASE_URL" in msg
    _assert_no_secrets(msg, "notaport", "99999")


@pytest.mark.parametrize("app_env", DEV_ENVS)
def test_dev_like_allows_unset_empty_sqlite_and_postgres(monkeypatch, app_env):
    monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.delenv("ENVIRONMENT", raising=False)

    monkeypatch.delenv("DATABASE_URL", raising=False)
    assert validate_database_config() == EXPECTED_DEV_SQLITE

    monkeypatch.setenv("DATABASE_URL", "")
    assert validate_database_config() == EXPECTED_DEV_SQLITE

    monkeypatch.setenv("DATABASE_URL", "   ")
    assert validate_database_config() == EXPECTED_DEV_SQLITE

    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    assert validate_database_config() == "sqlite:///:memory:"

    monkeypatch.setenv("DATABASE_URL", "SQLITE:///./MyDir/TestDB.db")
    assert validate_database_config() == "sqlite:///./MyDir/TestDB.db"

    pg_url = f"postgres://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}"
    monkeypatch.setenv("DATABASE_URL", pg_url)
    assert validate_database_config() == (
        f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}"
    )

    monkeypatch.setenv("DATABASE_URL", f"sqlite:foo_{SECRET_PASS}.db")
    with pytest.raises(RuntimeError) as exc_info:
        validate_database_config()
    assert "Invalid SQLite DATABASE_URL format" in str(exc_info.value)
    _assert_no_secrets(str(exc_info.value))


@pytest.mark.parametrize("prod_like", [True, False])
@pytest.mark.parametrize(
    ("bad_url", "expected_scheme"),
    [
        (f"mysql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}?{SECRET_QUERY}", "mysql"),
        (f"mongodb://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}", "mongodb"),
        (f"redis://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/0", "redis"),
        (f"http://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}", "http"),
        (f"postgresql+asyncpg://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}", "postgresql+asyncpg"),
        ("garbage_no_scheme", "<invalid>"),
        (f"bad\x00scheme://{SECRET_PASS}", "<invalid>"),
        (f"bad\n://{SECRET_PASS}", "<invalid>"),
        (f"{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}://{SECRET_DB}", "<invalid>"),
        (f"://{SECRET_PASS}", "<invalid>"),
        (f"{'a' * 33}://{SECRET_PASS}", "<invalid>"),
    ],
)
def test_unsupported_schemes_rejected_without_leakage(prod_like, bad_url, expected_scheme):
    with pytest.raises(RuntimeError) as exc_info:
        validate_and_normalize_database_url(bad_url, prod_like=prod_like)

    msg = str(exc_info.value)
    assert f"Unsupported DATABASE_URL scheme '{expected_scheme}'" in msg
    _assert_no_secrets(msg, "a" * 33)


def test_extract_safe_scheme_edge_cases():
    assert _extract_safe_scheme("MYSQL://u:p@h/db") == "mysql"
    assert _extract_safe_scheme("postgresql+asyncpg://h/db") == "postgresql+asyncpg"
    assert _extract_safe_scheme("no-separator") == "<invalid>"
    assert _extract_safe_scheme("bad\x00scheme://secret") == "<invalid>"
    assert _extract_safe_scheme("bad\nscheme://secret") == "<invalid>"
    assert _extract_safe_scheme("user:pass@host://db") == "<invalid>"
    assert _extract_safe_scheme("://host/db") == "<invalid>"
    assert _extract_safe_scheme("x" * 33 + "://host/db") == "<invalid>"


def test_normalize_database_url_backward_compatibility():
    assert normalize_database_url("") == EXPECTED_DEV_SQLITE
    assert normalize_database_url(None) == EXPECTED_DEV_SQLITE  # type: ignore[arg-type]
    assert normalize_database_url("SQLITE:///./MyDir/TestDB.db") == "sqlite:///./MyDir/TestDB.db"
    assert (
        normalize_database_url(f"POSTGRES://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}")
        == f"postgresql+psycopg2://{SECRET_USER}:P%40ssWord@{SECRET_HOST}:5432/{SECRET_DB}"
    )
    assert database.normalize_database_url("sqlite:///:memory:") == "sqlite:///:memory:"
    with pytest.raises(RuntimeError):
        normalize_database_url(f"mysql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}")


@pytest.mark.parametrize(
    ("bad_url", "expected_fragment"),
    [
        (None, "DATABASE_URL must be explicitly configured"),
        ("", "DATABASE_URL must be explicitly configured"),
        (f"sqlite:///tmp/{SECRET_PASS}.db", "SQLite DATABASE_URL is not permitted"),
        (f"mysql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}", "Unsupported DATABASE_URL scheme 'mysql'"),
        (f"postgresql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/", "Invalid PostgreSQL DATABASE_URL"),
    ],
)
def test_subprocess_import_fails_fast_before_create_engine_in_production(
    backend_dir: Path, bad_url: str | None, expected_fragment: str
):
    code = (
        "import sqlalchemy\n"
        "def _boom(*args, **kwargs):\n"
        "    raise AssertionError('create_engine_should_not_be_called')\n"
        "sqlalchemy.create_engine = _boom\n"
        "import app.database\n"
    )
    env = _clean_env(backend_dir, APP_ENV="production", DATABASE_URL=bad_url)
    proc = subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0
    combined = proc.stdout + proc.stderr
    assert expected_fragment in combined
    assert "create_engine_should_not_be_called" not in combined
    _assert_no_secrets(combined)


def test_subprocess_import_succeeds_in_dev_sqlite_and_prod_postgres(
    backend_dir: Path, tmp_path: Path
):
    dev_db = tmp_path / "br15_dev.db"
    dev_env = _clean_env(
        backend_dir,
        APP_ENV="development",
        DATABASE_URL=f"sqlite:///{dev_db.as_posix()}",
    )
    dev_proc = subprocess.run(
        [sys.executable, "-c", "import app.database as d; print(d.DATABASE_URL); print(d.is_sqlite)"],
        cwd=str(backend_dir),
        env=dev_env,
        capture_output=True,
        text=True,
    )
    assert dev_proc.returncode == 0, dev_proc.stderr
    assert f"sqlite:///{dev_db.as_posix()}" in dev_proc.stdout
    assert "True" in dev_proc.stdout

    prod_env = _clean_env(
        backend_dir,
        APP_ENV="production",
        DATABASE_URL=f"postgres://{SECRET_USER}:P%40ss@{SECRET_HOST}:5432/{SECRET_DB}",
    )
    prod_proc = subprocess.run(
        [sys.executable, "-c", "import app.database as d; print(d.DATABASE_URL); print(d.is_sqlite)"],
        cwd=str(backend_dir),
        env=prod_env,
        capture_output=True,
        text=True,
    )
    assert prod_proc.returncode == 0, prod_proc.stderr
    assert prod_proc.stdout.splitlines()[0].startswith("postgresql+psycopg2://")
    assert prod_proc.stdout.splitlines()[1] == "False"


@pytest.mark.parametrize(
    ("bad_url", "expected_fragment"),
    [
        (None, "DATABASE_URL must be explicitly configured"),
        ("sqlite:///x.db", "SQLite DATABASE_URL is not permitted"),
        (f"mysql://{SECRET_USER}:{SECRET_PASS}@{SECRET_HOST}/{SECRET_DB}", "Unsupported DATABASE_URL scheme 'mysql'"),
    ],
)
def test_alembic_env_fails_fast_in_production_in_process_and_cli(
    monkeypatch,
    repo_root: Path,
    backend_dir: Path,
    bad_url: str | None,
    expected_fragment: str,
):
    # 1. In-process reload of alembic/env.py (even when app.database is already imported)
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    if bad_url is None:
        monkeypatch.delenv("DATABASE_URL", raising=False)
    else:
        monkeypatch.setenv("DATABASE_URL", bad_url)

    env_path = backend_dir / "alembic" / "env.py"
    spec = importlib.util.spec_from_file_location("alembic_env_br15_fail", env_path)
    assert spec and spec.loader
    fake_ctx = MagicMock()
    fake_ctx.config.config_file_name = None

    with patch("alembic.context", fake_ctx):
        module = importlib.util.module_from_spec(spec)
        with pytest.raises(RuntimeError) as exc_info:
            spec.loader.exec_module(module)

    assert expected_fragment in str(exc_info.value)
    _assert_no_secrets(str(exc_info.value))

    # 2. Fresh subprocess via alembic CLI (must ignore alembic.ini's sqlite default)
    alembic_ini = backend_dir / "alembic.ini"
    env = _clean_env(backend_dir, APP_ENV="production", DATABASE_URL=bad_url)
    proc = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head", "--sql"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0
    combined = proc.stdout + proc.stderr
    assert expected_fragment in combined
    _assert_no_secrets(combined)


def test_alembic_offline_sql_succeeds_with_prod_postgres_url(repo_root: Path, backend_dir: Path):
    alembic_ini = backend_dir / "alembic.ini"
    env = _clean_env(
        backend_dir,
        APP_ENV="production",
        DATABASE_URL="postgresql://ci:ci@localhost:5432/sagedawn_ci",
    )
    proc = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head", "--sql"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    assert "CREATE TABLE users" in proc.stdout
