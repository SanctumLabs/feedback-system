"""
Survey Entity that represents a survey
"""

from typing import Dict, Optional, List
from pydantic import BaseModel
from app.core.entities import AggregateRoot, Entity, UniqueId
from app.domain.entities.survey_type import SurveyType
from app.domain.entities.survey_status import SurveyStatus
from app.domain.entities.question_entity import QuestionEntity
from app.domain.entities.response_entity import ResponseEntity


class SurveyEntity(BaseModel, AggregateRoot):
    """
    Survey Entity contains the survey that was sent to users to collect feedback.

    Args:
        created_by (str): The user who created the survey
        title (str): Title of the survey
        type (SurveyType): The type of the survey
        status (SurveyStatus): The status of the survey
        questions (List[Question]): The questions in the survey
    """

    id: UniqueId = Entity.next_id()
    created_by: Optional[str] = "system"
    title: str
    survey_type: SurveyType
    status: SurveyStatus
    questions: List[QuestionEntity] = []
    responses: List[ResponseEntity] = []

    @staticmethod
    def from_dict(data: Dict[str, str]) -> "SurveyEntity":
        uniqueId = Entity.next_id()

        # we either use the identifier provided or generate a new one
        identifier = data.get("identifier", uniqueId.value)
        created_by = data.get("created_by", None)
        title = data.get("title", None)
        survey_type = data.get("survey_type", None)
        status = data.get("status", None)
        questions: List[Dict[str, str]] = data.get("questions", [])
        responses: List[Dict[str, str]] = data.get("responses", [])

        if not title:
            raise ValueError("Survey title is required when creating a survey entity")

        if not status:
            raise ValueError("Survey status is required when creating a survey entity")

        if not survey_type:
            raise ValueError("Survey type is required when creating a survey entity")

        return SurveyEntity(
            id=uniqueId,
            created_by=created_by,
            title=title,
            survey_type=SurveyType(survey_type),
            status=SurveyStatus(status),
            questions=[
                QuestionEntity.from_dict(question, identifier) for question in questions
            ],
            responses=[
                ResponseEntity.from_dict(response, identifier) for response in responses
            ],
        )

    def to_dict(self) -> Dict[str, str]:
        return dict(
            id=self.id.value,
            created_by=self.created_by,
            title=self.title,
            status=self.status.value,
            type=self.survey_type.value,
            questions=[question.to_dict() for question in self.questions],
            responses=[response.to_dict() for response in self.responses],
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
        )

    def __eq__(self, other: "SurveyEntity") -> bool:
        return self.id == other.id
