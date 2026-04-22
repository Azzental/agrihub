import logging
from uuid import UUID
from fastapi import APIRouter, HTTPException, Header
from application.services import IrrigationService
from presentation.schemas import IrrigationPlanCreate, IrrigationPlanResponse

logger = logging.getLogger(__name__)

router = APIRouter()
service = IrrigationService()


@router.post("/plans", response_model=IrrigationPlanResponse, status_code=201)
async def create_plan(plan_data: IrrigationPlanCreate, x_user_id: UUID = Header(...)):
    try:
        plan = await service.create_irrigation_plan(
            user_id=x_user_id,
            crop_type=plan_data.crop_type,
            soil_type=plan_data.soil_type,
            field_area_ha=plan_data.field_area_ha,
            city=plan_data.city,
            start_date=plan_data.start_date
        )
        return IrrigationPlanResponse(
            plan_id=plan.plan_id,
            user_id=plan.user_id,
            crop_type=plan.crop_type,
            soil_type=plan.soil_type,
            field_area_ha=plan.field_area_ha,
            city=plan.city,
            start_date=plan.start_date,
            recommended_water_m3=plan.recommended_water_m3,
            next_irrigation_date=plan.next_irrigation_date,
            created_at=plan.created_at
        )
    except Exception as e:
        logger.error(f"Error creating irrigation plan: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/plans", response_model=list[IrrigationPlanResponse])
async def get_plans(x_user_id: UUID = Header(...)):
    plans = await service.get_user_plans(x_user_id)
    return [
        IrrigationPlanResponse(
            plan_id=p.plan_id,
            user_id=p.user_id,
            crop_type=p.crop_type,
            soil_type=p.soil_type,
            field_area_ha=p.field_area_ha,
            city=p.city,
            start_date=p.start_date,
            recommended_water_m3=p.recommended_water_m3,
            next_irrigation_date=p.next_irrigation_date,
            created_at=p.created_at
        )
        for p in plans
    ]