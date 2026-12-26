"""Comprehensive Phase 1 security regression test suite (V1–V21, V24)."""

from __future__ import annotations

import base64
import json
import time
import uuid
from datetime import timedelta
from unittest.mock import MagicMock, patch

import jwt
import pytest
from fastapi.testclient import TestClient

from app.models import (
    AuditLog,
    CommunityResource,
    Exam,
    ExamAttempt,
    LessonResource,
    OAuthReplayToken,
    SavedSimulation,
    User,
)
from app.security import reset_rate_limits
from app.services import auth_service, storage_service
from app.utils.time import utc_now


@pytest.fixture(autouse=True)
def _clean_rate_limits():
    reset_rate_limits()
    yield
    reset_rate_limits()


def _create_db_user(db_session, *, email: str | None = None, role: str = "student", full_name: str = "Sec User") -> tuple[User, dict]:
    uid = f"usr-sec-{uuid.uuid4().hex[:10]}"
    user = User(
        id=uid,
        email=email or f"sec-{uuid.uuid4().hex[:8]}@sagedawn.local",
        full_name=full_name,
        role=role,
        grade=12,
        school="THPT Test",
        province="Hà Nội",
        auth_provider="google",
        is_active=True,
        onboarding_completed=True,
        token_version=0,
        created_at=utc_now(),
        last_login_at=utc_now(),
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    tok = auth_service.create_access_token(user)
    return user, {"Authorization": f"Bearer {tok}"}


# ---------------------------------------------------------------------------
# V1 & V16: Geometry safe AST evaluator, RCE/DoS rejection, sanitized 422
# ---------------------------------------------------------------------------
def test_v1_geometry_blocks_sympify_rce_and_dos(client: TestClient, monkeypatch):
    from app import geometry_parser

    # Direct AST evaluator probes
    dangerous = [
        "__import__('os').system('echo pwn')",
        "open('/etc/passwd').read()",
        "eval('1+1')",
        "a**999",
        "9**9**9",
        "(a**4)**4",
        "a" * 80,
        "foo_bar",
        "sin(a)",
    ]
    for bad in dangerous:
        with pytest.raises(ValueError):
            geometry_parser._parse_math_expr(bad)

    # Valid mathematical expressions still evaluate cleanly
    assert "sqrt(2)" in str(geometry_parser._parse_math_expr("a*sqrt(2)"))
    assert str(geometry_parser._parse_math_expr("2a")) == "2*a"
    assert "sqrt(3)" in str(geometry_parser._parse_math_expr("a√3/2"))

    # Mocked Gemini prompt injection returning malicious height_expr -> sanitized 422
    injected_spec = geometry_parser.GeometryExtractionSpec(
        solid_kind="pyramid_quad",
        solid_name="Test",
        base_shape="square",
        base_vertices=["A", "B", "C", "D"],
        top_vertices=["S"],
        altitude_foot_type="vertex",
        altitude_foot_ref=["A"],
        height_expr="__import__('os').system('id')",
        base_a_expr="a",
        base_b_expr="a",
    )
    monkeypatch.setattr(geometry_parser, "gemini_extract_spec", lambda _text: injected_spec)
    resp = client.post(
        "/api/geometry/parse",
        json={"problem_text": "Cho hình chóp S.ABCD có đáy hình vuông cạnh a."},
    )
    assert resp.status_code == 422
    body = resp.json()
    assert body["code"] == "geometry_parse_error"
    assert "__import__" not in body["detail"]
    assert "Traceback" not in body["detail"]

    # DoS exponent via mocked Gemini -> sanitized 422
    dos_spec = injected_spec.model_copy(update={"height_expr": "9**9**9"})
    monkeypatch.setattr(geometry_parser, "gemini_extract_spec", lambda _text: dos_spec)
    resp_dos = client.post(
        "/api/geometry/parse",
        json={"problem_text": "Cho hình chóp S.ABCD có đáy hình vuông cạnh a."},
    )
    assert resp_dos.status_code == 422
    assert resp_dos.json()["code"] == "geometry_parse_error"


# ---------------------------------------------------------------------------
# V2, V6, V14, V17: OAuth CSRF, DB replay, email_verified, fragment redirect
# ---------------------------------------------------------------------------
def test_v2_v6_v14_v17_oauth_csrf_replay_email_verified_and_fragment(client: TestClient, db_session, monkeypatch):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-cid.apps.googleusercontent.com")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "test-csecret")
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")

    state_tok = auth_service.create_oauth_state_token()
    nonce = auth_service.decode_token(state_tok, expected_type="oauth_state")["nonce"]

    # Missing sagedawn_oauth_state cookie MUST fail with 401 (fixes empty-cookie Login CSRF bypass)
    client.cookies.clear()
    missing_cookie_resp = client.get(
        "/api/auth/google/callback",
        params={"code": "abc", "state": state_tok},
        follow_redirects=False,
    )
    assert missing_cookie_resp.status_code == 401

    # Mismatched cookie -> 401
    client.cookies.clear()
    client.cookies.set("sagedawn_oauth_state", "wrong")
    bad_cookie_resp = client.get(
        "/api/auth/google/callback",
        params={"code": "abc", "state": state_tok},
        follow_redirects=False,
    )
    assert bad_cookie_resp.status_code == 401

    # Unverified Google email in exchange_google_code -> 401
    token_resp = MagicMock(status_code=200)
    token_resp.json.return_value = {"access_token": "tok"}
    unverified_userinfo = MagicMock(status_code=200)
    unverified_userinfo.json.return_value = {
        "sub": f"gsub-{uuid.uuid4().hex[:8]}",
        "email": f"unv-{uuid.uuid4().hex[:8]}@gmail.com",
        "email_verified": False,
        "name": "Unverified",
    }
    with patch("app.services.auth_service.httpx.Client") as mock_http:
        inst = mock_http.return_value.__enter__.return_value
        inst.post.return_value = token_resp
        inst.get.return_value = unverified_userinfo
        client.cookies.clear()
        client.cookies.set("sagedawn_oauth_state", nonce)
        unv_resp = client.get(
            "/api/auth/google/callback",
            params={"code": "valid", "state": state_tok},
            follow_redirects=False,
        )
        assert unv_resp.status_code == 401

    # Verify nonce persisted in DB table oauth_replay_tokens and blocks replay
    assert db_session.query(OAuthReplayToken).filter(OAuthReplayToken.kind == "state_nonce").count() >= 1
    client.cookies.clear()
    client.cookies.set("sagedawn_oauth_state", nonce)
    replay_resp = client.get(
        "/api/auth/google/callback",
        params={"code": "valid", "state": state_tok},
        follow_redirects=False,
    )
    assert replay_resp.status_code == 401
    client.cookies.clear()

    # Unverified Google ID token -> 401 (no raw exception leak)
    with patch("app.services.auth_service.google_id_token.verify_oauth2_token") as mock_ver:
        mock_ver.return_value = {"email": "x@gmail.com", "email_verified": "false"}
        with pytest.raises(Exception) as exc_info:
            auth_service.verify_google_id_token("dummy-id-token")
        assert getattr(exc_info.value, "status_code", None) == 401

    with patch("app.services.auth_service.google_id_token.verify_oauth2_token", side_effect=RuntimeError("SECRET_INTERNAL_STACK")):
        id_resp = client.post("/api/auth/google/token", json={"id_token": "0123456789invalid"})
        assert id_resp.status_code == 401
        assert "SECRET_INTERNAL_STACK" not in id_resp.text

    # Verified Google login redirects using URL fragment (#oauth_code=)
    state_tok_2 = auth_service.create_oauth_state_token()
    nonce_2 = auth_service.decode_token(state_tok_2, expected_type="oauth_state")["nonce"]
    verified_userinfo = MagicMock(status_code=200)
    verified_userinfo.json.return_value = {
        "sub": f"gsub-{uuid.uuid4().hex[:8]}",
        "email": f"ver-{uuid.uuid4().hex[:8]}@gmail.com",
        "email_verified": True,
        "name": "Verified User",
    }
    with patch("app.services.auth_service.httpx.Client") as mock_http:
        inst = mock_http.return_value.__enter__.return_value
        inst.post.return_value = token_resp
        inst.get.return_value = verified_userinfo
        client.cookies.clear()
        client.cookies.set("sagedawn_oauth_state", nonce_2)
        ok_resp = client.get(
            "/api/auth/google/callback",
            params={"code": "valid", "state": state_tok_2},
            follow_redirects=False,
        )
        assert ok_resp.status_code == 302
        loc = ok_resp.headers["location"]
        assert loc.startswith("https://sagedawn-edu.vercel.app/#oauth_code=")
        assert "?oauth_code=" not in loc
    client.cookies.clear()


# ---------------------------------------------------------------------------
# V3: POST /api/lessons RBAC
# ---------------------------------------------------------------------------
def test_v3_post_lessons_requires_admin(client: TestClient, db_session):
    payload = {
        "subject_id": "physics",
        "grade": 11,
        "book_series": "KNTT",
        "chapter": "Chương Bảo Mật",
        "title": "Bài Học Thử Nghiệm RBAC",
        "summary": "Summary",
        "sim_type": "none",
        "theory_markdown": "# Test",
    }
    assert client.post("/api/lessons", json=payload).status_code == 401

    _, stu_h = _create_db_user(db_session, role="student")
    assert client.post("/api/lessons", headers=stu_h, json=payload).status_code == 403

    _, tch_h = _create_db_user(db_session, role="teacher")
    assert client.post("/api/lessons", headers=tch_h, json=payload).status_code == 403

    _, adm_h = _create_db_user(db_session, role="admin")
    ok = client.post("/api/lessons", headers=adm_h, json=payload)
    assert ok.status_code == 201
    lesson_id = ok.json()["id"]
    assert client.delete(f"/api/admin/lessons/{lesson_id}", headers=adm_h).status_code == 200


# ---------------------------------------------------------------------------
# V4: DB Refresh rotation, reuse detection, no JSON refresh_token, CSRF, logout
# ---------------------------------------------------------------------------
def test_v4_refresh_cookie_rotation_reuse_csrf_and_logout(client: TestClient, db_session):
    email = f"rot-{uuid.uuid4().hex[:8]}@sagedawn.local"
    resp = client.post("/api/auth/dev-login", json={"email": email, "full_name": "Rotator"})
    assert resp.status_code == 200
    body = resp.json()
    assert "refresh_token" not in body
    assert body["csrf_token"]
    rt_1 = resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf_1 = resp.cookies.get(auth_service.CSRF_COOKIE_NAME)
    assert rt_1 and csrf_1 == body["csrf_token"]
    assert "httponly" in resp.headers.get("set-cookie", "").lower()

    # Missing CSRF header -> 403
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_1)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_1)
    no_csrf = client.post("/api/auth/refresh")
    assert no_csrf.status_code == 403

    # Wrong Origin -> 403
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_1)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_1)
    bad_origin = client.post(
        "/api/auth/refresh",
        headers={"Origin": "https://evil.example", "X-CSRF-Token": csrf_1},
    )
    assert bad_origin.status_code == 403

    # Valid rotation -> new cookie & token
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_1)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_1)
    rot_resp = client.post(
        "/api/auth/refresh",
        headers={"Origin": "http://localhost:5173", "X-CSRF-Token": csrf_1},
    )
    assert rot_resp.status_code == 200
    rot_body = rot_resp.json()
    assert "refresh_token" not in rot_body
    rt_2 = rot_resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf_2 = rot_resp.cookies.get(auth_service.CSRF_COOKIE_NAME)
    assert rt_2 and rt_2 != rt_1

    # Replaying old rt_1 -> 401 AND revokes entire family (so rt_2 also fails!)
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_1)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_1)
    reuse_resp = client.post(
        "/api/auth/refresh",
        headers={"X-CSRF-Token": csrf_1},
    )
    assert reuse_resp.status_code == 401

    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_2)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_2)
    after_revoke = client.post(
        "/api/auth/refresh",
        headers={"X-CSRF-Token": csrf_2},
    )
    assert after_revoke.status_code == 401

    # Logout revokes refresh family and clears cookies
    client.cookies.clear()
    login_2 = client.post("/api/auth/dev-login", json={"email": email, "full_name": "Rotator"})
    rt_3 = login_2.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf_3 = login_2.cookies.get(auth_service.CSRF_COOKIE_NAME)
    access_3 = login_2.json()["access_token"]

    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_3)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_3)
    out_resp = client.post(
        "/api/auth/logout",
        headers={"Authorization": f"Bearer {access_3}", "X-CSRF-Token": csrf_3},
        json={"all_devices": True},
    )
    assert out_resp.status_code == 200
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {access_3}"}).status_code == 401
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt_3)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_3)
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"X-CSRF-Token": csrf_3},
        ).status_code
        == 401
    )
    client.cookies.clear()


# ---------------------------------------------------------------------------
# V5: Fail-closed Dev Login & no ADMIN_EMAILS auto-escalation via dev-login
# ---------------------------------------------------------------------------
def test_v5_dev_login_fail_closed_and_cannot_grant_admin(client: TestClient, db_session, monkeypatch):
    # Unset DEV_AUTH_ENABLED in development -> MUST be False!
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.delenv("DEV_AUTH_ENABLED", raising=False)
    assert auth_service.is_dev_auth_enabled() is False
    assert client.post("/api/auth/dev-login", json={"email": "x@sagedawn.local"}).status_code == 403

    # Production even with DEV_AUTH_ENABLED=true -> MUST be False!
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("DEV_AUTH_ENABLED", "true")
    monkeypatch.setenv("JWT_SECRET_KEY", "x" * 40)
    assert auth_service.is_dev_auth_enabled() is False
    assert client.post("/api/auth/dev-login", json={"email": "x@sagedawn.local"}).status_code == 403

    # Even in dev with DEV_AUTH_ENABLED=true, ADMIN_EMAILS email NEVER gets admin via dev-login
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("DEV_AUTH_ENABLED", "true")
    monkeypatch.setenv("ADMIN_EMAILS", "bootstrap-admin@example.org")
    dev_admin_try = client.post(
        "/api/auth/dev-login",
        json={"email": "bootstrap-admin@example.org", "role": "teacher"},
    )
    assert dev_admin_try.status_code == 200
    assert dev_admin_try.json()["user"]["role"] == "student"

    # Existing DB admin cannot log in via dev-login
    adm_user, _ = _create_db_user(db_session, email="existing-admin@example.org", role="admin")
    assert (
        client.post("/api/auth/dev-login", json={"email": adm_user.email}).status_code
        == 403
    )


# ---------------------------------------------------------------------------
# V7: Orphan records fail closed on resources, simulations, exam-attempts
# ---------------------------------------------------------------------------
def test_v7_orphan_records_fail_closed(client: TestClient, db_session):
    _, stu_h = _create_db_user(db_session, role="student")
    _, adm_h = _create_db_user(db_session, role="admin")
    exam = db_session.query(Exam).filter(Exam.is_published.is_(True)).first()
    assert exam is not None

    orphan_res = LessonResource(
        id=f"res-orph-{uuid.uuid4().hex[:8]}",
        lesson_id="phys-10-kntt-1",
        user_id=None,
        client_session_id=None,
        is_system=False,
        resource_type="note",
        title="Orphan Note",
        content="secret",
    )
    orphan_sim = SavedSimulation(
        id=f"sim-orph-{uuid.uuid4().hex[:8]}",
        lesson_id="phys-10-kntt-1",
        user_id=None,
        client_session_id=None,
        is_system=False,
        sim_type="projectile_drag",
        title="Orphan Sim",
        author_role="student",
        description="",
        params_json={},
    )
    orphan_att = ExamAttempt(
        id=f"eatt-orph-{uuid.uuid4().hex[:8]}",
        exam_id=exam.id,
        user_id=None,
        client_session_id=None,
        mode="timed_mock",
        status="in_progress",
        answers_json={},
        flagged_ids_json=[],
        max_score=10.0,
    )
    db_session.add_all([orphan_res, orphan_sim, orphan_att])
    db_session.commit()

    # Anonymous (no header) AND student -> 403
    for hdrs in ({}, stu_h):
        assert client.delete(f"/api/resources/{orphan_res.id}", headers=hdrs).status_code == 403
        assert client.delete(f"/api/simulations/{orphan_sim.id}", headers=hdrs).status_code == 403
        assert client.get(f"/api/exam-attempts/{orphan_att.id}", headers=hdrs).status_code == 403
        assert client.patch(f"/api/exam-attempts/{orphan_att.id}", headers=hdrs, json={"answers": {}}).status_code == 403
        assert client.post(f"/api/exam-attempts/{orphan_att.id}/submit", headers=hdrs).status_code == 403

    # Admin can clean up orphan records
    assert client.delete(f"/api/resources/{orphan_res.id}", headers=adm_h).status_code == 200
    assert client.delete(f"/api/simulations/{orphan_sim.id}", headers=adm_h).status_code == 200
    assert client.get(f"/api/exam-attempts/{orphan_att.id}", headers=adm_h).status_code == 200


# ---------------------------------------------------------------------------
# V8 & V9 & V10: IDOR, remix unpublished, attachment URL, magic bytes, 5MB cap
# ---------------------------------------------------------------------------
def test_v8_v9_v10_community_idor_uploads_and_magic_bytes(client: TestClient, db_session, test_tmp_dir):
    victim, victim_h = _create_db_user(db_session, role="student")
    attacker, attacker_h = _create_db_user(db_session, role="student")
    _, adm_h = _create_db_user(db_session, role="admin")

    # V8: Attacker tries to link victim's private simulation -> 403
    priv_sim = client.post(
        "/api/simulations",
        headers=victim_h,
        json={"lesson_id": "phys-10-kntt-1", "sim_type": "projectile_drag", "title": "Private", "params_json": {"secret": 42}},
    )
    assert priv_sim.status_code == 201
    idor_resp = client.post(
        "/api/community/resources",
        headers=attacker_h,
        json={
            "title": "Steal Sim",
            "resource_kind": "lab_preset",
            "subject_id": "physics",
            "grade": 10,
            "linked_simulation_id": priv_sim.json()["id"],
        },
    )
    assert idor_resp.status_code == 403

    # V8: Remix unpublished exam -> 403
    unpub_exam = Exam(
        id=f"exam-unpub-{uuid.uuid4().hex[:8]}",
        slug=f"unpub-{uuid.uuid4().hex[:8]}",
        title="Secret Draft Exam",
        subject_id="math",
        grade=12,
        is_published=False,
        author_id=victim.id,
        source_type="community",
    )
    db_session.add(unpub_exam)
    db_session.flush()
    pub_res = CommunityResource(
        id=f"cres-unpub-{uuid.uuid4().hex[:8]}",
        slug=f"cres-unpub-{uuid.uuid4().hex[:8]}",
        title="Links Unpublished Exam",
        resource_kind="exam",
        subject_id="math",
        grade=12,
        author_id=victim.id,
        linked_exam_id=unpub_exam.id,
        is_published=True,
    )
    db_session.add(pub_res)
    db_session.commit()
    assert client.post(f"/api/community/resources/{pub_res.id}/remix", headers=attacker_h).status_code == 403

    # V9: Unsafe attachment_url rejected
    for bad_url in ("javascript:alert(1)", "data:text/html,<script>", "/uploads/community/../../etc/passwd", "/uploads/lessons/x.pdf"):
        bad_pub = client.post(
            "/api/community/resources",
            headers=attacker_h,
            json={"title": "Bad URL", "resource_kind": "document", "subject_id": "math", "grade": 12, "attachment_url": bad_url},
        )
        assert bad_pub.status_code == 422, f"Expected 422 for {bad_url}, got {bad_pub.status_code}"

    # V10: Unauthenticated lesson file upload -> 401
    png_bytes = b"\x89PNG\r\n\x1a\n" + b"\x00" * 32
    anon_upload = client.post(
        "/api/lessons/phys-10-kntt-1/resources",
        data={"resource_type": "file", "title": "Anon File"},
        files={"file": ("note.png", png_bytes, "image/png")},
    )
    assert anon_upload.status_code == 401

    # V10: Avatar upload > 5 MB -> 413
    oversized = b"\x89PNG\r\n\x1a\n" + b"\x00" * (5 * 1024 * 1024 + 10)
    big_avatar = client.post(
        "/api/users/me/media",
        headers=victim_h,
        data={"kind": "avatar"},
        files={"file": ("big.png", oversized, "image/png")},
    )
    assert big_avatar.status_code == 413

    # V9: Spoofed .png containing <script> -> 400
    spoof_png = client.post(
        "/api/community/upload",
        headers=victim_h,
        files={"file": ("evil.png", b"<script>alert(1)</script>", "image/png")},
    )
    assert spoof_png.status_code == 400

    # V9: Spoofed .txt containing <script> -> 400
    spoof_txt = client.post(
        "/api/community/upload",
        headers=victim_h,
        files={"file": ("evil.txt", b"<html><script>alert(1)</script></html>", "text/plain")},
    )
    assert spoof_txt.status_code == 400

    # V9: Client Content-Type: text/html ignored on valid PNG upload
    valid_up = client.post(
        "/api/community/upload",
        headers=victim_h,
        files={"file": ("ok.png", png_bytes, "text/html")},
    )
    assert valid_up.status_code == 201
    assert valid_up.json()["mime_type"] == "image/png"
    shared_url = valid_up.json()["file_url"]
    shared_disk_path = test_tmp_dir / "uploads" / shared_url[len("/uploads/"):]
    assert shared_disk_path.exists()

    # V9: Refcounted admin delete preserves shared file & phys_diag protection
    r1 = CommunityResource(
        id=f"cres-ref1-{uuid.uuid4().hex[:6]}",
        slug=f"ref1-{uuid.uuid4().hex[:6]}",
        title="Ref1",
        resource_kind="document",
        subject_id="math",
        grade=12,
        attachment_url=shared_url,
        is_published=True,
    )
    r2 = CommunityResource(
        id=f"cres-ref2-{uuid.uuid4().hex[:6]}",
        slug=f"ref2-{uuid.uuid4().hex[:6]}",
        title="Ref2",
        resource_kind="document",
        subject_id="math",
        grade=12,
        attachment_url=shared_url,
        is_published=True,
    )
    db_session.add_all([r1, r2])
    db_session.commit()

    assert client.delete(f"/api/admin/community/resources/{r1.id}", headers=adm_h).status_code == 200
    assert shared_disk_path.exists(), "Shared file must NOT be deleted while refcount > 0"
    assert client.delete(f"/api/admin/community/resources/{r2.id}", headers=adm_h).status_code == 200
    assert not shared_disk_path.exists(), "Unreferenced file should be cleaned up once refcount == 0"

    # Protect /uploads/phys_diag/
    diag_dir = test_tmp_dir / "uploads" / "phys_diag"
    diag_dir.mkdir(parents=True, exist_ok=True)
    diag_file = diag_dir / "keep.svg"
    diag_file.write_text("<svg/>", encoding="utf-8")
    storage_service.delete_stored_file("/uploads/phys_diag/keep.svg")
    assert diag_file.exists()


# ---------------------------------------------------------------------------
# V11: Admin email rename block, audit_logs, ban revokes tokens
# ---------------------------------------------------------------------------
def test_v11_admin_email_rename_audit_log_and_ban_revocation(client: TestClient, db_session, monkeypatch):
    monkeypatch.setenv("ADMIN_EMAILS", "super-owner@example.org")
    adm, adm_h = _create_db_user(db_session, email="super-owner@example.org", role="admin")
    victim_login = client.post("/api/auth/dev-login", json={"email": f"banme-{uuid.uuid4().hex[:8]}@sagedawn.local"})
    victim_id = victim_login.json()["user"]["id"]
    victim_access = victim_login.json()["access_token"]
    victim_rt = victim_login.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    victim_csrf = victim_login.cookies.get(auth_service.CSRF_COOKIE_NAME)

    # Renaming victim to ADMIN_EMAILS address MUST fail with 403
    rename_resp = client.patch(
        f"/api/admin/users/{victim_id}",
        headers=adm_h,
        json={"email": "super-owner@example.org"},
    )
    assert rename_resp.status_code == 403

    # Banning victim writes audit_logs, bumps token_version, revokes refresh tokens & blocks access JWT
    ban_resp = client.post(
        f"/api/admin/users/{victim_id}/ban",
        headers=adm_h,
        json={"reason": "Testing revocation"},
    )
    assert ban_resp.status_code == 200
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {victim_access}"}).status_code == 401
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, victim_rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, victim_csrf)
    ref_after_ban = client.post(
        "/api/auth/refresh",
        headers={"X-CSRF-Token": victim_csrf},
    )
    client.cookies.clear()
    assert ref_after_ban.status_code in (401, 403)
    assert (
        db_session.query(AuditLog)
        .filter(AuditLog.actor_user_id == adm.id, AuditLog.action == "user.ban", AuditLog.target_id == victim_id)
        .count()
        == 1
    )


# ---------------------------------------------------------------------------
# V12: Claim guest data UUID & header match
# ---------------------------------------------------------------------------
def test_v12_claim_guest_data_validation(client: TestClient, db_session):
    _, hdrs = _create_db_user(db_session, role="student")
    # Invalid UUID format -> 400
    assert (
        client.post("/api/auth/claim-guest-data", headers={**hdrs, "X-Client-Session": "not-a-uuid"}).status_code
        == 400
    )
    # Body mismatch against header -> 403
    cid_a = str(uuid.uuid4())
    cid_b = str(uuid.uuid4())
    assert (
        client.post(
            "/api/auth/claim-guest-data",
            headers={**hdrs, "X-Client-Session": cid_a},
            json={"client_session_id": cid_b},
        ).status_code
        == 403
    )
    # Body without header -> 403
    assert (
        client.post("/api/auth/claim-guest-data", headers=hdrs, json={"client_session_id": cid_a}).status_code
        == 403
    )


# ---------------------------------------------------------------------------
# V13: Rate limit, security headers, Cache-Control, CORS, body limit, /uploads
# ---------------------------------------------------------------------------
def test_v13_headers_rate_limit_cors_body_limit_and_uploads(client: TestClient, db_session, test_tmp_dir):
    _, hdrs = _create_db_user(db_session, role="student")
    me_resp = client.get("/api/auth/me", headers=hdrs)
    assert me_resp.headers.get("x-content-type-options") == "nosniff"
    assert me_resp.headers.get("referrer-policy") == "strict-origin-when-cross-origin"
    assert me_resp.headers.get("x-frame-options") == "DENY"
    assert "no-store" in me_resp.headers.get("cache-control", "")

    lesson_auth_resp = client.get("/api/lessons", headers=hdrs)
    assert "no-store" in lesson_auth_resp.headers.get("cache-control", "")

    # CORS preflight exposes explicit methods/headers (no wildcard)
    preflight = client.options(
        "/api/auth/me",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "PATCH",
            "Access-Control-Request-Headers": "X-CSRF-Token",
        },
    )
    assert preflight.status_code == 200
    assert preflight.headers.get("access-control-allow-origin") == "http://localhost:5173"
    assert "*" not in preflight.headers.get("access-control-allow-methods", "")

    # Body size limit on JSON endpoint (> 2 MB) -> 413
    huge_payload = {"problem_text": "a" * (2 * 1024 * 1024 + 100)}
    big_resp = client.post("/api/geometry/parse", json=huge_payload)
    assert big_resp.status_code == 413

    # Rate limit on /api/geometry/parse (10/min) -> 11th returns 429 + Retry-After
    reset_rate_limits()
    statuses = [
        client.post("/api/geometry/parse", json={"problem_text": "Cho hình chóp S.ABCD đáy hình vuông cạnh a."}).status_code
        for _ in range(11)
    ]
    assert 429 in statuses
    last = client.post("/api/geometry/parse", json={"problem_text": "Cho hình chóp S.ABCD đáy hình vuông cạnh a."})
    assert last.status_code == 429
    assert int(last.headers.get("retry-after", "0")) >= 1

    # /uploads headers: .md attachment, .pdf sandbox CSP
    comm_dir = test_tmp_dir / "uploads" / "community"
    comm_dir.mkdir(parents=True, exist_ok=True)
    (comm_dir / "sample_test.md").write_text("# hello", encoding="utf-8")
    (comm_dir / "sample_test.pdf").write_bytes(b"%PDF-1.4\n%test")
    md_resp = client.get("/uploads/community/sample_test.md")
    assert md_resp.headers.get("x-content-type-options") == "nosniff"
    assert "attachment" in md_resp.headers.get("content-disposition", "")
    pdf_resp = client.get("/uploads/community/sample_test.pdf")
    assert "sandbox" in pdf_resp.headers.get("content-security-policy", "")


# ---------------------------------------------------------------------------
# V15 & V18 & V19 & V21: Role tampering, JWT hardening, Leaderboard PII, Timer
# ---------------------------------------------------------------------------
def test_v15_role_tampering_and_author_role_spoofing(client: TestClient, db_session):
    _, stu_h = _create_db_user(db_session, role="student")
    # Self-switching role student -> teacher rejected with 403
    assert client.patch("/api/auth/me", headers=stu_h, json={"role": "teacher"}).status_code == 403
    assert client.patch("/api/users/me", headers=stu_h, json={"role": "teacher"}).status_code == 403
    assert client.patch("/api/auth/me", headers=stu_h, json={"role": "admin"}).status_code == 422

    # Simulation author_role spoofed as "teacher" by student is ignored
    sim_resp = client.post(
        "/api/simulations",
        headers=stu_h,
        json={"lesson_id": "phys-10-kntt-1", "sim_type": "projectile_drag", "title": "Spoof", "author_role": "teacher"},
    )
    assert sim_resp.status_code == 201
    assert sim_resp.json()["author_role"] == "student"


def test_v18_jwt_alg_none_and_prod_secret_length(client: TestClient, monkeypatch):
    header = base64.urlsafe_b64encode(json.dumps({"alg": "none", "typ": "JWT"}).encode()).rstrip(b"=").decode()
    body = base64.urlsafe_b64encode(json.dumps({"sub": "usr-fake", "type": "access", "exp": int(time.time()) + 300}).encode()).rstrip(b"=").decode()
    none_jwt = f"{header}.{body}."
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {none_jwt}"}).status_code == 401

    wrong_aud = jwt.encode(
        {"sub": "usr-fake", "type": "access", "iss": auth_service.JWT_ISSUER, "aud": "wrong-aud", "iat": int(time.time()), "exp": int(time.time()) + 300},
        auth_service.get_jwt_secret(),
        algorithm="HS256",
    )
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {wrong_aud}"}).status_code == 401

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("JWT_SECRET_KEY", "short-secret-under-32")
    with pytest.raises(RuntimeError):
        auth_service.get_jwt_secret()


def test_v19_leaderboard_minimizes_public_pii(client: TestClient, db_session):
    u, _ = _create_db_user(db_session, role="student", full_name="PII Test Student")
    anon_lb = client.get("/api/users/leaderboard")
    assert anon_lb.status_code == 200
    entries = anon_lb.json()["entries"]
    found = [e for e in entries if e["full_name"] == "PII Test Student"]
    assert len(found) == 1
    assert found[0]["user_id"].startswith("pub-")
    assert found[0]["user_id"] != u.id
    assert found[0]["school"] is None
    assert found[0]["province"] is None


def test_v21_timed_mock_server_deadline_enforced(client: TestClient, db_session):
    _, hdrs = _create_db_user(db_session, role="student")
    exam = db_session.query(Exam).filter(Exam.is_published.is_(True)).first()
    assert exam is not None
    start = client.post(f"/api/exams/{exam.id}/attempts", headers=hdrs, json={"mode": "timed_mock", "force_new": True})
    assert start.status_code == 200
    att_id = start.json()["attempt_id"]

    # Backdate started_at past duration + 60s grace
    att = db_session.query(ExamAttempt).filter(ExamAttempt.id == att_id).first()
    att.started_at = utc_now() - timedelta(minutes=exam.duration_minutes + 5)
    db_session.commit()

    # Draft save rejected with 409
    save_late = client.patch(
        f"/api/exam-attempts/{att_id}",
        headers=hdrs,
        json={"answers": {}, "flagged_ids": [], "time_spent_seconds": 0},
    )
    assert save_late.status_code == 409

    # Resume reports remaining_seconds == 0 (ignores spoofed time_spent_seconds=0)
    det = client.get(f"/api/exam-attempts/{att_id}", headers=hdrs)
    assert det.status_code == 200
    assert det.json()["remaining_seconds"] == 0


def test_v24_sqlite_fk_pragma_prod_seed_and_s3_guards(db_session, monkeypatch, tmp_path):
    from sqlalchemy import create_engine, text
    from sqlalchemy.orm import sessionmaker
    from app.database import Base, engine as app_engine
    from app.community_seed import STARTER_USERS, seed_community
    from app.seed import _seed_core_curriculum

    # 1. SQLite PRAGMA foreign_keys=ON active on app engine
    if app_engine.dialect.name == "sqlite":
        with app_engine.connect() as conn:
            assert conn.execute(text("PRAGMA foreign_keys")).scalar() == 1

    # 2. community_seed skips creating dev STARTER_USERS when APP_ENV=production
    prod_db = tmp_path / "prod_seed_check.db"
    prod_engine = create_engine(f"sqlite:///{prod_db.as_posix()}", future=True)
    Base.metadata.create_all(bind=prod_engine)
    ProdSession = sessionmaker(bind=prod_engine, future=True)
    monkeypatch.setenv("APP_ENV", "production")
    with ProdSession() as s:
        _seed_core_curriculum(s, force=False)
        seed_community(s, force=False)
        starter_ids = [u["id"] for u in STARTER_USERS]
        assert s.query(User).filter(User.id.in_(starter_ids)).count() == 0
        assert s.query(CommunityResource).count() > 0
    prod_engine.dispose()

    # 3. S3 delete rejects traversal keys and non-HTTPS endpoint outside localhost
    monkeypatch.setenv("STORAGE_PROVIDER", "r2")
    monkeypatch.setenv("S3_ENDPOINT_URL", "http://insecure.example.com")
    monkeypatch.setenv("S3_BUCKET", "bucket")
    monkeypatch.setenv("S3_ACCESS_KEY_ID", "ak")
    monkeypatch.setenv("S3_SECRET_ACCESS_KEY", "sk")
    with pytest.raises(Exception) as exc_info:
        storage_service._get_s3_config()
    assert getattr(exc_info.value, "status_code", None) == 500

    monkeypatch.setenv("S3_ENDPOINT_URL", "https://safe.example.com")
    monkeypatch.setenv("S3_PUBLIC_BASE_URL", "https://cdn.example.com")
    with patch("app.services.storage_service.httpx.Client") as mock_http:
        storage_service.delete_stored_file("https://cdn.example.com/community/../../secret")
        assert not mock_http.called


# ---------------------------------------------------------------------------
# Section III.1: Teacher & Student blocked from /api/admin/* + Unauth 401
# ---------------------------------------------------------------------------
def test_section_iii_1_teacher_and_student_blocked_from_admin_and_anon_401(client: TestClient, db_session):
    _, stu_h = _create_db_user(db_session, role="student")
    _, tch_h = _create_db_user(db_session, role="teacher")

    admin_checks = [
        ("GET", "/api/admin/stats", None),
        ("GET", "/api/admin/users", None),
        ("POST", "/api/admin/users", {"email": "x@example.org", "full_name": "X", "role": "student"}),
        ("GET", "/api/admin/lessons", None),
        (
            "POST",
            "/api/admin/lessons",
            {
                "subject_id": "physics",
                "grade": 10,
                "book_series": "KNTT",
                "chapter": "C",
                "title": "Blocked Lesson",
                "summary": "",
                "sim_type": "none",
                "theory_markdown": "",
            },
        ),
        ("GET", "/api/admin/exams", None),
        ("GET", "/api/admin/community/resources", None),
        ("GET", "/api/admin/community/comments", None),
    ]
    for method, path, payload in admin_checks:
        assert client.request(method, path, json=payload).status_code == 401, f"anon {method} {path}"
        assert client.request(method, path, headers=stu_h, json=payload).status_code == 403, f"student {method} {path}"
        assert client.request(method, path, headers=tch_h, json=payload).status_code == 403, f"teacher {method} {path}"

    # Additional protected non-admin endpoints must return 401 when unauthenticated
    cid = str(uuid.uuid4())
    png_bytes = b"\x89PNG\r\n\x1a\n" + b"\x00" * 16
    assert client.get("/api/auth/me").status_code == 401
    assert client.patch("/api/auth/me", json={"full_name": "Anon"}).status_code == 401
    assert client.post("/api/auth/onboarding/skip").status_code == 401
    assert client.post("/api/auth/claim-guest-data", headers={"X-Client-Session": cid}).status_code == 401
    assert client.post("/api/exam-attempts/claim", headers={"X-Client-Session": cid}).status_code == 401
    assert (
        client.post(
            "/api/lessons",
            json={
                "subject_id": "physics",
                "grade": 10,
                "book_series": "KNTT",
                "chapter": "C",
                "title": "Anon Lesson",
                "summary": "",
                "sim_type": "none",
                "theory_markdown": "",
            },
        ).status_code
        == 401
    )
    assert (
        client.post(
            "/api/users/me/media",
            data={"kind": "avatar"},
            files={"file": ("a.png", png_bytes, "image/png")},
        ).status_code
        == 401
    )
    assert (
        client.post(
            "/api/community/upload",
            files={"file": ("a.png", png_bytes, "image/png")},
        ).status_code
        == 401
    )


# ---------------------------------------------------------------------------
# V4: Verify all Set-Cookie flags in development and production
# ---------------------------------------------------------------------------
def test_v4_cookie_flags_dev_and_production(client: TestClient, monkeypatch):
    from fastapi import Response

    dev_resp = client.post("/api/auth/dev-login", json={"email": f"flags-{uuid.uuid4().hex[:8]}@sagedawn.local"})
    assert dev_resp.status_code == 200
    set_cookies = dev_resp.headers.get_list("set-cookie")
    refresh_hdr = next((h for h in set_cookies if h.startswith(f"{auth_service.REFRESH_COOKIE_NAME}=")), "")
    csrf_hdr = next((h for h in set_cookies if h.startswith(f"{auth_service.CSRF_COOKIE_NAME}=")), "")
    assert "httponly" in refresh_hdr.lower()
    assert "samesite=lax" in refresh_hdr.lower()
    assert "path=/api/auth" in refresh_hdr.lower()
    assert "httponly" not in csrf_hdr.lower()
    assert "samesite=lax" in csrf_hdr.lower()
    assert "path=/" in csrf_hdr.lower()
    client.cookies.clear()

    # Production defaults Secure=True on both cookies
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("COOKIE_SECURE", raising=False)
    prod_resp = Response()
    auth_service.set_auth_cookies(prod_resp, "opaque-rt", "opaque-csrf")
    prod_cookies = [v.decode("latin-1").lower() for k, v in prod_resp.raw_headers if k.lower() == b"set-cookie"]
    assert len(prod_cookies) == 2
    for hdr in prod_cookies:
        assert "; secure" in hdr
        assert "samesite=lax" in hdr


# ---------------------------------------------------------------------------
# V11: Demoting an admin revokes active access JWT & refresh tokens + audits
# ---------------------------------------------------------------------------
def test_v11_admin_demotion_revokes_active_tokens_and_audits(client: TestClient, db_session, monkeypatch):
    monkeypatch.setenv("ADMIN_EMAILS", "root-owner@example.org")
    root_adm, root_h = _create_db_user(db_session, email="root-owner@example.org", role="admin")
    co_adm, co_h = _create_db_user(db_session, email=f"coadm-{uuid.uuid4().hex[:6]}@example.org", role="admin")
    raw_rt, csrf_tok = auth_service.issue_refresh_session(db_session, co_adm)
    initial_ver = co_adm.token_version or 0

    assert client.get("/api/admin/stats", headers=co_h).status_code == 200

    demote = client.patch(f"/api/admin/users/{co_adm.id}", headers=root_h, json={"role": "teacher"})
    assert demote.status_code == 200
    assert demote.json()["role"] == "teacher"

    db_session.refresh(co_adm)
    assert (co_adm.token_version or 0) > initial_ver
    assert client.get("/api/auth/me", headers=co_h).status_code == 401
    assert client.get("/api/admin/stats", headers=co_h).status_code == 401

    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, raw_rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf_tok)
    ref_resp = client.post("/api/auth/refresh", headers={"X-CSRF-Token": csrf_tok})
    client.cookies.clear()
    assert ref_resp.status_code == 401

    assert (
        db_session.query(AuditLog)
        .filter(AuditLog.actor_user_id == root_adm.id, AuditLog.action == "user.update", AuditLog.target_id == co_adm.id)
        .count()
        == 1
    )


# ---------------------------------------------------------------------------
# V16: Global unhandled 500 handler sanitizes exceptions without secret leaks
# ---------------------------------------------------------------------------
def test_v16_global_exception_handler_sanitizes_500_without_leak(monkeypatch):
    from app.main import app as fastapi_app

    secret_marker = "DB_PASSWORD_SUPER_SECRET_LEAK_XYZ"

    def _boom(_text: str) -> str:
        raise RuntimeError(secret_marker)

    monkeypatch.setattr("app.routers.lessons.normalize_vn", _boom)
    with TestClient(fastapi_app, raise_server_exceptions=False) as err_client:
        resp = err_client.get("/api/search", params={"q": "dao dong"})
    assert resp.status_code == 500
    body = resp.json()
    assert body["code"] == "internal_error"
    assert body.get("request_id")
    assert resp.headers.get("x-request-id") == body["request_id"]
    assert secret_marker not in resp.text
    assert "Traceback" not in resp.text


# ---------------------------------------------------------------------------
# V20: Bounded query string q, exam_draft.questions, and flagged_ids
# ---------------------------------------------------------------------------
def test_v20_bounded_search_questions_and_flagged_ids(client: TestClient, db_session):
    long_q = "a" * 121
    assert client.get("/api/search", params={"q": long_q}).status_code == 422
    assert client.get("/api/lessons", params={"q": long_q}).status_code == 422
    assert client.get("/api/exams", params={"q": long_q}).status_code == 422
    assert client.get("/api/community/resources", params={"q": long_q}).status_code == 422

    _, stu_h = _create_db_user(db_session, role="student")
    too_many_questions = [
        {"temp_id": f"q{i}", "sort_order": i, "question_type": "multiple_choice", "prompt_markdown": "Q?"}
        for i in range(151)
    ]
    bad_exam_draft = client.post(
        "/api/community/resources",
        headers=stu_h,
        json={
            "title": "Oversized Exam Draft",
            "resource_kind": "exam",
            "subject_id": "physics",
            "grade": 12,
            "exam_draft": {
                "title": "Too Many Questions",
                "subject_id": "physics",
                "grade": 12,
                "questions": too_many_questions,
            },
        },
    )
    assert bad_exam_draft.status_code == 422

    exam = db_session.query(Exam).filter(Exam.is_published.is_(True)).first()
    assert exam is not None
    att = client.post(f"/api/exams/{exam.id}/attempts", headers=stu_h, json={"force_new": True})
    assert att.status_code == 200
    att_id = att.json()["attempt_id"]
    bad_flags = client.patch(
        f"/api/exam-attempts/{att_id}",
        headers=stu_h,
        json={"flagged_ids": [f"f{i}" for i in range(201)]},
    )
    assert bad_flags.status_code == 422


