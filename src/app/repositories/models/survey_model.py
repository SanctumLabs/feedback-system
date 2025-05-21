"""
Survey Model represents a survey record in a Database
"""

from __future__ import annotations
from typing import Dict, Union, Optional, List, TYPE_CHECKING
from datetime import datetime

from sqlalchemy import Column, String, Enum
from sqlalchemy.orm import Mapped, relationship

from app.domain.entities import SurveyStatus, SurveyType

from app.repositories.models.base import Base

if TYPE_CHECKING:
    from app.repositories.models.question_model import Question
    from app.repositories.models.response_model import Response


class Survey(Base):
    """
    Represents a Survey model record in the database
    """

    identifier = Column(String, unique=True, nullable=False)
    user_id = Column(String, name="user_id", nullable=False)
    title = Column(String, name="title", nullable=False, unique=True)
    status = Column(
        Enum(SurveyStatus, name="survey_status", schema="feedback"),
        name="status",
        default=SurveyStatus.ACTIVE,
    )
    survey_type = Column(
        Enum(SurveyType, name="survey_type", schema="feedback"),
        name="survey_type",
    )
    questions: Mapped[List["Question"]] = relationship(back_populates="survey")
    responses: Mapped[List["Response"]] = relationship(back_populates="survey")

    def __repr__(self):
        """String Representation of a Survey record"""
        return (
            f"Survey(id={self.uuid}, identifier={self.identifier} created_on={self.created_at}, "
            f"updated_on={self.updated_at}",
            f"updated_by={self.updated_by}, deleted_at={self.deleted_at}, user_id={self.user_id}, title={self.title}, "
            f"status={self.status}, type={self.survey_type})",
        )

    def to_dict(self) -> Dict[str, Union[str, datetime, Optional[Survey]]]:
        """
        Converts this record to a dictionary
        Returns: Dictionary representation of this database record
        """
        return dict(
            id=self.uuid,
            user_id=self.user_id,
            identifier=self.identifier,
            title=self.title,
            status=self.status,
            type=self.survey_type,
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
            questions=[question.to_dict() for question in self.questions],
            responses=[response.to_dict() for response in self.responses],
        )
