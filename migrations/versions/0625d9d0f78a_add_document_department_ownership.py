
"""add document department ownership

Revision ID: 0625d9d0f78a
Revises: 7fecc51f6415
Create Date: 2026-11-30 16:38:44.984826
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# Alembic revision identifiers
revision: str = "0625d9d0f78a"
down_revision: Union[str, Sequence[str], None] = "7fecc51f6415"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add department ownership to documents."""

    # 1. Add column without affecting existing documents
    op.add_column(
        "documents",
        sa.Column(
            "department_id",
            sa.Integer(),
            nullable=True
        )
    )

    # 2. Create a named foreign key
    op.create_foreign_key(
        "fk_documents_department_id",
        "documents",
        "departments",
        ["department_id"],
        ["id"]
    )


def downgrade() -> None:
    """Remove department ownership if migration is reversed."""

    # 1. Remove foreign key first
    op.drop_constraint(
        "fk_documents_department_id",
        "documents",
        type_="foreignkey"
    )

    # 2. Remove department column
    op.drop_column(
        "documents",
        "department_id"
    )
