from typing import Any, Dict, Type, cast
from pydantic import BaseModel


def get_schema_example(model: Type[BaseModel]) -> Dict[str, Any]:
    json_schema_extra = model.model_config.get("json_schema_extra", {})

    if isinstance(json_schema_extra, dict):
        return cast(Dict[str, Any], json_schema_extra.get("example", {}))

    return {}
