from sqlalchemy.exc import OperationalError

from app.api import forward
from app.schemas.loan import Loan


def test_info(client):
    response = client.get("/info")
    assert response.status_code == 200
    assert response.json()["dataset"] == "LendingClub"
    assert response.json()["model"] == "LogisticRegression"


def test_invalid_loan(client, loan):
    loan["term"] = 48
    response = client.post("/forward", json=loan)
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "term"]


def test_example_matches_schema(loan):
    assert set(loan) == set(Loan.model_fields)
    Loan.model_validate(loan)


def test_inverted_fico_range_is_not_saved(client, loan):
    loan.update(fico_range_low=750, fico_range_high=650)
    assert client.post("/forward", json=loan).status_code == 422
    assert client.get("/history").json() == []


def test_forward_returns_503_when_database_unavailable(client, loan, monkeypatch):
    def fail_to_save(db, score):
        raise OperationalError("INSERT", None, OSError("Database unavailable"))

    monkeypatch.setattr(forward, "save_prediction", fail_to_save)
    response = client.post("/forward", json=loan)
    assert response.status_code == 503
    assert response.json() == {"detail": "База данных недоступна"}
