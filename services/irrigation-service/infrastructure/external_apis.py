import logging
from datetime import datetime
from typing import Optional, Dict, Any
from infrastructure.settings import settings
from infrastructure.database import async_session_maker
from infrastructure.repositories import SQLAlchemyWeatherLogRepository

logger = logging.getLogger(__name__)


class WeatherDataProvider:
    """Получение погодных данных из базы (сохранённых integrations-service)."""
    async def get_daily_weather(self, city: str, date: datetime) -> Optional[Dict[str, Any]]:
        async with async_session_maker() as session:
            repo = SQLAlchemyWeatherLogRepository(session)
            # Ищем запись за указанную дату (упрощённо – берём последнюю)
            log = await repo.get_latest_by_city(city)
            if log:
                return {
                    "temp_max": log.temperature + 2,   # заглушка
                    "temp_min": log.temperature - 2,
                    "humidity": log.humidity
                }
        return None