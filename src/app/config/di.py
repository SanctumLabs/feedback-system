from app.domain.ports.outbound import (
    SurveyWriteRepositoryPort,
    SurveyReadRepositoryPort,
    QuestionReadRepositoryPort,
    QuestionWriteRepositoryPort,
    ResponseReadRepositoryPort,
    ResponseWriteRepositoryPort,
)
from app.repositories import (
    SurveyWriteRepositoryAdapter,
    SurveyReadRepositoryAdapter,
    QuestionReadRepositoryAdapter,
    QuestionWriteRepositoryAdapter,
    ResponseReadRepositoryAdapter,
    ResponseWriteRepositoryAdapter,
)
from app.infra.database import DatabaseClientDep


def survey_write_repository_dep(
    db_client: DatabaseClientDep,
) -> SurveyWriteRepositoryPort:
    return SurveyWriteRepositoryAdapter(db_client)


def survey_read_repository_dep(
    db_client: DatabaseClientDep,
) -> SurveyReadRepositoryPort:
    return SurveyReadRepositoryAdapter(db_client)


def question_read_repository_dep(
    db_client: DatabaseClientDep,
) -> QuestionReadRepositoryPort:
    return QuestionReadRepositoryAdapter(db_client)


def question_write_repository_dep(
    db_client: DatabaseClientDep,
) -> QuestionWriteRepositoryPort:
    return QuestionWriteRepositoryAdapter(db_client)


def response_read_repository_dep(
    db_client: DatabaseClientDep,
) -> ResponseReadRepositoryPort:
    return ResponseReadRepositoryAdapter(db_client)


def response_write_repository_dep(
    db_client: DatabaseClientDep,
) -> ResponseWriteRepositoryPort:
    return ResponseWriteRepositoryAdapter(db_client)
