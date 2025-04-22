"""
Question repository
"""

from abc import ABCMeta
from app.core.repository import ReadRepository
from app.core.repository import WriteRepository


class QuestionReadRepositoryPort(ReadRepository, metaclass=ABCMeta):
    """
    Question read repository to perform read operations on question data
    """


class QuestionWriteRepositoryPort(WriteRepository, metaclass=ABCMeta):
    """
    Question write repository to perform read operations on question data
    """
