from datetime import datetime
from uuid import UUID
from pydantic import BaseModel

class IrrigationPlanCreate(BaseModel):
    crop_type: str
    soil_type: str
    field_area_ha: float
    city: str
    start_date: datetime | None


class IrrigationPlanResponse(BaseModel):
    plan_id: UUID
    user_id: UUID
    crop_type: str
    soil_type: str
    field_area_ha: float
    city: str
    start_date: datetime
    recommended_water_m3: float
    next_irrigation_date: datetime | None
    created_at: datetime