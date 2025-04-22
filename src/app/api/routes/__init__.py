from fastapi import APIRouter
from app.api.routes.admin import admin_router
from app.api.routes.client import client_router

api_router = APIRouter()

api_router.include_router(admin_router)
api_router.include_router(client_router)
