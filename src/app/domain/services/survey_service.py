"""
Survey service that handles business logic for managing surveys
"""

from typing import Annotated, Sequence
from fastapi import Depends
from app.domain.entities import SurveyEntity
from app.domain.requests import UpdateSurveyRequest
from app.domain.usecases import (
    CreateSurveyUseCaseDep,
    GetAllSurveysUseCaseDep,
    GetSurveyByIdUseCaseDep,
    UpdateSurveyUseCaseDep,
    DeleteSurveyUseCaseDep,
)
from app.infra.logger import logger, log_function_call
from app.domain.ports.inbound import SurveyServicePort


class SurveyService(SurveyServicePort):
    def __init__(
        self,
        createSurveyUseCase: CreateSurveyUseCaseDep,
        getAllSurveyUseCase: GetAllSurveysUseCaseDep,
        getSurveyByIdUseCase: GetSurveyByIdUseCaseDep,
        updateSurveyUseCase: UpdateSurveyUseCaseDep,
        deleteSurveyUseCase: DeleteSurveyUseCaseDep,
    ):
        """Creates a new survey service

        Args:
            createSurveyUseCase (CreateSurveyUseCaseDep): Create survey use case
            getAllSurveyUseCase (GetAllSurveysUseCaseDep): get all surveys use case
            getSurveyByIdUseCase (GetSurveyByIdUseCaseDep): get survey by id use case
            updateSurveyUseCase (UpdateSurveyUseCaseDep): update survey use case
            deleteSurveyUseCase (DeleteSurveyUseCaseDep): delete a survey use case
        """
        self.createSurveyUseCase = createSurveyUseCase
        self.getAllSurveyUseCase = getAllSurveyUseCase
        self.getSurveyByIdUseCase = getSurveyByIdUseCase
        self.updateSurveyUseCase = updateSurveyUseCase
        self.deleteSurveyUseCase = deleteSurveyUseCase

    @log_function_call()
    async def add(self, entity: SurveyEntity) -> SurveyEntity:
        logger.info(f"Creating new survey: {entity}")
        try:
            return await self.createSurveyUseCase.execute(entity)
        except Exception as e:
            logger.error(f"Failed to create survey: {entity} with error {str(e)}")
            raise e

    @log_function_call()
    async def get_by_id(self, identifier: str) -> SurveyEntity:
        logger.info(f"Retrieving survey: {identifier}")
        try:
            return await self.getSurveyByIdUseCase.execute(identifier)
        except Exception as e:
            logger.error(f"Failed to retrieve survey: {identifier} with error {str(e)}")
            raise e

    # @log_function_call()
    async def get_all(self) -> Sequence[SurveyEntity]:
        logger.info("Retrieving surveys")
        try:
            return await self.getAllSurveyUseCase.execute()
        except Exception as e:
            logger.error(f"Failed to retrieve surveys with error {str(e)}")
            raise e

    @log_function_call()
    async def update(self, request: UpdateSurveyRequest):
        logger.info(f"Updating survey: {request.identifier}")
        try:
            return await self.updateSurveyUseCase.execute(request)
        except Exception as e:
            logger.error(
                f"Failed to update survey: {request.identifier} with error {str(e)}",
            )
            raise e

    @log_function_call()
    async def remove(self, identifier: str):
        logger.info(f"Deleting survey: {identifier}")
        try:
            return await self.deleteSurveyUseCase.execute(identifier)
        except Exception as e:
            logger.error(
                f"Failed to delete survey: {identifier} with error {str(e)}",
            )
            raise e


SurveyServiceDep = Annotated[SurveyService, Depends(SurveyService)]


def survey_service_dep(
    createSurveyUseCase: CreateSurveyUseCaseDep,
    getAllSurveyUseCase: GetAllSurveysUseCaseDep,
    getSurveyByIdUseCase: GetSurveyByIdUseCaseDep,
    updateSurveyUseCase: UpdateSurveyUseCaseDep,
    deleteSurveyUseCase: DeleteSurveyUseCaseDep,
) -> SurveyServicePort:
    return SurveyService(
        createSurveyUseCase=createSurveyUseCase,
        getAllSurveyUseCase=getAllSurveyUseCase,
        getSurveyByIdUseCase=getSurveyByIdUseCase,
        updateSurveyUseCase=updateSurveyUseCase,
        deleteSurveyUseCase=deleteSurveyUseCase,
    )
