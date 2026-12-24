import pytest


@pytest.mark.parametrize("query", ["limit=0", "limit=101", "offset=-1"])
def test_invalid_pagination(client, query):
    assert client.get(f"/history?{query}").status_code == 422

def test_delete_prediction(client, loan, monkeypatch):
    monkeypatch.setenv("API_USER", "reviewer")
    monkeypatch.setenv("API_PASSWORD", "secret")
    monkeypatch.setenv("JWT_SECRET", "test-secret-32-characters-long!!")

    predicted = client.post("/forward", json=loan)
    assert predicted.status_code == 201
    prediction_id = predicted.json()["id"]

    token_response = client.post(
        "/auth/token",
        json={
            "username": "reviewer",
            "password": "secret",
        },
    )
    token = token_response.json()["access_token"]

    response = client.delete(
        f"/history/{prediction_id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["id"] == prediction_id

def test_history_pagination(client):
    response = client.get("/history?limit=10&offset=0")

    assert response.status_code == 200
    assert isinstance(response.json(), list)