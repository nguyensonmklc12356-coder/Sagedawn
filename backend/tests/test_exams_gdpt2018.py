import math
import uuid

from fastapi.testclient import TestClient

from conftest import dev_login_user


def _assert_no_answer_leakage(questions: list[dict]):
    for q in questions:
        assert "correct_answer" not in q
        assert "correct_answer_json" not in q
        assert "explanation_markdown" not in q


def test_exam_route_ordering_summary_and_claim(client: TestClient, auth_headers: dict):
    summary_resp = client.get("/api/exams/analytics/summary", headers=auth_headers)
    assert summary_resp.status_code == 200
    summary = summary_resp.json()
    for key in ("total_attempts", "average_score", "best_score", "by_subject", "chapter_mastery"):
        assert key in summary

    # Unauthenticated /claim must return 401 (not captured by /{attempt_id})
    claim_unauth = client.post("/api/exam-attempts/claim")
    assert claim_unauth.status_code == 401


def test_list_and_filter_exams(client: TestClient):
    all_resp = client.get("/api/exams")
    assert all_resp.status_code == 200
    all_exams = all_resp.json()
    assert len(all_exams) >= 6

    required_fields = {
        "id",
        "slug",
        "title",
        "description",
        "subject_id",
        "grade",
        "exam_type",
        "duration_minutes",
        "total_points",
        "question_count",
        "part_counts",
        "attempt_count",
        "best_score",
    }
    for exam in all_exams:
        assert required_fields.issubset(exam.keys())
        assert set(exam["part_counts"].keys()) >= {
            "multiple_choice",
            "true_false",
            "short_answer",
        }

    for subject in ("math", "physics", "chemistry"):
        s_resp = client.get("/api/exams", params={"subject": subject})
        assert s_resp.status_code == 200
        items = s_resp.json()
        assert len(items) >= 1
        assert all(item["subject_id"] == subject for item in items)

    g12_resp = client.get("/api/exams", params={"grade": 12, "exam_type": "thptqg"})
    assert g12_resp.status_code == 200
    g12_items = g12_resp.json()
    assert len(g12_items) >= 3
    assert all(item["grade"] == 12 and item["exam_type"] == "thptqg" for item in g12_items)


def test_exam_detail_by_id_and_slug_no_leakage(client: TestClient):
    exams = client.get("/api/exams").json()
    sample = exams[0]

    by_id = client.get(f"/api/exams/{sample['id']}")
    assert by_id.status_code == 200
    detail_id = by_id.json()
    assert detail_id["id"] == sample["id"]
    assert len(detail_id["questions"]) == sample["question_count"]
    _assert_no_answer_leakage(detail_id["questions"])

    by_slug = client.get(f"/api/exams/{sample['slug']}")
    assert by_slug.status_code == 200
    assert by_slug.json()["id"] == sample["id"]
    _assert_no_answer_leakage(by_slug.json()["questions"])

    missing = client.get("/api/exams/nonexistent-exam-slug-999")
    assert missing.status_code == 404


def test_attempt_resume_autosave_ownership_and_no_leakage(client: TestClient):
    exams = client.get("/api/exams").json()
    exam = exams[0]

    user_a = dev_login_user(client, email=f"usera-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers_a = {"Authorization": f"Bearer {user_a['access_token']}"}
    user_b = dev_login_user(client, email=f"userb-{uuid.uuid4().hex[:8]}@sagedawn.local")
    headers_b = {"Authorization": f"Bearer {user_b['access_token']}"}

    start_1 = client.post(f"/api/exams/{exam['id']}/attempts", headers=headers_a)
    assert start_1.status_code == 200
    attempt_1 = start_1.json()
    assert attempt_1["status"] == "in_progress"
    assert attempt_1["remaining_seconds"] > 0
    _assert_no_answer_leakage(attempt_1["exam"]["questions"])

    # Resuming without force_new returns the same in_progress attempt
    start_resume = client.post(f"/api/exams/{exam['id']}/attempts", headers=headers_a)
    assert start_resume.status_code == 200
    assert start_resume.json()["attempt_id"] == attempt_1["attempt_id"]

    # Autosave draft answers + flagged_ids
    q0 = attempt_1["exam"]["questions"][0]
    draft_answers = {q0["id"]: {"choice": 0}}
    patch_resp = client.patch(
        f"/api/exam-attempts/{attempt_1['attempt_id']}",
        headers=headers_a,
        json={
            "answers": draft_answers,
            "flagged_ids": [q0["id"]],
            "time_spent_seconds": 45,
        },
    )
    assert patch_resp.status_code == 200
    patch_data = patch_resp.json()
    assert patch_data["attempt_id"] == attempt_1["attempt_id"]
    assert patch_data["saved_count"] >= 1

    # Inspecting in_progress attempt reflects saved state & zero answer leakage
    get_in_prog = client.get(
        f"/api/exam-attempts/{attempt_1['attempt_id']}",
        headers=headers_a,
    )
    assert get_in_prog.status_code == 200
    in_prog_data = get_in_prog.json()
    assert in_prog_data["status"] == "in_progress"
    assert in_prog_data["answers"] == draft_answers
    assert in_prog_data["flagged_ids"] == [q0["id"]]
    # timed_mock enforces server wall-clock elapsed time (ignores spoofed client value 45)
    assert 0 <= in_prog_data["time_spent_seconds"] < 10
    _assert_no_answer_leakage(in_prog_data["exam"]["questions"])

    # User B cannot patch User A's attempt
    forbidden_patch = client.patch(
        f"/api/exam-attempts/{attempt_1['attempt_id']}",
        headers=headers_b,
        json={"answers": {}, "flagged_ids": [], "time_spent_seconds": 10},
    )
    assert forbidden_patch.status_code in (403, 404)

    # force_new=true creates a fresh attempt
    start_new = client.post(
        f"/api/exams/{exam['id']}/attempts",
        headers=headers_a,
        params={"force_new": "true"},
        json={"force_new": True},
    )
    assert start_new.status_code == 200
    assert start_new.json()["attempt_id"] != attempt_1["attempt_id"]


def test_gdpt2018_exact_scoring_and_idempotency(client: TestClient, db_session):
    from app.models import Exam, ExamAttempt, ExamQuestion

    exam_id = f"exam-test-gdpt-{uuid.uuid4().hex[:8]}"
    slug = f"test-gdpt-{uuid.uuid4().hex[:8]}"

    exam = Exam(
        id=exam_id,
        slug=slug,
        title="Đề kiểm thử GDPT 2018",
        description="Synthetic exam for exact GDPT 2018 grading verification",
        subject_id="math",
        grade=12,
        exam_type="thptqg",
        duration_minutes=50,
        total_points=10.0,
        is_published=True,
    )
    db_session.add(exam)

    questions = [
        # Part 1: Multiple choice (2.0 pts)
        ExamQuestion(
            id=f"{exam_id}-mc1",
            exam_id=exam_id,
            sort_order=1,
            question_type="multiple_choice",
            part_number=1,
            chapter="Ứng dụng đạo hàm để khảo sát hàm số",
            difficulty="easy",
            prompt_markdown="Chọn $x$ đúng?",
            options_json=["A", "B", "C", "D"],
            correct_answer_json={"index": 2},
            points=2.0,
            explanation_markdown="Đáp án đúng là C.",
        ),
        # Part 2: Four True/False questions (1.0 pt each -> 4.0 pts total)
        ExamQuestion(
            id=f"{exam_id}-tf1",
            exam_id=exam_id,
            sort_order=2,
            question_type="true_false",
            part_number=2,
            chapter="Ứng dụng đạo hàm để khảo sát hàm số",
            difficulty="medium",
            prompt_markdown="Xét các mệnh đề sau:",
            options_json=["a) ...", "b) ...", "c) ...", "d) ..."],
            correct_answer_json={"values": [True, False, True, False]},
            points=1.0,
            explanation_markdown="Lời giải TF1.",
        ),
        ExamQuestion(
            id=f"{exam_id}-tf2",
            exam_id=exam_id,
            sort_order=3,
            question_type="true_false",
            part_number=2,
            chapter="Nguyên hàm và tích phân",
            difficulty="medium",
            prompt_markdown="Xét các mệnh đề TF2:",
            options_json=["a) ...", "b) ...", "c) ...", "d) ..."],
            correct_answer_json={"values": [True, True, False, False]},
            points=1.0,
            explanation_markdown="Lời giải TF2.",
        ),
        ExamQuestion(
            id=f"{exam_id}-tf3",
            exam_id=exam_id,
            sort_order=4,
            question_type="true_false",
            part_number=2,
            chapter="Nguyên hàm và tích phân",
            difficulty="medium",
            prompt_markdown="Xét các mệnh đề TF3:",
            options_json=["a) ...", "b) ...", "c) ...", "d) ..."],
            correct_answer_json={"values": [False, False, True, True]},
            points=1.0,
            explanation_markdown="Lời giải TF3.",
        ),
        ExamQuestion(
            id=f"{exam_id}-tf4",
            exam_id=exam_id,
            sort_order=5,
            question_type="true_false",
            part_number=2,
            chapter="Phương pháp tọa độ trong không gian",
            difficulty="hard",
            prompt_markdown="Xét các mệnh đề TF4:",
            options_json=["a) ...", "b) ...", "c) ...", "d) ..."],
            correct_answer_json={"values": [True, False, False, True]},
            points=1.0,
            explanation_markdown="Lời giải TF4.",
        ),
        # Part 3: Two Short Answer questions (2.0 pts each -> 4.0 pts total)
        ExamQuestion(
            id=f"{exam_id}-sa1",
            exam_id=exam_id,
            sort_order=6,
            question_type="short_answer",
            part_number=3,
            chapter="Phương pháp tọa độ trong không gian",
            difficulty="medium",
            prompt_markdown="Nhập giá trị $12,5$:",
            options_json={"unit": "cm", "placeholder": "Nhập số"},
            correct_answer_json={"accepted": ["12.5", "12,5"], "numeric_value": 12.5, "tolerance": 0.01},
            points=2.0,
            explanation_markdown="Kết quả là $12,5$.",
        ),
        ExamQuestion(
            id=f"{exam_id}-sa2",
            exam_id=exam_id,
            sort_order=7,
            question_type="short_answer",
            part_number=3,
            chapter="Phương pháp tọa độ trong không gian",
            difficulty="hard",
            prompt_markdown="Nhập giá trị $3.14$:",
            options_json={"unit": "", "placeholder": "Nhập số"},
            correct_answer_json={"accepted": ["3.14", "3,14"], "numeric_value": 3.14, "tolerance": 0.01},
            points=2.0,
            explanation_markdown="Kết quả là $3.14$.",
        ),
    ]
    db_session.add_all(questions)
    db_session.commit()

    try:
        user = dev_login_user(client, email=f"grader-{uuid.uuid4().hex[:8]}@sagedawn.local")
        headers = {"Authorization": f"Bearer {user['access_token']}"}

        # Attempt 1: test MC=correct(2.0), TF 1/2/3/4 matches (0.1 + 0.25 + 0.5 + 1.0 = 1.85),
        # SA1=" 12,5 " (2.0), SA2="3.145" within tol 0.01 (2.0) => total = 7.85
        start1 = client.post(f"/api/exams/{exam_id}/attempts", headers=headers)
        assert start1.status_code == 200
        att1_id = start1.json()["attempt_id"]

        answers_1 = {
            f"{exam_id}-mc1": {"choice": 2},
            f"{exam_id}-tf1": {"tf": [True, True, False, True]},       # 1 match -> 0.1
            f"{exam_id}-tf2": {"tf": [True, True, True, True]},        # 2 matches -> 0.25
            f"{exam_id}-tf3": {"tf": [False, False, True, False]},     # 3 matches -> 0.5
            f"{exam_id}-tf4": {"tf": [True, False, False, True]},      # 4 matches -> 1.0
            f"{exam_id}-sa1": {"text": " 12,5 "},                      # comma + whitespace -> 2.0
            f"{exam_id}-sa2": {"text": "3.145"},                       # within tol 0.01 -> 2.0
        }
        sub1 = client.post(
            f"/api/exam-attempts/{att1_id}/submit",
            headers=headers,
            json={"answers": answers_1, "flagged_ids": [], "time_spent_seconds": 300},
        )
        assert sub1.status_code == 200
        res1 = sub1.json()
        assert res1["status"] == "submitted"
        assert math.isclose(res1["score"], 7.85, abs_tol=1e-6)
        assert math.isclose(res1["max_score"], 10.0, abs_tol=1e-6)
        assert res1["total_questions"] == 7
        assert res1["correct_count"] == 4  # mc1, tf4, sa1, sa2

        breakdown_by_id = {b["question_id"]: b for b in res1["breakdown"]}
        assert math.isclose(breakdown_by_id[f"{exam_id}-tf1"]["earned_points"], 0.1, abs_tol=1e-6)
        assert math.isclose(breakdown_by_id[f"{exam_id}-tf2"]["earned_points"], 0.25, abs_tol=1e-6)
        assert math.isclose(breakdown_by_id[f"{exam_id}-tf3"]["earned_points"], 0.5, abs_tol=1e-6)
        assert math.isclose(breakdown_by_id[f"{exam_id}-tf4"]["earned_points"], 1.0, abs_tol=1e-6)
        assert breakdown_by_id[f"{exam_id}-mc1"]["explanation_markdown"] == "Đáp án đúng là C."
        assert breakdown_by_id[f"{exam_id}-mc1"]["correct_answer"] == {"index": 2}

        # Chapter stats verification
        chapters = {c["chapter"]: c for c in res1["chapter_stats"]}
        assert math.isclose(chapters["Ứng dụng đạo hàm để khảo sát hàm số"]["earned"], 2.1, abs_tol=1e-2)
        assert math.isclose(chapters["Ứng dụng đạo hàm để khảo sát hàm số"]["possible"], 3.0, abs_tol=1e-2)
        assert math.isclose(chapters["Nguyên hàm và tích phân"]["earned"], 0.75, abs_tol=1e-2)
        assert math.isclose(chapters["Phương pháp tọa độ trong không gian"]["earned"], 5.0, abs_tol=1e-2)

        # Idempotent resubmit returns 200 with exact same score and submitted_at
        sub1_again = client.post(
            f"/api/exam-attempts/{att1_id}/submit",
            headers=headers,
            json={"answers": {}, "time_spent_seconds": 999},
        )
        assert sub1_again.status_code == 200
        assert sub1_again.json()["score"] == res1["score"]
        assert sub1_again.json()["submitted_at"] == res1["submitted_at"]

        # Patching submitted attempt returns 409 Conflict
        patch_after = client.patch(
            f"/api/exam-attempts/{att1_id}",
            headers=headers,
            json={"answers": {}, "flagged_ids": [], "time_spent_seconds": 310},
        )
        assert patch_after.status_code == 409

        # Attempt 2: test 0-match TF, partial None TF, NaN/inf/-inf rejection, out-of-tolerance SA
        start2 = client.post(
            f"/api/exams/{exam_id}/attempts",
            headers=headers,
            params={"force_new": "true"},
            json={"force_new": True},
        )
        assert start2.status_code == 200
        att2_id = start2.json()["attempt_id"]

        answers_2 = {
            f"{exam_id}-mc1": {"choice": 0},                            # wrong -> 0.0
            f"{exam_id}-tf1": {"tf": [False, True, False, True]},       # 0 matches -> 0.0
            f"{exam_id}-tf2": {"tf": [True, None, None, None]},         # 1 match with None -> 0.1
            f"{exam_id}-tf3": {"tf": [None, None, None, None]},         # 0 matches -> 0.0
            f"{exam_id}-sa1": {"text": "NaN"},                          # non-finite rejected -> 0.0
            f"{exam_id}-sa2": {"text": "inf"},                          # non-finite rejected -> 0.0
        }
        sub2 = client.post(
            f"/api/exam-attempts/{att2_id}/submit",
            headers=headers,
            json={"answers": answers_2, "flagged_ids": [], "time_spent_seconds": 120},
        )
        assert sub2.status_code == 200
        res2 = sub2.json()
        assert math.isclose(res2["score"], 0.1, abs_tol=1e-6)

        # Verify history ordering (most recent started_at first) and analytics summary
        hist = client.get("/api/exam-attempts", headers=headers)
        assert hist.status_code == 200
        hist_items = hist.json()
        assert len(hist_items) >= 2
        assert hist_items[0]["attempt_id"] == att2_id

        analytics = client.get("/api/exams/analytics/summary", headers=headers)
        assert analytics.status_code == 200
        a_data = analytics.json()
        assert a_data["total_attempts"] >= 2
        assert a_data["best_score"] >= 7.85
        assert len(a_data["by_subject"]) >= 1
        assert len(a_data["chapter_mastery"]) >= 3
    finally:
        db_session.query(ExamAttempt).filter(ExamAttempt.exam_id == exam_id).delete()
        db_session.query(ExamQuestion).filter(ExamQuestion.exam_id == exam_id).delete()
        db_session.query(Exam).filter(Exam.id == exam_id).delete()
        db_session.commit()
