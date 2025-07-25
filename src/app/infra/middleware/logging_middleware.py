from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import time
from app.settings import get_log_settings
from app.infra.logger import configure_logging
from app.infra.tracing import (
    generate_correlation_id,
    generate_trace_id,
    generate_request_id,
    set_correlation_id,
    set_request_id,
    set_trace_id,
    TRACE_ID_KEY,
    CORRELATION_ID_KEY,
    REQUEST_ID_KEY,
)


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log all HTTP requests with correlation IDs and timing information.

    This middleware:
    1. Generates a correlation ID for each request
    2. Logs request start with details
    3. Measures request processing time
    4. Logs request completion with metrics
    5. Adds correlation ID to response headers
    6. Handles and logs exceptions
    """

    def __init__(self, app, logger_name: str = "http"):
        super().__init__(app)
        log_settings = get_log_settings()
        self.logger = configure_logging(settings=log_settings, logger_name=logger_name)

    async def dispatch(self, request: Request, call_next):
        # Generate or extract correlation, request and trace ID
        corr_id = self._get_or_generate_correlation_id(request)
        trace_id = self._get_or_generate_trace_id(request)
        request_id = self._get_or_generate_request_id(request)

        set_correlation_id(corr_id)
        set_trace_id(trace_id)
        set_request_id(request_id)

        # Add correlation, trace and request ID to request for downstream processing
        self._add_id_to_request(request, CORRELATION_ID_KEY, corr_id)
        self._add_id_to_request(request, TRACE_ID_KEY, trace_id)
        self._add_id_to_request(request, REQUEST_ID_KEY, request_id)

        start_time = time.time()

        # Extract request information
        request_info = self._extract_request_info(request)

        # Log request start
        self.logger.info("Request started", **request_info)

        try:
            # Process the request
            response = await call_next(request)
            process_time = time.time() - start_time

            # Extract response information
            response_info = self._extract_response_info(response, process_time)

            # Log successful request completion
            self.logger.info("Request completed", **request_info, **response_info)

            # Add correlation ID to response headers
            response.headers[CORRELATION_ID_KEY] = corr_id
            response.headers[TRACE_ID_KEY] = trace_id
            response.headers[REQUEST_ID_KEY] = request_id
            return response

        except Exception as e:
            process_time = time.time() - start_time

            # Log failed request
            self.logger.error(
                "Request failed",
                **request_info,
                process_time=round(process_time, 4),
                error=str(e),
                error_type=type(e).__name__,
                exc_info=True,  # This will include the full traceback
            )

            # Re-raise the exception to be handled by FastAPI
            raise

    def _get_or_generate_correlation_id(self, request: Request) -> str:
        """Get correlation ID from request headers or generate a new one"""
        if corr_id := request.headers.get(CORRELATION_ID_KEY):
            return corr_id

        # Generate new correlation ID if not provided
        return generate_correlation_id()

    def _get_or_generate_trace_id(self, request: Request) -> str:
        """Get trace ID from request headers or generate a new one"""
        if trace_id := request.headers.get(TRACE_ID_KEY):
            return trace_id

        return generate_trace_id()

    def _get_or_generate_request_id(self, request: Request) -> str:
        """Get request ID from request headers or generate a new one"""
        if request_id := request.headers.get(REQUEST_ID_KEY):
            return request_id

        return generate_request_id()

    def _add_id_to_request(self, request: Request, key: str, value: str):
        """Add ID to request headers"""
        if hasattr(request, "headers") and hasattr(request.headers, "_list"):
            request.headers.__dict__["_list"].append((key, value.encode()))

    def _extract_request_info(self, request: Request) -> dict:
        """Extract relevant information from the request"""
        SENSITIVE_PARAMS = {"password", "token", "api_key", "secret", "auth"}
        query_params = dict(request.query_params) if request.query_params else None
        if query_params:
            query_params = {
                k: "[REDACTED]" if k.lower() in SENSITIVE_PARAMS else v
                for k, v in query_params.items()
            }

        return {
            "method": request.method,
            "url": str(request.url),
            "path": request.url.path,
            "query_params": query_params,
            "client_ip": self._get_client_ip(request),
            "user_agent": request.headers.get("user-agent"),
            "content_length": request.headers.get("content-length"),
            "referrer": request.headers.get("referer"),
            "accept": request.headers.get("accept"),
        }

    def _extract_response_info(self, response: Response, process_time: float) -> dict:
        """Extract relevant information from the response"""
        return {
            "status_code": response.status_code,
            "process_time": round(process_time, 4),
            "response_size": response.headers.get("content-length"),
            "content_type": response.headers.get("content-type"),
        }

    def _get_client_ip(self, request: Request) -> str:
        """Get client IP address, handling proxies and load balancers"""
        # Check for forwarded headers (common in cloud/proxy environments)
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            # X-Forwarded-For can contain multiple IPs, take the first one
            return forwarded_for.split(",")[0].strip()

        # Check for real IP header (used by some proxies)
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip

        # Fall back to direct client IP
        return request.client.host if request.client else "unknown"
