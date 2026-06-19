from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "bharath123",
            "email": "test@gmail.com",
            "password": "123456",
            "role":"User"
        }
    )

    assert response.status_code in [200, 201]


def test_login():
    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "bharath123@gmail.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200