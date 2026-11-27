import os
from fastapi.testclient import TestClient

os.environ["APP_ENV"] = "testing"
os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg://test:test@localhost:5432/test_db"
)


from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "application" in data
    assert "version" in data


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_swagger_documentation():
    response = client.get("/docs")
    assert response.status_code == 200



