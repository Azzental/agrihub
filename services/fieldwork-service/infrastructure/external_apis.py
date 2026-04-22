import logging
from datetime import datetime, timedelta

from infrastructure.settings import settings


logger = logging.getLogger(__name__)


class WeatherForecastProvider:

    async def get_14day_forecast(self, city: str):
        # Заглушка: возвращаем фиктивный прогноз
        forecast = []
        base_date = datetime.utcnow().date()
        for i in range(14):
            day = base_date + timedelta(days=i)
            forecast.append({
                "date": day.isoformat(),
                "temp": 20 + i % 5,
                "precipitation_prob": (i * 7) % 100
            })
        return forecast