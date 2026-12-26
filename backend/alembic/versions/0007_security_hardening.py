"""Security hardening: users.token_version, refresh_tokens, oauth_replay_tokens, audit_logs

Revision ID: 0007_security_hardening
Revises: 0006_admin_ban_fields
Create Date: 2026-12-26 03:45:00

"""
from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0007_security_hardening"
down_revision: Union[str, None] = "0006_admin_ban_fields"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(name: str) -> bool:
    if context.is_offline_mode():
        return False
    return sa.inspect(op.get_bind()).has_table(name)


def _existing_columns(table_name: str) -> set[str]:
    if context.is_offline_mode():
        return set()
    insp = sa.inspect(op.get_bind())
    if not insp.has_table(table_name):
        return set()
    return {col["name"] for col in insp.get_columns(table_name)}


def upgrade() -> None:
    user_cols = _existing_columns("users")
    if context.is_offline_mode() or "token_version" not in user_cols:
        with op.batch_alter_table("users") as batch_op:
            batch_op.add_column(
                sa.Column("token_version", sa.Integer(), nullable=False, server_default="0")
            )

    if not _has_table("refresh_tokens"):
        op.create_table(
            "refresh_tokens",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("token_hash", sa.String(length=64), nullable=False),
            sa.Column("family_id", sa.String(length=64), nullable=False),
            sa.Column(
                "user_id",
                sa.String(length=64),
                sa.ForeignKey("users.id", name="fk_refresh_tokens_user_id_users", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column("expires_at", sa.DateTime(), nullable=False),
            sa.Column("revoked_at", sa.DateTime(), nullable=True),
            sa.Column("replaced_by_id", sa.String(length=64), nullable=True),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_refresh_tokens_token_hash", "refresh_tokens", ["token_hash"], unique=True)
        op.create_index("ix_refresh_tokens_family_id", "refresh_tokens", ["family_id"], unique=False)
        op.create_index("ix_refresh_tokens_user_id", "refresh_tokens", ["user_id"], unique=False)

    if not _has_table("oauth_replay_tokens"):
        op.create_table(
            "oauth_replay_tokens",
            sa.Column("token_key", sa.String(length=128), primary_key=True),
            sa.Column("kind", sa.String(length=32), nullable=False),
            sa.Column("expires_at", sa.DateTime(), nullable=False),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_oauth_replay_tokens_expires_at", "oauth_replay_tokens", ["expires_at"], unique=False)

    if not _has_table("audit_logs"):
        op.create_table(
            "audit_logs",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("actor_user_id", sa.String(length=64), nullable=True),
            sa.Column("action", sa.String(length=64), nullable=False),
            sa.Column("target_type", sa.String(length=64), nullable=False),
            sa.Column("target_id", sa.String(length=128), nullable=True),
            sa.Column("summary", sa.Text(), nullable=False),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_audit_logs_actor_user_id", "audit_logs", ["actor_user_id"], unique=False)
        op.create_index("ix_audit_logs_created_at", "audit_logs", ["created_at"], unique=False)


def downgrade() -> None:
    if context.is_offline_mode() or _has_table("audit_logs"):
        op.drop_index("ix_audit_logs_created_at", table_name="audit_logs")
        op.drop_index("ix_audit_logs_actor_user_id", table_name="audit_logs")
        op.drop_table("audit_logs")

    if context.is_offline_mode() or _has_table("oauth_replay_tokens"):
        op.drop_index("ix_oauth_replay_tokens_expires_at", table_name="oauth_replay_tokens")
        op.drop_table("oauth_replay_tokens")

    if context.is_offline_mode() or _has_table("refresh_tokens"):
        op.drop_index("ix_refresh_tokens_user_id", table_name="refresh_tokens")
        op.drop_index("ix_refresh_tokens_family_id", table_name="refresh_tokens")
        op.drop_index("ix_refresh_tokens_token_hash", table_name="refresh_tokens")
        op.drop_table("refresh_tokens")

    user_cols = _existing_columns("users")
    if context.is_offline_mode() or "token_version" in user_cols:
        with op.batch_alter_table("users") as batch_op:
            batch_op.drop_column("token_version")
