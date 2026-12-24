def test_delete_requires_token(client):
    response = client.delete("/history/1")
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"
