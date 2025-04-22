from fastapi import FastAPI
from asgi_lifespan import LifespanManager
from typing import AsyncGenerator
from sqlalchemy import Engine
import pytest_asyncio
from sanctumlabs_dbkit.sql.session import Session
from app.infra.database.utils import (
    db_engine as db_engine_dep,
    db_session as db_session_dep,
)
from app.settings import Settings, get_settings as get_settings_dep
from app.main import create_app
from tests.fixtures.db_fixtures import *


@pytest_asyncio.fixture
async def fastapi_app(
    get_settings_override: Settings,
    db_engine: Engine,
    test_database_session: Session,
) -> AsyncGenerator[FastAPI, None]:
    app = create_app()

    app.dependency_overrides[get_settings_dep] = lambda: get_settings_override
    app.dependency_overrides[db_engine_dep] = lambda: db_engine
    app.dependency_overrides[db_session_dep] = lambda: test_database_session

    async with LifespanManager(app):
        yield app
