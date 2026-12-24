from sqlalchemy.orm import Session

from app.schemas.prediction import Prediction, Score
from app.db.models import PredictionORM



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
    raise NotImplementedError("Чтение истории ещё не подключено")


def delete_prediction(db: Session, prediction_id: int) -> bool:
    """Удалить одну запись. Вернуть False, если такого ID нет."""
    raise NotImplementedError("Удаление записи ещё не подключено")
