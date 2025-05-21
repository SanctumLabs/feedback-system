from typing import Optional

from pydantic import ConfigDict

from app.shared import RequiredStr
from app.api.common.request_dtos import BaseRequest


class CreateNpsSurveyResponseRequest(BaseRequest):
    survey_id: RequiredStr
    user_id: Optional[str] = None
    score: int
    feedback: Optional[str] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "survey_id": "12345-56778-123456",
                "user_id": "12345-56778-123456",
                "score": 10,
                "feedback": "Great product, I love it!",
            }
        },
    )
