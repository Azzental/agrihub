from datetime import datetime
from uuid import UUID
from pydantic import BaseModel

class FieldworkTaskCreate(BaseModel):
    task_type: str
    field_location: str
    crop_type: str
    city: str
    preferred_date: datetime | None = None


class FieldworkTaskResponse(BaseModel):
    task_id: UUID
    user_id: UUID
    task_type: str
    field_location: str
    crop_type: str
    city: str
    recommended_date: datetime
    weather_forecast_summary: str
    created_at: datetime