from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from .entities import IrrigationPlan


class IrrigationPlanRepository(ABC):
    @abstractmethod
    async def create(self, plan: IrrigationPlan) -> IrrigationPlan:
        pass

    @abstractmethod
    async def get_by_user_id(self, user_id: UUID) -> List[IrrigationPlan]:
        pass

    @abstractmethod
    async def get_by_id(self, plan_id: UUID) -> Optional[IrrigationPlan]:
        pass