from fastapi import APIRouter, HTTPException, status

from app import service
from app.schemas import TodoCreate, TodoResponse

router = APIRouter(prefix="/todos", tags=["Todos"])


def get_todo_or_404(todo_id: int):
    todo = service.find_todo(todo_id)
    if todo is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(data: TodoCreate):
    return service.create_todo(data)


@router.get("", response_model=list[TodoResponse])
def get_todos(search: str | None = None, completed: bool | None = None):
    return service.get_todos(search, completed)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    return get_todo_or_404(todo_id)


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, data: TodoCreate):
    todo = get_todo_or_404(todo_id)
    return service.update_todo(todo, data)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    todo = get_todo_or_404(todo_id)
    return service.delete_todo(todo)
