"""
Use case to retrieve all surveys.
"""

from typing import Annotated
from fastapi import Depends
from app.domain.entities import SurveyEntity
from app.domain.ports.outbound import SurveyReadRepositoryPort
from app.repositories import survey_read_repository_dep
from app.infra.logger import logger
from app.core.usecase import UseCase
from app.domain.usecases.surveys.exceptions import GetSurveyByIdException
from app.infra.logger import logger, log_function_call


class GetSurveyByIdUseCase(UseCase):
    def __init__(
        self,
        surveyReadRepo: SurveyReadRepositoryPort = Depends(survey_read_repository_dep),
    ):
        self.surveyReadRepo = surveyReadRepo

    @log_function_call()
    async def execute(self, uuid: str) -> SurveyEntity:
        """
        Retrieves a survey with a given ID from the repository.
        Returns:
            SurveyEntity
        """
        try:

            def on_commit(db_session):
                logger.info(f"{__name__}> Callback invoked on commit")

            logger.info(f"{__name__}> retrieving survey {uuid}")
            survey = await self.surveyReadRepo.get_by_id(uuid, on_commit)
            return survey
        except Exception as e:
            logger.error(f"{__name__}> Failed to get survey {uuid} Err: {str(e)}")
            raise GetSurveyByIdException("Failed to retrieve survey {uuid}")


GetSurveyByIdUseCaseDep = Annotated[GetSurveyByIdUseCase, Depends(GetSurveyByIdUseCase)]
