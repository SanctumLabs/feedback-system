from typing import Optional
from dataclasses import dataclass, field
from datetime import datetime
from app.core.entities.unique_id import UniqueId


@dataclass(frozen=True, kw_only=True)
class Entity:
    id: UniqueId = field(hash=True, default_factory=UniqueId.next_id)
    created_at: Optional[datetime] = field(default=datetime.now)
    updated_at: Optional[datetime] = field(default=datetime.now)
    deleted_at: Optional[datetime] = field(default=None)

    @classmethod
    def next_id(cls) -> UniqueId:
        return UniqueId.next_id()

    def __eq__(self, other: "Entity") -> bool:
        if not isinstance(other, Entity):
            return False
        return other.id == self.id
