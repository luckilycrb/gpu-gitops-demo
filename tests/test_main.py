from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "GPU GitOps Demo"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_gpu_mock_data():
    response = client.get("/api/v1/gpu")
    assert response.status_code == 200
    data = response.json()
    assert data["gpu"] == "NVIDIA H100"
    assert data["source"] == "mock"
    assert 0 <= data["temperature_c"] <= 100
    assert 0 <= data["utilization_percent"] <= 100
