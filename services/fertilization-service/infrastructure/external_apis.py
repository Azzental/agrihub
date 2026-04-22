import logging
from datetime import datetime
from typing import Optional, Dict, Any
from infrastructure.settings import settings
from infrastructure.database import async_session_maker
from infrastructure.repositories import SQLAlchemyWeatherLogRepository

logger = logging.getLogger(__name__)


class WeatherDataProvider:
    async def get_current_weather(self, city: str) -> Optional[Dict[str, Any]]:
        async with async_session_maker() as session:
            repo = SQLAlchemyWeatherLogRepository(session)
            log = await repo.get_latest_by_city(city)
            if log:
                return {
                    "temperature": log.temperature,
                    "humidity": log.humidity,
                    "description": log.description
                }
        return None