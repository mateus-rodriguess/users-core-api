from typing import Any

from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import (
    DatabaseDependence,
    KafkaProducerDependence,
    ObjectIdDependence,
)
from app.api.endpoints.user.user_model import (
    UserCreate,
    UserResponseData,
    UsersResponseData,
)
from app.api.endpoints.user.user_repository import UserRepository
from app.api.endpoints.user.user_service import UserService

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
