from fastapi import APIRouter

from app.modules.user.presentation.router import user_router

router = APIRouter()

router.include_router(user_router)
