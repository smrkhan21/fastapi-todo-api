# FastAPI Todo API

A REST API for managing todos, built with FastAPI and Pydantic.

## Features

- Create, read, update and delete todos
- Filter todos by completion status and search by title
- Input validation: blank titles and titles over 100 characters are rejected
- Response models that control which fields clients receive
- Consistent `404` responses for missing todos
- Automated tests with Pytest

## Tech stack

- Python 3.14
- FastAPI
- Pydantic
- Pytest
- Ruff (formatting and linting)

## Project structure

```
fastapi-todo-api/
├── app/
│   ├── main.py       # Creates the app and registers the router
│   ├── router.py     # HTTP layer: paths, status codes, 404 handling
│   ├── schemas.py    # Request and response models
│   └── service.py    # Todo logic and in-memory storage
├── tests/
│   └── test_todos.py
├── requirements.txt
└── requirements-dev.txt
```

The service layer knows nothing about HTTP. Storage can later move to a database with few changes to the router.

## Run locally

These commands are for Windows PowerShell.

```powershell
git clone https://github.com/smrkhan21/fastapi-todo-api.git
cd fastapi-todo-api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
fastapi dev app/main.py
```

The API runs at http://127.0.0.1:8000. Interactive documentation is at http://127.0.0.1:8000/docs.

## API endpoints

| Method | Path | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/` | Welcome message | 200 | |
| GET | `/health` | Health check | 200 | |
| POST | `/todos` | Create a todo | 201 | 422 |
| GET | `/todos` | List todos | 200 | 422 |
| GET | `/todos/{todo_id}` | Get one todo | 200 | 404, 422 |
| PUT | `/todos/{todo_id}` | Replace a todo | 200 | 404, 422 |
| DELETE | `/todos/{todo_id}` | Delete a todo | 204 | 404, 422 |

`GET /todos` accepts two optional query parameters, which can be combined:

- `completed`: `true` or `false`
- `search`: text to find in the title, ignoring case

Example request:

```http
POST /todos
Content-Type: application/json

{"title": "Learn FastAPI", "completed": false}
```

Example response:

```json
{"id": 1, "title": "Learn FastAPI", "completed": false}
```

`PUT` replaces the whole todo. If `completed` is left out, it is reset to `false`.

## Run tests

```powershell
python -m pytest -v
```

## Limitations

- Todos are stored in memory, so they are lost when the server restarts.
- Each server process has its own list, so the API must run as a single process.
- There is no authentication.
