import base64
import json
import uuid

from fastapi.testclient import TestClient

from app.services import auth_service
from conftest import dev_login_user


def _decode_jwt_payload(token: str) -> dict:
    parts = token.split(".")
    assert len(parts) == 3, "Token must be a 3-part JWT"
    payload_b64 = parts[1] + "=" * (-len(parts[1]) % 4)
    return json.loads(base64.urlsafe_b64decode(payload_b64.encode("ascii")))


def test_auth_config_defaults(client: TestClient):
    resp = client.get("/api/auth/config")
    assert resp.status_code == 200
    data = resp.json()
    assert data["google_enabled"] is False
    assert data["dev_login_enabled"] is True


def test_google_login_unconfigured_returns_503(client: TestClient):
    resp = client.get("/api/auth/google/login", follow_redirects=False)
    assert resp.status_code == 503
    body = resp.json()
    assert "detail" in body and len(body["detail"]) > 0


def test_dev_login_and_jwt_claims(client: TestClient):
    email = f"student-{uuid.uuid4().hex[:8]}@sagedawn.local"
    resp = client.post(
        "/api/auth/dev-login",
        json={
            "email": email,
            "full_name": "Nguyễn Văn An",
            "role": "student",
            "grade": 12,
        },
    )
    assert resp.status_code == 200
    data = resp.json()

    assert data["token_type"] == "bearer"
    assert isinstance(data["expires_in"], int) and data["expires_in"] > 0
    assert isinstance(data["access_token"], str) and len(data["access_token"]) > 20
    # Refresh token MUST NOT appear in JSON body; delivered via HttpOnly cookie
    assert "refresh_token" not in data
    assert data.get("csrf_token")
    assert resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    assert resp.cookies.get(auth_service.CSRF_COOKIE_NAME) == data["csrf_token"]

    user = data["user"]
    expected_keys = {
        "id",
        "email",
        "full_name",
        "avatar_url",
        "role",
        "grade",
        "school",
        "province",
        "auth_provider",
        "created_at",
    }
    assert expected_keys.issubset(user.keys())
    assert user["email"] == email
    assert user["full_name"] == "Nguyễn Văn An"
    assert user["role"] == "student"
    assert user["grade"] == 12
    assert user["auth_provider"] == "dev"

    access_claims = _decode_jwt_payload(data["access_token"])
    assert access_claims["sub"] == user["id"]
    assert access_claims["email"] == email
    assert access_claims["role"] == "student"
    assert access_claims["type"] == "access"
    assert access_claims["iss"] == auth_service.JWT_ISSUER
    assert access_claims["aud"] == auth_service.JWT_AUDIENCE
    assert "jti" in access_claims and "ver" in access_claims
    assert access_claims["exp"] > access_claims["iat"]


def test_auth_me_requires_valid_access_token(client: TestClient):
    assert client.get("/api/auth/me").status_code == 401
    assert (
        client.get("/api/auth/me", headers={"Authorization": "Bearer not.a.jwt"}).status_code
        == 401
    )

    resp = client.post("/api/auth/dev-login", json={"email": f"me-{uuid.uuid4().hex[:8]}@sagedawn.local"})
    tokens = resp.json()
    refresh_cookie = resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)

    # Opaque refresh token rejected as Bearer access token -> 401
    assert (
        client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {refresh_cookie}"},
        ).status_code
        == 401
    )

    me_resp = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )
    assert me_resp.status_code == 200
    assert me_resp.json()["id"] == tokens["user"]["id"]


def test_patch_auth_me_and_prevent_role_escalation(client: TestClient):
    tokens = dev_login_user(client, email=f"patch-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}

    update_resp = client.patch(
        "/api/auth/me",
        headers=headers,
        json={
            "full_name": "Trần Minh Quân",
            "grade": 11,
            "school": "THPT Chuyên Khoa học Tự nhiên",
            "province": "Hà Nội",
        },
    )
    assert update_resp.status_code == 200
    updated = update_resp.json()
    assert updated["full_name"] == "Trần Minh Quân"
    assert updated["grade"] == 11
    assert updated["school"] == "THPT Chuyên Khoa học Tự nhiên"
    assert updated["province"] == "Hà Nội"
    assert updated["role"] == "student"

    # Self-switching student -> teacher must be rejected (403)
    assert client.patch("/api/auth/me", headers=headers, json={"role": "teacher"}).status_code == 403
    # Attempt privilege escalation to admin must be rejected (422)
    assert client.patch("/api/auth/me", headers=headers, json={"role": "admin"}).status_code == 422

    me_after = client.get("/api/auth/me", headers=headers)
    assert me_after.status_code == 200
    assert me_after.json()["role"] == "student"


def test_refresh_token_rotation_and_rejection(client: TestClient):
    login_resp = client.post("/api/auth/dev-login", json={"email": f"refresh-{uuid.uuid4().hex[:8]}@sagedawn.local"})
    tokens = login_resp.json()
    rt = login_resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf = login_resp.cookies.get(auth_service.CSRF_COOKIE_NAME)

    # Clear shared client jar inside assertions by sending explicit cookies/headers
    client.cookies.clear()

    # Missing refresh cookie -> 401
    assert client.post("/api/auth/refresh").status_code == 401

    # Invalid opaque cookie with valid CSRF -> 401
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, "invalid-opaque-token")
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, "fake-csrf")
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"X-CSRF-Token": "fake-csrf"},
        ).status_code
        == 401
    )

    # Missing CSRF header with real cookie -> 403
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf)
    assert client.post("/api/auth/refresh").status_code == 403

    # Valid refresh cookie + CSRF header -> rotates tokens
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf)
    ok_resp = client.post(
        "/api/auth/refresh",
        headers={"X-CSRF-Token": csrf},
    )
    assert ok_resp.status_code == 200
    rotated = ok_resp.json()
    assert rotated["token_type"] == "bearer"
    assert "refresh_token" not in rotated
    assert rotated["user"]["id"] == tokens["user"]["id"]
    new_rt = ok_resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    assert new_rt and new_rt != rt

    # Old rotated cookie rejected (401)
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf)
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"X-CSRF-Token": csrf},
        ).status_code
        == 401
    )

    me_resp = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {rotated['access_token']}"},
    )
    assert me_resp.status_code == 200
    client.cookies.clear()


def test_oauth_exchange_invalid_code_and_logout(client: TestClient):
    client.cookies.clear()
    ex_resp = client.post("/api/auth/oauth-exchange", json={"code": "bad-oauth-code"})
    assert ex_resp.status_code in (400, 401)

    login_resp = client.post("/api/auth/dev-login", json={"email": f"logout-{uuid.uuid4().hex[:8]}@sagedawn.local"})
    rt = login_resp.cookies.get(auth_service.REFRESH_COOKIE_NAME)
    csrf = login_resp.cookies.get(auth_service.CSRF_COOKIE_NAME)
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf)

    logout_resp = client.post(
        "/api/auth/logout",
        headers={"X-CSRF-Token": csrf},
    )
    assert logout_resp.status_code == 200
    assert logout_resp.json() == {"ok": True}

    # Refresh cookie revoked after logout
    client.cookies.clear()
    client.cookies.set(auth_service.REFRESH_COOKIE_NAME, rt)
    client.cookies.set(auth_service.CSRF_COOKIE_NAME, csrf)
    assert (
        client.post(
            "/api/auth/refresh",
            headers={"X-CSRF-Token": csrf},
        ).status_code
        == 401
    )
    client.cookies.clear()


def test_dev_login_disabled_returns_403(client: TestClient, monkeypatch):
    import app.routers.auth as auth_router
    import app.services.auth_service as auth_service_mod

    monkeypatch.setenv("DEV_AUTH_ENABLED", "false")
    monkeypatch.setattr(auth_router, "DEV_AUTH_ENABLED", False, raising=False)
    monkeypatch.setattr(auth_service_mod, "DEV_AUTH_ENABLED", False, raising=False)

    resp = client.post("/api/auth/dev-login", json={"email": "blocked@sagedawn.local"})
    assert resp.status_code == 403


def test_claim_guest_exam_attempts_on_login_and_explicit_endpoint(client: TestClient):
    exams_resp = client.get("/api/exams")
    assert exams_resp.status_code == 200
    exams = exams_resp.json()
    assert len(exams) >= 1
    exam_id = exams[0]["id"]

    # 1) Guest starts an attempt, then logs in with X-Client-Session -> auto-claimed
    session_a = str(uuid.uuid4())
    start_a = client.post(
        f"/api/exams/{exam_id}/attempts",
        headers={"X-Client-Session": session_a},
    )
    assert start_a.status_code == 200
    attempt_a_id = start_a.json()["attempt_id"]

    email = f"claimer-{uuid.uuid4().hex[:8]}@sagedawn.local"
    login_data = dev_login_user(
        client,
        email=email,
        extra_headers={"X-Client-Session": session_a},
    )
    user_headers = {"Authorization": f"Bearer {login_data['access_token']}"}

    my_attempts = client.get("/api/exam-attempts", headers=user_headers)
    assert my_attempts.status_code == 200
    assert any(a["attempt_id"] == attempt_a_id for a in my_attempts.json())

    # 2) Guest starts a second attempt under session_b, then calls POST /api/exam-attempts/claim
    session_b = str(uuid.uuid4())
    start_b = client.post(
        f"/api/exams/{exam_id}/attempts",
        headers={"X-Client-Session": session_b},
    )
    assert start_b.status_code == 200
    attempt_b_id = start_b.json()["attempt_id"]

    claim_resp = client.post(
        "/api/exam-attempts/claim",
        headers={**user_headers, "X-Client-Session": session_b},
    )
    assert claim_resp.status_code == 200
    assert claim_resp.json()["claimed_count"] >= 1

    my_attempts_after = client.get("/api/exam-attempts", headers=user_headers)
    assert my_attempts_after.status_code == 200
    assert any(a["attempt_id"] == attempt_b_id for a in my_attempts_after.json())
    client.cookies.clear()
