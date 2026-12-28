"""BR-17: Fail-closed APP_ENV / ENVIRONMENT validation tests."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from app import security


def _clear_env_vars(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("ENVIRONMENT", raising=False)


def _assert_error_lists_supported_envs(message: str, expected_var: str) -> None:
    expected_sorted = ", ".join(sorted(security.SUPPORTED_APP_ENVS))
    assert message == f"Invalid {expected_var} value. Expected one of: {expected_sorted}."
    for env_name in sorted(security.SUPPORTED_APP_ENVS):
        assert env_name in message


def test_env_constant_sets() -> None:
    assert security.PROD_LIKE_ENVS == frozenset({"production", "prod", "staging"})
    assert security.DEV_ALLOWED_ENVS == frozenset({"development", "test", "local"})
    assert security.SUPPORTED_APP_ENVS == security.PROD_LIKE_ENVS | security.DEV_ALLOWED_ENVS
    assert len(security.SUPPORTED_APP_ENVS) == 6


@pytest.mark.parametrize(
    ("raw_value", "expected", "expected_prod_like"),
    [
        ("development", "development", False),
        ("test", "test", False),
        ("local", "local", False),
        ("staging", "staging", True),
        ("production", "production", True),
        ("prod", "prod", True),
        ("  Development \t", "development", False),
        ("\nTEST  ", "test", False),
        ("  LoCaL", "local", False),
        ("StAgInG\r\n", "staging", True),
        ("  PRODUCTION  ", "production", True),
        ("\tPrOd ", "prod", True),
    ],
)
def test_supported_app_env_values_and_normalization(
    monkeypatch: pytest.MonkeyPatch,
    raw_value: str,
    expected: str,
    expected_prod_like: bool,
) -> None:
    _clear_env_vars(monkeypatch)
    monkeypatch.setenv("APP_ENV", raw_value)

    assert security.validate_app_env() == expected
    assert security.get_app_env_value() == expected
    assert security.is_prod_like_env() is expected_prod_like


@pytest.mark.parametrize("app_env", [None, "", "   ", "\t\n"])
@pytest.mark.parametrize("environment", [None, "", "   ", "\t\n"])
def test_missing_or_blank_envs_default_to_development(
    monkeypatch: pytest.MonkeyPatch,
    app_env: str | None,
    environment: str | None,
) -> None:
    _clear_env_vars(monkeypatch)
    if app_env is not None:
        monkeypatch.setenv("APP_ENV", app_env)
    if environment is not None:
        monkeypatch.setenv("ENVIRONMENT", environment)

    assert security.validate_app_env() == "development"
    assert security.get_app_env_value() == "development"
    assert security.is_prod_like_env() is False


@pytest.mark.parametrize("app_env", [None, "", "   ", "\t"])
@pytest.mark.parametrize(
    ("raw_environment", "expected", "expected_prod_like"),
    [
        ("development", "development", False),
        ("test", "test", False),
        ("local", "local", False),
        ("staging", "staging", True),
        ("production", "production", True),
        ("prod", "prod", True),
        ("  Staging  ", "staging", True),
        ("\tPRODUCTION\n", "production", True),
    ],
)
def test_fallback_to_valid_environment_when_app_env_unset_or_blank(
    monkeypatch: pytest.MonkeyPatch,
    app_env: str | None,
    raw_environment: str,
    expected: str,
    expected_prod_like: bool,
) -> None:
    _clear_env_vars(monkeypatch)
    if app_env is not None:
        monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.setenv("ENVIRONMENT", raw_environment)

    assert security.validate_app_env() == expected
    assert security.get_app_env_value() == expected
    assert security.is_prod_like_env() is expected_prod_like


@pytest.mark.parametrize(
    "invalid_value",
    ["producton", "dev", "stage", "qa", "1", "true", "sandbox", "prod-eu"],
)
def test_unknown_app_env_raises_runtime_error_without_echoing_value(
    monkeypatch: pytest.MonkeyPatch,
    invalid_value: str,
) -> None:
    _clear_env_vars(monkeypatch)
    monkeypatch.setenv("APP_ENV", invalid_value)

    with pytest.raises(RuntimeError) as exc_info:
        security.validate_app_env()
    _assert_error_lists_supported_envs(str(exc_info.value), "APP_ENV")

    with pytest.raises(RuntimeError) as helper_exc:
        security.get_app_env_value()
    _assert_error_lists_supported_envs(str(helper_exc.value), "APP_ENV")

    with pytest.raises(RuntimeError) as prod_exc:
        security.is_prod_like_env()
    _assert_error_lists_supported_envs(str(prod_exc.value), "APP_ENV")


@pytest.mark.parametrize("app_env", [None, "", "   "])
@pytest.mark.parametrize(
    "invalid_value",
    ["producton", "dev", "stage", "qa", "1", "true", "sandbox", "prod-eu"],
)
def test_unknown_environment_fallback_raises_runtime_error_without_echoing_value(
    monkeypatch: pytest.MonkeyPatch,
    app_env: str | None,
    invalid_value: str,
) -> None:
    _clear_env_vars(monkeypatch)
    if app_env is not None:
        monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.setenv("ENVIRONMENT", invalid_value)

    with pytest.raises(RuntimeError) as exc_info:
        security.validate_app_env()
    _assert_error_lists_supported_envs(str(exc_info.value), "ENVIRONMENT")

    with pytest.raises(RuntimeError) as helper_exc:
        security.get_app_env_value()
    _assert_error_lists_supported_envs(str(helper_exc.value), "ENVIRONMENT")


@pytest.mark.parametrize("invalid_app_env", ["producton", "dev", "stage", "qa", "1"])
def test_invalid_app_env_cannot_bypass_via_environment_production(
    monkeypatch: pytest.MonkeyPatch,
    invalid_app_env: str,
) -> None:
    _clear_env_vars(monkeypatch)
    monkeypatch.setenv("APP_ENV", invalid_app_env)
    monkeypatch.setenv("ENVIRONMENT", "production")

    with pytest.raises(RuntimeError) as exc_info:
        security.validate_app_env()
    _assert_error_lists_supported_envs(str(exc_info.value), "APP_ENV")

    with pytest.raises(RuntimeError) as prod_exc:
        security.is_prod_like_env()
    _assert_error_lists_supported_envs(str(prod_exc.value), "APP_ENV")


def test_app_env_takes_precedence_over_environment_when_both_valid(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _clear_env_vars(monkeypatch)
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("ENVIRONMENT", "production")

    assert security.validate_app_env() == "development"
    assert security.get_app_env_value() == "development"
    assert security.is_prod_like_env() is False


@pytest.mark.parametrize(
    ("app_env", "environment", "expected_var"),
    [
        ("sk-super-secret-value-123", None, "APP_ENV"),
        ("sk-super-secret-value-123", "production", "APP_ENV"),
        (None, "sk-super-secret-value-123", "ENVIRONMENT"),
        ("   ", "sk-super-secret-value-123", "ENVIRONMENT"),
    ],
)
def test_accidental_secret_in_env_var_is_never_echoed(
    monkeypatch: pytest.MonkeyPatch,
    app_env: str | None,
    environment: str | None,
    expected_var: str,
) -> None:
    secret_value = "sk-super-secret-value-123"
    _clear_env_vars(monkeypatch)
    if app_env is not None:
        monkeypatch.setenv("APP_ENV", app_env)
    if environment is not None:
        monkeypatch.setenv("ENVIRONMENT", environment)

    with pytest.raises(RuntimeError) as exc_info:
        security.get_app_env_value()
    msg = str(exc_info.value)
    _assert_error_lists_supported_envs(msg, expected_var)
    assert secret_value not in msg


def _make_subprocess_env(tmp_path: Path) -> dict[str, str]:
    env = os.environ.copy()
    env.pop("APP_ENV", None)
    env.pop("ENVIRONMENT", None)
    db_file = tmp_path / "br17_isolated.db"
    upload_dir = tmp_path / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    env["DATABASE_URL"] = f"sqlite:///{db_file.as_posix()}"
    env["UPLOAD_DIR"] = str(upload_dir)
    env["AUTO_CREATE_TABLES"] = "false"
    env["SEED_ON_STARTUP"] = "false"
    env["JWT_SECRET_KEY"] = "test-isolated-subprocess-jwt-secret-key-012345"
    return env


def test_subprocess_boot_app_main_invalid_app_env_exits_nonzero_without_echoing_secret(
    backend_dir: Path,
    tmp_path: Path,
) -> None:
    secret_value = "sk-super-secret-value-123"
    env = _make_subprocess_env(tmp_path)
    env["APP_ENV"] = secret_value
    env["ENVIRONMENT"] = "production"

    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "from fastapi.testclient import TestClient\n"
                "from app.main import app\n"
                "with TestClient(app):\n"
                "    pass\n"
            ),
        ],
        cwd=backend_dir,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    combined = f"{proc.stdout}\n{proc.stderr}"
    assert proc.returncode != 0
    assert "Invalid APP_ENV value" in combined
    assert secret_value not in combined


def test_subprocess_boot_app_main_invalid_environment_fallback_exits_nonzero_without_echoing_secret(
    backend_dir: Path,
    tmp_path: Path,
) -> None:
    secret_value = "sk-super-secret-env-456"
    env = _make_subprocess_env(tmp_path)
    env["ENVIRONMENT"] = secret_value

    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "from fastapi.testclient import TestClient\n"
                "from app.main import app\n"
                "with TestClient(app):\n"
                "    pass\n"
            ),
        ],
        cwd=backend_dir,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    combined = f"{proc.stdout}\n{proc.stderr}"
    assert proc.returncode != 0
    assert "Invalid ENVIRONMENT value" in combined
    assert secret_value not in combined


def test_subprocess_missing_env_defaults_to_development(
    backend_dir: Path,
    tmp_path: Path,
) -> None:
    env = _make_subprocess_env(tmp_path)

    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "from app.security import get_app_env_value, is_prod_like_env\n"
                "assert get_app_env_value() == 'development'\n"
                "assert is_prod_like_env() is False\n"
                "print('ok')\n"
            ),
        ],
        cwd=backend_dir,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    assert proc.returncode == 0, f"stderr={proc.stderr}"
    assert proc.stdout.strip() == "ok"
