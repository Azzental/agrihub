from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field

class Exchanges:
    USERS = "users.events"
    INTEGRATIONS = "integrations.events"
    IRRIGATION = "irrigation.events"
    FIELDWORK = "fieldwork.events"
    FERTILIZATION = "fertilization.events"

class RoutingKeys:
    USER_CREATED = "user.created"
    USER_DELETED = "user.deleted"
    WEATHER_UPDATED = "weather.updated"
    IRRIGATION_PLAN_CREATED = "irrigation.plan.created"
    FIELDWORK_TASK_CREATED = "fieldwork.task.created"
    FERTILIZATION_PLAN_CREATED = "fertilization.plan.created"

class BaseEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(UUID(int=0)))
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class UserCreatedEvent(BaseEvent):
    user_id: UUID
    email: str
    full_name: Optional[str] = None

class UserDeletedEvent(BaseEvent):
    user_id: UUID

class WeatherUpdatedEvent(BaseEvent):
    city: str
    temperature: float
    description: str
    humidity: Optional[int] = None
    wind_speed: Optional[float] = None
    recorded_at: datetime

class IrrigationPlanCreatedEvent(BaseEvent):
    plan_id: UUID
    user_id: UUID
    recommended_water_m3: float

class FieldworkTaskCreatedEvent(BaseEvent):
    task_id: UUID
    user_id: UUID
    task_type: str
    recommended_date: datetime

class FertilizationPlanCreatedEvent(BaseEvent):
    plan_id: UUID
    user_id: UUID
    fertilizer_type: str
    amount_kg: float
    recommended_date: datetime