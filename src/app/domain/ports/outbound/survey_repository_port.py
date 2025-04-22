"""
Question repository
"""

from abc import ABCMeta
from app.core.repository import ReadRepository
from app.core.repository import WriteRepository


class SurveyReadRepositoryPort(ReadRepository, metaclass=ABCMeta):
    """
    Survey read repository to perform read operations on survey data
    """


class SurveyWriteRepositoryPort(WriteRepository, metaclass=ABCMeta):
    """
    Survey write repository to perform read operations on survey data
    """
