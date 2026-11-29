from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the Python CI/CD Demo!"
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }

    def test_create_task():
        response = client.post(
            "/tasks",
            json={
                "title": "Learn CI/CD",
                "description": "Build my first pipeline"
            }
        )

        assert response.status_code == 201
        assert response.json()["title"] == "Learn CI/CD"
        assert response.json()["completed"] is False

    def test_get_tasks():
        response = client.get("/tasks")

        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_get_nonexistent_task():
        response = client.get("/tasks/999")

        assert response.status_code == 404

    def test_create_task_invalid_title():
        response = client.post(
            "/tasks",
            json={
                "title": "",
                "description": "Invalid task"
            }
        )

        assert response.status_code == 422
