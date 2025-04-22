"""
Survey service port that defines the contract for the survey service which are implemented by the adapter itself
"""

from abc import ABCMeta
from app.core.service import Service


class SurveyServicePort(Service, metaclass=ABCMeta):
    """
    Survey service to perform operations on surveys
    """
