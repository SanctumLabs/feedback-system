"""
Question Option Entity that represents an option in a multi-choice question in the system.
"""

from typing import Dict, Optional
from pydantic import BaseModel
from app.core.entities import Entity, UniqueId


class QuestionOptionEntity(BaseModel, Entity):
    """
    Question Option Entity contains an option in a multi-choice question
    Args:
        survey_id (str): The survey id this question is attached to
        question_id (str): The question ID this option is attached to
        text (str): The test of the question option
        value (int): The value of the question option
    """

    id: UniqueId = Entity.next_id()
    question_id: str
    text: str
    value: int

    @staticmethod
    def from_dict(
        data: Dict[str, str], question_identifier: Optional[str] = None
    ) -> "QuestionOptionEntity":
        identifier = data.get("identifier", None)
        question_id = data.get("question_id", question_identifier)
        text = data.get("text", None)
        value = data.get("value", None)

        # if there is no identifier, we generate a new one
        if not identifier:
            uniqueId = Entity.next_id()
        else:
            # else we use what was provided
            uniqueId = UniqueId(identifier)

        if not question_id:
            raise ValueError(
                "Question ID is required when creating a new question option entity "
            )

        if not text:
            raise ValueError(
                "Question text is required when creating a new question option entity"
            )

        if not value:
            raise ValueError(
                "Question value is required when creating a new question option entity"
            )

        return QuestionOptionEntity(
            id=uniqueId,
            question_id=question_id,
            text=text,
            value=value,
        )

    def to_dict(self) -> Dict[str, str]:
        return dict(
            id=self.id.value,
            text=self.text,
            value=self.value,
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
        )

    def __eq__(self, other: "QuestionOptionEntity") -> bool:
        return self.id == other.id
