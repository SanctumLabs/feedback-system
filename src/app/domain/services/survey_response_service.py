"""
Survey service that handles business logic for managing surveys
"""

from typing import Annotated, Sequence
from fastapi import Depends
from app.domain.entities import SurveyEntity
from app.domain.requests import UpdateSurveyRequest
from app.domain.usecases import (
    CreateSurveyResponseUseCaseDep,
)
from app.infra.logger import logger
from app.domain.ports.inbound import SurveyResponseServicePort
from app.infra.logger import logger, log_function_call


class SurveyResponseService(SurveyResponseServicePort):
    def __init__(
        self,
        createSurveyResponseUseCase: CreateSurveyResponseUseCaseDep,
    ):
        """Creates a new survey response service

        Args:
            createSurveyResponseUseCase (CreateSurveyResponseUseCaseDep): Create survey response use case
        """
        self.createSurveyResponseUseCase = createSurveyResponseUseCase

    @log_function_call()
    async def add(self, entity: SurveyEntity) -> SurveyEntity:
        try:
            logger.info(f"Creating new survey: {entity}")
            return await self.createSurveyResponseUseCase.execute(entity)
        except Exception as e:
            logger.error(f"Failed to create survey: {entity} with error {str(e)}")
            raise e

    @log_function_call()
    async def get_by_id(self, identifier: str) -> SurveyEntity:
        raise NotImplementedError(
            "get_by_id is not implemented in SurveyResponseService"
        )

    @log_function_call()
    async def get_all(self) -> Sequence[SurveyEntity]:
        raise NotImplementedError("get_all is not implemented in SurveyResponseService")

    @log_function_call()
    async def update(self, request: UpdateSurveyRequest):
        raise NotImplementedError("update is not implemented in SurveyResponseService")

    @log_function_call()
    async def remove(self, identifier: str):
        raise NotImplementedError("remove is not implemented in SurveyResponseService")


SurveyResponseServiceDep = Annotated[
    SurveyResponseService, Depends(SurveyResponseService)
]


def survey_response_service_dep(
    createSurveyResponseUseCase: CreateSurveyResponseUseCaseDep,
) -> SurveyResponseServicePort:
    return SurveyResponseService(
        createSurveyResponseUseCase=createSurveyResponseUseCase,
    )
