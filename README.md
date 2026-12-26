# Employee Management System

Phase 2 adds a synchronous FastAPI employee API. SQLAlchemy creates the
employees table in a local SQLite file called `employees.db` at startup.
Records persist across restarts. Git ignores this file.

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

## Try the employee API

Open [Swagger UI](http://127.0.0.1:8000/docs), expand **POST /api/employees**,
select **Try it out**, paste this fictional example and click **Execute**.

```json
{
  "employee_name": "Mira Example",
  "email": "mira@example.com",
  "department": "Engineering",
  "designation": "Developer",
  "salary": 54000.25,
  "location": "Pune"
}
```

Use the generated `employee_id` from the response in the path for later
requests. For PUT, send all six fields above with the desired changes.
For example, change the location to Delhi and use GET to verify the update.

| Method | Path | Success |
| --- | --- | --- |
| POST | `/api/employees` | 201 with the new employee |
| GET | `/api/employees` | 200 with a list ordered by ID |
| GET | `/api/employees/{employee_id}` | 200 with one employee |
| PUT | `/api/employees/{employee_id}` | 200 with the updated employee |
| DELETE | `/api/employees/{employee_id}` | 204 with an empty body |

Text fields must contain a non-space character. Email addresses must be valid
and unique regardless of capitalization. Salary must be positive with up to
10 whole digits and two decimal places. Responses show salary as a decimal
string such as `"54000.25"`.

Invalid inputs return 422, duplicate emails return 409 and missing employees
return 404. Press Ctrl+C in the terminal to stop the server.

## Run the tests

With the virtual environment active, run the following command.

```bash
python -m pytest
```

FastAPI's test client sends requests directly to the app, so Uvicorn can
be stopped. Employee tests use a separate temporary SQLite file per test.

## Project structure

| Path | Purpose |
| --- | --- |
| `main.py` | Creates tables, registers the employee router and serves the welcome endpoint. |
| `config/database.py` | Sets the database path and opens a session for each request. |
| `models/employee_model.py` | Defines the employees table and unique email constraint. |
| `schemas/employee_schema.py` | Validates requests and describes responses using Pydantic. |
| `services/employee_service.py` | Reads and writes employees and handles missing IDs and duplicate emails. |
| `routers/employee_router.py` | Maps HTTP requests to service functions. |
| `tests/` | Checks the welcome route and employee API with Pytest. |
| `requirements.txt` | Lists application and test dependencies. Python includes SQLite support. |
