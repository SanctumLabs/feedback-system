"""
Contains wrapper for the database client that handles connection to an underlying database
"""

from typing import Callable, Annotated
from contextlib import contextmanager, AbstractContextManager
from fastapi import Depends
from sanctumlabs_dbkit.sql import Session
from app.infra.database.utils import DBSessionDep


class DatabaseClient:
    """
    DatabaseClient is a client that knows how to connect to a database. This could be a wrapper around any type of ORM
    or a custom client
    """

    def __init__(self, session: DBSessionDep):
        self.session = session

    @contextmanager
    def session_context(self) -> Callable[..., AbstractContextManager[Session]]:  # type: ignore
        session: Session = self.session

        try:
            yield session
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


DatabaseClientDep = Annotated[DatabaseClient, Depends(DatabaseClient)]
