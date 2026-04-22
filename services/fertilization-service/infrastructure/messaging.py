import logging
from typing import Optional
from uuid import UUID
from datetime import datetime
from faststream.rabbit import RabbitBroker, RabbitExchange, ExchangeType
from infrastructure.settings import settings

logger = logging.getLogger(__name__)


class FertilizationEventPublisher:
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
                name="fertilization.events",
                type=ExchangeType.TOPIC,
                durable=True
            )
        return self._exchange

    async def connect(self):
        if not self._connected:
            await self.broker.connect()
            await self.broker.declare_exchange(self.exchange)
            self._connected = True
            logger.info("FertilizationEventPublisher connected")

    async def disconnect(self):
        if self._connected and self._broker:
            await self._broker.close()
            self._connected = False

    async def publish_fertilization_plan_created(self, plan_id: UUID, user_id: UUID, fertilizer_type: str, amount_kg: float, recommended_date: datetime):
        if not self._connected:
            await self.connect()
        message = {
            "event_type": "fertilization.plan.created",
            "plan_id": str(plan_id),
            "user_id": str(user_id),
            "fertilizer_type": fertilizer_type,
            "amount_kg": amount_kg,
            "recommended_date": recommended_date.isoformat()
        }
        try:
            await self.broker.publish(message, exchange=self.exchange, routing_key="fertilization.plan.created")
            logger.info(f"Published fertilization.plan.created for plan {plan_id}")
        except Exception as e:
            logger.error(f"Failed to publish event: {e}")


_publisher: Optional[FertilizationEventPublisher] = None

def get_publisher() -> FertilizationEventPublisher:
    global _publisher
    if _publisher is None:
        _publisher = FertilizationEventPublisher()
    return _publisher

async def shutdown_publisher():
    global _publisher
    if _publisher:
        await _publisher.disconnect()
        _publisher = None