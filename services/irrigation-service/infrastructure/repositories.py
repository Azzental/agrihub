from typing import List, Optional
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from domain.entities import IrrigationPlan
from domain.repositories import IrrigationPlanRepository
from .models import IrrigationPlanModel, WeatherLogModel
from domain.entities import WeatherLog # TODO: Dublicated. 


class SQLAlchemyIrrigationPlanRepository(IrrigationPlanRepository):
    def __init__(self, session: AsyncSession):
        self.session = session


    def _to_entity(self, model: IrrigationPlanModel) -> IrrigationPlan:
        return IrrigationPlan(
            plan_id=model.plan_id,
            user_id=model.user_id,
            crop_type=model.crop_type,
            soil_type=model.soil_type,
            field_area_ha=model.field_area_ha,
            city=model.city,
            start_date=model.start_date,
            recommended_water_m3=model.recommended_water_m3,
            next_irrigation_date=model.next_irrigation_date,
            created_at=model.created_at
        )


    def _to_model(self, entity: IrrigationPlan) -> IrrigationPlanModel:
        return IrrigationPlanModel(
            plan_id=entity.plan_id,
            user_id=entity.user_id,
            crop_type=entity.crop_type,
            soil_type=entity.soil_type,
            field_area_ha=entity.field_area_ha,
            city=entity.city,
            start_date=entity.start_date,
            recommended_water_m3=entity.recommended_water_m3,
            next_irrigation_date=entity.next_irrigation_date,
            created_at=entity.created_at
        )


    async def create(self, plan: IrrigationPlan) -> IrrigationPlan:
        model = self._to_model(plan)
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)


    async def get_by_user_id(self, user_id: UUID) -> List[IrrigationPlan]:
        result = await self.session.execute(
            select(IrrigationPlanModel).where(IrrigationPlanModel.user_id == user_id)
        )
        models = result.scalars().all()
        return [self._to_entity(m) for m in models]


    async def get_by_id(self, plan_id: UUID) -> Optional[IrrigationPlan]:
        result = await self.session.execute(
            select(IrrigationPlanModel).where(IrrigationPlanModel.plan_id == plan_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None


class SQLAlchemyWeatherLogRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def get_latest_by_city(self, city: str) -> Optional[WeatherLog]:
        result = await self.session.execute(
            select(WeatherLogModel)
            .where(WeatherLogModel.city == city)
            .order_by(WeatherLogModel.recorded_at.desc())
            .limit(1)
        )
        model = result.scalar_one_or_none()
        if model:
            return WeatherLog(
                log_id=model.log_id,
                city=model.city,
                temperature=model.temperature,
                description=model.description,
                humidity=model.humidity,
                wind_speed=model.wind_speed,
                recorded_at=model.recorded_at,
                created_at=model.created_at
            )
        return None