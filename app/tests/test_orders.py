def test_get_orders_without_token(client):
    response = client.get("/orders")
    assert response.status_code == 401


def test_place_order_without_token(client):
    response = client.post(
        "/orders",
        json={}
    )
    assert response.status_code == 401


def test_get_invalid_order_without_token(client):
    response = client.get("/orders/9999")
    assert response.status_code == 401

