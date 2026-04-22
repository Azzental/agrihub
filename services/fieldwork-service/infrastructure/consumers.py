import logging
from faststream import FastStream
from faststream.rabbit import RabbitBroker, RabbitExchange, RabbitQueue, ExchangeType
from infrastructure.settings import settings

logger = logging.getLogger(__name__)

def create_broker() -> RabbitBroker:
    return RabbitBroker(settings.rabbitmq_url)

def setup_consumers(broker: RabbitBroker) -> None:
    users_exchange = RabbitExchange(name="users.events", type=ExchangeType.TOPIC, durable=True)
    integrations_exchange = RabbitExchange(name="integrations.events", type=ExchangeType.TOPIC, durable=True)

    user_created_queue = RabbitQueue(name="fieldwork.user.created", durable=True, routing_key="user.created")
    weather_updated_queue = RabbitQueue(name="fieldwork.weather.updated", durable=True, routing_key="weather.updated")

    @broker.subscriber(user_created_queue, users_exchange)
    async def handle_user_created(message: dict):
        logger.info(f"User created: {message.get('user_id')}")

    @broker.subscriber(weather_updated_queue, integrations_exchange)
    async def handle_weather_updated(message: dict):
        logger.info(f"Weather updated for {message.get('city')}: {message.get('temperature')}°C")

async def run_consumer():
    broker = create_broker()
    setup_consumers(broker)
    app = FastStream(broker)
    await app.run()