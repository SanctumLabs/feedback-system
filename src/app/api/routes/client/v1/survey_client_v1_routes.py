from typing import Annotated
from fastapi import APIRouter, Path, Depends, HTTPException

from app.api.utils import api_example
from app.domain.services import survey_service_dep, survey_response_service_dep
from app.domain.ports.inbound import (
    SurveyServicePort,
    SurveyResponseServicePort,
)
from app.domain.entities import ResponseEntity
from app.api.common.response_dtos import example_not_found_error_response, ApiResponse
from app.api.utils import map_response_entity_to_response, map_survey_entity_to_response
from app.api.dtos.responses import (
    Response,
    SurveyClientResponse,
    ListSurveyClientResponse,
)
from app.api.dtos.requests import CreateNpsSurveyResponseRequest
from app.infra.logger import logger
from app.infra.logger import logger, log_function_call

router = APIRouter()


@router.post(
    "/surveys/response/nps",
    response_model=ApiResponse[Response],
    responses={
        200: api_example(model=Response),
        404: example_not_found_error_response,
    },
    description="Create an NPS response to an NPS survey",
)
@log_function_call()
async def create_nps_response_to_survey(
    payload: CreateNpsSurveyResponseRequest,
    survey_response_service: SurveyResponseServicePort = Depends(
        survey_response_service_dep
    ),
) -> ApiResponse[Response]:
    try:
        logger.info("Creating response to survey")
        survey_response = ResponseEntity.from_dict(payload.model_dump())
        created_response = await survey_response_service.add(survey_response)
        response = map_response_entity_to_response(created_response)
        return ApiResponse(data=response)
    except Exception as e:
        logger.error(f"Failed to create survey response. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")


@router.get(
    "/surveys",
    response_model=ApiResponse[ListSurveyClientResponse],
    responses={
        200: api_example(model=ListSurveyClientResponse),
        404: example_not_found_error_response,
    },
    description="Fetch all surveys",
)
@log_function_call()
async def get_all_surveys(
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[ListSurveyClientResponse]:
    try:
        logger.info("Retrieving surveys")
        surveys = await survey_service.get_all()
        response = list(map(map_survey_entity_to_response, surveys))
        return ApiResponse(data=ListSurveyClientResponse(surveys=response))
    except Exception as e:
        logger.error(f"Failed to retrieve surveys. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")


@router.get(
    "/surveys/{uuid}",
    response_model=ApiResponse[SurveyClientResponse],
    responses={
        200: api_example(model=SurveyClientResponse),
        404: example_not_found_error_response,
    },
    description="Fetch survey by id",
)
@log_function_call()
async def get_survey_by_id(
    uuid: Annotated[str, Path(title="The ID of the survey to get")],
    survey_service: SurveyServicePort = Depends(survey_service_dep),
) -> ApiResponse[SurveyClientResponse]:
    try:
        logger.info(f"Retrieving survey {uuid}")
        survey = await survey_service.get_by_id(uuid)
        response = map_survey_entity_to_response(survey)
        return ApiResponse(data=response)
    except Exception as e:
        logger.error(f"Failed to retrieve survey by id {uuid}. Err: {str(e)}")
        raise HTTPException(status_code=400, detail=f"{e}")
