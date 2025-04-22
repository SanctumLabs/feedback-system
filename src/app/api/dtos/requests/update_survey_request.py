from typing import Optional, List

from pydantic import ConfigDict

from app.api.common.request_dtos import BaseRequest
from app.domain.entities import SurveyType, SurveyStatus
from app.api.dtos.requests.update_question_request import UpdateQuestionRequest


class UpdateSurveyRequest(BaseRequest):
    title: Optional[str] = None
    survey_type: Optional[SurveyType] = None
    status: Optional[SurveyStatus] = None
    questions: List[UpdateQuestionRequest] = []

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "New Survey",
                "survey_type": SurveyType.NPS,
                "status": SurveyStatus.ACTIVE,
                "questions": [
                    {
                        "text": "New Question",
                        "question_type": "RATING",
                        "options": [{"text": "New Option", "value": 1}],
                    }
                ],
            }
        },
    )
