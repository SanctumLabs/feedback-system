"""seed initial survey

Revision ID: c8ec7d381419
Revises: a1361dd915d8
Create Date: 2025-05-07 15:03:26.921254

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy import text
from sqlalchemy.orm import sessionmaker

Session = sessionmaker()


# revision identifiers, used by Alembic.
revision: str = 'c8ec7d381419'
down_revision: Union[str, None] = 'a1361dd915d8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    bind = op.get_bind()
    session = Session(bind=bind)

    with open("migrations/sql/initial_survey.sql") as f:
        sql = f.read()
        session.execute(text(sql))

def downgrade() -> None:
    """Downgrade schema."""
    pass
