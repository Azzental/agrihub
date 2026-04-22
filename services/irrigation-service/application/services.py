import logging
from datetime import datetime, timedelta
from uuid import UUID

from domain.entities import IrrigationPlan
from infrastructure.repositories import SQLAlchemyIrrigationPlanRepository
from infrastructure.database import async_session_maker
from infrastructure.messaging import get_publisher
from infrastructure.external_apis import WeatherDataProvider

logger = logging.getLogger(__name__)


def make_naive(dt: datetime) -> datetime:
    if dt.tzinfo is not None:
        return dt.replace(tzinfo=None)
    return dt



class IrrigationService:
    def __init__(self):
        self.weather_provider = WeatherDataProvider()
        self._publisher = None

    @property
    def publisher(self):
        if self._publisher is None:
            self._publisher = get_publisher()
        return self._publisher

    async def calculate_evapotranspiration(self, crop_type: str, city: str, date: datetime) -> float:
        """Упрощённый расчёт эталонной эвапотранспирации (ET0) по формуле Харгривса."""
        weather = await self.weather_provider.get_daily_weather(city, date)
        if not weather:
            # fallback значения
            t_max = 25.0
            t_min = 15.0
        else:
            t_max = weather.get("temp_max", 25.0)
            t_min = weather.get("temp_min", 15.0)
        t_mean = (t_max + t_min) / 2
        # очень упрощённо
        et0 = 0.0023 * (t_mean + 17.8) * ((t_max - t_min) ** 0.5) * 0.408
        # Коэффициент культуры (Kc) – примерные значения
        kc = {"corn": 0.8, "wheat": 0.7, "tomato": 0.9}.get(crop_type.lower(), 0.8)
        return et0 * kc

    async def create_irrigation_plan(
        self,
        user_id: UUID,
        crop_type: str,
        soil_type: str,
        field_area_ha: float,
        city: str,
        start_date: datetime
    ) -> IrrigationPlan:
        et_crop = await self.calculate_evapotranspiration(crop_type, city, start_date)
        # Поправка на тип почвы (водоудерживающая способность)
        soil_factor = {"sandy": 0.8, "loamy": 1.0, "clay": 1.2}.get(soil_type.lower(), 1.0)
        water_deficit_mm = et_crop * soil_factor
        water_volume_m3 = water_deficit_mm * field_area_ha * 10  # мм * га = 10 м³

        next_date = start_date + timedelta(days=3)  # условно раз в 3 дня

        start_date = make_naive(start_date)

        plan = IrrigationPlan(
            user_id=user_id,
            crop_type=crop_type,
            soil_type=soil_type,
            field_area_ha=field_area_ha,
            city=city,
            start_date=start_date,
            recommended_water_m3=round(water_volume_m3, 2),
            next_irrigation_date=next_date
        )

        async with async_session_maker() as session:
            repo = SQLAlchemyIrrigationPlanRepository(session)
            saved = await repo.create(plan)

        try:
            await self.publisher.publish_irrigation_plan_created(
                plan_id=saved.plan_id,
                user_id=saved.user_id,
                recommended_water_m3=saved.recommended_water_m3
            )
        except Exception as e:
            logger.warning(f"Failed to publish irrigation plan event: {e}")

        return saved

    async def get_user_plans(self, user_id: UUID):
        async with async_session_maker() as session:
            repo = SQLAlchemyIrrigationPlanRepository(session)
            return await repo.get_by_user_id(user_id)