"""Initial migration - Create trade_records table

Revision ID: 001
Revises:
Create Date: 2026-03-20

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "trade_records",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("trade_date", sa.Date(), nullable=False),
        sa.Column("trade_time", sa.Time(), nullable=False),
        sa.Column("direction", sa.String(length=4), nullable=False),
        sa.Column("stock_code", sa.String(length=20), nullable=False),
        sa.Column("stock_name", sa.String(length=50), nullable=False),
        sa.Column("price", sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.Column("commission", sa.Numeric(precision=12, scale=2), nullable=True),
        sa.Column("stamp_tax", sa.Numeric(precision=12, scale=2), nullable=True),
        sa.Column("transfer_fee", sa.Numeric(precision=12, scale=2), nullable=True),
        sa.Column("remark", sa.String(length=200), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("idx_trade_date", "trade_records", ["trade_date"])
    op.create_index("idx_direction", "trade_records", ["direction"])
    op.create_index("idx_stock_code", "trade_records", ["stock_code"])
    op.create_index("idx_stock_name", "trade_records", ["stock_name"])


def downgrade() -> None:
    op.drop_index("idx_stock_name", table_name="trade_records")
    op.drop_index("idx_stock_code", table_name="trade_records")
    op.drop_index("idx_direction", table_name="trade_records")
    op.drop_index("idx_trade_date", table_name="trade_records")
    op.drop_table("trade_records")