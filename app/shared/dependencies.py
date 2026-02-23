from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated, Any, Protocol

from bson import ObjectId
from fastapi import Depends, FastAPI, Request
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase

from app.core.logging_config import logger
from app.core.settings import get_settings
from app.modules.kafka.producer import KafkaProducer
from app.utils.utils import parse_object_id

settings = get_settings()


reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=settings.URL_ACCESS_TOKEN,
    scheme_name="JWT",
    description=settings.DESCRIPTION_AUTH,
)


kafka_producer = KafkaProducer()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.mongodb_client = AsyncMongoClient(settings.MONGODB_URL, maxPoolSize=None)
    app.state.database = app.state.mongodb_client["app_db"]
    ping_response = await app.state.database.command("ping")
    if int(ping_response["ok"]) != 1:
        raise Exception("Problem connecting to database cluster.")
    else:
        logger.info("Connected to database cluster.")

    await kafka_producer.start(bootstrap_servers=settings.KAFKA_URL)
    app.state.kafka_producer = kafka_producer

    yield

    await app.state.mongodb_client.close()
    await kafka_producer.stop()


def get_db(request: Request) -> AsyncDatabase[dict[str, Any]]:
    return request.app.state.database  # type: ignore


class ProducerPort(Protocol):
    async def send(
        self,
        topic: str,
        value: BaseModel,
        key: Any | None = None,
        partition: Any | None = None,
        timestamp_ms: Any | None = None,
        headers: Any | None = None,
    ) -> None: ...


def get_kafka_producer(request: Request) -> ProducerPort:
    return request.app.state.kafka_producer  # type: ignore


DatabaseDependence = Annotated[AsyncDatabase[dict[str, Any]], Depends(get_db)]
TokenDependence = Annotated[str, Depends(reusable_oauth2)]
ObjectIdDependence = Annotated[ObjectId, Depends(parse_object_id)]
KafkaProducerDependence = Annotated[ProducerPort, Depends(get_kafka_producer)]
