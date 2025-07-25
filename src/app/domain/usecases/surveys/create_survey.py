"""
Use case to create a new survey. This handles validation of the survey received, before creating that survey
"""

from typing import Annotated
from fastapi import Depends
from app.domain.entities import SurveyEntity
from app.domain.ports.outbound import SurveyWriteRepositoryPort
from app.repositories import survey_write_repository_dep
from app.infra.logger import logger
from app.core.usecase import UseCase
from app.domain.usecases.surveys.exceptions import CreateSurveyException
from app.infra.logger import logger, log_function_call


class CreateSurveyUseCase(UseCase):
    def __init__(
        self,
        surveyWriteRepo: SurveyWriteRepositoryPort = Depends(
            survey_write_repository_dep
        ),
    ):
        self.surveyWriteRepo = surveyWriteRepo

    @log_function_call()
    async def execute(self, survey: SurveyEntity) -> SurveyEntity:
        """
        Handles validation logic before creating a new survey
        Args:
            survey: Survey Request
        Returns:
        """
        if not survey:
            logger.error("CreateSurveyUseCase> Invalid survey data provided")
            raise CreateSurveyException("Invalid survey request provided")
        try:

            def on_commit(db_session):
                logger.info("CreateSurveyUseCase> Callback invoked on commit")

            logger.info(f"CreateSurveyUseCase> creating new survey: {survey}")
            created_survey = await self.surveyWriteRepo.add(survey, on_commit)
            return created_survey
        except Exception as e:
            logger.error(f"CreateSurveyUseCase> Failed to create survey Err: {str(e)}")
            raise CreateSurveyException("Failed to create survey")


CreateSurveyUseCaseDep = Annotated[CreateSurveyUseCase, Depends(CreateSurveyUseCase)]
