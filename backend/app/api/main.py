from fastapi import APIRouter

from app.api.routes import items, login, private, users, utils
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_router.include_router(private.router, prefix=settings.API_V1_STR, tags=["private"])
api_router.include_router(private.router, prefix=settings.API_V1_STR, tags=["private"])
api_router.include_router(private.router, prefix=settings.API_V1_STR, tags=["private"])
aoi_router.include_router(private.router, prefix=settings.API_V1_STR, tags=["private"])

if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
