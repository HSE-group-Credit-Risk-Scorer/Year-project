from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class Score(BaseModel):
    default_probability: float = Field(ge=0, le=1, description="Вероятность Charged Off")
    model_version: str


class Prediction(Score):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class Deleted(BaseModel):
    id: int
