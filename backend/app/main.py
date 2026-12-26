import logging
import os
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import inspect as sa_inspect, text as sa_text
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import Response

from .database import BASE_DIR, Base, SessionLocal, engine
from .routers import admin, auth, community, exams, geometry, lessons, simulations, subjects, users
from .security import (
    BodySizeLimitMiddleware,
    SecurityHeadersMiddleware,
    get_app_env_value,
    get_cors_origins,
)
from .seed import seed_database
from .services.auth_service import validate_production_security

logger = logging.getLogger("sagedawn.main")


def _is_truthy(val: str) -> bool:
    return val.strip().lower() in ("true", "1", "yes", "on")


def _ensure_admin_columns() -> None:
    """Legacy safety net for dev SQLite DBs created before Alembic 0006/0007."""
    try:
        insp = sa_inspect(engine)
        if not insp.has_table("users"):
            return
        cols = {c["name"] for c in insp.get_columns("users")}
        dt_type = "TIMESTAMP" if engine.dialect.name == "postgresql" else "DATETIME"
        with engine.begin() as conn:
            if "banned_at" not in cols:
                conn.execute(sa_text(f"ALTER TABLE users ADD COLUMN banned_at {dt_type}"))
            if "ban_reason" not in cols:
                conn.execute(sa_text("ALTER TABLE users ADD COLUMN ban_reason TEXT"))
            if "token_version" not in cols:
                conn.execute(sa_text("ALTER TABLE users ADD COLUMN token_version INTEGER NOT NULL DEFAULT 0"))
    except Exception:
        logger.warning("Failed to inspect/ensure legacy user columns", exc_info=True)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    validate_production_security()
    default_auto_create = "false" if get_app_env_value() == "production" else "true"
    if _is_truthy(os.getenv("AUTO_CREATE_TABLES", default_auto_create)):
        Base.metadata.create_all(bind=engine)
        _ensure_admin_columns()
    with SessionLocal() as db:
        seed_database(db, force=False)
    yield


app = FastAPI(
    title="Sagedawn API",
    version="2.1.0",
    description="Backend FastAPI cho nền tảng học tập, thi thử THPTQG & mô phỏng trực quan Sagedawn",
    lifespan=lifespan,
)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(_request: Request, exc: StarletteHTTPException):
    headers = dict(exc.headers or {})
    if exc.status_code in (204, 304):
        return Response(status_code=exc.status_code, headers=headers)
    content: dict[str, object] = {"detail": exc.detail}
    error_code = headers.get("X-Error-Code") or headers.get("x-error-code")
    if error_code:
        content["code"] = error_code
    return JSONResponse(status_code=exc.status_code, content=content, headers=headers)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    request_id = uuid.uuid4().hex[:12]
    logger.error(
        "Unhandled server error request_id=%s method=%s path=%s",
        request_id,
        request.method,
        request.url.path,
        exc_info=exc,
    )
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Lỗi hệ thống nội bộ. Vui lòng thử lại sau.",
            "code": "internal_error",
            "request_id": request_id,
        },
        headers={"X-Request-Id": request_id},
    )


cors_origins = get_cors_origins()

app.add_middleware(BodySizeLimitMiddleware)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=[
        "Authorization",
        "Content-Type",
        "X-Client-Session",
        "X-Client-Session-Id",
        "X-CSRF-Token",
        "X-Requested-With",
    ],
    expose_headers=[
        "Retry-After",
        "X-Error-Code",
        "X-Request-Id",
        "X-Total-Count",
    ],
)

upload_dir = Path(os.getenv("UPLOAD_DIR", (BASE_DIR / "uploads").as_posix()))
if not upload_dir.is_absolute():
    upload_dir = (BASE_DIR / upload_dir).resolve()
upload_dir.mkdir(parents=True, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=str(upload_dir)), name="uploads")

app.include_router(subjects.router)
app.include_router(lessons.router)
app.include_router(geometry.router)
app.include_router(simulations.router)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(exams.router)
app.include_router(community.router)
app.include_router(admin.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "sagedawn-backend"}
