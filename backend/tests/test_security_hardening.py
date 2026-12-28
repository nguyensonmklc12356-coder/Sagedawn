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


@pytest.mark.parametrize(
    ("app_env", "cookie_secure", "should_pass", "expected_secure"),
    [
        # Required matrix
        ("production", "true", True, True),
        ("production", "false", False, None),
        ("production", None, True, True),
        ("staging", "true", True, True),
        ("staging", "false", False, None),
        ("prod", "false", False, None),
        ("development", "false", True, False),
        ("test", "false", True, False),
        ("local", "false", True, False),
        # Normalization & fail-closed edge cases
        ("Production", " False ", False, None),
        (" prod ", "0", False, None),
        ("staging", "no", False, None),
        ("production", "off", False, None),
        ("production", "maybe", False, None),
        ("production", "2", False, None),
        ("production", "", True, True),
        ("production", "   ", True, True),
        ("production", "1", True, True),
        ("production", "yes", True, True),
        ("production", "on", True, True),
        ("production", " true ", True, True),
        ("STAGING", "TRUE", True, True),
        ("staging", None, True, True),
        ("prod", None, True, True),
        ("development", None, True, False),
    ],
)
def test_cookie_secure_invariant_env_matrix(
    monkeypatch,
    app_env: str,
    cookie_secure: str | None,
    should_pass: bool,
    expected_secure: bool | None,
):
    monkeypatch.setenv("APP_ENV", app_env)
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    monkeypatch.setenv("DATABASE_URL", "postgresql://testuser:testpass@localhost:5432/sagedawn_test")
    monkeypatch.setenv("JWT_SECRET_KEY", "s" * 40)
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    monkeypatch.setenv("COOKIE_SAMESITE", "lax")
    if cookie_secure is None:
        monkeypatch.delenv("COOKIE_SECURE", raising=False)
    else:
        monkeypatch.setenv("COOKIE_SECURE", cookie_secure)

    norm_env = app_env.strip().lower()
    if should_pass:
        auth_service.validate_production_security()
        assert auth_service.get_cookie_secure() is expected_secure
    else:
        expected_msg = "COOKIE_SECURE must be true in production-like environments."
        with pytest.raises(RuntimeError, match=expected_msg) as val_exc:
            auth_service.validate_production_security()
        assert "COOKIE_SECURE=true" in str(val_exc.value)
        assert f"APP_ENV={norm_env}" in str(val_exc.value)

        with pytest.raises(RuntimeError, match=expected_msg) as get_exc:
            auth_service.get_cookie_secure()
        assert "COOKIE_SECURE=true" in str(get_exc.value)
        assert f"APP_ENV={norm_env}" in str(get_exc.value)


@pytest.mark.parametrize(
    ("app_env", "environment_fallback", "cookie_samesite", "cookie_secure", "should_pass", "expected_secure"),
    [
        (None, "production", "lax", "false", False, None),
        ("", "staging", "lax", "false", False, None),
        (None, "prod", "lax", "false", False, None),
        (None, None, "lax", "false", True, False),
        (None, None, "none", None, True, True),
    ],
)
def test_cookie_secure_invariant_environment_fallback(
    monkeypatch,
    app_env: str | None,
    environment_fallback: str | None,
    cookie_samesite: str,
    cookie_secure: str | None,
    should_pass: bool,
    expected_secure: bool | None,
):
    if app_env is None:
        monkeypatch.delenv("APP_ENV", raising=False)
    else:
        monkeypatch.setenv("APP_ENV", app_env)
    if environment_fallback is None:
        monkeypatch.delenv("ENVIRONMENT", raising=False)
    else:
        monkeypatch.setenv("ENVIRONMENT", environment_fallback)
    monkeypatch.setenv("DATABASE_URL", "postgresql://testuser:testpass@localhost:5432/sagedawn_test")
    monkeypatch.setenv("JWT_SECRET_KEY", "s" * 40)
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    monkeypatch.setenv("COOKIE_SAMESITE", cookie_samesite)
    if cookie_secure is None:
        monkeypatch.delenv("COOKIE_SECURE", raising=False)
    else:
        monkeypatch.setenv("COOKIE_SECURE", cookie_secure)

    if should_pass:
        auth_service.validate_production_security()
        assert auth_service.get_cookie_secure() is expected_secure
    else:
        expected_msg = "COOKIE_SECURE must be true in production-like environments."
        with pytest.raises(RuntimeError, match=expected_msg):
            auth_service.validate_production_security()
        with pytest.raises(RuntimeError, match=expected_msg):
            auth_service.get_cookie_secure()


def test_cookie_secure_invariant_samesite_combinations_and_direct_helpers(monkeypatch):
    from fastapi import Response

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    monkeypatch.setenv("DATABASE_URL", "postgresql://testuser:testpass@localhost:5432/sagedawn_test")
    monkeypatch.setenv("JWT_SECRET_KEY", "s" * 40)
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    monkeypatch.setenv("COOKIE_SECURE", "false")

    # Every SameSite value (including invalid fallback to lax) must reject Secure=false in production
    for samesite in ("lax", "strict", "none", "invalid"):
        monkeypatch.setenv("COOKIE_SAMESITE", samesite)
        with pytest.raises(RuntimeError, match="COOKIE_SECURE must be true in production-like environments.") as exc:
            auth_service.validate_production_security()
        if samesite == "none":
            assert "COOKIE_SAMESITE=none" in str(exc.value)
        with pytest.raises(RuntimeError, match="COOKIE_SECURE must be true in production-like environments.") as exc2:
            auth_service.get_cookie_secure()
        if samesite == "none":
            assert "COOKIE_SAMESITE=none" in str(exc2.value)

    # Direct cookie writer/deleter calls must fail closed instead of emitting insecure cookies
    monkeypatch.setenv("COOKIE_SAMESITE", "lax")
    for fn in (
        lambda r: auth_service.set_auth_cookies(r, "opaque-rt", "opaque-csrf"),
        lambda r: auth_service.clear_auth_cookies(r),
        lambda r: auth_service.set_oauth_state_cookie(r, "opaque-nonce"),
        lambda r: auth_service.clear_oauth_state_cookie(r),
    ):
        with pytest.raises(RuntimeError, match="COOKIE_SECURE must be true in production-like environments."):
            fn(Response())

    # SameSite=None + Secure=true continues to work; OAuth state cookie keeps samesite=lax + secure
    monkeypatch.setenv("COOKIE_SAMESITE", "none")
    monkeypatch.setenv("COOKIE_SECURE", "true")
    auth_service.validate_production_security()
    assert auth_service.get_cookie_secure() is True

    auth_resp = Response()
    auth_service.set_auth_cookies(auth_resp, "opaque-rt", "opaque-csrf")
    auth_cookies = [v.decode("latin-1").lower() for k, v in auth_resp.raw_headers if k.lower() == b"set-cookie"]
    assert len(auth_cookies) == 2
    for hdr in auth_cookies:
        assert "; secure" in hdr
        assert "samesite=none" in hdr

    state_resp = Response()
    auth_service.set_oauth_state_cookie(state_resp, "opaque-nonce")
    state_cookies = [v.decode("latin-1").lower() for k, v in state_resp.raw_headers if k.lower() == b"set-cookie"]
    assert len(state_cookies) == 1
    assert "; secure" in state_cookies[0]
    assert "samesite=lax" in state_cookies[0]
    assert "httponly" in state_cookies[0]


@pytest.mark.parametrize(
    ("app_env", "samesite", "cookie_secure", "should_boot"),
    [
        ("production", "lax", "false", False),
        ("staging", "lax", "false", False),
        ("prod", "strict", "false", False),
        ("production", "none", "false", False),
        ("production", "invalid", "false", False),
        ("production", "lax", "true", True),
        ("production", "lax", None, True),
    ],
)
def test_cookie_secure_app_startup_subprocess(
    tmp_path,
    backend_dir,
    app_env: str,
    samesite: str,
    cookie_secure: str | None,
    should_boot: bool,
):
    import os
    import subprocess
    import sys

    env = {
        **os.environ,
        "APP_ENV": app_env,
        "COOKIE_SAMESITE": samesite,
        "DATABASE_URL": "postgresql://testuser:testpass@localhost:5432/sagedawn_test",
        "JWT_SECRET_KEY": "s" * 40,
        "FRONTEND_URL": "https://sagedawn-edu.vercel.app",
        "AUTO_CREATE_TABLES": "false",
        "SEED_ON_STARTUP": "false",
        "PYTHONPATH": str(backend_dir),
    }
    env.pop("ENVIRONMENT", None)
    if cookie_secure is None:
        env.pop("COOKIE_SECURE", None)
    else:
        env["COOKIE_SECURE"] = cookie_secure

    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            "from fastapi.testclient import TestClient; from app.main import app\n"
            "with TestClient(app) as c:\n"
            "    r = c.get('/api/health')\n"
            "    assert r.status_code == 200",
        ],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    if should_boot:
        assert proc.returncode == 0, f"Expected clean startup, got stderr:\n{proc.stderr}"
    else:
        assert proc.returncode != 0
        assert "COOKIE_SECURE must be true in production-like environments." in proc.stderr
        assert "COOKIE_SECURE=true" in proc.stderr
        assert "JWT_SECRET_KEY" not in proc.stderr
        if samesite == "none":
            assert "COOKIE_SAMESITE=none" in proc.stderr


@pytest.mark.parametrize("cookie_secure", ["true", None])
def test_production_http_response_cookies_include_secure_flag(
    client: TestClient,
    db_session,
    monkeypatch,
    cookie_secure: str | None,
):
    from fastapi import Response

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("ENVIRONMENT", raising=False)
    monkeypatch.setenv("JWT_SECRET_KEY", "s" * 40)
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    monkeypatch.setenv("COOKIE_SAMESITE", "lax")
    if cookie_secure is None:
        monkeypatch.delenv("COOKIE_SECURE", raising=False)
    else:
        monkeypatch.setenv("COOKIE_SECURE", cookie_secure)
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client-id.apps.googleusercontent.com")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "test-client-secret")
    monkeypatch.setenv("GOOGLE_REDIRECT_URI", "https://sagedawn.onrender.com/api/auth/google/callback")

    # 1. POST /api/auth/oauth-exchange sets sagedawn_refresh and sd_csrf with Secure
    user, _ = _create_db_user(db_session, role="student")
    code = auth_service.create_oauth_exchange_code(user)
    ex_resp = client.post("/api/auth/oauth-exchange", json={"code": code})
    assert ex_resp.status_code == 200
    ex_cookies = ex_resp.headers.get_list("set-cookie")
    refresh_hdr = next((h for h in ex_cookies if h.startswith(f"{auth_service.REFRESH_COOKIE_NAME}=")), "")
    csrf_hdr = next((h for h in ex_cookies if h.startswith(f"{auth_service.CSRF_COOKIE_NAME}=")), "")
    assert refresh_hdr and csrf_hdr
    assert "; secure" in refresh_hdr.lower()
    assert "httponly" in refresh_hdr.lower()
    assert "path=/api/auth" in refresh_hdr.lower()
    assert "samesite=lax" in refresh_hdr.lower()
    assert "; secure" in csrf_hdr.lower()
    assert "httponly" not in csrf_hdr.lower()
    assert "path=/" in csrf_hdr.lower()
    assert "samesite=lax" in csrf_hdr.lower()

    # 2. GET /api/auth/google/login sets sagedawn_oauth_state with Secure, HttpOnly, SameSite=lax
    login_resp = client.get(
        "/api/auth/google/login",
        headers={"X-Forwarded-Host": "sagedawn.onrender.com"},
        follow_redirects=False,
    )
    assert login_resp.status_code == 302
    state_cookies = login_resp.headers.get_list("set-cookie")
    state_hdr = next((h for h in state_cookies if h.startswith(f"{auth_service.OAUTH_STATE_COOKIE_NAME}=")), "")
    assert state_hdr
    assert "; secure" in state_hdr.lower()
    assert "httponly" in state_hdr.lower()
    assert "path=/api/auth" in state_hdr.lower()
    assert "samesite=lax" in state_hdr.lower()

    # 3. POST /api/auth/logout clears both auth cookies with Secure
    raw_rt = refresh_hdr.split(";", 1)[0].split("=", 1)[1]
    raw_csrf = csrf_hdr.split(";", 1)[0].split("=", 1)[1]
    client.cookies.clear()
    logout_resp = client.post(
        "/api/auth/logout",
        headers={
            "Cookie": f"{auth_service.REFRESH_COOKIE_NAME}={raw_rt}; {auth_service.CSRF_COOKIE_NAME}={raw_csrf}",
            "X-CSRF-Token": raw_csrf,
        },
    )
    assert logout_resp.status_code == 200
    logout_cookies = logout_resp.headers.get_list("set-cookie")
    cleared_rt = next((h for h in logout_cookies if h.startswith(f"{auth_service.REFRESH_COOKIE_NAME}=")), "")
    cleared_csrf = next((h for h in logout_cookies if h.startswith(f"{auth_service.CSRF_COOKIE_NAME}=")), "")
    assert cleared_rt and "; secure" in cleared_rt.lower()
    assert cleared_csrf and "; secure" in cleared_csrf.lower()

    # 4. clear_oauth_state_cookie emits Secure + SameSite=lax
    clear_state_resp = Response()
    auth_service.clear_oauth_state_cookie(clear_state_resp)
    clear_state_cookies = [
        v.decode("latin-1").lower() for k, v in clear_state_resp.raw_headers if k.lower() == b"set-cookie"
    ]
    assert len(clear_state_cookies) == 1
    assert clear_state_cookies[0].startswith(f"{auth_service.OAUTH_STATE_COOKIE_NAME}=")
    assert "; secure" in clear_state_cookies[0]
    assert "samesite=lax" in clear_state_cookies[0]
    client.cookies.clear()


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


# ---------------------------------------------------------------------------
# Phase 7 Iteration 2 Regression Tests (High, Medium, Low Findings)
# ---------------------------------------------------------------------------
def test_p7_subjects_cache_control_personal_contexts(client: TestClient, db_session):
    _, stu_h = _create_db_user(db_session, role="student")
    cid = str(uuid.uuid4())

    # Anonymous without headers/cookies should not be forced private, no-store
    client.cookies.clear()
    anon = client.get("/api/subjects")
    assert anon.status_code == 200
    assert "no-store" not in anon.headers.get("cache-control", "")

    # Authorization header
    auth_r = client.get("/api/subjects", headers=stu_h)
    assert auth_r.status_code == 200
    assert auth_r.headers.get("cache-control") == "private, no-store"

    # Guest session headers (both variants)
    for hdr_name in ("X-Client-Session", "X-Client-Session-Id"):
        guest_r = client.get("/api/subjects", headers={hdr_name: cid})
        assert guest_r.status_code == 200
        assert guest_r.headers.get("cache-control") == "private, no-store", hdr_name

    # Auth cookies alone (without Authorization header)
    for cookie_name in (auth_service.REFRESH_COOKIE_NAME, auth_service.CSRF_COOKIE_NAME):
        client.cookies.clear()
        client.cookies.set(cookie_name, "opaque-val")
        ck_r = client.get("/api/subjects")
        assert ck_r.status_code == 200
        assert ck_r.headers.get("cache-control") == "private, no-store", cookie_name
    client.cookies.clear()


def test_p7_search_redos_nfd_snippet_and_rate_limit(client: TestClient, db_session):
    import unicodedata
    from app.models import Lesson
    from app.routers import lessons as lessons_router
    from app.utils.text import normalize_vn

    # 1. Proximity DP semantics & non-greedy match (b at 1 cannot reach c at 8, b at 4 reaches c at 8)
    assert lessons_router._theory_matches_phrase("a x1 x2 x3 b", "a b", ["a", "b"], []) is True
    assert lessons_router._theory_matches_phrase("a x1 x2 x3 x4 b", "a b", ["a", "b"], []) is False
    assert lessons_router._theory_matches_phrase("a b x1 x2 b x3 x4 x5 c", "a b c", ["a", "b", "c"], []) is True
    assert lessons_router._theory_matches_phrase("a b x1 x2 x3 b c", "a b c", ["a", "b", "c"], []) is False

    # 2. ReDoS probe against 6KB "a "*3000 + "b" via live HTTP GET /api/search
    lid = f"p7-redos-{uuid.uuid4().hex[:8]}"
    redos_lesson = Lesson(
        id=lid,
        subject_id="math",
        grade=12,
        book_series="KNTT",
        chapter="Test",
        title="Synthetic ReDoS Lesson",
        summary="Summary",
        has_lab=False,
        sim_type="none",
        sim_config={},
        theory_markdown=("a " * 3000) + "b",
        sort_order=999,
        is_completed=False,
    )
    db_session.add(redos_lesson)
    db_session.commit()
    try:
        reset_rate_limits()
        t0 = time.perf_counter()
        resp = client.get("/api/search", params={"q": "a a a a a a a z", "subject": "math"})
        elapsed_ms = (time.perf_counter() - t0) * 1000
        assert resp.status_code == 200
        assert resp.json()["total"] == 0
        assert elapsed_ms < 500, f"Expected linear-time search, took {elapsed_ms:.1f}ms"
    finally:
        db_session.delete(redos_lesson)
        db_session.commit()
        lessons_router.clear_lesson_norm_cache()

    # 3. NFD _extract_snippet index drift fix
    nfd_prefix = unicodedata.normalize("NFD", "Lý thuyết khảo sát hàm số bậc ba và cực trị đại phương. " * 14)
    nfd_text = nfd_prefix + unicodedata.normalize("NFD", "Công thức đạo hàm cực trị toàn cục rất quan trọng.")
    assert len(nfd_text) > 800
    snip = lessons_router._extract_snippet(nfd_text, ["dao", "ham"])
    assert "dao ham" in normalize_vn(snip), f"Expected 'dao ham' in snippet, got: {snip!r}"

    # 4. Rate limit on GET /api/search (60/min per IP)
    reset_rate_limits()
    statuses = [client.get("/api/search", params={"q": "song"}).status_code for _ in range(61)]
    assert statuses[:60] == [200] * 60
    assert statuses[60] == 429


def test_p7_rate_limiter_eviction_and_entrypoint_fail_closed(repo_root):
    from app.security import SlidingWindowRateLimiter

    # 1. Actively blocked victim survives flood of unblocked spoofed keys
    limiter = SlidingWindowRateLimiter(max_buckets=100)
    assert limiter.check("victim", max_requests=2, window_seconds=60)[0] is True
    assert limiter.check("victim", max_requests=2, window_seconds=60)[0] is True
    assert limiter.check("victim", max_requests=2, window_seconds=60)[0] is False

    for i in range(150):
        assert limiter.check(f"spoof-{i}", max_requests=10, window_seconds=60)[0] is True
    assert limiter._total_buckets() <= 100
    assert limiter.check("victim", max_requests=2, window_seconds=60)[0] is False

    # 2. Per-bucket window_seconds expiry preserves longer-window bucket during sweep
    limiter2 = SlidingWindowRateLimiter(max_buckets=5)
    assert limiter2.check("long-win", max_requests=2, window_seconds=60)[0] is True
    assert limiter2.check("short-win", max_requests=2, window_seconds=1)[0] is True
    # Simulate clock advancing 2s past short-win expiry (still inside long-win 60s window)
    base_now = time.monotonic()
    with patch("app.security.time.monotonic", return_value=base_now + 2.0):
        limiter2._evict_stale(base_now + 2.0)
    assert "long-win" in limiter2._unblocked
    assert "short-win" not in limiter2._unblocked

    # 3. Fail-closed entrypoint.sh default and render.yaml docs
    entrypoint_text = (repo_root / "backend" / "entrypoint.sh").read_text(encoding="utf-8")
    assert "${FORWARDED_ALLOW_IPS:-127.0.0.1}" in entrypoint_text
    assert "${FORWARDED_ALLOW_IPS:-*}" not in entrypoint_text
    render_text = (repo_root / "render.yaml").read_text(encoding="utf-8")
    assert "FORWARDED_ALLOW_IPS" in render_text


def test_p7_pagination_offset_upper_bound_all_8_endpoints(client: TestClient, db_session):
    _, adm_h = _create_db_user(db_session, role="admin")
    endpoints = (
        ("/api/lessons", {}),
        ("/api/exams", {}),
        ("/api/community/resources", {}),
        ("/api/admin/users", adm_h),
        ("/api/admin/lessons", adm_h),
        ("/api/admin/exams", adm_h),
        ("/api/admin/community/resources", adm_h),
        ("/api/admin/community/comments", adm_h),
    )
    for path, hdrs in endpoints:
        for bad_offset in (100_001, 10**30):
            resp = client.get(path, headers=hdrs, params={"offset": str(bad_offset)})
            assert resp.status_code == 422, f"{path} offset={bad_offset} -> {resp.status_code}: {resp.text}"


def test_p7_delete_stored_file_phys_diag_bypass_blocked(test_tmp_dir):
    diag_dir = test_tmp_dir / "uploads" / "phys_diag"
    diag_dir.mkdir(parents=True, exist_ok=True)
    for idx, url in enumerate(
        (
            "/uploads/phys_diag/keep0.svg",
            "/uploads//phys_diag/keep1.svg",
            "/uploads/./phys_diag/keep2.svg",
            "/uploads/community/../phys_diag/keep3.svg",
        )
    ):
        target = diag_dir / f"keep{idx}.svg"
        target.write_text("<svg/>", encoding="utf-8")
        storage_service.delete_stored_file(url)
        assert target.exists(), f"phys_diag asset deleted via {url}"


def test_p7_csrf_duplicate_cookie_smuggling_rejected(client: TestClient):
    email = f"dupc-{uuid.uuid4().hex[:8]}@sagedawn.local"
    login = client.post("/api/auth/dev-login", json={"email": email})
    assert login.status_code == 200
    rt = login.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf = login.cookies.get(auth_service.CSRF_COOKIE_NAME)
    client.cookies.clear()

    # Single Cookie header with duplicate/mismatched sd_csrf
    smuggled_single = f"{auth_service.REFRESH_COOKIE_NAME}={rt}; {auth_service.CSRF_COOKIE_NAME}=bad; {auth_service.CSRF_COOKIE_NAME}={csrf}"
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"Cookie": smuggled_single, "X-CSRF-Token": csrf},
        ).status_code
        == 403
    )
    assert (
        client.post(
            "/api/auth/logout",
            headers={"Cookie": smuggled_single, "X-CSRF-Token": csrf},
        ).status_code
        == 403
    )

    # Multiple separate Cookie headers
    multi_hdrs = [
        ("Cookie", f"{auth_service.CSRF_COOKIE_NAME}=bad"),
        ("Cookie", f"{auth_service.CSRF_COOKIE_NAME}={csrf}"),
        ("Cookie", f"{auth_service.REFRESH_COOKIE_NAME}={rt}"),
        ("X-CSRF-Token", csrf),
    ]
    assert client.post("/api/auth/refresh", headers=multi_hdrs).status_code == 403

    # Duplicate sagedawn_refresh cookies
    dup_rt_hdrs = [
        ("Cookie", f"{auth_service.REFRESH_COOKIE_NAME}=fake"),
        ("Cookie", f"{auth_service.REFRESH_COOKIE_NAME}={rt}"),
        ("Cookie", f"{auth_service.CSRF_COOKIE_NAME}={csrf}"),
        ("X-CSRF-Token", csrf),
    ]
    assert client.post("/api/auth/refresh", headers=dup_rt_hdrs).status_code == 403


def test_p7_logout_all_devices_with_expired_bearer_and_no_session(client: TestClient, db_session):
    email = f"logoutall-{uuid.uuid4().hex[:8]}@sagedawn.local"
    # Device 2
    d2 = client.post("/api/auth/dev-login", json={"email": email})
    assert d2.status_code == 200
    rt2 = d2.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf2 = d2.cookies.get(auth_service.CSRF_COOKIE_NAME)
    user_id = d2.json()["user"]["id"]
    client.cookies.clear()

    # Device 3
    d3 = client.post("/api/auth/dev-login", json={"email": email})
    assert d3.status_code == 200
    acc3 = d3.json()["access_token"]
    rt3 = d3.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf3 = d3.cookies.get(auth_service.CSRF_COOKIE_NAME)
    client.cookies.clear()

    # Forge an expired access token for the user
    now = int(time.time())
    expired_acc = jwt.encode(
        {
            "sub": user_id,
            "type": "access",
            "iss": auth_service.JWT_ISSUER,
            "aud": auth_service.JWT_AUDIENCE,
            "ver": 0,
            "iat": now - 1200,
            "exp": now - 60,
        },
        auth_service.get_jwt_secret(),
        algorithm="HS256",
    )

    # logout?all_devices=true with expired Bearer + valid device-2 refresh cookie must revoke device-3 too
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt2)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf2)
    resp = client.post(
        "/api/auth/logout",
        params={"all_devices": "true"},
        headers={"Authorization": f"Bearer {expired_acc}", "X-CSRF-Token": csrf2},
    )
    client.cookies.clear()
    assert resp.status_code == 200
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {acc3}"}).status_code == 401

    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt3)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf3)
    assert client.post("/api/auth/refresh", headers={"X-CSRF-Token": csrf3}).status_code == 401
    client.cookies.clear()

    # Neither valid Bearer nor valid refresh cookie -> 401
    assert (
        client.post(
            "/api/auth/logout",
            params={"all_devices": "true"},
            headers={"Authorization": f"Bearer {expired_acc}"},
        ).status_code
        == 401
    )


def test_p7_strict_jwt_required_claims_and_exact_int_ver(client: TestClient, db_session):
    user, _ = _create_db_user(db_session, role="student")
    secret = auth_service.get_jwt_secret()
    now = int(time.time())
    base = {
        "sub": user.id,
        "type": "access",
        "iss": auth_service.JWT_ISSUER,
        "aud": auth_service.JWT_AUDIENCE,
        "ver": 0,
        "iat": now,
        "exp": now + 300,
    }

    for omit in ("exp", "iat", "sub"):
        claims = {k: v for k, v in base.items() if k != omit}
        tok = jwt.encode(claims, secret, algorithm="HS256")
        assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {tok}"}).status_code == 401, omit

    for bad_ver in ("0", False, None, 0.0):
        claims = {**base, "ver": bad_ver}
        tok = jwt.encode(claims, secret, algorithm="HS256")
        assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {tok}"}).status_code == 401, repr(bad_ver)

    # oauth_state missing exp must fail 401
    state_no_exp = jwt.encode(
        {
            "type": "oauth_state",
            "nonce": "abc123",
            "iss": auth_service.JWT_ISSUER,
            "aud": auth_service.JWT_AUDIENCE,
            "iat": now,
        },
        secret,
        algorithm="HS256",
    )
    client.cookies.clear()
    client.cookies.set(auth_service.OAUTH_STATE_COOKIE_NAME, "abc123")
    assert (
        client.get("/api/auth/google/callback", params={"code": "x", "state": state_no_exp}).status_code
        == 401
    )
    client.cookies.clear()


def test_p7_orphan_quiz_attempt_fails_closed(client: TestClient, db_session):
    from app.models import QuizAttempt

    lesson_id = "phys-10-kntt-1"
    orphan = QuizAttempt(
        id=f"qa-orph-{uuid.uuid4().hex[:8]}",
        lesson_id=lesson_id,
        user_id=None,
        client_session_id=None,
        score=9.25,
        total=10.0,
        answers_json={},
        submitted_at=utc_now(),
    )
    db_session.add(orphan)
    db_session.commit()
    try:
        detail = client.get(f"/api/lessons/{lesson_id}")
        assert detail.status_code == 200
        assert detail.json()["quiz_attempts"] == []

        lst = client.get("/api/lessons", params={"limit": 500})
        assert lst.status_code == 200
        item = next(x for x in lst.json() if x["id"] == lesson_id)
        assert item["best_score"] is None
    finally:
        db_session.delete(orphan)
        db_session.commit()


def test_p7_url_validators_strict_encoding_and_prefixes(client: TestClient, db_session):
    from fastapi import HTTPException
    from app import security

    bad_attach = [
        "/uploads/community/%2e%2e/profiles/victim.png",
        "/uploads/community/%252e%252e/x.pdf",
        "/uploads/community/%5cevil",
        "/uploads/community/file.pdf%0d%0aX:1",
        "/uploads/community/./a.pdf",
        "/uploads/community/",
        "/uploads/lessons/secret.pdf",
        "https://user:pass@evil.com/a.pdf",
        "https://sagedawn.edu.vn@evil.com/",
        "http:evil.com",
        "https:////evil.com",
        "https://example.com/a\tb",
    ]
    for bad in bad_attach:
        with pytest.raises(HTTPException) as exc:
            security.validate_safe_attachment_url(bad)
        assert exc.value.status_code == 422, bad

    for bad_prof in (
        "/uploads/lessons/secret.pdf",
        "/uploads/%2e%2e/secret.png",
        "/uploads/./profiles/a.png",
        "/uploads/profiles/",
    ):
        with pytest.raises(HTTPException) as exc:
            security.validate_safe_profile_url(bad_prof)
        assert exc.value.status_code == 422, bad_prof

    assert security.validate_safe_profile_url("/uploads/profiles/abc123.png") == "/uploads/profiles/abc123.png"
    assert security.validate_safe_profile_url("https://lh3.googleusercontent.com/a/avatar.png") == "https://lh3.googleusercontent.com/a/avatar.png"
    assert security.validate_safe_http_url("https://example.com/a?x=1") == "https://example.com/a?x=1"
    assert security.validate_safe_http_url("http://example.com/doc") == "http://example.com/doc"

    # End-to-end API rejections
    _, stu_h = _create_db_user(db_session, role="student")
    assert (
        client.post(
            "/api/community/resources",
            headers=stu_h,
            json={
                "title": "Bad Encoded Attachment",
                "resource_kind": "document",
                "subject_id": "math",
                "grade": 12,
                "attachment_url": "/uploads/community/%2e%2e/profiles/victim.png",
            },
        ).status_code
        == 422
    )
    assert (
        client.patch(
            "/api/auth/me",
            headers=stu_h,
            json={"avatar_url": "/uploads/lessons/secret.pdf"},
        ).status_code
        == 422
    )


def test_p7_chunked_oversized_json_returns_413():
    import asyncio
    from app.main import app as fastapi_app

    async def _run() -> tuple[int, dict]:
        # Stream 2.2 MB in 64 KB chunks with NO Content-Length header
        total = b'{"problem_text":"' + (b"a" * (2 * 1024 * 1024 + 200_000)) + b'"}'
        chunk_size = 64 * 1024
        chunks = [total[i : i + chunk_size] for i in range(0, len(total), chunk_size)]
        idx = 0

        async def receive():
            nonlocal idx
            if idx < len(chunks):
                chunk = chunks[idx]
                idx += 1
                return {"type": "http.request", "body": chunk, "more_body": idx < len(chunks)}
            return {"type": "http.request", "body": b"", "more_body": False}

        status_code = 0
        body_parts: list[bytes] = []

        async def send(message):
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = message["status"]
            elif message["type"] == "http.response.body":
                body_parts.append(message.get("body", b""))

        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "POST",
            "scheme": "http",
            "path": "/api/geometry/parse",
            "raw_path": b"/api/geometry/parse",
            "query_string": b"",
            "headers": [(b"content-type", b"application/json")],
            "client": ("127.0.0.1", 12345),
            "server": ("testserver", 80),
        }
        await fastapi_app(scope, receive, send)
        return status_code, json.loads(b"".join(body_parts).decode("utf-8"))

    status_code, body = asyncio.run(_run())
    assert status_code == 413
    assert body["code"] == "payload_too_large"


def test_p7_low_hardening_fixes(client: TestClient, db_session, repo_root, monkeypatch):
    from fastapi import HTTPException
    from app import geometry_parser

    # 1. backend/.dockerignore exists with safe excludes & phys_diag exception
    dockerignore = repo_root / "backend" / ".dockerignore"
    assert dockerignore.exists()
    di_text = dockerignore.read_text(encoding="utf-8")
    for line in (".venv/", "*.db", ".env*", "uploads/*", "!uploads/phys_diag/"):
        assert line in di_text

    # 2. geometry_parser rejects zoo/complex/huge/polynomial bombs
    for bad_expr in (
        "0**(-1)",
        "sqrt(-4)",
        "(-1)**(1/2)",
        "(999999*a)**4",
        "(sqrt(2)+sqrt(3))**4",
        "(a+1)**4*(a+2)**4",
        "1000**4+1000**4",
    ):
        with pytest.raises(ValueError):
            geometry_parser._parse_math_expr(bad_expr)

    # 3. storage_service scans full .md/.txt and blocks <img on*=>
    for bad_md in (
        (b"hello " * 800) + b"<script>alert(1)</script>",
        b'<img src="x" onerror="alert(1)">',
        b"<img/onload=alert(1)>",
    ):
        with pytest.raises(HTTPException) as exc:
            storage_service._validate_magic_bytes(bad_md, ".md")
        assert exc.value.status_code == 400

    # 4. Banned refresh preserves X-Error-Code: account_banned HTTP header
    adm, adm_h = _create_db_user(db_session, role="admin")
    victim_login = client.post("/api/auth/dev-login", json={"email": f"banhdr-{uuid.uuid4().hex[:8]}@sagedawn.local"})
    vid = victim_login.json()["user"]["id"]
    vrt = victim_login.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    vcsrf = victim_login.cookies.get(auth_service.CSRF_COOKIE_NAME)
    client.cookies.clear()
    # Set banned directly while keeping an active refresh row to exercise rotate_refresh_session banned branch
    v_user = db_session.query(User).filter(User.id == vid).first()
    v_user.is_active = False
    v_user.ban_reason = "Rule violation"
    db_session.commit()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, vrt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, vcsrf)
    ban_ref = client.post("/api/auth/refresh", headers={"X-CSRF-Token": vcsrf})
    client.cookies.clear()
    assert ban_ref.status_code == 403
    assert ban_ref.headers.get("x-error-code") == "account_banned"
    assert ban_ref.json()["code"] == "account_banned"

    # 5. Unpublished linked exam slug hidden & attachment_mime derived from allowlist
    author, author_h = _create_db_user(db_session, role="student")
    unpub_exam = Exam(
        id=f"ex-slug-hide-{uuid.uuid4().hex[:8]}",
        slug=f"secret-slug-{uuid.uuid4().hex[:8]}",
        title="Hidden Exam",
        subject_id="math",
        grade=12,
        is_published=False,
        author_id=author.id,
        source_type="community",
    )
    db_session.add(unpub_exam)
    db_session.flush()
    pub_res = CommunityResource(
        id=f"cres-hide-{uuid.uuid4().hex[:8]}",
        slug=f"cres-hide-{uuid.uuid4().hex[:8]}",
        title="Links Secret Exam",
        resource_kind="exam",
        subject_id="math",
        grade=12,
        author_id=author.id,
        linked_exam_id=unpub_exam.id,
        is_published=True,
    )
    db_session.add(pub_res)
    db_session.commit()
    det_res = client.get(f"/api/community/resources/{pub_res.id}")
    assert det_res.status_code == 200
    assert det_res.json()["linked_exam_slug"] is None
    list_res = client.get("/api/community/resources", params={"limit": 100})
    found_item = next(x for x in list_res.json()["items"] if x["id"] == pub_res.id)
    assert found_item["linked_exam_slug"] is None

    spoof_mime_pub = client.post(
        "/api/community/resources",
        headers=author_h,
        json={
            "title": "Spoofed MIME Doc",
            "resource_kind": "document",
            "subject_id": "math",
            "grade": 12,
            "attachment_url": "/uploads/community/legit123.pdf",
            "attachment_mime": "text/html",
        },
    )
    assert spoof_mime_pub.status_code == 201
    assert spoof_mime_pub.json()["attachment_mime"] == "application/pdf"

    # 6. OAuth callback with non-ASCII nonce returns 401 (no TypeError 500)
    non_ascii_state = jwt.encode(
        {
            "type": "oauth_state",
            "nonce": "mật-khẩu-không-ascii",
            "iss": auth_service.JWT_ISSUER,
            "aud": auth_service.JWT_AUDIENCE,
            "iat": int(time.time()),
            "exp": int(time.time()) + 300,
        },
        auth_service.get_jwt_secret(),
        algorithm="HS256",
    )
    client.cookies.clear()
    client.cookies.set(auth_service.OAUTH_STATE_COOKIE_NAME, "wrong")
    assert (
        client.get("/api/auth/google/callback", params={"code": "x", "state": non_ascii_state}).status_code
        == 401
    )
    client.cookies.clear()

    # 7. Teacher -> student downgrade revokes active access JWT & refresh cookie
    tch, tch_h = _create_db_user(db_session, role="teacher")
    tch_rt, tch_csrf = auth_service.issue_refresh_session(db_session, tch)
    initial_ver = tch.token_version or 0
    dem = client.patch(f"/api/admin/users/{tch.id}", headers=adm_h, json={"role": "student"})
    assert dem.status_code == 200
    db_session.refresh(tch)
    assert (tch.token_version or 0) > initial_ver
    assert client.get("/api/auth/me", headers=tch_h).status_code == 401
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, tch_rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, tch_csrf)
    assert client.post("/api/auth/refresh", headers={"X-CSRF-Token": tch_csrf}).status_code == 401
    client.cookies.clear()

    # 8. validate_production_security rejects javascript: FRONTEND_URL, SameSite=None+Secure=false, and weak staging secret
    monkeypatch.setenv("DATABASE_URL", "postgresql://testuser:testpass@localhost:5432/sagedawn_test")
    monkeypatch.setenv("APP_ENV", "staging")
    monkeypatch.setenv("JWT_SECRET_KEY", "too-short")
    with pytest.raises(RuntimeError, match="JWT_SECRET_KEY"):
        auth_service.validate_production_security()

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("JWT_SECRET_KEY", "s" * 40)
    monkeypatch.setenv("FRONTEND_URL", "javascript:alert(1)")
    with pytest.raises(RuntimeError, match="FRONTEND_URL"):
        auth_service.validate_production_security()

    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn-edu.vercel.app")
    monkeypatch.setenv("COOKIE_SAMESITE", "none")
    monkeypatch.setenv("COOKIE_SECURE", "false")
    with pytest.raises(RuntimeError, match="COOKIE_SAMESITE"):
        auth_service.validate_production_security()


def test_oauth_config_login_url_and_forwarded_host_alignment(client: TestClient, monkeypatch):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client-id.apps.googleusercontent.com")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "test-client-secret")
    monkeypatch.setenv("GOOGLE_REDIRECT_URI", "https://sagedawn.onrender.com/api/auth/google/callback")

    cfg = client.get("/api/auth/config")
    assert cfg.status_code == 200
    assert cfg.json()["google_enabled"] is True
    assert cfg.json()["google_login_url"] == "https://sagedawn.onrender.com/api/auth/google/login"

    # Mismatched X-Forwarded-Host (e.g. Vercel proxy or spoofed evil host) must redirect
    # strictly to the server-configured GOOGLE_REDIRECT_URI origin, never to the header value.
    for fwd in ("sagedawn-edu.vercel.app", "evil.example, sagedawn-edu.vercel.app"):
        r = client.get(
            "/api/auth/google/login",
            headers={"X-Forwarded-Host": fwd},
            follow_redirects=False,
        )
        assert r.status_code == 302
        assert r.headers["location"] == "https://sagedawn.onrender.com/api/auth/google/login"
        assert "set-cookie" not in {k.lower() for k in r.headers.keys()}

    # Matching host proceeds directly to Google OAuth and sets sagedawn_oauth_state cookie
    ok = client.get(
        "/api/auth/google/login",
        headers={"X-Forwarded-Host": "sagedawn.onrender.com"},
        follow_redirects=False,
    )
    assert ok.status_code == 302
    assert ok.headers["location"].startswith("https://accounts.google.com/o/oauth2/v2/auth?")
    assert auth_service.OAUTH_STATE_COOKIE_NAME in ok.headers.get("set-cookie", "")

    # Invalid/disabled config returns google_login_url=None
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "")
    cfg_disabled = client.get("/api/auth/config")
    assert cfg_disabled.status_code == 200
    assert cfg_disabled.json()["google_enabled"] is False
    assert cfg_disabled.json()["google_login_url"] is None

