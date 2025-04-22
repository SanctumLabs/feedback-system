from typing import Any
from pydantic import BaseModel, ConfigDict, field_validator


class BaseRequest(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    @field_validator("*")
    @classmethod
    def empty_str_to_none(cls, v: Any) -> Any:  # noqa: N805
        if v == "":
            return None

        return v
