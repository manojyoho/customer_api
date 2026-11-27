
"""add missing customer columns

Revision ID: 5da6a109e77a
Revises: 20261127_0001
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '5da6a109e77a'
down_revision: Union[str, None] = '20261127_0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column(
        "customers",
        sa.Column("email", sa.String(length=320), nullable=True)
    )

    op.add_column(
        "customers",
        sa.Column("phone", sa.String(length=50), nullable=True)
    )

    op.add_column(
        "customers",
        sa.Column("city", sa.String(length=100), nullable=True)
    )

    op.add_column(
        "customers",
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False
        )
    )

    op.create_unique_constraint(
        "uq_customers_email",
        "customers",
        ["email"]
    )


def downgrade() -> None:

    op.drop_constraint(
        "uq_customers_email",
        "customers",
        type_="unique"
    )

    op.drop_column("customers", "created_at")
    op.drop_column("customers", "city")
    op.drop_column("customers", "phone")
    op.drop_column("customers", "email")
