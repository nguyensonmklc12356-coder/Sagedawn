import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

LEGACY_TABLES = {
    "subjects",
    "lessons",
    "sgk_exercises",
    "quiz_questions",
    "quiz_attempts",
    "lesson_resources",
    "saved_simulations",
}
M1_TABLES = {"users", "exams", "exam_questions", "exam_attempts"}
M2_TABLES = {
    "community_resources",
    "community_ratings",
    "community_comments",
    "community_collections",
}
M3_TABLES = {"user_lesson_progress"}

REQUIRED_ENV_KEYS = {
    "APP_ENV",
    "DATABASE_URL",
    "AUTO_CREATE_TABLES",
    "UPLOAD_DIR",
    "CORS_ORIGINS",
    "FRONTEND_URL",
    "JWT_SECRET_KEY",
    "JWT_ALGORITHM",
    "ACCESS_TOKEN_EXPIRE_MINUTES",
    "REFRESH_TOKEN_EXPIRE_DAYS",
    "GOOGLE_CLIENT_ID",
    "GOOGLE_CLIENT_SECRET",
    "GOOGLE_REDIRECT_URI",
    "DEV_AUTH_ENABLED",
    "GEMINI_API_KEY",
    "STORAGE_PROVIDER",
    "S3_ENDPOINT_URL",
    "S3_BUCKET",
    "S3_REGION",
    "S3_ACCESS_KEY_ID",
    "S3_SECRET_ACCESS_KEY",
    "S3_PUBLIC_BASE_URL",
    "VITE_API_BASE_URL",
}


def _sqlite_tables(db_path: Path) -> set[str]:
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        ).fetchall()
        return {r[0] for r in rows}
    finally:
        conn.close()


def _sqlite_columns(db_path: Path, table_name: str) -> set[str]:
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(f"PRAGMA table_info({table_name})").fetchall()
        return {r[1] for r in rows}
    finally:
        conn.close()


def test_alembic_upgrade_and_downgrade_fresh_sqlite(tmp_path: Path, repo_root: Path, backend_dir: Path):
    fresh_db = tmp_path / "alembic_fresh.db"
    alembic_ini = backend_dir / "alembic.ini"
    assert alembic_ini.exists(), "backend/alembic.ini is missing"

    env = {
        **os.environ,
        "DATABASE_URL": f"sqlite:///{fresh_db.as_posix()}",
        "AUTO_CREATE_TABLES": "false",
        "PYTHONPATH": str(backend_dir),
    }

    up_1 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert up_1.returncode == 0, f"alembic upgrade head failed:\n{up_1.stdout}\n{up_1.stderr}"

    tables_after_up = _sqlite_tables(fresh_db)
    assert LEGACY_TABLES.issubset(tables_after_up)
    assert M1_TABLES.issubset(tables_after_up)
    assert M2_TABLES.issubset(tables_after_up)
    assert M3_TABLES.issubset(tables_after_up)
    assert "alembic_version" in tables_after_up

    SECURITY_TABLES = {"refresh_tokens", "oauth_replay_tokens", "audit_logs"}
    assert SECURITY_TABLES.issubset(tables_after_up)
    assert {"onboarding_completed", "banner_url", "bio", "banned_at", "ban_reason", "token_version"}.issubset(
        _sqlite_columns(fresh_db, "users")
    )
    assert {"user_id", "client_session_id"}.issubset(_sqlite_columns(fresh_db, "quiz_attempts"))
    assert {"user_id", "client_session_id", "is_system"}.issubset(_sqlite_columns(fresh_db, "lesson_resources"))
    assert {"user_id", "client_session_id", "is_system"}.issubset(_sqlite_columns(fresh_db, "saved_simulations"))

    # Step 0a: downgrade 0007 -> 0006
    down_0006 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "downgrade", "0006_admin_ban_fields"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert down_0006.returncode == 0, f"alembic downgrade 0007->0006 failed:\n{down_0006.stdout}\n{down_0006.stderr}"
    tables_0006 = _sqlite_tables(fresh_db)
    assert SECURITY_TABLES.isdisjoint(tables_0006)
    assert "token_version" not in _sqlite_columns(fresh_db, "users")
    assert {"banned_at", "ban_reason"}.issubset(_sqlite_columns(fresh_db, "users"))

    # Step 0b: downgrade 0006 -> 0005
    down_0005 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "downgrade", "0005_m4_user_profile_media"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert down_0005.returncode == 0, f"alembic downgrade 0006->0005 failed:\n{down_0005.stdout}\n{down_0005.stderr}"
    assert "banned_at" not in _sqlite_columns(fresh_db, "users")
    assert "ban_reason" not in _sqlite_columns(fresh_db, "users")
    assert "banner_url" in _sqlite_columns(fresh_db, "users")

    # Step 0c: downgrade 0005 -> 0004
    down_m4 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "downgrade", "0004_m3_user_isolation"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert down_m4.returncode == 0, f"alembic downgrade 0005->0004 failed:\n{down_m4.stdout}\n{down_m4.stderr}"
    assert "banner_url" not in _sqlite_columns(fresh_db, "users")
    assert "bio" not in _sqlite_columns(fresh_db, "users")
    assert "onboarding_completed" in _sqlite_columns(fresh_db, "users")

    # Step 1: downgrade 0004 -> 0003
    down_m3 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "downgrade", "0003_m2_community_modes"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert down_m3.returncode == 0, f"alembic downgrade 0004->0003 failed:\n{down_m3.stdout}\n{down_m3.stderr}"

    tables_after_down_m3 = _sqlite_tables(fresh_db)
    assert LEGACY_TABLES.issubset(tables_after_down_m3)
    assert M1_TABLES.issubset(tables_after_down_m3)
    assert M2_TABLES.issubset(tables_after_down_m3)
    assert M3_TABLES.isdisjoint(tables_after_down_m3), (
        f"M3 tables should be dropped on downgrade 0004->0003, remaining: {M3_TABLES & tables_after_down_m3}"
    )
    assert "onboarding_completed" not in _sqlite_columns(fresh_db, "users")
    assert "user_id" not in _sqlite_columns(fresh_db, "quiz_attempts")
    assert "is_system" not in _sqlite_columns(fresh_db, "lesson_resources")
    assert "is_system" not in _sqlite_columns(fresh_db, "saved_simulations")

    # Step 2: downgrade 0003 -> 0002
    down_1 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "downgrade", "0002_auth_and_exams"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert down_1.returncode == 0, f"alembic downgrade 0003->0002 failed:\n{down_1.stdout}\n{down_1.stderr}"

    tables_after_down_1 = _sqlite_tables(fresh_db)
    assert LEGACY_TABLES.issubset(tables_after_down_1)
    assert M1_TABLES.issubset(tables_after_down_1)
    assert M2_TABLES.isdisjoint(tables_after_down_1), (
        f"M2 community tables should be dropped on downgrade -1, remaining: {M2_TABLES & tables_after_down_1}"
    )

    # Step 3: downgrade 0002 -> 0001
    down_2 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "downgrade", "0001_baseline_core"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert down_2.returncode == 0, f"alembic downgrade 0002->0001 failed:\n{down_2.stdout}\n{down_2.stderr}"

    tables_after_down_2 = _sqlite_tables(fresh_db)
    assert LEGACY_TABLES.issubset(tables_after_down_2)
    assert M1_TABLES.isdisjoint(tables_after_down_2), (
        f"M1 tables should be dropped on downgrade 0002->0001, remaining: {M1_TABLES & tables_after_down_2}"
    )

    up_2 = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert up_2.returncode == 0, f"alembic re-upgrade head failed:\n{up_2.stdout}\n{up_2.stderr}"
    tables_final = _sqlite_tables(fresh_db)
    assert M1_TABLES.issubset(tables_final)
    assert M2_TABLES.issubset(tables_final)
    assert M3_TABLES.issubset(tables_final)
    assert SECURITY_TABLES.issubset(tables_final)


def test_alembic_postgres_offline_ddl_includes_0004_without_sqlite_isms(repo_root: Path, backend_dir: Path):
    alembic_ini = backend_dir / "alembic.ini"
    env = {
        **os.environ,
        "DATABASE_URL": "postgresql+psycopg2://user:pass@localhost:5432/sagedawn?sslmode=require",
        "AUTO_CREATE_TABLES": "false",
        "PYTHONPATH": str(backend_dir),
    }
    proc = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(alembic_ini), "upgrade", "head", "--sql"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"alembic upgrade head --sql failed:\n{proc.stdout}\n{proc.stderr}"
    sql = proc.stdout
    assert "CREATE TABLE user_lesson_progress" in sql
    assert "CREATE TABLE refresh_tokens" in sql
    assert "CREATE TABLE oauth_replay_tokens" in sql
    assert "CREATE TABLE audit_logs" in sql
    assert "ALTER TABLE users" in sql
    assert "ALTER TABLE quiz_attempts" in sql
    assert "ALTER TABLE lesson_resources" in sql
    assert "ALTER TABLE saved_simulations" in sql
    assert "ix_ulp_user_lesson" in sql
    assert "ix_ulp_session_lesson" in sql
    upper_sql = sql.upper()
    assert "AUTOINCREMENT" not in upper_sql
    assert "PRAGMA " not in upper_sql
    assert "DATETIME" not in upper_sql


def test_postgres_url_normalization_in_database_module(backend_dir: Path):
    env = {
        **os.environ,
        "DATABASE_URL": "postgres://sagedawn:secret@db.example.com:5432/sagedawn_prod",
        "PYTHONPATH": str(backend_dir),
    }
    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            "from app import database; print(database.DATABASE_URL); print(database.engine.url)",
        ],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"Importing app.database with postgres:// failed:\n{proc.stderr}"
    lines = [line.strip() for line in proc.stdout.strip().splitlines() if line.strip()]
    assert any(line.startswith("postgresql+psycopg2://") for line in lines), (
        f"Expected postgres:// to normalize to postgresql+psycopg2://, got: {lines}"
    )


def test_env_example_contains_all_required_keys(repo_root: Path):
    env_example = repo_root / ".env.example"
    assert env_example.exists(), ".env.example is missing"

    keys_found = set()
    for raw_line in env_example.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key = line.split("=", 1)[0].strip()
        keys_found.add(key)

    missing = REQUIRED_ENV_KEYS - keys_found
    assert not missing, f".env.example missing required keys: {sorted(missing)}"


def test_docker_and_backend_deploy_files(repo_root: Path, backend_dir: Path):
    compose_path = repo_root / "docker-compose.yml"
    assert compose_path.exists(), "docker-compose.yml is missing"
    compose_text = compose_path.read_text(encoding="utf-8")

    try:
        import yaml  # type: ignore

        parsed = yaml.safe_load(compose_text)
        assert isinstance(parsed, dict) and "services" in parsed
    except ImportError:
        assert "services:" in compose_text

    assert "postgres:16-alpine" in compose_text
    assert "8000" in compose_text
    assert "DATABASE_URL" in compose_text
    assert "Dockerfile" in compose_text
    assert "sagedawn" in compose_text
    assert "sagedown" not in compose_text.lower()

    dockerfile_path = backend_dir / "Dockerfile"
    assert dockerfile_path.exists(), "backend/Dockerfile is missing"
    dockerfile_text = dockerfile_path.read_text(encoding="utf-8")
    assert "8000" in dockerfile_text
    assert "entrypoint.sh" in dockerfile_text or "uvicorn" in dockerfile_text

    entrypoint_path = backend_dir / "entrypoint.sh"
    assert entrypoint_path.exists(), "backend/entrypoint.sh is missing"
    raw_bytes = entrypoint_path.read_bytes()
    assert b"\r\n" not in raw_bytes, "backend/entrypoint.sh must use LF (\\n), not CRLF (\\r\\n)"
    entrypoint_text = raw_bytes.decode("utf-8")
    assert "alembic upgrade head" in entrypoint_text
    assert "app.seed" in entrypoint_text
    assert "uvicorn" in entrypoint_text


def test_cloud_deploy_configs(repo_root: Path):
    render_path = repo_root / "render.yaml"
    assert render_path.exists(), "render.yaml is missing"
    render_text = render_path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        parsed_render = yaml.safe_load(render_text)
        assert isinstance(parsed_render, dict)
    except ImportError:
        assert "services:" in render_text
    assert "DATABASE_URL" in render_text
    assert "JWT_SECRET_KEY" in render_text
    assert "sagedawn-api" in render_text
    assert "APP_ENV" in render_text
    assert "DEV_AUTH_ENABLED" in render_text
    assert "AUTO_CREATE_TABLES" in render_text
    assert "/api/health" in render_text
    assert "sagedawn" in render_text
    assert "sagedown" not in render_text.lower()

    railway_path = repo_root / "railway.json"
    assert railway_path.exists(), "railway.json is missing"
    railway_data = json.loads(railway_path.read_text(encoding="utf-8"))
    assert isinstance(railway_data, dict)

    vercel_path = repo_root / "frontend" / "vercel.json"
    assert vercel_path.exists(), "frontend/vercel.json is missing"
    vercel_text = vercel_path.read_text(encoding="utf-8")
    assert "sagedawn-api.onrender.com" not in vercel_text, "Stale placeholder backend origin found in frontend/vercel.json"
    assert "https://sagedawn.onrender.com" in vercel_text, "Expected live Render origin in frontend/vercel.json"
    vercel_data = json.loads(vercel_text)
    assert isinstance(vercel_data, dict)
    assert "rewrites" in vercel_data
    assert any(
        "https://sagedawn.onrender.com/api/:path*" == str(r.get("destination", ""))
        for r in vercel_data["rewrites"]
    )
    assert any(
        "/index.html" in str(r.get("destination", ""))
        for r in vercel_data["rewrites"]
    )

    redirects_path = repo_root / "frontend" / "public" / "_redirects"
    assert redirects_path.exists(), "frontend/public/_redirects is missing"
    redirects_text = redirects_path.read_text(encoding="utf-8")
    assert "/index.html" in redirects_text and "200" in redirects_text


def test_deploy_guide_exists_and_has_key_sections(repo_root: Path):
    guide_path = repo_root / "DEPLOY_GUIDE.md"
    assert guide_path.exists(), "DEPLOY_GUIDE.md is missing at repo root"
    text = guide_path.read_text(encoding="utf-8")
    assert "sagedown" not in text.lower(), "Legacy brand 'sagedown' found in DEPLOY_GUIDE.md"
    for keyword in ("GitHub", "Neon", "Render", "Vercel", "Google", "R2"):
        assert keyword.lower() in text.lower(), f"DEPLOY_GUIDE.md missing section/keyword: {keyword}"
    assert "/api/auth/google/callback" in text
    assert "sslmode=require" in text
