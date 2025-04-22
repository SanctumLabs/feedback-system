from typing import Optional, List

from pydantic import ConfigDict

from app.shared import RequiredStr
from app.api.common.request_dtos import BaseRequest
from app.domain.entities import QuestionType
from app.api.dtos.requests.update_option_request import UpdateQuestionOptionRequest


class UpdateQuestionRequest(BaseRequest):
    identifier: Optional[RequiredStr] = None
    text: Optional[str] = None
    order: Optional[int] = None
    required: Optional[bool] = False
    question_type: Optional[QuestionType] = None
    options: List[UpdateQuestionOptionRequest] = []

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "identifier": "12345-3456-2345",
                "text": "New Question",
                "order": 1,
                "required": False,
                "options": [{"text": "New Option", "value": 1}],
            }
        },
    )

