import datetime
from typing import Any

from bson import ObjectId
from fastapi import HTTPException, status

from app.api.dependencies import ProducerPort
from app.api.endpoints.user.events.user_created import UserCreatedEvent
from app.api.endpoints.user.user_model import UserCreate
from app.api.endpoints.user.user_repository import UserRepository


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
            user_id=str(result.get("_id")),
            email=data.email,
            first_name=data.first_name,
            last_name=data.last_name,
            occurred_at=datetime.datetime.now(datetime.UTC),
        )

        await kafkaProducer.send(topic="user.created.v1", value=event)

        return {"data": result}
