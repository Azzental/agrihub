import pytest
from uuid import uuid4
from datetime import datetime
from pathlib import Path

from .utils import load_module_from_path


service_path = Path(__file__).parent.parent / "services" / "irrigation-service"
entities_module = load_module_from_path("irrigation_entities", service_path / "domain" / "entities.py")

IrrigationPlan = entities_module.IrrigationPlan


class MockIrrigationPlanRepository:
    def __init__(self):
        self.plans = []
    async def create(self, plan):
        self.plans.append(plan)
        return plan
    async def get_by_user_id(self, user_id):
        return [p for p in self.plans if p.user_id == user_id]


# @pytest.mark.asyncio
async def test_create_irrigation_plan():
    repo = MockIrrigationPlanRepository()
    user_id = uuid4()
    plan = IrrigationPlan(
        user_id=user_id,
        crop_type="corn",
        soil_type="loamy",
        field_area_ha=2.5,
        city="Moscow",
        start_date=datetime.utcnow(),
        recommended_water_m3=120.5
    )
    saved = await repo.create(plan)
    assert saved.user_id == user_id
    assert saved.recommended_water_m3 == 120.5