import logging
from typing import Optional
from contextlib import asynccontextmanager

from faststream.rabbit import RabbitBroker, RabbitExchange, RabbitQueue, ExchangeType

from shared.events import Exchanges, RoutingKeys

logger = logging.getLogger(__name__)


def create_broker(rabbitmq_url: str) -> RabbitBroker:
    return RabbitBroker(rabbitmq_url, logger=logger)


def get_users_exchange() -> RabbitExchange:
    return RabbitExchange(name=Exchanges.USERS, type=ExchangeType.TOPIC, durable=True)


def get_integrations_exchange() -> RabbitExchange:
    return RabbitExchange(name=Exchanges.INTEGRATIONS, type=ExchangeType.TOPIC, durable=True)


def get_irrigation_exchange() -> RabbitExchange:
    return RabbitExchange(name=Exchanges.IRRIGATION, type=ExchangeType.TOPIC, durable=True)


def get_fieldwork_exchange() -> RabbitExchange:
    return RabbitExchange(name=Exchanges.FIELDWORK, type=ExchangeType.TOPIC, durable=True)


def get_fertilization_exchange() -> RabbitExchange:
    return RabbitExchange(name=Exchanges.FERTILIZATION, type=ExchangeType.TOPIC, durable=True)


# Очереди для подписчиков (пример)
def get_irrigation_user_created_queue() -> RabbitQueue:
    return RabbitQueue(name="irrigation.user.created", durable=True, routing_key=RoutingKeys.USER_CREATED)


def get_irrigation_weather_updated_queue() -> RabbitQueue:
    return RabbitQueue(name="irrigation.weather.updated", durable=True, routing_key=RoutingKeys.WEATHER_UPDATED)


class BrokerManager:
    def __init__(self, rabbitmq_url: str):
        self.rabbitmq_url = rabbitmq_url
        self._broker: Optional[RabbitBroker] = None
        self._connected = False

    @property
    def broker(self) -> RabbitBroker:
        if self._broker is None:
            self._broker = create_broker(self.rabbitmq_url)
        return self._broker

    async def connect(self) -> None:
        if not self._connected:
            await self.broker.connect()
            self._connected = True
            logger.info("Connected to RabbitMQ")

    async def disconnect(self) -> None:
        if self._connected and self._broker:
            await self._broker.close()
            self._connected = False
            logger.info("Disconnected from RabbitMQ")

    @asynccontextmanager
    async def lifespan(self):
        await self.connect()
        try:
            yield self.broker
        finally:
            await self.disconnect()

    async def publish(self, message: dict, exchange: RabbitExchange, routing_key: str) -> None:
        if not self._connected:
            await self.connect()
        await self.broker.publish(message, exchange=exchange, routing_key=routing_key)
        logger.debug(f"Published message to {exchange.name} with key {routing_key}")