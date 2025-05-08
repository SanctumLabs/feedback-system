"""
Question Entity that represents a question
"""

from typing import Dict, List, Optional
from pydantic import BaseModel
from app.core.entities import Entity, UniqueId
from app.domain.entities.question_type import QuestionType
from app.domain.entities.question_option import QuestionOptionEntity


class QuestionEntity(BaseModel, Entity):
    """
    Question Entity contains the actual question that was sent to users in a survey
    Args:
        survey_id (str): The survey id this question is attached to
        text (str): Test of the question
        order (int): The order of the question in the survey
        required (bool): Whether the question is required
        type (QuestionType): The type of the question in the survey
    """

    id: UniqueId = Entity.next_id()
    survey_id: str
    text: str
    order: int
    required: bool = False
    question_type: QuestionType
    options: List[QuestionOptionEntity] = []

    @staticmethod
    def from_dict(
        data: Dict[str, str], survey_identifier: Optional[str] = None
    ) -> "QuestionEntity":
        uniqueId = Entity.next_id()

        # if no identifier has been provided, we generate a new one to use
        identifier = data.get("identifier", uniqueId.value)
        survey_id = data.get("survey_id", survey_identifier)
        text = data.get("text", None)
        order = data.get("order", None)
        question_type = data.get("question_type", None)
        required = data.get("required", None)
        options: List[Dict[str, str]] = data.get("options", [])

        if not survey_id:
            raise ValueError(
                "Survey ID is required when creating a new question entity"
            )

        if not text:
            raise ValueError(
                "Question text is required when creating a new question entity"
            )

        if not order:
            raise ValueError(
                "Question order is required when creating a new question entity"
            )

        if not question_type:
            raise ValueError(
                "Question type is required when creating a new question entity"
            )

        return QuestionEntity(
            id=uniqueId,
            survey_id=survey_id,
            text=text,
            order=order,
            question_type=QuestionType(question_type),
            options=[
                QuestionOptionEntity.from_dict(option, identifier) for option in options
            ],
            required=required,
        )

    def to_dict(self) -> Dict[str, str]:
        return dict(
            id=self.id.value,
            text=self.text,
            order=self.order,
            question_type=self.question_type.value,
            required=self.required,
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
            options=[option.to_dict() for option in self.options],
        )

    def __eq__(self, other: "QuestionEntity") -> bool:
        return self.id == other.id
