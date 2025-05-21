from typing import Optional

from pydantic import ConfigDict

from app.api.common.response_dtos import BaseResponse


class Response(BaseResponse):
    id: str
    user_id: Optional[str] = None
    survey_id: str
    score: int
    comment: Optional[str] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "12342804203842041",
                "user_id": "ceqr9-832boeina034b3a",
                "survey_id": "ceqr9-rene-reaea-rea",
                "score": 10,
                "comment": "Awesome!",
            }
        },
    )
