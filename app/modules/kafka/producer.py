import json
from typing import Any

from aiokafka import AIOKafkaProducer
from pydantic import BaseModel


class KafkaProducer:
    def __init__(self) -> None:
        self._producer: AIOKafkaProducer | None = None

    async def start(self, bootstrap_servers: str) -> None:
        self._producer = AIOKafkaProducer(
            bootstrap_servers=bootstrap_servers,
        )
        await self._producer.start()

    async def stop(self) -> None:
        if self._producer:
            await self._producer.stop()

    async def send(
        self,
        topic: str,
        value: BaseModel,
        key: Any | None = None,
        partition: Any | None = None,
        timestamp_ms: Any | None = None,
        headers: Any | None = None,
    ) -> None:
        if not self._producer:
            raise RuntimeError("Kafka producer not started")

        payload = value.model_dump(mode="json")

        await self._producer.send_and_wait(
            topic=topic,
            value=json.dumps(payload).encode("utf-8"),
            key=key,
            partition=partition,
            timestamp_ms=timestamp_ms,
            headers=headers,
        )
