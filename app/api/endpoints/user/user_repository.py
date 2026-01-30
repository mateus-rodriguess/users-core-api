from typing import Any

from bson import ObjectId
from pymongo import WriteConcern
from pymongo.asynchronous.collection import AsyncCollection
from pymongo.asynchronous.database import AsyncDatabase


class UserRepository:
    collection: AsyncCollection[Any]

    def __init__(self, db_client: AsyncDatabase[dict[str, Any]]) -> None:
        self.collection = db_client.get_collection(
            "users", write_concern=WriteConcern(w=0, j=False)
        )

    async def get_users(self, limit: int = 100) -> list[dict[str, Any]]:
        cursor = self.collection.find()
        result = [doc async for doc in cursor]
        return result

    async def get_user(self, user_id: ObjectId) -> dict[str, Any] | None:
        return await self.collection.find_one({"_id": user_id})

    async def create_user(self, user: dict[str, Any]) -> dict[str, Any] | Any:
        result = await self.collection.insert_one(user)
        return await self.collection.find_one({"_id": result.inserted_id})
