from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from .entities import FertilizationPlan


class FertilizationPlanRepository(ABC):
    @abstractmethod
    async def create(self, plan: FertilizationPlan) -> FertilizationPlan:
        pass

    @abstractmethod
    async def get_by_user_id(self, user_id: UUID) -> List[FertilizationPlan]:
        pass

    @abstractmethod
    async def get_by_id(self, plan_id: UUID) -> Optional[FertilizationPlan]:
        pass