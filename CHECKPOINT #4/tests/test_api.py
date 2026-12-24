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
