import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from config.database import Base, get_db
from main import app

URL = "/api/employees"
EMPLOYEE = {
    "employee_name": "Mira Example",
    "email": "mira@example.com",
    "department": "Engineering",
    "designation": "Developer",
    "salary": "54000.25",
    "location": "Pune",
}


@pytest.fixture
def client(tmp_path):
    # Give each test a fresh SQLite file and route every request to it.
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    Base.metadata.create_all(engine)

    def get_test_db():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_db] = get_test_db
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db)
        engine.dispose()


def test_employee_lifecycle(client):
    assert client.get(URL).json() == []
    response = client.post(URL, json=EMPLOYEE)
    assert response.status_code == 201
    employee_id = response.json()["employee_id"]
    assert employee_id > 0
    employee = {**EMPLOYEE, "employee_id": employee_id}
    assert response.json() == employee
    assert client.get(URL).json() == [employee]

    path = f"{URL}/{employee_id}"
    assert client.get(path).json() == employee
    changes = {**EMPLOYEE, "location": "Delhi", "salary": 56000}
    updated = client.put(path, json=changes)
    assert updated.status_code == 200
    assert updated.json() == {**employee, "location": "Delhi", "salary": "56000.00"}
    assert client.get(path).json() == updated.json()

    deleted = client.delete(path)
    assert deleted.status_code == 204
    assert deleted.content == b""
    assert client.get(path).status_code == 404
    assert client.get(URL).json() == []


def test_duplicate_email_preserves_records(client):
    first = client.post(URL, json=EMPLOYEE).json()
    duplicate = {**EMPLOYEE, "email": "MIRA@example.com"}
    assert client.post(URL, json=duplicate).status_code == 409

    other = {**EMPLOYEE, "employee_name": "Jay Example", "email": "jay@example.com"}
    second = client.post(URL, json=other).json()
    path = f"{URL}/{second['employee_id']}"
    assert client.put(path, json=duplicate).status_code == 409
    assert client.get(URL).json() == [first, second]


def test_missing_employee(client):
    path = f"{URL}/42"
    assert client.get(path).status_code == 404
    assert client.put(path, json=EMPLOYEE).status_code == 404
    assert client.delete(path).status_code == 404


@pytest.mark.parametrize("employee_id", ["abc", 0, -1, 2**63])
def test_invalid_id(client, employee_id):
    assert client.get(f"{URL}/{employee_id}").status_code == 422


@pytest.mark.parametrize(
    "invalid",
    [
        {"employee_name": "  "},
        {"email": "invalid"},
        {"department": ""},
        {"designation": " "},
        {"salary": 0},
        {"salary": -1},
        {"salary": "1.234"},
        {"location": None},
        {"employee_id": 123},
    ],
)
def test_invalid_details(client, invalid):
    assert client.post(URL, json={**EMPLOYEE, **invalid}).status_code == 422
    assert client.get(URL).json() == []


def test_put_requires_all_fields(client):
    employee = client.post(URL, json=EMPLOYEE).json()
    path = f"{URL}/{employee['employee_id']}"
    assert client.put(path, json={"location": "Delhi"}).status_code == 422
    assert client.get(path).json() == employee
