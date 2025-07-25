from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.status import (
    HTTP_404_NOT_FOUND,
    HTTP_409_CONFLICT,
)
from sanctumlabs_dbkit.exceptions import ModelNotFoundError

from app.core.exceptions import EntityNotFoundException
from app.shared.errors import DuplicateError
from app.infra.logger import configure_logging
from app.infra.tracing import get_correlation_id, get_request_id, get_trace_id
from app.settings import get_log_settings


def attach_exception_handlers(app: FastAPI) -> None:
    log_settings = get_log_settings()
    logger = configure_logging(log_settings)

    @app.exception_handler(EntityNotFoundException)
    async def entity_not_found_error_exception_handler(
        request: Request, exc: EntityNotFoundException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=HTTP_404_NOT_FOUND,
            content={"status": HTTP_404_NOT_FOUND, "message": str(exc)},
        )

    @app.exception_handler(ModelNotFoundError)
    async def model_not_found_error_exception_handler(
        request: Request, exc: ModelNotFoundError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=HTTP_404_NOT_FOUND,
            content={"status": HTTP_404_NOT_FOUND, "message": str(exc)},
        )

    @app.exception_handler(DuplicateError)
    async def duplicate_error_exception_handler(
        request: Request, exc: DuplicateError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=HTTP_409_CONFLICT,
            content={"status": HTTP_409_CONFLICT, "message": str(exc)},
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        try:
            logger.error(
                "Unhandled exception",
                error=str(exc),
                error_type=type(exc).__name__,
                path=request.url.path,
                method=request.method,
            )
        except Exception:
            # Fallback logging if structured logging fails
            print(f"Critical: Exception handler failed to log: {type(exc).__name__}")

        try:
            return JSONResponse(
                status_code=500,
                content={
                    "message": "Internal server error",
                    "x-correlation_id": get_correlation_id(),
                    "x-trace_id": get_trace_id(),
                    "x-request_id": get_request_id(),
                },
            )
        except Exception:
            # Ultimate fallback response
            return JSONResponse(
                status_code=500, content={"message": "Internal server error"}
            )
