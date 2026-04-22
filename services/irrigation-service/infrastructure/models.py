from datetime import datetime
from uuid import uuid4
from sqlalchemy import Column, String, Integer, Float, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from infrastructure.database import Base


class IrrigationPlanModel(Base):
    __tablename__ = "irrigation_plans"

    plan_id = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id = Column(PGUUID(as_uuid=True), nullable=False)
    crop_type = Column(String, nullable=False)
    soil_type = Column(String, nullable=False)
    field_area_ha = Column(Float, nullable=False)
    city = Column(String, nullable=False)
    start_date = Column(DateTime, nullable=False)
    recommended_water_m3 = Column(Float, nullable=False)
    next_irrigation_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class WeatherLogModel(Base):   # копия из integrations-service для удобства чтения
    __tablename__ = "weather_logs"
    log_id = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    city = Column(String, nullable=False, index=True)
    temperature = Column(Float, nullable=False)
    description = Column(String, nullable=False)
    humidity = Column(Integer, nullable=True)
    wind_speed = Column(Float, nullable=True)
    recorded_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)