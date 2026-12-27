"""Phase 5A architecture tests: shared utils, bounded LRU cache, pagination, X-Total-Count, and N+1 fix."""

from __future__ import annotations

import uuid
from datetime import datetime, timezone
from types import SimpleNamespace

from fastapi.testclient import TestClient
from sqlalchemy import event

from app.database import engine
from app.models import CommunityComment, CommunityResource, Lesson, User, UserLessonProgress
from app.routers import admin as admin_router
from app.routers import community as community_router
from app.routers import exams as exams_router
from app.routers import lessons as lessons_router
from app.services import auth_service
from app.utils import normalize_vn as pkg_normalize_vn
from app.utils import utc_now as pkg_utc_now
from app.utils.text import normalize_vn
from app.utils.time import utc_now


def _make_admin_headers(db_session) -> tuple[User, dict[str, str]]:
    now = utc_now()
    admin_user = User(
        id=f"usr-p5a-admin-{uuid.uuid4().hex[:8]}",
        email=f"p5a-admin-{uuid.uuid4().hex[:8]}@sagedawn.local",
        full_name="Phase 5A Admin",
        role="admin",
        auth_provider="google",
        is_active=True,
        onboarding_completed=True,
        token_version=0,
        created_at=now,
        last_login_at=now,
    )
    db_session.add(admin_user)
    db_session.commit()
    db_session.refresh(admin_user)
    return admin_user, {"Authorization": f"Bearer {auth_service.create_access_token(admin_user)}"}


def _make_fake_lesson(idx: int, *, title: str | None = None, chapter: str = "Chuong 1", sim_type: str = "none"):
    return SimpleNamespace(
        id=f"fake-lesson-{idx}",
        subject_id="physics",
        grade=11,
        book_series="KNTT",
        chapter=chapter,
        title=title if title is not None else f"Bài học số {idx}",
        summary=f"Tóm tắt {idx}",
        sim_type=sim_type,
        theory_markdown=f"Nội dung lý thuyết {idx}",
    )


def test_shared_utils_normalize_vn_and_reexports():
    assert normalize_vn("") == ""
    assert normalize_vn("  Đường  thẳng  &  Mặt phẳng — Sóng âm  ") == "duong thang & mat phang — song am"
    assert normalize_vn("ĐỘNG NĂNG cực đại") == "dong nang cuc dai"
    assert pkg_normalize_vn is normalize_vn
    # Routers share app.utils.text without cross-router coupling; lessons keeps re-export
    assert lessons_router.normalize_vn is normalize_vn
    assert admin_router.normalize_vn is normalize_vn
    assert community_router.normalize_vn is normalize_vn
    assert exams_router.normalize_vn is normalize_vn


def test_utc_now_returns_naive_utc():
    now_helper = utc_now()
    now_ref = datetime.now(timezone.utc).replace(tzinfo=None)
    assert pkg_utc_now is utc_now
    assert now_helper.tzinfo is None
    assert abs((now_ref - now_helper).total_seconds()) < 2.0


def test_lesson_norm_cache_lru_bounds_and_content_hash_invalidation():
    lessons_router.clear_lesson_norm_cache()
    try:
        max_size = lessons_router._NORM_LESSON_CACHE_MAX_SIZE
        assert max_size == 512

        # Fill cache to capacity (0 .. 511)
        for i in range(max_size):
            lessons_router._get_norm_fields(_make_fake_lesson(i))
        assert len(lessons_router._NORM_LESSON_CACHE) == max_size

        # Touch lesson 0 so it becomes MRU; lesson 1 should be evicted when adding lesson 512
        first_lesson = _make_fake_lesson(0)
        first_key = (first_lesson.id, lessons_router._lesson_content_hash(first_lesson))
        second_lesson = _make_fake_lesson(1)
        second_key = (second_lesson.id, lessons_router._lesson_content_hash(second_lesson))
        lessons_router._get_norm_fields(first_lesson)

        lessons_router._get_norm_fields(_make_fake_lesson(max_size))
        assert len(lessons_router._NORM_LESSON_CACHE) == max_size
        assert first_key in lessons_router._NORM_LESSON_CACHE
        assert second_key not in lessons_router._NORM_LESSON_CACHE

        # Equal-length title edit and chapter/sim_type edits must invalidate via content hash
        orig = _make_fake_lesson(999, title="ABCD", chapter="C1", sim_type="none")
        orig_fields = lessons_router._get_norm_fields(orig)
        assert orig_fields[0] == "abcd"

        edited_title = _make_fake_lesson(999, title="WXYZ", chapter="C1", sim_type="none")
        edited_fields = lessons_router._get_norm_fields(edited_title)
        assert edited_fields[0] == "wxyz"

        edited_sim = _make_fake_lesson(999, title="WXYZ", chapter="C2", sim_type="em_wave")
        edited_sim_fields = lessons_router._get_norm_fields(edited_sim)
        assert edited_sim_fields[1] == "c2"
        assert "song dien tu" in edited_sim_fields[3]
        assert len(lessons_router._NORM_LESSON_CACHE) <= max_size
    finally:
        lessons_router.clear_lesson_norm_cache()


def test_lessons_and_exams_pagination_and_total_count_header(client: TestClient):
    # Backwards-compatible default returns all 97 lessons
    full_lessons = client.get("/api/lessons")
    assert full_lessons.status_code == 200
    assert int(full_lessons.headers["x-total-count"]) == 97
    assert len(full_lessons.json()) == 97

    # Non-overlapping slices with limit/offset (SQL path)
    p1 = client.get("/api/lessons", params={"limit": 5, "offset": 0})
    p2 = client.get("/api/lessons", params={"limit": 5, "offset": 5})
    assert int(p1.headers["x-total-count"]) == 97
    assert int(p2.headers["x-total-count"]) == 97
    ids_p1 = {x["id"] for x in p1.json()}
    ids_p2 = {x["id"] for x in p2.json()}
    assert len(ids_p1) == 5 and len(ids_p2) == 5 and ids_p1.isdisjoint(ids_p2)

    # Out-of-range offset returns empty array with full X-Total-Count
    empty_page = client.get("/api/lessons", params={"limit": 10, "offset": 500})
    assert empty_page.status_code == 200
    assert empty_page.json() == []
    assert int(empty_page.headers["x-total-count"]) == 97

    # Accent-insensitive search path preserves full X-Total-Count across pagination
    q_all = client.get("/api/lessons", params={"q": "song"})
    total_q = int(q_all.headers["x-total-count"])
    assert total_q == len(q_all.json()) >= 2
    q_page = client.get("/api/lessons", params={"q": "song", "limit": 1, "offset": 1})
    assert int(q_page.headers["x-total-count"]) == total_q
    assert len(q_page.json()) == 1
    assert q_page.json()[0]["id"] == q_all.json()[1]["id"]

    # Exams pagination + X-Total-Count
    exams_all = client.get("/api/exams")
    assert exams_all.status_code == 200
    total_exams = int(exams_all.headers["x-total-count"])
    assert total_exams == len(exams_all.json()) >= 3
    ex_p1 = client.get("/api/exams", params={"limit": 2, "offset": 0})
    ex_p2 = client.get("/api/exams", params={"limit": 2, "offset": 2})
    assert int(ex_p1.headers["x-total-count"]) == total_exams
    assert int(ex_p2.headers["x-total-count"]) == total_exams
    assert {e["id"] for e in ex_p1.json()}.isdisjoint({e["id"] for e in ex_p2.json()})

    # CORS exposes X-Total-Count on actual cross-origin GET responses
    cors_get = client.get(
        "/api/lessons",
        params={"limit": 1},
        headers={"Origin": "http://localhost:5173"},
    )
    assert cors_get.status_code == 200
    expose = cors_get.headers.get("access-control-expose-headers", "")
    assert "x-total-count" in expose.lower()


def test_community_sql_min_rating_and_total_count_header(client: TestClient):
    all_resp = client.get("/api/community/resources", params={"limit": 2, "offset": 0})
    assert all_resp.status_code == 200
    all_data = all_resp.json()
    assert int(all_resp.headers["x-total-count"]) == all_data["total"]
    assert len(all_data["items"]) <= 2

    rated_resp = client.get("/api/community/resources", params={"min_rating": 4.5, "limit": 100})
    assert rated_resp.status_code == 200
    rated_data = rated_resp.json()
    assert int(rated_resp.headers["x-total-count"]) == rated_data["total"]
    assert all(float(item["avg_rating"]) >= 4.5 for item in rated_data["items"])


def test_admin_list_endpoints_pagination_and_total_count(client: TestClient, db_session):
    admin_user, admin_headers = _make_admin_headers(db_session)

    # Ensure at least 2 comments exist so offset slicing is exercised
    res = db_session.query(CommunityResource).first()
    assert res is not None
    created_comments = []
    for i in range(2):
        c = CommunityComment(
            id=f"ccmt-p5a-{uuid.uuid4().hex[:8]}",
            resource_id=res.id,
            author_name=f"Tester {i}",
            author_role="student",
            kind="comment",
            body_markdown=f"P5A pagination comment {i}",
            status="open",
            created_at=utc_now(),
        )
        db_session.add(c)
        created_comments.append(c)
    db_session.commit()

    try:
        for path in (
            "/api/admin/users",
            "/api/admin/lessons",
            "/api/admin/exams",
            "/api/admin/community/resources",
            "/api/admin/community/comments",
        ):
            full_r = client.get(path, headers=admin_headers)
            assert full_r.status_code == 200, f"{path} failed: {full_r.text}"
            full_items = full_r.json()
            total = int(full_r.headers["x-total-count"])
            assert total == len(full_items)
            assert total >= 2

            p1 = client.get(path, headers=admin_headers, params={"limit": 1, "offset": 0})
            p2 = client.get(path, headers=admin_headers, params={"limit": 1, "offset": 1})
            assert int(p1.headers["x-total-count"]) == total
            assert int(p2.headers["x-total-count"]) == total
            assert len(p1.json()) == 1 and len(p2.json()) == 1
            assert p1.json()[0]["id"] != p2.json()[0]["id"]
    finally:
        for c in created_comments:
            db_session.delete(c)
        db_session.delete(admin_user)
        db_session.commit()


def test_subjects_avoids_n_plus_1_and_matches_counts(client: TestClient, db_session):
    now = utc_now()
    user = User(
        id=f"usr-p5a-subj-{uuid.uuid4().hex[:8]}",
        email=f"p5a-subj-{uuid.uuid4().hex[:8]}@sagedawn.local",
        full_name="Subj Tester",
        role="student",
        auth_provider="google",
        is_active=True,
        onboarding_completed=True,
        token_version=0,
        created_at=now,
        last_login_at=now,
    )
    db_session.add(user)
    sample_phys = db_session.query(Lesson).filter(Lesson.subject_id == "physics").first()
    assert sample_phys is not None
    prog = UserLessonProgress(
        id=f"ulp-p5a-{uuid.uuid4().hex[:8]}",
        user_id=user.id,
        lesson_id=sample_phys.id,
        is_completed=True,
        completed_at=now,
        last_studied_at=now,
    )
    db_session.add(prog)
    db_session.commit()

    headers = {"Authorization": f"Bearer {auth_service.create_access_token(user)}"}

    # Count SQL statements executed during GET /api/subjects
    executed_sql: list[str] = []

    def _capture(_conn, _cursor, statement, _params, _ctx, _executemany):
        executed_sql.append(statement)

    event.listen(engine, "before_cursor_execute", _capture)
    try:
        # Anonymous check: 1 subjects query + 1 grouped lessons query = 2
        anon_resp = client.get("/api/subjects")
        assert anon_resp.status_code == 200
        anon_count = len(executed_sql)
        assert anon_count <= 2, f"Expected <=2 queries for anon /api/subjects, got {anon_count}: {executed_sql}"

        executed_sql.clear()
        auth_resp = client.get("/api/subjects", headers=headers)
        assert auth_resp.status_code == 200
        auth_count = len(executed_sql)
        # 1 user lookup (JWT auth) + 1 subjects query + 1 grouped lessons/progress query = 3
        assert auth_count <= 3, f"Expected <=3 queries for auth /api/subjects, got {auth_count}: {executed_sql}"
    finally:
        event.remove(engine, "before_cursor_execute", _capture)
        db_session.delete(prog)
        db_session.delete(user)
        db_session.commit()

    by_id = {s["id"]: s for s in auth_resp.json()}
    assert by_id["math"]["total_lessons"] == 34
    assert by_id["physics"]["total_lessons"] == 40
    assert by_id["chemistry"]["total_lessons"] == 23
    assert by_id["physics"]["completed_lessons"] == 1
    assert by_id["math"]["completed_lessons"] == 0
    assert by_id["chemistry"]["completed_lessons"] == 0
