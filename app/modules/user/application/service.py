import datetime
from typing import Any

from bson import ObjectId
from fastapi import HTTPException, status

from app.modules.user.domain.repository import UserRepository
from app.modules.user.events.user_created import (
    UserCreatedEvent,
    UserCreatedEventData,
)
from app.modules.user.infrastructure.model import UserCreate
from app.shared.dependencies import ProducerPort


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    async def get_users(self) -> dict[str, Any]:
        result = await self.repository.get_users()
        if not isinstance(result, list):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )

        return {"total": len(result), "data": result}

    async def get_user(self, user_id: ObjectId) -> HTTPException | dict[str, Any]:
        result = await self.repository.get_user(user_id)
        if not isinstance(result, dict):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return {"data": result}

    async def create_user(
        self, data: UserCreate, kafkaProducer: ProducerPort
    ) -> dict[str, Any]:
        user = data.model_dump()
        result = await self.repository.create_user(user)

        event = UserCreatedEvent(
            occurred_at=datetime.datetime.now(datetime.UTC),
            data=UserCreatedEventData(
                user_id=str(result.get("_id")),
                first_name=data.first_name,
                last_name=data.last_name,
                email=data.email,
            ),
        )

        await kafkaProducer.send(topic="user.created.v1", value=event)

        return {"data": result}
