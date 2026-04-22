import logging
from datetime import datetime, timedelta
from uuid import UUID

from domain.entities import FieldworkTask
from infrastructure.repositories import SQLAlchemyFieldworkTaskRepository
from infrastructure.database import async_session_maker
from infrastructure.messaging import get_publisher
from infrastructure.external_apis import WeatherForecastProvider

logger = logging.getLogger(__name__)


def make_naive(dt: datetime) -> datetime:
    if dt.tzinfo is not None:
        return dt.replace(tzinfo=None)
    return dt


class FieldworkService:
    def __init__(self):
        self.weather_provider = WeatherForecastProvider()
        self._publisher = None

    @property
    def publisher(self):
        if self._publisher is None:
            self._publisher = get_publisher()
        return self._publisher

    async def create_task(self, user_id: UUID, task_type: str, field_location: str,
                          crop_type: str, city: str, preferred_date: datetime = None):
        forecast = await self.weather_provider.get_14day_forecast(city)

        if preferred_date:
            preferred_date = make_naive(preferred_date)

        best_date = self._find_best_date(forecast, task_type, preferred_date)
        summary = self._summarize_forecast(forecast, best_date)

        task = FieldworkTask(
            user_id=user_id,
            task_type=task_type,
            field_location=field_location,
            crop_type=crop_type,
            city=city,
            recommended_date=best_date,
            weather_forecast_summary=summary
        )

        async with async_session_maker() as session:
            repo = SQLAlchemyFieldworkTaskRepository(session)
            saved = await repo.create(task)

        try:
            await self.publisher.publish_fieldwork_task_created(
                task_id=saved.task_id,
                user_id=saved.user_id,
                task_type=saved.task_type,
                recommended_date=saved.recommended_date
            )
        except Exception as e:
            logger.warning(f"Failed to publish event: {e}")

        return saved

    def _find_best_date(self, forecast, task_type, preferred_date):
        # Упрощённая логика: ищем день без осадков в ближайшие 14 дней
        for day in forecast:
            if day.get("precipitation_prob", 100) < 30:
                return datetime.fromisoformat(day["date"])
        return datetime.utcnow() + timedelta(days=1)

    def _summarize_forecast(self, forecast, date):
        for day in forecast:
            if day["date"] == date.date().isoformat():
                return f"Temp: {day['temp']}°C, precip: {day['precipitation_prob']}%"
        return "Forecast unavailable"

    async def get_user_tasks(self, user_id: UUID):
        async with async_session_maker() as session:
            repo = SQLAlchemyFieldworkTaskRepository(session)
            return await repo.get_by_user_id(user_id)