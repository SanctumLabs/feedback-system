"""
Use case to deleting a survey
"""

from typing import Annotated
from fastapi import Depends
from app.domain.ports.outbound import SurveyWriteRepositoryPort
from app.repositories import survey_write_repository_dep
from app.core.usecase import UseCase
from app.domain.usecases.surveys.exceptions import UpdateSurveyException
from app.infra.logger import logger, log_function_call


class DeleteSurveyUseCase(UseCase):
    def __init__(
        self,
        surveyWriteRepo: SurveyWriteRepositoryPort = Depends(
            survey_write_repository_dep
        ),
    ):
        self.surveyWriteRepo = surveyWriteRepo

    @log_function_call()
    async def execute(self, identifier: str):
        """
        Deletes a survey with a given ID from the repository.
        """
        try:

            def on_commit(db_session):
                logger.info(
                    f"{__name__}> Invoking callback on commit of deleting a survey"
                )

            logger.info(f"Deleting survey {identifier}")
            survey = await self.surveyWriteRepo.remove(identifier, on_commit)
            return survey
        except Exception as e:
            logger.error(f"Failed to get survey {identifier} with error: {str(e)}")
            raise UpdateSurveyException(f"Failed to update survey {identifier}")


DeleteSurveyUseCaseDep = Annotated[DeleteSurveyUseCase, Depends(DeleteSurveyUseCase)]
