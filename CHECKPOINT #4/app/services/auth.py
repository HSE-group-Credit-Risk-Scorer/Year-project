from datetime import datetime, timedelta, timezone
from hmac import compare_digest
from os import environ

import jwt
from fastapi import HTTPException

from app.schemas.auth import Credentials, Token


def issue_token(credentials: Credentials) -> Token:
    """Проверить учётные данные из окружения и выпустить JWT с sub и exp."""
    username = environ.get("API_USER", "reviewer")
    password = environ.get("API_PASSWORD")
    secret = environ.get("JWT_SECRET")
    if not password or not secret:
        raise HTTPException(
            status_code=500,
            detail="Конфигурация авторизации не задана",
        )

    valid_username = compare_digest(
    credentials.username.encode("utf-8"),
    username.encode("utf-8"),
    )
    valid_password = compare_digest(
    credentials.password.get_secret_value().encode("utf-8"),
    password.encode("utf-8"),
    )

    if not (valid_username and valid_password):
        raise HTTPException(
            status_code=401,
            detail="Неверные учётные данные",
            headers={"WWW-Authenticate": "Bearer"},
        )

    now = datetime.now(timezone.utc)
    payload = {
        "sub": username,
        "iat": now,
        "exp": now + timedelta(minutes=30),
    }

    access_token = jwt.encode(payload, secret, algorithm="HS256")
    return Token(access_token=access_token)


def verify_token(token: str) -> str:
    secret = environ.get("JWT_SECRET")

    if not secret:
        raise HTTPException(
            status_code=500,
            detail="Конфигурация JWT не задана",
        )

    try:
        payload = jwt.decode(token, secret, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        subject = payload.get("sub")

        username = environ.get("API_USER", "reviewer")
        if not isinstance(subject, str) or subject != username:
            raise jwt.InvalidTokenError("Неизвестный пользователь")
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=401,
            detail="Недействительный или просроченный токен",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return subject
