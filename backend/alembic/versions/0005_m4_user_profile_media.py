"""Milestone 4: user profile banner_url and bio

Revision ID: 0005_m4_user_profile_media
Revises: 0004_m3_user_isolation
Create Date: 2026-12-14 21:35:00

"""
from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0005_m4_user_profile_media"
down_revision: Union[str, None] = "0004_m3_user_isolation"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _existing_user_columns() -> set[str]:
    if context.is_offline_mode():
        return set()
    insp = sa.inspect(op.get_bind())
    if not insp.has_table("users"):
        return set()
    return {col["name"] for col in insp.get_columns("users")}


def upgrade() -> None:
    cols = _existing_user_columns()
    with op.batch_alter_table("users") as batch_op:
        if "banner_url" not in cols:
            batch_op.add_column(sa.Column("banner_url", sa.String(length=512), nullable=True))
        if "bio" not in cols:
            batch_op.add_column(sa.Column("bio", sa.Text(), nullable=True))


def downgrade() -> None:
    cols = _existing_user_columns()
    with op.batch_alter_table("users") as batch_op:
        if context.is_offline_mode() or "bio" in cols:
            batch_op.drop_column("bio")
        if context.is_offline_mode() or "banner_url" in cols:
            batch_op.drop_column("banner_url")
