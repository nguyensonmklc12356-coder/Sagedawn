from fastapi.testclient import TestClient


def test_health_endpoint(client: TestClient):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, dict)
    assert data.get("status") in ("ok", "healthy", True) or "ok" in str(data).lower()
    assert data.get("service") == "sagedawn-backend"


def test_brand_normalization_in_seeded_curriculum_and_exams(db_session):
    from app.models import Exam, Lesson

    for lesson in db_session.query(Lesson).all():
        blob = f"{lesson.title} {lesson.summary} {lesson.theory_markdown}".lower()
        assert "sagedown" not in blob, f"Legacy brand 'sagedown' found in lesson {lesson.id}"
        assert "scilab" not in blob, f"Legacy brand 'scilab' found in lesson {lesson.id}"

    for exam in db_session.query(Exam).all():
        blob = f"{exam.title} {exam.description}".lower()
        assert "sagedown" not in blob, f"Legacy brand 'sagedown' found in exam {exam.id}"
        assert "scilab" not in blob, f"Legacy brand 'scilab' found in exam {exam.id}"


def test_subjects_preserved(client: TestClient):
    resp = client.get("/api/subjects")
    assert resp.status_code == 200
    subjects = resp.json()
    assert isinstance(subjects, list)
    ids = {s["id"] for s in subjects}
    assert {"math", "physics", "chemistry"}.issubset(ids)
    assert len(subjects) == 3


def test_lessons_preserved_80_gdpt2018(client: TestClient):
    resp = client.get("/api/lessons")
    assert resp.status_code == 200
    lessons = resp.json()
    assert isinstance(lessons, list)
    assert len(lessons) == 97

    by_subject = {}
    for lesson in lessons:
        sid = lesson["subject_id"]
        by_subject[sid] = by_subject.get(sid, 0) + 1

    assert by_subject.get("math") == 34
    assert by_subject.get("physics") == 40
    assert by_subject.get("chemistry") == 23


def test_lesson_detail_and_not_found(client: TestClient):
    lessons_resp = client.get("/api/lessons")
    assert lessons_resp.status_code == 200
    first_id = lessons_resp.json()[0]["id"]

    detail_resp = client.get(f"/api/lessons/{first_id}")
    assert detail_resp.status_code == 200
    detail = detail_resp.json()
    assert detail["id"] == first_id
    assert "title" in detail

    missing_resp = client.get("/api/lessons/nonexistent-lesson-id-999")
    assert missing_resp.status_code == 404


def test_search_lessons(client: TestClient):
    resp = client.get("/api/search", params={"q": "dao động"})
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, (list, dict))
    if isinstance(data, list):
        assert len(data) >= 1
    else:
        assert any(isinstance(v, list) and len(v) >= 1 for v in data.values())


def test_geometry_parse_preserved(client: TestClient):
    resp = client.post(
        "/api/geometry/parse",
        json={"problem_text": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với đáy, SA = a."},
    )
    # Accept 200 with parsed geometry result (SymPy/Regex fallback works without GEMINI_API_KEY)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, dict)
    assert len(data) > 0


def test_saved_simulations_preserved(client: TestClient):
    resp = client.get("/api/simulations")
    assert resp.status_code == 200
    sims = resp.json()
    assert isinstance(sims, list)
    assert len(sims) >= 7
