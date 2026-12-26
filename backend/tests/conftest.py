import os
import shutil
import sys
import tempfile
import uuid
from pathlib import Path
from typing import Dict, Generator

import pytest
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = BACKEND_DIR.parent

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# Create an isolated temporary SQLite database and uploads directory
# BEFORE importing app.database / app.main so workspace sagedawn.db is untouched.
_TEST_TMP_DIR = Path(tempfile.mkdtemp(prefix="sagedawn_pytest_"))
_TEST_DB_PATH = _TEST_TMP_DIR / "test_sagedawn.db"
_TEST_UPLOAD_DIR = _TEST_TMP_DIR / "uploads"
_TEST_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

os.environ["APP_ENV"] = "development"
os.environ["DATABASE_URL"] = f"sqlite:///{_TEST_DB_PATH.as_posix()}"
os.environ["AUTO_CREATE_TABLES"] = "true"
os.environ["UPLOAD_DIR"] = str(_TEST_UPLOAD_DIR)
os.environ["DEV_AUTH_ENABLED"] = "true"
os.environ["GOOGLE_CLIENT_ID"] = ""
os.environ["GOOGLE_CLIENT_SECRET"] = ""
os.environ["JWT_SECRET_KEY"] = "pytest-secret-key-for-hs256-milestone1-verification"
os.environ["JWT_ALGORITHM"] = "HS256"
os.environ["ACCESS_TOKEN_EXPIRE_MINUTES"] = "30"
os.environ["REFRESH_TOKEN_EXPIRE_DAYS"] = "7"

from app.database import SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture(scope="session")
def test_tmp_dir() -> Path:
    return _TEST_TMP_DIR


@pytest.fixture(scope="session")
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture(scope="session")
def backend_dir() -> Path:
    return BACKEND_DIR


@pytest.fixture(scope="session")
def client() -> Generator[TestClient, None, None]:
    with TestClient(app) as test_client:
        yield test_client
    engine.dispose()
    shutil.rmtree(_TEST_TMP_DIR, ignore_errors=True)


@pytest.fixture()
def db_session(client: TestClient):
    """Yields a SQLAlchemy session bound to the isolated test DB."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def _isolate_rate_limits_and_cookies(request):
    from app.security import reset_rate_limits

    reset_rate_limits()
    yield
    if "client" in request.fixturenames:
        request.getfixturevalue("client").cookies.clear()
    reset_rate_limits()


@pytest.fixture()
def guest_headers() -> Dict[str, str]:
    """Unique guest X-Client-Session UUID header per test."""
    return {"X-Client-Session": str(uuid.uuid4())}


def dev_login_user(
    client: TestClient,
    email: str = "student@sagedawn.local",
    full_name: str = "Học sinh Test",
    role: str = "student",
    grade: int = 12,
    extra_headers: Dict[str, str] | None = None,
) -> dict:
    payload = {
        "email": email,
        "full_name": full_name,
        "role": role,
        "grade": grade,
    }
    resp = client.post("/api/auth/dev-login", json=payload, headers=extra_headers or {})
    assert resp.status_code == 200, f"dev-login failed: {resp.status_code} {resp.text}"
    return resp.json()


@pytest.fixture()
def auth_headers(client: TestClient) -> Dict[str, str]:
    data = dev_login_user(client, email=f"tester-{uuid.uuid4().hex[:8]}@sagedawn.local")
    return {"Authorization": f"Bearer {data['access_token']}"}
