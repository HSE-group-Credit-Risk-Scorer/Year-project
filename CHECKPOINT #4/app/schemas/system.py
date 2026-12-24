from pydantic import BaseModel


class ServiceInfo(BaseModel):
    purpose: str
    model: str
    dataset: str
    model_ready: bool


class Health(BaseModel):
    database_ready: bool
    model_ready: bool
