import uuid
from typing import Dict, List, Literal, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload, selectinload

from ..database import get_db
from ..models import (
    AuditLog,
    CommunityComment,
    CommunityResource,
    Exam,
    ExamAttempt,
    Lesson,
    Subject,
    User,
)
from ..schemas import (
    AdminBanIn,
    AdminCommentItemOut,
    AdminCommentPatchIn,
    AdminCommunityResourceItemOut,
    AdminCommunityResourceUpdateIn,
    AdminExamItemOut,
    AdminExamUpdateIn,
    AdminLessonItemOut,
    AdminLessonUpdateIn,
    AdminStatsOut,
    AdminUserCreateIn,
    AdminUserOut,
    AdminUserUpdateIn,
    LessonCreateIn,
)
from ..security import is_valid_email
from ..services.auth_service import (
    is_super_admin_email,
    require_admin,
    revoke_all_user_sessions,
)
from ..services.storage_service import delete_stored_file
from ..utils.text import normalize_vn
from ..utils.time import utc_now

router = APIRouter(prefix="/api/admin", tags=["admin"])


def _write_audit_log(
    db: Session,
    *,
    actor: User,
    action: str,
    target_type: str,
    target_id: Optional[str],
    summary: str,
) -> None:
    db.add(
        AuditLog(
            id=f"aud-{uuid.uuid4().hex[:16]}",
            actor_user_id=actor.id,
            action=action,
            target_type=target_type,
            target_id=target_id,
            summary=summary[:1000],
            created_at=utc_now(),
        )
    )


def _delete_file_if_unreferenced(db: Session, file_url: Optional[str]) -> None:
    if not file_url:
        return
    ref_comm = (
        db.query(CommunityResource)
        .filter(CommunityResource.attachment_url == file_url)
        .count()
    )
    ref_exam = (
        db.query(Exam)
        .filter(Exam.source_file_url == file_url)
        .count()
    )
    if ref_comm == 0 and ref_exam == 0:
        delete_stored_file(file_url)


def _admin_user_to_out(
    u: User,
    *,
    exam_attempts_count: int = 0,
    community_resources_count: int = 0,
) -> AdminUserOut:
    role: Literal["student", "teacher", "admin"] = (
        u.role if u.role in ("student", "teacher", "admin") else "student"
    )
    provider: Literal["google", "dev"] = (
        u.auth_provider if u.auth_provider in ("google", "dev") else "google"
    )
    return AdminUserOut(
        id=u.id,
        email=u.email,
        full_name=u.full_name,
        avatar_url=u.avatar_url,
        role=role,
        grade=u.grade,
        school=u.school,
        province=u.province,
        bio=getattr(u, "bio", None),
        auth_provider=provider,
        is_active=bool(u.is_active),
        is_super_admin=is_super_admin_email(u.email),
        banned_at=getattr(u, "banned_at", None),
        ban_reason=getattr(u, "ban_reason", None),
        onboarding_completed=bool(getattr(u, "onboarding_completed", False)),
        created_at=u.created_at,
        last_login_at=u.last_login_at,
        exam_attempts_count=exam_attempts_count,
        community_resources_count=community_resources_count,
    )


def _admin_lesson_to_out(lesson: Lesson) -> AdminLessonItemOut:
    return AdminLessonItemOut(
        id=lesson.id,
        subject_id=lesson.subject_id,
        grade=lesson.grade,
        book_series=lesson.book_series,
        chapter=lesson.chapter,
        title=lesson.title,
        summary=lesson.summary or "",
        has_lab=bool(lesson.has_lab),
        sim_type=lesson.sim_type or "none",
        theory_markdown=lesson.theory_markdown or "",
        sort_order=int(lesson.sort_order or 0),
        created_at=lesson.created_at,
    )


def _admin_exam_to_out(exam: Exam, attempt_count: int = 0) -> AdminExamItemOut:
    return AdminExamItemOut(
        id=exam.id,
        slug=exam.slug,
        title=exam.title,
        description=exam.description or "",
        subject_id=exam.subject_id,
        grade=exam.grade,
        exam_type=exam.exam_type,
        duration_minutes=exam.duration_minutes,
        total_points=float(exam.total_points or 10.0),
        is_published=bool(exam.is_published),
        source_type=exam.source_type or "official",
        question_count=len(exam.questions or []),
        attempt_count=attempt_count,
        created_at=exam.created_at,
    )


def _admin_resource_to_out(res: CommunityResource) -> AdminCommunityResourceItemOut:
    return AdminCommunityResourceItemOut(
        id=res.id,
        slug=res.slug,
        title=res.title,
        description=res.description or "",
        resource_kind=res.resource_kind,
        subject_id=res.subject_id,
        grade=res.grade,
        book_series=res.book_series or "ALL",
        chapter=res.chapter or "",
        difficulty=res.difficulty or "medium",
        author_id=res.author_id,
        author_name=res.author_name or "",
        author_role=res.author_role or "student",
        avg_rating=round(float(res.avg_rating or 0.0), 2),
        rating_count=int(res.rating_count or 0),
        saves_count=int(res.saves_count or 0),
        is_published=bool(res.is_published),
        created_at=res.created_at,
    )


# ---------------------------------------------------------------------------
# 1. Dashboard Overview Stats
# ---------------------------------------------------------------------------
@router.get("/stats", response_model=AdminStatsOut)
def get_admin_stats(
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    total_users = db.query(func.count(User.id)).scalar() or 0
    active_users = db.query(func.count(User.id)).filter(User.is_active.is_(True)).scalar() or 0
    banned_users = db.query(func.count(User.id)).filter(User.is_active.is_(False)).scalar() or 0
    admin_users = db.query(func.count(User.id)).filter(User.role == "admin").scalar() or 0
    teacher_users = db.query(func.count(User.id)).filter(User.role == "teacher").scalar() or 0
    student_users = db.query(func.count(User.id)).filter(User.role == "student").scalar() or 0
    total_lessons = db.query(func.count(Lesson.id)).scalar() or 0
    total_exams = db.query(func.count(Exam.id)).scalar() or 0
    total_community_resources = db.query(func.count(CommunityResource.id)).scalar() or 0
    total_comments = db.query(func.count(CommunityComment.id)).scalar() or 0
    total_exam_attempts = db.query(func.count(ExamAttempt.id)).scalar() or 0

    return AdminStatsOut(
        total_users=int(total_users),
        active_users=int(active_users),
        banned_users=int(banned_users),
        admin_users=int(admin_users),
        teacher_users=int(teacher_users),
        student_users=int(student_users),
        total_lessons=int(total_lessons),
        total_exams=int(total_exams),
        total_community_resources=int(total_community_resources),
        total_comments=int(total_comments),
        total_exam_attempts=int(total_exam_attempts),
    )


# ---------------------------------------------------------------------------
# 2. User Management (List, Create, Update, Ban, Unban, Delete)
# ---------------------------------------------------------------------------
@router.get("/users", response_model=List[AdminUserOut])
def admin_list_users(
    response: Response,
    q: Optional[str] = Query(default=None, max_length=120),
    role: Optional[str] = Query(default=None),
    status_filter: Literal["all", "active", "banned"] = Query(default="all", alias="status"),
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0, le=100_000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    query = db.query(User)
    if role in ("student", "teacher", "admin"):
        query = query.filter(User.role == role)
    if status_filter == "active":
        query = query.filter(User.is_active.is_(True))
    elif status_filter == "banned":
        query = query.filter(User.is_active.is_(False))

    ordered_q = query.order_by(User.created_at.desc())
    if q and q.strip():
        norm_q = normalize_vn(q)
        matched = [
            u
            for u in ordered_q.all()
            if norm_q in normalize_vn(f"{u.full_name} {u.email} {u.school or ''} {u.province or ''}")
        ]
        total = len(matched)
        users = matched[offset : offset + limit]
    else:
        total = query.count()
        users = ordered_q.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    if not users:
        return []

    page_ids = [u.id for u in users]
    attempt_counts: Dict[str, int] = {
        uid: int(cnt)
        for uid, cnt in db.query(ExamAttempt.user_id, func.count(ExamAttempt.id))
        .filter(ExamAttempt.user_id.in_(page_ids))
        .group_by(ExamAttempt.user_id)
        .all()
    }
    resource_counts: Dict[str, int] = {
        uid: int(cnt)
        for uid, cnt in db.query(CommunityResource.author_id, func.count(CommunityResource.id))
        .filter(CommunityResource.author_id.in_(page_ids))
        .group_by(CommunityResource.author_id)
        .all()
    }

    return [
        _admin_user_to_out(
            u,
            exam_attempts_count=attempt_counts.get(u.id, 0),
            community_resources_count=resource_counts.get(u.id, 0),
        )
        for u in users
    ]


@router.post("/users", response_model=AdminUserOut, status_code=status.HTTP_201_CREATED)
def admin_create_user(
    payload: AdminUserCreateIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    norm_email = payload.email.strip().lower()
    if not is_valid_email(norm_email):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Địa chỉ email không hợp lệ",
        )
    if is_super_admin_email(norm_email) and not is_super_admin_email(admin_user.email):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Không thể tạo tài khoản trùng email Super Admin.",
        )
    existing = db.query(User).filter(func.lower(User.email) == norm_email).first()
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email này đã tồn tại trong hệ thống",
        )

    now = utc_now()
    assigned_role = payload.role
    user = User(
        id=f"usr-{uuid.uuid4().hex[:12]}",
        email=norm_email,
        full_name=payload.full_name.strip(),
        role=assigned_role,
        grade=payload.grade,
        school=payload.school.strip() if payload.school else None,
        province=payload.province.strip() if payload.province else None,
        bio=payload.bio.strip() if payload.bio else None,
        auth_provider="google",
        is_active=True,
        onboarding_completed=True,
        token_version=0,
        created_at=now,
        last_login_at=now,
    )
    db.add(user)
    _write_audit_log(
        db,
        actor=admin_user,
        action="user.create",
        target_type="user",
        target_id=user.id,
        summary=f"Created user {user.email} with role={user.role}",
    )
    db.commit()
    db.refresh(user)
    return _admin_user_to_out(user)


@router.patch("/users/{user_id}", response_model=AdminUserOut)
def admin_update_user(
    user_id: str,
    payload: AdminUserUpdateIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    target = db.query(User).filter(User.id == user_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản")

    target_is_super = is_super_admin_email(target.email)
    fields = payload.model_fields_set
    must_revoke = False

    if "email" in fields and payload.email is not None:
        new_email = payload.email.strip().lower()
        if not is_valid_email(new_email):
            raise HTTPException(status_code=422, detail="Email không hợp lệ")
        if target_is_super and new_email != target.email.lower():
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không thể đổi email của tài khoản Super Admin gốc",
            )
        if not target_is_super and is_super_admin_email(new_email):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không thể đổi email người dùng thành địa chỉ thuộc danh sách ADMIN_EMAILS.",
            )
        dup = (
            db.query(User)
            .filter(func.lower(User.email) == new_email, User.id != target.id)
            .first()
        )
        if dup:
            raise HTTPException(status_code=409, detail="Email đã thuộc về tài khoản khác")
        target.email = new_email

    if "full_name" in fields and payload.full_name is not None:
        cleaned = payload.full_name.strip()
        if not cleaned:
            raise HTTPException(status_code=422, detail="Họ tên không được để trống")
        target.full_name = cleaned

    if "role" in fields and payload.role is not None:
        if target_is_super and payload.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không thể hạ quyền của Super Admin gốc",
            )
        if target.id == admin_user.id and payload.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Không thể tự hạ quyền Admin của chính mình",
            )
        role_rank = {"student": 0, "teacher": 1, "admin": 2}
        if role_rank.get(payload.role, 0) < role_rank.get(target.role, 0):
            must_revoke = True
        target.role = payload.role

    if "grade" in fields:
        target.grade = payload.grade
    if "school" in fields:
        target.school = payload.school.strip() if payload.school else None
    if "province" in fields:
        target.province = payload.province.strip() if payload.province else None
    if "bio" in fields:
        target.bio = payload.bio.strip() if payload.bio else None

    if "is_active" in fields and payload.is_active is not None:
        if not payload.is_active:
            if target_is_super:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Không thể khóa (ban) tài khoản Super Admin gốc",
                )
            if target.id == admin_user.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Không thể tự khóa tài khoản của chính mình",
                )
            target.is_active = False
            if target.banned_at is None:
                target.banned_at = utc_now()
            must_revoke = True
        else:
            target.is_active = True
            target.banned_at = None
            target.ban_reason = None

    if "ban_reason" in fields and not target.is_active:
        target.ban_reason = payload.ban_reason.strip() if payload.ban_reason else None

    if must_revoke:
        revoke_all_user_sessions(db, target, bump_token_version=True, commit=False)

    _write_audit_log(
        db,
        actor=admin_user,
        action="user.update",
        target_type="user",
        target_id=target.id,
        summary=f"Updated user {target.id} fields={sorted(fields)} role={target.role} active={target.is_active}",
    )
    db.commit()
    db.refresh(target)
    return _admin_user_to_out(target)


@router.post("/users/{user_id}/ban", response_model=AdminUserOut)
def admin_ban_user(
    user_id: str,
    payload: Optional[AdminBanIn] = None,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    target = db.query(User).filter(User.id == user_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản")
    if is_super_admin_email(target.email):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Không thể ban tài khoản Super Admin gốc",
        )
    if target.id == admin_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không thể tự ban tài khoản của chính mình",
        )

    target.is_active = False
    target.banned_at = utc_now()
    reason = payload.reason.strip() if (payload and payload.reason) else ""
    target.ban_reason = reason or "Vi phạm quy định nền tảng Sagedawn"
    revoke_all_user_sessions(db, target, bump_token_version=True, commit=False)
    _write_audit_log(
        db,
        actor=admin_user,
        action="user.ban",
        target_type="user",
        target_id=target.id,
        summary=f"Banned user {target.id}: {target.ban_reason}",
    )
    db.commit()
    db.refresh(target)
    return _admin_user_to_out(target)


@router.post("/users/{user_id}/unban", response_model=AdminUserOut)
def admin_unban_user(
    user_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    target = db.query(User).filter(User.id == user_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản")
    target.is_active = True
    target.banned_at = None
    target.ban_reason = None
    _write_audit_log(
        db,
        actor=admin_user,
        action="user.unban",
        target_type="user",
        target_id=target.id,
        summary=f"Unbanned user {target.id}",
    )
    db.commit()
    db.refresh(target)
    return _admin_user_to_out(target)


@router.delete("/users/{user_id}")
def admin_delete_user(
    user_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    target = db.query(User).filter(User.id == user_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản")
    if is_super_admin_email(target.email):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Không thể xóa tài khoản Super Admin gốc",
        )
    if target.id == admin_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không thể tự xóa tài khoản của chính mình",
        )

    _write_audit_log(
        db,
        actor=admin_user,
        action="user.delete",
        target_type="user",
        target_id=user_id,
        summary=f"Deleted user {target.email}",
    )
    db.delete(target)
    db.commit()
    return {"ok": True, "deleted_id": user_id}


# ---------------------------------------------------------------------------
# 3. Lesson Management (List, Create, Update, Delete)
# ---------------------------------------------------------------------------
@router.get("/lessons", response_model=List[AdminLessonItemOut])
def admin_list_lessons(
    response: Response,
    subject: Optional[str] = Query(default=None),
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    q: Optional[str] = Query(default=None, max_length=120),
    limit: int = Query(default=200, ge=1, le=500),
    offset: int = Query(default=0, ge=0, le=100_000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    query = db.query(Lesson)
    if subject and subject != "all":
        query = query.filter(Lesson.subject_id == subject)
    if grade is not None:
        query = query.filter(Lesson.grade == grade)

    ordered_q = query.order_by(Lesson.subject_id.asc(), Lesson.grade.asc(), Lesson.sort_order.asc())
    if q and q.strip():
        norm_q = normalize_vn(q)
        matched = [
            ls
            for ls in ordered_q.all()
            if norm_q in normalize_vn(f"{ls.title} {ls.chapter} {ls.summary or ''} {ls.id}")
        ]
        total = len(matched)
        lessons = matched[offset : offset + limit]
    else:
        total = query.count()
        lessons = ordered_q.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    return [_admin_lesson_to_out(ls) for ls in lessons]


@router.post("/lessons", response_model=AdminLessonItemOut, status_code=status.HTTP_201_CREATED)
def admin_create_lesson(
    payload: LessonCreateIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    subject = db.query(Subject).filter(Subject.id == payload.subject_id).first()
    if not subject:
        raise HTTPException(status_code=404, detail="Môn học không tồn tại")

    sim_type = (payload.sim_type or "none").strip() or "none"
    lesson = Lesson(
        id=f"{payload.subject_id}-{payload.grade}-{uuid.uuid4().hex[:8]}",
        subject_id=payload.subject_id,
        grade=payload.grade,
        book_series=payload.book_series,
        chapter=payload.chapter.strip(),
        title=payload.title.strip(),
        summary=payload.summary.strip(),
        has_lab=(sim_type != "none"),
        sim_type=sim_type,
        sim_config={},
        theory_markdown=payload.theory_markdown or "",
        sort_order=999,
        is_completed=False,
    )
    db.add(lesson)
    _write_audit_log(
        db,
        actor=admin_user,
        action="lesson.create",
        target_type="lesson",
        target_id=lesson.id,
        summary=f"Created lesson {lesson.title}",
    )
    db.commit()
    db.refresh(lesson)
    return _admin_lesson_to_out(lesson)


@router.patch("/lessons/{lesson_id}", response_model=AdminLessonItemOut)
def admin_update_lesson(
    lesson_id: str,
    payload: AdminLessonUpdateIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài học")

    fields = payload.model_fields_set
    if "subject_id" in fields and payload.subject_id is not None:
        lesson.subject_id = payload.subject_id
    if "grade" in fields and payload.grade is not None:
        lesson.grade = payload.grade
    if "book_series" in fields and payload.book_series is not None:
        lesson.book_series = payload.book_series
    if "chapter" in fields and payload.chapter is not None:
        lesson.chapter = payload.chapter.strip()
    if "title" in fields and payload.title is not None:
        lesson.title = payload.title.strip()
    if "summary" in fields and payload.summary is not None:
        lesson.summary = payload.summary.strip()
    if "sim_type" in fields and payload.sim_type is not None:
        sim_type = payload.sim_type.strip() or "none"
        lesson.sim_type = sim_type
        lesson.has_lab = sim_type != "none"
    if "has_lab" in fields and payload.has_lab is not None:
        lesson.has_lab = bool(payload.has_lab)
    if "theory_markdown" in fields and payload.theory_markdown is not None:
        lesson.theory_markdown = payload.theory_markdown
    if "sort_order" in fields and payload.sort_order is not None:
        lesson.sort_order = int(payload.sort_order)

    _write_audit_log(
        db,
        actor=admin_user,
        action="lesson.update",
        target_type="lesson",
        target_id=lesson.id,
        summary=f"Updated lesson {lesson.id} fields={sorted(fields)}",
    )
    db.commit()
    db.refresh(lesson)
    return _admin_lesson_to_out(lesson)


@router.delete("/lessons/{lesson_id}")
def admin_delete_lesson(
    lesson_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài học")
    _write_audit_log(
        db,
        actor=admin_user,
        action="lesson.delete",
        target_type="lesson",
        target_id=lesson_id,
        summary=f"Deleted lesson {lesson.title}",
    )
    db.delete(lesson)
    db.commit()
    return {"ok": True, "deleted_id": lesson_id}


# ---------------------------------------------------------------------------
# 4. Exam Management (List, Update, Delete)
# ---------------------------------------------------------------------------
@router.get("/exams", response_model=List[AdminExamItemOut])
def admin_list_exams(
    response: Response,
    subject: Optional[str] = Query(default=None),
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    q: Optional[str] = Query(default=None, max_length=120),
    limit: int = Query(default=100, ge=1, le=200),
    offset: int = Query(default=0, ge=0, le=100_000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    base_query = db.query(Exam)
    if subject and subject != "all":
        base_query = base_query.filter(Exam.subject_id == subject)
    if grade is not None:
        base_query = base_query.filter(Exam.grade == grade)

    ordered_query = base_query.options(selectinload(Exam.questions)).order_by(Exam.created_at.desc())
    if q and q.strip():
        norm_q = normalize_vn(q)
        matched = [
            ex
            for ex in ordered_query.all()
            if norm_q in normalize_vn(f"{ex.title} {ex.description or ''} {ex.slug}")
        ]
        total = len(matched)
        exams = matched[offset : offset + limit]
    else:
        total = base_query.count()
        exams = ordered_query.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    if not exams:
        return []

    page_ids = [ex.id for ex in exams]
    attempt_counts: Dict[str, int] = {
        eid: int(cnt)
        for eid, cnt in db.query(ExamAttempt.exam_id, func.count(ExamAttempt.id))
        .filter(ExamAttempt.exam_id.in_(page_ids))
        .group_by(ExamAttempt.exam_id)
        .all()
    }
    return [_admin_exam_to_out(ex, attempt_count=attempt_counts.get(ex.id, 0)) for ex in exams]


@router.patch("/exams/{exam_id}", response_model=AdminExamItemOut)
def admin_update_exam(
    exam_id: str,
    payload: AdminExamUpdateIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    exam = (
        db.query(Exam)
        .options(joinedload(Exam.questions))
        .filter(Exam.id == exam_id)
        .first()
    )
    if not exam:
        raise HTTPException(status_code=404, detail="Không tìm thấy đề thi")

    fields = payload.model_fields_set
    if "title" in fields and payload.title is not None:
        exam.title = payload.title.strip()
    if "description" in fields and payload.description is not None:
        exam.description = payload.description.strip()
    if "subject_id" in fields and payload.subject_id is not None:
        exam.subject_id = payload.subject_id
    if "grade" in fields and payload.grade is not None:
        exam.grade = payload.grade
    if "exam_type" in fields and payload.exam_type is not None:
        exam.exam_type = payload.exam_type
    if "duration_minutes" in fields and payload.duration_minutes is not None:
        exam.duration_minutes = payload.duration_minutes
    if "is_published" in fields and payload.is_published is not None:
        exam.is_published = bool(payload.is_published)

    _write_audit_log(
        db,
        actor=admin_user,
        action="exam.update",
        target_type="exam",
        target_id=exam.id,
        summary=f"Updated exam {exam.id} fields={sorted(fields)}",
    )
    db.commit()
    db.refresh(exam)
    cnt = db.query(func.count(ExamAttempt.id)).filter(ExamAttempt.exam_id == exam.id).scalar() or 0
    return _admin_exam_to_out(exam, attempt_count=int(cnt))


@router.delete("/exams/{exam_id}")
def admin_delete_exam(
    exam_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Không tìm thấy đề thi")
    source_url = exam.source_file_url
    exam_title = exam.title
    _write_audit_log(
        db,
        actor=admin_user,
        action="exam.delete",
        target_type="exam",
        target_id=exam_id,
        summary=f"Deleted exam {exam_title}",
    )
    db.query(Exam).filter(Exam.remixed_from_exam_id == exam_id).update(
        {"remixed_from_exam_id": None}, synchronize_session=False
    )
    db.delete(exam)
    db.commit()
    _delete_file_if_unreferenced(db, source_url)
    return {"ok": True, "deleted_id": exam_id}


# ---------------------------------------------------------------------------
# 5. Community Resources & Comments Moderation
# ---------------------------------------------------------------------------
@router.get("/community/resources", response_model=List[AdminCommunityResourceItemOut])
def admin_list_community_resources(
    response: Response,
    q: Optional[str] = Query(default=None, max_length=120),
    subject: Optional[str] = Query(default=None),
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0, le=100_000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    query = db.query(CommunityResource)
    if subject and subject != "all":
        query = query.filter(CommunityResource.subject_id == subject)
    ordered_q = query.order_by(CommunityResource.created_at.desc())
    if q and q.strip():
        norm_q = normalize_vn(q)
        matched = [
            it
            for it in ordered_q.all()
            if norm_q in normalize_vn(f"{it.title} {it.description or ''} {it.author_name or ''}")
        ]
        total = len(matched)
        items = matched[offset : offset + limit]
    else:
        total = query.count()
        items = ordered_q.offset(offset).limit(limit).all()

    response.headers["X-Total-Count"] = str(total)
    return [_admin_resource_to_out(it) for it in items]


@router.patch("/community/resources/{resource_id}", response_model=AdminCommunityResourceItemOut)
def admin_update_community_resource(
    resource_id: str,
    payload: AdminCommunityResourceUpdateIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    res = db.query(CommunityResource).filter(CommunityResource.id == resource_id).first()
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu cộng đồng")

    fields = payload.model_fields_set
    if "title" in fields and payload.title is not None:
        res.title = payload.title.strip()
    if "description" in fields and payload.description is not None:
        res.description = payload.description.strip()
    if "subject_id" in fields and payload.subject_id is not None:
        res.subject_id = payload.subject_id
    if "grade" in fields and payload.grade is not None:
        res.grade = payload.grade
    if "difficulty" in fields and payload.difficulty is not None:
        res.difficulty = payload.difficulty
    if "is_published" in fields and payload.is_published is not None:
        res.is_published = bool(payload.is_published)

    _write_audit_log(
        db,
        actor=admin_user,
        action="community_resource.update",
        target_type="community_resource",
        target_id=res.id,
        summary=f"Updated resource {res.id} fields={sorted(fields)}",
    )
    db.commit()
    db.refresh(res)
    return _admin_resource_to_out(res)


@router.delete("/community/resources/{resource_id}")
def admin_delete_community_resource(
    resource_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    res = db.query(CommunityResource).filter(CommunityResource.id == resource_id).first()
    if not res:
        raise HTTPException(status_code=404, detail="Không tìm thấy học liệu cộng đồng")
    attachment_url = res.attachment_url
    res_title = res.title
    db.query(CommunityResource).filter(CommunityResource.remixed_from_id == resource_id).update(
        {"remixed_from_id": None}, synchronize_session=False
    )
    _write_audit_log(
        db,
        actor=admin_user,
        action="community_resource.delete",
        target_type="community_resource",
        target_id=resource_id,
        summary=f"Deleted community resource {res_title}",
    )
    db.delete(res)
    db.commit()
    _delete_file_if_unreferenced(db, attachment_url)
    return {"ok": True, "deleted_id": resource_id}


@router.get("/community/comments", response_model=List[AdminCommentItemOut])
def admin_list_comments(
    response: Response,
    kind: Optional[str] = Query(default=None),
    status_filter: Optional[str] = Query(default=None, alias="status"),
    limit: int = Query(default=200, ge=1, le=500),
    offset: int = Query(default=0, ge=0, le=100_000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    base_query = db.query(CommunityComment)
    if kind in ("comment", "issue_report"):
        base_query = base_query.filter(CommunityComment.kind == kind)
    if status_filter in ("open", "resolved"):
        base_query = base_query.filter(CommunityComment.status == status_filter)
    total = base_query.count()
    response.headers["X-Total-Count"] = str(total)
    comments = (
        base_query.options(joinedload(CommunityComment.resource))
        .order_by(CommunityComment.created_at.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    return [
        AdminCommentItemOut(
            id=c.id,
            resource_id=c.resource_id,
            resource_title=c.resource.title if c.resource is not None else "(Đã xóa)",
            user_id=c.user_id,
            author_name=c.author_name,
            author_role=c.author_role,
            kind="issue_report" if c.kind == "issue_report" else "comment",
            body_markdown=c.body_markdown,
            status="resolved" if c.status == "resolved" else "open",
            created_at=c.created_at,
        )
        for c in comments
    ]


@router.patch("/community/comments/{comment_id}", response_model=AdminCommentItemOut)
def admin_update_comment(
    comment_id: str,
    payload: AdminCommentPatchIn,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    comment = (
        db.query(CommunityComment)
        .options(joinedload(CommunityComment.resource))
        .filter(CommunityComment.id == comment_id)
        .first()
    )
    if not comment:
        raise HTTPException(status_code=404, detail="Không tìm thấy bình luận")
    comment.status = payload.status
    _write_audit_log(
        db,
        actor=admin_user,
        action="community_comment.update",
        target_type="community_comment",
        target_id=comment.id,
        summary=f"Set comment {comment.id} status={payload.status}",
    )
    db.commit()
    db.refresh(comment)
    return AdminCommentItemOut(
        id=comment.id,
        resource_id=comment.resource_id,
        resource_title=comment.resource.title if comment.resource is not None else "(Đã xóa)",
        user_id=comment.user_id,
        author_name=comment.author_name,
        author_role=comment.author_role,
        kind="issue_report" if comment.kind == "issue_report" else "comment",
        body_markdown=comment.body_markdown,
        status="resolved" if comment.status == "resolved" else "open",
        created_at=comment.created_at,
    )


@router.delete("/community/comments/{comment_id}")
def admin_delete_comment(
    comment_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    comment = db.query(CommunityComment).filter(CommunityComment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Không tìm thấy bình luận")
    _write_audit_log(
        db,
        actor=admin_user,
        action="community_comment.delete",
        target_type="community_comment",
        target_id=comment_id,
        summary=f"Deleted comment {comment_id}",
    )
    db.delete(comment)
    db.commit()
    return {"ok": True, "deleted_id": comment_id}
