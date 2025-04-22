from pydantic import ConfigDict

from app.shared import RequiredStr
from app.api.common.response_dtos import BaseResponse


class QuestionOptionResponse(BaseResponse):
    id: str
    text: RequiredStr
    value: int

    model_config = ConfigDict(
        json_schema_extra={"example": {"text": "New Question", "value": 1}},
    )
