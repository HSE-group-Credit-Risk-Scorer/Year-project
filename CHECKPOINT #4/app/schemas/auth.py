from typing import Literal

from pydantic import BaseModel, Field, SecretStr


class Credentials(BaseModel):
    username: str = Field(min_length=1)
    password: SecretStr = Field(min_length=1)


class Token(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
