"""
Question Option Model represents a question option record in a Database
"""

from __future__ import annotations
from typing import Dict, Union, Optional, TYPE_CHECKING
from datetime import datetime

from sqlalchemy import Column, String, UniqueConstraint, ForeignKey, Integer
from sqlalchemy.orm import Mapped, relationship, mapped_column
from app.repositories.models.base import Base

if TYPE_CHECKING:
    from app.repositories.models.question_model import Question
    from app.repositories.models.question_option_model import QuestionOption


class QuestionOption(Base):
    """
    Represents a Question option record in the database
    """

    __table_args__ = (
        UniqueConstraint(
            "question_id",
            "text",
            "value",
            name="question_option_question_text_value_constraint",
        ),
        {"schema": "feedback"},
    )
    question_id: Mapped[String] = mapped_column(
        ForeignKey("feedback.questions.identifier")
    )
    text = Column(String, name="text", nullable=False)
    value = Column(Integer, name="value", nullable=False)

    question: Mapped["Question"] = relationship(back_populates="options")

    def __repr__(self):
        """String Representation of a Question Option record"""
        return (
            f"QuestionOption(id={self.uuid}, identifier={self.identifier} created_on={self.created_at}, "
            f"updated_on={self.updated_at}, "
            f"updated_by={self.updated_by}, deleted_at={self.deleted_at}, title={self.text}, "
            f"status={self.value}, question_id={self.question_id})"
        )

    def to_dict(self) -> Dict[str, Union[str, datetime, Optional[QuestionOption]]]:
        """
        Converts this record to a dictionary
        Returns: Dictionary representation of this database record
        """
        return dict(
            id=self.uuid,
            identifier=self.identifier,
            question_id=self.question_id,
            text=self.text,
            value=self.value,
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
        )
