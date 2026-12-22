import os 
from fastapi.testclient import TestClient
from main import app 


client = TestClient()

def test_health_endpoint(app):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

