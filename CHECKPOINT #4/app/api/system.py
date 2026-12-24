from fastapi import APIRouter, Depends, Response
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.system import Health, ServiceInfo
from app.services import scoring

router = APIRouter(tags=["Сервис"])


@router.get("/info", summary="Назначение сервиса и модель")
def info() -> ServiceInfo:
    return ServiceInfo(
        purpose="Оценка вероятности списания кредита (Charged Off)",
        model="LogisticRegression",
        dataset="LendingClub",
        model_ready=scoring.model_ready(),
    )


@router.get(
    "/health",
    summary="Готовность БД и модели",
    responses={503: {"model": Health, "description": "БД или модель недоступна"}},
)
def health(response: Response, db: Session = Depends(get_db)) -> Health:
    try:
        database_ready = db.scalar(select(1)) == 1
    except SQLAlchemyError:
        database_ready = False
    model_ready = scoring.model_ready()
    if not (database_ready and model_ready):
        response.status_code = 503
    return Health(database_ready=database_ready, model_ready=model_ready)
