from __future__ import annotations

from typing import List

from pydantic import ConfigDict

from app.api.common.response_dtos import BaseListResponse
from app.api.dtos.responses.survey_client_response import SurveyClientResponse
from app.api.utils import get_schema_example

class ListSurveyClientResponse(BaseListResponse):
    surveys: List[SurveyClientResponse]

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "surveys": [
                    get_schema_example(SurveyClientResponse)
                ],
            }
        },
    )
