from fastapi import APIRouter

from api.v1.endpoints.users import router as users_router
from api.v1.endpoints.items import router as items_router

v1_router = APIRouter()

v1_router.include_router(users_router)
v1_router.include_router(items_router)
