from fastapi import FastAPI, status
from pydantic import BaseModel, Field, ConfigDict

app = FastAPI(title="TODO API")

todos = []

class TodoCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title : str = Field(min_length=1, max_length=100)
    completed : bool = False


@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = {"id" : len(todos) + 1, **todo.model_dump()}
    todos.append(new_todo)
    return new_todo
    

@app.get("/todos")
def get_todos():
    return todos


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "Welcome to Todo API", "version": "1.0"}

