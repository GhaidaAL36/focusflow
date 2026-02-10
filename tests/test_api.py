import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def setup_function():
    # Clear tasks before each test
    client.delete("/tasks/clear")

def test_create_task():
    response = client.post("/tasks/", json={"title": "API Task"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "API Task"
    assert data["completed"] == False

def test_mark_complete():
    # Add a task first
    response = client.post("/tasks/", json={"title": "Complete API"})
    task_id = response.json()["id"]

    # Mark as completed
    response = client.put(f"/tasks/{task_id}/complete")
    assert response.status_code == 200
    data = response.json()
    assert data["completed"] == True

def test_get_today_tasks():
    client.post("/tasks/", json={"title": "Today API Task"})
    response = client.get("/tasks/today")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
