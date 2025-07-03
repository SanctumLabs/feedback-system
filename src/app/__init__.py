from sanctumlabs_dbkit.sql import SessionLocal

from app.infra.database import make_engine
from app.infra.logger import configure_logging
from app.settings import Settings


def bootstrap(settings: Settings) -> None:
    database_url = f"{settings.database.db_engine}+{settings.database.db_driver}://{settings.database.db_user}:{settings.database.db_password}@{settings.database.db_host}:{settings.database.db_port}/{settings.database.db_name}?sslmode={settings.database.db_sslmode}"

    SessionLocal.configure(bind=make_engine(database_url))

    configure_logging(settings)
