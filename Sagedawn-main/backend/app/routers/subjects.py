from typing import List, Optional, Set
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Lesson, Subject, User, UserLessonProgress
from ..schemas import SubjectSummary
from ..services.auth_service import get_client_session_id, get_optional_user

router = APIRouter(prefix="/api/subjects", tags=["subjects"])


def _completed_lesson_ids(
    db: Session,
    user: Optional[User],
    client_session_id: Optional[str],
) -> Set[str]:
    if user is not None:
        rows = (
            db.query(UserLessonProgress.lesson_id)
            .filter(
                UserLessonProgress.user_id == user.id,
                UserLessonProgress.is_completed.is_(True),
            )
            .all()
        )
        return {row[0] for row in rows}
    if client_session_id is not None:
        rows = (
            db.query(UserLessonProgress.lesson_id)
            .filter(
                UserLessonProgress.user_id.is_(None),
                UserLessonProgress.client_session_id == client_session_id,
                UserLessonProgress.is_completed.is_(True),
            )
            .all()
        )
        return {row[0] for row in rows}
    return set()


@router.get("", response_model=List[SubjectSummary])
def list_subjects(
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    book: Optional[str] = Query(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    subjects = db.query(Subject).order_by(Subject.sort_order.asc()).all()
    completed_ids = _completed_lesson_ids(db, user, client_session_id)
    results: List[SubjectSummary] = []

    for sub in subjects:
        q = db.query(Lesson).filter(Lesson.subject_id == sub.id)
        if grade is not None:
            q = q.filter(Lesson.grade == grade)
        if book and book != "ALL":
            q = q.filter((Lesson.book_series == book) | (Lesson.book_series == "ALL"))

        lessons = q.all()
        total = len(lessons)
        labs = sum(1 for l in lessons if l.has_lab)
        completed = sum(1 for l in lessons if l.id in completed_ids)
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

