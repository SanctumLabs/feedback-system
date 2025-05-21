"""drop user id on response

Revision ID: 4a86ba097b0e
Revises: c8ec7d381419
Create Date: 2025-05-21 11:48:53.762219

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4a86ba097b0e'
down_revision: Union[str, None] = 'c8ec7d381419'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_constraint(
        constraint_name="response_user_survey_constraint",
        table_name="responses",
        type_="unique",
        schema="feedback",
    )
    op.drop_constraint(
        constraint_name="response_identifier_user_constraint",
        table_name="responses",
        type_="unique",
        schema="feedback",
    )
    # remove not null constraint from user_id
    op.alter_column(
        table_name="responses",
        column_name="user_id",
        existing_type=sa.String(),
        schema="feedback",
        nullable=True,
    )

def downgrade() -> None:
    """Downgrade schema."""
    op.create_unique_constraint(
        constraint_name="response_user_survey_constraint",
        table_name="responses",
        columns=["user_id", "survey_id"],
        schema="feedback",
    )
    op.create_unique_constraint(
        constraint_name="response_identifier_user_constraint",
        table_name="responses",
        columns=["identifier", "user_id"],
        schema="feedback",
    )

