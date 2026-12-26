"""Black-box acceptance & regression tests for Sagedawn Milestone 3.

Covers SPEC.md §7 items 1-5:
1. Seed/schema invariants (`is_system`, `onboarding_completed`, `user_lesson_progress`, non-destructive seed).
2. 100% multi-user & guest data isolation across lessons, quizzes, resources, simulations, and exams,
   plus `Lesson.is_completed` non-mutation, unscoped-anonymous quiz bucket compatibility, and `403` guards.
3. Unified `POST /api/auth/claim-guest-data` across all 6 data categories, idempotency, conflict resolution,
   and cross-user anti-theft safety.
4. Real `GET /api/users/me/dashboard` (UTC+7 streaks, subject/grade completion %, exam averages,
   weak chapters <75%, saved simulations, bookmarks, personal resources, 8 achievements).
5. Production auth lock (`APP_ENV=production` forces `DEV_AUTH_ENABLED=false` & 403),
   Google OAuth 2.0 CSRF `state` + nonce/exchange anti-replay + mocked token/userinfo callback,
   `onboarding_completed` lifecycle, `PATCH /api/auth/me`, `POST /api/auth/onboarding/skip`,
   and `POST /api/lessons/{id}/progress`.
"""

from __future__ import annotations

import math
import time
import uuid
from datetime import datetime, timedelta
from unittest.mock import MagicMock, patch
from urllib.parse import parse_qs, urlparse

import jwt
from fastapi.testclient import TestClient

from conftest import dev_login_user


def _build_correct_quiz_answers(quiz_questions: list[dict]) -> dict:
    answers: dict = {}
    for q in quiz_questions:
        qt = q["question_type"]
        if qt == "true_false":
            vals = q["correct_answer"]["values"]
            answers[q["id"]] = {"tf": [bool(v) for v in vals]}
        elif qt == "short_answer":
            acc = q["correct_answer"]["accepted"][0]
            answers[q["id"]] = {"text": str(acc)}
        else:
            answers[q["id"]] = {"choice": int(q["correct_index"])}
    return answers


def test_seed_system_flags_and_non_destructive_upsert(client: TestClient, db_session):
    from app.models import (
        Lesson,
        LessonResource,
        SavedSimulation,
        User,
        UserLessonProgress,
    )
    from app.seed import seed_database

    # Seeded starter resources & simulations must have is_system=True and no owner
    starter_resources = (
        db_session.query(LessonResource)
        .filter(LessonResource.id.like("res-%"))
        .all()
    )
    assert len(starter_resources) >= 1
    assert all(r.is_system is True and r.user_id is None and r.client_session_id is None for r in starter_resources)

    starter_sims = (
        db_session.query(SavedSimulation)
        .filter(SavedSimulation.id.like("sim-preset-%"))
        .all()
    )
    assert len(starter_sims) >= 7
    assert all(s.is_system is True and s.user_id is None and s.client_session_id is None for s in starter_sims)

    # Starter community users must have onboarding_completed=True
    starter_users = db_session.query(User).filter(User.id.like("usr-seed-%")).all()
    assert len(starter_users) >= 1
    assert all(u.onboarding_completed is True for u in starter_users)

    # Create user progress & personal items, run seed_database(force=False), confirm untouched
    u = dev_login_user(client, email=f"seed-safe-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers = {"Authorization": f"Bearer {u['access_token']}"}
    assert client.post("/api/lessons/phys-10-kntt-1/progress", headers=headers, json={"is_completed": True}).status_code == 200
    res_resp = client.post(
        "/api/lessons/phys-10-kntt-1/resources",
        headers=headers,
        data={"resource_type": "note", "title": "Personal Note", "content": "Keep me"},
    )
    assert res_resp.status_code == 201
    res_id = res_resp.json()["id"]

    sim_resp = client.post(
        "/api/simulations",
        headers=headers,
        json={
            "lesson_id": "phys-10-kntt-1",
            "sim_type": "projectile_drag",
            "title": "Personal Sim",
            "author_role": "student",
            "description": "Keep me",
            "params_json": {"v0": 20},
        },
    )
    assert sim_resp.status_code == 201
    sim_id = sim_resp.json()["id"]

    seed_database(db_session, force=False)
    db_session.expire_all()

    assert db_session.query(Lesson).count() == 97
    assert (
        db_session.query(UserLessonProgress)
        .filter(
            UserLessonProgress.user_id == u["user"]["id"],
            UserLessonProgress.lesson_id == "phys-10-kntt-1",
            UserLessonProgress.is_completed.is_(True),
        )
        .first()
        is not None
    )
    assert db_session.query(LessonResource).filter(LessonResource.id == res_id, LessonResource.is_system.is_(False)).first() is not None
    assert db_session.query(SavedSimulation).filter(SavedSimulation.id == sim_id, SavedSimulation.is_system.is_(False)).first() is not None


def test_multi_user_and_guest_isolation_and_delete_guards(client: TestClient, db_session):
    from app.models import Lesson

    lesson_id = "phys-10-kntt-1"
    detail_init = client.get(f"/api/lessons/{lesson_id}").json()
    quiz_answers = _build_correct_quiz_answers(detail_init["quiz_questions"])

    user_a = dev_login_user(client, email=f"iso3-a-{uuid.uuid4().hex[:8]}@sagedawn.local", grade=10)
    headers_a = {"Authorization": f"Bearer {user_a['access_token']}"}
    user_b = dev_login_user(client, email=f"iso3-b-{uuid.uuid4().hex[:8]}@sagedawn.local", grade=10)
    headers_b = {"Authorization": f"Bearer {user_b['access_token']}"}
    guest_a = {"X-Client-Session": str(uuid.uuid4())}
    guest_b = {"X-Client-Session": str(uuid.uuid4())}

    # 1. User A submits quiz (>=50%) -> completes lesson for User A ONLY
    sub_a = client.post(f"/api/lessons/{lesson_id}/quiz-submit", headers=headers_a, json={"answers": quiz_answers})
    assert sub_a.status_code == 200
    assert sub_a.json()["is_completed"] is True

    # Invariant: Lesson.is_completed in DB must NEVER be mutated to True
    db_session.expire_all()
    lesson_row = db_session.query(Lesson).filter(Lesson.id == lesson_id).first()
    assert lesson_row is not None
    assert lesson_row.is_completed is False

    # User A sees completed across subjects, lessons, search, detail
    subj_a = next(s for s in client.get("/api/subjects", headers=headers_a, params={"grade": 10}).json() if s["id"] == "physics")
    assert subj_a["completed_lessons"] >= 1
    les_a = next(l for l in client.get("/api/lessons", headers=headers_a, params={"subject": "physics", "grade": 10}).json() if l["id"] == lesson_id)
    assert les_a["is_completed"] is True
    assert les_a["best_score"] is not None and les_a["best_score"] >= 3.0
    det_a = client.get(f"/api/lessons/{lesson_id}", headers=headers_a).json()
    assert det_a["is_completed"] is True
    assert len(det_a["quiz_attempts"]) == 1
    search_a = client.get("/api/search", headers=headers_a, params={"q": detail_init["title"]}).json()
    hit_a = next(r for r in search_a["results"] if r["id"] == lesson_id)
    assert hit_a["is_completed"] is True

    # User B, Guest A, Guest B see is_completed=False and 0 quiz attempts
    for other_name, other_h in [("user_b", headers_b), ("guest_a", guest_a), ("guest_b", guest_b)]:
        subj_o = next(s for s in client.get("/api/subjects", headers=other_h, params={"grade": 10}).json() if s["id"] == "physics")
        assert subj_o["completed_lessons"] == 0, f"{other_name} leaked completed_lessons"
        les_o = next(l for l in client.get("/api/lessons", headers=other_h, params={"subject": "physics", "grade": 10}).json() if l["id"] == lesson_id)
        assert les_o["is_completed"] is False, f"{other_name} leaked lesson is_completed"
        assert les_o["best_score"] is None, f"{other_name} leaked best_score"
        det_o = client.get(f"/api/lessons/{lesson_id}", headers=other_h).json()
        assert det_o["is_completed"] is False
        assert det_o["quiz_attempts"] == []

    # 2. Personal lesson_resources isolation & 403 delete guards
    res_a = client.post(
        f"/api/lessons/{lesson_id}/resources",
        headers=headers_a,
        data={"resource_type": "note", "title": "Ghi chú riêng User A", "content": "Secret A"},
    )
    assert res_a.status_code == 201
    res_a_data = res_a.json()
    assert res_a_data["is_system"] is False

    res_ga = client.post(
        f"/api/lessons/{lesson_id}/resources",
        headers=guest_a,
        data={"resource_type": "link", "title": "Link riêng Guest A", "content": "https://example.com/a"},
    )
    assert res_ga.status_code == 201
    res_ga_data = res_ga.json()
    assert res_ga_data["is_system"] is False

    det_a_res = {r["id"]: r for r in client.get(f"/api/lessons/{lesson_id}", headers=headers_a).json()["resources"]}
    det_b_res = {r["id"]: r for r in client.get(f"/api/lessons/{lesson_id}", headers=headers_b).json()["resources"]}
    det_ga_res = {r["id"]: r for r in client.get(f"/api/lessons/{lesson_id}", headers=guest_a).json()["resources"]}
    det_gb_res = {r["id"]: r for r in client.get(f"/api/lessons/{lesson_id}", headers=guest_b).json()["resources"]}

    assert res_a_data["id"] in det_a_res and res_ga_data["id"] not in det_a_res
    assert res_a_data["id"] not in det_b_res and res_ga_data["id"] not in det_b_res
    assert res_ga_data["id"] in det_ga_res and res_a_data["id"] not in det_ga_res
    assert res_ga_data["id"] not in det_gb_res and res_a_data["id"] not in det_gb_res

    # Shared system resource is visible to all and cannot be deleted by anyone (403)
    system_res_id = next((rid for rid, r in det_b_res.items() if r.get("is_system") is True), None)
    if system_res_id:
        assert client.delete(f"/api/resources/{system_res_id}").status_code == 403
        assert client.delete(f"/api/resources/{system_res_id}", headers=headers_a).status_code == 403
        assert client.delete(f"/api/resources/{system_res_id}", headers=guest_a).status_code == 403

    # Cross-user / cross-guest resource delete -> 403
    assert client.delete(f"/api/resources/{res_a_data['id']}", headers=headers_b).status_code == 403
    assert client.delete(f"/api/resources/{res_a_data['id']}", headers=guest_a).status_code == 403
    assert client.delete(f"/api/resources/{res_a_data['id']}").status_code == 403
    assert client.delete(f"/api/resources/{res_ga_data['id']}", headers=guest_b).status_code == 403
    assert client.delete(f"/api/resources/{res_ga_data['id']}", headers=headers_b).status_code == 403

    # Owner delete -> 200
    assert client.delete(f"/api/resources/{res_a_data['id']}", headers=headers_a).status_code == 200
    assert client.delete(f"/api/resources/{res_ga_data['id']}", headers=guest_a).status_code == 200

    # 3. Personal saved_simulations isolation & 403 delete guards
    sim_a = client.post(
        "/api/simulations",
        headers=headers_a,
        json={
            "lesson_id": lesson_id,
            "sim_type": "projectile_drag",
            "title": "Sim riêng User A",
            "author_role": "student",
            "description": "Private A",
            "params_json": {"v0": 25},
        },
    )
    assert sim_a.status_code == 201
    sim_a_data = sim_a.json()
    assert sim_a_data["is_system"] is False

    sim_ga = client.post(
        "/api/simulations",
        headers=guest_a,
        json={
            "lesson_id": lesson_id,
            "sim_type": "projectile_drag",
            "title": "Sim riêng Guest A",
            "author_role": "student",
            "description": "Private Guest A",
            "params_json": {"v0": 30},
        },
    )
    assert sim_ga.status_code == 201
    sim_ga_data = sim_ga.json()
    assert sim_ga_data["is_system"] is False

    sims_a_ids = {s["id"] for s in client.get("/api/simulations", headers=headers_a).json()}
    sims_b_ids = {s["id"] for s in client.get("/api/simulations", headers=headers_b).json()}
    sims_ga_ids = {s["id"] for s in client.get("/api/simulations", headers=guest_a).json()}
    sims_gb_ids = {s["id"] for s in client.get("/api/simulations", headers=guest_b).json()}

    assert sim_a_data["id"] in sims_a_ids and sim_ga_data["id"] not in sims_a_ids
    assert sim_a_data["id"] not in sims_b_ids and sim_ga_data["id"] not in sims_b_ids
    assert sim_ga_data["id"] in sims_ga_ids and sim_a_data["id"] not in sims_ga_ids
    assert sim_ga_data["id"] not in sims_gb_ids and sim_a_data["id"] not in sims_gb_ids

    # Seeded system simulations cannot be deleted by anyone (403)
    assert client.delete("/api/simulations/sim-preset-bai12-young", headers=headers_a).status_code == 403
    assert client.delete("/api/simulations/sim-preset-bai12-young", headers=guest_a).status_code == 403
    assert client.delete("/api/simulations/sim-preset-bai12-young").status_code == 403

    # Cross-owner simulation delete -> 403
    assert client.delete(f"/api/simulations/{sim_a_data['id']}", headers=headers_b).status_code == 403
    assert client.delete(f"/api/simulations/{sim_a_data['id']}", headers=guest_a).status_code == 403
    assert client.delete(f"/api/simulations/{sim_ga_data['id']}", headers=guest_b).status_code == 403
    assert client.delete(f"/api/simulations/{sim_ga_data['id']}", headers=headers_b).status_code == 403

    # Owner simulation delete -> 200
    assert client.delete(f"/api/simulations/{sim_a_data['id']}", headers=headers_a).status_code == 200
    assert client.delete(f"/api/simulations/{sim_ga_data['id']}", headers=guest_a).status_code == 200

    # 4. Same browser shared X-Client-Session must not leak User A's records to User B
    shared_cid = str(uuid.uuid4())
    assert client.post(
        "/api/lessons/math-10-kntt-1/progress",
        headers={**headers_a, "X-Client-Session": shared_cid},
        json={"is_completed": True},
    ).status_code == 200
    det_b_shared = client.get(
        "/api/lessons/math-10-kntt-1",
        headers={**headers_b, "X-Client-Session": shared_cid},
    ).json()
    assert det_b_shared["is_completed"] is False


def test_lesson_progress_endpoint_and_unscoped_anonymous_quiz_bucket(client: TestClient):
    lesson_id = "chem-10-kntt-1"
    # Nonexistent lesson -> 404
    assert client.post("/api/lessons/no-such-lesson-xyz/progress", json={"is_completed": True}).status_code == 404

    # Unscoped anonymous caller (no JWT, no X-Client-Session) -> 200 without persisting user progress
    anon_prog = client.post(f"/api/lessons/{lesson_id}/progress", json={"is_completed": True})
    assert anon_prog.status_code == 200
    assert anon_prog.json()["lesson_id"] == lesson_id
    assert anon_prog.json()["is_completed"] is False
    assert anon_prog.json()["completed_at"] is None

    # Authenticated user: progress=False records last_studied_at without completing;
    # progress=True sets is_completed=True & completed_at; subsequent progress=False NEVER reverts True -> False.
    user = dev_login_user(client, email=f"prog-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers = {"Authorization": f"Bearer {user['access_token']}"}

    p1 = client.post(f"/api/lessons/{lesson_id}/progress", headers=headers, json={"is_completed": False})
    assert p1.status_code == 200
    d1 = p1.json()
    assert d1["is_completed"] is False
    assert d1["completed_at"] is None
    assert d1["last_studied_at"] is not None

    p2 = client.post(f"/api/lessons/{lesson_id}/progress", headers=headers, json={"is_completed": True})
    assert p2.status_code == 200
    d2 = p2.json()
    assert d2["is_completed"] is True
    assert d2["completed_at"] is not None

    p3 = client.post(f"/api/lessons/{lesson_id}/progress", headers=headers, json={"is_completed": False})
    assert p3.status_code == 200
    d3 = p3.json()
    assert d3["is_completed"] is True
    assert d3["completed_at"] == d2["completed_at"]

    # Unscoped anonymous quiz submit grades cleanly WITHOUT persisting orphan DB rows
    detail = client.get(f"/api/lessons/{lesson_id}").json()
    answers = _build_correct_quiz_answers(detail["quiz_questions"])
    anon_quiz = client.post(f"/api/lessons/{lesson_id}/quiz-submit", json={"answers": answers})
    assert anon_quiz.status_code == 200
    anon_attempt_id = anon_quiz.json()["attempt_id"]
    assert anon_attempt_id.startswith("ephem-")

    anon_det = client.get(f"/api/lessons/{lesson_id}").json()
    assert all(a["id"] != anon_attempt_id for a in anon_det["quiz_attempts"])

    scoped_guest = {"X-Client-Session": str(uuid.uuid4())}
    assert all(
        a["id"] != anon_attempt_id
        for a in client.get(f"/api/lessons/{lesson_id}", headers=scoped_guest).json()["quiz_attempts"]
    )
    assert all(
        a["id"] != anon_attempt_id
        for a in client.get(f"/api/lessons/{lesson_id}", headers=headers).json()["quiz_attempts"]
    )

    # Empty claim does NOT claim unscoped anonymous quiz attempts
    empty_claim = client.post("/api/auth/claim-guest-data", headers=headers, json={})
    assert empty_claim.status_code == 200
    assert empty_claim.json()["total_claimed"] == 0
    assert all(
        a["id"] != anon_attempt_id
        for a in client.get(f"/api/lessons/{lesson_id}", headers=headers).json()["quiz_attempts"]
    )


def test_unified_claim_guest_data_all_6_categories_idempotency_and_safety(client: TestClient, db_session):
    from app.models import CommunityCollection, CommunityResource, UserLessonProgress

    # Requires Bearer auth
    assert client.post("/api/auth/claim-guest-data", json={"client_session_id": str(uuid.uuid4())}).status_code == 401

    lesson_1 = "phys-10-kntt-1"
    lesson_2 = "math-10-kntt-1"
    guest_cid = str(uuid.uuid4())
    guest_h = {"X-Client-Session": guest_cid}

    # 1. Guest studies lesson_2 (incomplete) & submits quiz on lesson_1 (completed)
    assert client.post(f"/api/lessons/{lesson_2}/progress", headers=guest_h, json={"is_completed": False}).status_code == 200
    q_det = client.get(f"/api/lessons/{lesson_1}", headers=guest_h).json()
    q_ans = _build_correct_quiz_answers(q_det["quiz_questions"])
    assert client.post(f"/api/lessons/{lesson_1}/quiz-submit", headers=guest_h, json={"answers": q_ans}).status_code == 200

    # 2. Guest creates personal lesson resource
    res_resp = client.post(
        f"/api/lessons/{lesson_1}/resources",
        headers=guest_h,
        data={"resource_type": "note", "title": "Guest Claim Note", "content": "From guest"},
    )
    assert res_resp.status_code == 201
    guest_res_id = res_resp.json()["id"]

    # 3. Guest creates personal saved simulation
    sim_resp = client.post(
        "/api/simulations",
        headers=guest_h,
        json={
            "lesson_id": lesson_1,
            "sim_type": "projectile_drag",
            "title": "Guest Claim Sim",
            "author_role": "student",
            "description": "From guest",
            "params_json": {"v0": 18},
        },
    )
    assert sim_resp.status_code == 201
    guest_sim_id = sim_resp.json()["id"]

    # 4. Guest starts and submits an exam attempt
    exam_id = client.get("/api/exams").json()[0]["id"]
    att_resp = client.post(f"/api/exams/{exam_id}/attempts", headers=guest_h, json={"mode": "timed_mock"})
    assert att_resp.status_code == 200
    guest_att_id = att_resp.json()["attempt_id"]
    assert client.post(f"/api/exam-attempts/{guest_att_id}/submit", headers=guest_h).status_code == 200

    # 5. Guest bookmarks two community resources (one will collide with user's existing bookmark!)
    comm_items = client.get("/api/community/resources").json()["items"]
    assert len(comm_items) >= 2
    comm_res_1 = comm_items[0]["id"]
    comm_res_2 = comm_items[1]["id"]
    assert client.post(f"/api/community/resources/{comm_res_1}/save", headers=guest_h).status_code == 200
    assert client.post(f"/api/community/resources/{comm_res_2}/save", headers=guest_h).status_code == 200

    # Create User A WITHOUT X-Client-Session first so we can pre-populate conflicting user rows
    user_a = dev_login_user(client, email=f"claim-u-{uuid.uuid4().hex[:8]}@sagedawn.local", grade=10)
    headers_a = {"Authorization": f"Bearer {user_a['access_token']}"}
    user_a_id = user_a["user"]["id"]

    # User A already has incomplete progress on lesson_1 (should merge to is_completed=True from guest!)
    assert client.post(f"/api/lessons/{lesson_1}/progress", headers=headers_a, json={"is_completed": False}).status_code == 200
    # User A already has bookmark on comm_res_1 (should deduplicate & decrement saves_count)
    save_u1 = client.post(f"/api/community/resources/{comm_res_1}/save", headers=headers_a)
    assert save_u1.status_code == 200
    saves_before_merge = save_u1.json()["saves_count"]

    # Execute unified claim via POST /api/auth/claim-guest-data (requires matching X-Client-Session header)
    claim_resp = client.post(
        "/api/auth/claim-guest-data",
        headers={**headers_a, "X-Client-Session": guest_cid},
        json={"client_session_id": guest_cid},
    )
    assert claim_resp.status_code == 200
    c_data = claim_resp.json()
    assert c_data["claimed_lesson_progress"] >= 2
    assert c_data["claimed_quiz_attempts"] >= 1
    assert c_data["claimed_lesson_resources"] >= 1
    assert c_data["claimed_saved_simulations"] >= 1
    assert c_data["claimed_exam_attempts"] >= 1
    assert c_data["claimed_collections"] >= 1
    assert c_data["total_claimed"] >= 6

    # Verify merged state for User A
    det_after = client.get(f"/api/lessons/{lesson_1}", headers=headers_a).json()
    assert det_after["is_completed"] is True
    assert len(det_after["quiz_attempts"]) >= 1
    assert any(r["id"] == guest_res_id for r in det_after["resources"])
    assert any(s["id"] == guest_sim_id for s in client.get("/api/simulations", headers=headers_a).json())
    assert any(a["attempt_id"] == guest_att_id for a in client.get("/api/exam-attempts", headers=headers_a).json())

    # No duplicate UserLessonProgress rows for (user_a_id, lesson_1)
    db_session.expire_all()
    ulp_rows = (
        db_session.query(UserLessonProgress)
        .filter(UserLessonProgress.user_id == user_a_id, UserLessonProgress.lesson_id == lesson_1)
        .all()
    )
    assert len(ulp_rows) == 1
    assert ulp_rows[0].is_completed is True

    # No duplicate CommunityCollection on comm_res_1, saves_count decremented properly
    col_rows = (
        db_session.query(CommunityCollection)
        .filter(CommunityCollection.resource_id == comm_res_1, CommunityCollection.user_id == user_a_id)
        .all()
    )
    assert len(col_rows) == 1
    res_obj = db_session.query(CommunityResource).filter(CommunityResource.id == comm_res_1).first()
    assert res_obj is not None
    assert res_obj.saves_count == max(0, saves_before_merge - 1)

    # Idempotency: calling claim-guest-data again returns all zeros
    repeat_resp = client.post(
        "/api/auth/claim-guest-data",
        headers={**headers_a, "X-Client-Session": guest_cid},
        json={"client_session_id": guest_cid},
    )
    assert repeat_resp.status_code == 200
    assert repeat_resp.json()["total_claimed"] == 0

    # Cross-user safety: User B replaying guest_cid (or User A's shared cid) cannot steal User A's records
    user_b = dev_login_user(client, email=f"claim-thief-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers_b = {"Authorization": f"Bearer {user_b['access_token']}"}
    steal_resp = client.post(
        "/api/auth/claim-guest-data",
        headers={**headers_b, "X-Client-Session": guest_cid},
        json={"client_session_id": guest_cid},
    )
    assert steal_resp.status_code == 200
    assert steal_resp.json()["total_claimed"] == 0
    assert client.get(f"/api/lessons/{lesson_1}", headers=headers_b).json()["is_completed"] is False

    # Backward-compatible /api/exam-attempts/claim delegates to unified claim helper
    guest_cid_2 = str(uuid.uuid4())
    att2 = client.post(f"/api/exams/{exam_id}/attempts", headers={"X-Client-Session": guest_cid_2}).json()["attempt_id"]
    compat = client.post("/api/exam-attempts/claim", headers={**headers_b, "X-Client-Session": guest_cid_2})
    assert compat.status_code == 200
    assert compat.json()["claimed_count"] == 1
    assert any(a["attempt_id"] == att2 for a in client.get("/api/exam-attempts", headers=headers_b).json())


def test_dashboard_streaks_weak_chapters_and_achievements(client: TestClient, db_session):
    from app.models import (
        Exam,
        ExamAttempt,
        Lesson,
        LessonResource,
        QuizAttempt,
        SavedSimulation,
        UserLessonProgress,
    )

    # 1. Unscoped anonymous dashboard -> zeroed empty structure
    anon_dash = client.get("/api/users/me/dashboard")
    assert anon_dash.status_code == 200
    ad = anon_dash.json()
    assert ad["is_authenticated"] is False
    assert ad["user"] is None
    assert ad["streak"]["current_streak"] == 0
    assert ad["overview"]["total_lessons"] == 97
    assert ad["overview"]["total_completed_lessons"] == 0
    assert len(ad["achievements"]) == 8

    # 2. Guest dashboard is isolated per X-Client-Session
    guest_h = {"X-Client-Session": str(uuid.uuid4())}
    assert client.post("/api/lessons/phys-10-kntt-1/progress", headers=guest_h, json={"is_completed": True}).status_code == 200
    gd = client.get("/api/users/me/dashboard", headers=guest_h).json()
    assert gd["is_authenticated"] is False
    assert gd["overview"]["total_completed_lessons"] == 1
    assert gd["streak"]["current_streak"] == 1
    assert gd["streak"]["studied_today"] is True
    assert client.get("/api/users/me/dashboard", headers={"X-Client-Session": str(uuid.uuid4())}).json()["overview"]["total_completed_lessons"] == 0

    # 3. Authenticated user: synthetic UTC+7 streak history (3-day older streak + 2-day current streak ending today),
    # weak chapters (<75%), exam averages, saved sim, personal resource, bookmark, and achievements.
    user_data = dev_login_user(client, email=f"dash-u-{uuid.uuid4().hex[:8]}@sagedawn.local", grade=11)
    uid = user_data["user"]["id"]
    headers = {"Authorization": f"Bearer {user_data['access_token']}"}

    # Compute UTC timestamps corresponding to Vietnam UTC+7 calendar days
    from app.utils.time import utc_now

    now_vn_date = (utc_now() + timedelta(hours=7)).date()

    def vn_day_to_utc(day_offset: int, vn_hour: int = 10) -> datetime:
        target_date = now_vn_date + timedelta(days=day_offset)
        dt_vn = datetime(target_date.year, target_date.month, target_date.day, vn_hour, 30, 0)
        return dt_vn - timedelta(hours=7)

    all_lessons = db_session.query(Lesson).order_by(Lesson.grade.asc(), Lesson.sort_order.asc()).all()
    assert len(all_lessons) == 97
    sample_lessons = all_lessons[:5]

    # Older 3-day streak: days -6, -5, -4 -> longest_streak = 3
    # Gap at day -3 and -2
    # Current 2-day streak: days -1, 0 -> current_streak = 2, active_days_total = 5
    day_offsets = [-6, -5, -4, -1, 0]
    for idx, les in enumerate(sample_lessons):
        ts = vn_day_to_utc(day_offsets[idx], vn_hour=1 if idx == 4 else 14)  # idx=4 tests early VN morning (UTC prev day!)
        db_session.add(
            UserLessonProgress(
                id=f"ulp-{uuid.uuid4().hex[:12]}",
                user_id=uid,
                client_session_id=None,
                lesson_id=les.id,
                is_completed=True,
                completed_at=ts,
                last_studied_at=ts,
            )
        )

    # Low-score quiz on sample_lessons[0] -> 1/4 = 25% (<75% weak chapter!)
    db_session.add(
        QuizAttempt(
            id=f"att-{uuid.uuid4().hex[:10]}",
            lesson_id=sample_lessons[0].id,
            user_id=uid,
            client_session_id=None,
            score=1.0,
            total=4.0,
            answers_json={},
            submitted_at=vn_day_to_utc(0, 9),
        )
    )
    # High-score quiz on sample_lessons[1] -> 4/4 = 100% (should NOT appear in weak_chapters)
    db_session.add(
        QuizAttempt(
            id=f"att-{uuid.uuid4().hex[:10]}",
            lesson_id=sample_lessons[1].id,
            user_id=uid,
            client_session_id=None,
            score=4.0,
            total=4.0,
            answers_json={},
            submitted_at=vn_day_to_utc(0, 9),
        )
    )

    # Submitted ExamAttempt with score 8.5 (unlocks first_exam & exam_8plus) and a weak exam chapter (50%)
    exam = db_session.query(Exam).first()
    assert exam is not None
    db_session.add(
        ExamAttempt(
            id=f"eatt-{uuid.uuid4().hex[:12]}",
            exam_id=exam.id,
            user_id=uid,
            client_session_id=None,
            mode="timed_mock",
            status="submitted",
            answers_json={},
            flagged_ids_json=[],
            score=8.5,
            max_score=10.0,
            correct_count=20,
            total_questions=22,
            chapter_stats_json=[
                {"chapter": "Chương yếu từ Đề thi", "earned": 1.0, "possible": 2.0, "percent": 50.0, "correct": 1, "total": 2},
                {"chapter": "Chương mạnh từ Đề thi", "earned": 3.6, "possible": 4.0, "percent": 90.0, "correct": 4, "total": 4},
            ],
            time_spent_seconds=900,
            started_at=vn_day_to_utc(-1, 19),
            updated_at=vn_day_to_utc(-1, 19),
            submitted_at=vn_day_to_utc(-1, 19),
        )
    )

    # Personal simulation & personal resource
    db_session.add(
        SavedSimulation(
            id=f"sim-{uuid.uuid4().hex[:10]}",
            lesson_id=sample_lessons[0].id,
            sim_type="spring_pendulum",
            title="Lab Dashboard Test",
            author_role="student",
            description="Saved for dashboard",
            params_json={"k": 100},
            user_id=uid,
            client_session_id=None,
            is_system=False,
            created_at=vn_day_to_utc(0, 8),
        )
    )
    db_session.add(
        LessonResource(
            id=f"res-{uuid.uuid4().hex[:10]}",
            lesson_id=sample_lessons[0].id,
            resource_type="note",
            title="Resource Dashboard Test",
            content="Note for dashboard",
            user_id=uid,
            client_session_id=None,
            is_system=False,
            created_at=vn_day_to_utc(0, 8),
        )
    )
    db_session.commit()

    # Bookmark 1 community resource via API
    comm_id = client.get("/api/community/resources").json()["items"][0]["id"]
    assert client.post(f"/api/community/resources/{comm_id}/save", headers=headers).status_code == 200

    dash_resp = client.get("/api/users/me/dashboard", headers=headers)
    assert dash_resp.status_code == 200
    d = dash_resp.json()

    assert d["is_authenticated"] is True
    assert d["user"]["id"] == uid
    assert d["streak"]["current_streak"] == 2
    assert d["streak"]["longest_streak"] == 3
    assert d["streak"]["active_days_total"] == 5
    assert d["streak"]["studied_today"] is True
    assert d["streak"]["last_active_date"] == now_vn_date.isoformat()

    ov = d["overview"]
    assert ov["total_lessons"] == 97
    assert ov["total_completed_lessons"] == 5
    assert ov["total_quiz_attempts"] == 2
    assert math.isclose(ov["average_quiz_percent"], 62.5, abs_tol=0.2)
    assert ov["total_exam_attempts"] == 1
    assert math.isclose(ov["average_exam_score"], 8.5, abs_tol=0.01)
    assert math.isclose(ov["best_exam_score"], 8.5, abs_tol=0.01)
    assert ov["saved_simulations_count"] == 1
    assert ov["bookmarks_count"] == 1

    assert len(d["subject_progress"]) == 3
    assert [gp["grade"] for gp in d["grade_progress"]] == [10, 11, 12]
    assert sum(gp["total_lessons"] for gp in d["grade_progress"]) == 97
    assert sum(gp["completed_lessons"] for gp in d["grade_progress"]) == 5

    weak_chapters = d["weak_chapters"]
    weak_names = {w["chapter"] for w in weak_chapters}
    assert sample_lessons[0].chapter in weak_names
    assert "Chương yếu từ Đề thi" in weak_names
    assert "Chương mạnh từ Đề thi" not in weak_names
    assert all(w["accuracy_percent"] < 75.0 for w in weak_chapters)

    assert len(d["saved_simulations"]) == 1
    assert d["saved_simulations"][0]["title"] == "Lab Dashboard Test"
    assert len(d["bookmarks"]) == 1
    assert d["bookmarks"][0]["id"] == comm_id
    assert len(d["personal_resources"]) == 1
    assert d["personal_resources"][0]["title"] == "Resource Dashboard Test"

    badges = {b["id"]: b for b in d["achievements"]}
    assert set(badges.keys()) == {
        "first_lesson",
        "five_lessons",
        "twenty_lessons",
        "streak_3",
        "streak_7",
        "first_exam",
        "exam_8plus",
        "lab_explorer",
    }
    assert badges["first_lesson"]["unlocked"] is True
    assert badges["five_lessons"]["unlocked"] is True
    assert badges["twenty_lessons"]["unlocked"] is False
    assert badges["streak_3"]["unlocked"] is True
    assert badges["streak_7"]["unlocked"] is False
    assert badges["first_exam"]["unlocked"] is True
    assert badges["exam_8plus"]["unlocked"] is True
    assert badges["lab_explorer"]["unlocked"] is True


def test_google_oauth_state_replay_onboarding_and_production_lock(client: TestClient, monkeypatch):
    from app.services import auth_service

    # 1. Production lock: APP_ENV=production MUST force DEV_AUTH_ENABLED=false even if DEV_AUTH_ENABLED=true
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("JWT_SECRET_KEY", "prod-secret-key-at-least-32-characters-long")
    monkeypatch.setenv("DEV_AUTH_ENABLED", "true")

    assert auth_service.is_dev_auth_enabled() is False
    cfg_prod = client.get("/api/auth/config").json()
    assert cfg_prod["dev_login_enabled"] is False
    assert client.post("/api/auth/dev-login", json={"email": "hacker@sagedawn.local"}).status_code == 403

    # Restore development env for OAuth & onboarding flow tests
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("DEV_AUTH_ENABLED", "true")
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "mock-google-client-id.apps.googleusercontent.com")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "mock-google-client-secret")
    monkeypatch.setenv("GOOGLE_REDIRECT_URI", "http://localhost:8000/api/auth/google/callback")
    monkeypatch.setenv("FRONTEND_URL", "https://sagedawn.vercel.app")

    # 2. /api/auth/google/login -> 302 redirect + state JWT + sagedawn_oauth_state cookie
    login_resp = client.get("/api/auth/google/login", follow_redirects=False)
    assert login_resp.status_code == 302
    loc = login_resp.headers["location"]
    assert loc.startswith("https://accounts.google.com/o/oauth2/v2/auth")
    parsed_q = parse_qs(urlparse(loc).query)
    state_token = parsed_q["state"][0]
    state_claims = jwt.decode(
        state_token,
        auth_service.get_jwt_secret(),
        algorithms=[auth_service.get_jwt_algorithm()],
        issuer=auth_service.JWT_ISSUER,
        audience=auth_service.JWT_AUDIENCE,
    )
    assert state_claims["type"] == "oauth_state"
    assert "nonce" in state_claims
    cookie_nonce = login_resp.cookies.get("sagedawn_oauth_state")
    assert cookie_nonce == state_claims["nonce"]

    # 3. Mismatched sagedawn_oauth_state cookie -> 401
    client.cookies.clear()
    client.cookies.set("sagedawn_oauth_state", "wrong-nonce-cookie")
    mismatch_resp = client.get(
        "/api/auth/google/callback",
        params={"code": "fake-code", "state": state_token},
        follow_redirects=False,
    )
    assert mismatch_resp.status_code == 401

    # 4. Valid state + mocked Google token/userinfo -> creates user with onboarding_completed=False,
    # redirects to FRONTEND_URL/#oauth_code=... (URL fragment)
    google_email = f"google-new-{uuid.uuid4().hex[:8]}@gmail.com"
    google_sub = f"gsub-{uuid.uuid4().hex[:12]}"

    token_resp = MagicMock(status_code=200)
    token_resp.json.return_value = {"access_token": "google-access-tok"}
    userinfo_resp = MagicMock(status_code=200)
    userinfo_resp.json.return_value = {
        "sub": google_sub,
        "email": google_email,
        "email_verified": True,
        "name": "Nguyễn OAuth Mới",
        "picture": "https://example.com/avatar.png",
    }

    with patch("app.services.auth_service.httpx.Client") as mock_http:
        inst = mock_http.return_value.__enter__.return_value
        inst.post.return_value = token_resp
        inst.get.return_value = userinfo_resp

        client.cookies.clear()
        client.cookies.set("sagedawn_oauth_state", cookie_nonce)
        cb_resp = client.get(
            "/api/auth/google/callback",
            params={"code": "valid-google-auth-code", "state": state_token},
            follow_redirects=False,
        )
        assert cb_resp.status_code == 302
        cb_loc = cb_resp.headers["location"]
        assert cb_loc.startswith("https://sagedawn.vercel.app/#oauth_code=")
        oauth_code = parse_qs(urlparse(cb_loc).fragment)["oauth_code"][0]

        # Replaying the SAME state token must be rejected with 401 (anti-replay nonce)
        client.cookies.clear()
        client.cookies.set("sagedawn_oauth_state", cookie_nonce)
        replay_state_resp = client.get(
            "/api/auth/google/callback",
            params={"code": "valid-google-auth-code", "state": state_token},
            follow_redirects=False,
        )
        assert replay_state_resp.status_code == 401
        client.cookies.clear()

    # 5. Exchange oauth_code with guest session -> auto-claims guest data, onboarding_completed=False
    guest_cid = str(uuid.uuid4())
    assert client.post(
        "/api/lessons/phys-10-kntt-1/progress",
        headers={"X-Client-Session": guest_cid},
        json={"is_completed": True},
    ).status_code == 200

    ex_resp = client.post(
        "/api/auth/oauth-exchange",
        headers={"X-Client-Session": guest_cid},
        json={"code": oauth_code},
    )
    assert ex_resp.status_code == 200
    ex_data = ex_resp.json()
    assert ex_data["user"]["email"] == google_email
    assert ex_data["user"]["auth_provider"] == "google"
    assert ex_data["user"]["onboarding_completed"] is False

    # Replaying oauth_code -> 401 (single-use jti)
    replay_ex = client.post("/api/auth/oauth-exchange", json={"code": oauth_code})
    assert replay_ex.status_code == 401

    g_headers = {"Authorization": f"Bearer {ex_data['access_token']}"}
    assert client.get("/api/lessons/phys-10-kntt-1", headers=g_headers).json()["is_completed"] is True

    # 6. Complete onboarding via PATCH /api/auth/me
    patch_resp = client.patch(
        "/api/auth/me",
        headers=g_headers,
        json={"grade": 11, "role": "student", "school": "THPT Chu Văn An", "province": "Hà Nội", "onboarding_completed": True},
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["onboarding_completed"] is True
    assert patch_resp.json()["grade"] == 11

    # 7. New dev-login without grade starts with onboarding_completed=False -> POST /api/auth/onboarding/skip sets True
    dev_no_grade = client.post(
        "/api/auth/dev-login",
        json={"email": f"skip-{uuid.uuid4().hex[:8]}@sagedawn.local", "full_name": "Skipper"},
    )
    assert dev_no_grade.status_code == 200
    skip_user = dev_no_grade.json()
    assert skip_user["user"]["onboarding_completed"] is False

    skip_headers = {"Authorization": f"Bearer {skip_user['access_token']}"}
    skip_resp = client.post("/api/auth/onboarding/skip", headers=skip_headers)
    assert skip_resp.status_code == 200
    assert skip_resp.json()["onboarding_completed"] is True

    # Repeat dev-login WITHOUT grade must NEVER reset onboarding_completed=True back to False
    repeat_dev = client.post(
        "/api/auth/dev-login",
        json={"email": skip_user["user"]["email"], "full_name": "Skipper"},
    )
    assert repeat_dev.status_code == 200
    assert repeat_dev.json()["user"]["onboarding_completed"] is True

    # 8. State JWT with wrong type rejected with 401
    bad_state = jwt.encode(
        {"type": "access", "nonce": "fake", "iat": int(time.time()), "exp": int(time.time()) + 60},
        auth_service.get_jwt_secret(),
        algorithm=auth_service.get_jwt_algorithm(),
    )
    assert client.get(
        "/api/auth/google/callback",
        params={"code": "c", "state": bad_state},
        follow_redirects=False,
    ).status_code == 401
