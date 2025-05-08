from dataclasses import dataclass
from app.core.entities.entity import Entity
from app.core.mixins import BusinessRuleValidationMixin


@dataclass(frozen=True)
class AggregateRoot(BusinessRuleValidationMixin, Entity):
    """Consists of 1+ entities, Spans transaction boundaries"""
