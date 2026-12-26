import hashlib
import hmac
import logging
import os
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Optional, Tuple
from urllib.parse import quote, urlparse

import httpx
from fastapi import HTTPException

from ..database import BASE_DIR
from ..schemas import StoredFileOut
from ..security import get_app_env_value, is_localhost_url

logger = logging.getLogger("sagedawn.storage")

MAX_UPLOAD_BYTES = 15 * 1024 * 1024  # 15 MB
MAX_PROFILE_MEDIA_BYTES = 5 * 1024 * 1024  # 5 MB
ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".webp", ".md", ".txt"}
SUBDIR_RE = re.compile(r"^[a-z0-9_-]+$")

EXT_MIME_FALLBACK: Dict[str, str] = {
    ".pdf": "application/pdf",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".md": "text/markdown",
    ".txt": "text/plain",
}

_TEXT_DANGEROUS_SNIFF_RE = re.compile(
    r"<\s*(?:script|!doctype\s+html|html|svg|iframe|object|embed)\b|javascript\s*:",
    re.IGNORECASE,
)
_IMG_TAG_RE = re.compile(r"<\s*img\b[^>]*", re.IGNORECASE)
_ON_EVENT_ATTR_RE = re.compile(r"[\s/'\"]on[a-z]+\s*=", re.IGNORECASE)


def get_upload_dir() -> Path:
    raw = os.getenv("UPLOAD_DIR", (BASE_DIR / "uploads").as_posix())
    path = Path(raw)
    if not path.is_absolute():
        path = (BASE_DIR / path).resolve()
    path.mkdir(parents=True, exist_ok=True)
    return path


def _validate_magic_bytes(data: bytes, ext: str) -> None:
    """Validate file content matches declared extension; prevents MIME/extension spoofing."""
    if ext == ".pdf":
        if not data.startswith(b"%PDF-"):
            raise HTTPException(status_code=400, detail="Nội dung tệp không phải PDF hợp lệ.")
    elif ext == ".png":
        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
            raise HTTPException(status_code=400, detail="Nội dung tệp không phải ảnh PNG hợp lệ.")
    elif ext in (".jpg", ".jpeg"):
        if not data.startswith(b"\xff\xd8\xff"):
            raise HTTPException(status_code=400, detail="Nội dung tệp không phải ảnh JPEG hợp lệ.")
    elif ext == ".webp":
        if len(data) < 12 or not (data.startswith(b"RIFF") and data[8:12] == b"WEBP"):
            raise HTTPException(status_code=400, detail="Nội dung tệp không phải ảnh WEBP hợp lệ.")
    elif ext in (".md", ".txt"):
        if b"\x00" in data:
            raise HTTPException(status_code=400, detail="Tệp văn bản không được chứa dữ liệu nhị phân.")
        try:
            decoded = data.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(status_code=400, detail="Tệp văn bản phải sử dụng mã hóa UTF-8.") from None
        has_img_handler = any(
            _ON_EVENT_ATTR_RE.search(match.group(0)) is not None
            for match in _IMG_TAG_RE.finditer(decoded)
        )
        if _TEXT_DANGEROUS_SNIFF_RE.search(decoded) or has_img_handler:
            raise HTTPException(
                status_code=400,
                detail="Tệp văn bản chứa nội dung HTML/script không được phép.",
            )
    else:
        raise HTTPException(status_code=400, detail="Định dạng tệp không được hỗ trợ.")


def _get_s3_config() -> Tuple[str, str, str, str, str, str, str]:
    provider = (os.getenv("STORAGE_PROVIDER", "local") or "local").strip().lower()
    endpoint = os.getenv("S3_ENDPOINT_URL", "").strip().rstrip("/")
    bucket = os.getenv("S3_BUCKET", "").strip()
    region = (os.getenv("S3_REGION", "auto") or "auto").strip()
    access_key = os.getenv("S3_ACCESS_KEY_ID", "").strip()
    secret_key = os.getenv("S3_SECRET_ACCESS_KEY", "").strip()
    public_base = os.getenv("S3_PUBLIC_BASE_URL", "").strip().rstrip("/")
    if provider in ("s3", "r2") and endpoint:
        parsed = urlparse(endpoint)
        is_dev = get_app_env_value() in ("development", "test", "local")
        if parsed.scheme.lower() != "https" and not (is_dev and is_localhost_url(endpoint)):
            raise HTTPException(
                status_code=500,
                detail="Cấu hình S3_ENDPOINT_URL bắt buộc sử dụng HTTPS.",
            )
    return provider, endpoint, bucket, region, access_key, secret_key, public_base


def _hmac_sha256(key: bytes, msg: str) -> bytes:
    return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()


def _sign_s3_request(
    *,
    method: str,
    target_url: str,
    payload: bytes,
    region: str,
    access_key: str,
    secret_key: str,
) -> Dict[str, str]:
    parsed = urlparse(target_url)
    host = parsed.netloc
    canonical_uri = quote(parsed.path or "/", safe="/-_.~")
    canonical_querystring = ""

    now_utc = datetime.now(timezone.utc)
    amz_date = now_utc.strftime("%Y%m%dT%H%M%SZ")
    date_stamp = amz_date[:8]
    payload_hash = hashlib.sha256(payload).hexdigest()

    canonical_headers = (
        f"host:{host}\n"
        f"x-amz-content-sha256:{payload_hash}\n"
        f"x-amz-date:{amz_date}\n"
    )
    signed_headers = "host;x-amz-content-sha256;x-amz-date"

    canonical_request = "\n".join(
        [
            method.upper(),
            canonical_uri,
            canonical_querystring,
            canonical_headers,
            signed_headers,
            payload_hash,
        ]
    )

    algorithm = "AWS4-HMAC-SHA256"
    credential_scope = f"{date_stamp}/{region}/s3/aws4_request"
    string_to_sign = "\n".join(
        [
            algorithm,
            amz_date,
            credential_scope,
            hashlib.sha256(canonical_request.encode("utf-8")).hexdigest(),
        ]
    )

    k_date = _hmac_sha256(("AWS4" + secret_key).encode("utf-8"), date_stamp)
    k_region = _hmac_sha256(k_date, region)
    k_service = _hmac_sha256(k_region, "s3")
    k_signing = _hmac_sha256(k_service, "aws4_request")
    signature = hmac.new(
        k_signing, string_to_sign.encode("utf-8"), hashlib.sha256
    ).hexdigest()

    authorization = (
        f"{algorithm} Credential={access_key}/{credential_scope}, "
        f"SignedHeaders={signed_headers}, Signature={signature}"
    )

    return {
        "Host": host,
        "x-amz-date": amz_date,
        "x-amz-content-sha256": payload_hash,
        "Authorization": authorization,
    }


def save_uploaded_bytes(
    data: bytes,
    filename: str,
    mime_type: Optional[str] = None,
    subdir: str = "community",
    max_bytes: int = MAX_UPLOAD_BYTES,
) -> StoredFileOut:
    cleaned_subdir = (subdir or "").strip()
    if not SUBDIR_RE.match(cleaned_subdir):
        raise HTTPException(
            status_code=400,
            detail="Tên thư mục lưu trữ không hợp lệ (chỉ chấp nhận a-z, 0-9, _ và -)",
        )

    effective_max = min(max_bytes, MAX_UPLOAD_BYTES)
    if len(data) > effective_max:
        mb = max(1, effective_max // (1024 * 1024))
        raise HTTPException(
            status_code=413,
            detail=f"Tệp vượt quá giới hạn tối đa {mb} MB",
        )

    if len(data) == 0:
        raise HTTPException(
            status_code=400,
            detail="Tệp tải lên đang trống",
        )

    safe_original_name = Path(filename or "upload").name
    ext = Path(safe_original_name).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Định dạng tệp không hợp lệ. Chỉ hỗ trợ PDF, PNG, JPG, JPEG, WEBP, MD, TXT.",
        )

    _validate_magic_bytes(data, ext)

    # Always derive MIME from allowlisted extension; NEVER trust client Content-Type.
    _ = mime_type
    resolved_mime = EXT_MIME_FALLBACK[ext]
    key = f"{cleaned_subdir}/{uuid.uuid4().hex[:12]}{ext}"

    provider, endpoint, bucket, region, access_key, secret_key, public_base = (
        _get_s3_config()
    )
    if (
        provider in ("s3", "r2")
        and endpoint
        and bucket
        and access_key
        and secret_key
    ):
        target_url = f"{endpoint}/{bucket}/{key}"
        headers = _sign_s3_request(
            method="PUT",
            target_url=target_url,
            payload=data,
            region=region,
            access_key=access_key,
            secret_key=secret_key,
        )
        headers["Content-Type"] = resolved_mime
        try:
            with httpx.Client(timeout=30.0) as client:
                resp = client.put(target_url, content=data, headers=headers)
        except Exception as exc:
            logger.warning("S3/R2 upload failed: %s", exc)
            raise HTTPException(
                status_code=502,
                detail="Không thể kết nối kho lưu trữ S3/R2 để tải tệp",
            ) from exc

        if resp.status_code not in (200, 201, 204):
            raise HTTPException(
                status_code=502,
                detail=f"Kho lưu trữ S3/R2 trả về mã lỗi {resp.status_code}",
            )

        public_url = (
            f"{public_base}/{key}" if public_base else f"{endpoint}/{bucket}/{key}"
        )
        return StoredFileOut(
            file_url=public_url,
            file_name=safe_original_name,
            mime_type=resolved_mime,
            size_bytes=len(data),
            storage_provider=provider,
        )

    upload_root = get_upload_dir().resolve()
    dest = (upload_root / key).resolve()
    if not dest.is_relative_to(upload_root):
        raise HTTPException(status_code=400, detail="Đường dẫn lưu trữ không hợp lệ")

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)

    return StoredFileOut(
        file_url=f"/uploads/{key}",
        file_name=safe_original_name,
        mime_type=resolved_mime,
        size_bytes=len(data),
        storage_provider="local",
    )


def delete_stored_file(file_url: Optional[str]) -> None:
    if not file_url or not file_url.strip():
        return

    cleaned = file_url.strip()
    if cleaned.startswith("/uploads/"):
        if ".." in cleaned or "\\" in cleaned or "\x00" in cleaned:
            return
        rel = cleaned[len("/uploads/") :].lstrip("/")
        if not rel:
            return
        upload_root = get_upload_dir().resolve()
        phys_diag_root = (upload_root / "phys_diag").resolve()
        resolved = (upload_root / rel).resolve()
        if not resolved.is_relative_to(upload_root):
            return
        # Never allow deleting bundled physics diagram assets (checked after resolve() to block // or /./)
        if resolved == phys_diag_root or resolved.is_relative_to(phys_diag_root):
            return
        if resolved.is_file():
            try:
                resolved.unlink()
            except OSError:
                pass
        return

    provider, endpoint, bucket, region, access_key, secret_key, public_base = (
        _get_s3_config()
    )
    if not (endpoint and bucket and access_key and secret_key):
        return

    key: Optional[str] = None
    if public_base and cleaned.startswith(public_base + "/"):
        key = cleaned[len(public_base) + 1 :]
    elif cleaned.startswith(f"{endpoint}/{bucket}/"):
        key = cleaned[len(f"{endpoint}/{bucket}/") :]
    if not key or ".." in key or "\\" in key or key.startswith("/"):
        return

    target_url = f"{endpoint}/{bucket}/{key}"
    headers = _sign_s3_request(
        method="DELETE",
        target_url=target_url,
        payload=b"",
        region=region,
        access_key=access_key,
        secret_key=secret_key,
    )
    try:
        with httpx.Client(timeout=15.0) as client:
            client.delete(target_url, headers=headers)
    except Exception as exc:
        logger.warning("Failed to delete object %s from %s: %s", key, provider, exc)
