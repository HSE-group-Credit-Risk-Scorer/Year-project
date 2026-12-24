def test_delete_requires_token(client):
    response = client.delete("/history/1")
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"

def test_token_success(client, monkeypatch):
    monkeypatch.setenv("API_USER", "reviewer")
    monkeypatch.setenv("API_PASSWORD", "secret")
    monkeypatch.setenv("JWT_SECRET", "test-secret-32-characters-long!!")

    response = client.post(
        "/auth/token",
        json={
            "username": "reviewer",
            "password": "secret",
        },
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]

def test_token_rejects_wrong_password(client, monkeypatch):
    monkeypatch.setenv("API_USER", "reviewer")
    monkeypatch.setenv("API_PASSWORD", "secret")
    monkeypatch.setenv("JWT_SECRET", "test-secret-32-characters-long!!")

    response = client.post(
        "/auth/token",
        json={
            "username": "reviewer",
            "password": "wrong",
        },
    )

    assert response.status_code == 401