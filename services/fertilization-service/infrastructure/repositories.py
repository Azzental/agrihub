from typing import List, Optional
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from domain.entities import FertilizationPlan
from domain.repositories import FertilizationPlanRepository
from .models import FertilizationPlanModel


class SQLAlchemyFertilizationPlanRepository(FertilizationPlanRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    def _to_entity(self, model: FertilizationPlanModel) -> FertilizationPlan:
        return FertilizationPlan(
            plan_id=model.plan_id,
            user_id=model.user_id,
            crop_type=model.crop_type,
            soil_type=model.soil_type,
            field_area_ha=model.field_area_ha,
            city=model.city,
            planting_date=model.planting_date,
            fertilizer_type=model.fertilizer_type,
            recommended_date=model.recommended_date,
            amount_kg=model.amount_kg,
            created_at=model.created_at
        )

    def _to_model(self, entity: FertilizationPlan) -> FertilizationPlanModel:
        return FertilizationPlanModel(
            plan_id=entity.plan_id,
            user_id=entity.user_id,
            crop_type=entity.crop_type,
            soil_type=entity.soil_type,
            field_area_ha=entity.field_area_ha,
            city=entity.city,
            planting_date=entity.planting_date,
            fertilizer_type=entity.fertilizer_type,
            recommended_date=entity.recommended_date,
            amount_kg=entity.amount_kg,
            created_at=entity.created_at
        )

    async def create(self, plan: FertilizationPlan) -> FertilizationPlan:
        model = self._to_model(plan)
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    async def get_by_user_id(self, user_id: UUID) -> List[FertilizationPlan]:
        result = await self.session.execute(
            select(FertilizationPlanModel).where(FertilizationPlanModel.user_id == user_id)
        )
        models = result.scalars().all()
        return [self._to_entity(m) for m in models]

    async def get_by_id(self, plan_id: UUID) -> Optional[FertilizationPlan]:
        result = await self.session.execute(
            select(FertilizationPlanModel).where(FertilizationPlanModel.plan_id == plan_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None