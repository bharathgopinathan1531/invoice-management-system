from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_invoice():

    response = client.post(
        "/api/v1/invoices",
        json={
            "customer_id": 1,
            "tax": 100,
            "discount": 50,
            "due_date": "2026-07-01",
            "items": [
                {
                    "product_name": "Laptop",
                    "quantity": 1,
                    "price": 5000
                }
            ]
        }
    )

    assert response.status_code in [200, 201]


def test_get_invoice():

    response = client.get("/api/v1/invoices/1")

    assert response.status_code == 200