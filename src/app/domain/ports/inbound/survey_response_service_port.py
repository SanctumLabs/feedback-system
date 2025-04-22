"""
Survey Response service port that defines the contract for responses to surveys which are implemented by the adapter itself
"""

from abc import ABCMeta
from app.core.service import Service


class SurveyResponseServicePort(Service, metaclass=ABCMeta):
    """
    Survey response service to perform operations on survey responses
    """
