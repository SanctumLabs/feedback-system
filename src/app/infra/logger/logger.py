import logging
import logging.config
from typing import Any

import orjson
from json_log_formatter import VerboseJSONFormatter
from sanctumlabs_dbkit.sql import log_sql_statements

from app.settings import Settings


class ORJSONWrapper:
    @staticmethod
    def dumps(*args: Any, **kwargs: Any) -> str:
        return orjson.dumps(*args, **kwargs).decode()


class HideNoisyLogsFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if record.pathname.endswith("auth/jwt.py"):
            # auth-py logs to the `root` logger.  We therefore can't configure the logging module and need to
            # quiet it down here.
            return False
        elif (
            record.pathname.endswith("fastapi/auth/jwt.py")
            and record.msg == "Error decoding JWT authentication"
        ):
            return False

        return True


def _json_log_formatter() -> VerboseJSONFormatter:
    formatter = VerboseJSONFormatter()
    formatter.json_lib = ORJSONWrapper
    return formatter


def configure_logging(settings: Settings) -> None:
    logging.config.dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "filters": {
                "hide_noisy_logs_filter": {
                    "()": HideNoisyLogsFilter,
                },
            },
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "formatter": settings.log_format,
                    "filters": ["hide_noisy_logs_filter"],
                }
            },
            "formatters": {
                "verbose": {
                    "format": "{asctime} - {module} - {levelname}: {message}",
                    "style": "{",
                },
                "json": {"()": _json_log_formatter},
            },
            "root": {"handlers": ["console"], "level": settings.log_level_threshold},
        }
    )

    # The following loggers are really noisy, so make sure we never output debug logging.
    for module in ["boto3", "botocore", "s3transfer", "urllib3", "faker", "asyncio"]:
        logging.getLogger(module).setLevel(logging.WARNING)

    if settings.database.db_logging_enabled:
        log_sql_statements()
