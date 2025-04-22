from pydantic import BaseModel, ConfigDict
from typing import Any, Dict, Generic, Optional, Type, TypeVar
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from starlette.status import (
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED,
    HTTP_403_FORBIDDEN,
    HTTP_404_NOT_FOUND,
    HTTP_429_TOO_MANY_REQUESTS,
)

DataT = TypeVar("DataT")


class BaseResponse(BaseModel):
    """
    A base class for creating typed response payloads from API end-points.

    ```python
    class CreateBusinessResponse(BaseResponse):
        uuid: str
        name: str
        company_registration_number: Optional[str] = None

        model_config = ConfigDict(
            json_schema_extra={
                "example": {
                    "uuid": "694045019-25dfa7ea-6f5e-47e4-ae5c-9162236e1f2c",
                    "name": "Brown Group",
                    "company_registration_number": "1952/300265/07"
                }
            },
        )
    ```
    """

    model_config = ConfigDict(
        from_attributes=True, json_schema_serialization_defaults_required=True
    )


class ApiResponse(BaseModel, Generic[DataT]):
    """
    `ApiResponse` is our standard response format used

    ```json
    {
        "status": 200,
        "data": {
            "user": {
                "uuid": "694045019-25dfa7ea-6f5e-47e4-ae5c-9162236e1f2c",
                "first_name": "Bob"
            },
        "message": "User created successfully"
    }
    ```
    """

    model_config = ConfigDict(json_schema_serialization_defaults_required=True)

    status: int = HTTP_200_OK
    data: DataT = Field(default=None)  # type: ignore
    message: Optional[str] = None


class ForbiddenResponse(ApiResponse):
    status: int = HTTP_403_FORBIDDEN
    message: Optional[str] = "Forbidden"
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"status": HTTP_403_FORBIDDEN, "message": "Forbidden"}
        }
    )


class NotFoundResponse(ApiResponse):
    status: int = HTTP_404_NOT_FOUND
    message: Optional[str] = "Not found"
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"status": HTTP_404_NOT_FOUND, "message": "Not found"}
        }
    )


class BadRequestResponse(ApiResponse):
    status: int = HTTP_400_BAD_REQUEST
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": HTTP_400_BAD_REQUEST,
                "message": "Something went wrong, please check the error messages below",
                "data": {
                    "errors": {
                        "email": ["This field is required"],
                    },
                },
            }
        }
    )


class UnauthorizedResponse(ApiResponse):
    status: int = HTTP_401_UNAUTHORIZED
    message: Optional[str] = "Unauthorized"
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"status": HTTP_401_UNAUTHORIZED, "message": "Unauthorized"}
        }
    )


class RateLimitExceededResponse(ApiResponse):
    status: int = HTTP_429_TOO_MANY_REQUESTS
    message: Optional[str] = "Too Many Requests"
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": HTTP_429_TOO_MANY_REQUESTS,
                "message": "Too Many Requests",
            }
        }
    )


def example_response(
    example: Optional[ApiResponse] = None,
    description: Optional[str] = None,
    model: Optional[Type[BaseModel]] = None,
) -> Dict[str, Any]:
    response: Dict[str, Any] = {}

    if description:
        response["description"] = description
    if model:
        response["model"] = model
    if example:
        response["content"] = {"application/json": {"example": example.dict()}}

    return response


example_validation_error_response = example_response(
    description="Validation Error", model=BadRequestResponse
)

example_unauthorized_error_response = example_response(
    description="Unauthorized", model=UnauthorizedResponse
)
example_forbidden_error_response = example_response(
    description="Forbidden", model=ForbiddenResponse
)

example_rate_limit_exceeded_error_response = example_response(
    description="Rate Limit Exceeded Error", model=RateLimitExceededResponse
)

example_not_found_error_response = example_response(
    description="Not Found Error",
    example=NotFoundResponse(),
)


class BaseResponse(BaseModel):
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None

    model_config = ConfigDict(
        from_attributes=True, json_schema_serialization_defaults_required=True
    )

class BaseListResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True, json_schema_serialization_defaults_required=True
    )


example_not_found_error_response = example_response(
    description="Not Found Error",
    example=NotFoundResponse(),
)
