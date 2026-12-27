"""GDPT 2018 Exam catalog and idempotent database seeding."""

from __future__ import annotations

import logging
from typing import List
from sqlalchemy.orm import Session

from .exam_data import CHEMISTRY_EXAMS, MATH_EXAMS, PHYSICS_EXAMS
from .security import get_app_env_value, is_prod_like_env

logger = logging.getLogger("sagedawn.seed.exams")

EXAM_CATALOG: List[dict] = MATH_EXAMS + PHYSICS_EXAMS + CHEMISTRY_EXAMS


def seed_exams(db: Session, force: bool = False, commit: bool = True) -> int:
    """Idempotently seed GDPT 2018 exams and questions (insert-only when ``force=False``).

    Refuses ``force=True`` in production-like environments.
    Preserves existing exams (including ``is_published=False`` and edits) and custom questions.
    Returns the number of newly created exams.
    """
    from .models import Exam, ExamAttempt, ExamQuestion

    if force:
        if is_prod_like_env():
            raise RuntimeError(
                f"Refusing destructive seed_exams(force=True) in production-like environment (APP_ENV={get_app_env_value()})."
            )
        db.query(ExamAttempt).delete()
        db.query(ExamQuestion).delete()
        db.query(Exam).delete()
        db.flush()

    created_count = 0

    for exam_data in EXAM_CATALOG:
        exam_id = exam_data["id"]
        existing_exam = db.query(Exam).filter(Exam.id == exam_id).first()
        if existing_exam is not None:
            continue

        slug_owner = db.query(Exam.id).filter(Exam.slug == exam_data["slug"]).first()
        if slug_owner is not None:
            logger.warning(
                "Skipping seed exam '%s': slug '%s' is already used by exam '%s'.",
                exam_id,
                exam_data["slug"],
                slug_owner[0],
            )
            continue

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

        for q_data in exam_data.get("questions", []):
            db.add(
                ExamQuestion(
                    id=q_data["id"],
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

    if commit:
        db.commit()
    else:
        db.flush()
    return created_count
