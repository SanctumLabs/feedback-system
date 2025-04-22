from __future__ import annotations

from typing import List, Optional
from datetime import date, datetime

from pydantic import ConfigDict

from app.api.common.response_dtos import BaseResponse
from app.domain.entities import SurveyType, SurveyStatus
from app.api.dtos.responses.question_response import QuestionResponse


class SurveyClientResponse(BaseResponse):
    """A client response for a survey

    Args:
        BaseResponse (_type_): _description_
    """
    id: str
    title: str
    survey_type: SurveyType
    status: Optional[SurveyStatus] = SurveyStatus.ACTIVE
    questions: List[QuestionResponse] = []

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "12340567605432134",
                "title": "New Survey",
                "survey_type": SurveyType.NPS,
                "status": SurveyStatus.ACTIVE,
                "created_at": "2022-05-09T18:19:24.213022+00:00",
                "updated_at": "2022-05-09T18:19:24.213022+00:00",
                "deleted_at": None,
                "questions": [
                    {
                        "id": "12340567605432134",
                        "question": "New Question",
                        "question_type": "RATING",
                        "options": [{"text": "New Option", "value": 1}],
                    }
                ]
            }
        },
    )
