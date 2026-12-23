from fastapi.testclient import TestClient
from main import app, generate_recommendations, UserProfile

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_recommendation_valid():
    payload = {
        "name": "Sampath",
        "email": "gsksd64@gmail.com",
        "interest": "genai",
        "budget": 5000.0
    }
    response = client.post("/recommend", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Sampath"
    assert data["email"] == "gsksd64@gmail.com"
    assert data["budget"] == 5000.0
    assert len(data["recommended_resources"]) > 0
    assert len(data["roadmap"]) == 5
    assert "api_experimentation" in data["budget_breakdown"]

def test_recommendation_negative_budget():
    payload = {
        "name": "Sampath",
        "email": "gsksd64@gmail.com",
        "interest": "genai",
        "budget": -100.0
    }
    response = client.post("/recommend", json=payload)
    assert response.status_code == 400
