"""
Contains Generic business service that is used to handle business operations. This will typically contain instances/dependencies to specific use cases
"""

from typing import Iterator, Any
from abc import ABCMeta, abstractmethod
from app.core.entities.entity import Entity


class Service(metaclass=ABCMeta):
    """A generic service that handles business logic"""

    @abstractmethod
    def get_by_id(self, id: str) -> Entity:
        """
        Retrieves a record from a datasource given its ID
        Args:
            id (str): unique identifier for the entity
        Returns:
            Entity if found
        """
        raise NotImplementedError()

    @abstractmethod
    def get_all(self) -> Iterator[Entity]:
        """
        Retrieves all records from a given data source
        Returns:
            Collection of Entity records
        """
        raise NotImplementedError()

    @abstractmethod
    def add(self, entity: Entity) -> Entity:
        """
        Adds records to a datasource
        Args:
            entity (Entity): Entity to persist
        Returns:
            entity (Entity)
        """
        raise NotImplementedError()

    @abstractmethod
    def remove(self, id: str):
        """
        Removed entity record from datasource. Depending on the implementation this could raise a NotFoundException if
        the entity does not exist in the datasource.
        Args:
            id (str): Entity ID to remove
        Returns:
            None
        """
        raise NotImplementedError()

    @abstractmethod
    def update(self, request: Any) -> Entity:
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
