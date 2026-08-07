def test_get_all_menu(client):
    """
    Get all menu items.
    """
    response = client.get("/menu")
    assert response.status_code in [200, 401]


def test_get_menu_by_invalid_id(client):
    """
    Get menu item with invalid ID.
    """
    response = client.get("/menu/9999")
    assert response.status_code in [200, 404, 401]


def test_search_menu(client):
    """
    Search menu items.
    """
    response = client.get("/menu/search?name=pizza")
    assert response.status_code in [200, 401]
