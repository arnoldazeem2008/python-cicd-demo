
def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the Python CI/CD Demo!"
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn CI/CD",
            "description": "Build my first pipeline"
        }
    )

    assert response.status_code == 201
    assert response.json()["id"] == 1
    assert response.json()["title"] == "Learn CI/CD"
    assert response.json()["completed"] is False


def test_get_tasks(client):
    client.post(
        "/tasks",
        json={"title": "First task"}
    )

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_single_task(client):
    client.post(
        "/tasks",
        json={"title": "Learn Python"}
    )

    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json()["title"] == "Learn Python"


def test_update_task(client):
    client.post(
        "/tasks",
        json={"title": "Old title"}
    )

    response = client.put(
        "/tasks/1",
        json={
            "title": "New title",
            "description": "Updated description",
            "completed": True
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "New title"
    assert response.json()["completed"] is True


def test_delete_task(client):
    client.post(
        "/tasks",
        json={"title": "Task to delete"}
    )

    response = client.delete("/tasks/1")

    assert response.status_code == 200

    get_response = client.get("/tasks/1")

    assert get_response.status_code == 404


def test_get_nonexistent_task(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404


def test_create_task_invalid_title(client):
    response = client.post(
        "/tasks",
        json={
            "title": "",
            "description": "Invalid task"
        }
    )

    assert response.status_code == 422
