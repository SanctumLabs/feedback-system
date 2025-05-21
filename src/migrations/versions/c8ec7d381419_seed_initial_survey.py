"""seed initial survey

Revision ID: c8ec7d381419
Revises: a1361dd915d8
Create Date: 2025-05-07 15:03:26.921254

"""
from typing import Sequence, Union

from alembic import op
from sqlalchemy import text


# revision identifiers, used by Alembic.
revision: str = 'c8ec7d381419'
down_revision: Union[str, None] = 'a1361dd915d8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with open("migrations/sql/initial_survey.sql") as f:
        sql = f.read()

    # Get the connection - this works in both online and offline modes
    connection = op.get_bind()
    
    # Simply execute the SQL directly
    connection.execute(text(sql))

def downgrade() -> None:
    """Downgrade schema."""
    pass
