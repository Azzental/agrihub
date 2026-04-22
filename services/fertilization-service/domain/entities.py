from datetime import datetime
from uuid import UUID, uuid4

class FertilizationPlan:
    def __init__(self, user_id: UUID, crop_type: str, soil_type: str, field_area_ha: float,
                 city: str, planting_date: datetime, fertilizer_type: str,
                 recommended_date: datetime, amount_kg: float,
                 plan_id: UUID = None, created_at: datetime = None):
        self.plan_id = plan_id or uuid4()
        self.user_id = user_id
        self.crop_type = crop_type
        self.soil_type = soil_type
        self.field_area_ha = field_area_ha
        self.city = city
        self.planting_date = planting_date
        self.fertilizer_type = fertilizer_type
        self.recommended_date = recommended_date
        self.amount_kg = amount_kg
        self.created_at = created_at or datetime.utcnow()