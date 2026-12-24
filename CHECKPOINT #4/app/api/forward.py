from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import DBAPIError, InterfaceError, OperationalError, TimeoutError
from sqlalchemy.orm import Session

from app.db.history import save_prediction
from app.db.session import get_db
from app.schemas.loan import Loan
from app.schemas.prediction import Prediction
from app.services.scoring import predict

router = APIRouter(tags=["Скоринг"])


@router.post(
    "/forward",
    status_code=201,
    summary="Оценить кредит и сохранить прогноз",
    responses={503: {"description": "База данных недоступна"}},
)
def forward(loan: Loan, db: Session = Depends(get_db)) -> Prediction:
    score = predict(loan)
    try:
        return save_prediction(db, score)
    except (DBAPIError, TimeoutError) as exc:
        if isinstance(exc, DBAPIError) and not (
            exc.connection_invalidated or isinstance(exc, (InterfaceError, OperationalError))
        ):
            raise
        raise HTTPException(status_code=503, detail="База данных недоступна") from exc
