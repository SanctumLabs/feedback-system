from dataclasses import dataclass
from pydantic import Field
from app.core.entities.value_object import ValueObject

VALID_MESSAGE_LENGTH = 500


@dataclass(frozen=True)
class Comment(ValueObject):
    value: str = Field(title="Comment message value")

    def __post_init__(self):
        """Validate comment string"""
        if len(self.value) >= VALID_MESSAGE_LENGTH:
            raise ValueError(f"Invalid comment {self.value} provided")
