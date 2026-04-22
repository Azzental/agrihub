import logging
from datetime import datetime, timedelta
from uuid import UUID

from domain.entities import FertilizationPlan
from infrastructure.repositories import SQLAlchemyFertilizationPlanRepository
from infrastructure.database import async_session_maker
from infrastructure.messaging import get_publisher
from infrastructure.external_apis import WeatherDataProvider

logger = logging.getLogger(__name__)


def make_naive(dt: datetime) -> datetime:
    if dt.tzinfo is not None:
        return dt.replace(tzinfo=None)
    return dt


class FertilizationService:
    def __init__(self):
        self.weather_provider = WeatherDataProvider()
        self._publisher = None

    @property
    def publisher(self):
        if self._publisher is None:
            self._publisher = get_publisher()
        return self._publisher

    async def create_plan(self, user_id: UUID, crop_type: str, soil_type: str, field_area_ha: float,
                          city: str, planting_date: datetime, fertilizer_type: str):
        weather = await self.weather_provider.get_current_weather(city)
        base_amount = self._get_base_amount(crop_type, fertilizer_type) * field_area_ha
        adjusted = self._adjust_for_weather(base_amount, weather)
        best_date = self._calculate_application_date(planting_date, crop_type, weather)

        planting_date = make_naive(planting_date)

        plan = FertilizationPlan(
            user_id=user_id,
            crop_type=crop_type,
            soil_type=soil_type,
            field_area_ha=field_area_ha,
            city=city,
            planting_date=planting_date,
            fertilizer_type=fertilizer_type,
            recommended_date=best_date,
            amount_kg=adjusted
        )

        async with async_session_maker() as session:
            repo = SQLAlchemyFertilizationPlanRepository(session)
            saved = await repo.create(plan)

        try:
            await self.publisher.publish_fertilization_plan_created(
                plan_id=saved.plan_id,
                user_id=saved.user_id,
                fertilizer_type=saved.fertilizer_type,
                amount_kg=saved.amount_kg,
                recommended_date=saved.recommended_date
            )
        except Exception as e:
            logger.warning(f"Failed to publish event: {e}")

        return saved

    def _get_base_amount(self, crop_type, fertilizer_type):
        # Примерные нормы (кг/га)
        norms = {
            "corn": {"nitrogen": 150, "phosphorus": 60, "potassium": 80},
            "wheat": {"nitrogen": 120, "phosphorus": 50, "potassium": 60},
        }
        return norms.get(crop_type, {}).get(fertilizer_type, 100)

    def _adjust_for_weather(self, amount, weather):
        # Если ожидаются дожди, уменьшаем дозу азотных удобрений
        if weather and weather.get("humidity", 50) > 80 and "nitrogen" in self.fertilizer_type:
            return amount * 0.9
        return amount

    def _calculate_application_date(self, planting_date, crop_type, weather):
        # Упрощённо: через 2 недели после посадки, если нет дождя
        base = planting_date + timedelta(days=14)
        return base