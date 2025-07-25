from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator, Dict

from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app import bootstrap
from app.infra.handlers import attach_exception_handlers
from app.api.routes import api_router
from app.settings import get_settings
from app.infra.middleware import LoggingMiddleware


def create_app() -> FastAPI:
    app_settings = get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
        # When the lifespan callback triggers, we don't get magical access to resolve dependencies from the FastAPI
        # container.  We therefore have to do a little manual foo here.  The following allows for simple dependency
        # resolution and caters for dependencies that are overridden in tests.
        # See https://github.com/tiangolo/fastapi/discussions/8208
        settings = app.dependency_overrides.get(get_settings, get_settings)()

        bootstrap(settings)

        yield

    app = FastAPI(
        title=app_settings.service_name,
        description=app_settings.description,
        docs_url="/docs" if app_settings.docs_enabled else None,
        redoc_url="/redoc" if app_settings.docs_enabled else None,
        lifespan=lifespan,
    )

    # CORS or "Cross-Origin Resource Sharing" refers to the situations when a frontend running in a browser has JavaScript
    # code that communicates with a backend, and the backend is in a different "origin" than the frontend.
    #
    # See https://fastapi.tiangolo.com/tutorial/cors/
    #
    # Example policy allowing a specific list of origins:
    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=[
    #         "http://localhost.tiangolo.com",
    #         "https://localhost.tiangolo.com",
    #         "http://localhost",
    #         "http://localhost:8080",
    #     ],
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )
    #
    # Example policy allowing all origins (not recommended):
    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=["*"],
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )

    attach_exception_handlers(app)

    app.include_router(api_router)
    app.add_middleware(LoggingMiddleware, logger_name="http")

    def custom_openapi() -> Dict[str, Any]:
        if app.openapi_schema:
            return app.openapi_schema

        openapi_schema = get_openapi(
            title=app_settings.service_name,
            version=app_settings.version,
            description=app_settings.description,
            routes=app.routes,
        )

        # FastAPI generates 422 response schema by default. We don't return validation errors as 422, but rather,
        # as 400s.  We therefore strip the 422 from all end-points.
        # See https://github.com/tiangolo/fastapi/issues/3424
        for _, method_item in openapi_schema.get("paths", {}).items():
            for _, param in method_item.items():
                responses = param.get("responses", {})
                if "422" in responses:
                    del responses["422"]

        # components = openapi_schema.get("components", {})
        # schemas = components.get("schemas", {})

        app.openapi_schema = openapi_schema

        return app.openapi_schema

    app.openapi = custom_openapi  # type: ignore[method-assign]

    return app


app = create_app()
