from itertools import count

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="TODO API")

todos = []

counter = count(1)


class TodoCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False


class TodoResponse(BaseModel):
    id: int
    title: str
    completed: bool


@app.post("/todos", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = {"id": next(counter), **todo.model_dump()}
    todos.append(new_todo)
    return new_todo


@app.get("/todos", response_model=list[TodoResponse])
def get_todos(search: str | None = None, completed: bool | None = None):
    result = todos
    if search is not None:
        result = [todo for todo in result if search.lower() in todo["title"].lower()]
    if completed is not None:
        result = [todo for todo in result if todo["completed"] == completed]

    return result


@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    todo = find_todo(todo_id)
    return todo


@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, data: TodoCreate):
    todo = find_todo(todo_id)
    todo.update(data.model_dump())
    return todo


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    todo = find_todo(todo_id)
    todos.remove(todo)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "Welcome to Todo API", "version": "1.0"}


def find_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo

    raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Todo not found")
