from fastapi import APIRouter

from app.api.routes.admin.v1 import admin_v1_router

admin_router = APIRouter()

admin_router.include_router(admin_v1_router)
