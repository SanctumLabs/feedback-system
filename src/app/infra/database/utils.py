from typing import Annotated, Generator, Optional, Any
from fastapi import Depends
from sqlalchemy import create_engine, Engine, URL
from sanctumlabs_dbkit.sql import SessionLocal, Session
from app.settings import DatabaseSettingsDep

_engine: Optional[Engine] = None


def make_engine(
    database_url: str | URL,
    logging_enabled: bool = False,
    pool_pre_ping=True,
    pool_recycle=300,
    connect_timeout=5,
    statement_timeout=30000,
) -> Engine:
    """_summary_

    Args:
        database_url (str): The database URL
        logging_enabled (bool, optional): Whether logging is enabled. Defaults to False.
        pool_pre_ping (bool, optional): Pre ping the database before initiating a connection pool. Defaults to True.
        pool_recycle (int, optional): Recycle connections every 5 minutes. Defaults to 300.

    Returns:
        Engine: The database engine that is used to interact with the database
    """
    return create_engine(
        url=database_url,
        echo=logging_enabled,
        pool_pre_ping=pool_pre_ping,
        pool_recycle=pool_recycle,
        connect_args={
            "connect_timeout": connect_timeout,
            "options": f"-c statement_timeout={statement_timeout}",
        },
    )


def db_engine(settings: DatabaseSettingsDep) -> Engine:
    global _engine

    if not _engine:
        url = URL.create(
            f"{settings.db_engine}+{settings.db_driver}",
            username=settings.database_username,
            password=settings.database_password,
            host=settings.db_host,
            database=settings.db_name,
        )
        _engine = make_engine(
            database_url=url,
            logging_enabled=settings.db_logging_enabled,
            pool_pre_ping=settings.db_pool_pre_ping,
            pool_recycle=settings.db_pool_recycle,
            connect_timeout=settings.db_connect_timeout,
            statement_timeout=settings.db_statement_timeout,
        )

    return _engine


DBEngineDep = Annotated[Engine, Depends(db_engine)]


def db_session(engine: DBEngineDep) -> Generator[Session, Any, None]:
    with SessionLocal(bind=engine) as session:
        yield session


DBSessionDep = Annotated[Session, Depends(db_session)]
