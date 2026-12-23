"""Admin moderation fields: user banned_at and ban_reason

Revision ID: 0006_admin_ban_fields
Revises: 0005_m4_user_profile_media
Create Date: 2026-12-23 09:45:00

"""
from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0006_admin_ban_fields"
down_revision: Union[str, None] = "0005_m4_user_profile_media"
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
        if "banned_at" not in cols:
            batch_op.add_column(sa.Column("banned_at", sa.DateTime(), nullable=True))
        if "ban_reason" not in cols:
            batch_op.add_column(sa.Column("ban_reason", sa.Text(), nullable=True))


def downgrade() -> None:
    cols = _existing_user_columns()
    with op.batch_alter_table("users") as batch_op:
        if context.is_offline_mode() or "ban_reason" in cols:
            batch_op.drop_column("ban_reason")
        if context.is_offline_mode() or "banned_at" in cols:
            batch_op.drop_column("banned_at")
