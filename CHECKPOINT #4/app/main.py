from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.api import auth, forward, history, system

from app.services.scoring import load_model
from contextlib import asynccontextmanager


class Pending(BaseModel):
    detail: str

@asynccontextmanager
async def lifespan(app: FastAPI):
    load_model("artifacts/model.joblib")
    yield

app = FastAPI(
    lifespan = lifespan,
    title="Кредитный скоринг LendingClub",
    version="0.1.0",
    description=(
        "Каркас команды № 125. Вход — подготовленные признаки одного кредита. "
        "Операции в разработке возвращают 501."
    ),
)
app.include_router(system.router)
for router in (forward.router, auth.router, history.router):
    app.include_router(router, responses={501: {"model": Pending, "description": "В разработке"}})


# Удалить вместе с описанием 501 после реализации всех операций.
@app.exception_handler(NotImplementedError)
async def pending_feature(request: Request, exc: NotImplementedError) -> JSONResponse:
    return JSONResponse(status_code=501, content=Pending(detail=str(exc)).model_dump())
