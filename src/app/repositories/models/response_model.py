"""
Response Model represents a response record in a Database
"""

from __future__ import annotations
from typing import Dict, Union, Optional, TYPE_CHECKING
from datetime import datetime

from sqlalchemy import Column, String, UniqueConstraint, ForeignKey, Integer
from sqlalchemy.orm import Mapped, relationship, mapped_column
from app.repositories.models.base import Base

if TYPE_CHECKING:
    from app.repositories.models.survey_model import Survey


class Response(Base):
    """
    Represents a Response to a previously submitted survey in the database
    """

    __table_args__ = (
        UniqueConstraint(
            "identifier",
            "user_id",
            name="response_identifier_user_constraint",
        ),
        UniqueConstraint(
            "user_id",
            "survey_id",
            name="response_user_survey_constraint",
        ),
        {"schema": "feedback"},
    )
    survey_id: Mapped[String] = mapped_column(ForeignKey("feedback.surveys.identifier"))
    user_id = Column(String, nullable=False)
    score = Column(Integer, name="score", nullable=False)
    feedback = Column(String, name="feedback", nullable=True)

    survey: Mapped["Survey"] = relationship(back_populates="responses")

    def __repr__(self):
        """String Representation of a Response record"""
        return (
            f"Response(id={self.uuid}, identifier={self.identifier} created_on={self.created_at}, "
            f"updated_on={self.updated_at}, "
            f"updated_by={self.updated_by}, deleted_at={self.deleted_at}, title={self.feedback}, "
            f"score={self.score}, survey_id={self.survey_id})"
        )

    def to_dict(self) -> Dict[str, Union[str, datetime, Optional[Response]]]:
        """
        Converts this record to a dictionary
        Returns: Dictionary representation of this database record
        """
        return dict(
            id=self.uuid,
            identifier=self.identifier,
            survey_id=self.survey_id,
            feedback=self.feedback,
            user_id=self.user_id,
            score=self.score,
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
        )
