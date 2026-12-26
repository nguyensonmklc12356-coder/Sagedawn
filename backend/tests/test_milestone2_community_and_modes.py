import math
import uuid
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from conftest import dev_login_user


def test_exam_modes_separation_check_question_and_submit(client: TestClient):
    exams = client.get("/api/exams", params={"grade": 12, "exam_type": "thptqg"}).json()
    assert len(exams) >= 1
    exam = exams[0]

    user = dev_login_user(client, email=f"modes-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers = {"Authorization": f"Bearer {user['access_token']}"}

    # 1) Start timed_mock & instant_practice -> distinct attempts and resume buckets
    timed = client.post(
        f"/api/exams/{exam['id']}/attempts",
        headers=headers,
        json={"mode": "timed_mock"},
    )
    assert timed.status_code == 200
    timed_data = timed.json()
    assert timed_data["mode"] == "timed_mock"

    practice = client.post(
        f"/api/exams/{exam['id']}/attempts",
        headers=headers,
        json={"mode": "instant_practice"},
    )
    assert practice.status_code == 200
    practice_data = practice.json()
    assert practice_data["mode"] == "instant_practice"
    assert practice_data["attempt_id"] != timed_data["attempt_id"]

    # Zero leakage before check/submit
    for q in practice_data["exam"]["questions"]:
        assert "correct_answer" not in q
        assert "explanation_markdown" not in q

    # Resume instant_practice returns the same instant_practice attempt
    practice_resume = client.post(
        f"/api/exams/{exam['id']}/attempts",
        headers=headers,
        json={"mode": "instant_practice"},
    )
    assert practice_resume.status_code == 200
    assert practice_resume.json()["attempt_id"] == practice_data["attempt_id"]

    questions = practice_data["exam"]["questions"]
    mc_q = next(q for q in questions if q["question_type"] == "multiple_choice")
    tf_q = next(q for q in questions if q["question_type"] == "true_false")

    # 2) check-question on timed_mock MUST return 403 Forbidden
    blocked_check = client.post(
        f"/api/exam-attempts/{timed_data['attempt_id']}/check-question",
        headers=headers,
        json={"question_id": mc_q["id"], "answer": {"choice": 0}},
    )
    assert blocked_check.status_code == 403

    # 3) check-question on instant_practice returns 200, persists answer, reveals explanation
    ok_check = client.post(
        f"/api/exam-attempts/{practice_data['attempt_id']}/check-question",
        headers=headers,
        json={"question_id": tf_q["id"], "answer": {"tf": [True, False, True, False]}},
    )
    assert ok_check.status_code == 200
    chk = ok_check.json()
    assert chk["question_id"] == tf_q["id"]
    assert "correct_answer" in chk
    assert "explanation_markdown" in chk
    assert chk["max_points"] > 0
    assert chk["earned_points"] in (0.0, 0.1, 0.25, 0.5, 1.0)

    # Persisted in answers_json
    detail = client.get(f"/api/exam-attempts/{practice_data['attempt_id']}", headers=headers)
    assert detail.status_code == 200
    assert detail.json()["answers"][tf_q["id"]] == {"tf": [True, False, True, False]}

    # 4) Submit instant_practice & verify 409 on subsequent check-question
    sub = client.post(
        f"/api/exam-attempts/{practice_data['attempt_id']}/submit",
        headers=headers,
    )
    assert sub.status_code == 200
    sub_data = sub.json()
    assert sub_data["mode"] == "instant_practice"
    assert sub_data["status"] == "submitted"

    after_sub_check = client.post(
        f"/api/exam-attempts/{practice_data['attempt_id']}/check-question",
        headers=headers,
        json={"question_id": mc_q["id"], "answer": {"choice": 0}},
    )
    assert after_sub_check.status_code == 409


def test_lesson_3format_quiz_submit_and_float_best_score(client: TestClient, db_session):
    from app.models import Lesson, QuizAttempt
    from app.seed import seed_database

    lessons = client.get("/api/lessons").json()
    target = next(l for l in lessons if l["id"] == "phys-10-kntt-1")
    detail = client.get(f"/api/lessons/{target['id']}").json()

    qs = detail["quiz_questions"]
    mc = next(q for q in qs if q["question_type"] == "multiple_choice")
    tf = next(q for q in qs if q["question_type"] == "true_false")
    sa = next(q for q in qs if q["question_type"] == "short_answer")

    # Determine 2-match TF (0.25) and exact SA + legacy int MC
    tf_correct = tf["correct_answer"]["values"]
    tf_two_matches = [tf_correct[0], tf_correct[1], not tf_correct[2], not tf_correct[3]]
    sa_accepted = sa["correct_answer"]["accepted"][0]

    answers = {
        mc["id"]: mc["correct_index"],  # legacy int format -> 1.0
        tf["id"]: {"tf": tf_two_matches},  # 2 matches -> 0.25
        sa["id"]: {"text": sa_accepted},  # exact -> 1.0
    }

    guest_h = {"X-Client-Session": str(uuid.uuid4())}
    sub_resp = client.post(f"/api/lessons/{target['id']}/quiz-submit", headers=guest_h, json={"answers": answers})
    assert sub_resp.status_code == 200
    sub = sub_resp.json()
    assert math.isclose(sub["score"], 2.25, abs_tol=1e-4)
    assert sub["total"] >= 3.0

    # best_score on LessonListItem must be float (not truncated to int)
    refreshed = next(l for l in client.get("/api/lessons", headers=guest_h).json() if l["id"] == target["id"])
    assert refreshed["best_score"] is not None
    assert refreshed["best_score"] >= 2.25

    # Non-destructive seed upsert keeps quiz attempt intact
    attempts_before = db_session.query(QuizAttempt).filter(QuizAttempt.lesson_id == target["id"]).count()
    seed_database(db_session, force=False)
    attempts_after = db_session.query(QuizAttempt).filter(QuizAttempt.lesson_id == target["id"]).count()
    assert attempts_after == attempts_before
    assert db_session.query(Lesson).count() == 97


def test_storage_service_validation_local_and_s3_mock(tmp_path, monkeypatch):
    from fastapi import HTTPException
    from app.services import storage_service

    monkeypatch.setenv("UPLOAD_DIR", str(tmp_path))
    monkeypatch.setenv("STORAGE_PROVIDER", "local")

    # Traversal subdir rejected
    with pytest.raises(HTTPException) as exc_sub:
        storage_service.save_uploaded_bytes(b"hello", "a.txt", "text/plain", subdir="../etc")
    assert exc_sub.value.status_code == 400

    # Bad extension rejected
    with pytest.raises(HTTPException) as exc_ext:
        storage_service.save_uploaded_bytes(b"hello", "evil.exe", "application/octet-stream")
    assert exc_ext.value.status_code == 400

    # Oversize (>15MB) rejected with 413
    with pytest.raises(HTTPException) as exc_big:
        storage_service.save_uploaded_bytes(
            b"x" * (storage_service.MAX_UPLOAD_BYTES + 1),
            "big.pdf",
            "application/pdf",
        )
    assert exc_big.value.status_code == 413

    # Valid local save + safe delete
    stored = storage_service.save_uploaded_bytes(b"%PDF-1.4\n", "de-thi.pdf", "application/pdf")
    assert stored.storage_provider == "local"
    assert stored.file_url.startswith("/uploads/community/")
    saved_path = tmp_path / stored.file_url.removeprefix("/uploads/")
    assert saved_path.is_file()

    # Path traversal delete is ignored safely
    outside_file = tmp_path.parent / f"do_not_delete_{uuid.uuid4().hex[:6]}.txt"
    outside_file.write_text("keep", encoding="utf-8")
    try:
        storage_service.delete_stored_file(f"/uploads/../{outside_file.name}")
        assert outside_file.exists()
    finally:
        outside_file.unlink(missing_ok=True)

    storage_service.delete_stored_file(stored.file_url)
    assert not saved_path.exists()

    # Mocked S3/R2 SigV4 PUT & DELETE
    monkeypatch.setenv("STORAGE_PROVIDER", "r2")
    monkeypatch.setenv("S3_ENDPOINT_URL", "https://acct.r2.cloudflarestorage.com")
    monkeypatch.setenv("S3_BUCKET", "sagedawn-bucket")
    monkeypatch.setenv("S3_REGION", "auto")
    monkeypatch.setenv("S3_ACCESS_KEY_ID", "test-ak")
    monkeypatch.setenv("S3_SECRET_ACCESS_KEY", "test-sk")
    monkeypatch.setenv("S3_PUBLIC_BASE_URL", "https://cdn.sagedawn.vn")

    put_resp = MagicMock(status_code=200)
    del_resp = MagicMock(status_code=204)
    with patch("app.services.storage_service.httpx.Client") as mock_http:
        inst = mock_http.return_value.__enter__.return_value
        inst.put.return_value = put_resp
        inst.delete.return_value = del_resp

        r2_out = storage_service.save_uploaded_bytes(b"\x89PNG\r\n\x1a\nimgdata", "scan.png", "image/png")
        assert r2_out.storage_provider == "r2"
        assert r2_out.file_url.startswith("https://cdn.sagedawn.vn/community/")
        put_headers = inst.put.call_args.kwargs["headers"]
        assert "Authorization" in put_headers and "AWS4-HMAC-SHA256" in put_headers["Authorization"]
        assert "x-amz-content-sha256" in put_headers

        storage_service.delete_stored_file(r2_out.file_url)
        assert inst.delete.called


def test_exam_extractor_local_parser_manual_fallback_and_gemini_mock(monkeypatch):
    from app.services import exam_extractor

    monkeypatch.setenv("GEMINI_API_KEY", "")

    sample_text = """
    PHẦN I. TRẮC NGHIỆM
    Câu 1. Đạo hàm của hàm số $y = x^3$ là:
    A. $3x^2$
    B. $x^2$
    C. $3x$
    D. $2x^3$
    Đáp án: A

    PHẦN II. ĐÚNG SAI
    Câu 2. Xét hàm số $f(x) = x^2 - 4$:
    a) $f(2) = 0$.
    b) Đồ thị hàm số có đỉnh $(0; -4)$.
    c) Hàm số đồng biến trên $(0; +\\infty)$.
    d) $f(0) = 4$.
    Đáp án: Đ, Đ, Đ, S

    PHẦN III. TRẢ LỜI NGẮN
    Câu 3. Tính $\\int_0^2 2x\\,dx$.
    Đáp số: 4
    """
    res_local = exam_extractor.extract_exam_draft(
        raw_text=sample_text,
        subject_id="math",
        grade=12,
        title="Đề kiểm thử parser",
    )
    assert res_local.extractor_source == "local_parser"
    assert len(res_local.draft.questions) == 3
    assert res_local.draft.questions[0].question_type == "multiple_choice"
    assert res_local.draft.questions[0].correct_answer["index"] == 0
    assert res_local.draft.questions[1].question_type == "true_false"
    assert res_local.draft.questions[1].correct_answer["values"] == [True, True, True, False]
    assert res_local.draft.questions[2].question_type == "short_answer"
    assert "4" in res_local.draft.questions[2].correct_answer["accepted"]

    # Binary PDF without GEMINI_API_KEY -> manual_fallback preserving source_file_url
    res_manual = exam_extractor.extract_exam_draft(
        file_bytes=b"%PDF-1.4 binary",
        filename="de_goc.pdf",
        mime_type="application/pdf",
        raw_text=None,
        subject_id="physics",
        grade=12,
        source_file_url="/uploads/community/fake.pdf",
    )
    assert res_manual.extractor_source == "manual_fallback"
    assert res_manual.source_file_url == "/uploads/community/fake.pdf"
    assert len(res_manual.draft.questions) >= 1
    assert len(res_manual.warnings) >= 1

    # Mocked Gemini Multimodal response
    monkeypatch.setenv("GEMINI_API_KEY", "fake-key-for-test")
    gemini_json = """{
      "title": "Đề AI Gemini",
      "description": "Bóc tách tự động",
      "subject_id": "physics",
      "grade": 12,
      "book_series": "KNTT",
      "exam_type": "thptqg",
      "duration_minutes": 50,
      "questions": [
        {
          "sort_order": 1,
          "question_type": "multiple_choice",
          "part_number": 1,
          "chapter": "Vật lí nhiệt",
          "difficulty": "easy",
          "prompt_markdown": "Đơn vị nhiệt độ Kelvin là?",
          "options_list": ["K", "C", "F", "J"],
          "correct_index": 0,
          "points": 0.25,
          "explanation_markdown": "Kelvin kí hiệu là K."
        }
      ]
    }"""
    fake_client = MagicMock()
    fake_client.models.generate_content.return_value = MagicMock(text=gemini_json)
    with patch("app.services.exam_extractor.genai") as mock_genai:
        mock_genai.Client.return_value = fake_client
        res_gem = exam_extractor.extract_exam_draft(
            file_bytes=b"%PDF-1.4",
            filename="ai.pdf",
            mime_type="application/pdf",
            subject_id="physics",
            grade=12,
            source_file_url="/uploads/community/ai.pdf",
        )
        assert res_gem.extractor_source == "gemini"
        assert res_gem.draft.questions[0].prompt_markdown == "Đơn vị nhiệt độ Kelvin là?"

    # Oversized > 9MB binary bypasses inline Gemini safely (no 500)
    big_bytes = b"%PDF-1.4" + b"0" * (exam_extractor.INLINE_GEMINI_MAX_BYTES + 10)
    res_big = exam_extractor.extract_exam_draft(
        file_bytes=big_bytes,
        filename="huge.pdf",
        mime_type="application/pdf",
        subject_id="physics",
        grade=12,
        source_file_url="/uploads/community/huge.pdf",
    )
    assert res_big.extractor_source == "manual_fallback"
    assert any("9 MB" in w for w in res_big.warnings)


def test_community_marketplace_full_lifecycle_and_permissions(client: TestClient, db_session):
    from app.models import (
        CommunityCollection,
        CommunityComment,
        CommunityRating,
        CommunityResource,
        Exam,
        ExamAttempt,
        ExamQuestion,
    )

    # 1. Seeded marketplace list + filtering + accent-insensitive search + pagination total invariant
    list_resp = client.get("/api/community/resources")
    assert list_resp.status_code == 200
    list_data = list_resp.json()
    assert list_data["total"] >= 5
    assert len(list_data["items"]) >= 5

    search_resp = client.get("/api/community/resources", params={"q": "dao dong", "limit": 1, "offset": 0})
    assert search_resp.status_code == 200
    assert search_resp.json()["total"] >= 1
    assert len(search_resp.json()["items"]) == 1

    # 2. Auth guards on upload / extract / publish
    assert client.post("/api/ai/extract-exam", data={"raw_text": "test"}).status_code == 401
    assert client.post("/api/community/resources", json={"title": "x", "resource_kind": "document", "subject_id": "math", "grade": 12}).status_code == 401

    author = dev_login_user(client, email=f"teacher-comm-{uuid.uuid4().hex[:8]}@sagedawn.local", role="teacher")
    author_headers = {"Authorization": f"Bearer {author['access_token']}"}
    reviewer = dev_login_user(client, email=f"student-rev-{uuid.uuid4().hex[:8]}@sagedawn.local", role="student")
    reviewer_headers = {"Authorization": f"Bearer {reviewer['access_token']}"}

    created_res_ids: list[str] = []
    created_exam_ids: list[str] = []

    try:
        # 3. Upload + Extract via API
        extract_resp = client.post(
            "/api/ai/extract-exam",
            headers=author_headers,
            files={"file": ("sample.txt", "PHẦN I\nCâu 1. $1+1=?$\nA. 1\nB. 2\nC. 3\nD. 4\nĐáp án: B".encode("utf-8"), "text/plain")},
            data={"subject_id": "math", "grade": "12", "title": "Đề Test Cộng Đồng"},
        )
        assert extract_resp.status_code == 200
        ext_data = extract_resp.json()
        assert ext_data["source_file_url"].startswith("/uploads/community/")

        # 4. Publish Community Exam
        publish_payload = {
            "title": "Đề Test Cộng Đồng E2E",
            "description": "Đề kiểm thử lifecycle",
            "resource_kind": "exam",
            "subject_id": "math",
            "grade": 12,
            "book_series": "KNTT",
            "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
            "difficulty": "medium",
            "tags": ["Test", "GDPT 2018"],
            "attachment_url": ext_data["source_file_url"],
            "attachment_name": ext_data["source_file_name"],
            "attachment_mime": ext_data["source_mime_type"],
            "exam_draft": ext_data["draft"],
        }
        pub_resp = client.post("/api/community/resources", headers=author_headers, json=publish_payload)
        assert pub_resp.status_code == 201
        res_detail = pub_resp.json()
        res_id = res_detail["id"]
        created_res_ids.append(res_id)
        assert res_detail["linked_exam_id"] is not None
        created_exam_ids.append(res_detail["linked_exam_id"])
        assert res_detail["exam_preview"] is not None

        # 5. Rate 1-5 stars
        rate_resp = client.post(
            f"/api/community/resources/{res_id}/rate",
            headers=reviewer_headers,
            json={"stars": 5, "review_text": "Rất hay"},
        )
        assert rate_resp.status_code == 200
        assert rate_resp.json()["avg_rating"] == 5.0
        assert rate_resp.json()["rating_count"] == 1
        assert rate_resp.json()["user_rating"] == 5

        # 6. Comment & Issue report moderation permissions
        cmt_resp = client.post(
            f"/api/community/resources/{res_id}/comments",
            headers=reviewer_headers,
            json={"kind": "issue_report", "question_ref": "Câu 1", "body_markdown": "Kiểm tra lại đáp án"},
        )
        assert cmt_resp.status_code == 201
        cmt_id = cmt_resp.json()["id"]

        # Reviewer cannot resolve issue -> 403
        assert (
            client.patch(
                f"/api/community/comments/{cmt_id}",
                headers=reviewer_headers,
                json={"status": "resolved"},
            ).status_code
            == 403
        )
        # Author resolves issue -> 200
        patch_cmt = client.patch(
            f"/api/community/comments/{cmt_id}",
            headers=author_headers,
            json={"status": "resolved"},
        )
        assert patch_cmt.status_code == 200
        assert patch_cmt.json()["status"] == "resolved"

        # 7. Guest save + claim on login (deduplicated)
        guest_cid = str(uuid.uuid4())
        save_guest = client.post(
            f"/api/community/resources/{res_id}/save",
            headers={"X-Client-Session": guest_cid},
        )
        assert save_guest.status_code == 200
        assert save_guest.json()["is_saved"] is True
        assert save_guest.json()["saves_count"] == 1

        # Reviewer logs in with guest_cid -> claims collection cleanly
        claimer = dev_login_user(
            client,
            email=f"claimer-col-{uuid.uuid4().hex[:8]}@sagedawn.local",
            extra_headers={"X-Client-Session": guest_cid},
        )
        claimer_headers = {"Authorization": f"Bearer {claimer['access_token']}"}
        cols = client.get("/api/community/collections", headers=claimer_headers)
        assert cols.status_code == 200
        assert any(c["id"] == res_id for c in cols.json())

        # 8. Remix (non-persisted draft) -> remix_count unchanged until published
        remix_resp = client.post(f"/api/community/resources/{res_id}/remix", headers=reviewer_headers)
        assert remix_resp.status_code == 200
        remix_out = remix_resp.json()
        assert remix_out["remixed_from_id"] == res_id
        assert client.get(f"/api/community/resources/{res_id}").json()["remix_count"] == 0

        # Publish remix -> increments remix_count on original
        remix_pub = client.post(
            "/api/community/resources",
            headers=reviewer_headers,
            json={
                "title": remix_out["exam_draft"]["title"],
                "description": "Remixed copy",
                "resource_kind": "exam",
                "subject_id": "math",
                "grade": 12,
                "book_series": "KNTT",
                "chapter": "Chương I",
                "difficulty": "medium",
                "remixed_from_id": remix_out["remixed_from_id"],
                "remixed_from_exam_id": remix_out["remixed_from_exam_id"],
                "exam_draft": remix_out["exam_draft"],
            },
        )
        assert remix_pub.status_code == 201
        remix_res_id = remix_pub.json()["id"]
        created_res_ids.append(remix_res_id)
        if remix_pub.json()["linked_exam_id"]:
            created_exam_ids.append(remix_pub.json()["linked_exam_id"])

        assert client.get(f"/api/community/resources/{res_id}").json()["remix_count"] == 1

        # 9. Delete permissions: non-author gets 403, author gets 200
        assert client.delete(f"/api/community/resources/{res_id}", headers=reviewer_headers).status_code == 403
        assert client.delete(f"/api/community/resources/{res_id}", headers=author_headers).status_code == 200
        assert client.get(f"/api/community/resources/{res_id}").status_code == 404
        assert client.delete(f"/api/community/resources/{remix_res_id}", headers=reviewer_headers).status_code == 200
    finally:
        for rid in created_res_ids:
            db_session.query(CommunityCollection).filter(CommunityCollection.resource_id == rid).delete()
            db_session.query(CommunityComment).filter(CommunityComment.resource_id == rid).delete()
            db_session.query(CommunityRating).filter(CommunityRating.resource_id == rid).delete()
            db_session.query(CommunityResource).filter(CommunityResource.id == rid).delete()
        for eid in created_exam_ids:
            db_session.query(ExamAttempt).filter(ExamAttempt.exam_id == eid).delete()
            db_session.query(ExamQuestion).filter(ExamQuestion.exam_id == eid).delete()
            db_session.query(Exam).filter(Exam.id == eid).delete()
        db_session.commit()


def test_community_lab_preset_simulation_resolution(client: TestClient, db_session):
    from app.models import CommunityResource

    # 1. Seeded lab_preset detail & list must resolve linked simulation sim_type + params
    detail_resp = client.get("/api/community/resources/comm-res-phys-11-lab-01")
    assert detail_resp.status_code == 200
    detail = detail_resp.json()
    assert detail["resource_kind"] == "lab_preset"
    assert detail["linked_simulation_id"] == "sim-preset-bai12-young"
    assert detail["linked_simulation_sim_type"] == "wave_interference"
    assert isinstance(detail["linked_simulation_params"], dict)
    assert detail["linked_simulation_params"].get("mode") == "young"

    list_resp = client.get("/api/community/resources", params={"kind": "lab_preset"})
    assert list_resp.status_code == 200
    seeded_in_list = next(
        (item for item in list_resp.json()["items"] if item["id"] == "comm-res-phys-11-lab-01"),
        None,
    )
    assert seeded_in_list is not None
    assert seeded_in_list["linked_simulation_id"] == "sim-preset-bai12-young"

    # 2. Publishing a lab_preset linked to sim-preset-bai01-phase resolves spring_pendulum + params
    author = dev_login_user(
        client,
        email=f"lab-author-{uuid.uuid4().hex[:8]}@sagedawn.local",
        role="teacher",
    )
    author_headers = {"Authorization": f"Bearer {author['access_token']}"}
    created_id = None
    try:
        pub_resp = client.post(
            "/api/community/resources",
            headers=author_headers,
            json={
                "title": "Kịch bản Test Con lắc lò xo pha dao động",
                "description": "Regression test liên kết preset mô phỏng",
                "resource_kind": "lab_preset",
                "subject_id": "physics",
                "grade": 11,
                "book_series": "KNTT",
                "chapter": "Dao động",
                "difficulty": "medium",
                "tags": ["Lab", "Regression"],
                "linked_simulation_id": "sim-preset-bai01-phase",
            },
        )
        assert pub_resp.status_code == 201
        created = pub_resp.json()
        created_id = created["id"]
        assert created["linked_simulation_id"] == "sim-preset-bai01-phase"
        assert created["linked_simulation_sim_type"] == "spring_pendulum"
        assert isinstance(created["linked_simulation_params"], dict)
        assert len(created["linked_simulation_params"]) > 0
        assert created["linked_simulation_params"].get("mode") == "phase"

        refetch = client.get(f"/api/community/resources/{created_id}")
        assert refetch.status_code == 200
        refetched = refetch.json()
        assert refetched["linked_simulation_sim_type"] == "spring_pendulum"
        assert refetched["linked_simulation_params"] == created["linked_simulation_params"]
    finally:
        if created_id:
            db_session.query(CommunityResource).filter(CommunityResource.id == created_id).delete()
            db_session.commit()
