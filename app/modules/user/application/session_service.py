import json
import uuid
from typing import Any

from redis import asyncio as aioredis

from app.core.settings import Settings


class SessionUserService:
    def __init__(self, redis: aioredis.Redis):
        self.redis = redis

    async def create_session(
        self,
        user_id: str,
        user_agent: str | None = None,
    ) -> str:
        settings = Settings()
        session_id = str(uuid.uuid4())

        session_data = {
            "session_id": session_id,
            "user_id": user_id,
            "user_agent": user_agent,
        }

        await self.redis.setex(
            f"session:{session_id}", settings.SESSION_TTL, json.dumps(session_data)
        )

        self.redis.sadd(f"user_sessions:{user_id}", session_id)

        return session_id

    async def get_session(self, session_id: str) -> Any | None:
        session_data = await self.redis.get(f"session:{session_id}")
        if not session_data:
            return None
        return json.loads(session_data)

    async def delete_session(self, session_id: str) -> None:
        session_data = await self.get_session(session_id)
        if not session_data:
            return

        user_id = session_data["user_id"]

        await self.redis.delete(f"session:{session_id}")
        self.redis.srem(f"user_sessions:{user_id}", session_id)

    async def delete_user_sessions(self, user_id: str) -> None:
        session_ids = await self.redis.smembers(f"user_sessions:{user_id}")  # type: ignore

        if not session_ids:
            return

        pipe = self.redis.pipeline()
        for session_id in session_ids:
            pipe.delete(f"session:{session_id}")

        await pipe.execute()
        await self.redis.delete(f"user_sessions:{user_id}")
