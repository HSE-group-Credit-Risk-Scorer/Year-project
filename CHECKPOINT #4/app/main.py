from fastapi import FastAPI

from app.api import auth, forward, history, system

from app.services.scoring import load_model
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_model("artifacts/model.joblib")
    yield

app = FastAPI(
    lifespan = lifespan,
    title="Кредитный скоринг LendingClub",
    version="0.1.0",
    description=(
        "Сервис команды № 125. Вход — подготовленные признаки одного кредита."
    ),
)
app.include_router(system.router)
for router in (forward.router, auth.router, history.router):
    app.include_router(router)
