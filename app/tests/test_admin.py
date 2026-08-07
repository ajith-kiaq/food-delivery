def test_dashboard_without_token(client):
    response = client.get("/admin/dashboard")
    assert response.status_code == 401


def test_get_users_without_token(client):
    response = client.get("/admin/users")
    assert response.status_code == 401


def test_get_orders_without_token(client):
    response = client.get("/admin/orders")
    assert response.status_code == 401
