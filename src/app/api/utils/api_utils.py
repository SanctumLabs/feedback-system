from typing import Any, Dict, Optional, Type, cast

from pydantic import BaseModel
from starlette.status import HTTP_200_OK


def api_example(
    status: int = HTTP_200_OK,
    message: Optional[str] = None,
    data: Optional[BaseModel] = None,
    model: Optional[Type] = None,
) -> Dict[str, Any]:
    """
    An OpenAPI example that shows an `ApiResponse` with example data
    nested within it. For example, if you return an `ApiResponse[User]` you can
    include an example response like:

    ```python
    response = {
        200: api_example(model=User)
    }
    ```

    This will utilize the example object in `User.Config.schema_extra` like other
    FastAPI documentation.

    You can also pass in explicit status, data or message payloads.
    """
    example_data = None
    if data:
        example_data = data
    elif model:
        try:
            example_data = model.model_config.get("json_schema_extra", {}).get(
                "example"
            )
        except KeyError:
            pass

    return {
        "content": {
            "application/json": {
                "example": {"status": status, "data": example_data, "message": message}
            }
        }
    }


def get_schema_example(model: Type[BaseModel]) -> Dict[str, Any]:
    """
    Returns an OpenAPI schema example from an existing model.

    This is useful to avoid repetition when documenting schema for a nested model within another model.

    ```python
    class User(BaseModel):
        first_name: str

        model_config = ConfigDict(
            json_schema_extra={
                "example": {
                    "first_name": "Bob"
                }
            },
        )

    class Business(BaseModel):
        name: str
        owner: User

        model_config = ConfigDict(
            json_schema_extra={
                "example": {
                    "name": "Brown Group",
                    "owner": get_schema_example(user)
                }
            },
        )
    ```
    """

    json_schema_extra = model.model_config.get("json_schema_extra", {})

    if isinstance(json_schema_extra, dict):
        return cast(Dict[str, Any], json_schema_extra.get("example", {}))

    return {}
