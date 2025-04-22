from fastapi import APIRouter

from app.api.routes.admin.v1 import survey_v1_routes

admin_v1_router = APIRouter(prefix="/api/admin/v1", tags=["admin"])

admin_v1_router.include_router(survey_v1_routes.router)
