from sqlalchemy.orm import Session

from app.schemas.prediction import Prediction, Score
from app.db.models import PredictionORM

from sqlalchemy import delete, select



def save_prediction(db: Session, score: Score) -> Prediction:
    """Сохранить результат и вернуть его с идентификатором и временем в UTC."""
    prediction = PredictionORM(
    default_probability=score.default_probability,
    model_version=score.model_version
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    return Prediction.model_validate(prediction)


def list_predictions(
    db: Session, model_version: str | None, limit: int, offset: int
) -> list[Prediction]:
    """Отобрать записи по версии, затем применить сортировку и пагинацию."""
    statement = select(PredictionORM)

    if model_version is not None:
        statement = statement.where(
        PredictionORM.model_version == model_version
    )

    statement = (
    statement
    .order_by(PredictionORM.id.desc())
    .limit(limit)
    .offset(offset)
)

    rows = db.scalars(statement).all()
    return [Prediction.model_validate(row) for row in rows]


def delete_prediction(db: Session, prediction_id: int) -> bool:
    """Удалить одну запись. Вернуть False, если такого ID нет."""
    prediction = db.get(PredictionORM, prediction_id)

    if prediction is None:
     return False

    db.delete(prediction)
    db.commit()
    return True