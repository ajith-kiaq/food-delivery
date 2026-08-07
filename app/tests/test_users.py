def test_get_current_user_without_token(client):
    """
    Should return 403/401 if no token is provided.
    """
    response = client.get("/users/me")

    assert response.status_code in [401, 403]


def test_get_all_users_without_token(client):
    """
    Should return 403/401 if no token is provided.
    """
    response = client.get("/users")

    assert response.status_code in [401, 403]


def test_get_user_by_invalid_id_without_token(client):
    """
    Should return 403/401 if no token is provided.
    """
    response = client.get("/users/999")

    assert response.status_code in [401, 403]