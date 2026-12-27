
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Welcome to SentinelAI"
    assert data["status"] == "online"
    assert data["version"] == "0.1.0"
    assert data["environment"] == "development"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "sentinelai-backend"
    assert data["version"] == "0.1.0"


def test_invalid_endpoint():
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404
