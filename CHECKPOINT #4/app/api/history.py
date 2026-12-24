from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy.orm import Session

from app.api.auth import require_user
from app.db.history import delete_prediction, list_predictions
from app.db.session import get_db
from app.schemas.prediction import Deleted, Prediction

router = APIRouter(prefix="/history", tags=["История"])


@router.get("", summary="Получить страницу истории прогнозов")
def history(
    db: Session = Depends(get_db),
    model_version: Annotated[str | None, Query(min_length=1)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Prediction]:
    return list_predictions(db, model_version, limit, offset)


@router.delete(
    "/{prediction_id}",
    summary="Удалить один прогноз",
    dependencies=[Depends(require_user)],
    responses={
        401: {"description": "JWT отсутствует или недействителен"},
        404: {"description": "Прогноз не найден"},
    },
)
def remove_prediction(
    prediction_id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)
) -> Deleted:
    if not delete_prediction(db, prediction_id):
        raise HTTPException(status_code=404, detail="Прогноз не найден")
    return Deleted(id=prediction_id)
