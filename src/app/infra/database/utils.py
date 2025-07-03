from typing import Annotated, Generator, Optional, Any
from fastapi import Depends
from sqlalchemy import create_engine, Engine
from sanctumlabs_dbkit.sql import SessionLocal, Session
from app.settings import DatabaseSettingsDep
from app.infra.logger import logger

_engine: Optional[Engine] = None


def make_engine(
    database_url: str,
    logging_enabled: bool = False,
    pool_pre_ping=True,
    pool_recycle=300,
    connect_timeout=5,
    statement_timeout=30000
) -> Engine:
    """_summary_

    Args:
        database_url (str): _description_
        logging_enabled (bool, optional): _description_. Defaults to False.
        pool_pre_ping (bool, optional): _description_. Defaults to True.
        pool_recycle (int, optional): Recycle connections every 5 minutes. Defaults to 300.

    Returns:
        Engine: _description_
    """
    return create_engine(
        url=database_url,
        echo=logging_enabled,
        pool_pre_ping=pool_pre_ping,
        pool_recycle=pool_recycle,
        connect_args={
            "connect_timeout": connect_timeout,
            "options": f"-c statement_timeout={statement_timeout}"
        },
    )


def db_engine(settings: DatabaseSettingsDep) -> Engine:
    global _engine

    if not _engine:
        database_url = f"{settings.db_engine}+{settings.db_driver}://{settings.db_user}:{settings.db_password}@{settings.db_host}:{settings.db_port}/{settings.db_name}?sslmode={settings.db_sslmode}"
        logger.info(
            f"DB Engine does not exist, setting up connection to DB on host {settings.db_host}, port {settings.db_port}, database {settings.db_name}, user {settings.db_user}"
        )
        
        _engine = make_engine(
            database_url=database_url,
            logging_enabled=settings.db_logging_enabled,
            pool_pre_ping=settings.db_pool_pre_ping,
            pool_recycle=settings.db_pool_recycle,
            connect_timeout=settings.db_connect_timeout,
            statement_timeout=settings.db_statement_timeout
        )

    logger.info(
        f"DB Engine created and connected to DB on host {settings.db_host}, port {settings.db_port}, database {settings.db_name}, user {settings.db_user}"
    )

    return _engine


DBEngineDep = Annotated[Engine, Depends(db_engine)]


def db_session(engine: DBEngineDep) -> Generator[Session, Any, None]:
    with SessionLocal(bind=engine) as session:
        yield session


DBSessionDep = Annotated[Session, Depends(db_session)]
