def test_get_all_restaurants(client):
    response = client.get("/restaurants")
    assert response.status_code == 200


def test_get_invalid_restaurant(client):
    response = client.get("/restaurants/9999")
    assert response.status_code == 404


def test_create_restaurant_without_token(client):
    response = client.post(
        "/restaurants",
        json={}
    )
    assert response.status_code == 401
