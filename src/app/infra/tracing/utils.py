import uuid
from typing import Optional
from app.infra.tracing.config import correlation_id, request_id, trace_id


# Utility functions for correlation ID management
def generate_correlation_id() -> str:
    """Generate a new correlation ID"""
    return str(uuid.uuid4())


def set_correlation_id(corr_id: str):
    """Set correlation ID in context"""
    correlation_id.set(corr_id)


def get_correlation_id() -> Optional[str]:
    """Get current correlation ID"""
    return correlation_id.get(None)


# Utility functions for trace ID management
def generate_trace_id() -> str:
    """Generate a new trace ID"""
    return str(uuid.uuid4())


def set_trace_id(trac_id: str):
    """Set trace ID in context"""
    trace_id.set(trac_id)


def get_trace_id() -> Optional[str]:
    """Get current trace ID"""
    return trace_id.get(None)


# Utility functions for request ID management
def generate_request_id() -> str:
    """Generate a new request ID"""
    return str(uuid.uuid4())


def set_request_id(req_id: str):
    """Set request ID in context"""
    request_id.set(req_id)


def get_request_id() -> Optional[str]:
    """Get current request ID"""
    return request_id.get(None)
