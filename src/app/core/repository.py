"""
Contains Generic Repository that is used to handle CRUD operations against a data source.
"""

from typing import Iterator, Optional, Callable, Any
from abc import ABCMeta, abstractmethod
from app.core.entities.unique_id import UniqueId
from app.core.entities.entity import Entity

Callback = Callable[[Any], None]


class ReadRepository(metaclass=ABCMeta):
    """A generic read repository"""

    @abstractmethod
    def get_by_id(self, id: str, callback: Optional[Callback] = None) -> Entity:
        """
        Retrieves a record from a datasource given its ID
        Args:
            id (str): unique identifier for the entity
        Returns:
            Entity if found
        """
        raise NotImplementedError()

    @abstractmethod
    def get_all(self, callback: Optional[Callback] = None) -> Iterator[Entity]:
        """
        Retrieves all records from a given data source
        Returns:
            Collection of Entity records
        """
        raise NotImplementedError()


class WriteRepository(metaclass=ABCMeta):
    """A generic write repository"""

    @abstractmethod
    def add(self, entity: Entity, callback: Optional[Callback] = None) -> Entity:
        """
        Adds records to a datasource
        Args:
            entity (Entity): Entity to persist or add to a datasource
        Returns:
            entity (Entity)
        """
        raise NotImplementedError()

    @abstractmethod
    def remove(self, identifier: str, callback: Optional[Callback] = None):
        """
        Removed entity record from datasource. Depending on the implementation this could raise a NotFoundException if
        the entity does not exist in the datasource.
        Args:
            identifier (str): ID of Entity to remove
        Returns:
            None
        """
        raise NotImplementedError()

    @abstractmethod
    def update(self, request: Any, callback: Optional[Callback] = None) -> Entity:
        """
        Updates a given entity record at the datasource. Note that this does not perform an upsert if the record does
        not exist. If the record is non-existent a NotFoundException will be raised. The caller will need to handle this
        exception appropriately.
        Args:
            request (Any): the request that will contain the fields to update for the given entity
        Returns:
            None
        """
        raise NotImplementedError()

    @staticmethod
    def next_id() -> UniqueId:
        """
        Convenience function that can be used to get a newly generated unique ID
        Returns: UniqueId
        """
        return UniqueId()
