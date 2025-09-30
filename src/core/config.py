
from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl, Field, field_validator
from typing import List

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI SOLID Boilerplate"
    ENV: str = "development"
    DEBUG: bool = True

    SECRET_KEY: str = Field(..., min_length=16)
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    CORS_ORIGINS: List[AnyHttpUrl] = []

    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASS: str = "postgres"
    DB_NAME: str = "app_db"
    DB_ASYNC: bool = False

    RATE_LIMIT_DEFAULT: str = "60/minute"

    @property
    def SYNC_DATABASE_URI(self) -> str:
        return f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def ASYNC_DATABASE_URI(self) -> str:
        return f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    model_config = {
        "env_file": ".env",
        "extra": "ignore",
    }

settings = Settings()
