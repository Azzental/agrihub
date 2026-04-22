from datetime import datetime
from uuid import uuid4
from sqlalchemy import Column, String, TIMESTAMP, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from infrastructure.database import Base


class FieldworkTaskModel(Base):
    __tablename__ = "fieldwork_tasks"

    task_id = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id = Column(PGUUID(as_uuid=True), nullable=False)
    task_type = Column(String, nullable=False)
    field_location = Column(String, nullable=False)
    crop_type = Column(String, nullable=False)
    city = Column(String, nullable=False)
    recommended_date = Column(DateTime, nullable=False)
    weather_forecast_summary = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)