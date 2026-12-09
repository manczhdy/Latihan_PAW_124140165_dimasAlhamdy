"""create kategori and item tables

Revision ID: 0001
Revises:
Create Date: 2026-12-09

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nama", sa.String(50), unique=True, nullable=False),
    )
    op.create_table(
        "item",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("judul", sa.String(100), nullable=False),
        sa.Column(
            "kategori_id",
            sa.Integer(),
            sa.ForeignKey("kategori.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("kabupaten", sa.String(50), nullable=False),
        sa.Column("harga_tiket", sa.String(50), nullable=False),
        sa.Column("jam_buka", sa.String(100), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("item")
    op.drop_table("kategori")
