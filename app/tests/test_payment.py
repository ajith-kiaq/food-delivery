def test_get_payments_without_token(client):
    response = client.get("/payment")
    assert response.status_code == 401


def test_create_payment_without_token(client):
    response = client.post(
        "/payment",
        json={}
    )
    assert response.status_code == 401


def test_get_invalid_payment_without_token(client):
    response = client.get("/payment/9999")
    assert response.status_code == 401

