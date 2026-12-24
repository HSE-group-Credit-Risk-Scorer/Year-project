from app.schemas.auth import Credentials, Token


def issue_token(credentials: Credentials) -> Token:
    """Проверить учётные данные из окружения и выпустить JWT с sub и exp."""
    raise NotImplementedError("Выдача JWT ещё не подключена")


def verify_token(token: str) -> str:
    """Вернуть sub только после проверки подписи, срока и субъекта JWT."""
    raise NotImplementedError("Проверка JWT ещё не подключена")
