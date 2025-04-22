from pydantic import ConfigDict

from app.shared import RequiredStr
from app.api.common.request_dtos import BaseRequest


class CreateQuestionOptionRequest(BaseRequest):
    text: RequiredStr
    value: int

    model_config = ConfigDict(
        json_schema_extra={"example": {"text": "New Question", "value": 1}},
    )
