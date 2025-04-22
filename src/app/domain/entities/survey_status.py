"""
Survey status contains the status of the survey
"""

from enum import Enum, StrEnum
import inflection


class SurveyStatus(StrEnum):
    """
    Enum with the status of the survey
    """

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    CUSTOM = "CUSTOM"
    UNKNOWN = "UNKNOWN"

    @classmethod
    def _missing_(cls, value: str) -> "SurveyStatus":
        value = inflection.underscore(value).upper()
        for member in cls:
            if member.value == value:
                return member
        return cls.UNKNOWN
