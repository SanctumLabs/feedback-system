from typing import Optional, List

from pydantic import ConfigDict

from app.shared import RequiredStr
from app.api.common.request_dtos import BaseRequest
from app.domain.entities import SurveyType, SurveyStatus
from app.api.dtos.requests.create_question_request import CreateQuestionRequest


class CreateSurveyRequest(BaseRequest):
    title: RequiredStr
    survey_type: SurveyType
    status: Optional[SurveyStatus] = SurveyStatus.ACTIVE
    questions: List[CreateQuestionRequest] = []
    created_by: Optional[str] = "system"

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "New Survey",
                "survey_type": SurveyType.NPS,
                "status": SurveyStatus.ACTIVE,
                "created_by": "12345-56778-123456",
                "questions": [
                    {
                        "text": "New Question",
                        "question_type": "RATING",
                        "order": 1,
                        "options": [{"text": "New Option", "value": 1}],
                    },
                    {
                        "text": "New Question 2",
                        "question_type": "RATING",
                        "order": 2,
                        "options": [{"text": "New Option 2", "value": 2}],
                    },
                ],
            }
        },
    )
