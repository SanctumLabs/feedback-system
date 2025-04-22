from typing import Optional, List

from pydantic import ConfigDict

from app.shared import RequiredStr
from app.api.common.request_dtos import BaseRequest
from app.domain.entities import QuestionType
from app.api.dtos.requests.create_option_request import CreateQuestionOptionRequest


class CreateQuestionRequest(BaseRequest):
    text: RequiredStr
    order: int
    required: Optional[bool] = False
    question_type: QuestionType
    options: List[CreateQuestionOptionRequest] = []

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "text": "New Question",
                "order": 1,
                "required": False,
                "question_type": QuestionType.MULTIPLE_CHOICE,
                "options": [
                    {
                        "text": "New Option", 
                        "value": 1,
                    },
                    {
                        "text": "New Option 2", 
                        "value": 2,
                    }
                ],
            }
        },
    )
