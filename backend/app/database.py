import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
load_dotenv(BASE_DIR.parent / ".env")


def normalize_database_url(raw_url: str) -> str:
    url = (raw_url or "").strip()
    if not url:
        return f"sqlite:///{(BASE_DIR / 'sagedawn.db').as_posix()}"
    lower = url.lower()
    if lower.startswith("postgres://"):
        return "postgresql+psycopg2://" + url[len("postgres://"):]
    if lower.startswith("postgresql://") and not lower.startswith("postgresql+"):
        return "postgresql+psycopg2://" + url[len("postgresql://"):]
    if lower.startswith("sqlite://"):
        return "sqlite://" + url[len("sqlite://"):]
    return url


DATABASE_URL = normalize_database_url(
    os.getenv("DATABASE_URL", f"sqlite:///{(BASE_DIR / 'sagedawn.db').as_posix()}")
)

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
