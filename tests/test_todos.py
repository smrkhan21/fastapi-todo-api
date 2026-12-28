import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.service import todos

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_todos():
    todos.clear()


def test_create_todo_returns_201():
    response = client.post("/todos", json={"title": "Hello Sameer"})

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Hello Sameer"
    assert data["completed"] == False


def test_get_missing_todo_returns_404():
    response = client.get("/todos/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


def test_blank_title_returns_422():
    response = client.post("/todos", json={"title": "  "})
    assert response.status_code == 422


def test_filter_completed_todos():
    client.post("/todos", json={"title": "Learn FastAPI", "completed": True})
    client.post("/todos", json={"title": "Buy milk", "completed": False})

    response = client.get("/todos?completed=true")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Learn FastAPI"


def test_update_todo_changes_title_and_completed():
    todo_id = client.post("/todos", json={"title": "Old title"}).json()["id"]

    response = client.put(
        f"/todos/{todo_id}", json={"title": "New title", "completed": True}
    )

    assert response.status_code == 200
    assert response.json() == {"id": todo_id, "title": "New title", "completed": True}


def test_delete_todo_removes_it():
    todo_id = client.post("/todos", json={"title": "Buy milk"}).json()["id"]

    delete_response = client.delete(f"/todos/{todo_id}")
    get_response = client.get(f"/todos/{todo_id}")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


def test_update_missing_todo_returns_404():
    todo_id = 999

    response = client.put(
        f"/todos/{todo_id}", json={"title": "New title", "completed": True}
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


def test_delete_missing_todo_returns_404():
    todo_id = 999

    delete_response = client.delete(f"/todos/{todo_id}")
    get_response = client.get(f"/todos/{todo_id}")

    assert delete_response.status_code == 404
    assert get_response.status_code == 404
