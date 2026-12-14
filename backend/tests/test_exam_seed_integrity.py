import math
import re

VALID_SIM_TYPES = {
    "spring_pendulum",
    "wave_interference",
    "em_wave",
    "sound_speed",
    "sound_frequency",
    "electric_field",
    "dc_circuit",
    "projectile_drag",
    "geometry_3d",
    "cubic_func",
    "acid_base_titration",
}


def _assert_balanced_katex(text: str, context: str):
    if not text:
        return
    # Ignore escaped \$
    cleaned = re.sub(r"\\\$", "", text)
    # Count $$ display delimiters
    display_count = cleaned.count("$$")
    assert display_count % 2 == 0, f"Unbalanced $$ in {context}: {text!r}"
    # Remove $$ and count remaining $ inline delimiters
    without_display = cleaned.replace("$$", "")
    inline_count = without_display.count("$")
    assert inline_count % 2 == 0, f"Unbalanced $ in {context}: {text!r}"


def test_seeded_exams_cover_subjects_grades_and_formats(db_session):
    from app.models import Exam, ExamQuestion, Lesson

    exams = db_session.query(Exam).filter(Exam.is_published.is_(True)).all()
    assert len(exams) >= 6, f"Expected >= 6 seeded exams, got {len(exams)}"

    subjects_present = {e.subject_id for e in exams}
    assert subjects_present == {"math", "physics", "chemistry"}

    grades_present = {e.grade for e in exams}
    assert {10, 11, 12}.issubset(grades_present)

    # At least 1 Grade 12 THPTQG exam per subject
    for subj in ("math", "physics", "chemistry"):
        g12_thptqg = [
            e
            for e in exams
            if e.subject_id == subj and e.grade == 12 and e.exam_type == "thptqg"
        ]
        assert len(g12_thptqg) >= 1, f"Missing Grade 12 THPTQG mock exam for {subj}"

    # Build canonical chapter and lesson lookup from seeded lessons
    lessons = db_session.query(Lesson).all()
    valid_lesson_ids = {l.id for l in lessons}
    chapters_by_subject = {}
    for lesson in lessons:
        chapters_by_subject.setdefault(lesson.subject_id, set()).add(lesson.chapter)

    lab_linked_per_subject = {"math": 0, "physics": 0, "chemistry": 0}

    for exam in exams:
        questions = (
            db_session.query(ExamQuestion)
            .filter(ExamQuestion.exam_id == exam.id)
            .order_by(ExamQuestion.sort_order.asc())
            .all()
        )
        assert len(questions) > 0, f"Exam {exam.id} has no questions"

        # Total points invariant
        total_pts = sum(q.points for q in questions)
        assert math.isclose(total_pts, exam.total_points, abs_tol=1e-4), (
            f"Exam {exam.id} question points sum {total_pts} != total_points {exam.total_points}"
        )

        q_types = {q.question_type for q in questions}
        if exam.exam_type == "thptqg":
            assert q_types == {"multiple_choice", "true_false", "short_answer"}, (
                f"THPTQG exam {exam.id} missing one of the 3 GDPT 2018 formats: {q_types}"
            )

        canonical_chapters = chapters_by_subject.get(exam.subject_id, set())

        for q in questions:
            ctx = f"{exam.id}/{q.id}"
            assert q.chapter in canonical_chapters, (
                f"Question {ctx} has non-canonical chapter {q.chapter!r} for {exam.subject_id}"
            )
            assert q.points > 0
            assert q.prompt_markdown and q.prompt_markdown.strip()
            assert q.explanation_markdown and q.explanation_markdown.strip()

            _assert_balanced_katex(q.prompt_markdown, f"{ctx} prompt")
            _assert_balanced_katex(q.explanation_markdown, f"{ctx} explanation")

            if q.question_type == "multiple_choice":
                assert q.part_number == 1
                assert isinstance(q.options_json, list) and len(q.options_json) == 4
                for opt in q.options_json:
                    _assert_balanced_katex(str(opt), f"{ctx} mc option")
                idx = q.correct_answer_json.get("index")
                assert isinstance(idx, int) and 0 <= idx <= 3

            elif q.question_type == "true_false":
                assert q.part_number == 2
                assert isinstance(q.options_json, list) and len(q.options_json) == 4
                for stmt in q.options_json:
                    _assert_balanced_katex(str(stmt), f"{ctx} tf statement")
                vals = q.correct_answer_json.get("values")
                assert isinstance(vals, list) and len(vals) == 4
                assert all(isinstance(v, bool) for v in vals)

            elif q.question_type == "short_answer":
                assert q.part_number == 3
                accepted = q.correct_answer_json.get("accepted")
                assert isinstance(accepted, list) and len(accepted) >= 1
                primary_acc = str(accepted[0]).strip()
                assert len(primary_acc) <= 4, (
                    f"{ctx} short_answer primary accepted={primary_acc!r} exceeds 4 OMR characters"
                )
                assert re.fullmatch(r"-?[0-9.,]+", primary_acc), (
                    f"{ctx} short_answer primary accepted={primary_acc!r} contains invalid OMR chars"
                )
                num_val = q.correct_answer_json.get("numeric_value")
                assert isinstance(num_val, (int, float)) and math.isfinite(float(num_val))
                tol = q.correct_answer_json.get("tolerance", 0.01)
                assert isinstance(tol, (int, float)) and tol >= 0
            else:
                raise AssertionError(f"Unknown question_type {q.question_type!r} in {ctx}")

            if q.lab_sim_type is not None:
                assert q.lab_sim_type in VALID_SIM_TYPES, (
                    f"Invalid lab_sim_type {q.lab_sim_type!r} in {ctx}"
                )
                assert isinstance(q.lab_preset_json, dict) and len(q.lab_preset_json) > 0, (
                    f"Missing lab_preset_json for {ctx}"
                )
                if q.lab_lesson_id is not None:
                    assert q.lab_lesson_id in valid_lesson_ids, (
                        f"Invalid lab_lesson_id {q.lab_lesson_id!r} in {ctx}"
                    )
                lab_linked_per_subject[exam.subject_id] += 1

    for subj, count in lab_linked_per_subject.items():
        assert count >= 4, f"Expected >= 4 lab-linked questions for {subj}, got {count}"


def test_seed_exams_is_idempotent(db_session):
    from app.exam_seed import seed_exams
    from app.models import Exam, ExamQuestion

    before_exams = db_session.query(Exam).count()
    before_questions = db_session.query(ExamQuestion).count()

    seed_exams(db_session, force=False)
    db_session.commit()

    assert db_session.query(Exam).count() == before_exams
    assert db_session.query(ExamQuestion).count() == before_questions


def test_official_thptqg_exams_match_gdpt2018_matrix(db_session):
    from app.models import Exam, ExamQuestion

    expected_matrix = {
        "math": {"duration": 90, "mc": 12, "tf": 4, "sa": 6, "total": 22, "mc_pts": 0.25, "tf_pts": 1.0, "sa_pts": 0.5},
        "physics": {"duration": 50, "mc": 18, "tf": 4, "sa": 6, "total": 28, "mc_pts": 0.25, "tf_pts": 1.0, "sa_pts": 0.25},
        "chemistry": {"duration": 50, "mc": 18, "tf": 4, "sa": 6, "total": 28, "mc_pts": 0.25, "tf_pts": 1.0, "sa_pts": 0.25},
    }

    for subj, spec in expected_matrix.items():
        official_thptqg = (
            db_session.query(Exam)
            .filter(
                Exam.subject_id == subj,
                Exam.grade == 12,
                Exam.exam_type == "thptqg",
                Exam.source_type == "official",
            )
            .all()
        )
        assert len(official_thptqg) >= 1, f"Missing official Grade 12 THPTQG exam for {subj}"
        for exam in official_thptqg:
            assert exam.duration_minutes == spec["duration"]
            assert math.isclose(exam.total_points, 10.0, abs_tol=1e-4)
            qs = db_session.query(ExamQuestion).filter(ExamQuestion.exam_id == exam.id).all()
            assert len(qs) == spec["total"], f"{exam.id} expected {spec['total']} Q, got {len(qs)}"
            mc = [q for q in qs if q.question_type == "multiple_choice"]
            tf = [q for q in qs if q.question_type == "true_false"]
            sa = [q for q in qs if q.question_type == "short_answer"]
            assert len(mc) == spec["mc"]
            assert len(tf) == spec["tf"]
            assert len(sa) == spec["sa"]
            assert all(math.isclose(q.points, spec["mc_pts"], abs_tol=1e-4) for q in mc)
            assert all(math.isclose(q.points, spec["tf_pts"], abs_tol=1e-4) for q in tf)
            assert all(math.isclose(q.points, spec["sa_pts"], abs_tol=1e-4) for q in sa)


def test_all_80_lessons_have_all_3_quiz_formats(db_session):
    from app.models import Lesson, QuizQuestion

    lessons = db_session.query(Lesson).all()
    assert len(lessons) == 80

    for lesson in lessons:
        qs = db_session.query(QuizQuestion).filter(QuizQuestion.lesson_id == lesson.id).all()
        q_types = {q.question_type for q in qs}
        assert {"multiple_choice", "true_false", "short_answer"}.issubset(q_types), (
            f"Lesson {lesson.id} missing one of the 3 formats: {q_types}"
        )
        for q in qs:
            _assert_balanced_katex(q.prompt_markdown, f"{lesson.id}/{q.id} prompt")
            _assert_balanced_katex(q.explanation_markdown, f"{lesson.id}/{q.id} explanation")
            if q.question_type == "true_false":
                assert isinstance(q.options, list) and len(q.options) == 4
                vals = (q.correct_answer_json or {}).get("values")
                assert isinstance(vals, list) and len(vals) == 4
            elif q.question_type == "short_answer":
                accepted = (q.correct_answer_json or {}).get("accepted") or []
                assert len(accepted) >= 1
                primary = str(accepted[0]).strip()
                assert len(primary) <= 4, (
                    f"Lesson {lesson.id}/{q.id} SA primary={primary!r} > 4 OMR chars"
                )
