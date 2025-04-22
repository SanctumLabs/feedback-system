from fastapi import APIRouter

from app.api.routes.client.v1 import survey_client_v1_routes

client_v1_router = APIRouter(prefix="/api/client/v1", tags=["client"])

client_v1_router.include_router(survey_client_v1_routes.router)
