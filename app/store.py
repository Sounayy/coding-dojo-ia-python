from app.schemas import Todo


class InMemoryTodoStore:
    def __init__(self) -> None:
        self._items: dict[int, Todo] = {}
        self._next_id: int = 1

    def list_all(self) -> list[Todo]:
        return list(self._items.values())

    def clear(self) -> None:
        self._items.clear()
        self._next_id = 1

    def add(self, title: str, completed: bool) -> Todo:
        todo = Todo(id=self._next_id, title=title, completed=completed)
        self._items[todo.id] = todo
        self._next_id += 1
        return todo

store = InMemoryTodoStore()


def seed(target: InMemoryTodoStore) -> None:
    target.clear()
    target._add("Apprendre FastAPI", False)
    target._add("Faire le coding dojo", True)
