import logging
from typing import Optional
from uuid import UUID
from datetime import datetime
from faststream.rabbit import RabbitBroker, RabbitExchange, ExchangeType

from infrastructure.settings import settings

logger = logging.getLogger(__name__)


class FieldworkEventPublisher:
    def __init__(self):
        self._broker: Optional[RabbitBroker] = None
        self._exchange: Optional[RabbitExchange] = None
        self._connected = False

    @property
    def broker(self) -> RabbitBroker:
        if self._broker is None:
            self._broker = RabbitBroker(settings.rabbitmq_url)
        return self._broker

    @property
    def exchange(self) -> RabbitExchange:
        if self._exchange is None:
            self._exchange = RabbitExchange(
                name="fieldwork.events",
                type=ExchangeType.TOPIC,
                durable=True
            )
        return self._exchange

    async def connect(self):
        if not self._connected:
            await self.broker.connect()
            await self.broker.declare_exchange(self.exchange)
            self._connected = True
            logger.info("FieldworkEventPublisher connected")

    async def disconnect(self):
        if self._connected and self._broker:
            await self._broker.close()
            self._connected = False

    async def publish_fieldwork_task_created(self, task_id: UUID, user_id: UUID, task_type: str, recommended_date: datetime):
        if not self._connected:
            await self.connect()
        message = {
            "event_type": "fieldwork.task.created",
            "task_id": str(task_id),
            "user_id": str(user_id),
            "task_type": task_type,
            "recommended_date": recommended_date.isoformat()
        }
        try:
            await self.broker.publish(message, exchange=self.exchange, routing_key="fieldwork.task.created")
            logger.info(f"Published fieldwork.task.created for task {task_id}")
        except Exception as e:
            logger.error(f"Failed to publish event: {e}")


_publisher: Optional[FieldworkEventPublisher] = None

def get_publisher() -> FieldworkEventPublisher:
    global _publisher
    if _publisher is None:
        _publisher = FieldworkEventPublisher()
    return _publisher

async def shutdown_publisher():
    global _publisher
    if _publisher:
        await _publisher.disconnect()
        _publisher = None