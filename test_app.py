from app import app


def test_home_status_code():
    response = app.test_client().get("/")
    assert response.status_code == 200


def test_empty_task_is_rejected_without_database():
    response = app.test_client().post("/tasks", json={"title": "  "})
    assert response.status_code == 400
