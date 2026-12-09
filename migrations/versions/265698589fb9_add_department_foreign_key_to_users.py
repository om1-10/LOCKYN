"""add department foreign key to users

Revision ID: 265698589fb9
Revises: e06e8728efd6
Create Date: 2026-11-04 07:19:54.578329

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '265698589fb9'
down_revision: Union[str, Sequence[str], None] = 'e06e8728efd6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.add_column(
        'users',
        sa.Column('department_id', sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        'fk_users_department_id_departments',
        'users',
        'departments',
        ['department_id'],
        ['id']
    )

def downgrade() -> None:
    op.drop_constraint(
        'fk_users_department_id_departments',
        'users',
        type_='foreignkey'
    )

    op.drop_column('users', 'department_id')
