from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.history import save_prediction
from app.db.session import get_db
from app.schemas.loan import Loan
from app.schemas.prediction import Prediction
from app.services.scoring import predict

router = APIRouter(tags=["Скоринг"])


@router.post("/forward", status_code=201, summary="Оценить кредит и сохранить прогноз")
def forward(loan: Loan, db: Session = Depends(get_db)) -> Prediction:
    score = predict(loan)
    return save_prediction(db, score)
