import pytest
from uuid import uuid4
from datetime import datetime
from pathlib import Path

from .utils import load_module_from_path


service_path = Path(__file__).parent.parent / "services" / "fertilization-service"
entities_module = load_module_from_path("fertilization_entities", service_path / "domain" / "entities.py")

FertilizationPlan = entities_module.FertilizationPlan


class MockFertilizationPlanRepository:
    def __init__(self):
        self.plans = []
    async def create(self, plan):
        self.plans.append(plan)
        return plan
    async def get_by_user_id(self, user_id):
        return [p for p in self.plans if p.user_id == user_id]

# @pytest.mark.asyncio
async def test_create_fertilization_plan():
    repo = MockFertilizationPlanRepository()
    user_id = uuid4()
    plan = FertilizationPlan(
        user_id=user_id,
        crop_type="corn",
        soil_type="loamy",
        field_area_ha=5.0,
        city="Moscow",
        planting_date=datetime.utcnow(),
        fertilizer_type="nitrogen",
        recommended_date=datetime.utcnow(),
        amount_kg=750.0
    )
    saved = await repo.create(plan)
    assert saved.amount_kg == 750.0
