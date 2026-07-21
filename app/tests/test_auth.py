def test_home(client):
    """
    Test Home API
    """

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Food Delivery Backend is Running Successfully!"
    }


def test_login_invalid_credentials(client):
    """
    Login should fail with invalid credentials.
    """

    response = client.post(
        "/auth/login",
        data={
            "username": "invalid@gmail.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code in [400, 401]


def test_register_missing_fields(client):
    """
    Registration should fail if required fields are missing.
    """

    response = client.post(
        "/users/register",
        json={}
    )

    assert response.status_code == 422
