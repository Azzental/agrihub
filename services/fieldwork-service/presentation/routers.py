import logging
from uuid import UUID
from fastapi import APIRouter, HTTPException, Header
from application.services import FieldworkService
from presentation.schemas import FieldworkTaskCreate, FieldworkTaskResponse

logger = logging.getLogger(__name__)

router = APIRouter()
service = FieldworkService()

@router.post("/tasks", response_model=FieldworkTaskResponse, status_code=201)
async def create_task(task_data: FieldworkTaskCreate, x_user_id: UUID = Header(...)):
    try:
        task = await service.create_task(
            user_id=x_user_id,
            task_type=task_data.task_type,
            field_location=task_data.field_location,
            crop_type=task_data.crop_type,
            city=task_data.city,
            preferred_date=task_data.preferred_date
        )
        return FieldworkTaskResponse(
            task_id=task.task_id,
            user_id=task.user_id,
            task_type=task.task_type,
            field_location=task.field_location,
            crop_type=task.crop_type,
            city=task.city,
            recommended_date=task.recommended_date,
            weather_forecast_summary=task.weather_forecast_summary,
            created_at=task.created_at
        )
    except Exception as e:
        logger.error(f"Error creating fieldwork task: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/tasks", response_model=list[FieldworkTaskResponse])
async def get_tasks(x_user_id: UUID = Header(...)):
    tasks = await service.get_user_tasks(x_user_id)
    return [
        FieldworkTaskResponse(
            task_id=t.task_id,
            user_id=t.user_id,
            task_type=t.task_type,
            field_location=t.field_location,
            crop_type=t.crop_type,
            city=t.city,
            recommended_date=t.recommended_date,
            weather_forecast_summary=t.weather_forecast_summary,
            created_at=t.created_at
        )
        for t in tasks
    ]