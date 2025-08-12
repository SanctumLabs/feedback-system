from sqlalchemy import Column, String
from sanctumlabs_dbkit.sql.models import BaseModel


class Base(BaseModel):
    """
    Base model for all models in the database. Database models inherit from this class
    """

    __abstract__ = True
    __table_args__ = {"schema": "feedback"}
    use_timestamp_as_not_deleted = False

    identifier = Column(String, unique=True, nullable=False)
    updated_by = Column(String, name="updated_by", nullable=True, default="system")
