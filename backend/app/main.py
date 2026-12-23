import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from sqlalchemy import inspect as sa_inspect, text as sa_text
from .database import BASE_DIR, Base, SessionLocal, engine
from .routers import admin, auth, community, exams, geometry, lessons, simulations, subjects, users
from .seed import seed_database
from .services.auth_service import validate_production_security


def _is_truthy(val: str) -> bool:
    return val.strip().lower() in ("true", "1", "yes", "on")


def _ensure_admin_columns() -> None:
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
    except Exception:
        pass


@asynccontextmanager
async def lifespan(_app: FastAPI):
    validate_production_security()
    if _is_truthy(os.getenv("AUTO_CREATE_TABLES", "true")):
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

cors_origins_raw = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173",
)
cors_origins = [o.strip() for o in cors_origins_raw.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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
