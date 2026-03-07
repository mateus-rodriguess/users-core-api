import os
from functools import cache
from typing import Annotated, Any, Literal

from dotenv import load_dotenv
from pydantic import AnyUrl, BeforeValidator
from pydantic_settings import BaseSettings, SettingsConfigDict

description = """
    Core API for user management.
"""

description_auth = """
    Authentication with JWT tokens.
"""

load_dotenv(override=True)


def _get_environment() -> Literal["local", "staging", "production"]:
    env = os.getenv("ENVIRONMENT", "production")
    if env not in ("local", "staging", "production"):
        return "production"
    return env  # type: ignore


ENVIRONMENT = _get_environment()
debug = ENVIRONMENT == "local"


def parse_cors(value: Any) -> list[str] | str:
    if isinstance(value, str) and not value.startswith("["):
        return [i.strip() for i in value.split(",")]
    if isinstance(value, list | str):
        return value
    raise ValueError(value)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        case_sensitive=True,
        extra="ignore",
        env_file_encoding="utf-8",
    )

    APP_NAME: str = "Users core api"
    VERSION: str = "0.0.1"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: Literal["local", "staging", "production"] = ENVIRONMENT
    DEBUG: bool = debug
    DOMAIN: str = "localhost"
    DESCRIPTION: str = description
    DESCRIPTION_AUTH: str = description_auth

    HOST: str = "0.0.0.0"
    PORT: int = 8000
    BASE_URL: str = f"http://{HOST}/{PORT}"

    URL_ACCESS_TOKEN: str = f"{API_V1_STR}/login/access-token"
    BACKEND_CORS_ORIGINS: Annotated[
        list[AnyUrl] | str, BeforeValidator(parse_cors)
    ] = []

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10 * 24 * 60  # 10 days

    SESSION_TTL: int = 60 * 60 * 8  # 8h

    KAFKA_URL: str
    MONGODB_URL: str
    REDIS_URL: str


@cache
def get_settings() -> Settings:
    return Settings()
