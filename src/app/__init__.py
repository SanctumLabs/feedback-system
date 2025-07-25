from sanctumlabs_dbkit.sql import SessionLocal

from app.infra.database import make_engine
from app.infra.logger import configure_logging
from app.settings import Settings


def bootstrap(settings: Settings) -> None:
    SessionLocal.configure(bind=make_engine(settings.database.database_url))

    configure_logging(settings.logger)
