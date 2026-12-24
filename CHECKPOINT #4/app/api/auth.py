from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.schemas.auth import Credentials, Token
from app.services.auth import issue_token, verify_token

router = APIRouter(tags=["Авторизация"])
bearer = HTTPBearer(
    scheme_name="JWT",
    bearerFormat="JWT",
    description="Вставьте access_token из POST /auth/token.",
    auto_error=False,
)


@router.post(
    "/auth/token",
    summary="Получить JWT",
    responses={401: {"description": "Неверные учётные данные"}},
)
def login(credentials: Credentials) -> Token:
    return issue_token(credentials)


def require_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> str:
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Требуется Bearer-токен",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return verify_token(credentials.credentials)
