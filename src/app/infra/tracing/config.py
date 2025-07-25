from contextvars import ContextVar
from typing import Optional

CORRELATION_ID_KEY = "x-correlation-id"
REQUEST_ID_KEY = "x-request-id"
TRACE_ID_KEY = "x-trace-id"

CORRELATION_ID_HEADER_KEY = "X-Correlation-ID"
REQUEST_ID_HEADER_KEY = "X-Request-ID"
TRACE_ID_HEADER_KEY = "X-Trace-ID"


correlation_id: ContextVar[Optional[str]] = ContextVar(CORRELATION_ID_KEY, default=None)
request_id: ContextVar[Optional[str]] = ContextVar(REQUEST_ID_KEY, default=None)
trace_id: ContextVar[Optional[str]] = ContextVar(TRACE_ID_KEY, default=None)
