from dataclasses import dataclass
from pydantic import Field
from app.core.entities.value_object import ValueObject


@dataclass(frozen=True)
class Score(ValueObject):
    value: int = Field(title="Feedback score value")

    def __post_init__(self):
        """Validate score value"""
        if self.value < 0 or self.value > 10:
            raise ValueError(f"Invalid score value {self.value} provided")
