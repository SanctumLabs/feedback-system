"""
Question Type contains the type of the question
"""

from enum import Enum
import inflection


class QuestionType(Enum):
    """
    Enum with the types of the question
    """

    RATING = "RATING"
    MULTIPLE_CHOICE = "MULTIPLE_CHOICE"
    OPEN_TEXT_ = "OPEN_TEXT"
    UNKNOWN = "UNKNOWN"

    @classmethod
    def _missing_(cls, value: str) -> "QuestionType":
        value = inflection.underscore(value).upper()
        for member in cls:
            if member.value == value:
                return member
        return cls.UNKNOWN
