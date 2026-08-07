def test_get_delivery_partners_without_token(client):
    response = client.get("/delivery/partners")
    assert response.status_code == 401


def test_register_delivery_partner_without_token(client):
    response = client.post(
        "/delivery/partners",
        json={}
    )
    assert response.status_code == 401


def test_assign_delivery_without_token(client):
    response = client.post(
        "/delivery",
        json={}
    )
    assert response.status_code == 401
