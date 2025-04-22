from sqlalchemy import Engine
from app.repositories.models.base import Base


def create_database(engine: Engine) -> None:
    Base.metadata.create_all(engine)


def drop_database(engine: Engine) -> None:
    Base.metadata.drop_all(engine)
