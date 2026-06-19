from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_pay_invoice():

    response = client.post(
        "/api/v1/payments/pay/2",
        json={
            "amount": 1000,
            "payment_method": "UPI"
        }
    )

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.json)
    
    assert response.status_code == 200


def test_get_payments():

    response = client.get("/api/v1/payments")

    assert response.status_code == 200