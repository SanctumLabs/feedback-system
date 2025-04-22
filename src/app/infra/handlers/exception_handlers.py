from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_403_FORBIDDEN,
    HTTP_404_NOT_FOUND,
    HTTP_409_CONFLICT,
    HTTP_500_INTERNAL_SERVER_ERROR,
)
from sanctumlabs_dbkit.exceptions import ModelNotFoundError

from app.core.exceptions import EntityNotFoundException
from app.shared.errors import DuplicateError


def attach_exception_handlers(app: FastAPI) -> None:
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
