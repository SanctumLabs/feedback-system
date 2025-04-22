from typing import Optional, List

from pydantic import ConfigDict

from app.api.common.response_dtos import BaseResponse
from app.domain.entities import QuestionType
from app.api.dtos.responses.question_option_response import QuestionOptionResponse


class QuestionResponse(BaseResponse):
    id: str
    text: str
    order: int
    required: Optional[bool] = False
    question_type: QuestionType
    options: List[QuestionOptionResponse] = []

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "text": "New Question",
                "order": 1,
                "required": False,
                "options": [{"text": "New Option", "value": 1}],
            }
        },
    )
