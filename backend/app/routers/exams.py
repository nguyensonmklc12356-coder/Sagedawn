import uuid
from datetime import datetime
from typing import Dict, List, Literal, Optional

from fastapi import APIRouter, Body, Depends, HTTPException, Query, Request, Response, status
from sqlalchemy.orm import Session, joinedload, selectinload

from ..database import get_db
from ..models import Exam, ExamAttempt, ExamQuestion, User
from ..schemas import (
    ExamAnalyticsChapterStat,
    ExamAnalyticsSubjectStat,
    ExamAnalyticsSummaryOut,
    ExamAttemptClaimIn,
    ExamAttemptClaimOut,
    ExamAttemptStartIn,
    ExamAttemptStartOut,
    ExamAttemptSummaryOut,
    ExamBreakdownItem,
    ExamChapterStat,
    ExamCheckQuestionIn,
    ExamCheckQuestionOut,
    ExamDetailOut,
    ExamDraftSaveIn,
    ExamDraftSaveOut,
    ExamPartCounts,
    ExamQuestionPublicOut,
    ExamSubmitIn,
    ExamSubmitOut,
    ExamSummaryOut,
)
from ..security import enforce_rate_limit
from ..services.auth_service import (
    claim_guest_attempts,
    get_client_session_id,
    get_current_user,
    get_optional_user,
    resolve_claim_session_id,
)
from ..services.exam_grader import grade_exam, grade_question
from ..utils.text import normalize_vn
from ..utils.time import utc_now

router = APIRouter(prefix="/api", tags=["exams"])

TIMED_MOCK_GRACE_SECONDS = 60


def _normalize_mode(raw: Optional[str]) -> Literal["timed_mock", "instant_practice"]:
    return "instant_practice" if raw == "instant_practice" else "timed_mock"


def _compute_part_counts(questions: List[ExamQuestion]) -> ExamPartCounts:
    mc = sum(1 for q in questions if q.question_type == "multiple_choice")
    tf = sum(1 for q in questions if q.question_type == "true_false")
    sa = sum(1 for q in questions if q.question_type == "short_answer")
    return ExamPartCounts(multiple_choice=mc, true_false=tf, short_answer=sa)


def _owner_attempts_query(db: Session, user: Optional[User], client_session_id: Optional[str]):
    q = db.query(ExamAttempt)
    if user is not None:
        return q.filter(ExamAttempt.user_id == user.id)
    if client_session_id is not None:
        return q.filter(ExamAttempt.user_id.is_(None), ExamAttempt.client_session_id == client_session_id)
    return None


def _assert_attempt_access(
    attempt: ExamAttempt,
    user: Optional[User],
    client_session_id: Optional[str],
) -> None:
    is_admin = user is not None and user.role == "admin"
    if attempt.user_id is not None:
        if user is None or (attempt.user_id != user.id and not is_admin):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Không có quyền truy cập bài làm này")
        return

    if attempt.client_session_id is not None:
        if client_session_id != attempt.client_session_id and not is_admin:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Không có quyền truy cập bài làm này")
        return

    # Fail closed on orphan attempts (neither user_id nor client_session_id)
    if not is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Không có quyền truy cập bài làm này")


def _compute_server_elapsed(attempt: ExamAttempt, now: Optional[datetime] = None) -> int:
    ref_now = now or utc_now()
    started = attempt.started_at or ref_now
    return max(0, int((ref_now - started).total_seconds()))


def _filter_exam_answers(raw_answers: Optional[dict], valid_qids: set[str]) -> dict:
    if not isinstance(raw_answers, dict):
        return {}
    return {str(k): v for k, v in raw_answers.items() if str(k) in valid_qids}


def _filter_flagged_ids(raw_flagged: Optional[List[str]], valid_qids: set[str]) -> List[str]:
    if not isinstance(raw_flagged, list):
        return []
    out: List[str] = []
    seen: set[str] = set()
    for item in raw_flagged:
        sid = str(item)
        if sid in valid_qids and sid not in seen:
            out.append(sid)
            seen.add(sid)
    return out


def _exam_to_summary(
    exam: Exam,
    attempt_count: int = 0,
    best_score: Optional[float] = None,
) -> ExamSummaryOut:
    questions = exam.questions or []
    return ExamSummaryOut(
        id=exam.id,
        slug=exam.slug,
        title=exam.title,
        description=exam.description,
        subject_id=exam.subject_id,
        grade=exam.grade,
        exam_type=exam.exam_type,
        duration_minutes=exam.duration_minutes,
        total_points=float(exam.total_points),
        question_count=len(questions),
        part_counts=_compute_part_counts(questions),
        attempt_count=attempt_count,
        best_score=best_score,
    )


def _exam_to_detail(
    exam: Exam,
    attempt_count: int = 0,
    best_score: Optional[float] = None,
) -> ExamDetailOut:
    questions = sorted(exam.questions or [], key=lambda q: q.sort_order)
    public_questions = [
        ExamQuestionPublicOut(
            id=q.id,
            sort_order=q.sort_order,
            question_type=q.question_type,
            part_number=q.part_number,
            chapter=q.chapter,
            difficulty=q.difficulty,
            prompt_markdown=q.prompt_markdown,
            options=q.options_json,
            points=float(q.points),
            lab_lesson_id=q.lab_lesson_id,
            lab_sim_type=q.lab_sim_type,
        )
        for q in questions
    ]
    return ExamDetailOut(
        id=exam.id,
        slug=exam.slug,
        title=exam.title,
        description=exam.description,
        subject_id=exam.subject_id,
        grade=exam.grade,
        exam_type=exam.exam_type,
        duration_minutes=exam.duration_minutes,
        total_points=float(exam.total_points),
        question_count=len(questions),
        part_counts=_compute_part_counts(questions),
        attempt_count=attempt_count,
        best_score=best_score,
        questions=public_questions,
    )


def _get_exam_stats_map(
    db: Session,
    user: Optional[User],
    client_session_id: Optional[str],
    exam_ids: Optional[List[str]] = None,
) -> Dict[str, tuple]:
    base_q = _owner_attempts_query(db, user, client_session_id)
    if base_q is None:
        return {}
    q = base_q.filter(ExamAttempt.status == "submitted")
    if exam_ids is not None:
        if not exam_ids:
            return {}
        q = q.filter(ExamAttempt.exam_id.in_(exam_ids))
    stats: Dict[str, List[float]] = {}
    for att in q.all():
        if att.score is not None:
            stats.setdefault(att.exam_id, []).append(float(att.score))
    return {eid: (len(scores), max(scores)) for eid, scores in stats.items()}


def _build_start_out(attempt: ExamAttempt, exam: Exam, attempt_count: int = 0, best_score: Optional[float] = None) -> ExamAttemptStartOut:
    total_sec = max(0, int(exam.duration_minutes) * 60)
    mode = _normalize_mode(attempt.mode)
    if mode == "timed_mock":
        server_elapsed = _compute_server_elapsed(attempt)
        spent = max(int(attempt.time_spent_seconds or 0), server_elapsed)
    else:
        spent = max(0, int(attempt.time_spent_seconds or 0))
    remaining = max(0, total_sec - spent)
    return ExamAttemptStartOut(
        attempt_id=attempt.id,
        exam_id=exam.id,
        mode=mode,
        status="in_progress",
        started_at=attempt.started_at,
        updated_at=attempt.updated_at,
        time_spent_seconds=spent,
        remaining_seconds=remaining,
        answers=attempt.answers_json if isinstance(attempt.answers_json, dict) else {},
        flagged_ids=list(attempt.flagged_ids_json) if isinstance(attempt.flagged_ids_json, list) else [],
        exam=_exam_to_detail(exam, attempt_count=attempt_count, best_score=best_score),
    )


def _build_submit_out(attempt: ExamAttempt, exam: Exam, breakdown_raw: List[dict]) -> ExamSubmitOut:
    score = float(attempt.score or 0.0)
    max_score = float(attempt.max_score or exam.total_points or 10.0)
    pct = round((score / max_score) * 100) if max_score > 0 else 0
    chapter_stats = [
        ExamChapterStat(**cs)
        for cs in (attempt.chapter_stats_json or [])
        if isinstance(cs, dict)
    ]
    breakdown = [ExamBreakdownItem(**item) for item in breakdown_raw]
    return ExamSubmitOut(
        attempt_id=attempt.id,
        exam_id=exam.id,
        exam_title=exam.title,
        subject_id=exam.subject_id,
        grade=exam.grade,
        mode=_normalize_mode(attempt.mode),
        status="submitted",
        score=score,
        max_score=max_score,
        percentage=pct,
        correct_count=int(attempt.correct_count or 0),
        total_questions=int(attempt.total_questions or len(breakdown)),
        time_spent_seconds=int(attempt.time_spent_seconds or 0),
        started_at=attempt.started_at,
        submitted_at=attempt.submitted_at or attempt.updated_at,
        chapter_stats=chapter_stats,
        breakdown=breakdown,
    )


@router.get("/exams", response_model=List[ExamSummaryOut])
def list_exams(
    response: Response,
    subject: Optional[str] = Query(default=None),
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    exam_type: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None, max_length=120),
    limit: int = Query(default=100, ge=1, le=200),
    offset: int = Query(default=0, ge=0, le=100_000),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    base_query = db.query(Exam).filter(Exam.is_published.is_(True))
    if subject and subject != "all":
        base_query = base_query.filter(Exam.subject_id == subject)
    if grade is not None:
        base_query = base_query.filter(Exam.grade == grade)
    if exam_type and exam_type != "all":
        base_query = base_query.filter(Exam.exam_type == exam_type)

    ordered_query = base_query.options(selectinload(Exam.questions)).order_by(
        Exam.grade.desc(),
        Exam.subject_id.asc(),
        Exam.created_at.asc(),
    )

    if q and q.strip():
        norm_q = normalize_vn(q)
        tokens = [tok for tok in norm_q.split(" ") if tok][:12]
        if tokens:
            candidates = ordered_query.all()
            filtered: List[Exam] = []
            for ex in candidates:
                chapters = " ".join({qu.chapter for qu in ex.questions})
                haystack = normalize_vn(f"{ex.title} {ex.description} {chapters} {ex.subject_id} lop {ex.grade}")
                if all(tok in haystack for tok in tokens):
                    filtered.append(ex)
            total = len(filtered)
            exams = filtered[offset : offset + limit]
        else:
            total = base_query.count()
            exams = ordered_query.offset(offset).limit(limit).all()
    else:
        total = base_query.count()
        exams = ordered_query.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    if not exams:
        return []

    stats_map = _get_exam_stats_map(db, user, client_session_id, [ex.id for ex in exams])
    return [
        _exam_to_summary(
            ex,
            attempt_count=stats_map.get(ex.id, (0, None))[0],
            best_score=stats_map.get(ex.id, (0, None))[1],
        )
        for ex in exams
    ]


@router.get("/exams/analytics/summary", response_model=ExamAnalyticsSummaryOut)
def get_exam_analytics_summary(
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    base_q = _owner_attempts_query(db, user, client_session_id)
    if base_q is None:
        return ExamAnalyticsSummaryOut(
            total_attempts=0,
            average_score=0.0,
            best_score=0.0,
            by_subject=[],
            chapter_mastery=[],
        )

    attempts = (
        base_q.options(joinedload(ExamAttempt.exam))
        .filter(ExamAttempt.status == "submitted")
        .order_by(ExamAttempt.submitted_at.desc())
        .all()
    )
    if not attempts:
        return ExamAnalyticsSummaryOut(
            total_attempts=0,
            average_score=0.0,
            best_score=0.0,
            by_subject=[],
            chapter_mastery=[],
        )

    scores = [float(a.score or 0.0) for a in attempts]
    total_attempts = len(attempts)
    avg_score = round(sum(scores) / total_attempts, 2)
    best_score = round(max(scores), 2)

    subj_acc: Dict[str, List[float]] = {}
    chap_acc: Dict[tuple, Dict[str, float]] = {}

    for att in attempts:
        if not att.exam:
            continue
        sid = att.exam.subject_id
        subj_acc.setdefault(sid, []).append(float(att.score or 0.0))
        for cs in (att.chapter_stats_json or []):
            if not isinstance(cs, dict):
                continue
            chap_name = cs.get("chapter")
            if not chap_name:
                continue
            key = (sid, chap_name)
            if key not in chap_acc:
                chap_acc[key] = {"earned": 0.0, "possible": 0.0, "attempts": 0}
            chap_acc[key]["earned"] += float(cs.get("earned") or 0.0)
            chap_acc[key]["possible"] += float(cs.get("possible") or 0.0)
            chap_acc[key]["attempts"] += 1

    by_subject = [
        ExamAnalyticsSubjectStat(
            subject_id=sid,
            attempts=len(vals),
            average_score=round(sum(vals) / len(vals), 2),
            best_score=round(max(vals), 2),
        )
        for sid, vals in sorted(subj_acc.items())
    ]

    chapter_mastery = []
    for (sid, chap_name), agg in chap_acc.items():
        earned = round(agg["earned"], 2)
        possible = round(agg["possible"], 2)
        pct = round((earned / possible) * 100, 1) if possible > 0 else 0.0
        chapter_mastery.append(
            ExamAnalyticsChapterStat(
                subject_id=sid,
                chapter=chap_name,
                earned=earned,
                possible=possible,
                percent=pct,
                attempts=int(agg["attempts"]),
            )
        )
    chapter_mastery.sort(key=lambda item: (item.subject_id, item.percent))

    return ExamAnalyticsSummaryOut(
        total_attempts=total_attempts,
        average_score=avg_score,
        best_score=best_score,
        by_subject=by_subject,
        chapter_mastery=chapter_mastery,
    )


@router.get("/exams/{exam_id}", response_model=ExamDetailOut)
def get_exam_detail(
    exam_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    exam = (
        db.query(Exam)
        .options(joinedload(Exam.questions))
        .filter((Exam.id == exam_id) | (Exam.slug == exam_id), Exam.is_published.is_(True))
        .first()
    )
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy đề thi")

    stats_map = _get_exam_stats_map(db, user, client_session_id, [exam.id])
    attempt_count, best_score = stats_map.get(exam.id, (0, None))
    return _exam_to_detail(exam, attempt_count=attempt_count, best_score=best_score)


@router.post("/exams/{exam_id}/attempts", response_model=ExamAttemptStartOut)
def start_or_resume_exam_attempt(
    exam_id: str,
    force_new: bool = Query(default=False),
    mode: Optional[Literal["timed_mock", "instant_practice"]] = Query(default=None),
    payload: Optional[ExamAttemptStartIn] = Body(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    if user is None and not client_session_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cần đăng nhập hoặc cung cấp X-Client-Session hợp lệ để bắt đầu bài thi.",
        )

    exam = (
        db.query(Exam)
        .options(joinedload(Exam.questions))
        .filter((Exam.id == exam_id) | (Exam.slug == exam_id), Exam.is_published.is_(True))
        .first()
    )
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy đề thi")

    should_force_new = force_new or bool(payload and payload.force_new)
    requested_mode = _normalize_mode(mode or (payload.mode if payload else "timed_mock"))
    stats_map = _get_exam_stats_map(db, user, client_session_id, [exam.id])
    attempt_count, best_score = stats_map.get(exam.id, (0, None))

    if not should_force_new:
        owner_q = _owner_attempts_query(db, user, client_session_id)
        if owner_q is not None:
            existing = (
                owner_q.filter(
                    ExamAttempt.exam_id == exam.id,
                    ExamAttempt.mode == requested_mode,
                    ExamAttempt.status == "in_progress",
                )
                .order_by(ExamAttempt.started_at.desc())
                .first()
            )
            if existing is not None:
                return _build_start_out(existing, exam, attempt_count=attempt_count, best_score=best_score)

    now = utc_now()
    attempt = ExamAttempt(
        id=f"eatt-{uuid.uuid4().hex[:12]}",
        exam_id=exam.id,
        user_id=user.id if user is not None else None,
        client_session_id=None if user is not None else client_session_id,
        mode=requested_mode,
        status="in_progress",
        answers_json={},
        flagged_ids_json=[],
        score=None,
        max_score=float(exam.total_points),
        correct_count=0,
        total_questions=len(exam.questions),
        chapter_stats_json=[],
        time_spent_seconds=0,
        started_at=now,
        updated_at=now,
        submitted_at=None,
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    return _build_start_out(attempt, exam, attempt_count=attempt_count, best_score=best_score)


@router.post("/exam-attempts/claim", response_model=ExamAttemptClaimOut)
def claim_exam_attempts(
    request: Request,
    payload: Optional[ExamAttemptClaimIn] = Body(default=None),
    current_user: User = Depends(get_current_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "claim_guest", max_requests=15, window_seconds=60, subject_key=current_user.id)
    body_cid = payload.client_session_id if payload else None
    cid = resolve_claim_session_id(client_session_id, body_cid)
    claimed = claim_guest_attempts(db, current_user.id, cid)
    return ExamAttemptClaimOut(claimed_count=claimed)


@router.patch("/exam-attempts/{attempt_id}", response_model=ExamDraftSaveOut)
def save_exam_attempt_draft(
    attempt_id: str,
    payload: ExamDraftSaveIn,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    attempt = db.query(ExamAttempt).filter(ExamAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy lượt làm bài")

    _assert_attempt_access(attempt, user, client_session_id)

    if attempt.status == "submitted":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Bài thi đã nộp, không thể lưu nháp")

    exam = (
        db.query(Exam)
        .options(joinedload(Exam.questions))
        .filter(Exam.id == attempt.exam_id)
        .first()
    )
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy đề thi")

    now = utc_now()
    server_elapsed = _compute_server_elapsed(attempt, now)
    if attempt.mode == "timed_mock":
        max_allowed = max(0, int(exam.duration_minutes) * 60) + TIMED_MOCK_GRACE_SECONDS
        if server_elapsed > max_allowed:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Bài thi đã hết thời gian làm bài. Vui lòng nộp bài.",
            )

    valid_qids = {q.id for q in (exam.questions or [])}
    attempt.answers_json = _filter_exam_answers(payload.answers, valid_qids)
    attempt.flagged_ids_json = _filter_flagged_ids(payload.flagged_ids, valid_qids)
    # Enforce monotonic time_spent_seconds bounded by server wall clock for timed_mock
    prev_spent = max(0, int(attempt.time_spent_seconds or 0))
    req_spent = max(0, int(payload.time_spent_seconds))
    attempt.time_spent_seconds = (
        max(prev_spent, server_elapsed) if attempt.mode == "timed_mock" else max(prev_spent, req_spent)
    )
    attempt.updated_at = now
    db.commit()
    db.refresh(attempt)

    return ExamDraftSaveOut(
        attempt_id=attempt.id,
        updated_at=attempt.updated_at,
        saved_count=len(attempt.answers_json or {}),
    )


@router.post("/exam-attempts/{attempt_id}/check-question", response_model=ExamCheckQuestionOut)
def check_exam_question(
    attempt_id: str,
    payload: ExamCheckQuestionIn,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    attempt = db.query(ExamAttempt).filter(ExamAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy lượt làm bài")

    _assert_attempt_access(attempt, user, client_session_id)

    if attempt.mode != "instant_practice":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chế độ thi thử bấm giờ khóa đáp án cho tới khi nộp bài",
        )

    if attempt.status == "submitted":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Bài luyện đã tổng kết, không thể kiểm tra lại từng câu",
        )

    question = (
        db.query(ExamQuestion)
        .filter(ExamQuestion.exam_id == attempt.exam_id, ExamQuestion.id == payload.question_id)
        .first()
    )
    if not question:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy câu hỏi trong đề thi")

    earned, is_correct = grade_question(question, payload.answer)

    answers_copy = dict(attempt.answers_json or {})
    answers_copy[question.id] = dict(payload.answer)
    attempt.answers_json = answers_copy
    attempt.updated_at = utc_now()
    db.commit()

    return ExamCheckQuestionOut(
        question_id=question.id,
        earned_points=round(earned, 4),
        max_points=round(float(question.points or 0.0), 4),
        is_correct=is_correct,
        correct_answer=question.correct_answer_json or {},
        explanation_markdown=question.explanation_markdown or "",
        lab_lesson_id=question.lab_lesson_id,
        lab_sim_type=question.lab_sim_type,
        lab_preset_json=question.lab_preset_json,
    )


@router.post("/exam-attempts/{attempt_id}/submit", response_model=ExamSubmitOut)
def submit_exam_attempt(
    attempt_id: str,
    payload: Optional[ExamSubmitIn] = Body(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    attempt = db.query(ExamAttempt).filter(ExamAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy lượt làm bài")

    _assert_attempt_access(attempt, user, client_session_id)

    exam = (
        db.query(Exam)
        .options(joinedload(Exam.questions))
        .filter(Exam.id == attempt.exam_id)
        .first()
    )
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy đề thi")

    questions = sorted(exam.questions or [], key=lambda q: q.sort_order)

    # Idempotent submit: return existing graded result without modifying score or submitted_at
    if attempt.status == "submitted":
        graded = grade_exam(questions, attempt.answers_json, exam.total_points)
        return _build_submit_out(attempt, exam, graded["breakdown"])

    now = utc_now()
    server_elapsed = _compute_server_elapsed(attempt, now)
    max_duration = max(0, int(exam.duration_minutes) * 60)
    within_deadline = (attempt.mode != "timed_mock") or (server_elapsed <= max_duration + TIMED_MOCK_GRACE_SECONDS)
    valid_qids = {q.id for q in questions}

    if payload is not None:
        if within_deadline:
            if payload.answers is not None:
                attempt.answers_json = _filter_exam_answers(payload.answers, valid_qids)
            if payload.flagged_ids is not None:
                attempt.flagged_ids_json = _filter_flagged_ids(payload.flagged_ids, valid_qids)
        if attempt.mode == "timed_mock":
            attempt.time_spent_seconds = max(int(attempt.time_spent_seconds or 0), min(server_elapsed, max_duration + TIMED_MOCK_GRACE_SECONDS))
        elif payload.time_spent_seconds is not None:
            attempt.time_spent_seconds = max(int(attempt.time_spent_seconds or 0), int(payload.time_spent_seconds))
    elif attempt.mode == "timed_mock":
        attempt.time_spent_seconds = max(int(attempt.time_spent_seconds or 0), min(server_elapsed, max_duration + TIMED_MOCK_GRACE_SECONDS))

    graded = grade_exam(questions, attempt.answers_json, exam.total_points)
    attempt.status = "submitted"
    attempt.score = graded["score"]
    attempt.max_score = float(exam.total_points)
    attempt.correct_count = graded["correct_count"]
    attempt.total_questions = graded["total_questions"]
    attempt.chapter_stats_json = graded["chapter_stats"]
    attempt.updated_at = now
    attempt.submitted_at = now

    db.commit()
    db.refresh(attempt)

    return _build_submit_out(attempt, exam, graded["breakdown"])


@router.get("/exam-attempts", response_model=List[ExamAttemptSummaryOut])
def list_exam_attempts(
    exam_id: Optional[str] = Query(default=None),
    subject: Optional[str] = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    owner_q = _owner_attempts_query(db, user, client_session_id)
    if owner_q is None:
        return []

    query = owner_q.options(joinedload(ExamAttempt.exam)).join(Exam, ExamAttempt.exam_id == Exam.id)
    if exam_id:
        query = query.filter((Exam.id == exam_id) | (Exam.slug == exam_id))
    if subject and subject != "all":
        query = query.filter(Exam.subject_id == subject)

    attempts = query.order_by(ExamAttempt.started_at.desc()).limit(limit).all()
    return [
        ExamAttemptSummaryOut(
            attempt_id=a.id,
            exam_id=a.exam_id,
            exam_slug=a.exam.slug,
            exam_title=a.exam.title,
            subject_id=a.exam.subject_id,
            grade=a.exam.grade,
            mode=_normalize_mode(a.mode),
            status=a.status,
            score=float(a.score) if a.score is not None else None,
            max_score=float(a.max_score),
            correct_count=int(a.correct_count or 0),
            total_questions=int(a.total_questions or 0),
            time_spent_seconds=int(a.time_spent_seconds or 0),
            started_at=a.started_at,
            submitted_at=a.submitted_at,
        )
        for a in attempts
        if a.exam is not None
    ]


@router.get("/exam-attempts/{attempt_id}")
def get_exam_attempt_detail(
    attempt_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    attempt = db.query(ExamAttempt).filter(ExamAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy lượt làm bài")

    _assert_attempt_access(attempt, user, client_session_id)

    exam = (
        db.query(Exam)
        .options(joinedload(Exam.questions))
        .filter(Exam.id == attempt.exam_id)
        .first()
    )
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy đề thi")

    if attempt.status == "submitted":
        questions = sorted(exam.questions or [], key=lambda q: q.sort_order)
        graded = grade_exam(questions, attempt.answers_json, exam.total_points)
        return _build_submit_out(attempt, exam, graded["breakdown"])

    stats_map = _get_exam_stats_map(db, user, client_session_id, [exam.id])
    attempt_count, best_score = stats_map.get(exam.id, (0, None))
    return _build_start_out(attempt, exam, attempt_count=attempt_count, best_score=best_score)
