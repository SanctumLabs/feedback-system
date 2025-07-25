from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import time
import structlog
from app.infra.tracing import (
    generate_correlation_id,
    generate_request_id,
    generate_trace_id,
    set_correlation_id,
    set_request_id,
    set_trace_id,
    TRACE_ID_HEADER_KEY,
    CORRELATION_ID_HEADER_KEY,
    REQUEST_ID_HEADER_KEY,
)


# Enhanced version with request/response body logging (use carefully!)
class DetailedLoggingMiddleware(BaseHTTPMiddleware):
    """
    Enhanced logging middleware that can optionally log request/response bodies.
    WARNING: Only use this for debugging, not in production with sensitive data!
    """

    def __init__(
        self,
        app,
        logger_name: str = "http",
        log_bodies: bool = False,
        max_body_size: int = 1024,
    ):
        super().__init__(app)
        self.logger = structlog.get_logger(logger_name)
        self.log_bodies = log_bodies
        self.max_body_size = max_body_size

    async def dispatch(self, request: Request, call_next):
        # Generate correlation ID
        corr_id = generate_correlation_id()
        trace_id = generate_trace_id()
        request_id = generate_request_id()

        set_correlation_id(corr_id)
        set_trace_id(trace_id)
        set_request_id(request_id)

        start_time = time.time()

        # Read request body if needed (be careful with this!)
        request_body = None
        if self.log_bodies and request.method in ["POST", "PUT", "PATCH"]:
            body = await request.body()
            if len(body) <= self.max_body_size:
                try:
                    request_body = body.decode("utf-8")
                except UnicodeDecodeError:
                    request_body = f"<binary data, {len(body)} bytes>"

        # Log request start
        self.logger.info(
            "Request started",
            method=request.method,
            url=str(request.url),
            client_ip=request.client.host if request.client else None,
            user_agent=request.headers.get("user-agent"),
            request_body=request_body if self.log_bodies else None,
        )

        try:
            response = await call_next(request)
            process_time = time.time() - start_time

            # Read response body if needed (even more careful here!)
            response_body = None
            if self.log_bodies and hasattr(response, "body"):
                # This is tricky and might not work in all cases
                # Better to log at the endpoint level for response bodies
                pass

            self.logger.info(
                "Request completed",
                method=request.method,
                url=str(request.url),
                status_code=response.status_code,
                process_time=round(process_time, 4),
                response_body=response_body if self.log_bodies else None,
            )

            response.headers[CORRELATION_ID_HEADER_KEY] = corr_id
            response.headers[REQUEST_ID_HEADER_KEY] = request_id
            response.headers[TRACE_ID_HEADER_KEY] = trace_id
            return response

        except Exception as e:
            process_time = time.time() - start_time

            self.logger.error(
                "Request failed",
                method=request.method,
                url=str(request.url),
                process_time=round(process_time, 4),
                error=str(e),
                error_type=type(e).__name__,
                exc_info=True,
            )
            raise
