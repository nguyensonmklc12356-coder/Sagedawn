"""GDPT 2018 Exam catalog and idempotent database seeding."""

from __future__ import annotations

from typing import Dict, List
from sqlalchemy.orm import Session

from .exam_data import CHEMISTRY_EXAMS, MATH_EXAMS, PHYSICS_EXAMS

EXAM_CATALOG: List[dict] = MATH_EXAMS + PHYSICS_EXAMS + CHEMISTRY_EXAMS


def seed_exams(db: Session, force: bool = False) -> int:
    """Idempotently seed/upsert GDPT 2018 exams and questions.

    Preserves existing ``exam_attempts`` unless ``force=True``.
    Returns the number of newly created exams (or total seeded when ``force=True``).
    """
    from .models import Exam, ExamAttempt, ExamQuestion

    if force:
        db.query(ExamAttempt).delete()
        db.query(ExamQuestion).delete()
        db.query(Exam).delete()
        db.flush()

    created_count = 0

    for exam_data in EXAM_CATALOG:
        exam_id = exam_data["id"]
        existing_exam = db.query(Exam).filter(Exam.id == exam_id).first()

        if existing_exam is None:
            exam_row = Exam(
                id=exam_id,
                slug=exam_data["slug"],
                title=exam_data["title"],
                description=exam_data.get("description", ""),
                subject_id=exam_data["subject_id"],
                grade=exam_data["grade"],
                exam_type=exam_data.get("exam_type", "thptqg"),
                duration_minutes=exam_data.get("duration_minutes", 50),
                total_points=exam_data.get("total_points", 10.0),
                is_published=exam_data.get("is_published", True),
                source_type=exam_data.get("source_type", "official"),
                book_series=exam_data.get("book_series", "ALL"),
            )
            db.add(exam_row)
            db.flush()
            created_count += 1
        else:
            existing_exam.slug = exam_data["slug"]
            existing_exam.title = exam_data["title"]
            existing_exam.description = exam_data.get("description", "")
            existing_exam.subject_id = exam_data["subject_id"]
            existing_exam.grade = exam_data["grade"]
            existing_exam.exam_type = exam_data.get("exam_type", "thptqg")
            existing_exam.duration_minutes = exam_data.get("duration_minutes", 50)
            existing_exam.total_points = exam_data.get("total_points", 10.0)
            existing_exam.is_published = exam_data.get("is_published", True)
            existing_exam.source_type = exam_data.get("source_type", "official")
            existing_exam.book_series = exam_data.get("book_series", "ALL")

        existing_questions: Dict[str, ExamQuestion] = {
            q.id: q
            for q in db.query(ExamQuestion).filter(ExamQuestion.exam_id == exam_id).all()
        }
        desired_q_ids = {q_data["id"] for q_data in exam_data.get("questions", [])}

        for stale_id, stale_q in existing_questions.items():
            if stale_id not in desired_q_ids:
                db.delete(stale_q)

        for q_data in exam_data.get("questions", []):
            q_id = q_data["id"]
            q_row = existing_questions.get(q_id)
            if q_row is None:
                db.add(
                    ExamQuestion(
                        id=q_id,
                        exam_id=exam_id,
                        sort_order=q_data["sort_order"],
                        question_type=q_data["question_type"],
                        part_number=q_data["part_number"],
                        chapter=q_data["chapter"],
                        difficulty=q_data.get("difficulty", "medium"),
                        prompt_markdown=q_data["prompt_markdown"],
                        options_json=q_data.get("options_json"),
                        correct_answer_json=q_data["correct_answer_json"],
                        points=q_data["points"],
                        explanation_markdown=q_data.get("explanation_markdown", ""),
                        lab_lesson_id=q_data.get("lab_lesson_id"),
                        lab_sim_type=q_data.get("lab_sim_type"),
                        lab_preset_json=q_data.get("lab_preset_json"),
                    )
                )
            else:
                q_row.sort_order = q_data["sort_order"]
                q_row.question_type = q_data["question_type"]
                q_row.part_number = q_data["part_number"]
                q_row.chapter = q_data["chapter"]
                q_row.difficulty = q_data.get("difficulty", "medium")
                q_row.prompt_markdown = q_data["prompt_markdown"]
                q_row.options_json = q_data.get("options_json")
                q_row.correct_answer_json = q_data["correct_answer_json"]
                q_row.points = q_data["points"]
                q_row.explanation_markdown = q_data.get("explanation_markdown", "")
                q_row.lab_lesson_id = q_data.get("lab_lesson_id")
                q_row.lab_sim_type = q_data.get("lab_sim_type")
                q_row.lab_preset_json = q_data.get("lab_preset_json")

    db.commit()
    return created_count
