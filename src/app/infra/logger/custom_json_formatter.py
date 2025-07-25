from datetime import datetime, timezone
import json

from pythonjsonlogger import jsonlogger

from app.settings import get_settings
from app.infra.tracing.correlation_id_processor import (
    correlation_id,
    CORRELATION_ID_KEY,
)
from app.infra.tracing.trace_id_processor import trace_id, TRACE_ID_KEY
from app.infra.tracing.request_id_processor import request_id, REQUEST_ID_KEY


class CustomJsonFormatter(jsonlogger.JsonFormatter):
    """Custom JSON formatter with additional fields"""

    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)

        # Add timestamp from log record
        log_record["timestamp"] = datetime.fromtimestamp(
            record.created, timezone.utc
        ).isoformat()

        # Add service info
        log_record["service"] = get_settings().service_name
        log_record["version"] = get_settings().version

        # Add level name in uppercase
        log_record["level"] = record.levelname

        # Add logger name
        log_record["logger"] = record.name

        message_data = json.loads(record.getMessage())

        log_record["message"] = message_data

        # Add correlation ID if present
        corr_id = correlation_id.get(None)
        if corr_id:
            log_record[CORRELATION_ID_KEY] = corr_id

        # Add trace ID if present
        trac_id = trace_id.get(None)
        if trac_id:
            log_record[TRACE_ID_KEY] = trac_id

        # Add request ID if present
        req_id = request_id.get(None)
        if req_id:
            log_record[REQUEST_ID_KEY] = req_id
