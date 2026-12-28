"""Shared security utilities: rate limiting, security headers, body limits, URL & UUID validators."""

from __future__ import annotations

import ipaddress
import json
import os
import posixpath
import re
import threading
import time
import uuid
from collections import OrderedDict, deque
from typing import Deque, List, Optional, Tuple
from urllib.parse import unquote, urlparse

from fastapi import HTTPException, Request, status
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse, Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

# ---------------------------------------------------------------------------
# Environment & Origin Helpers
# ---------------------------------------------------------------------------
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
DEFAULT_CORS_ORIGINS = "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173"

MAX_JSON_BODY_BYTES = 2 * 1024 * 1024  # 2 MB
MAX_MULTIPART_BODY_BYTES = 16 * 1024 * 1024  # 16 MB (allows 15 MB upload + multipart overhead)

UPLOAD_ROUTE_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(r"^/api/users/me/media$"),
    re.compile(r"^/api/community/upload$"),
    re.compile(r"^/api/ai/extract-exam$"),
    re.compile(r"^/api/lessons/[^/]+/resources$"),
)

# File extensions served inline under /uploads (raster images only); PDF/SVG sandboxed; others forced download.
SAFE_INLINE_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
SANDBOXED_INLINE_EXTS = {".pdf", ".svg"}


PROD_LIKE_ENVS: frozenset[str] = frozenset({"production", "prod", "staging"})
DEV_ALLOWED_ENVS: frozenset[str] = frozenset({"development", "test", "local"})
SUPPORTED_APP_ENVS: frozenset[str] = PROD_LIKE_ENVS | DEV_ALLOWED_ENVS
_TRUTHY_ENV_VALUES: frozenset[str] = frozenset({"true", "1", "yes", "on"})


def validate_app_env() -> str:
    """Resolve and validate APP_ENV (falling back to ENVIRONMENT), failing closed without echoing raw values."""
    supported = ", ".join(sorted(SUPPORTED_APP_ENVS))
    raw_app_env = os.getenv("APP_ENV")
    if raw_app_env is not None and raw_app_env.strip():
        env = raw_app_env.strip().lower()
        if env not in SUPPORTED_APP_ENVS:
            raise RuntimeError(
                f"Invalid APP_ENV value. Expected one of: {supported}."
            )
        return env

    raw_environment = os.getenv("ENVIRONMENT")
    if raw_environment is None or not raw_environment.strip():
        return "development"

    env = raw_environment.strip().lower()
    if env not in SUPPORTED_APP_ENVS:
        raise RuntimeError(
            f"Invalid ENVIRONMENT value. Expected one of: {supported}."
        )
    return env


def get_app_env_value() -> str:
    return validate_app_env()


def is_prod_like_env() -> bool:
    return get_app_env_value() in PROD_LIKE_ENVS


def is_env_truthy(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    return raw.strip().lower() in _TRUTHY_ENV_VALUES


def normalize_origin(raw: Optional[str]) -> Optional[str]:
    if not raw or not raw.strip():
        return None
    parsed = urlparse(raw.strip())
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return None
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}"


def get_cors_origins() -> List[str]:
    raw = os.getenv("CORS_ORIGINS", DEFAULT_CORS_ORIGINS)
    origins: List[str] = []
    for item in raw.split(","):
        cleaned = item.strip().rstrip("/")
        if not cleaned:
            continue
        if cleaned == "*":
            raise RuntimeError(
                "CORS_ORIGINS must not contain '*' when allow_credentials=True."
            )
        norm = normalize_origin(cleaned)
        if norm and norm not in origins:
            origins.append(norm)
    return origins


def get_client_ip(request: Request) -> str:
    """Resolve client IP from request.client (with uvicorn --proxy-headers handling trusted proxies)."""
    if request.client and request.client.host:
        return request.client.host
    return "unknown"


# ---------------------------------------------------------------------------
# Strict Input Validators
# ---------------------------------------------------------------------------
def is_valid_email(email: Optional[str]) -> bool:
    if not email:
        return False
    cleaned = email.strip()
    if len(cleaned) > 255 or ".." in cleaned:
        return False
    return bool(EMAIL_RE.match(cleaned))


def validate_uuid_session_id(raw: Optional[str], *, allow_empty: bool = True) -> Optional[str]:
    """Validate X-Client-Session as a canonical UUID string (raises 400 on invalid format)."""
    if raw is None or not raw.strip():
        return None if allow_empty else _raise_bad_session()
    cleaned = raw.strip()
    if len(cleaned) > 64:
        _raise_bad_session()
    try:
        parsed = uuid.UUID(cleaned)
    except (ValueError, AttributeError):
        _raise_bad_session()
    return str(parsed)


def _raise_bad_session() -> None:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="X-Client-Session phải là UUID hợp lệ",
    )


_CONTROL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f]")
_FORBIDDEN_ENCODED_RE = re.compile(r"%(?:2e|2f|5c|25)", re.IGNORECASE)


def extract_cookie_values(request: Request, cookie_name: str) -> List[str]:
    """Collect every occurrence of cookie_name across all Cookie header lines."""
    values: List[str] = []
    for raw_header in request.headers.getlist("cookie"):
        for part in raw_header.split(";"):
            if "=" not in part:
                continue
            k, v = part.split("=", 1)
            if k.strip() == cookie_name:
                values.append(v.strip().strip('"'))
    return values


def _decode_to_fixed_point(value: str, max_passes: int = 16) -> Tuple[str, bool]:
    """Iteratively percent-decode until stable; returns (decoded, hit_limit)."""
    cur = value
    for _ in range(max_passes):
        nxt = unquote(cur)
        if nxt == cur:
            return cur, False
        cur = nxt
    return cur, True


def _has_traversal_or_control(value: str) -> bool:
    if _CONTROL_CHAR_RE.search(value) or ".." in value or "\\" in value:
        return True
    if _FORBIDDEN_ENCODED_RE.search(value):
        return True
    decoded, hit_limit = _decode_to_fixed_point(value)
    if hit_limit:
        return True
    return bool(_CONTROL_CHAR_RE.search(decoded) or ".." in decoded or "\\" in decoded)


def _validate_local_upload_prefix(cleaned: str, required_prefix: str, error_detail: str) -> str:
    if cleaned.startswith("//") or "?" in cleaned or "#" in cleaned:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=error_detail,
        )
    normalized = posixpath.normpath(cleaned)
    if (
        normalized != cleaned
        or not normalized.startswith(required_prefix)
        or len(normalized) <= len(required_prefix)
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=error_detail,
        )
    return normalized


def validate_safe_http_url(raw: Optional[str], *, https_only: bool = False) -> Optional[str]:
    if raw is None:
        return None
    cleaned = raw.strip()
    if not cleaned:
        return None
    if _has_traversal_or_control(cleaned):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL không hợp lệ",
        )
    allowed = ("https",) if https_only else ("https", "http")
    allowed_prefixes = ("https://",) if https_only else ("https://", "http://")
    if not cleaned.lower().startswith(allowed_prefixes):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=(
                "URL chỉ được sử dụng giao thức https://"
                if https_only
                else "URL chỉ được sử dụng giao thức http:// hoặc https://"
            ),
        )
    scheme_sep_idx = cleaned.find("://")
    if cleaned[scheme_sep_idx + 3 :].startswith("/"):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL không hợp lệ",
        )
    parsed = urlparse(cleaned)
    if (
        parsed.scheme.lower() not in allowed
        or not parsed.netloc
        or not parsed.hostname
        or parsed.username is not None
        or parsed.password is not None
        or "@" in parsed.netloc
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL không hợp lệ",
        )
    return cleaned


def validate_safe_profile_url(raw: Optional[str]) -> Optional[str]:
    """Allow only https:// URLs or normalized relative /uploads/profiles/... paths without traversal."""
    if raw is None:
        return None
    cleaned = raw.strip()
    if not cleaned:
        return None
    if len(cleaned) > 512 or _has_traversal_or_control(cleaned):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Đường dẫn ảnh không hợp lệ",
        )
    if cleaned.startswith("/uploads/"):
        return _validate_local_upload_prefix(
            cleaned,
            "/uploads/profiles/",
            "Đường dẫn ảnh cục bộ phải thuộc /uploads/profiles/",
        )
    return validate_safe_http_url(cleaned, https_only=True)


def validate_safe_attachment_url(raw: Optional[str]) -> Optional[str]:
    """Allow only normalized /uploads/community/... paths, configured S3_PUBLIC_BASE_URL prefix, or https:// URLs."""
    if raw is None:
        return None
    cleaned = raw.strip()
    if not cleaned:
        return None
    if len(cleaned) > 512 or _has_traversal_or_control(cleaned):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Đường dẫn tệp đính kèm không hợp lệ",
        )
    if cleaned.startswith("/uploads/"):
        return _validate_local_upload_prefix(
            cleaned,
            "/uploads/community/",
            "Đường dẫn tệp đính kèm cục bộ phải thuộc /uploads/community/",
        )
    public_base = os.getenv("S3_PUBLIC_BASE_URL", "").strip().rstrip("/")
    if public_base and cleaned.startswith(public_base + "/"):
        return validate_safe_http_url(cleaned, https_only=True)
    return validate_safe_http_url(cleaned, https_only=True)


def is_localhost_url(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if host in ("localhost", "127.0.0.1", "::1"):
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


# ---------------------------------------------------------------------------
# Sliding-Window In-Memory Rate Limiter
# NOTE: For multi-replica / multi-worker production deployments, replace the
# backing store with Redis (e.g., sorted-set sliding window or token bucket)
# so limits are enforced globally across all instances.
# ---------------------------------------------------------------------------
class SlidingWindowRateLimiter:
    _SWEEP_COOLDOWN_SECONDS = 1.0

    def __init__(self, max_buckets: int = 20_000) -> None:
        self._lock = threading.Lock()
        # Each entry stores (window_seconds, max_requests, timestamps_deque)
        self._unblocked: "OrderedDict[str, Tuple[int, int, Deque[float]]]" = OrderedDict()
        self._blocked: "OrderedDict[str, Tuple[int, int, Deque[float]]]" = OrderedDict()
        self._max_buckets = max_buckets
        self._next_sweep_at = 0.0

    def _total_buckets(self) -> int:
        return len(self._unblocked) + len(self._blocked)

    def check(self, key: str, max_requests: int, window_seconds: int) -> Tuple[bool, int]:
        now = time.monotonic()
        with self._lock:
            in_blocked = key in self._blocked
            if in_blocked:
                entry = self._blocked[key]
            else:
                entry = self._unblocked.get(key)

            if entry is None:
                if self._total_buckets() >= self._max_buckets:
                    self._evict_for_capacity(now)
                dq: Deque[float] = deque()
                self._unblocked[key] = (window_seconds, max_requests, dq)
                in_blocked = False
            else:
                prev_win, _prev_max, dq = entry
                prev_cutoff = now - prev_win
                while dq and dq[0] <= prev_cutoff:
                    dq.popleft()
                if window_seconds != prev_win:
                    cutoff = now - window_seconds
                    while dq and dq[0] <= cutoff:
                        dq.popleft()
                entry = (window_seconds, max_requests, dq)

            if len(dq) >= max_requests:
                if not in_blocked:
                    self._unblocked.pop(key, None)
                    self._blocked[key] = entry
                else:
                    self._blocked[key] = entry
                retry_after = max(1, int(round(window_seconds - (now - dq[0]))))
                return False, retry_after

            dq.append(now)
            if len(dq) >= max_requests:
                if not in_blocked:
                    self._unblocked.pop(key, None)
                self._blocked[key] = (window_seconds, max_requests, dq)
            else:
                if in_blocked:
                    self._blocked.pop(key, None)
                self._unblocked[key] = (window_seconds, max_requests, dq)
                self._unblocked.move_to_end(key)
            return True, 0

    def _evict_for_capacity(self, now: float) -> None:
        if now >= self._next_sweep_at:
            self._evict_stale(now)
            self._next_sweep_at = now + self._SWEEP_COOLDOWN_SECONDS
        # Prefer evicting oldest unblocked bucket in O(1) so actively blocked victims stay blocked
        while self._total_buckets() >= self._max_buckets:
            if self._unblocked:
                self._unblocked.popitem(last=False)
            elif self._blocked:
                self._blocked.popitem(last=False)
            else:
                break

    def _evict_stale(self, now: float) -> None:
        stale_unblocked = [
            k
            for k, (win, _mx, dq) in self._unblocked.items()
            if not dq or dq[-1] <= now - win
        ]
        for k in stale_unblocked:
            self._unblocked.pop(k, None)

        stale_blocked: List[str] = []
        recovered_blocked: List[Tuple[str, Tuple[int, int, Deque[float]]]] = []
        for k, (win, mx, dq) in self._blocked.items():
            cutoff = now - win
            if not dq or dq[-1] <= cutoff:
                stale_blocked.append(k)
            elif dq[0] <= cutoff:
                while dq and dq[0] <= cutoff:
                    dq.popleft()
                if len(dq) < mx:
                    recovered_blocked.append((k, (win, mx, dq)))
        for k in stale_blocked:
            self._blocked.pop(k, None)
        for k, entry in recovered_blocked:
            self._blocked.pop(k, None)
            self._unblocked[k] = entry

    def reset(self) -> None:
        with self._lock:
            self._unblocked.clear()
            self._blocked.clear()
            self._next_sweep_at = 0.0


rate_limiter = SlidingWindowRateLimiter()


def enforce_rate_limit(
    request: Request,
    scope: str,
    max_requests: int,
    window_seconds: int = 60,
    subject_key: Optional[str] = None,
) -> None:
    ident = subject_key or get_client_ip(request)
    allowed, retry_after = rate_limiter.check(f"{scope}:{ident}", max_requests, window_seconds)
    if not allowed:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Quá nhiều yêu cầu. Vui lòng thử lại sau ít phút.",
            headers={"Retry-After": str(retry_after)},
        )


def reset_rate_limits() -> None:
    rate_limiter.reset()


# ---------------------------------------------------------------------------
# Security Headers Middleware
# ---------------------------------------------------------------------------
def _has_personal_cache_context(request: Request) -> bool:
    if (request.headers.get("authorization") or "").strip():
        return True
    if (request.headers.get("x-client-session") or "").strip():
        return True
    if (request.headers.get("x-client-session-id") or "").strip():
        return True
    if any(v.strip() for v in extract_cookie_values(request, "sagedawn_refresh")):
        return True
    if any(v.strip() for v in extract_cookie_values(request, "sd_csrf")):
        return True
    return False


def _should_disable_cache(path: str, has_auth: bool) -> bool:
    if (
        path.startswith("/api/auth/")
        or path == "/api/auth"
        or path.startswith("/api/admin/")
        or path == "/api/admin"
        or path.startswith("/api/users/me")
        or path.startswith("/api/exam-attempts")
    ):
        return True
    if has_auth and (
        path.startswith("/api/subjects")
        or path.startswith("/api/lessons")
        or path.startswith("/api/exams")
        or path.startswith("/api/simulations")
    ):
        return True
    return False


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        response = await call_next(request)
        path = request.url.path or "/"

        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("X-Frame-Options", "DENY")

        if is_prod_like_env():
            response.headers.setdefault(
                "Strict-Transport-Security",
                "max-age=31536000; includeSubDomains",
            )

        has_auth = _has_personal_cache_context(request)
        if _should_disable_cache(path, has_auth):
            response.headers["Cache-Control"] = "private, no-store"
            response.headers.setdefault("Pragma", "no-cache")

        if path.startswith("/uploads/"):
            lower_path = path.lower()
            dot_idx = lower_path.rfind(".")
            ext = lower_path[dot_idx:] if dot_idx != -1 else ""
            if ext in SANDBOXED_INLINE_EXTS:
                # Allow safe PDF/SVG preview in sandbox without script execution
                response.headers["Content-Security-Policy"] = "sandbox; default-src 'none'"
                response.headers["X-Frame-Options"] = "SAMEORIGIN"
            elif ext not in SAFE_INLINE_IMAGE_EXTS:
                response.headers["Content-Disposition"] = "attachment"
                response.headers["Content-Security-Policy"] = "default-src 'none'"

        return response


# ---------------------------------------------------------------------------
# Pure ASGI Request Body Size Limit Middleware
# ---------------------------------------------------------------------------
def _is_upload_route(path: str) -> bool:
    return any(pat.match(path) for pat in UPLOAD_ROUTE_PATTERNS)


class BodySizeLimitMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        method = scope.get("method", "GET").upper()
        if method in ("GET", "HEAD", "OPTIONS", "DELETE"):
            await self.app(scope, receive, send)
            return

        path = scope.get("path", "")
        max_bytes = MAX_MULTIPART_BODY_BYTES if _is_upload_route(path) else MAX_JSON_BODY_BYTES

        headers = {k.lower(): v for k, v in scope.get("headers", [])}
        content_length_raw = headers.get(b"content-length")
        if content_length_raw is not None:
            try:
                content_length = int(content_length_raw.decode("ascii"))
            except (ValueError, UnicodeDecodeError):
                content_length = -1
            if content_length < 0:
                await self._send_400(send)
                return
            if content_length > max_bytes:
                await self._send_413(send, max_bytes)
                return

        received_bytes = 0
        limit_exceeded = False
        response_started = False

        async def limited_receive() -> Message:
            nonlocal received_bytes, limit_exceeded
            message = await receive()
            if message["type"] == "http.request":
                chunk = message.get("body", b"") or b""
                received_bytes += len(chunk)
                if received_bytes > max_bytes:
                    limit_exceeded = True
                    raise _BodyTooLargeError()
            return message

        async def limited_send(message: Message) -> None:
            nonlocal response_started
            if limit_exceeded and not response_started:
                # Suppress Starlette/FastAPI's swallowed 400 parse-error response so 413 is emitted.
                return
            if message["type"] == "http.response.start":
                response_started = True
            await send(message)

        try:
            await self.app(scope, limited_receive, limited_send)
        except _BodyTooLargeError:
            pass

        if limit_exceeded and not response_started:
            await self._send_413(send, max_bytes)

    @staticmethod
    async def _send_413(send: Send, max_bytes: int) -> None:
        mb = max_bytes // (1024 * 1024)
        payload = json.dumps(
            {
                "detail": f"Dung lượng yêu cầu vượt quá giới hạn {mb} MB.",
                "code": "payload_too_large",
            },
            ensure_ascii=False,
        ).encode("utf-8")
        resp = Response(content=payload, status_code=413, media_type="application/json")
        await resp(scope={"type": "http"}, receive=_noop_receive, send=send)

    @staticmethod
    async def _send_400(send: Send) -> None:
        resp = JSONResponse(
            status_code=400,
            content={"detail": "Content-Length header không hợp lệ.", "code": "invalid_content_length"},
        )
        await resp(scope={"type": "http"}, receive=_noop_receive, send=send)


class _BodyTooLargeError(Exception):
    pass


async def _noop_receive() -> Message:
    return {"type": "http.request", "body": b"", "more_body": False}
