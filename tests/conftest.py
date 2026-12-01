import os, tempfile
db_fd, db_path = tempfile.mkstemp(suffix=".db")
os.close(db_fd)
os.environ["DATABASE_URL"] = f"sqlite:///{db_path}"
os.environ["API_KEY"] = "support-test-api-key"
os.environ["JWT_SECRET"] = "support-test-secret-with-at-least-32-characters"
os.environ["ADMIN_USER"] = "support-test-admin"
os.environ["ADMIN_PASS"] = "support-test-strong-passphrase"

import pytest
from src.database import init_db
init_db()

@pytest.fixture(scope="session", autouse=True)
def cleanup_db():
    yield
    try:
        os.remove(db_path)
    except OSError:
        pass
