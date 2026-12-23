import hashlib
import logging
import os
import threading
import time
import uuid
from datetime import datetime
from typing import Any, Dict, Optional

import httpx
import jwt
from fastapi import Depends, Header, HTTPException, status
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token as google_id_token
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import (
    CommunityCollection,
    CommunityResource,
    ExamAttempt,
    LessonResource,
    QuizAttempt,
    SavedSimulation,
    User,
    UserLessonProgress,
)
from ..schemas import AuthTokenResponse, ClaimGuestDataOut, UserOut, UserProfilePatchIn

logger = logging.getLogger("sagedawn.auth")

DEFAULT_JWT_SECRET = "dev-insecure-secret-change-in-production"
_warned_default_secret = False

DEFAULT_SUPER_ADMIN_EMAILS = ("nguyensonmklc12356@gmail.com",)


def get_admin_emails() -> set[str]:
    emails = {e.strip().lower() for e in DEFAULT_SUPER_ADMIN_EMAILS if e.strip()}
    raw = os.getenv("ADMIN_EMAILS", "")
    for item in raw.split(","):
        cleaned = item.strip().lower()
        if cleaned:
            emails.add(cleaned)
    return emails


def is_super_admin_email(email: Optional[str]) -> bool:
    if not email:
        return False
    return email.strip().lower() in get_admin_emails()

_OAUTH_CACHE_LOCK = threading.Lock()
_CONSUMED_OAUTH_NONCES: Dict[str, float] = {}
_CONSUMED_OAUTH_EXCHANGE_JTIS: Dict[str, float] = {}
_OAUTH_CACHE_TTL_SECONDS = 600.0
_OAUTH_CACHE_MAX_ENTRIES = 10000


def get_app_env() -> str:
    raw = os.getenv("APP_ENV")
    if raw is None or not raw.strip():
        raw = os.getenv("ENVIRONMENT", "development")
    return raw.strip().lower() or "development"


def get_jwt_secret() -> str:
    global _warned_default_secret
    secret = os.getenv("JWT_SECRET_KEY", "").strip() or DEFAULT_JWT_SECRET
    if secret == DEFAULT_JWT_SECRET:
        if get_app_env() == "production":
            raise RuntimeError(
                "JWT_SECRET_KEY must be set to a strong non-default secret when APP_ENV=production."
            )
        if not _warned_default_secret:
            logger.warning(
                "Using default dev JWT_SECRET_KEY. Set JWT_SECRET_KEY in environment before deploying to production."
            )
            _warned_default_secret = True
    return secret


def validate_production_security() -> None:
    if get_app_env() == "production":
        get_jwt_secret()
        raw_dev = (os.getenv("DEV_AUTH_ENABLED") or "").strip().lower()
        if raw_dev in ("true", "1", "yes", "on"):
            logger.warning("DEV_AUTH_ENABLED is forced to false in APP_ENV=production")


def get_jwt_algorithm() -> str:
    return os.getenv("JWT_ALGORITHM", "HS256").strip() or "HS256"


def get_access_token_expire_minutes() -> int:
    try:
        return max(1, int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")))
    except ValueError:
        return 30


def get_refresh_token_expire_days() -> int:
    try:
        return max(1, int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7")))
    except ValueError:
        return 7


def get_frontend_url() -> str:
    return (os.getenv("FRONTEND_URL", "http://localhost:5173").strip() or "http://localhost:5173").rstrip("/")


def get_google_client_id() -> str:
    return os.getenv("GOOGLE_CLIENT_ID", "").strip()


def get_google_client_secret() -> str:
    return os.getenv("GOOGLE_CLIENT_SECRET", "").strip()


def get_google_redirect_uri() -> str:
    return (
        os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8000/api/auth/google/callback").strip()
        or "http://localhost:8000/api/auth/google/callback"
    )


def is_google_oauth_enabled() -> bool:
    return bool(get_google_client_id() and get_google_client_secret())


def is_dev_auth_enabled() -> bool:
    if get_app_env() == "production":
        return False
    raw = os.getenv("DEV_AUTH_ENABLED")
    if raw is None or not raw.strip():
        return True
    return raw.strip().lower() in ("true", "1", "yes", "on")


def create_access_token(user: User) -> str:
    now = int(time.time())
    ttl = get_access_token_expire_minutes() * 60
    payload = {
        "sub": user.id,
        "email": user.email,
        "role": user.role,
        "type": "access",
        "iat": now,
        "exp": now + ttl,
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=get_jwt_algorithm())


def create_refresh_token(user: User) -> str:
    now = int(time.time())
    ttl = get_refresh_token_expire_days() * 86400
    payload = {
        "sub": user.id,
        "type": "refresh",
        "iat": now,
        "exp": now + ttl,
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=get_jwt_algorithm())


def create_oauth_state_token() -> str:
    now = int(time.time())
    payload = {
        "type": "oauth_state",
        "nonce": uuid.uuid4().hex,
        "iat": now,
        "exp": now + 300,
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=get_jwt_algorithm())


def create_oauth_exchange_code(user: User) -> str:
    now = int(time.time())
    payload = {
        "sub": user.id,
        "type": "oauth_exchange",
        "jti": uuid.uuid4().hex,
        "iat": now,
        "exp": now + 120,
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=get_jwt_algorithm())


def _consume_replay_key(cache: Dict[str, float], key: str, error_detail: str) -> None:
    now = time.time()
    with _OAUTH_CACHE_LOCK:
        expired = [k for k, exp_ts in cache.items() if exp_ts <= now]
        for k in expired:
            cache.pop(k, None)
        if key in cache:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=error_detail,
            )
        while len(cache) >= _OAUTH_CACHE_MAX_ENTRIES:
            oldest_key = next(iter(cache))
            cache.pop(oldest_key, None)
        cache[key] = now + _OAUTH_CACHE_TTL_SECONDS


def consume_oauth_nonce(nonce: Optional[str]) -> None:
    cleaned = (nonce or "").strip()
    if not cleaned:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="OAuth state thiếu nonce hợp lệ",
        )
    _consume_replay_key(
        _CONSUMED_OAUTH_NONCES,
        cleaned,
        "OAuth state đã được sử dụng hoặc hết hạn",
    )


def consume_oauth_exchange_jti(jti: Optional[str], raw_token: str = "") -> None:
    cleaned = (jti or "").strip()
    if not cleaned and raw_token:
        cleaned = f"tok:{hashlib.sha256(raw_token.encode('utf-8')).hexdigest()}"
    if not cleaned:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Mã trao đổi OAuth thiếu jti hợp lệ",
        )
    _consume_replay_key(
        _CONSUMED_OAUTH_EXCHANGE_JTIS,
        cleaned,
        "Mã trao đổi OAuth đã được sử dụng",
    )


def decode_token(token: str, expected_type: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, get_jwt_secret(), algorithms=[get_jwt_algorithm()])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token đã hết hạn")
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token không hợp lệ")

    if payload.get("type") != expected_type:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Loại token không hợp lệ")
    return payload


def user_to_out(user: User) -> UserOut:
    role = (
        "admin"
        if is_super_admin_email(user.email)
        else (user.role if user.role in ("student", "teacher", "admin") else "student")
    )
    provider = user.auth_provider if user.auth_provider in ("google", "dev") else "google"
    return UserOut(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        avatar_url=user.avatar_url,
        banner_url=getattr(user, "banner_url", None),
        bio=getattr(user, "bio", None),
        role=role,
        grade=user.grade,
        school=user.school,
        province=user.province,
        auth_provider=provider,
        is_active=bool(getattr(user, "is_active", True)),
        banned_at=getattr(user, "banned_at", None),
        ban_reason=getattr(user, "ban_reason", None),
        onboarding_completed=bool(getattr(user, "onboarding_completed", False)),
        created_at=user.created_at,
    )


def build_auth_token_response(user: User) -> AuthTokenResponse:
    return AuthTokenResponse(
        access_token=create_access_token(user),
        refresh_token=create_refresh_token(user),
        token_type="bearer",
        expires_in=get_access_token_expire_minutes() * 60,
        user=user_to_out(user),
    )


def upsert_user(
    db: Session,
    *,
    email: str,
    full_name: str,
    auth_provider: str,
    google_sub: Optional[str] = None,
    avatar_url: Optional[str] = None,
    role: Optional[str] = None,
    grade: Optional[int] = None,
    update_explicit_fields: bool = False,
    onboarding_completed: Optional[bool] = None,
) -> User:
    norm_email = email.strip().lower()
    user: Optional[User] = None

    if google_sub:
        user = db.query(User).filter(User.google_sub == google_sub).first()
    if user is None:
        user = db.query(User).filter(func.lower(User.email) == norm_email).first()

    is_super = is_super_admin_email(norm_email)
    now = datetime.utcnow()
    if user is None:
        resolved_role = "admin" if is_super else (role if role in ("student", "teacher", "admin") else "student")
        user = User(
            id=f"usr-{uuid.uuid4().hex[:12]}",
            email=norm_email,
            full_name=(full_name or norm_email.split("@")[0]).strip(),
            avatar_url=avatar_url,
            google_sub=google_sub,
            role=resolved_role,
            grade=grade,
            auth_provider=auth_provider,
            is_active=True,
            onboarding_completed=True if is_super else (bool(onboarding_completed) if onboarding_completed is not None else False),
            created_at=now,
            last_login_at=now,
        )
        db.add(user)
    else:
        if not is_super and not user.is_active:
            reason = getattr(user, "ban_reason", None)
            detail = (
                f"Tài khoản đã bị khóa bởi quản trị viên. Lý do: {reason}"
                if reason
                else "Tài khoản đã bị khóa (Ban) bởi quản trị viên."
            )
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=detail)
        user.last_login_at = now
        if google_sub and not user.google_sub:
            user.google_sub = google_sub
        if avatar_url:
            user.avatar_url = avatar_url
        if auth_provider == "google":
            user.auth_provider = "google"
            if full_name:
                user.full_name = full_name.strip()
        elif update_explicit_fields:
            if full_name:
                user.full_name = full_name.strip()
            if role in ("student", "teacher") and not is_super and user.role != "admin":
                user.role = role
            if grade in (10, 11, 12):
                user.grade = grade
        if is_super:
            user.role = "admin"
            user.is_active = True
            user.banned_at = None
            user.ban_reason = None
        if onboarding_completed is True and not user.onboarding_completed:
            user.onboarding_completed = True

    db.commit()
    db.refresh(user)
    return user


def update_user_profile(
    db: Session,
    current_user: User,
    payload: UserProfilePatchIn,
) -> UserOut:
    fields = payload.model_fields_set
    if "full_name" in fields and payload.full_name is not None:
        cleaned_name = payload.full_name.strip()
        if not cleaned_name:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Họ tên không được để trống",
            )
        current_user.full_name = cleaned_name
    if "grade" in fields:
        current_user.grade = payload.grade
    if "school" in fields:
        current_user.school = payload.school.strip() if payload.school else None
    if "province" in fields:
        current_user.province = payload.province.strip() if payload.province else None
    if (
        "role" in fields
        and payload.role in ("student", "teacher")
        and current_user.role != "admin"
        and not is_super_admin_email(current_user.email)
    ):
        current_user.role = payload.role
    if "avatar_url" in fields:
        current_user.avatar_url = payload.avatar_url.strip() if payload.avatar_url else None
    if "banner_url" in fields:
        current_user.banner_url = payload.banner_url.strip() if payload.banner_url else None
    if "bio" in fields:
        current_user.bio = payload.bio.strip() if payload.bio else None
    if "onboarding_completed" in fields and payload.onboarding_completed is not None:
        current_user.onboarding_completed = bool(payload.onboarding_completed)

    db.commit()
    db.refresh(current_user)
    return user_to_out(current_user)


def claim_guest_data(
    db: Session,
    user_id: str,
    client_session_id: Optional[str],
) -> ClaimGuestDataOut:
    cid = (client_session_id or "").strip()[:64]
    if not cid:
        return ClaimGuestDataOut()

    # 1. user_lesson_progress (merge conflicts cleanly)
    guest_progress = (
        db.query(UserLessonProgress)
        .filter(
            UserLessonProgress.user_id.is_(None),
            UserLessonProgress.client_session_id == cid,
        )
        .all()
    )
    claimed_lesson_progress = 0
    if guest_progress:
        lesson_ids = [gp.lesson_id for gp in guest_progress]
        existing_user_progress = {
            up.lesson_id: up
            for up in db.query(UserLessonProgress)
            .filter(
                UserLessonProgress.user_id == user_id,
                UserLessonProgress.lesson_id.in_(lesson_ids),
            )
            .all()
        }
        for gp in guest_progress:
            existing_up = existing_user_progress.get(gp.lesson_id)
            if existing_up is not None:
                existing_up.is_completed = bool(existing_up.is_completed or gp.is_completed)
                completed_dates = [
                    d for d in (existing_up.completed_at, gp.completed_at) if d is not None
                ]
                existing_up.completed_at = min(completed_dates) if completed_dates else None
                existing_up.last_studied_at = max(
                    existing_up.last_studied_at, gp.last_studied_at
                )
                db.delete(gp)
            else:
                gp.user_id = user_id
                gp.client_session_id = None
                existing_user_progress[gp.lesson_id] = gp
            claimed_lesson_progress += 1

    # 2. quiz_attempts
    guest_quizzes = (
        db.query(QuizAttempt)
        .filter(
            QuizAttempt.user_id.is_(None),
            QuizAttempt.client_session_id == cid,
        )
        .all()
    )
    for qa in guest_quizzes:
        qa.user_id = user_id
        qa.client_session_id = None
    claimed_quiz_attempts = len(guest_quizzes)

    # 3. lesson_resources (never touch is_system=True)
    guest_resources = (
        db.query(LessonResource)
        .filter(
            LessonResource.is_system.is_(False),
            LessonResource.user_id.is_(None),
            LessonResource.client_session_id == cid,
        )
        .all()
    )
    for lr in guest_resources:
        lr.user_id = user_id
        lr.client_session_id = None
    claimed_lesson_resources = len(guest_resources)

    # 4. saved_simulations (never touch is_system=True)
    guest_sims = (
        db.query(SavedSimulation)
        .filter(
            SavedSimulation.is_system.is_(False),
            SavedSimulation.user_id.is_(None),
            SavedSimulation.client_session_id == cid,
        )
        .all()
    )
    for sim in guest_sims:
        sim.user_id = user_id
        sim.client_session_id = None
    claimed_saved_simulations = len(guest_sims)

    # 5. exam_attempts
    guest_exams = (
        db.query(ExamAttempt)
        .filter(
            ExamAttempt.user_id.is_(None),
            ExamAttempt.client_session_id == cid,
        )
        .all()
    )
    for att in guest_exams:
        att.user_id = user_id
        att.client_session_id = None
    claimed_exam_attempts = len(guest_exams)

    # 6. community_collections (deduplicate against existing user bookmarks)
    guest_collections = (
        db.query(CommunityCollection)
        .filter(
            CommunityCollection.user_id.is_(None),
            CommunityCollection.client_session_id == cid,
        )
        .all()
    )
    claimed_collections = 0
    if guest_collections:
        existing_resource_ids = {
            row[0]
            for row in db.query(CommunityCollection.resource_id)
            .filter(CommunityCollection.user_id == user_id)
            .all()
        }
        for col in guest_collections:
            if col.resource_id in existing_resource_ids:
                res = (
                    db.query(CommunityResource)
                    .filter(CommunityResource.id == col.resource_id)
                    .first()
                )
                if res is not None and (res.saves_count or 0) > 0:
                    res.saves_count = max(0, int(res.saves_count) - 1)
                db.delete(col)
            else:
                col.user_id = user_id
                col.client_session_id = None
                existing_resource_ids.add(col.resource_id)
            claimed_collections += 1

    total_claimed = (
        claimed_lesson_progress
        + claimed_quiz_attempts
        + claimed_lesson_resources
        + claimed_saved_simulations
        + claimed_exam_attempts
        + claimed_collections
    )
    if total_claimed > 0:
        db.commit()

    return ClaimGuestDataOut(
        claimed_lesson_progress=claimed_lesson_progress,
        claimed_quiz_attempts=claimed_quiz_attempts,
        claimed_lesson_resources=claimed_lesson_resources,
        claimed_saved_simulations=claimed_saved_simulations,
        claimed_exam_attempts=claimed_exam_attempts,
        claimed_collections=claimed_collections,
        total_claimed=total_claimed,
    )


def claim_guest_attempts(db: Session, user_id: str, client_session_id: Optional[str]) -> int:
    return claim_guest_data(db, user_id, client_session_id).claimed_exam_attempts


def verify_google_id_token(token_str: str) -> Dict[str, Any]:
    client_id = get_google_client_id()
    if not client_id:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth chưa được cấu hình. Dùng chế độ đăng nhập thử (Dev) trên môi trường local.",
        )
    try:
        id_info = google_id_token.verify_oauth2_token(
            token_str,
            google_requests.Request(),
            audience=client_id,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Google ID token không hợp lệ: {exc}",
        )

    if not id_info.get("email"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Không lấy được email từ Google token",
        )
    return id_info


def exchange_google_code(code: str) -> Dict[str, Any]:
    client_id = get_google_client_id()
    client_secret = get_google_client_secret()
    if not client_id or not client_secret:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth chưa được cấu hình. Dùng chế độ đăng nhập thử (Dev) trên môi trường local.",
        )

    with httpx.Client(timeout=15.0) as client:
        token_resp = client.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": code,
                "client_id": client_id,
                "client_secret": client_secret,
                "redirect_uri": get_google_redirect_uri(),
                "grant_type": "authorization_code",
            },
        )
        if token_resp.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Không thể trao đổi mã xác thực Google OAuth",
            )
        token_data = token_resp.json()

        raw_id_token = token_data.get("id_token")
        if raw_id_token:
            return verify_google_id_token(raw_id_token)

        access_token = token_data.get("access_token")
        if not access_token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Phản hồi Google OAuth thiếu id_token và access_token",
            )
        userinfo_resp = client.get(
            "https://www.googleapis.com/oauth2/v3/userinfo",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        if userinfo_resp.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Không thể lấy thông tin người dùng từ Google",
            )
        info = userinfo_resp.json()
        if not info.get("email"):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Tài khoản Google không cung cấp email",
            )
        return info


def get_client_session_id(
    x_client_session: Optional[str] = Header(default=None, alias="X-Client-Session"),
    x_client_session_id: Optional[str] = Header(default=None, alias="X-Client-Session-Id"),
) -> Optional[str]:
    raw = x_client_session if (x_client_session and x_client_session.strip()) else x_client_session_id
    if not raw:
        return None
    cleaned = raw.strip()
    return cleaned[:64] if cleaned else None


def _extract_bearer_token(authorization: Optional[str]) -> Optional[str]:
    if not authorization:
        return None
    parts = authorization.split(" ", 1)
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None
    tok = parts[1].strip()
    return tok or None


def get_current_user(
    authorization: Optional[str] = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    token = _extract_bearer_token(authorization)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Yêu cầu đăng nhập (Bearer token)",
        )
    payload = decode_token(token, expected_type="access")
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token thiếu thông tin người dùng")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Tài khoản không tồn tại")
    if not user.is_active and not is_super_admin_email(user.email):
        reason = getattr(user, "ban_reason", None)
        detail = (
            f"Tài khoản đã bị khóa bởi quản trị viên. Lý do: {reason}"
            if reason
            else "Tài khoản đã bị khóa (Ban) bởi quản trị viên."
        )
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=detail)
    return user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "admin" and not is_super_admin_email(current_user.email):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chỉ tài khoản Quản trị viên (Admin) mới có quyền thực hiện thao tác này.",
        )
    return current_user


def get_optional_user(
    authorization: Optional[str] = Header(default=None),
    db: Session = Depends(get_db),
) -> Optional[User]:
    token = _extract_bearer_token(authorization)
    if not token:
        return None
    try:
        payload = decode_token(token, expected_type="access")
    except HTTPException:
        return None
    user_id = payload.get("sub")
    if not user_id:
        return None
    return db.query(User).filter(User.id == user_id, User.is_active.is_(True)).first()
