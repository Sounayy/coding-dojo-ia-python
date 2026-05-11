from fastapi import APIRouter, Depends

from app.schemas import Todo
from app.store import InMemoryTodoStore, store

router = APIRouter(prefix="/todos", tags=["todos"])


def get_store() -> InMemoryTodoStore:
    return store


@router.get("", response_model=list[Todo])
def get_all(todos: InMemoryTodoStore = Depends(get_store)) -> list[Todo]:
    return todos.list_all()
