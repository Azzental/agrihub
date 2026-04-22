from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional


class IrrigationPlan:
    def __init__(
        self,
        user_id: UUID,
        crop_type: str,
        soil_type: str,
        field_area_ha: float,
        city: str,
        start_date: datetime,
        recommended_water_m3: float = 0.0,
        next_irrigation_date: Optional[datetime] = None,
        plan_id: Optional[UUID] = None,
        created_at: Optional[datetime] = None
    ):
        self.plan_id = plan_id or uuid4()
        self.user_id = user_id
        self.crop_type = crop_type
        self.soil_type = soil_type
        self.field_area_ha = field_area_ha
        self.city = city
        self.start_date = start_date
        self.recommended_water_m3 = recommended_water_m3
        self.next_irrigation_date = next_irrigation_date
        self.created_at = created_at or datetime.utcnow()


# From integrations-service. Used for . 
# I don't think it's correct to duplicate that here...
class WeatherLog:
    def __init__(
        self,
        city: str,
        temperature: float,
        description: str,
        humidity: Optional[int] = None,
        wind_speed: Optional[float] = None,
        log_id: Optional[UUID] = None,
        recorded_at: Optional[datetime] = None,
        created_at: Optional[datetime] = None
    ):
        self.log_id = log_id or uuid4()
        self.city = city
        self.temperature = temperature
        self.description = description
        self.humidity = humidity
        self.wind_speed = wind_speed
        self.recorded_at = recorded_at or datetime.utcnow()
        self.created_at = created_at or datetime.utcnow()