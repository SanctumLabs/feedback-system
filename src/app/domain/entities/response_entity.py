"""
SMS Entity that represents an SMS in the system.
"""

from typing import Dict, Optional
from pydantic import BaseModel
from app.core.entities import Entity, UniqueId
from app.domain.entities.score_value import Score
from app.domain.entities.comment_value import Comment


class ResponseEntity(BaseModel, Entity):
    """
    Response Entity contains the response from a user and contains their score, comment feedback and date it was submitted

    Args:
        respondent_id (str): Respondent ID
        survey_id (str): Survey ID
        score (Score): Score
        comment (Optional[Comment]): Comment
    """

    id: UniqueId = Entity.next_id()
    user_id: Optional[str] = None
    survey_id: str
    score: Score
    comment: Optional[Comment] = None

    @staticmethod
    def from_dict(
        data: Dict[str, str], survey_identifier: Optional[str] = None
    ) -> "ResponseEntity":
        # either use a uniquely generated ID or the one provided
        uniqueId = Entity.next_id()
        identifier = data.get("identifier", uniqueId.value)

        user_id = data.get("user_id", None)
        survey_id = data.get("survey_id", survey_identifier)
        score = data.get("score", None)
        comment = data.get("feedback", None)

        if not survey_id:
            raise ValueError(
                "Survey ID is required when creating a new response entity."
            )

        if not score:
            raise ValueError("Score is required when creating a new response entity.")

        return ResponseEntity(
            id = UniqueId(identifier),
            user_id=user_id,
            survey_id=survey_id,
            score=Score(score),
            comment=Comment(comment) if comment else None,
        )

    def to_dict(self) -> Dict[str, str]:
        return dict(
            id=self.id.value,
            user_id=self.user_id,
            survey_id=self.survey_id,
            score=self.score.value,
            comment=self.comment.value if self.comment else None,
            created_at=self.created_at,
            updated_at=self.updated_at,
            deleted_at=self.deleted_at,
        )

    def __eq__(self, other: "ResponseEntity") -> bool:
        return self.id == other.id
