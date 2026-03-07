from typing import Annotated, Any

from fastapi import Depends
from pymongo.asynchronous.database import AsyncDatabase

from app.modules.user.application.service import UserService
from app.modules.user.domain.repository import UserRepository
from app.shared.dependencies import get_db


def get_user_repository(
    database: Annotated[AsyncDatabase[dict[str, Any]], Depends(get_db)],
) -> UserRepository:
    return UserRepository(database)


def get_user_service(
    repository: Annotated[UserRepository, Depends(get_user_repository)],
) -> UserService:
    return UserService(repository)


userServiceDependence = Annotated[UserService, Depends(get_user_service)]
