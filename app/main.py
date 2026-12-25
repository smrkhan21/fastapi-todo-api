from itertools import count

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="TODO API")

todos = []

counter = count(0)


class TodoCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False


@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = {"id": next(counter) + 1, **todo.model_dump()}
    todos.append(new_todo)
    return new_todo


@app.get("/todos")
def get_todos():
    return todos


@app.get("/todo/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "Welcome to Todo API", "version": "1.0"}
