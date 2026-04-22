import logging
from uuid import UUID

from fastapi import APIRouter, HTTPException, Depends

from infrastructure.settings import settings
from infrastructure.http_client import HTTPClient
from infrastructure.auth import create_access_token
from infrastructure.messaging import get_publisher
from presentation.schemas import (
    UserCreate, UserResponse, UserUpdate, LoginRequest, TokenResponse,
    WeatherLogResponse, WeatherFetchRequest,
    IrrigationPlanCreate, IrrigationPlanResponse,
    FieldworkTaskCreate, FieldworkTaskResponse,
    FertilizationPlanCreate, FertilizationPlanResponse
)
from presentation.dependencies import get_current_user_id

logger = logging.getLogger(__name__)

auth_router = APIRouter()
users_router = APIRouter()
integrations_router = APIRouter()
irrigation_router = APIRouter()
fieldwork_router = APIRouter()
fertilization_router = APIRouter()

users_client = HTTPClient(settings.users_service_url)
integrations_client = HTTPClient(settings.integrations_service_url)
irrigation_client = HTTPClient(settings.irrigation_service_url)
fieldwork_client = HTTPClient(settings.fieldwork_service_url)
fertilization_client = HTTPClient(settings.fertilization_service_url)


# Auth endpoints (без изменений)
@auth_router.post("/register", response_model=UserResponse, status_code=201)
async def register(user_data: UserCreate):
    result = await users_client.post("/api/v1/users/", data=user_data.model_dump())
    if not result:
        raise HTTPException(status_code=500, detail="Failed to create user")
    return UserResponse(**result)


@auth_router.post("/login", response_model=TokenResponse)
async def login(credentials: LoginRequest):
    user_data = await users_client.get(f"/api/v1/users/email/{credentials.email}")
    if not user_data:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    password_check = await users_client.post(
        "/api/v1/users/verify-password",
        data={"email": credentials.email, "password": credentials.password}
    )
    if not password_check or not password_check.get("valid", False):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    access_token = create_access_token(data={"sub": str(user_data["user_id"])})
    return TokenResponse(access_token=access_token)


# Users endpoints
@users_router.get("/me", response_model=UserResponse)
async def get_current_user(user_id: UUID = Depends(get_current_user_id)):
    result = await users_client.get(f"/api/v1/users/{user_id}")
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return UserResponse(**result)


@users_router.put("/me", response_model=UserResponse)
async def update_current_user(user_data: UserUpdate, user_id: UUID = Depends(get_current_user_id)):
    result = await users_client.put(f"/api/v1/users/{user_id}", data=user_data.model_dump())
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return UserResponse(**result)


# Integrations (Weather) endpoints
@integrations_router.post("/weather/fetch", response_model=WeatherLogResponse, status_code=201)
async def fetch_weather(request: WeatherFetchRequest):
    result = await integrations_client.post("/api/v1/weather/fetch", data=request.model_dump())
    if not result:
        raise HTTPException(status_code=500, detail="Failed to fetch weather")
    try:
        publisher = get_publisher()
        await publisher.request_weather_fetch(request.city)
    except Exception as e:
        logger.warning(f"Failed to publish weather fetch message: {e}")
    return WeatherLogResponse(**result)


@integrations_router.get("/weather/{city}/latest", response_model=WeatherLogResponse)
async def get_latest_weather(city: str):
    result = await integrations_client.get(f"/api/v1/weather/{city}/latest")
    if not result:
        raise HTTPException(status_code=404, detail="Weather data not found")
    return WeatherLogResponse(**result)


@integrations_router.get("/weather/{city}/history", response_model=list[WeatherLogResponse])
async def get_weather_history(city: str, limit: int = 10):
    result = await integrations_client.get(f"/api/v1/weather/{city}/history?limit={limit}")
    return [WeatherLogResponse(**item) for item in result] if result else []


# Irrigation endpoints
@irrigation_router.post("/plans", response_model=IrrigationPlanResponse, status_code=201)
async def create_irrigation_plan(plan: IrrigationPlanCreate, user_id: UUID = Depends(get_current_user_id)):
    headers = {"X-User-Id": str(user_id)}
    data = plan.model_dump(mode='json')
    data["user_id"] = str(user_id)
    result = await irrigation_client.post("/api/v1/irrigation/plans", data=data, headers=headers)
    if not result:
        raise HTTPException(status_code=500, detail="Failed to create irrigation plan")
    return IrrigationPlanResponse(**result)


@irrigation_router.get("/plans", response_model=list[IrrigationPlanResponse])
async def get_irrigation_plans(user_id: UUID = Depends(get_current_user_id)):
    headers = {"X-User-Id": str(user_id)}
    result = await irrigation_client.get("/api/v1/irrigation/plans", headers=headers)
    return [IrrigationPlanResponse(**item) for item in result] if result else []


# Fieldwork endpoints
@fieldwork_router.post("/tasks", response_model=FieldworkTaskResponse, status_code=201)
async def create_fieldwork_task(task: FieldworkTaskCreate, user_id: UUID = Depends(get_current_user_id)):
    headers = {"X-User-Id": str(user_id)}
    data = task.model_dump(mode='json')
    data["user_id"] = str(user_id)
    result = await fieldwork_client.post("/api/v1/fieldwork/tasks", data=data, headers=headers)
    if not result:
        raise HTTPException(status_code=500, detail="Failed to create fieldwork task")
    return FieldworkTaskResponse(**result)


@fieldwork_router.get("/tasks", response_model=list[FieldworkTaskResponse])
async def get_fieldwork_tasks(user_id: UUID = Depends(get_current_user_id)):
    headers = {"X-User-Id": str(user_id)}
    result = await fieldwork_client.get("/api/v1/fieldwork/tasks", headers=headers)
    return [FieldworkTaskResponse(**item) for item in result] if result else []


# Fertilization endpoints
@fertilization_router.post("/plans", response_model=FertilizationPlanResponse, status_code=201)
async def create_fertilization_plan(plan: FertilizationPlanCreate, user_id: UUID = Depends(get_current_user_id)):
    headers = {"X-User-Id": str(user_id)}
    data = plan.model_dump(mode='json')
    data["user_id"] = str(user_id)
    result = await fertilization_client.post("/api/v1/fertilization/plans", data=data, headers=headers)
    if not result:
        raise HTTPException(status_code=500, detail="Failed to create fertilization plan")
    return FertilizationPlanResponse(**result)


@fertilization_router.get("/plans", response_model=list[FertilizationPlanResponse])
async def get_fertilization_plans(user_id: UUID = Depends(get_current_user_id)):
    headers = {"X-User-Id": str(user_id)}
    result = await fertilization_client.get("/api/v1/fertilization/plans", headers=headers)
    return [FertilizationPlanResponse(**item) for item in result] if result else []