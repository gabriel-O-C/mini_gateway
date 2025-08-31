import pytest

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_charge_payment_success():
    payload = {"amount": "100.00", "currency": "USD"}
    response = client.post("/charge", json=payload)

    assert response.status_code == 200
    data =  response.json()

    assert data["status"] == "captured"
    assert "id" in data
    assert data["amount"] == "100.00"
    assert data["currency"] == "USD"


def test_charge_invalid_amount():
    payload = {"amount": "-10", "currency": "USD"}
    response = client.post("/charge", json=payload)

    assert response.status_code == 422
