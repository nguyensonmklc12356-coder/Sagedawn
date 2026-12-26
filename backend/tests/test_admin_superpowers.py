import uuid
from datetime import datetime

from app.models import User
from app.services import auth_service


def test_admin_permissions_without_dev_login_escalation(client, db_session, monkeypatch):
    admin_email = f"super-admin-{uuid.uuid4().hex[:6]}@example.org"
    monkeypatch.setenv("ADMIN_EMAILS", admin_email)

    # 1. Dev Login MUST NEVER auto-grant admin even when email is in ADMIN_EMAILS
    dev_attempt = client.post(
        "/api/auth/dev-login",
        json={"email": admin_email, "full_name": "Impostor", "role": "teacher", "grade": 11},
    )
    assert dev_attempt.status_code == 200
    assert dev_attempt.json()["user"]["role"] == "student"

    # Promote the seeded admin row directly in DB (simulating verified Google bootstrap)
    admin_user = db_session.query(User).filter(User.email == admin_email).first()
    assert admin_user is not None
    admin_user.role = "admin"
    admin_user.auth_provider = "google"
    admin_user.last_login_at = datetime.utcnow()
    db_session.commit()
    db_session.refresh(admin_user)
    admin_id = admin_user.id
    admin_headers = {"Authorization": f"Bearer {auth_service.create_access_token(admin_user)}"}

    # 2. Normal student cannot access /api/admin/*
    stu_login = client.post(
        "/api/auth/dev-login",
        json={"email": f"normal-{uuid.uuid4().hex[:6]}@test.local", "full_name": "Học sinh A", "role": "student"},
    )
    assert stu_login.status_code == 200
    stu_headers = {"Authorization": f"Bearer {stu_login.json()['access_token']}"}
    forbidden = client.get("/api/admin/stats", headers=stu_headers)
    assert forbidden.status_code == 403

    # 3. Admin stats & create user
    stats = client.get("/api/admin/stats", headers=admin_headers)
    assert stats.status_code == 200
    assert stats.json()["admin_users"] >= 1

    target_email = f"target-{uuid.uuid4().hex[:6]}@test.local"
    created = client.post(
        "/api/admin/users",
        headers=admin_headers,
        json={
            "email": target_email,
            "full_name": "Người dùng test",
            "role": "student",
            "grade": 12,
        },
    )
    assert created.status_code == 201
    target_id = created.json()["id"]

    # 4. Admin edit user & promote to teacher
    updated = client.patch(
        f"/api/admin/users/{target_id}",
        headers=admin_headers,
        json={"full_name": "Giáo viên test", "role": "teacher"},
    )
    assert updated.status_code == 200
    assert updated.json()["role"] == "teacher"

    # 5. Admin ban user -> banned user cannot log in
    banned = client.post(
        f"/api/admin/users/{target_id}/ban",
        headers=admin_headers,
        json={"reason": "Vi phạm nội quy"},
    )
    assert banned.status_code == 200
    assert banned.json()["is_active"] is False
    assert banned.json()["ban_reason"] == "Vi phạm nội quy"

    blocked_login = client.post(
        "/api/auth/dev-login",
        json={"email": target_email, "full_name": "Giáo viên test"},
    )
    assert blocked_login.status_code == 403

    # 6. Admin unban user -> can log in again
    unbanned = client.post(f"/api/admin/users/{target_id}/unban", headers=admin_headers)
    assert unbanned.status_code == 200
    assert unbanned.json()["is_active"] is True

    # 7. Super Admin cannot be banned, deleted, or demoted
    assert client.post(f"/api/admin/users/{admin_id}/ban", headers=admin_headers).status_code in (400, 403)
    assert client.delete(f"/api/admin/users/{admin_id}", headers=admin_headers).status_code in (400, 403)
    assert (
        client.patch(
            f"/api/admin/users/{admin_id}",
            headers=admin_headers,
            json={"role": "student"},
        ).status_code
        in (400, 403)
    )

    # 8. Admin delete target user
    deleted = client.delete(f"/api/admin/users/{target_id}", headers=admin_headers)
    assert deleted.status_code == 200
    assert deleted.json()["ok"] is True

    # 9. Admin create, update, and delete lesson
    ls_create = client.post(
        "/api/admin/lessons",
        headers=admin_headers,
        json={
            "subject_id": "physics",
            "grade": 11,
            "book_series": "KNTT",
            "chapter": "Chương Test",
            "title": "Bài học Admin Test",
            "summary": "Tóm tắt",
            "sim_type": "none",
            "theory_markdown": "# Nội dung test",
        },
    )
    assert ls_create.status_code == 201
    ls_id = ls_create.json()["id"]

    ls_patch = client.patch(
        f"/api/admin/lessons/{ls_id}",
        headers=admin_headers,
        json={"title": "Bài học Admin Updated"},
    )
    assert ls_patch.status_code == 200
    assert ls_patch.json()["title"] == "Bài học Admin Updated"

    ls_del = client.delete(f"/api/admin/lessons/{ls_id}", headers=admin_headers)
    assert ls_del.status_code == 200
