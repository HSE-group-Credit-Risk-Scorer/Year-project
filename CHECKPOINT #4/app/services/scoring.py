from app.schemas.loan import Loan
from app.schemas.prediction import Score
import joblib
from pathlib import Path
import pandas as pd

model = None
MODEL_VERSION = "logreg-v1"

def load_model(path: str | Path) -> None:
    global model
    model = joblib.load(path)

def model_ready() -> bool:
    return model is not None


def predict(loan: Loan) -> Score:
    """Вернуть вероятность класса 1 для одной строки и версию пайплайна."""
    X = pd.DataFrame([loan.model_dump()])
    probability = model.predict_proba(X)[0,1]
    return Score(default_probability=probability, model_version = MODEL_VERSION)
