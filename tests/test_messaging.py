import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "shared"))

from datetime import datetime
from unittest.mock import AsyncMock, patch
from uuid import uuid4

# from .utils import load_module_from_path

# service_path = Path(__file__).parent.parent / "services" / "irrigation-service"
# messaging_module = load_module_from_path("irrigation_messaging", service_path / "infrastructure" / "messaging.py")

# IrrigationEventPublisher = messaging_module.IrrigationEventPublisher


from shared.events import (
    UserCreatedEvent,
    UserDeletedEvent,
    WeatherUpdatedEvent,
    IrrigationPlanCreatedEvent,
    FieldworkTaskCreatedEvent,
    FertilizationPlanCreatedEvent,
    Exchanges,
    RoutingKeys,
)


# async def test_irrigation_publisher_connect():
#     with patch("faststream.rabbit.RabbitBroker.connect", new_callable=AsyncMock) as mock_connect:
#         publisher = IrrigationEventPublisher()
#         await publisher.connect()
#         mock_connect.assert_called_once()


# async def test_publish_irrigation_plan_created():
#     with patch("faststream.rabbit.RabbitBroker.publish", new_callable=AsyncMock) as mock_publish:
#         publisher = IrrigationEventPublisher()
#         publisher._connected = True
#         await publisher.publish_irrigation_plan_created(
#             plan_id=uuid4(), user_id=uuid4(), recommended_water_m3=120.5
#         )
#         mock_publish.assert_called_once()


class TestUserEvents:
    def test_user_created_event_schema(self):
        user_id = uuid4()
        event = UserCreatedEvent(user_id=user_id, email="test@example.com", full_name="Test User")
        assert event.user_id == user_id

    def test_user_deleted_event_schema(self):
        user_id = uuid4()
        event = UserDeletedEvent(user_id=user_id)
        assert event.user_id == user_id

class TestIntegrationEvents:
    def test_weather_updated_event_schema(self):
        recorded_at = datetime.utcnow()
        event = WeatherUpdatedEvent(city="Moscow", temperature=15.5, description="clear sky", humidity=60, wind_speed=3.2, recorded_at=recorded_at)
        assert event.city == "Moscow"

class TestAgriEvents:
    def test_irrigation_plan_created_event(self):
        plan_id = uuid4()
        user_id = uuid4()
        event = IrrigationPlanCreatedEvent(plan_id=plan_id, user_id=user_id, recommended_water_m3=120.5)
        assert event.recommended_water_m3 == 120.5

    def test_fieldwork_task_created_event(self):
        task_id = uuid4()
        user_id = uuid4()
        event = FieldworkTaskCreatedEvent(task_id=task_id, user_id=user_id, task_type="plowing", recommended_date=datetime.utcnow())
        assert event.task_type == "plowing"

    def test_fertilization_plan_created_event(self):
        plan_id = uuid4()
        user_id = uuid4()
        event = FertilizationPlanCreatedEvent(plan_id=plan_id, user_id=user_id, fertilizer_type="nitrogen", amount_kg=150.0, recommended_date=datetime.utcnow())
        assert event.fertilizer_type == "nitrogen"