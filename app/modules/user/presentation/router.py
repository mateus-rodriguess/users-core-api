from typing import Any

from fastapi import APIRouter, HTTPException, status

from app.modules.user.infrastructure.model import (
    UserCreate,
    UserLogin,
    UserResponseData,
    UsersResponseData,
)
from app.modules.user.presentation.dependencies import userServiceDependence
from app.shared.dependencies import (
    KafkaProducerDependence,
    ObjectIdDependence,
    RedisDependence,
)

user_router = APIRouter()


@user_router.post(
    "", response_model=UserResponseData, status_code=status.HTTP_201_CREATED
)
async def create_user(
    data: UserCreate,
    service: userServiceDependence,
    kafkaProducer: KafkaProducerDependence,
) -> dict[str, Any]:
    return await service.create_user(data, kafkaProducer)


@user_router.get(
    "/{user_id}", response_model=UserResponseData, status_code=status.HTTP_200_OK
)
async def get_user(
    user_id: ObjectIdDependence,
    service: userServiceDependence,
) -> HTTPException | dict[str, Any]:
    return await service.get_user(user_id)


@user_router.get("", response_model=UsersResponseData, status_code=status.HTTP_200_OK)
async def get_users(
    service: userServiceDependence, redis: RedisDependence
) -> HTTPException | dict[str, Any]:
    return await service.get_users()


@user_router.post("/login")
async def login(data: UserLogin, redis: RedisDependence) -> None: ...
