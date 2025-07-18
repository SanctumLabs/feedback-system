from dataclasses import dataclass, field
from cyksuid.v2 import ksuid


@dataclass(frozen=True)
class UniqueId:
    value: str = field(default_factory=lambda: str(ksuid()), hash=True)

    @classmethod
    def next_id(cls) -> "UniqueId":
        """
        Generates the next id
        Args:
            token: Token is optional and is the characters used to generate a unique ID
            size: is optional and is the size of the id to generate

        Returns:
            A unique generated id
        """
        return cls()

    def __len__(self) -> int:
        return len(self.value)

    def __eq__(self, other: "UniqueId") -> bool:
        if not isinstance(other, UniqueId):
            return False
        return self.value == other.value
