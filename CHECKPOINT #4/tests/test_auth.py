from datetime import datetime, timedelta, timezone

import jwt
import pytest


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


@pytest.mark.parametrize("kind", ["invalid", "expired", "no_exp", "other_user"])
def test_delete_rejects_invalid_tokens(client, monkeypatch, kind):
    secret = "test-secret-32-characters-long!!"
    monkeypatch.setenv("API_USER", "reviewer")
    monkeypatch.setenv("JWT_SECRET", secret)
    now = datetime.now(timezone.utc)
    payload = {"sub": "reviewer", "exp": now + timedelta(minutes=5)}
    if kind == "expired":
        payload["exp"] = now - timedelta(minutes=1)
    elif kind == "no_exp":
        del payload["exp"]
    elif kind == "other_user":
        payload["sub"] = "someone_else"
    token = "not-a-token" if kind == "invalid" else jwt.encode(payload, secret, algorithm="HS256")
    assert client.delete("/history/1", headers={"Authorization": f"Bearer {token}"}).status_code == 401
