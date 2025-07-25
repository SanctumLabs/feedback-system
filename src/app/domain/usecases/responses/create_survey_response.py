"""
Use case to create a new survey response. This handles validation of the survey response received, before creating a new response for a survey
"""

from typing import Annotated
from fastapi import Depends
from app.domain.entities import ResponseEntity
from app.domain.ports.outbound import ResponseWriteRepositoryPort
from app.repositories import response_write_repository_dep
from app.core.usecase import UseCase
from app.domain.usecases.responses.exceptions import CreateSurveyResponseException
from app.infra.logger import logger, log_function_call


class CreateSurveyResponseUseCase(UseCase):
    def __init__(
        self,
        responseWriteRepo: ResponseWriteRepositoryPort = Depends(
            response_write_repository_dep
        ),
    ):
        self.responseWriteRepo = responseWriteRepo

    @log_function_call()
    async def execute(self, survey_response: ResponseEntity) -> ResponseEntity:
        """
        Handles validation logic before creating a new survey response
        Args:
            survey_response(ResponseEntity): Survey Response entity
        Returns:
        """
        if not survey_response:
            logger.error("Invalid survey response data provided")
            raise CreateSurveyResponseException("Invalid survey response provided")
        try:

            def on_commit(db_session):
                logger.info("Callback invoked on commit")

            logger.info(f"creating new survey response: {survey_response}")
            created_survey_response = await self.responseWriteRepo.add(
                survey_response, on_commit
            )
            return created_survey_response
        except Exception as e:
            logger.error(f"Failed to create survey response with error: {str(e)}")
            raise CreateSurveyResponseException("Failed to create survey response")


CreateSurveyResponseUseCaseDep = Annotated[
    CreateSurveyResponseUseCase, Depends(CreateSurveyResponseUseCase)
]
