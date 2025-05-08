from typing import Any, Generator
from sqlalchemy import Engine
import pytest
from sanctumlabs_dbkit.sql import SessionLocal
from sanctumlabs_dbkit.sql.models import Base
from sanctumlabs_dbkit.sql.session import Session
from testcontainers.postgres import PostgresContainer
from app.infra.database.utils import make_engine
from tests.fixtures.constants import TEST_DATABASE_VERSION
from tests.fixtures.utils import get_container_host_ip_wrapper


@pytest.fixture(scope="session")
def db_test_container() -> Generator[PostgresContainer, Any, None]:
    postgres_container = PostgresContainer(TEST_DATABASE_VERSION)
    postgres_container.get_container_host_ip = get_container_host_ip_wrapper(
        postgres_container
    )

    with postgres_container as postgres:
        yield postgres


@pytest.fixture(scope="session")
def db_engine(db_test_container: PostgresContainer) -> Generator[Engine, Any, None]:
    engine = make_engine(db_test_container.get_connection_url())

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    yield engine

    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_database_session(db_engine: Engine) -> Generator[Session, Any, Any]:
    connection = db_engine.connect()

    transaction = connection.begin()

    # The `join_transaction_mode` set to `create_savepoint` allows us to wrap the whole test within a transaction and
    # rollback between tests.
    # See https://docs.sqlalchemy.org/en/20/orm/session_transaction.html#joining-a-session-into-an-external-transaction-such-as-for-test-suites
    session = SessionLocal(bind=connection, join_transaction_mode="create_savepoint")

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()
