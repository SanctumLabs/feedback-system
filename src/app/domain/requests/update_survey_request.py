"""
Request objects that are used when update a survey
"""

from typing import Optional, List, Dict
from app.domain.entities import SurveyStatus, SurveyType, QuestionType
from typing import Optional


class UpdateQuestionOptionRequest:
    """Update question option request
    All fields are optional, including the identifier, this is because a request could come in to include a new question option to a question that is not there.
    If the question option does exist, then the identifier will be required
    """

    def __init__(
        self,
        identifier: Optional[str] = None,
        text: Optional[str] = None,
        value: Optional[int] = None,
    ):
        self.identifier = identifier
        self.text = text
        self.value = value

    @staticmethod
    def from_dict(data: Dict[str, str]) -> "UpdateQuestionOptionRequest":
        identifier = data.get("identifier", None)
        text = data.get("text", None)
        value = data.get("value", None)

        return UpdateQuestionOptionRequest(
            identifier=identifier,
            text=text,
            value=value,
        )


class UpdateQuestionRequest:
    def __init__(
        self,
        identifier: Optional[str] = None,
        text: Optional[str] = None,
        order: Optional[int] = None,
        required: Optional[bool] = False,
        question_type: Optional[QuestionType] = None,
        options: List[UpdateQuestionOptionRequest] = [],
    ):
        self.identifier = identifier
        self.text = text
        self.order = order
        self.required = required
        self.question_type = question_type
        self.options = options

    @staticmethod
    def from_dict(data: Dict[str, str]) -> "UpdateQuestionRequest":
        identifier = data.get("identifier", None)
        text = data.get("text", None)
        order = data.get("order", None)
        required = data.get("required", None)
        question_type = data.get("question_type", None)
        options: List[Dict[str, str]] = data.get("options", [])

        return UpdateQuestionRequest(
            identifier=identifier,
            text=text,
            order=order,
            required=required,
            question_type=QuestionType(question_type) if question_type else None,
            options=(
                [UpdateQuestionOptionRequest.from_dict(option) for option in options]
            ),
        )


class UpdateSurveyRequest:
    def __init__(
        self,
        identifier: str,
        title: Optional[str] = None,
        survey_type: Optional[SurveyType] = None,
        status: Optional[SurveyStatus] = None,
        questions: List[UpdateQuestionRequest] = [],
    ):
        self.identifier = identifier
        self.title = title
        self.survey_type = survey_type
        self.status = status
        self.questions = questions

    @staticmethod
    def from_dict(uuid: str, data: Dict[str, str]) -> "UpdateSurveyRequest":
        title = data.get("title", None)
        survey_type = data.get("survey_type", None)
        status = data.get("status", None)
        questions: List[Dict[str, str]] = data.get("questions", [])

        return UpdateSurveyRequest(
            identifier=uuid,
            title=title,
            survey_type=SurveyType(survey_type) if survey_type else None,
            status=SurveyStatus(status) if status else None,
            questions=(
                [UpdateQuestionRequest.from_dict(question) for question in questions]
            ),
        )
