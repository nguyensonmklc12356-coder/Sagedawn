import os
import re
from pathlib import Path
from typing import Optional
from urllib.parse import urlsplit

from dotenv import load_dotenv
from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker

from .security import is_prod_like_env

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
load_dotenv(BASE_DIR.parent / ".env")

_SAFE_SCHEME_RE = re.compile(r"\A[a-z0-9+.-]{1,32}\Z")
_POSTGRES_SCHEMES = (
    ("postgres://", "postgresql+psycopg2://"),
    ("postgresql://", "postgresql+psycopg2://"),
    ("postgresql+psycopg2://", "postgresql+psycopg2://"),
    ("postgresql+psycopg://", "postgresql+psycopg://"),
)


def _extract_safe_scheme(url: str) -> str:
    """Return a safe lowercase URL scheme token, or '<invalid>' to avoid echoing secrets."""
    if "://" not in url:
        return "<invalid>"
    candidate = url.split("://", 1)[0].lower()
    if _SAFE_SCHEME_RE.match(candidate):
        return candidate
    return "<invalid>"


def validate_and_normalize_database_url(
    raw_url: Optional[str],
    *,
    prod_like: Optional[bool] = None,
) -> str:
    """Validate and normalize DATABASE_URL, failing fast without leaking URL contents."""
    if prod_like is None:
        prod_like = is_prod_like_env()

    if raw_url is None or not raw_url.strip():
        if prod_like:
            raise RuntimeError(
                "DATABASE_URL must be explicitly configured in production-like environments "
                "(PostgreSQL URL required)."
            )
        return f"sqlite:///{(BASE_DIR / 'sagedawn.db').as_posix()}"

    url = raw_url.strip()
    lower = url.lower()

    if lower.startswith("sqlite:"):
        if prod_like:
            raise RuntimeError(
                "SQLite DATABASE_URL is not permitted in production-like environments; "
                "configure a PostgreSQL DATABASE_URL."
            )
        if lower.startswith("sqlite://"):
            return "sqlite://" + url[len("sqlite://"):]
        raise RuntimeError(
            "Invalid SQLite DATABASE_URL format; expected sqlite:///path or sqlite:///:memory:."
        )

    for prefix, normalized_prefix in _POSTGRES_SCHEMES:
        if lower.startswith(prefix):
            normalized = normalized_prefix + url[len(prefix):]
            try:
                parsed = urlsplit(normalized)
                hostname = parsed.hostname
                _ = parsed.port
                db_name = parsed.path.lstrip("/")
            except ValueError:
                raise RuntimeError(
                    "Invalid PostgreSQL DATABASE_URL: malformed URL or invalid port; "
                    "hostname and database name are required."
                ) from None
            if not hostname or not hostname.strip() or not db_name or not db_name.strip():
                raise RuntimeError(
                    "Invalid PostgreSQL DATABASE_URL: hostname and database name are required."
                )
            return normalized

    raise RuntimeError(
        f"Unsupported DATABASE_URL scheme '{_extract_safe_scheme(url)}'. "
        "Expected PostgreSQL (postgresql://, postgres://, postgresql+psycopg2://, "
        "postgresql+psycopg://) or SQLite (development/test only)."
    )


def validate_database_config() -> str:
    """Validate and return the configured DATABASE_URL from the environment."""
    return validate_and_normalize_database_url(os.getenv("DATABASE_URL"))


def normalize_database_url(raw_url: str) -> str:
    """Normalize a database URL using non-production rules for backward compatibility."""
    return validate_and_normalize_database_url(raw_url, prod_like=False)


DATABASE_URL = validate_database_config()

is_sqlite = DATABASE_URL.lower().startswith("sqlite")
connect_args = {"check_same_thread": False} if is_sqlite else {"connect_timeout": 10}
engine_kwargs = {"connect_args": connect_args, "future": True}
if not is_sqlite:
    engine_kwargs["pool_pre_ping"] = True
    engine_kwargs["pool_recycle"] = 300

engine = create_engine(DATABASE_URL, **engine_kwargs)

if is_sqlite:
    @event.listens_for(engine, "connect")
    def _set_sqlite_pragma(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
