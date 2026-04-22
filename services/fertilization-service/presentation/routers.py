import logging
from uuid import UUID
from fastapi import APIRouter, HTTPException, Header
from application.services import FertilizationService
from presentation.schemas import FertilizationPlanCreate, FertilizationPlanResponse

logger = logging.getLogger(__name__)

router = APIRouter()
service = FertilizationService()

@router.post("/plans", response_model=FertilizationPlanResponse, status_code=201)
async def create_plan(plan_data: FertilizationPlanCreate, x_user_id: UUID = Header(...)):
    try:
        plan = await service.create_plan(
            user_id=x_user_id,
            crop_type=plan_data.crop_type,
            soil_type=plan_data.soil_type,
            field_area_ha=plan_data.field_area_ha,
            city=plan_data.city,
            planting_date=plan_data.planting_date,
            fertilizer_type=plan_data.fertilizer_type
        )
        return FertilizationPlanResponse(
            plan_id=plan.plan_id,
            user_id=plan.user_id,
            crop_type=plan.crop_type,
            soil_type=plan.soil_type,
            field_area_ha=plan.field_area_ha,
            city=plan.city,
            planting_date=plan.planting_date,
            fertilizer_type=plan.fertilizer_type,
            recommended_date=plan.recommended_date,
            amount_kg=plan.amount_kg,
            created_at=plan.created_at
        )
    except Exception as e:
        logger.error(f"Error creating fertilization plan: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/plans", response_model=list[FertilizationPlanResponse])
async def get_plans(x_user_id: UUID = Header(...)):
    plans = await service.get_user_plans(x_user_id)
    return [
        FertilizationPlanResponse(
            plan_id=p.plan_id,
            user_id=p.user_id,
            crop_type=p.crop_type,
            soil_type=p.soil_type,
            field_area_ha=p.field_area_ha,
            city=p.city,
            planting_date=p.planting_date,
            fertilizer_type=p.fertilizer_type,
            recommended_date=p.recommended_date,
            amount_kg=p.amount_kg,
            created_at=p.created_at
        )
        for p in plans
    ]