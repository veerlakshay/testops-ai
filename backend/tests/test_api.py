from fastapi.testclient import TestClient
from app.main import app
from app.alembic_autorun import ensure_tables
from app.seed import seed
from app.db import SessionLocal


def setup_module(_m=None):  # type: ignore
    ensure_tables()
    db = SessionLocal()
    try:
        seed(db)
    finally:
        db.close()


def test_health_and_public_lists():
    client = TestClient(app)
    assert client.get("/health").status_code == 200
    assert client.get("/api/v1/suites").status_code == 200
    assert client.get("/api/v1/runs").status_code == 200
