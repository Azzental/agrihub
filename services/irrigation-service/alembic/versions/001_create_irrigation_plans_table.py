"""create_irrigation_plans_table

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'irrigation_plans',
        sa.Column('plan_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('crop_type', sa.String(), nullable=False),
        sa.Column('soil_type', sa.String(), nullable=False),
        sa.Column('field_area_ha', sa.Float(), nullable=False),
        sa.Column('city', sa.String(), nullable=False),
        sa.Column('start_date', sa.DateTime(), nullable=False),
        sa.Column('recommended_water_m3', sa.Float(), nullable=False),
        sa.Column('next_irrigation_date', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('plan_id')
    )
    # Примечание: таблица weather_logs уже создаётся integrations-service, миграция не дублируется


def downgrade() -> None:
    op.drop_table('irrigation_plans')