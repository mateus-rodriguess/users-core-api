from typing import Any

from fastapi import APIRouter, HTTPException, status

from app.modules.user.application.service import UserService
from app.modules.user.domain.repository import UserRepository
from app.modules.user.infrastructure.model import (
    UserCreate,
    UserResponseData,
    UsersResponseData,
)
from app.shared.dependencies import (
    DatabaseDependence,
    KafkaProducerDependence,
    ObjectIdDependence,
)

user_module = APIRouter()


@user_module.post(
    "", response_model=UserResponseData, status_code=status.HTTP_201_CREATED
)
async def create_user(
    data: UserCreate, db: DatabaseDependence, kafkaProducer: KafkaProducerDependence
) -> dict[str, Any]:
    repo = UserRepository(db)
    service = UserService(repo)
    return await service.create_user(data, kafkaProducer)


@user_module.get(
    "/{user_id}", response_model=UserResponseData, status_code=status.HTTP_200_OK
)
async def get_user(
    user_id: ObjectIdDependence, db: DatabaseDependence
) -> HTTPException | dict[str, Any]:
    repo = UserRepository(db)
    service = UserService(repo)
    return await service.get_user(user_id)


@user_module.get("", response_model=UsersResponseData, status_code=status.HTTP_200_OK)
async def get_users(db: DatabaseDependence) -> HTTPException | dict[str, Any]:
    repo = UserRepository(db)
    service = UserService(repo)
    return await service.get_users()
