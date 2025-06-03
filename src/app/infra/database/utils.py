from typing import Annotated, Generator, Optional, Any
from fastapi import Depends
from sqlalchemy import create_engine, Engine
from sanctumlabs_dbkit.sql import SessionLocal, Session
from app.settings import DatabaseSettingsDep

_engine: Optional[Engine] = None


def make_engine(
    database_url: str, logging_enabled: bool = False, pool_pre_ping=True
) -> Engine:
    return create_engine(
        url=database_url, echo=logging_enabled, pool_pre_ping=pool_pre_ping
    )


def db_engine(settings: DatabaseSettingsDep) -> Engine:
    global _engine

    if not _engine:
        _engine = make_engine(
            database_url=settings.database_url,
            logging_enabled=settings.db_logging_enabled,
            pool_pre_ping=settings.db_pool_pre_ping,
        )

    return _engine


DBEngineDep = Annotated[Engine, Depends(db_engine)]


def db_session(engine: DBEngineDep) -> Generator[Session, Any, None]:
    with SessionLocal(bind=engine) as session:
        yield session


DBSessionDep = Annotated[Session, Depends(db_session)]
