import pytest
from uuid import uuid4
from datetime import datetime
from pathlib import Path

from .utils import load_module_from_path


service_path = Path(__file__).parent.parent / "services" / "fieldwork-service"
entities_module = load_module_from_path("fieldwork_entities", service_path / "domain" / "entities.py")

FieldworkTask = entities_module.FieldworkTask


class MockFieldworkTaskRepository:
    def __init__(self):
        self.tasks = []
    async def create(self, task):
        self.tasks.append(task)
        return task
    async def get_by_user_id(self, user_id):
        return [t for t in self.tasks if t.user_id == user_id]

# @pytest.mark.asyncio
async def test_create_fieldwork_task():
    repo = MockFieldworkTaskRepository()
    user_id = uuid4()
    task = FieldworkTask(
        user_id=user_id,
        task_type="plowing",
        field_location="Field A",
        crop_type="wheat",
        city="Moscow",
        recommended_date=datetime.utcnow(),
        weather_forecast_summary="Sunny"
    )
    saved = await repo.create(task)
    assert saved.user_id == user_id
    assert saved.task_type == "plowing"