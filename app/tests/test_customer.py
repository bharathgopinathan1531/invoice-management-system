from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_customer():

    response = client.post(
        "/api/v1/customers",
        json={
            "name": "Bharath",
            "email": "customer99991@gmail.com"
        }
    )

    assert response.status_code in [200, 201]


def test_get_customers():

    response = client.get("/api/v1/customers")

    assert response.status_code == 200