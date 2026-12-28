from itertools import count

from app.schemas import TodoCreate

todos = []
counter = count(1)


def create_todo(data: TodoCreate):
    new_todo = {"id": next(counter), **data.model_dump()}
    todos.append(new_todo)
    return new_todo


def find_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    return None


def get_todos(search: str | None = None, completed: bool | None = None):
    result = todos
    if search is not None:
        result = [todo for todo in result if search.lower() in todo["title"].lower()]
    if completed is not None:
        result = [todo for todo in result if todo["completed"] == completed]

    return result


def get_todo(todo_id: int):
    todo = find_todo(todo_id)
    return todo


def update_todo(todo_id: int, data: TodoCreate):
    todo = find_todo(todo_id)
    todo.update(data.model_dump())
    return todo


def delete_todo(todo_id: int):
    todo = find_todo(todo_id)
    todos.remove(todo)
