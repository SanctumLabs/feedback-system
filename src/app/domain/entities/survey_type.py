"""
Survey Type contains the type of the survey
"""

from enum import Enum, StrEnum
import inflection


class SurveyType(StrEnum):
    """
    Enum with the types of the survey
    """

    NPS = "NPS"
    CSAT = "CSAT"
    CES = "CES"
    CUSTOM = "CUSTOM"
    UNKNOWN = "UNKNOWN"

    @classmethod
    def _missing_(cls, value: str) -> "SurveyType":
        value = inflection.underscore(value).upper()
        for member in cls:
            if member.value == value:
                return member
        return cls.UNKNOWN
