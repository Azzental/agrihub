"""create_fertilization_plans_table

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '001'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'fertilization_plans',
        sa.Column('plan_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('crop_type', sa.String(), nullable=False),
        sa.Column('soil_type', sa.String(), nullable=False),
        sa.Column('field_area_ha', sa.Float(), nullable=False),
        sa.Column('city', sa.String(), nullable=False),
        sa.Column('planting_date', sa.DateTime(), nullable=False),
        sa.Column('fertilizer_type', sa.String(), nullable=False),
        sa.Column('recommended_date', sa.DateTime(), nullable=False),
        sa.Column('amount_kg', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('plan_id')
    )

def downgrade():
    op.drop_table('fertilization_plans')