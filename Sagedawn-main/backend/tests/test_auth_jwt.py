import base64
import json
import uuid

from fastapi.testclient import TestClient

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
    data = dev_login_user(
        client,
        email=email,
        full_name="Nguyễn Văn An",
        role="student",
        grade=12,
    )

    assert data["token_type"] == "bearer"
    assert isinstance(data["expires_in"], int) and data["expires_in"] > 0
    assert isinstance(data["access_token"], str) and len(data["access_token"]) > 20
    assert isinstance(data["refresh_token"], str) and len(data["refresh_token"]) > 20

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
    assert access_claims["exp"] > access_claims["iat"]

    refresh_claims = _decode_jwt_payload(data["refresh_token"])
    assert refresh_claims["sub"] == user["id"]
    assert refresh_claims["type"] == "refresh"
    assert refresh_claims["exp"] > refresh_claims["iat"]


def test_auth_me_requires_valid_access_token(client: TestClient):
    # Missing header -> 401
    assert client.get("/api/auth/me").status_code == 401

    # Invalid token -> 401
    assert (
        client.get("/api/auth/me", headers={"Authorization": "Bearer not.a.jwt"}).status_code
        == 401
    )

    # Refresh token rejected as access token -> 401
    tokens = dev_login_user(client, email=f"me-{uuid.uuid4().hex[:8]}@sagedawn.local")
    assert (
        client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {tokens['refresh_token']}"},
        ).status_code
        == 401
    )

    # Valid access token -> 200
    me_resp = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )
    assert me_resp.status_code == 200
    assert me_resp.json()["id"] == tokens["user"]["id"]


def test_patch_auth_me_and_prevent_admin_escalation(client: TestClient):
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
            "role": "teacher",
        },
    )
    assert update_resp.status_code == 200
    updated = update_resp.json()
    assert updated["full_name"] == "Trần Minh Quân"
    assert updated["grade"] == 11
    assert updated["school"] == "THPT Chuyên Khoa học Tự nhiên"
    assert updated["province"] == "Hà Nội"
    assert updated["role"] == "teacher"

    # Attempt privilege escalation to admin must never succeed
    esc_resp = client.patch("/api/auth/me", headers=headers, json={"role": "admin"})
    if esc_resp.status_code == 200:
        assert esc_resp.json()["role"] != "admin"
    else:
        assert esc_resp.status_code in (400, 403, 422)

    me_after = client.get("/api/auth/me", headers=headers)
    assert me_after.status_code == 200
    assert me_after.json()["role"] != "admin"


def test_refresh_token_rotation_and_rejection(client: TestClient):
    tokens = dev_login_user(client, email=f"refresh-{uuid.uuid4().hex[:8]}@sagedawn.local")

    # Access token cannot be used on /refresh
    bad_resp = client.post("/api/auth/refresh", json={"refresh_token": tokens["access_token"]})
    assert bad_resp.status_code == 401

    # Invalid token -> 401
    assert client.post("/api/auth/refresh", json={"refresh_token": "invalid.token.val"}).status_code == 401

    # Valid refresh token -> new tokens
    ok_resp = client.post("/api/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert ok_resp.status_code == 200
    rotated = ok_resp.json()
    assert rotated["token_type"] == "bearer"
    assert rotated["user"]["id"] == tokens["user"]["id"]

    me_resp = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {rotated['access_token']}"},
    )
    assert me_resp.status_code == 200


def test_oauth_exchange_invalid_code_and_logout(client: TestClient):
    ex_resp = client.post("/api/auth/oauth-exchange", json={"code": "bad-oauth-code"})
    assert ex_resp.status_code in (400, 401)

    logout_resp = client.post("/api/auth/logout")
    assert logout_resp.status_code == 200
    assert logout_resp.json() == {"ok": True}


def test_dev_login_disabled_returns_403(client: TestClient, monkeypatch):
    import app.routers.auth as auth_router
    import app.services.auth_service as auth_service

    monkeypatch.setenv("DEV_AUTH_ENABLED", "false")
    monkeypatch.setattr(auth_router, "DEV_AUTH_ENABLED", False, raising=False)
    monkeypatch.setattr(auth_service, "DEV_AUTH_ENABLED", False, raising=False)

    resp = client.post("/api/auth/dev-login", json={"email": "blocked@sagedawn.local"})
    assert resp.status_code == 403


def test_claim_guest_exam_attempts_on_login_and_explicit_endpoint(client: TestClient):
    exams_resp = client.get("/api/exams")
    assert exams_resp.status_code == 200
    exams = exams_resp.json()
    assert len(exams) >= 1
    exam_id = exams[0]["id"]

    # 1) Guest starts an attempt, then logs in with X-Client-Session -> auto-claimed
    session_a = f"guest-auto-{uuid.uuid4()}"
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
    session_b = f"guest-explicit-{uuid.uuid4()}"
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
