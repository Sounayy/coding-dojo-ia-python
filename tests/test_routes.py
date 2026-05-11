from app.main import app
from app.routes import get_store
from app.schemas import Todo


class _StubStore:
    def __init__(self, todos: list[Todo]):
        self._todos = todos

    def list_all(self) -> list[Todo]:
        return self._todos


def test_should_return_todos_as_json_when_todos_exist(client):
    # Given
    todo1 = Todo(id=1, title="Apprendre FastAPI", completed=False)
    todo2 = Todo(id=2, title="Faire le coding dojo", completed=True)
    app.dependency_overrides[get_store] = lambda: _StubStore([todo1, todo2])

    # When
    response = client.get("/todos")

    # Then
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/json")
    body = response.json()
    assert body[0]["id"] == 1
    assert body[0]["title"] == "Apprendre FastAPI"
    assert body[0]["completed"] is False
    assert body[1]["id"] == 2
    assert body[1]["title"] == "Faire le coding dojo"
    assert body[1]["completed"] is True


def test_should_return_empty_array_when_no_todos_exist(client):
    # Given
    app.dependency_overrides[get_store] = lambda: _StubStore([])

    # When
    response = client.get("/todos")

    # Then
    assert response.status_code == 200
    assert response.json() == []
