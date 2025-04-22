from typing import Optional
from pydantic import ConfigDict
from app.shared import RequiredStr

from app.api.common.request_dtos import BaseRequest


class UpdateQuestionOptionRequest(BaseRequest):
    identifier: Optional[RequiredStr] = None
    text: Optional[str] = None
    value: Optional[int] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "identifier": "12345-3456-2345",
                "text": "New Question",
                "value": 1,
            }
        },
    )
