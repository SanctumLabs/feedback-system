import unittest
from sqlalchemy import Engine
from app.infra.database import DatabaseClient
from app.infra.database.utils import make_engine
from app.infra.database.migrator import create_database, drop_database
from app.settings import DatabaseSettings
from testcontainers.postgres import PostgresContainer
from tests.fixtures.constants import (
    TEST_DATABASE_VERSION,
    TEST_DATABASE_USERNAME,
    TEST_DATABASE_PASSWORD,
    TEST_DATABASE_NAME,
    TEST_DATABASE_PORT,
    TEST_DATABASE_DRIVER,
    TEST_DATABASE_DIALECT,
)


class BaseIntegrationTestCases(unittest.TestCase):
    postgres_container: PostgresContainer = None
    database_client: DatabaseClient
    database_engine: Engine

    @classmethod
    def setUpClass(cls) -> None:
        postgres_container = PostgresContainer(
            image=TEST_DATABASE_VERSION,
            port=TEST_DATABASE_PORT,
            username=TEST_DATABASE_USERNAME,
            password=TEST_DATABASE_PASSWORD,
            dbname=TEST_DATABASE_NAME,
            driver=TEST_DATABASE_DRIVER,
        )

        cls.postgres_container = postgres_container.start()
        port = str(cls.postgres_container.get_exposed_port(TEST_DATABASE_PORT))

        settings = DatabaseSettings(
            db_host=cls.postgres_container.get_container_host_ip(),
            db_username=TEST_DATABASE_USERNAME,
            db_password=TEST_DATABASE_PASSWORD,
            db_name=TEST_DATABASE_NAME,
            db_port=port,
            db_engine=TEST_DATABASE_DIALECT,
            db_driver=TEST_DATABASE_DRIVER,
            db_log_level="DEBUG",
            db_logging_enabled=True,
        )
        cls.database_client = DatabaseClient(session=settings)
        cls.database_engine = make_engine(settings.database_url, logging_enabled=True)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.postgres_container.stop()

    def setUp(self) -> None:
        create_database(self.database_engine)

    def tearDown(self) -> None:
        drop_database(self.database_engine)
