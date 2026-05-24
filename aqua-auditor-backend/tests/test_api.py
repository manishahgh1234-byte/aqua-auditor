from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_healthz():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_regions():
    response = client.get("/regions")
    assert response.status_code == 200
    data = response.json()
    assert "regions" in data
    expected_regions = ["Bengaluru", "Virginia", "Dublin", "Oregon", "Frankfurt", "Singapore", "Tokyo", "Sydney"]
    for region in expected_regions:
        assert region in data["regions"]
