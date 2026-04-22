from datetime import datetime
from uuid import UUID, uuid4

class FieldworkTask:
    def __init__(self, user_id: UUID, task_type: str, field_location: str, crop_type: str,
                 city: str, recommended_date: datetime, weather_forecast_summary: str,
                 task_id: UUID = None, created_at: datetime = None):
        self.task_id = task_id or uuid4()
        self.user_id = user_id
        self.task_type = task_type
        self.field_location = field_location
        self.crop_type = crop_type
        self.city = city
        self.recommended_date = recommended_date
        self.weather_forecast_summary = weather_forecast_summary
        self.created_at = created_at or datetime.utcnow()