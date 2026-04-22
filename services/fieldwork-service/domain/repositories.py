from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from .entities import FieldworkTask


class FieldworkTaskRepository(ABC):
    @abstractmethod
    async def create(self, task: FieldworkTask) -> FieldworkTask:
        pass

    @abstractmethod
    async def get_by_user_id(self, user_id: UUID) -> List[FieldworkTask]:
        pass

    @abstractmethod
    async def get_by_id(self, task_id: UUID) -> Optional[FieldworkTask]:
        pass