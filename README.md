# Employee Management System

This beginner project uses Python and FastAPI. Phase 1 provides a single
welcome endpoint. The packages for employee data and business rules are
empty so you can learn the project structure first.

## Run locally

Use Python 3.10 or newer. Open a terminal in the project folder and create
a virtual environment to keep the project's dependencies separate.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, use these commands instead.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies and start the Uvicorn web server.

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

In `main:app`, `main` refers to the Python file and `app` is the FastAPI
object inside it. Open [the home page](http://127.0.0.1:8000/) to send
a `GET /` request. You should receive HTTP 200 and this JSON response.

```json
{"message": "Welcome to the Employee Management System!"}
```

You can also try the endpoint in [FastAPI's interactive docs](http://127.0.0.1:8000/docs).
Press Ctrl+C in the terminal to stop the server.

## Run the test

With the virtual environment active, run the following command.

```bash
python -m pytest
```

FastAPI's test client uses HTTPX2 to send a request directly to the app,
so the test runs even when Uvicorn is stopped.

## Project structure

| Path | Purpose |
| --- | --- |
| `main.py` | Creates the FastAPI app and maps `GET /` to the synchronous `welcome()` function. |
| `config/` | Will hold settings such as the SQLite database location. |
| `models/` | Will contain SQLAlchemy classes that describe database tables. |
| `schemas/` | Will contain Pydantic classes that validate incoming data and describe responses. |
| `services/` | Will contain the business rules that employee operations follow. |
| `routers/` | Will group related API routes as the application grows. |
| `tests/` | Holds automated checks that Pytest discovers and runs. |
| `__init__.py` | Marks each of the six folders as a Python package. These files can be empty. |
| `tests/test_main.py` | Checks the status code and exact JSON returned by the welcome route. |
| `requirements.txt` | Lists the libraries and version ranges that pip installs. Python includes SQLite support through `sqlite3`. |
| `.gitignore` | Keeps local files such as the virtual environment and Python caches out of Git. |
| `README.md` | Explains how to run and test the project and where each part belongs. |
