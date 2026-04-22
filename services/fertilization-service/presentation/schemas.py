from datetime import datetime
from uuid import UUID
from pydantic import BaseModel

class FertilizationPlanCreate(BaseModel):
    crop_type: str
    soil_type: str
    field_area_ha: float
    city: str
    planting_date: datetime | None
    fertilizer_type: str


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