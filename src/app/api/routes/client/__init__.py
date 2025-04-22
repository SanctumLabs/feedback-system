from fastapi import APIRouter

from app.api.routes.client.v1 import client_v1_router

client_router = APIRouter()

client_router.include_router(client_v1_router)
