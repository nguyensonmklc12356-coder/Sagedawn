"""Shared security utilities: rate limiting, security headers, body limits, URL & UUID validators."""

from __future__ import annotations

import ipaddress
import json
import os
import re
import threading
import time
import uuid
from collections import deque
from typing import Deque, Dict, List, Optional, Tuple
from urllib.parse import urlparse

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


def get_app_env_value() -> str:
    raw = os.getenv("APP_ENV")
    if raw is None or not raw.strip():
        raw = os.getenv("ENVIRONMENT", "development")
    return raw.strip().lower() or "development"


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


def _has_traversal_or_control(value: str) -> bool:
    return (
        ".." in value
        or "\\" in value
        or "\x00" in value
        or "\r" in value
        or "\n" in value
    )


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
    parsed = urlparse(cleaned)
    allowed = ("https",) if https_only else ("https", "http")
    if parsed.scheme.lower() not in allowed or not parsed.netloc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=(
                "URL chỉ được sử dụng giao thức https://"
                if https_only
                else "URL chỉ được sử dụng giao thức http:// hoặc https://"
            ),
        )
    return cleaned


def validate_safe_profile_url(raw: Optional[str]) -> Optional[str]:
    """Allow only https:// URLs or relative /uploads/... paths without traversal."""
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
        if cleaned.startswith("//"):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Đường dẫn ảnh không hợp lệ",
            )
        return cleaned
    return validate_safe_http_url(cleaned, https_only=True)


def validate_safe_attachment_url(raw: Optional[str]) -> Optional[str]:
    """Allow only /uploads/community/... paths, configured S3_PUBLIC_BASE_URL prefix, or https:// URLs."""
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
        if cleaned.startswith("/uploads/community/") and not cleaned.startswith("//"):
            return cleaned
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Đường dẫn tệp đính kèm cục bộ phải thuộc /uploads/community/",
        )
    public_base = os.getenv("S3_PUBLIC_BASE_URL", "").strip().rstrip("/")
    if public_base and cleaned.startswith(public_base + "/"):
        parsed_pub = urlparse(cleaned)
        if parsed_pub.scheme.lower() == "https" and parsed_pub.netloc:
            return cleaned
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="URL tệp đính kèm không hợp lệ",
        )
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
    def __init__(self, max_buckets: int = 20_000) -> None:
        self._lock = threading.Lock()
        self._buckets: Dict[str, Deque[float]] = {}
        self._max_buckets = max_buckets

    def check(self, key: str, max_requests: int, window_seconds: int) -> Tuple[bool, int]:
        now = time.monotonic()
        cutoff = now - window_seconds
        with self._lock:
            q = self._buckets.get(key)
            if q is None:
                if len(self._buckets) >= self._max_buckets:
                    self._evict_stale(now, window_seconds)
                q = deque()
                self._buckets[key] = q
            while q and q[0] <= cutoff:
                q.popleft()
            if len(q) >= max_requests:
                retry_after = max(1, int(round(window_seconds - (now - q[0]))))
                return False, retry_after
            q.append(now)
            return True, 0

    def _evict_stale(self, now: float, window_seconds: int) -> None:
        cutoff = now - window_seconds
        stale = [k for k, dq in self._buckets.items() if not dq or dq[-1] <= cutoff]
        for k in stale:
            self._buckets.pop(k, None)
        while len(self._buckets) >= self._max_buckets:
            self._buckets.pop(next(iter(self._buckets)), None)

    def reset(self) -> None:
        with self._lock:
            self._buckets.clear()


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

        if get_app_env_value() == "production":
            response.headers.setdefault(
                "Strict-Transport-Security",
                "max-age=31536000; includeSubDomains",
            )

        has_auth = bool(request.headers.get("authorization"))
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

        try:
            await self.app(scope, limited_receive, send)
        except _BodyTooLargeError:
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
