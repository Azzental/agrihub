from typing import List, Optional
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from domain.entities import FieldworkTask
from domain.repositories import FieldworkTaskRepository
from .models import FieldworkTaskModel


class SQLAlchemyFieldworkTaskRepository(FieldworkTaskRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    def _to_entity(self, model: FieldworkTaskModel) -> FieldworkTask:
        return FieldworkTask(
            task_id=model.task_id,
            user_id=model.user_id,
            task_type=model.task_type,
            field_location=model.field_location,
            crop_type=model.crop_type,
            city=model.city,
            recommended_date=model.recommended_date,
            weather_forecast_summary=model.weather_forecast_summary,
            created_at=model.created_at
        )

    def _to_model(self, entity: FieldworkTask) -> FieldworkTaskModel:
        return FieldworkTaskModel(
            task_id=entity.task_id,
            user_id=entity.user_id,
            task_type=entity.task_type,
            field_location=entity.field_location,
            crop_type=entity.crop_type,
            city=entity.city,
            recommended_date=entity.recommended_date,
            weather_forecast_summary=entity.weather_forecast_summary,
            created_at=entity.created_at
        )

    async def create(self, task: FieldworkTask) -> FieldworkTask:
        model = self._to_model(task)
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    async def get_by_user_id(self, user_id: UUID) -> List[FieldworkTask]:
        result = await self.session.execute(
            select(FieldworkTaskModel).where(FieldworkTaskModel.user_id == user_id)
        )
        models = result.scalars().all()
        return [self._to_entity(m) for m in models]

    async def get_by_id(self, task_id: UUID) -> Optional[FieldworkTask]:
        result = await self.session.execute(
            select(FieldworkTaskModel).where(FieldworkTaskModel.task_id == task_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None