"""
Question repository
"""

from abc import ABCMeta
from app.core.repository import ReadRepository
from app.core.repository import WriteRepository


class ResponseReadRepositoryPort(ReadRepository, metaclass=ABCMeta):
    """
    Response read repository to perform read operations on response data
    """


class ResponseWriteRepositoryPort(WriteRepository, metaclass=ABCMeta):
    """
    Response write repository to perform read operations on response data
    """
