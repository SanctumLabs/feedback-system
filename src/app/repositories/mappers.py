"""
Contains public functions to handle mapping between Database models and Domain entities
"""

from datetime import datetime, timezone

from app.core.entities.unique_id import UniqueId
from app.domain.entities import (
    ResponseEntity,
    SurveyEntity,
    QuestionEntity,
    QuestionOptionEntity,
    SurveyStatus,
    QuestionType,
    SurveyType,
    Score,
    Comment,
)
from app.repositories.models import (
    Response,
    Survey,
    Question,
    QuestionOption,
)


def map_response_model_to_entity(model: Response) -> ResponseEntity:
    """
    Map from Response model to Response Entity
    Args:
        model: represents a record in the database
    Returns:
        Response domain entity
    """
    response_id = UniqueId(value=model.identifier)
    survey_id = model.survey_id
    user_id = model.user_id
    score = model.score
    feedback = model.feedback

    created_at = model.created_at
    updated_at = model.updated_at
    deleted_at = model.deleted_at

    return ResponseEntity(
        id=response_id,
        survey_id=survey_id,
        user_id=user_id,
        score=Score(score),
        comment=Comment(feedback) if feedback else None,
        created_at=created_at,
        updated_at=updated_at,
        deleted_at=deleted_at,
    )


def map_response_entity_to_model(entity: ResponseEntity) -> Response:
    """
    Maps a Response Domain Entity to an Response model for persistence in a database
    Args:
        entity: Response domain entity
    Returns:
        Response Model
    """
    return Response(
        identifier=entity.id.value,
        survey_id=entity.survey_id,
        user_id=entity.user_id,
        score=entity.score.value,
        feedback=entity.comment.value if entity.comment else None,
        updated_at=datetime.now(tz=timezone.utc),
    )


def map_question_option_model_to_entity(
    model: QuestionOption,
) -> QuestionOptionEntity:
    """
    Maps an QuestionOptionModel to an QuestionOptionEntity Domain entity
    Args:
        model: QuestionOptionModel represents a question option record in the database
    Returns:
        Question Option domain entity
    """
    return QuestionOptionEntity(
        id=UniqueId(model.identifier),
        question_id=model.question_id,
        text=model.text,
        value=model.value,
        updated_at=datetime.now(tz=timezone.utc),
    )


def map_question_option_entity_to_model(
    entity: QuestionOptionEntity,
) -> QuestionOption:
    """
    Maps a question option domain entity to an question option model that is mapped to a record in the database
    Args:
        entity: question option domain entity
    Returns:
        Question option model which is a representation of a record in the database
    """
    return QuestionOption(
        identifier=entity.id.value,
        question_id=entity.question_id,
        text=entity.text,
        value=entity.value,
        updated_at=datetime.now(tz=timezone.utc),
    )


def map_question_model_to_entity(model: Question) -> QuestionEntity:
    """
    Map from question model to question Entity
    Args:
        model: represents a record in the database
    Returns:
        question domain entity
    """
    identifier = UniqueId(value=model.identifier)
    survey_id = model.survey_id
    text = model.text
    question_type = model.question_type
    order = model.order
    is_required = model.is_required

    created_at = model.created_at
    updated_at = model.updated_at
    deleted_at = model.deleted_at

    return QuestionEntity(
        id=identifier,
        survey_id=survey_id,
        text=text,
        question_type=QuestionType(question_type),
        order=order,
        required=is_required,
        options=[
            map_question_option_model_to_entity(option) for option in model.options
        ],
        created_at=created_at,
        updated_at=updated_at,
        deleted_at=deleted_at,
    )


def map_question_entity_to_model(entity: QuestionEntity) -> Question:
    """
    Maps a question Domain Entity to a question model for persistence in a database
    Args:
        entity: question domain entity
    Returns:
        question Model
    """
    return Question(
        identifier=entity.id.value,
        survey_id=entity.survey_id,
        text=entity.text,
        question_type=entity.question_type.value,
        is_required=entity.required,
        order=entity.order,
        options=[
            map_question_option_entity_to_model(option) for option in entity.options
        ],
        updated_at=datetime.now(tz=timezone.utc),
    )


def map_survey_model_to_entity(model: Survey) -> SurveyEntity:
    """
    Map from survey model to survey Entity
    Args:
        model: represents a record in the database
    Returns:
        survey domain entity
    """
    identifier = UniqueId(value=model.identifier)
    user_id = model.user_id
    title = model.title
    survey_type = model.survey_type
    status = model.status

    created_at = model.created_at
    updated_at = model.updated_at
    deleted_at = model.deleted_at

    return SurveyEntity(
        id=identifier,
        user_id=user_id,
        title=title,
        survey_type=SurveyType(survey_type),
        status=SurveyStatus(status),
        questions=[
            map_question_model_to_entity(question) for question in model.questions
        ],
        responses=[
            map_response_model_to_entity(response) for response in model.responses
        ],
        created_at=created_at,
        updated_at=updated_at,
        deleted_at=deleted_at,
    )


def map_survey_entity_to_model(entity: SurveyEntity) -> Survey:
    """
    Maps a question Domain Entity to a question model for persistence in a database
    Args:
        entity: question domain entity
    Returns:
        question Model
    """
    return Survey(
        identifier=entity.id.value,
        user_id=entity.created_by,
        title=entity.title,
        survey_type=entity.survey_type.value,
        status=entity.status.value,
        questions=[
            map_question_entity_to_model(question) for question in entity.questions
        ],
        updated_at=datetime.now(tz=timezone.utc),
    )
