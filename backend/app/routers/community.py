import re
import uuid
from typing import Dict, List, Literal, Optional, Set, Tuple
from urllib.parse import urlparse

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Request, Response, UploadFile, status
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import (
    CommunityCollection,
    CommunityComment,
    CommunityRating,
    CommunityResource,
    Exam,
    ExamAttempt,
    ExamQuestion,
    SavedSimulation,
    User,
)
from ..schemas import (
    CommunityCommentIn,
    CommunityCommentOut,
    CommunityCommentPatchIn,
    CommunityExamDraft,
    CommunityListResponse,
    CommunityPublishIn,
    CommunityQuestionDraft,
    CommunityRateIn,
    CommunityRemixOut,
    CommunityResourceDetailOut,
    CommunityResourceSummaryOut,
    CommunitySaveOut,
    ExamExtractOut,
    StoredFileOut,
)
from ..security import enforce_rate_limit, validate_safe_attachment_url
from ..services.auth_service import (
    get_client_session_id,
    get_current_user,
    get_optional_user,
)
from ..services.exam_extractor import extract_exam_draft
from ..services.storage_service import (
    EXT_MIME_FALLBACK,
    MAX_UPLOAD_BYTES,
    delete_stored_file,
    save_uploaded_bytes,
)
from ..utils.text import normalize_vn
from ..utils.time import utc_now
from .exams import _exam_to_detail

router = APIRouter(prefix="/api", tags=["community"])
_ALLOWED_ATTACHMENT_MIMES = frozenset(EXT_MIME_FALLBACK.values())


def _resolve_safe_attachment_mime(
    safe_url: Optional[str],
    raw_mime: Optional[str],
) -> Optional[str]:
    """Derive attachment MIME from extension allowlist (local) or safe allowlist (external)."""
    if not safe_url:
        return None
    parsed_path = urlparse(safe_url).path.lower()
    dot_idx = parsed_path.rfind(".")
    ext = parsed_path[dot_idx:] if dot_idx != -1 else ""
    if safe_url.startswith("/uploads/"):
        return EXT_MIME_FALLBACK.get(ext, "application/octet-stream")
    if ext in EXT_MIME_FALLBACK:
        return EXT_MIME_FALLBACK[ext]
    cleaned = (raw_mime or "").split(";", 1)[0].strip().lower()
    return cleaned if cleaned in _ALLOWED_ATTACHMENT_MIMES else None


def _slugify(text: str) -> str:
    norm = normalize_vn(text)
    slug = re.sub(r"[^a-z0-9]+", "-", norm).strip("-")
    return (slug[:120] or "hoc-lieu").strip("-")


def _comment_to_out(c: CommunityComment) -> CommunityCommentOut:
    kind: Literal["comment", "issue_report"] = (
        "issue_report" if c.kind == "issue_report" else "comment"
    )
    c_status: Literal["open", "resolved"] = (
        "resolved" if c.status == "resolved" else "open"
    )
    return CommunityCommentOut(
        id=c.id,
        resource_id=c.resource_id,
        user_id=c.user_id,
        author_name=c.author_name,
        author_role=c.author_role,
        kind=kind,
        question_ref=c.question_ref,
        body_markdown=c.body_markdown,
        status=c_status,
        created_at=c.created_at,
    )


def _get_saved_and_rating_maps(
    db: Session,
    resource_ids: List[str],
    user: Optional[User],
    client_session_id: Optional[str],
) -> Tuple[Set[str], Dict[str, int]]:
    if not resource_ids:
        return set(), {}

    saved_ids: Set[str] = set()
    if user is not None:
        saved_ids = {
            row[0]
            for row in db.query(CommunityCollection.resource_id)
            .filter(
                CommunityCollection.user_id == user.id,
                CommunityCollection.resource_id.in_(resource_ids),
            )
            .all()
        }
    elif client_session_id:
        saved_ids = {
            row[0]
            for row in db.query(CommunityCollection.resource_id)
            .filter(
                CommunityCollection.user_id.is_(None),
                CommunityCollection.client_session_id == client_session_id,
                CommunityCollection.resource_id.in_(resource_ids),
            )
            .all()
        }

    rating_map: Dict[str, int] = {}
    if user is not None:
        rating_map = {
            row[0]: int(row[1])
            for row in db.query(CommunityRating.resource_id, CommunityRating.stars)
            .filter(
                CommunityRating.user_id == user.id,
                CommunityRating.resource_id.in_(resource_ids),
            )
            .all()
        }

    return saved_ids, rating_map


def _resource_to_summary(
    res: CommunityResource,
    *,
    is_saved: bool = False,
    user_rating: Optional[int] = None,
) -> CommunityResourceSummaryOut:
    kind: Literal["exam", "question_set", "document", "lab_preset"] = (
        res.resource_kind
        if res.resource_kind in ("exam", "question_set", "document", "lab_preset")
        else "document"
    )
    linked_exam_slug = (
        res.linked_exam.slug
        if res.linked_exam is not None and res.linked_exam.is_published
        else None
    )
    return CommunityResourceSummaryOut(
        id=res.id,
        slug=res.slug,
        title=res.title,
        description=res.description,
        resource_kind=kind,
        subject_id=res.subject_id,
        grade=res.grade,
        book_series=res.book_series,
        chapter=res.chapter,
        difficulty=res.difficulty,
        tags=list(res.tags_json or []),
        author_id=res.author_id,
        author_name=res.author_name,
        author_role=res.author_role,
        linked_exam_id=res.linked_exam_id,
        linked_exam_slug=linked_exam_slug,
        linked_simulation_id=res.linked_simulation_id,
        attachment_url=res.attachment_url,
        attachment_name=res.attachment_name,
        attachment_mime=res.attachment_mime,
        remixed_from_id=res.remixed_from_id,
        avg_rating=round(float(res.avg_rating or 0.0), 2),
        rating_count=int(res.rating_count or 0),
        saves_count=int(res.saves_count or 0),
        remix_count=int(res.remix_count or 0),
        is_saved=is_saved,
        user_rating=user_rating,
        created_at=res.created_at,
        updated_at=res.updated_at,
    )


def _resource_to_detail(
    db: Session,
    res: CommunityResource,
    user: Optional[User],
    client_session_id: Optional[str],
) -> CommunityResourceDetailOut:
    saved_ids, rating_map = _get_saved_and_rating_maps(
        db, [res.id], user, client_session_id
    )
    summary = _resource_to_summary(
        res,
        is_saved=(res.id in saved_ids),
        user_rating=rating_map.get(res.id),
    )
    exam_preview = (
        _exam_to_detail(res.linked_exam)
        if res.linked_exam is not None and res.linked_exam.is_published
        else None
    )
    comments = sorted(
        res.comments or [],
        key=lambda c: c.created_at,
        reverse=True,
    )
    return CommunityResourceDetailOut(
        **summary.model_dump(),
        content_markdown=res.content_markdown or "",
        exam_preview=exam_preview,
        linked_simulation_sim_type=(
            res.linked_simulation.sim_type
            if res.linked_simulation is not None
            else None
        ),
        linked_simulation_params=(
            (res.linked_simulation.params_json or {})
            if res.linked_simulation is not None
            else None
        ),
        comments=[_comment_to_out(c) for c in comments],
    )


def _find_resource(db: Session, resource_id_or_slug: str) -> Optional[CommunityResource]:
    return (
        db.query(CommunityResource)
        .options(
            joinedload(CommunityResource.linked_exam).joinedload(Exam.questions),
            joinedload(CommunityResource.linked_simulation),
            joinedload(CommunityResource.comments),
        )
        .filter(
            (CommunityResource.id == resource_id_or_slug)
            | (CommunityResource.slug == resource_id_or_slug)
        )
        .first()
    )


def _assert_visible(res: CommunityResource, user: Optional[User]) -> None:
    if res.is_published:
        return
    if user is not None and (user.id == res.author_id or user.role == "admin"):
        return
    raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")


# ---------------------------------------------------------------------------
# Static routes MUST come before /{resource_id}
# ---------------------------------------------------------------------------
@router.get("/community/resources", response_model=CommunityListResponse)
def list_community_resources(
    response: Response,
    kind: Optional[str] = Query(default=None),
    subject: Optional[str] = Query(default=None),
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    book: Optional[str] = Query(default=None),
    min_rating: Optional[float] = Query(default=None, ge=0.0, le=5.0),
    sort: Literal["newest", "top_rated", "most_saved", "most_remixed"] = Query(
        default="newest"
    ),
    q: Optional[str] = Query(default=None, max_length=120),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0, le=100_000),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    base_query = db.query(CommunityResource).filter(CommunityResource.is_published.is_(True))
    if kind and kind != "all":
        base_query = base_query.filter(CommunityResource.resource_kind == kind)
    if subject and subject != "all":
        base_query = base_query.filter(CommunityResource.subject_id == subject)
    if grade is not None:
        base_query = base_query.filter(CommunityResource.grade == grade)
    if book and book.upper() != "ALL":
        base_query = base_query.filter(
            (CommunityResource.book_series == book)
            | (CommunityResource.book_series == "ALL")
        )
    if min_rating is not None and min_rating > 0:
        base_query = base_query.filter(CommunityResource.avg_rating >= min_rating)

    ordered_query = base_query.options(joinedload(CommunityResource.linked_exam))
    if sort == "top_rated":
        ordered_query = ordered_query.order_by(
            CommunityResource.avg_rating.desc(),
            CommunityResource.rating_count.desc(),
            CommunityResource.created_at.desc(),
        )
    elif sort == "most_saved":
        ordered_query = ordered_query.order_by(
            CommunityResource.saves_count.desc(),
            CommunityResource.created_at.desc(),
        )
    elif sort == "most_remixed":
        ordered_query = ordered_query.order_by(
            CommunityResource.remix_count.desc(),
            CommunityResource.created_at.desc(),
        )
    else:
        ordered_query = ordered_query.order_by(CommunityResource.created_at.desc())

    # Accent-insensitive Vietnamese multi-token search runs over pre-filtered SQL rows;
    # otherwise paginate and count directly in SQL.
    if q and q.strip():
        norm_q = normalize_vn(q)
        tokens = [tok for tok in norm_q.split(" ") if tok][:12]
        if tokens:
            candidates = ordered_query.all()
            filtered: List[CommunityResource] = []
            for r in candidates:
                tags_str = " ".join(str(t) for t in (r.tags_json or []))
                haystack = normalize_vn(
                    f"{r.title} {r.description} {r.chapter} {r.author_name} "
                    f"{tags_str} {r.subject_id} lop {r.grade} {r.book_series}"
                )
                if all(tok in haystack for tok in tokens):
                    filtered.append(r)
            total = len(filtered)
            sliced = filtered[offset : offset + limit]
        else:
            total = base_query.count()
            sliced = ordered_query.offset(offset).limit(limit).all()
    else:
        total = base_query.count()
        sliced = ordered_query.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    saved_ids, rating_map = _get_saved_and_rating_maps(
        db, [r.id for r in sliced], user, client_session_id
    )
    items = [
        _resource_to_summary(
            r,
            is_saved=(r.id in saved_ids),
            user_rating=rating_map.get(r.id),
        )
        for r in sliced
    ]
    return CommunityListResponse(total=total, items=items)


@router.get("/community/collections", response_model=List[CommunityResourceSummaryOut])
def list_my_collections(
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    if user is None and not client_session_id:
        return []

    query = (
        db.query(CommunityCollection)
        .join(CommunityResource, CommunityCollection.resource_id == CommunityResource.id)
        .options(
            joinedload(CommunityCollection.resource).joinedload(
                CommunityResource.linked_exam
            )
        )
        .filter(CommunityResource.is_published.is_(True))
    )
    if user is not None:
        query = query.filter(CommunityCollection.user_id == user.id)
    else:
        query = query.filter(
            CommunityCollection.user_id.is_(None),
            CommunityCollection.client_session_id == client_session_id,
        )

    cols = query.order_by(CommunityCollection.created_at.desc()).all()
    resources = [c.resource for c in cols if c.resource is not None]
    _, rating_map = _get_saved_and_rating_maps(
        db, [r.id for r in resources], user, client_session_id
    )
    return [
        _resource_to_summary(
            r,
            is_saved=True,
            user_rating=rating_map.get(r.id),
        )
        for r in resources
    ]


@router.post("/community/upload", response_model=StoredFileOut, status_code=201)
async def upload_community_file(
    request: Request,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
):
    enforce_rate_limit(request, "community_upload", max_requests=15, window_seconds=60, subject_key=current_user.id)
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    return save_uploaded_bytes(
        data,
        filename=file.filename or "upload",
        mime_type=None,
        subdir="community",
    )


@router.post("/ai/extract-exam", response_model=ExamExtractOut)
async def ai_extract_exam(
    request: Request,
    file: Optional[UploadFile] = File(default=None),
    raw_text: Optional[str] = Form(default=None),
    subject_id: Literal["math", "physics", "chemistry"] = Form(default="math"),
    grade: int = Form(default=12),
    title: Optional[str] = Form(default=None),
    current_user: User = Depends(get_current_user),
):
    enforce_rate_limit(request, "ai_extract_exam", max_requests=5, window_seconds=60, subject_key=current_user.id)
    if grade not in (10, 11, 12):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Khối lớp phải là 10, 11 hoặc 12.",
        )
    if raw_text and len(raw_text) > 100_000:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail="Nội dung văn bản đề thi quá dài (tối đa 100.000 ký tự).",
        )
    if title and len(title) > 255:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Tiêu đề đề thi tối đa 255 ký tự.",
        )

    file_bytes: Optional[bytes] = None
    filename: Optional[str] = None
    mime_type: Optional[str] = None
    source_file_url: Optional[str] = None

    if file is not None and file.filename:
        file_bytes = await file.read(MAX_UPLOAD_BYTES + 1)
        stored = save_uploaded_bytes(
            file_bytes,
            filename=file.filename,
            mime_type=None,
            subdir="community",
        )
        filename = stored.file_name
        mime_type = stored.mime_type
        source_file_url = stored.file_url

    return extract_exam_draft(
        file_bytes=file_bytes,
        filename=filename,
        mime_type=mime_type,
        raw_text=raw_text,
        subject_id=subject_id,
        grade=grade,
        title=title,
        source_file_url=source_file_url,
    )


@router.post(
    "/community/resources",
    response_model=CommunityResourceDetailOut,
    status_code=201,
)
def publish_community_resource(
    payload: CommunityPublishIn,
    current_user: User = Depends(get_current_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    safe_attachment_url = validate_safe_attachment_url(payload.attachment_url)

    src_res: Optional[CommunityResource] = None
    if payload.remixed_from_id:
        src_res = (
            db.query(CommunityResource)
            .filter(CommunityResource.id == payload.remixed_from_id)
            .first()
        )
        if not src_res:
            raise HTTPException(
                status_code=404, detail="Không tìm thấy học liệu gốc để remix"
            )
        _assert_visible(src_res, current_user)
        src_res.remix_count = int(src_res.remix_count or 0) + 1

    valid_sim_id: Optional[str] = None
    if payload.linked_simulation_id:
        sim = (
            db.query(SavedSimulation)
            .filter(SavedSimulation.id == payload.linked_simulation_id)
            .first()
        )
        if not sim:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy cấu hình mô phỏng liên kết",
            )
        if not sim.is_system and sim.user_id != current_user.id and current_user.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền liên kết cấu hình mô phỏng của người dùng khác",
            )
        valid_sim_id = sim.id

    valid_remixed_exam_id: Optional[str] = None
    if payload.remixed_from_exam_id:
        rem_ex = (
            db.query(Exam).filter(Exam.id == payload.remixed_from_exam_id).first()
        )
        if rem_ex is not None and (
            rem_ex.is_published
            or rem_ex.author_id == current_user.id
            or current_user.role == "admin"
        ):
            valid_remixed_exam_id = rem_ex.id

    created_exam_id: Optional[str] = None
    if (
        payload.resource_kind in ("exam", "question_set")
        and payload.exam_draft is not None
    ):
        draft = payload.exam_draft
        exam_id = f"exam-comm-{uuid.uuid4().hex[:10]}"
        exam_slug = f"{_slugify(draft.title or payload.title)}-{uuid.uuid4().hex[:6]}"
        questions_draft = draft.questions or []
        total_pts = (
            round(sum(float(q.points) for q in questions_draft), 2)
            if questions_draft
            else 10.0
        )

        exam_obj = Exam(
            id=exam_id,
            slug=exam_slug,
            title=(draft.title or payload.title).strip(),
            description=(draft.description or payload.description or "").strip(),
            subject_id=draft.subject_id,
            grade=draft.grade,
            exam_type=draft.exam_type,
            duration_minutes=draft.duration_minutes,
            total_points=total_pts,
            is_published=True,
            author_id=current_user.id,
            source_type="community",
            book_series=payload.book_series,
            remixed_from_exam_id=valid_remixed_exam_id,
            source_file_url=safe_attachment_url,
            source_file_name=payload.attachment_name,
        )
        db.add(exam_obj)
        db.flush()

        for idx, q in enumerate(questions_draft, start=1):
            db.add(
                ExamQuestion(
                    id=f"{exam_id}-q{idx:03d}",
                    exam_id=exam_id,
                    sort_order=q.sort_order if q.sort_order > 0 else idx,
                    question_type=q.question_type,
                    part_number=q.part_number,
                    chapter=(q.chapter or payload.chapter or "Chuyên đề tổng hợp").strip(),
                    difficulty=q.difficulty,
                    prompt_markdown=q.prompt_markdown,
                    options_json=q.options,
                    correct_answer_json=q.correct_answer,
                    points=float(q.points),
                    explanation_markdown=q.explanation_markdown or "",
                    lab_lesson_id=q.lab_lesson_id,
                    lab_sim_type=q.lab_sim_type,
                    lab_preset_json=q.lab_preset_json,
                )
            )
        created_exam_id = exam_id

    now = utc_now()
    res_id = f"cres-{uuid.uuid4().hex[:10]}"
    res_slug = f"{_slugify(payload.title)}-{uuid.uuid4().hex[:6]}"
    res = CommunityResource(
        id=res_id,
        slug=res_slug,
        title=payload.title.strip(),
        description=payload.description.strip(),
        resource_kind=payload.resource_kind,
        subject_id=payload.subject_id,
        grade=payload.grade,
        book_series=payload.book_series,
        chapter=payload.chapter.strip(),
        difficulty=payload.difficulty,
        tags_json=[t.strip()[:64] for t in payload.tags if t and t.strip()],
        author_id=current_user.id,
        author_name=current_user.full_name,
        author_role=current_user.role,
        linked_exam_id=created_exam_id,
        linked_simulation_id=valid_sim_id,
        content_markdown=payload.content_markdown or "",
        attachment_url=safe_attachment_url,
        attachment_name=payload.attachment_name,
        attachment_mime=_resolve_safe_attachment_mime(
            safe_attachment_url, payload.attachment_mime
        ),
        remixed_from_id=src_res.id if src_res is not None else None,
        avg_rating=0.0,
        rating_count=0,
        saves_count=0,
        remix_count=0,
        is_published=True,
        created_at=now,
        updated_at=now,
    )
    db.add(res)
    db.commit()

    loaded = _find_resource(db, res_id)
    assert loaded is not None
    return _resource_to_detail(db, loaded, current_user, client_session_id)


# ---------------------------------------------------------------------------
# Comment management routes (static prefix before /{resource_id})
# ---------------------------------------------------------------------------
@router.patch("/community/comments/{comment_id}", response_model=CommunityCommentOut)
def update_community_comment_status(
    comment_id: str,
    payload: CommunityCommentPatchIn,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    comment = (
        db.query(CommunityComment)
        .filter(CommunityComment.id == comment_id)
        .first()
    )
    if not comment:
        raise HTTPException(status_code=404, detail="Không tìm thấy bình luận")

    parent_res = (
        db.query(CommunityResource)
        .filter(CommunityResource.id == comment.resource_id)
        .first()
    )
    is_resource_author = (
        parent_res is not None and parent_res.author_id == current_user.id
    )
    if not is_resource_author and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chỉ tác giả học liệu hoặc quản trị viên mới có quyền cập nhật trạng thái báo lỗi",
        )

    comment.status = payload.status
    db.commit()
    db.refresh(comment)
    return _comment_to_out(comment)


@router.delete("/community/comments/{comment_id}")
def delete_community_comment(
    comment_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    comment = (
        db.query(CommunityComment)
        .filter(CommunityComment.id == comment_id)
        .first()
    )
    if not comment:
        raise HTTPException(status_code=404, detail="Không tìm thấy bình luận")

    parent_res = (
        db.query(CommunityResource)
        .filter(CommunityResource.id == comment.resource_id)
        .first()
    )
    is_comment_author = comment.user_id == current_user.id
    is_resource_author = (
        parent_res is not None and parent_res.author_id == current_user.id
    )
    if not is_comment_author and not is_resource_author and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Không có quyền xóa bình luận này",
        )

    db.delete(comment)
    db.commit()
    return {"ok": True, "deleted_id": comment_id}


# ---------------------------------------------------------------------------
# Dynamic /{resource_id} routes
# ---------------------------------------------------------------------------
@router.get(
    "/community/resources/{resource_id}",
    response_model=CommunityResourceDetailOut,
)
def get_community_resource_detail(
    resource_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    res = _find_resource(db, resource_id)
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")
    _assert_visible(res, user)
    return _resource_to_detail(db, res, user, client_session_id)


@router.post(
    "/community/resources/{resource_id}/rate",
    response_model=CommunityResourceDetailOut,
)
def rate_community_resource(
    resource_id: str,
    payload: CommunityRateIn,
    current_user: User = Depends(get_current_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    res = _find_resource(db, resource_id)
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")
    _assert_visible(res, current_user)

    now = utc_now()
    existing = (
        db.query(CommunityRating)
        .filter(
            CommunityRating.resource_id == res.id,
            CommunityRating.user_id == current_user.id,
        )
        .first()
    )
    if existing is not None:
        existing.stars = payload.stars
        existing.review_text = payload.review_text.strip()
        existing.updated_at = now
    else:
        db.add(
            CommunityRating(
                id=f"crat-{uuid.uuid4().hex[:10]}",
                resource_id=res.id,
                user_id=current_user.id,
                stars=payload.stars,
                review_text=payload.review_text.strip(),
                created_at=now,
                updated_at=now,
            )
        )
    db.flush()

    avg_val, cnt_val = (
        db.query(func.avg(CommunityRating.stars), func.count(CommunityRating.id))
        .filter(CommunityRating.resource_id == res.id)
        .one()
    )
    res.avg_rating = round(float(avg_val or 0.0), 2)
    res.rating_count = int(cnt_val or 0)
    res.updated_at = now
    db.commit()

    loaded = _find_resource(db, res.id)
    assert loaded is not None
    return _resource_to_detail(db, loaded, current_user, client_session_id)


@router.post(
    "/community/resources/{resource_id}/comments",
    response_model=CommunityCommentOut,
    status_code=201,
)
def post_community_comment(
    request: Request,
    resource_id: str,
    payload: CommunityCommentIn,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "community_comment", max_requests=20, window_seconds=60, subject_key=current_user.id)
    res = _find_resource(db, resource_id)
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")
    _assert_visible(res, current_user)

    cleaned_body = payload.body_markdown.strip()
    if not cleaned_body:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Nội dung bình luận không được để trống",
        )

    comment = CommunityComment(
        id=f"ccmt-{uuid.uuid4().hex[:10]}",
        resource_id=res.id,
        user_id=current_user.id,
        author_name=current_user.full_name,
        author_role=current_user.role,
        kind=payload.kind,
        question_ref=payload.question_ref.strip() if payload.question_ref else None,
        body_markdown=cleaned_body,
        status="open",
        created_at=utc_now(),
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return _comment_to_out(comment)


@router.post(
    "/community/resources/{resource_id}/save",
    response_model=CommunitySaveOut,
)
def toggle_save_community_resource(
    resource_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    if user is None and not client_session_id:
        raise HTTPException(
            status_code=400,
            detail="Cần đăng nhập hoặc cung cấp X-Client-Session để lưu học liệu",
        )

    res = _find_resource(db, resource_id)
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")
    _assert_visible(res, user)

    if user is not None:
        existing = (
            db.query(CommunityCollection)
            .filter(
                CommunityCollection.resource_id == res.id,
                CommunityCollection.user_id == user.id,
            )
            .first()
        )
    else:
        existing = (
            db.query(CommunityCollection)
            .filter(
                CommunityCollection.resource_id == res.id,
                CommunityCollection.user_id.is_(None),
                CommunityCollection.client_session_id == client_session_id,
            )
            .first()
        )

    if existing is not None:
        db.delete(existing)
        db.flush()
        is_saved = False
    else:
        try:
            db.add(
                CommunityCollection(
                    id=f"ccol-{uuid.uuid4().hex[:10]}",
                    resource_id=res.id,
                    user_id=user.id if user is not None else None,
                    client_session_id=None if user is not None else client_session_id,
                    created_at=utc_now(),
                )
            )
            db.flush()
            is_saved = True
        except IntegrityError:
            db.rollback()
            is_saved = True

    res = db.query(CommunityResource).filter(CommunityResource.id == res.id).first()
    assert res is not None
    actual_count = (
        db.query(func.count(CommunityCollection.id))
        .filter(CommunityCollection.resource_id == res.id)
        .scalar()
        or 0
    )
    res.saves_count = int(actual_count)
    db.commit()
    return CommunitySaveOut(is_saved=is_saved, saves_count=int(res.saves_count))


@router.post(
    "/community/resources/{resource_id}/remix",
    response_model=CommunityRemixOut,
)
def remix_community_resource(
    resource_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    res = _find_resource(db, resource_id)
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")
    _assert_visible(res, current_user)

    book_val: Literal["KNTT", "CTST", "CD", "ALL"] = (
        res.book_series
        if res.book_series in ("KNTT", "CTST", "CD", "ALL")
        else "ALL"
    )
    subj_val: Literal["math", "physics", "chemistry"] = (
        res.subject_id
        if res.subject_id in ("math", "physics", "chemistry")
        else "math"
    )
    grade_val: Literal[10, 11, 12] = res.grade if res.grade in (10, 11, 12) else 12

    if res.linked_exam is not None:
        ex = res.linked_exam
        if not ex.is_published and ex.author_id != current_user.id and current_user.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Đề thi gốc chưa được xuất bản nên không thể remix.",
            )
        ex_subj: Literal["math", "physics", "chemistry"] = (
            ex.subject_id
            if ex.subject_id in ("math", "physics", "chemistry")
            else subj_val
        )
        ex_grade: Literal[10, 11, 12] = ex.grade if ex.grade in (10, 11, 12) else grade_val
        ex_type: Literal["15m", "midterm", "final", "thptqg"] = (
            ex.exam_type
            if ex.exam_type in ("15m", "midterm", "final", "thptqg")
            else "thptqg"
        )
        questions_sorted = sorted(ex.questions or [], key=lambda q: q.sort_order)
        draft_questions: List[CommunityQuestionDraft] = []
        for idx, q in enumerate(questions_sorted, start=1):
            q_type: Literal["multiple_choice", "true_false", "short_answer"] = (
                q.question_type
                if q.question_type in ("multiple_choice", "true_false", "short_answer")
                else "multiple_choice"
            )
            part_num: Literal[1, 2, 3] = (
                q.part_number if q.part_number in (1, 2, 3) else (2 if q_type == "true_false" else (3 if q_type == "short_answer" else 1))
            )
            diff_val: Literal["easy", "medium", "hard"] = (
                q.difficulty if q.difficulty in ("easy", "medium", "hard") else "medium"
            )
            draft_questions.append(
                CommunityQuestionDraft(
                    temp_id=f"tmp-{uuid.uuid4().hex[:10]}",
                    sort_order=q.sort_order or idx,
                    question_type=q_type,
                    part_number=part_num,
                    chapter=q.chapter,
                    difficulty=diff_val,
                    prompt_markdown=q.prompt_markdown,
                    options=q.options_json,
                    correct_answer=dict(q.correct_answer_json or {}),
                    points=float(q.points),
                    explanation_markdown=q.explanation_markdown or "",
                    lab_lesson_id=q.lab_lesson_id,
                    lab_sim_type=q.lab_sim_type,
                    lab_preset_json=dict(q.lab_preset_json) if isinstance(q.lab_preset_json, dict) else None,
                )
            )
        draft = CommunityExamDraft(
            title=f"[Remix] {ex.title}"[:255],
            description=ex.description or res.description or "",
            subject_id=ex_subj,
            grade=ex_grade,
            book_series=book_val,
            exam_type=ex_type,
            duration_minutes=max(5, min(240, int(ex.duration_minutes or 50))),
            questions=draft_questions,
        )
    else:
        draft = CommunityExamDraft(
            title=f"[Remix] {res.title}"[:255],
            description=res.description or "",
            subject_id=subj_val,
            grade=grade_val,
            book_series=book_val,
            exam_type="thptqg",
            duration_minutes=90 if subj_val == "math" else 50,
            questions=[],
        )

    # Non-persisted draft only! Persisting happens on POST /api/community/resources.
    return CommunityRemixOut(
        remixed_from_id=res.id,
        remixed_from_exam_id=res.linked_exam_id,
        attachment_url=res.attachment_url,
        attachment_name=res.attachment_name,
        attachment_mime=res.attachment_mime,
        exam_draft=draft,
    )


@router.delete("/community/resources/{resource_id}")
def delete_community_resource(
    resource_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    res = _find_resource(db, resource_id)
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu")

    if current_user.role != "admin" and res.author_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chỉ tác giả hoặc quản trị viên mới có quyền xóa học liệu này",
        )

    res_id = res.id
    linked_exam_id = res.linked_exam_id
    attachment_url = res.attachment_url

    # Ensure no dangling self-references even when SQLite foreign_keys PRAGMA is OFF
    db.query(CommunityResource).filter(
        CommunityResource.remixed_from_id == res_id
    ).update({"remixed_from_id": None}, synchronize_session=False)

    db.delete(res)
    db.flush()

    if linked_exam_id:
        other_res_refs = (
            db.query(CommunityResource)
            .filter(CommunityResource.linked_exam_id == linked_exam_id)
            .count()
        )
        if other_res_refs == 0:
            linked_exam = db.query(Exam).filter(Exam.id == linked_exam_id).first()
            if linked_exam is not None:
                attempt_cnt = (
                    db.query(ExamAttempt)
                    .filter(ExamAttempt.exam_id == linked_exam_id)
                    .count()
                )
                if attempt_cnt == 0:
                    db.query(Exam).filter(
                        Exam.remixed_from_exam_id == linked_exam_id
                    ).update({"remixed_from_exam_id": None}, synchronize_session=False)
                    db.delete(linked_exam)
                else:
                    linked_exam.is_published = False

    db.commit()

    if attachment_url:
        ref_comm = (
            db.query(CommunityResource)
            .filter(CommunityResource.attachment_url == attachment_url)
            .count()
        )
        ref_exam = (
            db.query(Exam)
            .filter(Exam.source_file_url == attachment_url)
            .count()
        )
        if ref_comm == 0 and ref_exam == 0:
            delete_stored_file(attachment_url)

    return {"ok": True, "deleted_id": res_id}
