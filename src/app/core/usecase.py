from typing import Any, Optional
from abc import abstractmethod
from app.core.mixins import BusinessRuleValidationMixin


class UseCase(BusinessRuleValidationMixin):
    """
    UseCase carry domain knowledge that does not fit naturally in entities and value objects
    """

    @abstractmethod
    def execute(self, request: Any) -> Optional[Any]:
        raise NotImplementedError("Not yet implemented")
