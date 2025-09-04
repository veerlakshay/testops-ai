from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import User
from app.security import get_password_hash


def test_register_and_login(monkeypatch):
    client = TestClient(app)

    # Ensure a clean user
    db = SessionLocal()
    db.query(User).filter(User.email == "t@example.com").delete()
    db.commit()
    db.close()

    r = client.post("/api/v1/auth/register", json={"email": "t@example.com", "password": "secret"})
    assert r.status_code == 200
    r = client.post(
        "/api/v1/auth/login",
        data={"username": "t@example.com", "password": "secret"},
        headers={"content-type": "application/x-www-form-urlencoded"},
    )
    assert r.status_code == 200
    token = r.json()["access_token"]
    assert token

