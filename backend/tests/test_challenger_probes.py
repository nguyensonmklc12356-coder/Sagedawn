"""Independent Gate 2 Challenger Probes for Sagedawn Milestone 1 & 2.

Covers:
1. PostgreSQL dialect Alembic offline SQL DDL generation (--sql) and schema DDL checks.
2. Production security invariants (APP_ENV=production, JWT secret, DEV_AUTH_ENABLED,
   token type separation, expiration, tampered signatures, role escalation, OAuth errors).
3. GDPT 2018 exam grader boundary cases, cross-user & cross-guest isolation,
   idempotency, force_new, and guest claim safety.
4. Seed data mathematical & lab_preset_json cross-check against frontend/src/labs/*.tsx.
"""

from __future__ import annotations

import math
import os
import subprocess
import sys
import time
import uuid
from pathlib import Path
from unittest.mock import patch

import jwt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.dialects import postgresql
from sqlalchemy.schema import CreateIndex, CreateTable

from conftest import dev_login_user

# Exact prop keys read by applyConfig / externalParams useEffect in frontend/src/labs/*.tsx
LAB_TS_ACCEPTED_KEYS = {
    "cubic_func": {"a", "b", "c", "d", "x0"},
    "geometry_3d": {"problemText"},
    "spring_pendulum": {
        "focusTopic",
        "apparatus",
        "mode",
        "resSubMode",
        "viewFocus",
        "k",
        "m",
        "amplitude",
        "phi0Deg",
        "damping",
        "dampingGamma",
        "driveFreq",
        "pendulumLen",
        "pendulumAngleDeg",
        "gravityG",
        "omega",
        "speed",
    },
    "wave_interference": {
        "focusTopic",
        "mode",
        "waveForm",
        "freq",
        "speed",
        "probeDist",
        "srcSepCm",
        "waterLambdaCm",
        "oppositePhase",
        "slitAMm",
        "screenDM",
        "lightNm",
        "screenXMm",
        "isWhiteLight",
        "stringLenM",
        "fixedEnds",
        "standSpeed",
        "standFreq",
    },
    "em_wave": {"viewDim", "logFreq", "freqHz", "lambdaM", "freq", "eAmpScale", "speed"},
    "sound_speed": {"freq", "speedOfSound", "pistonMm", "standFreq", "standSpeed", "stringLenM"},
    "sound_frequency": {"forkFreq", "standFreq", "distanceCm"},
    "electric_field": {
        "focusTopic",
        "moveDistCm",
        "mode",
        "q1",
        "q2",
        "distanceCm",
        "eps",
        "U",
        "dCm",
        "c1",
        "c2",
        "capU",
        "v0Factor",
    },
    "dc_circuit": {
        "focusTopic",
        "timeSec",
        "mode",
        "microI",
        "wireAreaMm2",
        "loadType",
        "probeU",
        "baseR",
        "emf",
        "rInt",
        "rExt",
    },
    "projectile_drag": {"v0", "angle", "h0", "planet", "airDrag"},
    "acid_base_titration": {"acidConc", "acidVol", "baseConc", "indicator"},
}


# ---------------------------------------------------------------------------
# Probe 1: PostgreSQL Dialect Alembic & SQL DDL
# ---------------------------------------------------------------------------


def test_alembic_offline_postgresql_sql_generation(repo_root: Path, backend_dir: Path):
    """Alembic offline (--sql) targeting postgresql+psycopg2 must generate valid Postgres DDL."""
    alembic_ini = backend_dir / "alembic.ini"
    env = {
        **os.environ,
        "DATABASE_URL": "postgresql+psycopg2://user:pass@localhost:5432/sagedawn",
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
    assert proc.returncode == 0, (
        "Alembic offline PostgreSQL SQL generation (--sql) failed:\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )

    sql = proc.stdout
    for table in (
        "subjects",
        "lessons",
        "sgk_exercises",
        "quiz_questions",
        "quiz_attempts",
        "lesson_resources",
        "saved_simulations",
        "users",
        "exams",
        "exam_questions",
        "exam_attempts",
        "community_resources",
        "community_ratings",
        "community_comments",
        "community_collections",
        "user_lesson_progress",
    ):
        assert f"CREATE TABLE {table}" in sql, f"Missing CREATE TABLE {table} in Postgres DDL"

    # Zero SQLite-isms
    upper_sql = sql.upper()
    assert "AUTOINCREMENT" not in upper_sql
    assert "PRAGMA " not in upper_sql
    assert "DATETIME" not in upper_sql  # Postgres uses TIMESTAMP WITHOUT TIME ZONE


def test_models_postgresql_ddl_types_fks_indexes():
    """Verify SQLAlchemy Base.metadata compiles cleanly to PostgreSQL DDL without SQLite-isms."""
    from app.database import Base
    import app.models  # noqa: F401

    dialect = postgresql.dialect()
    ddl_parts = []
    for table in Base.metadata.sorted_tables:
        ddl_parts.append(str(CreateTable(table).compile(dialect=dialect)))
        for idx in sorted(table.indexes, key=lambda i: i.name):
            ddl_parts.append(str(CreateIndex(idx).compile(dialect=dialect)))
    full_ddl = "\n".join(ddl_parts)

    assert "CREATE TABLE users" in full_ddl
    assert "CREATE TABLE exams" in full_ddl
    assert "CREATE TABLE exam_questions" in full_ddl
    assert "CREATE TABLE exam_attempts" in full_ddl
    assert "CREATE TABLE community_resources" in full_ddl
    assert "CREATE TABLE community_ratings" in full_ddl
    assert "CREATE TABLE community_comments" in full_ddl
    assert "CREATE TABLE community_collections" in full_ddl
    assert "CREATE TABLE user_lesson_progress" in full_ddl
    assert "ON DELETE CASCADE" in full_ddl
    assert "ON DELETE SET NULL" in full_ddl
    assert "CREATE UNIQUE INDEX ix_users_email" in full_ddl
    assert "CREATE UNIQUE INDEX ix_exams_slug" in full_ddl
    assert "CREATE UNIQUE INDEX ix_community_resources_slug" in full_ddl
    assert "CREATE UNIQUE INDEX ix_ccol_res_user" in full_ddl
    assert "CREATE UNIQUE INDEX ix_ccol_res_session" in full_ddl
    assert "AUTOINCREMENT" not in full_ddl.upper()
    assert "DATETIME" not in full_ddl.upper()


def test_alembic_upgrade_then_seed_with_auto_create_tables_false(
    tmp_path: Path, repo_root: Path, backend_dir: Path
):
    """Simulates production entrypoint: `alembic upgrade head` + `python -m app.seed` with AUTO_CREATE_TABLES=false."""
    db_file = tmp_path / "prod_sim.db"
    env = {
        **os.environ,
        "DATABASE_URL": f"sqlite:///{db_file.as_posix()}",
        "AUTO_CREATE_TABLES": "false",
        "PYTHONPATH": str(backend_dir),
    }

    mig = subprocess.run(
        [sys.executable, "-m", "alembic", "-c", str(backend_dir / "alembic.ini"), "upgrade", "head"],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert mig.returncode == 0, f"alembic upgrade head failed: {mig.stderr}"

    seed_proc = subprocess.run(
        [sys.executable, "-m", "app.seed"],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert seed_proc.returncode == 0, f"python -m app.seed failed: {seed_proc.stderr}"

    check_proc = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "from app.database import SessionLocal; "
                "from app.models import Subject, Lesson, Exam, ExamQuestion; "
                "db = SessionLocal(); "
                "print(db.query(Subject).count(), db.query(Lesson).count(), "
                "db.query(Exam).count(), db.query(ExamQuestion).count())"
            ),
        ],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert check_proc.returncode == 0, check_proc.stderr
    counts = [int(x) for x in check_proc.stdout.strip().split()]
    assert counts[0] == 3
    assert counts[1] == 97
    assert counts[2] >= 9
    assert counts[3] >= 150


# ---------------------------------------------------------------------------
# Probe 2: Production Security & JWT Edge Cases
# ---------------------------------------------------------------------------


def test_production_rejects_default_or_empty_jwt_secret(monkeypatch):
    from app.services import auth_service

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("DATABASE_URL", "postgresql://testuser:testpass@localhost:5432/sagedawn_test")
    monkeypatch.setenv("JWT_SECRET_KEY", auth_service.DEFAULT_JWT_SECRET)
    with pytest.raises(RuntimeError, match="JWT_SECRET_KEY"):
        auth_service.validate_production_security()

    monkeypatch.setenv("JWT_SECRET_KEY", "   ")
    with pytest.raises(RuntimeError, match="JWT_SECRET_KEY"):
        auth_service.validate_production_security()


def test_production_app_startup_fails_with_default_jwt_secret(tmp_path: Path, backend_dir: Path):
    """Booting FastAPI lifespan in APP_ENV=production with default JWT_SECRET_KEY must fail."""
    env = {
        **os.environ,
        "APP_ENV": "production",
        "DATABASE_URL": "postgresql://testuser:testpass@localhost:5432/sagedawn_test",
        "JWT_SECRET_KEY": "dev-insecure-secret-change-in-production",
        "PYTHONPATH": str(backend_dir),
    }
    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            "from fastapi.testclient import TestClient; from app.main import app\n"
            "with TestClient(app) as c:\n    c.get('/api/health')",
        ],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0
    assert "JWT_SECRET_KEY" in proc.stderr


def test_production_dev_auth_enabled_rules(client: TestClient, monkeypatch):
    from app.services import auth_service

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("JWT_SECRET_KEY", "strong-prod-secret-key-at-least-32-bytes")

    # Unset -> forced false
    monkeypatch.delenv("DEV_AUTH_ENABLED", raising=False)
    assert auth_service.is_dev_auth_enabled() is False
    assert client.get("/api/auth/config").json()["dev_login_enabled"] is False
    assert client.post("/api/auth/dev-login", json={}).status_code == 403

    # Non-"true" truthy string like "1" -> still false in production
    monkeypatch.setenv("DEV_AUTH_ENABLED", "1")
    assert auth_service.is_dev_auth_enabled() is False
    assert client.get("/api/auth/config").json()["dev_login_enabled"] is False
    assert client.post("/api/auth/dev-login", json={}).status_code == 403

    # Even explicitly "true" -> M3 strict production lock forces False and 403
    monkeypatch.setenv("DEV_AUTH_ENABLED", "true")
    assert auth_service.is_dev_auth_enabled() is False
    assert client.get("/api/auth/config").json()["dev_login_enabled"] is False
    assert client.post("/api/auth/dev-login", json={}).status_code == 403


def test_jwt_expired_and_tampered_tokens_rejected_401(client: TestClient):
    from app.services.auth_service import get_jwt_algorithm, get_jwt_secret

    login_data = dev_login_user(client, email=f"jwt-edge-{uuid.uuid4().hex[:8]}@sagedawn.local")
    user_id = login_data["user"]["id"]
    secret = get_jwt_secret()
    alg = get_jwt_algorithm()

    # Expired access token -> 401 on /me and PATCH /me
    expired_access = jwt.encode(
        {
            "sub": user_id,
            "email": login_data["user"]["email"],
            "role": "student",
            "type": "access",
            "iat": int(time.time()) - 3600,
            "exp": int(time.time()) - 60,
        },
        secret,
        algorithm=alg,
    )
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {expired_access}"}).status_code == 401
    assert (
        client.patch(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {expired_access}"},
            json={"full_name": "Hacker"},
        ).status_code
        == 401
    )

    # Expired refresh JWT or invalid opaque cookie -> 401 on /refresh
    client.cookies.clear()
    expired_refresh = jwt.encode(
        {
            "sub": user_id,
            "type": "refresh",
            "iss": "sagedawn-api",
            "aud": "sagedawn-web",
            "iat": int(time.time()) - 3600,
            "exp": int(time.time()) - 10,
        },
        secret,
        algorithm=alg,
    )
    client.cookies.clear()
    client.cookies.set("sagedawn_refresh", expired_refresh)
    client.cookies.set("sd_csrf", "c1")
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"X-CSRF-Token": "c1"},
        ).status_code
        == 401
    )

    # Tampered signature on valid access token -> 401
    parts = login_data["access_token"].split(".")
    tampered_sig = ("A" if parts[2][0] != "A" else "B") + parts[2][1:]
    tampered_access = ".".join([parts[0], parts[1], tampered_sig])
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {tampered_access}"}).status_code == 401

    # Wrong token type cross-check
    client.cookies.clear()
    client.cookies.set("sagedawn_refresh", login_data["access_token"])
    client.cookies.set("sd_csrf", "c2")
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"X-CSRF-Token": "c2"},
        ).status_code
        == 401
    )
    client.cookies.clear()
    assert client.post("/api/auth/oauth-exchange", json={"code": login_data["access_token"]}).status_code == 401


def test_patch_me_and_dev_login_reject_admin_and_invalid_inputs(client: TestClient):
    login_data = dev_login_user(client, email=f"esc-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers = {"Authorization": f"Bearer {login_data['access_token']}"}

    # Explicit role="admin" must be rejected with 422
    assert client.patch("/api/auth/me", headers=headers, json={"role": "admin"}).status_code == 422
    # Blank full_name must be rejected with 422
    assert client.patch("/api/auth/me", headers=headers, json={"full_name": "   "}).status_code == 422
    # Out-of-range grade must be rejected with 422
    assert client.patch("/api/auth/me", headers=headers, json={"grade": 9}).status_code == 422
    # dev-login cannot create an admin user
    assert (
        client.post(
            "/api/auth/dev-login",
            json={"email": "boss@sagedawn.local", "role": "admin"},
        ).status_code
        == 422
    )


def test_oauth_callback_and_exchange_malformed_or_expired(client: TestClient, monkeypatch):
    from app.services.auth_service import get_jwt_algorithm, get_jwt_secret

    secret = get_jwt_secret()
    alg = get_jwt_algorithm()

    # Missing code/state -> 400
    assert client.get("/api/auth/google/callback").status_code == 400
    assert client.get("/api/auth/google/callback", params={"code": "abc"}).status_code == 400
    assert client.get("/api/auth/google/callback", params={"error": "access_denied"}).status_code == 400

    # Malformed state -> 401
    assert (
        client.get(
            "/api/auth/google/callback",
            params={"code": "some-google-code", "state": "malformed.state.jwt"},
        ).status_code
        == 401
    )

    # Expired state -> 401
    expired_state = jwt.encode(
        {"type": "oauth_state", "nonce": "n1", "iss": "sagedawn-api", "aud": "sagedawn-web", "iat": int(time.time()) - 600, "exp": int(time.time()) - 10},
        secret,
        algorithm=alg,
    )
    assert (
        client.get(
            "/api/auth/google/callback",
            params={"code": "some-google-code", "state": expired_state},
        ).status_code
        == 401
    )

    # Expired oauth_exchange code -> 401
    expired_exchange = jwt.encode(
        {"sub": "usr-fake", "type": "oauth_exchange", "iss": "sagedawn-api", "aud": "sagedawn-web", "iat": int(time.time()) - 300, "exp": int(time.time()) - 10},
        secret,
        algorithm=alg,
    )
    assert client.post("/api/auth/oauth-exchange", json={"code": expired_exchange}).status_code == 401

    # Valid state + missing state cookie -> 401 (Login CSRF protection)
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client-id.apps.googleusercontent.com")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "test-client-secret")
    valid_state = jwt.encode(
        {"type": "oauth_state", "nonce": "n2-cookie-check", "iss": "sagedawn-api", "aud": "sagedawn-web", "iat": int(time.time()), "exp": int(time.time()) + 300},
        secret,
        algorithm=alg,
    )
    assert (
        client.get(
            "/api/auth/google/callback",
            params={"code": "invalid-google-code", "state": valid_state},
        ).status_code
        == 401
    )

    # Valid state + matching state cookie + configured Google creds + rejected Google token -> 401
    class _FakeResp:
        status_code = 400
        def json(self):
            return {"error": "invalid_grant"}

    with patch("app.services.auth_service.httpx.Client") as mock_http:
        mock_http.return_value.__enter__.return_value.post.return_value = _FakeResp()
        client.cookies.clear()
        client.cookies.set("sagedawn_oauth_state", "n2-cookie-check")
        cb_resp = client.get(
            "/api/auth/google/callback",
            params={"code": "invalid-google-code", "state": valid_state},
        )
        assert cb_resp.status_code == 401
        client.cookies.clear()


# ---------------------------------------------------------------------------
# Probe 3: Exam Grader Boundary Cases & Cross-User / Cross-Guest Isolation
# ---------------------------------------------------------------------------


def test_exam_grader_boundary_cases():
    from app.models import ExamQuestion
    from app.services.exam_grader import grade_question

    tf_q = ExamQuestion(
        id="q-tf",
        exam_id="e1",
        sort_order=1,
        question_type="true_false",
        part_number=2,
        chapter="C1",
        prompt_markdown="P",
        options_json=["a", "b", "c", "d"],
        correct_answer_json={"values": [True, False, True, False]},
        points=1.0,
    )
    assert grade_question(tf_q, {"tf": []}) == (0.0, False)
    assert grade_question(tf_q, {"tf": [True]}) == (0.1, False)
    assert grade_question(tf_q, {"tf": [False]}) == (0.0, False)
    assert grade_question(tf_q, {"tf": [True, None, True, None]}) == (0.25, False)
    assert grade_question(tf_q, {"tf": [True, None, False, None]}) == (0.1, False)
    assert grade_question(tf_q, {"tf": [True, False, True, None]}) == (0.5, False)
    assert grade_question(tf_q, {"tf": [True, False, True, False, True]}) == (1.0, True)
    assert grade_question(tf_q, {"tf": "not-a-list"}) == (0.0, False)

    sa_q = ExamQuestion(
        id="q-sa",
        exam_id="e1",
        sort_order=2,
        question_type="short_answer",
        part_number=3,
        chapter="C1",
        prompt_markdown="P",
        options_json=None,
        correct_answer_json={"accepted": ["1.25", "1,25"], "numeric_value": 1.25, "tolerance": 0.01},
        points=0.75,
    )
    for bad in ("", "   ", None, "NaN", "nan", "inf", "-inf", "+inf", "Infinity", "abc", "1.2.3", "1.27"):
        assert grade_question(sa_q, {"text": bad}) == (0.0, False), f"Expected 0 for {bad!r}"

    for good in ("1.25", "1,25", " 1.25 ", " 1,25 ", "1.255", "1.241"):
        assert grade_question(sa_q, {"text": good}) == (0.75, True), f"Expected full points for {good!r}"

    sa_sci = ExamQuestion(
        id="q-sa-sci",
        exam_id="e1",
        sort_order=3,
        question_type="short_answer",
        part_number=3,
        chapter="C1",
        prompt_markdown="P",
        options_json=None,
        correct_answer_json={"accepted": ["0.01", "0,01"], "numeric_value": 0.01, "tolerance": 1e-4},
        points=0.5,
    )
    assert grade_question(sa_sci, {"text": "1e-2"}) == (0.5, True)
    assert grade_question(sa_sci, {"text": "1e-3"}) == (0.0, False)


def test_cross_user_and_cross_guest_isolation_and_claim_safety(client: TestClient):
    exams = client.get("/api/exams").json()
    exam_id = exams[0]["id"]

    user_a = dev_login_user(client, email=f"iso-a-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers_a = {"Authorization": f"Bearer {user_a['access_token']}"}
    user_b = dev_login_user(client, email=f"iso-b-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers_b = {"Authorization": f"Bearer {user_b['access_token']}"}

    shared_browser_cid = str(uuid.uuid4())

    # 1. User A creates attempt (even with shared client session header) -> User B cannot GET/PATCH/submit or claim
    att_a = client.post(
        f"/api/exams/{exam_id}/attempts",
        headers={**headers_a, "X-Client-Session": shared_browser_cid},
        json={"force_new": True},
    ).json()["attempt_id"]

    assert client.get(f"/api/exam-attempts/{att_a}", headers=headers_b).status_code == 403
    assert (
        client.get(
            f"/api/exam-attempts/{att_a}",
            headers={**headers_b, "X-Client-Session": shared_browser_cid},
        ).status_code
        == 403
    )
    assert (
        client.patch(
            f"/api/exam-attempts/{att_a}",
            headers=headers_b,
            json={"answers": {}, "flagged_ids": [], "time_spent_seconds": 5},
        ).status_code
        == 403
    )
    assert client.post(f"/api/exam-attempts/{att_a}/submit", headers=headers_b).status_code == 403

    # User B calling /claim with User A's client session MUST NOT steal User A's owned attempt
    claim_b = client.post(
        "/api/exam-attempts/claim",
        headers={**headers_b, "X-Client-Session": shared_browser_cid},
    )
    assert claim_b.status_code == 200
    assert claim_b.json()["claimed_count"] == 0
    assert client.get(f"/api/exam-attempts/{att_a}", headers=headers_a).status_code == 200

    # 2. Guest A creates attempt with X-Client-Session -> Guest B with different X-Client-Session gets 403
    cid_a = str(uuid.uuid4())
    cid_b = str(uuid.uuid4())
    guest_att = client.post(
        f"/api/exams/{exam_id}/attempts",
        headers={"X-Client-Session": cid_a},
    ).json()["attempt_id"]

    for h in ({"X-Client-Session": cid_b}, {}):
        assert client.get(f"/api/exam-attempts/{guest_att}", headers=h).status_code == 403
        assert (
            client.patch(
                f"/api/exam-attempts/{guest_att}",
                headers=h,
                json={"answers": {}, "flagged_ids": [], "time_spent_seconds": 1},
            ).status_code
            == 403
        )
        assert client.post(f"/api/exam-attempts/{guest_att}/submit", headers=h).status_code == 403

    # Guest A can read, patch, and submit their own attempt
    assert client.get(f"/api/exam-attempts/{guest_att}", headers={"X-Client-Session": cid_a}).status_code == 200
    assert (
        client.post(f"/api/exam-attempts/{guest_att}/submit", headers={"X-Client-Session": cid_a}).status_code
        == 200
    )


# ---------------------------------------------------------------------------
# Probe 4: Seed Data Mathematical & Lab-Preset Cross-Check
# ---------------------------------------------------------------------------


def test_all_seeded_lab_presets_match_frontend_lab_props_and_geometry_solver(db_session):
    from app.geometry_parser import solve_geometry_problem
    from app.models import Exam, ExamQuestion, Lesson
    from app.services.exam_grader import grade_question

    exams = db_session.query(Exam).all()
    assert len(exams) >= 9

    lesson_map = {l.id: l for l in db_session.query(Lesson).all()}
    questions = db_session.query(ExamQuestion).all()
    assert len(questions) > 0

    for q in questions:
        # Verify short_answer accepted strings actually grade as correct
        if q.question_type == "short_answer":
            for acc in q.correct_answer_json.get("accepted", []):
                earned, ok = grade_question(q, {"text": str(acc)})
                assert ok and math.isclose(earned, q.points, abs_tol=1e-6), (
                    f"{q.id} accepted={acc!r} failed grade_question"
                )

        if q.lab_sim_type is not None:
            assert q.lab_sim_type in LAB_TS_ACCEPTED_KEYS, (
                f"Unknown lab_sim_type {q.lab_sim_type!r} on {q.id}"
            )
            allowed_keys = LAB_TS_ACCEPTED_KEYS[q.lab_sim_type]
            preset = q.lab_preset_json or {}
            assert isinstance(preset, dict) and len(preset) > 0, f"Empty preset on {q.id}"
            unknown_keys = set(preset.keys()) - allowed_keys
            assert not unknown_keys, (
                f"Question {q.id} ({q.lab_sim_type}) has lab_preset_json keys {sorted(unknown_keys)} "
                f"not accepted by frontend TS Lab component (allowed: {sorted(allowed_keys)})"
            )

            if q.lab_lesson_id is not None:
                lesson = lesson_map.get(q.lab_lesson_id)
                assert lesson is not None, f"{q.id} references missing lesson {q.lab_lesson_id}"
                assert lesson.sim_type == q.lab_sim_type, (
                    f"{q.id} sim_type {q.lab_sim_type} != lesson {lesson.id} sim_type {lesson.sim_type}"
                )

            if q.lab_sim_type == "geometry_3d":
                parsed = solve_geometry_problem(preset["problemText"])
                assert len(parsed.vertices) >= 4
                assert len(parsed.edges) >= 4
