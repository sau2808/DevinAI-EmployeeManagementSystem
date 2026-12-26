from fastapi.testclient import TestClient

from main import app


def test_welcome():
    client = TestClient(app)
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Employee Management System!"}
