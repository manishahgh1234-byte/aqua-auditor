from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_calculate_valid_request():
    payload = {
        "region": "Virginia",
        "tokens": 1000
    }
    response = client.post("/calculate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["region"] == "Virginia"
    assert data["tokens"] == 1000
    assert "water_ml" in data
    assert "water_liters" in data

def test_calculate_invalid_region():
    payload = {
        "region": "Unknown",
        "tokens": 1000
    }
    response = client.post("/calculate", json=payload)
    assert response.status_code == 422  # Unprocessable Entity (validation error)

def test_calculate_negative_tokens():
    payload = {
        "region": "Dublin",
        "tokens": -50
    }
    response = client.post("/calculate", json=payload)
    assert response.status_code == 422
