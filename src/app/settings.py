"""
This module houses your application settings.

You should specify development safe values in this file. If you need to override any values in your local dev
environment, you can do so in a `.env` file in the root dir of the project.

Your production settings should be configured in your `chart/env/prod/values.yaml` file.
"""

from functools import lru_cache
from typing import Annotated, Optional

from fastapi import Depends
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

from app.utils import decode_url_string

load_dotenv()


# pylint: disable=too-few-public-methods
class DatabaseSettings(BaseSettings):
    """
    Database Settings
    """

    db_host: Optional[str] = "localhost"
    db_port: Optional[str] = "5432"
    db_user: Optional[str] = "carduka-user"
    db_username: Optional[str] = None
    db_password: Optional[str] = "carduka-password"
    db_name: Optional[str] = "carduka_customer_engagement_database"
    db_schema: Optional[str] = "feedback"

    db_engine: Optional[str] = "postgresql"
    db_driver: Optional[str] = "psycopg"

    db_logging_enabled: Optional[bool] = False
    db_log_level: Optional[str] = "INFO"
    db_autocommit: Optional[bool] = False
    db_autoflush: Optional[bool] = False
    db_sslmode: Optional[str] = "require"
    db_pool_pre_ping: Optional[bool] = True
    db_pool_recycle: Optional[int] = 300
    db_connect_timeout: Optional[int] = 5
    db_statement_timeout: Optional[int] = 30000

    @property
    def database_url(self) -> str:
        return f"{self.db_engine}+{self.db_driver}://{self.database_username}:{self.database_password}@{self.db_host}:{self.db_port}/{self.db_name}?sslmode={self.db_sslmode}"

    @property
    def database_username(self) -> str:
        """Retrieves the database username from the settings configuration with the priority to fetch the `db_username` field if available.
        If not, then the `db_user` field is used

        Returns:
            str: database username
        """
        if self.db_username:
            return self.db_username
        return self.db_user

    @property
    def database_password(self) -> str:
        """Retrieves the database password from the settings configuration. Note that this cleans up the database password before returning

        Returns:
            str: database password
        """
        return (
            decode_url_string(self.db_password)
            if self.db_password
            else self.db_password
        )


class LogSettings(BaseSettings):
    log_level_threshold: str = "INFO"
    log_format: str = "json"  # "json", "verbose"
    db_logging_enabled: Optional[bool] = False
    db_log_level: Optional[str] = "INFO"
    log_pretty: bool = True


class Settings(BaseSettings):
    """
    Application settings

    You can overwrite any of these settings by having an environment
    variable with the upper-cased version of the name
    """

    service_name: str = "feedback-service"
    version: str = "0.1.0"
    description: str = (
        "The feedback service handles feedback from users on the the platform"
    )
    environment: str = "local"
    docs_enabled: bool = False

    database: DatabaseSettings = DatabaseSettings()

    logger: LogSettings = LogSettings()

    rate_limiting_enabled: bool = True

    cache_enabled: bool = True
    cache_backend: str = "redis"  # "redis", "in_memory"

    redis_url: str = "redis://feedback-svc-redis:6379"


@lru_cache
def get_db_settings() -> DatabaseSettings:
    return DatabaseSettings()


@lru_cache
def get_log_settings() -> LogSettings:
    return LogSettings()


@lru_cache
def get_settings() -> Settings:
    return Settings()


SettingsDep = Annotated[Settings, Depends(get_settings)]
DatabaseSettingsDep = Annotated[DatabaseSettings, Depends(get_db_settings)]
LogSettingsDep = Annotated[LogSettings, Depends(get_log_settings)]
