import logging
from typing import Any
import sys
import json

import orjson
from json_log_formatter import VerboseJSONFormatter
from sanctumlabs_dbkit.sql import log_sql_statements
import structlog
from structlog.stdlib import ProcessorFormatter
from structlog import BoundLogger
from app.settings import get_log_settings, LogSettings, get_settings
from app.infra.tracing import (
    CorrelationIdProcessor,
    TraceIdProcessor,
    RequestIdProcessor,
)
from app.infra.logger.custom_json_formatter import CustomJsonFormatter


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


def configure_logging(settings: LogSettings, logger_name: str = "app") -> BoundLogger:
    json_logs = settings.log_format == "json"
    log_level = settings.log_level_threshold
    pretty_print = settings.log_pretty

    # Add this processor
    def add_service_info(logger, method_name, event_dict):
        event_dict["service"] = get_settings().service_name
        event_dict["version"] = get_settings().version
        return event_dict

    shared_processors = [
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        add_service_info,
        CorrelationIdProcessor(),
        RequestIdProcessor(),
        TraceIdProcessor(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
    ]

    # Configure standard library logging
    handler = logging.StreamHandler(sys.stdout)

    if json_logs:
        if pretty_print:
            shared_processors.append(
                structlog.processors.JSONRenderer(indent=2, sort_keys=True)
            )
        else:
            shared_processors.append(structlog.processors.JSONRenderer())
    else:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

    structlog.configure(
        processors=shared_processors,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    if json_logs and pretty_print:
        formatter = CustomJsonFormatter(json_indent=2)
    else:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

    handler.setFormatter(formatter)

    # Set up root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    root_logger.handlers.clear()
    root_logger.addHandler(handler)

    # The following loggers are really noisy, so make sure we never output debug logging.
    for module in [
        "boto3",
        "botocore",
        "s3transfer",
        "urllib3",
        "faker",
        "asyncio",
        "uvicorn.access",
        "uvicorn.error",
    ]:
        logging.getLogger(module).setLevel(logging.WARNING)

    if settings.db_logging_enabled:
        log_sql_statements()

    return structlog.get_logger(logger_name)


logger = configure_logging(get_log_settings())
