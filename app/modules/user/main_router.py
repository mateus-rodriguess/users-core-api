from fastapi import APIRouter, status

from app.modules.user.presentation.router import user_router

router = APIRouter()

router.include_router(
    user_router,
    prefix="/users",
    tags=["users"],
    responses={status.HTTP_404_NOT_FOUND: {"description": "Not found"}},
)
