import hashlib
import json
import math
import re
import threading
import unicodedata
import uuid
from collections import OrderedDict
from datetime import datetime
from typing import Any, Dict, List, Optional, Set, Tuple

from fastapi import APIRouter, Body, Depends, File, Form, HTTPException, Query, Request, Response, UploadFile, status
from sqlalchemy import false, func, or_
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import (
    Lesson,
    LessonResource,
    QuizAttempt,
    QuizQuestion,
    SavedSimulation,
    Subject,
    User,
    UserLessonProgress,
)
from ..schemas import (
    GlobalSearchResponse,
    LessonCreateIn,
    LessonDetailOut,
    LessonListItem,
    LessonProgressIn,
    LessonProgressOut,
    LessonResourceOut,
    QuizAttemptOut,
    QuizBreakdownItem,
    QuizQuestionOut,
    QuizSubmitIn,
    QuizSubmitOut,
    SavedSimulationOut,
    SearchHitItem,
    SgkExerciseOut,
)
from ..security import enforce_rate_limit, validate_safe_http_url
from ..services.auth_service import get_client_session_id, get_optional_user, require_admin
from ..services.exam_grader import TRUE_FALSE_MULTIPLIER, _normalize_short_answer
from ..services.storage_service import (
    MAX_UPLOAD_BYTES,
    delete_stored_file,
    save_uploaded_bytes,
)
from ..utils.text import normalize_vn  # re-exported for backwards compatibility
from ..utils.time import utc_now

router = APIRouter(prefix="/api", tags=["lessons"])


def _get_completed_lesson_ids(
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


def _apply_quiz_attempt_owner_filter(query, user: Optional[User], client_session_id: Optional[str]):
    if user is not None:
        return query.filter(QuizAttempt.user_id == user.id)
    if client_session_id is not None:
        return query.filter(
            QuizAttempt.user_id.is_(None),
            QuizAttempt.client_session_id == client_session_id,
        )
    return query.filter(false())


def _apply_resource_visibility(query, user: Optional[User], client_session_id: Optional[str]):
    if user is not None:
        return query.filter(
            or_(LessonResource.is_system.is_(True), LessonResource.user_id == user.id)
        )
    if client_session_id is not None:
        return query.filter(
            or_(
                LessonResource.is_system.is_(True),
                (
                    LessonResource.user_id.is_(None)
                    & (LessonResource.client_session_id == client_session_id)
                ),
            )
        )
    return query.filter(LessonResource.is_system.is_(True))


def _apply_simulation_visibility(query, user: Optional[User], client_session_id: Optional[str]):
    if user is not None:
        return query.filter(
            or_(SavedSimulation.is_system.is_(True), SavedSimulation.user_id == user.id)
        )
    if client_session_id is not None:
        return query.filter(
            or_(
                SavedSimulation.is_system.is_(True),
                (
                    SavedSimulation.user_id.is_(None)
                    & (SavedSimulation.client_session_id == client_session_id)
                ),
            )
        )
    return query.filter(SavedSimulation.is_system.is_(True))


def _upsert_lesson_progress(
    db: Session,
    *,
    lesson_id: str,
    user: Optional[User],
    client_session_id: Optional[str],
    mark_completed: bool,
    now: datetime,
) -> UserLessonProgress:
    if user is not None:
        progress = (
            db.query(UserLessonProgress)
            .filter(
                UserLessonProgress.user_id == user.id,
                UserLessonProgress.lesson_id == lesson_id,
            )
            .first()
        )
    else:
        progress = (
            db.query(UserLessonProgress)
            .filter(
                UserLessonProgress.user_id.is_(None),
                UserLessonProgress.client_session_id == client_session_id,
                UserLessonProgress.lesson_id == lesson_id,
            )
            .first()
        )

    if progress is not None:
        progress.last_studied_at = now
        if mark_completed:
            progress.is_completed = True
            if progress.completed_at is None:
                progress.completed_at = now
    else:
        progress = UserLessonProgress(
            id=f"ulp-{uuid.uuid4().hex[:12]}",
            user_id=user.id if user is not None else None,
            client_session_id=None if user is not None else client_session_id,
            lesson_id=lesson_id,
            is_completed=bool(mark_completed),
            completed_at=now if mark_completed else None,
            last_studied_at=now,
        )
        db.add(progress)
    return progress

SIM_SEARCH_META: Dict[str, str] = {
    "geometry_3d": "hinh hoc khong gian 3d hinh chop tu dien lang tru thiet dien duong vuong goc",
    "cubic_func": "ham so bac ba khao sat do thi cuc tri dao ham bien thien",
    "spring_pendulum": "con lac lo xo con lac don dao dong dieu hoa chu ky tan so 3d",
    "wave_interference": "giao thoa song co song nuoc song dung giao thoa khe young buoc song 2d 3d",
    "em_wave": "song dien tu thang song anh sang buoc song E B vuong goc 3d",
    "sound_speed": "thuc hanh do toc do truyen am ong cong huong song dung am thoa web audio",
    "sound_frequency": "thuc hanh do tan so song am dao dong ky oscilloscope bua go am thoa",
    "electric_field": "dien truong duong suc dien dien tich diem cuong do dien truong vector 3d",
    "dc_circuit": "mach dien mot chieu dinh luat ohm nguon dien suat dien dong pin dien hoa do r",
    "projectile_drag": "chuyen dong nem xien nem ngang luc can khong khi quy dao parabol",
    "acid_base_titration": "chuan do axit bazo ph chi thi phenolphthalein hoa hoc thi nghiem ao",
}


def _clean_markdown(text: str) -> str:
    cleaned = re.sub(r"[#*`>\[\]()$]", " ", text or "")
    return re.sub(r"\s+", " ", cleaned).strip()


_WORD_RE = re.compile(r"[a-z0-9]+")


def _extract_snippet(raw_text: str, tokens: List[str], max_len: int = 125) -> str:
    clean = unicodedata.normalize("NFC", _clean_markdown(raw_text))
    if not clean:
        return ""
    norm_chars: List[str] = []
    src_indices: List[int] = []
    prev_space = True
    for i, ch in enumerate(clean):
        if ch.isspace():
            if not prev_space:
                norm_chars.append(" ")
                src_indices.append(i)
                prev_space = True
            continue
        folded = ch.replace("đ", "d").replace("Đ", "D")
        for sub in unicodedata.normalize("NFD", folded):
            if unicodedata.category(sub) != "Mn":
                norm_chars.append(sub.lower())
                src_indices.append(i)
                prev_space = False
    while norm_chars and norm_chars[-1] == " ":
        norm_chars.pop()
        src_indices.pop()
    norm_clean = "".join(norm_chars)

    hit_idx = -1
    if len(tokens) > 1:
        phrase_idx = norm_clean.find(" ".join(tokens))
        if phrase_idx != -1:
            hit_idx = phrase_idx
    if hit_idx == -1:
        for tok in tokens:
            idx = norm_clean.find(tok)
            if idx != -1:
                hit_idx = idx
                break
    if hit_idx == -1:
        return clean[:max_len] + ("..." if len(clean) > max_len else "")
    orig_idx = src_indices[hit_idx]
    start = max(0, orig_idx - 35)
    end = min(len(clean), start + max_len)
    while start > 0 and unicodedata.category(clean[start]) == "Mn":
        start -= 1
    while end < len(clean) and unicodedata.category(clean[end]) == "Mn":
        end += 1
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(clean) else ""
    return f"{prefix}{clean[start:end].strip()}{suffix}"


def _token_pattern(tok: str) -> re.Pattern:
    escaped = re.escape(tok)
    # Short Vietnamese syllables (<=2 chars, e.g. "am", "tu", "ph", "3d") must match whole word
    if len(tok) <= 2:
        return re.compile(rf"(?<![a-z0-9]){escaped}(?![a-z0-9])")
    # Longer prefixes/terms can match from any word boundary
    return re.compile(rf"(?<![a-z0-9]){escaped}")


def _matches_tokens(norm_text: str, patterns: List[re.Pattern]) -> bool:
    return all(pat.search(norm_text) is not None for pat in patterns)


_NORM_LESSON_CACHE_MAX_SIZE = 512
_NORM_LESSON_CACHE: "OrderedDict[Tuple[str, str], tuple]" = OrderedDict()
_NORM_LESSON_CACHE_LOCK = threading.Lock()


def clear_lesson_norm_cache() -> None:
    """Clear the bounded lesson search normalization LRU cache."""
    with _NORM_LESSON_CACHE_LOCK:
        _NORM_LESSON_CACHE.clear()


def _lesson_content_hash(lesson: Lesson) -> str:
    payload = "\x00".join(
        [
            lesson.subject_id or "",
            str(lesson.grade or ""),
            lesson.book_series or "",
            lesson.chapter or "",
            lesson.title or "",
            lesson.summary or "",
            lesson.sim_type or "",
            lesson.theory_markdown or "",
        ]
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def _get_norm_fields(lesson: Lesson) -> tuple:
    cache_key = (lesson.id, _lesson_content_hash(lesson))
    with _NORM_LESSON_CACHE_LOCK:
        cached = _NORM_LESSON_CACHE.get(cache_key)
        if cached is not None:
            _NORM_LESSON_CACHE.move_to_end(cache_key)
            return cached

    subject_aliases = {
        "physics": "vat li vat ly ly",
        "math": "toan hoc hinh hoc dai so",
        "chemistry": "hoa hoc hoa vo co huu co",
    }.get(lesson.subject_id, "")
    fields = (
        normalize_vn(lesson.title),
        normalize_vn(lesson.chapter),
        normalize_vn(lesson.summary),
        SIM_SEARCH_META.get(lesson.sim_type, ""),
        normalize_vn(lesson.theory_markdown),
        " ".join([
            subject_aliases,
            f"lop {lesson.grade}",
            normalize_vn(lesson.book_series),
        ]),
    )
    with _NORM_LESSON_CACHE_LOCK:
        _NORM_LESSON_CACHE[cache_key] = fields
        _NORM_LESSON_CACHE.move_to_end(cache_key)
        while len(_NORM_LESSON_CACHE) > _NORM_LESSON_CACHE_MAX_SIZE:
            _NORM_LESSON_CACHE.popitem(last=False)
    return fields


def _theory_matches_phrase(norm_theory: str, norm_q: str, tokens: List[str], patterns: List[re.Pattern]) -> bool:
    if len(tokens) == 1:
        return patterns[0].search(norm_theory) is not None
    if norm_q in norm_theory:
        return True
    # Avoid excessive proximity checks on long queries: fall back to token conjunction when > 8 tokens
    if len(tokens) > 8 or not all(tok.isalnum() for tok in tokens):
        return all(pat.search(norm_theory) is not None for pat in patterns)
    # Linear-time O(n*k) forward scan (zero backtracking): require tokens in order with <= 3 intervening words
    words = _WORD_RE.findall(norm_theory)
    if not words:
        return False
    k = len(tokens)
    max_step = 4  # at most 3 intervening words between consecutive query tokens
    last_pos = [-1] * k
    for idx, word in enumerate(words):
        for j in range(k - 1, 0, -1):
            prev = last_pos[j - 1]
            if prev != -1 and idx - prev <= max_step and word == tokens[j]:
                last_pos[j] = idx
        if word == tokens[0]:
            last_pos[0] = idx
        if last_pos[k - 1] == idx:
            return True
    return False


def _score_lesson_search(lesson: Lesson, norm_q: str, tokens: List[str]) -> Optional[tuple]:
    """Return (score, match_source, snippet) or None when no tokens match."""
    patterns = [_token_pattern(tok) for tok in tokens]
    norm_title, norm_chapter, norm_summary, norm_sim, norm_theory, norm_meta = _get_norm_fields(lesson)
    norm_header = " ".join([norm_title, norm_chapter, norm_summary, norm_sim, norm_meta])

    header_hit = _matches_tokens(norm_header, patterns)
    theory_hit = False if header_hit else _theory_matches_phrase(norm_theory, norm_q, tokens, patterns)
    if not header_hit and not theory_hit:
        return None

    score = 0
    match_source = "theory"
    snippet = ""

    if norm_q in norm_title:
        score += 120
        if norm_title.startswith(norm_q):
            score += 40
        match_source = "title"
    elif _matches_tokens(norm_title, patterns):
        score += 95
        match_source = "title"
    elif _matches_tokens(norm_sim, patterns):
        score += 75
        match_source = "simulation"
        snippet = lesson.summary
    elif _matches_tokens(norm_chapter, patterns):
        score += 60
        match_source = "chapter"
        snippet = lesson.summary
    elif _matches_tokens(norm_summary, patterns):
        score += 45
        match_source = "summary"
        snippet = _extract_snippet(lesson.summary, tokens)
    elif theory_hit:
        score += 25
        match_source = "theory"
        snippet = _extract_snippet(lesson.theory_markdown, tokens)
    else:
        score += 20
        match_source = "chapter"
        snippet = lesson.summary

    if lesson.has_lab:
        score += 6
    if lesson.grade == 11:
        score += 4
    return score, match_source, snippet or lesson.summary[:120]


@router.get("/search", response_model=GlobalSearchResponse)
def global_search(
    request: Request,
    q: str = Query(default="", max_length=120),
    subject: Optional[str] = Query(default=None),
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    only_lab: bool = Query(default=False),
    limit: int = Query(default=20, ge=1, le=60),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "search", max_requests=60, window_seconds=60)
    norm_q = normalize_vn(q)
    tokens = [tok for tok in norm_q.split(" ") if tok][:12]

    query = db.query(Lesson)
    if subject and subject != "all":
        query = query.filter(Lesson.subject_id == subject)
    if grade is not None:
        query = query.filter(Lesson.grade == grade)
    if only_lab:
        query = query.filter(Lesson.has_lab.is_(True))

    all_lessons = query.order_by(Lesson.grade.asc(), Lesson.sort_order.asc()).all()
    completed_ids = _get_completed_lesson_ids(db, user, client_session_id)
    quiz_counts = dict(
        db.query(QuizQuestion.lesson_id, func.count(QuizQuestion.id))
        .group_by(QuizQuestion.lesson_id)
        .all()
    )

    scored: List[tuple] = []
    if not tokens:
        for l in all_lessons:
            base_score = (10 if l.has_lab else 0) + (5 if l.grade == 11 else 0)
            scored.append((base_score, l, "title", l.summary[:120]))
    else:
        for l in all_lessons:
            hit = _score_lesson_search(l, norm_q, tokens)
            if hit:
                s, src, snip = hit
                scored.append((s, l, src, snip))

    scored.sort(key=lambda item: (-item[0], item[1].grade, item[1].sort_order))
    total = len(scored)
    sliced = scored[:limit]

    results = [
        SearchHitItem(
            id=l.id,
            subject_id=l.subject_id,
            grade=l.grade,
            book_series=l.book_series,
            chapter=l.chapter,
            title=l.title,
            summary=l.summary,
            has_lab=l.has_lab,
            sim_type=l.sim_type,
            is_completed=(l.id in completed_ids),
            quiz_count=quiz_counts.get(l.id, 0),
            match_source=src,
            snippet=snip,
            score=score,
        )
        for score, l, src, snip in sliced
    ]
    return GlobalSearchResponse(query=q.strip(), total=total, results=results)


@router.get("/lessons", response_model=List[LessonListItem])
def list_lessons(
    response: Response,
    subject: Optional[str] = Query(default=None),
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    book: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None, max_length=120),
    limit: int = Query(default=200, ge=1, le=500),
    offset: int = Query(default=0, ge=0, le=100_000),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    query = db.query(Lesson)
    if subject:
        query = query.filter(Lesson.subject_id == subject)
    if grade is not None:
        query = query.filter(Lesson.grade == grade)
    if book and book != "ALL":
        query = query.filter((Lesson.book_series == book) | (Lesson.book_series == "ALL"))

    ordered_q = query.order_by(
        Lesson.grade.asc(),
        Lesson.sort_order.asc(),
        Lesson.created_at.asc(),
    )

    if q and q.strip():
        norm_q = normalize_vn(q)
        tokens = [tok for tok in norm_q.split(" ") if tok][:12]
        if tokens:
            candidates = ordered_q.all()
            matched = [lesson for lesson in candidates if _score_lesson_search(lesson, norm_q, tokens) is not None]
            total = len(matched)
            lessons = matched[offset : offset + limit]
        else:
            total = query.count()
            lessons = ordered_q.offset(offset).limit(limit).all()
    else:
        total = query.count()
        lessons = ordered_q.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    if not lessons:
        return []

    page_ids = [lesson.id for lesson in lessons]
    completed_ids = _get_completed_lesson_ids(db, user, client_session_id)
    quiz_counts = dict(
        db.query(QuizQuestion.lesson_id, func.count(QuizQuestion.id))
        .filter(QuizQuestion.lesson_id.in_(page_ids))
        .group_by(QuizQuestion.lesson_id)
        .all()
    )
    resource_counts = dict(
        _apply_resource_visibility(
            db.query(LessonResource.lesson_id, func.count(LessonResource.id)).filter(
                LessonResource.lesson_id.in_(page_ids)
            ),
            user,
            client_session_id,
        )
        .group_by(LessonResource.lesson_id)
        .all()
    )
    best_scores = {
        lid: round(float(max_sc), 4)
        for lid, max_sc in _apply_quiz_attempt_owner_filter(
            db.query(QuizAttempt.lesson_id, func.max(QuizAttempt.score)).filter(
                QuizAttempt.lesson_id.in_(page_ids)
            ),
            user,
            client_session_id,
        )
        .group_by(QuizAttempt.lesson_id)
        .all()
        if max_sc is not None
    }

    out: List[LessonListItem] = []
    for lesson in lessons:
        out.append(
            LessonListItem(
                id=lesson.id,
                subject_id=lesson.subject_id,
                grade=lesson.grade,
                book_series=lesson.book_series,
                chapter=lesson.chapter,
                title=lesson.title,
                summary=lesson.summary,
                has_lab=lesson.has_lab,
                sim_type=lesson.sim_type,
                is_completed=(lesson.id in completed_ids),
                resource_count=int(resource_counts.get(lesson.id, 0)),
                best_score=best_scores.get(lesson.id),
                quiz_count=int(quiz_counts.get(lesson.id, 0)),
            )
        )
    return out


@router.post("/lessons", response_model=LessonListItem, status_code=201)
def create_lesson(
    payload: LessonCreateIn,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    subject = db.query(Subject).filter(Subject.id == payload.subject_id).first()
    if not subject:
        raise HTTPException(status_code=404, detail="Môn học không tồn tại")

    sim_type = (payload.sim_type or "none").strip() or "none"
    lesson_id = f"{payload.subject_id}-{payload.grade}-{uuid.uuid4().hex[:8]}"
    has_lab = sim_type != "none"
    lesson = Lesson(
        id=lesson_id,
        subject_id=payload.subject_id,
        grade=payload.grade,
        book_series=payload.book_series,
        chapter=payload.chapter.strip(),
        title=payload.title.strip(),
        summary=(payload.summary or f"Bài học mới thuộc {payload.chapter}").strip(),
        has_lab=has_lab,
        sim_type=sim_type,
        sim_config={},
        theory_markdown=payload.theory_markdown or f"## {payload.title}\n\nNội dung đang được giáo viên cập nhật.",
        sort_order=99,
        is_completed=False,
    )
    db.add(lesson)
    db.commit()
    db.refresh(lesson)
    return LessonListItem(
        id=lesson.id,
        subject_id=lesson.subject_id,
        grade=lesson.grade,
        book_series=lesson.book_series,
        chapter=lesson.chapter,
        title=lesson.title,
        summary=lesson.summary,
        has_lab=lesson.has_lab,
        sim_type=lesson.sim_type,
        is_completed=lesson.is_completed,
        resource_count=0,
        best_score=None,
        quiz_count=0,
    )


def _quiz_question_to_out(q: QuizQuestion) -> QuizQuestionOut:
    q_type = (
        q.question_type
        if q.question_type in ("multiple_choice", "true_false", "short_answer")
        else "multiple_choice"
    )
    raw_correct = q.correct_answer_json if isinstance(q.correct_answer_json, dict) else None
    if q_type == "true_false":
        vals = (raw_correct or {}).get("values") or (raw_correct or {}).get("tf") or []
        correct_ans: Optional[Dict[str, Any]] = {"values": [bool(v) for v in vals]}
        correct_idx: Optional[int] = None
    elif q_type == "short_answer":
        correct_ans = raw_correct or {"accepted": [], "numeric_value": 0.0, "tolerance": 0.01}
        correct_idx = None
    else:
        idx = q.correct_index if q.correct_index is not None else (raw_correct or {}).get("index", 0)
        correct_idx = int(idx)
        correct_ans = raw_correct or {"index": correct_idx}

    return QuizQuestionOut(
        id=q.id,
        question_type=q_type,
        prompt_markdown=q.prompt_markdown,
        options=q.options,
        correct_index=correct_idx,
        correct_answer=correct_ans,
        explanation_markdown=q.explanation_markdown,
    )


@router.get("/lessons/{lesson_id}", response_model=LessonDetailOut)
def get_lesson_detail(
    lesson_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    lesson = (
        db.query(Lesson)
        .options(
            joinedload(Lesson.exercises),
            joinedload(Lesson.quiz_questions),
        )
        .filter(Lesson.id == lesson_id)
        .first()
    )
    if not lesson:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài học")

    completed_ids = _get_completed_lesson_ids(db, user, client_session_id)
    visible_resources = (
        _apply_resource_visibility(
            db.query(LessonResource).filter(LessonResource.lesson_id == lesson_id),
            user,
            client_session_id,
        )
        .order_by(LessonResource.created_at.desc())
        .all()
    )
    visible_attempts = (
        _apply_quiz_attempt_owner_filter(
            db.query(QuizAttempt).filter(QuizAttempt.lesson_id == lesson_id),
            user,
            client_session_id,
        )
        .order_by(QuizAttempt.submitted_at.desc())
        .limit(10)
        .all()
    )
    visible_sims = (
        _apply_simulation_visibility(
            db.query(SavedSimulation).filter(SavedSimulation.lesson_id == lesson_id),
            user,
            client_session_id,
        )
        .order_by(SavedSimulation.created_at.desc())
        .all()
    )

    return LessonDetailOut(
        id=lesson.id,
        subject_id=lesson.subject_id,
        grade=lesson.grade,
        book_series=lesson.book_series,
        chapter=lesson.chapter,
        title=lesson.title,
        summary=lesson.summary,
        has_lab=lesson.has_lab,
        sim_type=lesson.sim_type,
        sim_config=lesson.sim_config or {},
        theory_markdown=lesson.theory_markdown,
        is_completed=(lesson.id in completed_ids),
        exercises=[
            SgkExerciseOut(
                id=e.id,
                source_label=e.source_label,
                prompt_markdown=e.prompt_markdown,
                hint_markdown=e.hint_markdown,
                solution_markdown=e.solution_markdown,
                lab_params=e.lab_params,
            )
            for e in lesson.exercises
        ],
        quiz_questions=[_quiz_question_to_out(q) for q in lesson.quiz_questions],
        resources=[
            LessonResourceOut(
                id=r.id,
                lesson_id=r.lesson_id,
                resource_type=r.resource_type,
                title=r.title,
                content=r.content,
                file_url=r.file_url,
                file_name=r.file_name,
                is_system=bool(getattr(r, "is_system", False)),
                created_at=r.created_at,
            )
            for r in visible_resources
        ],
        quiz_attempts=[
            QuizAttemptOut(
                id=a.id,
                score=round(float(a.score), 4),
                total=round(float(a.total), 4),
                submitted_at=a.submitted_at,
            )
            for a in visible_attempts
        ],
        saved_simulations=[
            SavedSimulationOut(
                id=s.id,
                lesson_id=s.lesson_id,
                sim_type=s.sim_type,
                title=s.title,
                author_role=s.author_role,
                description=s.description,
                params_json=s.params_json or {},
                is_system=bool(getattr(s, "is_system", False)),
                created_at=s.created_at,
            )
            for s in visible_sims
        ],
    )


@router.post("/lessons/{lesson_id}/resources", response_model=LessonResourceOut, status_code=201)
async def add_lesson_resource(
    request: Request,
    lesson_id: str,
    resource_type: str = Form(...),
    title: str = Form(...),
    content: str = Form(""),
    file: Optional[UploadFile] = File(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài học")

    if resource_type not in ("link", "note", "file"):
        raise HTTPException(status_code=400, detail="resource_type phải là link, note hoặc file")

    has_file = file is not None and bool(file.filename)
    if (resource_type == "file" or has_file) and user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Vui lòng đăng nhập để tải lên tệp đính kèm.",
        )
    if user is None and not client_session_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cần đăng nhập hoặc cung cấp X-Client-Session hợp lệ để lưu tài nguyên.",
        )

    cleaned_title = title.strip()
    if not cleaned_title or len(cleaned_title) > 255:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Tiêu đề tài nguyên phải từ 1 đến 255 ký tự.",
        )
    cleaned_content = content.strip()
    if len(cleaned_content) > 20_000:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Nội dung tài nguyên vượt quá giới hạn 20.000 ký tự.",
        )
    if resource_type == "link" and cleaned_content:
        cleaned_content = validate_safe_http_url(cleaned_content, https_only=False) or ""

    file_url: Optional[str] = None
    file_name: Optional[str] = None

    if has_file and file is not None:
        enforce_rate_limit(
            request,
            "lesson_upload",
            max_requests=15,
            window_seconds=60,
            subject_key=user.id if user is not None else None,
        )
        data = await file.read(MAX_UPLOAD_BYTES + 1)
        stored = save_uploaded_bytes(
            data,
            filename=file.filename or "upload",
            mime_type=None,
            subdir="lessons",
        )
        file_url = stored.file_url
        file_name = stored.file_name
        if not cleaned_content:
            cleaned_content = f"Tệp đính kèm: {stored.file_name}"

    resource = LessonResource(
        id=f"res-{uuid.uuid4().hex[:10]}",
        lesson_id=lesson_id,
        user_id=user.id if user is not None else None,
        client_session_id=None if user is not None else client_session_id,
        is_system=False,
        resource_type=resource_type,
        title=cleaned_title,
        content=cleaned_content,
        file_url=file_url,
        file_name=file_name,
    )
    db.add(resource)
    db.commit()
    db.refresh(resource)
    return LessonResourceOut(
        id=resource.id,
        lesson_id=resource.lesson_id,
        resource_type=resource.resource_type,
        title=resource.title,
        content=resource.content,
        file_url=resource.file_url,
        file_name=resource.file_name,
        is_system=False,
        created_at=resource.created_at,
    )


@router.delete("/resources/{res_id}")
def delete_resource(
    res_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    resource = db.query(LessonResource).filter(LessonResource.id == res_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài nguyên")

    is_admin = user is not None and user.role == "admin"
    if resource.is_system and not is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Không thể xóa tài liệu hệ thống mặc định",
        )
    if resource.user_id is not None:
        if user is None or (user.id != resource.user_id and not is_admin):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa tài nguyên này",
            )
    elif resource.client_session_id is not None:
        if client_session_id != resource.client_session_id and not is_admin:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa tài nguyên này",
            )
    else:
        # Fail closed on orphan rows (only admin may delete)
        if not is_admin:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa tài nguyên này",
            )

    file_url = resource.file_url
    db.delete(resource)
    db.commit()

    if file_url:
        other_refs = (
            db.query(LessonResource)
            .filter(LessonResource.file_url == file_url)
            .count()
        )
        if other_refs == 0:
            delete_stored_file(file_url)

    return {"ok": True, "deleted_id": res_id}


@router.post("/lessons/{lesson_id}/progress", response_model=LessonProgressOut)
def record_lesson_progress(
    lesson_id: str,
    payload: Optional[LessonProgressIn] = Body(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài học")

    now = utc_now()
    if user is None and client_session_id is None:
        return LessonProgressOut(
            lesson_id=lesson_id,
            is_completed=False,
            last_studied_at=now,
            completed_at=None,
        )

    req_completed = bool(payload.is_completed) if payload is not None else False
    progress = _upsert_lesson_progress(
        db,
        lesson_id=lesson_id,
        user=user,
        client_session_id=client_session_id,
        mark_completed=req_completed,
        now=now,
    )
    db.commit()
    db.refresh(progress)
    return LessonProgressOut(
        lesson_id=progress.lesson_id,
        is_completed=bool(progress.is_completed),
        last_studied_at=progress.last_studied_at,
        completed_at=progress.completed_at,
    )


def _grade_quiz_question(q: QuizQuestion, raw_ans: Any) -> QuizBreakdownItem:
    q_type = (
        q.question_type
        if q.question_type in ("multiple_choice", "true_false", "short_answer")
        else "multiple_choice"
    )
    raw_correct = q.correct_answer_json if isinstance(q.correct_answer_json, dict) else {}

    if q_type == "true_false":
        correct_values = raw_correct.get("values") or raw_correct.get("tf") or []
        student_tf = (
            raw_ans.get("tf")
            if isinstance(raw_ans, dict)
            else (raw_ans if isinstance(raw_ans, list) else None)
        )
        matches = 0
        if isinstance(student_tf, list) and len(correct_values) >= 4:
            matches = sum(
                1
                for i in range(4)
                if i < len(student_tf)
                and student_tf[i] is not None
                and bool(student_tf[i]) is bool(correct_values[i])
            )
        earned = round(1.0 * TRUE_FALSE_MULTIPLIER.get(matches, 0.0), 4)
        is_correct = matches == 4 and len(correct_values) >= 4
        return QuizBreakdownItem(
            question_id=q.id,
            selected_index=None,
            correct_index=None,
            is_correct=is_correct,
            explanation_markdown=q.explanation_markdown,
            question_type="true_false",
            student_answer={"tf": student_tf} if isinstance(student_tf, list) else raw_ans,
            correct_answer={"values": [bool(v) for v in correct_values[:4]]},
            earned_points=earned,
            max_points=1.0,
        )

    if q_type == "short_answer":
        text_val = (
            raw_ans.get("text")
            if isinstance(raw_ans, dict)
            else (raw_ans if isinstance(raw_ans, str) else None)
        )
        norm_raw = _normalize_short_answer(text_val)
        is_correct = False
        if norm_raw:
            accepted_list = [
                _normalize_short_answer(a)
                for a in (raw_correct.get("accepted") or [])
                if _normalize_short_answer(a)
            ]
            if norm_raw in accepted_list:
                is_correct = True
            else:
                numeric_target = raw_correct.get("numeric_value")
                if numeric_target is not None:
                    try:
                        val = float(norm_raw)
                    except ValueError:
                        val = None
                    if val is not None and math.isfinite(val):
                        tol = float(raw_correct.get("tolerance", 0.01))
                        if abs(val - float(numeric_target)) <= tol:
                            is_correct = True
        earned = 1.0 if is_correct else 0.0
        return QuizBreakdownItem(
            question_id=q.id,
            selected_index=None,
            correct_index=None,
            is_correct=is_correct,
            explanation_markdown=q.explanation_markdown,
            question_type="short_answer",
            student_answer={"text": text_val} if text_val is not None else raw_ans,
            correct_answer=raw_correct or {"accepted": [], "numeric_value": 0.0, "tolerance": 0.01},
            earned_points=earned,
            max_points=1.0,
        )

    # Default: multiple_choice (supports both legacy int and {"choice": int})
    if isinstance(raw_ans, int) and not isinstance(raw_ans, bool):
        sel: Optional[int] = raw_ans
        student_ans_out: Any = {"choice": raw_ans}
    elif isinstance(raw_ans, dict):
        choice = raw_ans.get("choice")
        sel = choice if isinstance(choice, int) and not isinstance(choice, bool) else None
        student_ans_out = raw_ans
    else:
        sel = None
        student_ans_out = None

    correct_idx = (
        int(q.correct_index)
        if q.correct_index is not None
        else int(raw_correct.get("index", 0))
    )
    is_correct = sel is not None and sel == correct_idx
    earned = 1.0 if is_correct else 0.0
    return QuizBreakdownItem(
        question_id=q.id,
        selected_index=sel,
        correct_index=correct_idx,
        is_correct=is_correct,
        explanation_markdown=q.explanation_markdown,
        question_type="multiple_choice",
        student_answer=student_ans_out,
        correct_answer=raw_correct or {"index": correct_idx},
        earned_points=earned,
        max_points=1.0,
    )


@router.post("/lessons/{lesson_id}/quiz-submit", response_model=QuizSubmitOut)
def submit_quiz(
    lesson_id: str,
    payload: QuizSubmitIn,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài học")

    questions = (
        db.query(QuizQuestion)
        .filter(QuizQuestion.lesson_id == lesson_id)
        .order_by(QuizQuestion.sort_order.asc())
        .all()
    )
    if not questions:
        raise HTTPException(status_code=400, detail="Bài học chưa có câu hỏi trắc nghiệm")

    if len(json.dumps(payload.answers, ensure_ascii=False).encode("utf-8")) > 64 * 1024:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail="Dữ liệu câu trả lời vượt quá giới hạn 64 KB.",
        )

    raw_score = 0.0
    breakdown: List[QuizBreakdownItem] = []
    filtered_answers: Dict[str, Any] = {}

    for q in questions:
        q_ans = payload.answers.get(q.id)
        if q.id in payload.answers:
            filtered_answers[q.id] = q_ans
        item = _grade_quiz_question(q, q_ans)
        raw_score += item.earned_points
        breakdown.append(item)

    score = round(raw_score, 4)
    total = float(len(questions))
    pct = round((score / total) * 100) if total > 0 else 0
    now = utc_now()

    completed = pct >= 50 or math.isclose(score, total, abs_tol=1e-4)
    if user is not None or client_session_id is not None:
        attempt_id = f"att-{uuid.uuid4().hex[:10]}"
        attempt = QuizAttempt(
            id=attempt_id,
            lesson_id=lesson_id,
            user_id=user.id if user is not None else None,
            client_session_id=None if user is not None else client_session_id,
            score=score,
            total=total,
            answers_json=filtered_answers,
            submitted_at=now,
        )
        db.add(attempt)
        progress = _upsert_lesson_progress(
            db,
            lesson_id=lesson_id,
            user=user,
            client_session_id=client_session_id,
            mark_completed=completed,
            now=now,
        )
        result_completed = bool(progress.is_completed)
        db.commit()
    else:
        # Do not persist orphan QuizAttempt rows without an owner or X-Client-Session
        attempt_id = f"ephem-{uuid.uuid4().hex[:10]}"
        result_completed = completed

    return QuizSubmitOut(
        attempt_id=attempt_id,
        score=score,
        total=total,
        percentage=pct,
        is_completed=result_completed,
        breakdown=breakdown,
    )

