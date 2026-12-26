from typing import Dict, List, Optional, Tuple
from fastapi import APIRouter, Depends, Query
from sqlalchemy import case, func, literal
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Lesson, Subject, User, UserLessonProgress
from ..schemas import SubjectSummary
from ..services.auth_service import get_client_session_id, get_optional_user

router = APIRouter(prefix="/api/subjects", tags=["subjects"])


def _completed_subquery(
    db: Session,
    user: Optional[User],
    client_session_id: Optional[str],
):
    if user is not None:
        return (
            db.query(UserLessonProgress.lesson_id)
            .filter(
                UserLessonProgress.user_id == user.id,
                UserLessonProgress.is_completed.is_(True),
            )
            .distinct()
            .subquery()
        )
    if client_session_id is not None:
        return (
            db.query(UserLessonProgress.lesson_id)
            .filter(
                UserLessonProgress.user_id.is_(None),
                UserLessonProgress.client_session_id == client_session_id,
                UserLessonProgress.is_completed.is_(True),
            )
            .distinct()
            .subquery()
        )
    return None


@router.get("", response_model=List[SubjectSummary])
def list_subjects(
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    book: Optional[str] = Query(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    subjects = db.query(Subject).order_by(Subject.sort_order.asc()).all()
    completed_subq = _completed_subquery(db, user, client_session_id)

    lab_expr = func.coalesce(func.sum(case((Lesson.has_lab.is_(True), 1), else_=0)), 0)
    if completed_subq is not None:
        stats_q = (
            db.query(
                Lesson.subject_id,
                func.count(Lesson.id),
                lab_expr,
                func.count(completed_subq.c.lesson_id),
            )
            .outerjoin(completed_subq, Lesson.id == completed_subq.c.lesson_id)
        )
    else:
        stats_q = db.query(
            Lesson.subject_id,
            func.count(Lesson.id),
            lab_expr,
            literal(0),
        )

    if grade is not None:
        stats_q = stats_q.filter(Lesson.grade == grade)
    if book and book != "ALL":
        stats_q = stats_q.filter((Lesson.book_series == book) | (Lesson.book_series == "ALL"))

    stats_by_subject: Dict[str, Tuple[int, int, int]] = {
        subject_id: (int(total or 0), int(labs or 0), int(completed or 0))
        for subject_id, total, labs, completed in stats_q.group_by(Lesson.subject_id).all()
    }

    results: List[SubjectSummary] = []
    for sub in subjects:
        total, labs, completed = stats_by_subject.get(sub.id, (0, 0, 0))
        pct = round((completed / total) * 100) if total > 0 else 0

        results.append(
            SubjectSummary(
                id=sub.id,
                name=sub.name,
                tagline=sub.tagline,
                color_hex=sub.color_hex,
                total_lessons=total,
                lab_lessons=labs,
                completed_lessons=completed,
                progress_percent=pct,
            )
        )
    return results

