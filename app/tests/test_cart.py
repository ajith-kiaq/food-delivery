from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_cart():
    """
    Get cart without authentication.
    """
    response = client.get("/cart")
    assert response.status_code == 401


def test_add_cart_invalid_data():
    """
    Endpoint is protected.
    Authentication is checked before request validation,
    so 401 is the expected response.
    """
    response = client.post(
        "/cart",
        json={}
    )

    assert response.status_code == 401


def test_get_cart_without_token():
    """
    Get cart without JWT token.
    """
    response = client.get("/cart")
    assert response.status_code == 401


def test_add_cart_without_token():
    """
    Add cart without JWT token.
    """
    response = client.post(
        "/cart",
        json={
            "menu_id": 1,
            "quantity": 1
        }
    )

    assert response.status_code == 401


def test_clear_cart_without_token():
    """
    Clear cart without JWT token.
    """
    response = client.delete("/cart/clear")
    assert response.status_code == 401