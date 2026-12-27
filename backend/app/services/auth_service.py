import hashlib
import hmac
import logging
import os
import secrets
import time
import uuid
from datetime import timedelta
from typing import Any, Dict, Optional, Tuple
from urllib.parse import urlparse

import httpx
import jwt
from fastapi import Depends, Header, HTTPException, Request, Response, status
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token as google_id_token
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import (
    CommunityCollection,
    CommunityResource,
    ExamAttempt,
    LessonResource,
    OAuthReplayToken,
    QuizAttempt,
    RefreshToken,
    SavedSimulation,
    User,
    UserLessonProgress,
)
from ..schemas import AuthTokenResponse, ClaimGuestDataOut, UserOut, UserProfilePatchIn
from ..utils.time import utc_now
from ..security import (
    PROD_LIKE_ENVS,
    _TRUTHY_ENV_VALUES,
    extract_cookie_values,
    get_app_env_value,
    get_cors_origins,
    is_valid_email,
    normalize_origin,
    validate_safe_http_url,
    validate_safe_profile_url,
    validate_uuid_session_id,
)

logger = logging.getLogger("sagedawn.auth")

DEFAULT_JWT_SECRET = "dev-insecure-secret-change-in-production"
_warned_default_secret = False

ALLOWED_JWT_ALGORITHMS = frozenset({"HS256"})
JWT_ISSUER = "sagedawn-api"
JWT_AUDIENCE = "sagedawn-web"

REFRESH_COOKIE_NAME = "sagedawn_refresh"
CSRF_COOKIE_NAME = "sd_csrf"
OAUTH_STATE_COOKIE_NAME = "sagedawn_oauth_state"

DEV_ALLOWED_ENVS = frozenset({"development", "test", "local"})
_OAUTH_REPLAY_TTL_SECONDS = 600


def get_admin_emails() -> set[str]:
    """Read bootstrap admin emails strictly from ADMIN_EMAILS env var (no hardcoded personal email)."""
    emails: set[str] = set()
    raw = os.getenv("ADMIN_EMAILS", "")
    for item in raw.split(","):
        cleaned = item.strip().lower()
        if cleaned and is_valid_email(cleaned):
            emails.add(cleaned)
    return emails


def is_super_admin_email(email: Optional[str]) -> bool:
    if not email:
        return False
    return email.strip().lower() in get_admin_emails()


def get_app_env() -> str:
    return get_app_env_value()


def get_jwt_secret() -> str:
    global _warned_default_secret
    raw_secret = os.getenv("JWT_SECRET_KEY", "").strip()
    env = get_app_env()
    if env in PROD_LIKE_ENVS:
        if not raw_secret or raw_secret == DEFAULT_JWT_SECRET or len(raw_secret) < 32:
            raise RuntimeError(
                f"JWT_SECRET_KEY must be set to a strong non-default secret (>= 32 characters) when APP_ENV={env}."
            )
        return raw_secret

    secret = raw_secret or DEFAULT_JWT_SECRET
    if secret == DEFAULT_JWT_SECRET and not _warned_default_secret:
        logger.warning(
            "Using default dev JWT_SECRET_KEY. Set JWT_SECRET_KEY in environment before deploying to production."
        )
        _warned_default_secret = True
    return secret


def get_jwt_algorithm() -> str:
    alg = (os.getenv("JWT_ALGORITHM", "HS256") or "HS256").strip().upper()
    if alg not in ALLOWED_JWT_ALGORITHMS:
        raise RuntimeError(f"Unsupported JWT_ALGORITHM '{alg}'. Allowed: {sorted(ALLOWED_JWT_ALGORITHMS)}")
    return alg


def validate_production_security() -> None:
    get_jwt_algorithm()
    env = get_app_env()
    if env not in PROD_LIKE_ENVS and env not in DEV_ALLOWED_ENVS:
        logger.warning(
            "Unrecognized APP_ENV/ENVIRONMENT value '%s' (expected one of %s); production-like startup checks are skipped.",
            env,
            sorted(PROD_LIKE_ENVS | DEV_ALLOWED_ENVS),
        )
        return
    if env in PROD_LIKE_ENVS:
        get_jwt_secret()
        cors_origins = get_cors_origins()
        try:
            validate_safe_http_url(get_frontend_url(), https_only=False)
        except HTTPException as exc:
            raise RuntimeError(
                f"FRONTEND_URL must be a valid http(s) origin URL when APP_ENV={env}: {exc.detail}"
            ) from None
        get_cookie_secure()
        raw_dev = (os.getenv("DEV_AUTH_ENABLED") or "").strip().lower()
        if raw_dev in ("true", "1", "yes", "on"):
            logger.warning("DEV_AUTH_ENABLED is forced to false in APP_ENV=%s", env)

        raw_db_url = os.getenv("DATABASE_URL")
        if raw_db_url is None or not raw_db_url.strip():
            logger.warning(
                "DATABASE_URL is unset or empty in APP_ENV=%s; falling back to local SQLite.",
                env,
            )
        elif raw_db_url.strip().lower().startswith("sqlite"):
            logger.warning(
                "DATABASE_URL points to SQLite in APP_ENV=%s; use PostgreSQL for persistent production deployments.",
                env,
            )

        raw_cors = os.getenv("CORS_ORIGINS")
        if raw_cors is None:
            logger.warning(
                "CORS_ORIGINS is unset in APP_ENV=%s; falling back to localhost defaults.",
                env,
            )
        elif not raw_cors.strip():
            logger.warning(
                "CORS_ORIGINS is empty in APP_ENV=%s; browser Origin/Referer CSRF checks will allow no cross-origin requests.",
                env,
            )
        elif not cors_origins:
            logger.warning(
                "CORS_ORIGINS yielded no valid http(s) origins in APP_ENV=%s; check origin format.",
                env,
            )
        else:
            dropped_count = 0
            wildcard_host_count = 0
            credentialed_count = 0
            for item in raw_cors.split(","):
                cleaned = item.strip().rstrip("/")
                if not cleaned:
                    continue
                if not normalize_origin(cleaned):
                    dropped_count += 1
                    continue
                parsed = urlparse(cleaned)
                if "*" in (parsed.netloc or ""):
                    wildcard_host_count += 1
                if parsed.username is not None or parsed.password is not None:
                    credentialed_count += 1
            if dropped_count:
                logger.warning(
                    "CORS_ORIGINS contained %d invalid entr%s that %s dropped in APP_ENV=%s; check origin format.",
                    dropped_count,
                    "y" if dropped_count == 1 else "ies",
                    "was" if dropped_count == 1 else "were",
                    env,
                )
            if wildcard_host_count:
                logger.warning(
                    "CORS_ORIGINS contained %d wildcard-host entr%s in APP_ENV=%s; exact http(s) origins are required.",
                    wildcard_host_count,
                    "y" if wildcard_host_count == 1 else "ies",
                    env,
                )
            if credentialed_count:
                logger.warning(
                    "CORS_ORIGINS contained %d entr%s with embedded credentials in APP_ENV=%s; remove credentials from origins.",
                    credentialed_count,
                    "y" if credentialed_count == 1 else "ies",
                    env,
                )

        raw_frontend_url = os.getenv("FRONTEND_URL")
        if raw_frontend_url is None or not raw_frontend_url.strip():
            logger.warning(
                "FRONTEND_URL is unset or empty in APP_ENV=%s; falling back to http://localhost:5173.",
                env,
            )

        raw_samesite = os.getenv("COOKIE_SAMESITE")
        if (
            raw_samesite is not None
            and raw_samesite.strip()
            and raw_samesite.strip().lower() not in ("lax", "strict", "none")
        ):
            logger.warning(
                "Invalid COOKIE_SAMESITE value in APP_ENV=%s; coercing to 'lax'.",
                env,
            )

        for ttl_env, ttl_default in (
            ("ACCESS_TOKEN_EXPIRE_MINUTES", 15),
            ("REFRESH_TOKEN_EXPIRE_DAYS", 7),
        ):
            raw_ttl = os.getenv(ttl_env)
            if raw_ttl is not None and raw_ttl.strip():
                try:
                    parsed_ttl = int(raw_ttl.strip())
                except ValueError:
                    logger.warning(
                        "Invalid integer for %s in APP_ENV=%s; coercing to %d.",
                        ttl_env,
                        env,
                        ttl_default,
                    )
                else:
                    if parsed_ttl < 1:
                        logger.warning(
                            "%s must be >= 1 in APP_ENV=%s; coercing to 1.",
                            ttl_env,
                            env,
                        )


def get_access_token_expire_minutes() -> int:
    try:
        return max(1, int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")))
    except ValueError:
        return 15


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


def get_cookie_samesite() -> str:
    val = (os.getenv("COOKIE_SAMESITE", "lax") or "lax").strip().lower()
    if val not in ("lax", "strict", "none"):
        return "lax"
    return val


def _parse_cookie_secure_override() -> Optional[bool]:
    raw = os.getenv("COOKIE_SECURE")
    if raw is None or not raw.strip():
        return None
    return raw.strip().lower() in _TRUTHY_ENV_VALUES


def _cookie_secure_error_message(env: str, samesite: str) -> str:
    base = (
        "COOKIE_SECURE must be true in production-like environments. "
        f"Set COOKIE_SECURE=true (current APP_ENV={env})."
    )
    if samesite == "none":
        return f"{base} COOKIE_SAMESITE=none requires COOKIE_SECURE=true."
    return base


def get_cookie_secure() -> bool:
    override = _parse_cookie_secure_override()
    env = get_app_env()
    samesite = get_cookie_samesite()
    if env in PROD_LIKE_ENVS:
        if override is False:
            raise RuntimeError(_cookie_secure_error_message(env, samesite))
        return True
    if override is None:
        return samesite == "none"
    return override


def get_cookie_domain() -> Optional[str]:
    val = os.getenv("COOKIE_DOMAIN", "").strip()
    return val or None


def is_google_oauth_enabled() -> bool:
    return bool(get_google_client_id() and get_google_client_secret())


def is_dev_auth_enabled() -> bool:
    """Fail-closed: True ONLY in explicit dev/test/local env AND when DEV_AUTH_ENABLED == 'true'."""
    if get_app_env() not in DEV_ALLOWED_ENVS:
        return False
    raw = (os.getenv("DEV_AUTH_ENABLED") or "").strip().lower()
    return raw == "true"


# ---------------------------------------------------------------------------
# Cookies & CSRF
# ---------------------------------------------------------------------------
def _cookie_common_kwargs() -> Dict[str, Any]:
    kwargs: Dict[str, Any] = {
        "samesite": get_cookie_samesite(),
        "secure": get_cookie_secure(),
    }
    domain = get_cookie_domain()
    if domain:
        kwargs["domain"] = domain
    return kwargs


def set_auth_cookies(response: Response, raw_refresh_token: str, csrf_token: str) -> None:
    max_age = get_refresh_token_expire_days() * 86400
    common = _cookie_common_kwargs()
    response.set_cookie(
        key=REFRESH_COOKIE_NAME,
        value=raw_refresh_token,
        max_age=max_age,
        httponly=True,
        path="/api/auth",
        **common,
    )
    response.set_cookie(
        key=CSRF_COOKIE_NAME,
        value=csrf_token,
        max_age=max_age,
        httponly=False,
        path="/",
        **common,
    )


def clear_auth_cookies(response: Response) -> None:
    common = _cookie_common_kwargs()
    response.delete_cookie(key=REFRESH_COOKIE_NAME, path="/api/auth", httponly=True, **common)
    response.delete_cookie(key=CSRF_COOKIE_NAME, path="/", httponly=False, **common)


def set_oauth_state_cookie(response: Response, nonce: str) -> None:
    common = _cookie_common_kwargs()
    # Use samesite='lax' on OAuth redirect callback cookie so cross-site top-level GET returns it
    common["samesite"] = "lax"
    response.set_cookie(
        key=OAUTH_STATE_COOKIE_NAME,
        value=nonce,
        max_age=300,
        httponly=True,
        path="/api/auth",
        **common,
    )


def clear_oauth_state_cookie(response: Response) -> None:
    common = _cookie_common_kwargs()
    common["samesite"] = "lax"
    response.delete_cookie(key=OAUTH_STATE_COOKIE_NAME, path="/api/auth", httponly=True, **common)


def enforce_csrf_and_origin(request: Request) -> None:
    """Validate Origin/Referer against CORS_ORIGINS whenever present, and enforce CSRF double-submit when refresh cookie is sent."""
    allowed_origins = set(get_cors_origins())
    origin_hdr = request.headers.get("origin")
    referer_hdr = request.headers.get("referer")

    if origin_hdr:
        norm_origin = normalize_origin(origin_hdr)
        if not norm_origin or norm_origin not in allowed_origins:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Nguồn gốc yêu cầu (Origin) không được phép.",
            )
    elif referer_hdr:
        norm_ref = normalize_origin(referer_hdr)
        if not norm_ref or norm_ref not in allowed_origins:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Nguồn gốc yêu cầu (Referer) không được phép.",
            )

    refresh_values = extract_cookie_values(request, REFRESH_COOKIE_NAME)
    csrf_values = extract_cookie_values(request, CSRF_COOKIE_NAME)
    if len(refresh_values) > 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Phát hiện cookie phiên trùng lặp không hợp lệ.",
        )
    has_refresh_cookie = bool(refresh_values and refresh_values[0])
    if has_refresh_cookie:
        if len(csrf_values) != 1:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Thiếu hoặc trùng lặp mã bảo vệ CSRF.",
            )
        csrf_cookie = csrf_values[0].strip()
        csrf_header = (request.headers.get("x-csrf-token") or "").strip()
        if (
            not csrf_cookie
            or not csrf_header
            or not hmac.compare_digest(csrf_header.encode("utf-8"), csrf_cookie.encode("utf-8"))
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Thiếu hoặc sai mã bảo vệ CSRF.",
            )
    elif len(csrf_values) > 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Phát hiện cookie CSRF trùng lặp không hợp lệ.",
        )


# ---------------------------------------------------------------------------
# JWT Creation & Validation (Strict HS256 Allowlist + iss/aud/jti/ver)
# ---------------------------------------------------------------------------
def _hash_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def create_access_token(user: User) -> str:
    now = int(time.time())
    ttl = get_access_token_expire_minutes() * 60
    payload = {
        "sub": user.id,
        "email": user.email,
        "role": user.role,
        "type": "access",
        "jti": uuid.uuid4().hex,
        "iss": JWT_ISSUER,
        "aud": JWT_AUDIENCE,
        "ver": int(getattr(user, "token_version", 0) or 0),
        "iat": now,
        "exp": now + ttl,
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=get_jwt_algorithm())


def create_oauth_state_token() -> str:
    now = int(time.time())
    payload = {
        "type": "oauth_state",
        "nonce": secrets.token_urlsafe(24),
        "jti": uuid.uuid4().hex,
        "iss": JWT_ISSUER,
        "aud": JWT_AUDIENCE,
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
        "iss": JWT_ISSUER,
        "aud": JWT_AUDIENCE,
        "iat": now,
        "exp": now + 120,
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=get_jwt_algorithm())


def decode_token(token: str, expected_type: str) -> Dict[str, Any]:
    required_claims = ["exp", "iat", "iss", "aud"]
    if expected_type in ("access", "oauth_exchange"):
        required_claims.append("sub")
    try:
        payload = jwt.decode(
            token,
            get_jwt_secret(),
            algorithms=list(ALLOWED_JWT_ALGORITHMS),
            issuer=JWT_ISSUER,
            audience=JWT_AUDIENCE,
            options={"require": required_claims},
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token đã hết hạn") from None
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token không hợp lệ") from None

    if payload.get("type") != expected_type:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Loại token không hợp lệ")
    return payload


# ---------------------------------------------------------------------------
# DB-backed OAuth Replay Protection
# ---------------------------------------------------------------------------
def _consume_oauth_replay_key(db: Session, token_key: str, kind: str, error_detail: str) -> None:
    now = utc_now()
    # Prune expired rows cleanly
    db.query(OAuthReplayToken).filter(OAuthReplayToken.expires_at <= now).delete(synchronize_session=False)
    db.commit()

    record = OAuthReplayToken(
        token_key=token_key,
        kind=kind,
        expires_at=now + timedelta(seconds=_OAUTH_REPLAY_TTL_SECONDS),
        created_at=now,
    )
    db.add(record)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=error_detail) from None


def consume_oauth_nonce(db: Session, nonce: Optional[str]) -> None:
    cleaned = (nonce or "").strip()
    if not cleaned:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="OAuth state thiếu nonce hợp lệ",
        )
    digest = _hash_token(f"nonce:{cleaned}")
    _consume_oauth_replay_key(
        db,
        f"state:{digest}",
        "state_nonce",
        "OAuth state đã được sử dụng hoặc hết hạn",
    )


def consume_oauth_exchange_jti(db: Session, jti: Optional[str], raw_token: str = "") -> None:
    cleaned = (jti or "").strip()
    if not cleaned and raw_token:
        cleaned = _hash_token(raw_token)
    if not cleaned:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Mã trao đổi OAuth thiếu jti hợp lệ",
        )
    digest = _hash_token(f"jti:{cleaned}")
    _consume_oauth_replay_key(
        db,
        f"jti:{digest}",
        "exchange_jti",
        "Mã trao đổi OAuth đã được sử dụng",
    )


# ---------------------------------------------------------------------------
# DB-backed Opaque Refresh Token Lifecycle (Rotation + Reuse Detection)
# ---------------------------------------------------------------------------
def issue_refresh_session(
    db: Session,
    user: User,
    *,
    family_id: Optional[str] = None,
) -> Tuple[str, str]:
    now = utc_now()
    raw_refresh = secrets.token_urlsafe(48)
    csrf_token = secrets.token_urlsafe(32)
    row = RefreshToken(
        id=f"rt-{uuid.uuid4().hex[:16]}",
        token_hash=_hash_token(raw_refresh),
        family_id=family_id or f"fam-{uuid.uuid4().hex[:16]}",
        user_id=user.id,
        expires_at=now + timedelta(days=get_refresh_token_expire_days()),
        revoked_at=None,
        replaced_by_id=None,
        created_at=now,
    )
    db.add(row)
    db.commit()
    return raw_refresh, csrf_token


def rotate_refresh_session(db: Session, raw_refresh: str) -> Tuple[User, str, str]:
    token_hash = _hash_token(raw_refresh)
    row = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token không hợp lệ hoặc đã hết hạn",
        )

    now = utc_now()
    if row.revoked_at is not None:
        # Reuse of a rotated/revoked token -> revoke entire token family immediately!
        db.query(RefreshToken).filter(
            RefreshToken.family_id == row.family_id,
            RefreshToken.revoked_at.is_(None),
        ).update({"revoked_at": now}, synchronize_session=False)
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Phiên đăng nhập đã bị thu hồi do phát hiện sử dụng lại token",
        )

    if row.expires_at <= now:
        row.revoked_at = now
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token đã hết hạn",
        )

    user = db.query(User).filter(User.id == row.user_id).first()
    if user is None:
        db.query(RefreshToken).filter(
            RefreshToken.family_id == row.family_id,
            RefreshToken.revoked_at.is_(None),
        ).update({"revoked_at": now}, synchronize_session=False)
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản không tồn tại",
        )

    if not user.is_active:
        revoke_all_user_sessions(db, user, bump_token_version=False)
        raise _banned_exception(user)

    new_raw = secrets.token_urlsafe(48)
    new_csrf = secrets.token_urlsafe(32)
    new_id = f"rt-{uuid.uuid4().hex[:16]}"
    new_row = RefreshToken(
        id=new_id,
        token_hash=_hash_token(new_raw),
        family_id=row.family_id,
        user_id=user.id,
        expires_at=now + timedelta(days=get_refresh_token_expire_days()),
        revoked_at=None,
        replaced_by_id=None,
        created_at=now,
    )

    # Atomic conditional update prevents concurrent double-rotation
    updated = (
        db.query(RefreshToken)
        .filter(RefreshToken.id == row.id, RefreshToken.revoked_at.is_(None))
        .update({"revoked_at": now, "replaced_by_id": new_id}, synchronize_session=False)
    )
    if updated != 1:
        db.rollback()
        db.query(RefreshToken).filter(
            RefreshToken.family_id == row.family_id,
            RefreshToken.revoked_at.is_(None),
        ).update({"revoked_at": now}, synchronize_session=False)
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Phiên đăng nhập đã được làm mới ở nơi khác hoặc bị thu hồi",
        )

    db.add(new_row)
    db.commit()
    db.refresh(user)
    return user, new_raw, new_csrf


def revoke_refresh_token_family(db: Session, raw_refresh: Optional[str]) -> None:
    if not raw_refresh:
        return
    token_hash = _hash_token(raw_refresh)
    row = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if row is None:
        return
    now = utc_now()
    db.query(RefreshToken).filter(
        RefreshToken.family_id == row.family_id,
        RefreshToken.revoked_at.is_(None),
    ).update({"revoked_at": now}, synchronize_session=False)
    db.commit()


def revoke_all_user_sessions(
    db: Session,
    user: User,
    *,
    bump_token_version: bool = True,
    commit: bool = True,
) -> None:
    now = utc_now()
    if bump_token_version:
        user.token_version = int(getattr(user, "token_version", 0) or 0) + 1
    db.query(RefreshToken).filter(
        RefreshToken.user_id == user.id,
        RefreshToken.revoked_at.is_(None),
    ).update({"revoked_at": now}, synchronize_session=False)
    if commit:
        db.commit()


def resolve_user_from_refresh_cookie(db: Session, raw_refresh: Optional[str]) -> Optional[User]:
    """Return the user owning an active (unrevoked, unexpired) refresh cookie without rotating it."""
    if not raw_refresh:
        return None
    token_hash = _hash_token(raw_refresh)
    row = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if row is None or row.revoked_at is not None:
        return None
    if row.expires_at <= utc_now():
        return None
    return db.query(User).filter(User.id == row.user_id).first()


def _banned_exception(user: User) -> HTTPException:
    reason = getattr(user, "ban_reason", None)
    detail = (
        f"Tài khoản đã bị khóa bởi quản trị viên. Lý do: {reason}"
        if reason
        else "Tài khoản đã bị khóa (Ban) bởi quản trị viên."
    )
    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=detail,
        headers={"X-Error-Code": "account_banned"},
    )


# ---------------------------------------------------------------------------
# User Serialization, Upsert & Profile Update
# ---------------------------------------------------------------------------
def user_to_out(user: User) -> UserOut:
    role = user.role if user.role in ("student", "teacher", "admin") else "student"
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


def build_auth_token_response(
    db: Session,
    user: User,
    response: Response,
    *,
    raw_refresh: Optional[str] = None,
    csrf_token: Optional[str] = None,
) -> AuthTokenResponse:
    if raw_refresh is None or csrf_token is None:
        raw_refresh, csrf_token = issue_refresh_session(db, user)
    set_auth_cookies(response, raw_refresh, csrf_token)
    return AuthTokenResponse(
        access_token=create_access_token(user),
        token_type="bearer",
        expires_in=get_access_token_expire_minutes() * 60,
        user=user_to_out(user),
        csrf_token=csrf_token,
    )


def upsert_user(
    db: Session,
    *,
    email: str,
    full_name: str,
    auth_provider: str,
    google_sub: Optional[str] = None,
    avatar_url: Optional[str] = None,
    grade: Optional[int] = None,
    update_explicit_fields: bool = False,
    onboarding_completed: Optional[bool] = None,
) -> User:
    norm_email = email.strip().lower()
    if not is_valid_email(norm_email):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Địa chỉ email không hợp lệ",
        )

    user: Optional[User] = None
    if google_sub:
        user = db.query(User).filter(User.google_sub == google_sub).first()
    if user is None:
        user = db.query(User).filter(func.lower(User.email) == norm_email).first()

    is_bootstrap_admin = auth_provider == "google" and is_super_admin_email(norm_email)
    now = utc_now()

    if user is None:
        # Dev login NEVER grants admin or teacher roles from client input / ADMIN_EMAILS.
        resolved_role = "admin" if is_bootstrap_admin else "student"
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
            onboarding_completed=(
                True
                if is_bootstrap_admin
                else (bool(onboarding_completed) if onboarding_completed is not None else False)
            ),
            token_version=0,
            created_at=now,
            last_login_at=now,
        )
        db.add(user)
    else:
        if not user.is_active:
            raise _banned_exception(user)
        if auth_provider == "dev" and user.role == "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không thể dùng Dev Login cho tài khoản Quản trị viên.",
            )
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
            if grade in (10, 11, 12):
                user.grade = grade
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
    if "role" in fields and payload.role is not None:
        if payload.role != current_user.role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không được phép tự thay đổi vai trò tài khoản.",
            )

    if "full_name" in fields and payload.full_name is not None:
        cleaned_name = payload.full_name.strip()
        if not cleaned_name:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Họ tên không được để trống",
            )
        current_user.full_name = cleaned_name
    if "grade" in fields:
        current_user.grade = payload.grade
    if "school" in fields:
        current_user.school = payload.school.strip() if payload.school else None
    if "province" in fields:
        current_user.province = payload.province.strip() if payload.province else None
    if "avatar_url" in fields:
        current_user.avatar_url = validate_safe_profile_url(payload.avatar_url)
    if "banner_url" in fields:
        current_user.banner_url = validate_safe_profile_url(payload.banner_url)
    if "bio" in fields:
        current_user.bio = payload.bio.strip() if payload.bio else None
    if "onboarding_completed" in fields and payload.onboarding_completed is not None:
        current_user.onboarding_completed = bool(payload.onboarding_completed)

    db.commit()
    db.refresh(current_user)
    return user_to_out(current_user)


# ---------------------------------------------------------------------------
# Guest Data Claiming
# ---------------------------------------------------------------------------
def claim_guest_data(
    db: Session,
    user_id: str,
    client_session_id: Optional[str],
) -> ClaimGuestDataOut:
    cid = validate_uuid_session_id(client_session_id, allow_empty=True)
    if not cid:
        return ClaimGuestDataOut()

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


# ---------------------------------------------------------------------------
# Google OAuth Verification (Strict email_verified)
# ---------------------------------------------------------------------------
def _is_email_verified(value: Any) -> bool:
    if value is True:
        return True
    if isinstance(value, str) and value.strip().lower() == "true":
        return True
    return False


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
    except Exception:
        logger.warning("Google ID token verification failed", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Google ID token không hợp lệ hoặc đã hết hạn",
        ) from None

    if not id_info.get("email"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Không lấy được email từ Google token",
        )
    if not _is_email_verified(id_info.get("email_verified")):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email Google chưa được xác minh",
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
        if not _is_email_verified(info.get("email_verified")):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email Google chưa được xác minh",
            )
        return info


# ---------------------------------------------------------------------------
# Request Dependencies
# ---------------------------------------------------------------------------
def get_client_session_id(
    x_client_session: Optional[str] = Header(default=None, alias="X-Client-Session"),
    x_client_session_id: Optional[str] = Header(default=None, alias="X-Client-Session-Id"),
) -> Optional[str]:
    raw = x_client_session if (x_client_session and x_client_session.strip()) else x_client_session_id
    return validate_uuid_session_id(raw, allow_empty=True)


def _extract_bearer_token(authorization: Optional[str]) -> Optional[str]:
    if not authorization:
        return None
    parts = authorization.split(" ", 1)
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None
    tok = parts[1].strip()
    return tok or None


def _is_valid_token_version(payload: Dict[str, Any], user: User) -> bool:
    token_ver = payload.get("ver")
    if not isinstance(token_ver, int) or isinstance(token_ver, bool):
        return False
    return token_ver == int(getattr(user, "token_version", 0) or 0)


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

    if not _is_valid_token_version(payload, user):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Phiên đăng nhập đã hết hiệu lực")

    if not user.is_active:
        raise _banned_exception(user)
    return user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "admin":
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
    user = (
        db.query(User)
        .filter(User.id == user_id, User.is_active.is_(True))
        .first()
    )
    if not user:
        return None
    if not _is_valid_token_version(payload, user):
        return None
    return user


def resolve_claim_session_id(
    header_cid: Optional[str],
    body_cid: Optional[str],
) -> Optional[str]:
    """Enforce header match on guest claim endpoints; prevent arbitrary body session hijacking."""
    norm_header = validate_uuid_session_id(header_cid, allow_empty=True)
    raw_body = (body_cid or "").strip()
    if raw_body:
        norm_body = validate_uuid_session_id(raw_body, allow_empty=False)
        if not norm_header or not hmac.compare_digest(norm_header, norm_body or ""):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="client_session_id phải khớp với header X-Client-Session.",
            )
    return norm_header
