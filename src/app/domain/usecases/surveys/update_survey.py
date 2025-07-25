"""
Use case to update a survey
"""

from typing import Annotated
from fastapi import Depends
from app.domain.entities import SurveyEntity
from app.domain.ports.outbound import SurveyWriteRepositoryPort
from app.repositories import survey_write_repository_dep
from app.infra.logger import logger
from app.core.usecase import UseCase
from app.domain.requests import UpdateSurveyRequest
from app.domain.usecases.surveys.exceptions import UpdateSurveyException
from app.infra.logger import logger, log_function_call


class UpdateSurveyUseCase(UseCase):
    def __init__(
        self,
        surveyWriteRepo: SurveyWriteRepositoryPort = Depends(
            survey_write_repository_dep
        ),
    ):
        self.surveyWriteRepo = surveyWriteRepo

    @log_function_call()
    async def execute(self, request: UpdateSurveyRequest) -> SurveyEntity:
        """
        Update a survey with a given ID from the repository.
        Returns:
            SurveyEntity
        """
        try:

            def on_commit(db_session):
                logger.info(
                    f"{__name__}> Invoking callback on commit of updating survey"
                )

            logger.info(f"{__name__}> updating survey {request.identifier}")
            survey = await self.surveyWriteRepo.update(request, on_commit)
            return survey
        except Exception as e:
            logger.error(
                f"{__name__}> Failed to get survey {request.identifier} Err: {str(e)}"
            )
            raise UpdateSurveyException(f"Failed to update survey {request.identifier}")


UpdateSurveyUseCaseDep = Annotated[UpdateSurveyUseCase, Depends(UpdateSurveyUseCase)]
