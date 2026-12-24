from collections.abc import Iterator
from functools import cache
from os import environ

from sqlalchemy import URL, Engine, create_engine
from sqlalchemy.orm import Session


@cache
def get_engine() -> Engine:
    url = URL.create(
        "postgresql+psycopg",
        username=environ.get("POSTGRES_USER", "scorer"),
        password=environ.get("POSTGRES_PASSWORD"),
        host=environ.get("POSTGRES_HOST", "localhost"),
        database=environ.get("POSTGRES_DB", "credit"),
    )
    return create_engine(url, pool_pre_ping=True, connect_args={"connect_timeout": 3})


def get_db() -> Iterator[Session]:
    with Session(get_engine()) as session:
        yield session
