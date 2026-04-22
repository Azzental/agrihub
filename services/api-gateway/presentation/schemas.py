from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr

# Базовые схемы пользователя (как в старом проекте)
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None

class UserResponse(BaseModel):
    user_id: UUID
    email: str
    full_name: Optional[str]
    created_at: datetime
    updated_at: datetime

class UserUpdate(BaseModel):
    full_name: Optional[str] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# Weather схемы (как в старом проекте)
class WeatherFetchRequest(BaseModel):
    city: str

class WeatherLogResponse(BaseModel):
    log_id: UUID
    city: str
    temperature: float
    description: str
    humidity: Optional[int]
    wind_speed: Optional[float]
    recorded_at: datetime
    created_at: datetime

# Irrigation схемы
class IrrigationPlanCreate(BaseModel):
    crop_type: str          # например, "corn", "wheat", "tomato"
    soil_type: str          # "sandy", "loamy", "clay"
    field_area_ha: float    # площадь поля в гектарах
    city: str               # для получения погоды
    start_date: datetime

class IrrigationPlanResponse(BaseModel):
    plan_id: UUID
    user_id: UUID
    crop_type: str
    soil_type: str
    field_area_ha: float
    city: str
    start_date: datetime
    recommended_water_m3: float   # рекомендуемый объём воды (м³)
    next_irrigation_date: datetime
    created_at: datetime

# Fieldwork схемы
class FieldworkTaskCreate(BaseModel):
    task_type: str          # "plowing", "seeding", "harvesting", "spraying"
    field_location: str
    crop_type: str
    city: str
    preferred_date: Optional[datetime] = None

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

# Fertilization схемы
class FertilizationPlanCreate(BaseModel):
    crop_type: str
    soil_type: str
    field_area_ha: float
    city: str
    planting_date: datetime
    fertilizer_type: str   # "nitrogen", "phosphorus", "potassium", "complex"

class FertilizationPlanResponse(BaseModel):
    plan_id: UUID
    user_id: UUID
    crop_type: str
    soil_type: str
    field_area_ha: float
    city: str
    planting_date: datetime
    fertilizer_type: str
    recommended_date: datetime
    amount_kg: float
    created_at: datetime