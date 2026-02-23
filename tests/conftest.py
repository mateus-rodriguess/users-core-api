from collections.abc import AsyncGenerator

import pytest
from httpx import ASGITransport, AsyncClient

from app.app import app
from app.core.settings import get_settings

settings = get_settings()


@pytest.mark.asyncio
async def client() -> AsyncGenerator[AsyncClient]:
    async with (
        AsyncClient(
            transport=ASGITransport(app=app), base_url=settings.BASE_URL
        ) as client,
    ):
        yield client
