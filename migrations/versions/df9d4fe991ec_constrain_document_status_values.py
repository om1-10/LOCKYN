"""constrain document status values

Revision ID: df9d4fe991ec
Revises: ef00eb89d7ba
Create Date: 2026-11-04 14:46:53.133024

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'df9d4fe991ec'
down_revision: Union[str, Sequence[str], None] = 'ef00eb89d7ba'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_check_constraint(
        "ck_documents_status",
        "documents",
        "status IN ('uploaded', 'processing', 'ready')",
    )


def downgrade() -> None:
    op.drop_constraint(
        "ck_documents_status",
        "documents",
        type_="check",
    )
