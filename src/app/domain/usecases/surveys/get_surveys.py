"""
Use case to retrieve all surveys.
"""

from typing import Annotated, Sequence
from fastapi import Depends
from app.domain.entities import SurveyEntity
from app.domain.ports.outbound import SurveyReadRepositoryPort
from app.repositories import survey_read_repository_dep
from app.infra.logger import logger
from app.core.usecase import UseCase
from app.domain.usecases.surveys.exceptions import GetAllSurveysException


class GetAllSurveysUseCase(UseCase):
    def __init__(
        self,
        surveyReadRepo: SurveyReadRepositoryPort = Depends(
            survey_read_repository_dep
        ),
    ):
        self.surveyReadRepo = surveyReadRepo

    async def execute(self) -> Sequence[SurveyEntity]:
        """
        Retrieves surveys from the repository.
        Returns:
            Sequence[SurveyEntity]
        """
        try:
            def on_commit(db_session):
                logger.info(f"{__name__}> Callback invoked on commit")
                
            logger.info(f"{__name__}> retrieving surveys")
            surveys = await self.surveyReadRepo.get_all(on_commit)
            return surveys
        except Exception as e:
            logger.error(f"{__name__}> Failed to create survey Err: {e}", e)
            raise GetAllSurveysException("Failed to retrieve surveys")


GetAllSurveysUseCaseDep = Annotated[GetAllSurveysUseCase, Depends(GetAllSurveysUseCase)]
