from datetime import datetime
from uuid import uuid4
from sqlalchemy import Column, String, Float, TIMESTAMP, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from infrastructure.database import Base


class FertilizationPlanModel(Base):
    __tablename__ = "fertilization_plans"

    plan_id = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id = Column(PGUUID(as_uuid=True), nullable=False)
    crop_type = Column(String, nullable=False)
    soil_type = Column(String, nullable=False)
    field_area_ha = Column(Float, nullable=False)
    city = Column(String, nullable=False)
    planting_date = Column(DateTime, nullable=False)
    fertilizer_type = Column(String, nullable=False)
    recommended_date = Column(DateTime, nullable=False)
    amount_kg = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)