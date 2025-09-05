from os import getenv
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


def _to_bool_safe(value: str | None, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "t", "yes", "y", "on"}


def _to_int_safe(value: str | None, default: int) -> int:
    try:
        return int(value) if value is not None else default
    except ValueError:
        return default


@dataclass(frozen=True)
class Config:
    ENVIRONMENT: str
    FLASK_HOST: str
    FLASK_PORT: int
    FLASK_DEBUG: bool
    LOG_LEVEL: str
    LOG_JSON_FORMAT: bool
    LOG_STREAM: bool
    LOG_FILENAME: str | None
    LOG_INCLUDE_STACK: bool
    DATABASE_URL: str
    PRICE_API_URL: str
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str
    EXPORT_DIR: str
    S3_ENDPOINT_URL: str | None
    S3_ACCESS_KEY: str | None
    S3_SECRET_KEY: str | None
    S3_BUCKET: str | None


def load_config() -> Config:
    return Config(
        ENVIRONMENT=getenv(
            key="CONFIG_ENVIRONMENT",
            default="DEV",
        ),
        FLASK_HOST=getenv(
            key="CONFIG_FLASK_HOST",
            default="0.0.0.0",
        ),
        FLASK_PORT=_to_int_safe(
            value=getenv(key="CONFIG_FLASK_PORT"),
            default=5000,
        ),
        FLASK_DEBUG=_to_bool_safe(
            value=getenv(key="CONFIG_FLASK_DEBUG"),
            default=True,
        ),
        LOG_LEVEL=getenv(
            key="CONFIG_LOG_LEVEL",
            default="INFO",
        ),
        LOG_JSON_FORMAT=_to_bool_safe(
            value=getenv(key="CONFIG_LOG_JSON_FORMAT"),
            default=True,
        ),
        LOG_STREAM=_to_bool_safe(
            value=getenv(key="CONFIG_LOG_STREAM"),
            default=True,
        ),
        LOG_FILENAME=getenv(
            key="CONFIG_LOG_FILENAME",
            default=None,
        ),
        LOG_INCLUDE_STACK=_to_bool_safe(
            value=getenv(key="CONFIG_LOG_INCLUDE_STACK"),
            default=True,
        ),
        DATABASE_URL=getenv(key="CONFIG_DATABASE_URL"),
        PRICE_API_URL=getenv(
            key="CONFIG_PRICE_API_URL",
            default="http://localhost:5000/v1/mock",
        ),
        CELERY_BROKER_URL=getenv(
            key="CELERY_BROKER_URL",
            default="redis://localhost:6379/0",
        ),
        CELERY_RESULT_BACKEND=getenv(
            key="CELERY_RESULT_BACKEND",
            default="redis://localhost:6379/1",
        ),
        EXPORT_DIR=getenv(
            key="CONFIG_EXPORT_DIR",
            default="exports/",
        ),
        S3_ENDPOINT_URL=getenv(key="CONFIG_S3_ENDPOINT_URL"),
        S3_ACCESS_KEY=getenv(key="CONFIG_S3_ACCESS_KEY"),
        S3_SECRET_KEY=getenv(key="CONFIG_S3_SECRET_KEY"),
        S3_BUCKET=getenv(key="CONFIG_S3_BUCKET"),
    )