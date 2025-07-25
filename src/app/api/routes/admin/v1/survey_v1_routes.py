from typing import Annotated
from fastapi import APIRouter, Path, Depends, HTTPException

from app.api.utils import api_example
from app.domain.services import survey_service_dep
from app.domain.ports.inbound import SurveyServicePort
from app.domain.requests import UpdateSurveyRequest
from app.api.common.response_dtos import example_not_found_error_response, ApiResponse
from app.domain.entities import SurveyEntity
from app.api.utils import map_survey_entity_to_response
from app.api.dtos.responses import SurveyResponse, ListSurveyResponse
from app.api.dtos.requests import (
    CreateSurveyRequest,
    UpdateSurveyRequest as UpdateSurveyRequestPayload,
)
from app.infra.logger import logger
from app.infra.logger import logger, log_function_call

router = APIRouter()


@router.post(
    "/surveys",
    response_model=ApiResponse[SurveyResponse],
    responses={
        202: api_example(model=SurveyResponse),
        409: example_not_found_error_response,
    },
    description="Creates a new survey",
)
@log_function_call()
async def create_new_survey(
    payload: CreateSurveyRequest,
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[SurveyResponse]:
    try:
        logger.info(f"Creating new survey {payload}")
        survey = SurveyEntity.from_dict(payload.model_dump())
        new_survey = await survey_service.add(survey)
        response = map_survey_entity_to_response(survey=new_survey)

        return ApiResponse(data=response)
    except Exception as e:
        logger.error(f"Failed to create survey Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")


@router.get(
    "/surveys",
    response_model=ApiResponse[ListSurveyResponse],
    responses={
        200: api_example(model=ListSurveyResponse),
        404: example_not_found_error_response,
    },
    description="Fetch all surveys",
)
@log_function_call()
async def get_all_surveys(
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[ListSurveyResponse]:
    try:
        logger.info("Retrieving surveys")
        surveys = await survey_service.get_all()
        response = list(map(map_survey_entity_to_response, surveys))
        return ApiResponse(data=ListSurveyResponse(surveys=response))
    except Exception as e:
        logger.error(f"Failed to retrieve surveys. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")


@router.get(
    "/surveys/{uuid}",
    response_model=ApiResponse[SurveyResponse],
    responses={
        200: api_example(model=SurveyResponse),
        404: example_not_found_error_response,
    },
    description="Fetch survey by id",
)
@log_function_call()
async def get_survey_by_id(
    uuid: Annotated[str, Path(title="The ID of the survey to get")],
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[SurveyResponse]:
    try:
        logger.info(f"Retrieving survey {uuid}")
        survey = await survey_service.get_by_id(uuid)
        response = map_survey_entity_to_response(survey)
        return ApiResponse(data=response)
    except Exception as e:
        logger.error(f"Failed to retrieve survey by id {uuid}. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")


@router.patch(
    "/surveys/{uuid}",
    response_model=ApiResponse[SurveyResponse],
    responses={
        201: api_example(model=SurveyResponse),
        404: example_not_found_error_response,
    },
    description="Update survey",
)
@log_function_call()
async def update_survey(
    uuid: Annotated[str, Path(title="The ID of the survey to update")],
    payload: UpdateSurveyRequestPayload,
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[SurveyResponse]:
    try:
        logger.info(f"Updating survey {uuid}")
        update_request = UpdateSurveyRequest.from_dict(uuid, payload.model_dump())

        updated_survey = await survey_service.update(update_request)
        response = map_survey_entity_to_response(updated_survey)
        return ApiResponse(data=response)
    except Exception as e:
        logger.error(f"Failed to update survey {uuid}. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")


@router.delete(
    "/surveys/{uuid}",
    response_model=ApiResponse,
    responses={
        404: example_not_found_error_response,
    },
    description="Deletes a survey",
)
@log_function_call()
async def delete_survey(
    uuid: Annotated[str, Path(title="The ID of the survey to update")],
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[SurveyResponse]:
    try:
        logger.info(f"Deleting survey {uuid}")

        await survey_service.remove(uuid)
        return ApiResponse(message="Successfully deleted survey")
    except Exception as e:
        logger.error(f"Failed to delete survey {uuid}. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")
