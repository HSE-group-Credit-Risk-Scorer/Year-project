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
    prediction = predicted.json()
    assert prediction["model_version"] == "logreg-v1"
    assert prediction["default_probability"] == pytest.approx(0.1239, abs=0.001)
    prediction_id = prediction["id"]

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
    assert client.delete(
        f"/history/{prediction_id}", headers={"Authorization": f"Bearer {token}"}
    ).status_code == 404

def test_history_pagination(client):
    response = client.get("/history?limit=10&offset=0")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_history_filter_and_pages(client):
    from app.db.history import save_prediction
    from app.db.session import get_db
    from app.schemas.prediction import Score

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)
    try:
        first = save_prediction(db, Score(default_probability=0.1, model_version="v1"))
        save_prediction(db, Score(default_probability=0.2, model_version="v2"))
        last = save_prediction(db, Score(default_probability=0.3, model_version="v1"))
        page1 = client.get("/history?model_version=v1&limit=1&offset=0").json()
        page2 = client.get("/history?model_version=v1&limit=1&offset=1").json()
        assert [row["id"] for row in page1] == [last.id]
        assert [row["id"] for row in page2] == [first.id]
    finally:
        db_generator.close()
