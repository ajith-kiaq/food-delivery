def test_get_reviews(client):
    response = client.get("/reviews/restaurant/1")
    assert response.status_code == 200


def test_create_review_without_token(client):
    response = client.post(
        "/reviews",
        json={}
    )
    assert response.status_code == 401


def test_delete_review_without_token(client):
    response = client.delete("/reviews/9999")
    assert response.status_code == 401

