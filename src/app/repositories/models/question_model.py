"""
Question Model represents a question record in a Database
"""

from __future__ import annotations
from typing import Dict, Union, Optional, List, TYPE_CHECKING
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    Enum,
    UniqueConstraint,
    ForeignKey,
    Integer,
    Boolean,
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from app.domain.entities import QuestionType
from app.repositories.models.base import Base

if TYPE_CHECKING:
    from app.repositories.models.question_option_model import QuestionOption
    from app.repositories.models.survey_model import Survey


class Question(Base):
    """
    Represents a Question record in the database
    """

    __table_args__ = (
        UniqueConstraint(
            "survey_id",
            "text",
            "type",
            "order",
            name="question_survey_text_type_order_constraint",
        ),
        {"schema": "feedback"},
    )
    survey_id: Mapped[String] = mapped_column(ForeignKey("feedback.surveys.identifier"))
    text = Column(String, name="text", nullable=False)
    question_type = Column(
        Enum(QuestionType, name="question_type", schema="feedback"),
        name="type",
    )
    order = Column(Integer, name="order", nullable=False)
    is_required = Column(Boolean, name="is_required", nullable=True, default=False)

    options: Mapped[List["QuestionOption"]] = relationship(back_populates="question")
    survey: Mapped["Survey"] = relationship(back_populates="questions")

    def __repr__(self):
        """String Representation of a Question record"""
        return (
            f"Question(id={self.uuid}, identifier={self.identifier} created_on={self.created_at}, "
            f"updated_on={self.updated_at}, "
            f"updated_by={self.updated_by}, deleted_at={self.deleted_at}, title={self.text}, "
            f"status={self.question_type}, survey_id={self.survey_id}, order={self.order})"
        )

    def to_dict(self) -> Dict[str, Union[str, datetime, Optional[QuestionOption]]]:
        """
        Converts this record to a dictionary
        Returns: Dictionary representation of this database record
        """
        return dict(
            id=self.uuid,
            identifier=self.identifier,
            survey_id=self.survey_id,
            text=self.text,
            type=self.question_type,
            order=self.order,
            required=self.is_required,
            options=[option.to_dict() for option in self.options],
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
        )
