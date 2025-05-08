from app.api.dtos.responses import (
    SurveyResponse,
    Response,
    QuestionResponse,
    QuestionOptionResponse,
)
from app.domain.entities import (
    SurveyEntity,
    ResponseEntity,
    QuestionEntity,
    QuestionOptionEntity,
)


def map_survey_entity_to_response(survey: SurveyEntity) -> SurveyResponse:
    return SurveyResponse(
        id=survey.id.value,
        title=survey.title,
        survey_type=survey.survey_type,
        status=survey.status,
        created_at=survey.created_at,
        updated_at=survey.updated_at,
        deleted_at=survey.deleted_at if survey.deleted_at else None,
        questions=[
            map_question_entity_to_response(question) for question in survey.questions
        ],
        responses=[
            map_response_entity_to_response(response) for response in survey.responses
        ],
    )


def map_question_entity_to_response(question: QuestionEntity) -> QuestionResponse:
    return QuestionResponse(
        id=question.id.value,
        text=question.text,
        order=question.order,
        required=question.required,
        question_type=question.question_type,
        created_at=question.created_at,
        updated_at=question.updated_at,
        deleted_at=question.deleted_at,
        options=[
            map_question_option_entity_to_response(question)
            for question in question.options
        ],
    )


def map_question_option_entity_to_response(
    option: QuestionOptionEntity,
) -> QuestionOptionResponse:
    return QuestionOptionResponse(
        id=option.id.value,
        text=option.text,
        value=option.value,
        created_at=option.created_at,
        updated_at=option.updated_at,
        deleted_at=option.deleted_at,
    )


def map_response_entity_to_response(response: ResponseEntity) -> Response:
    return Response(
        id=response.id.value,
        user_id=response.user_id,
        survey_id=response.survey_id,
        score=response.score.value,
        comment=response.comment.value if response.comment else None,
        created_at=response.created_at,
        updated_at=response.updated_at,
        deleted_at=response.deleted_at,
    )
