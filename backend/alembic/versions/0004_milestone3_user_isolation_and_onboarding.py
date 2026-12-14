"""Milestone 3: per-user & per-guest data isolation and onboarding

Revision ID: 0004_milestone3_user_isolation_and_onboarding
Revises: 0003_milestone2_community_and_modes
Create Date: 2026-12-14 00:00:00

"""
from typing import Callable, Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0004_milestone3_user_isolation_and_onboarding"
down_revision: Union[str, None] = "0003_milestone2_community_and_modes"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _table_exists_for_upgrade() -> Callable[[str], bool]:
    if context.is_offline_mode():
        return lambda _name: False
    insp = sa.inspect(op.get_bind())
    return insp.has_table


def _table_exists_for_downgrade() -> Callable[[str], bool]:
    if context.is_offline_mode():
        return lambda _name: True
    insp = sa.inspect(op.get_bind())
    return insp.has_table


def _column_exists_for_upgrade() -> Callable[[str, str], bool]:
    if context.is_offline_mode():
        return lambda _table, _col: False
    insp = sa.inspect(op.get_bind())
    cache: dict[str, set[str]] = {}

    def _has_col(table_name: str, col_name: str) -> bool:
        if table_name not in cache:
            if not insp.has_table(table_name):
                cache[table_name] = set()
            else:
                cache[table_name] = {c["name"] for c in insp.get_columns(table_name)}
        return col_name in cache[table_name]

    return _has_col


def _column_exists_for_downgrade() -> Callable[[str, str], bool]:
    if context.is_offline_mode():
        return lambda _table, _col: True
    insp = sa.inspect(op.get_bind())
    cache: dict[str, set[str]] = {}

    def _has_col(table_name: str, col_name: str) -> bool:
        if table_name not in cache:
            if not insp.has_table(table_name):
                cache[table_name] = set()
            else:
                cache[table_name] = {c["name"] for c in insp.get_columns(table_name)}
        return col_name in cache[table_name]

    return _has_col


def upgrade() -> None:
    has_table = _table_exists_for_upgrade()
    has_column = _column_exists_for_upgrade()

    # 1. Create user_lesson_progress
    if not has_table("user_lesson_progress"):
        op.create_table(
            "user_lesson_progress",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column(
                "user_id",
                sa.String(length=64),
                sa.ForeignKey("users.id", name="fk_ulp_user_id_users", ondelete="CASCADE"),
                nullable=True,
            ),
            sa.Column("client_session_id", sa.String(length=64), nullable=True),
            sa.Column(
                "lesson_id",
                sa.String(length=64),
                sa.ForeignKey("lessons.id", name="fk_ulp_lesson_id_lessons", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column("is_completed", sa.Boolean(), nullable=False, server_default=sa.false()),
            sa.Column("completed_at", sa.DateTime(), nullable=True),
            sa.Column("last_studied_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_user_lesson_progress_user_id", "user_lesson_progress", ["user_id"])
        op.create_index(
            "ix_user_lesson_progress_client_session_id",
            "user_lesson_progress",
            ["client_session_id"],
        )
        op.create_index("ix_user_lesson_progress_lesson_id", "user_lesson_progress", ["lesson_id"])
        op.create_index(
            "ix_ulp_user_lesson",
            "user_lesson_progress",
            ["user_id", "lesson_id"],
            unique=True,
            sqlite_where=sa.text("user_id IS NOT NULL"),
            postgresql_where=sa.text("user_id IS NOT NULL"),
        )
        op.create_index(
            "ix_ulp_session_lesson",
            "user_lesson_progress",
            ["client_session_id", "lesson_id"],
            unique=True,
            sqlite_where=sa.text("user_id IS NULL AND client_session_id IS NOT NULL"),
            postgresql_where=sa.text("user_id IS NULL AND client_session_id IS NOT NULL"),
        )

    # 2. Alter users: onboarding_completed
    if not has_column("users", "onboarding_completed"):
        with op.batch_alter_table("users") as batch_op:
            batch_op.add_column(
                sa.Column(
                    "onboarding_completed",
                    sa.Boolean(),
                    nullable=False,
                    server_default=sa.false(),
                )
            )

    # 3. Alter quiz_attempts: user_id, client_session_id
    need_qa_user = not has_column("quiz_attempts", "user_id")
    need_qa_cid = not has_column("quiz_attempts", "client_session_id")
    if need_qa_user or need_qa_cid:
        with op.batch_alter_table("quiz_attempts") as batch_op:
            if need_qa_user:
                batch_op.add_column(sa.Column("user_id", sa.String(length=64), nullable=True))
                batch_op.create_foreign_key(
                    "fk_quiz_attempts_user_id_users",
                    "users",
                    ["user_id"],
                    ["id"],
                    ondelete="CASCADE",
                )
                batch_op.create_index("ix_quiz_attempts_user_id", ["user_id"])
            if need_qa_cid:
                batch_op.add_column(
                    sa.Column("client_session_id", sa.String(length=64), nullable=True)
                )
                batch_op.create_index("ix_quiz_attempts_client_session_id", ["client_session_id"])

    # 4. Alter lesson_resources: user_id, client_session_id, is_system + backfill
    need_lr_user = not has_column("lesson_resources", "user_id")
    need_lr_cid = not has_column("lesson_resources", "client_session_id")
    need_lr_sys = not has_column("lesson_resources", "is_system")
    if need_lr_user or need_lr_cid or need_lr_sys:
        with op.batch_alter_table("lesson_resources") as batch_op:
            if need_lr_user:
                batch_op.add_column(sa.Column("user_id", sa.String(length=64), nullable=True))
                batch_op.create_foreign_key(
                    "fk_lesson_resources_user_id_users",
                    "users",
                    ["user_id"],
                    ["id"],
                    ondelete="CASCADE",
                )
                batch_op.create_index("ix_lesson_resources_user_id", ["user_id"])
            if need_lr_cid:
                batch_op.add_column(
                    sa.Column("client_session_id", sa.String(length=64), nullable=True)
                )
                batch_op.create_index("ix_lesson_resources_client_session_id", ["client_session_id"])
            if need_lr_sys:
                batch_op.add_column(
                    sa.Column(
                        "is_system",
                        sa.Boolean(),
                        nullable=False,
                        server_default=sa.false(),
                    )
                )
    op.execute(
        sa.text(
            "UPDATE lesson_resources SET is_system = TRUE WHERE user_id IS NULL AND client_session_id IS NULL"
        )
    )

    # 5. Alter saved_simulations: user_id, client_session_id, is_system + backfill
    need_ss_user = not has_column("saved_simulations", "user_id")
    need_ss_cid = not has_column("saved_simulations", "client_session_id")
    need_ss_sys = not has_column("saved_simulations", "is_system")
    if need_ss_user or need_ss_cid or need_ss_sys:
        with op.batch_alter_table("saved_simulations") as batch_op:
            if need_ss_user:
                batch_op.add_column(sa.Column("user_id", sa.String(length=64), nullable=True))
                batch_op.create_foreign_key(
                    "fk_saved_simulations_user_id_users",
                    "users",
                    ["user_id"],
                    ["id"],
                    ondelete="CASCADE",
                )
                batch_op.create_index("ix_saved_simulations_user_id", ["user_id"])
            if need_ss_cid:
                batch_op.add_column(
                    sa.Column("client_session_id", sa.String(length=64), nullable=True)
                )
                batch_op.create_index("ix_saved_simulations_client_session_id", ["client_session_id"])
            if need_ss_sys:
                batch_op.add_column(
                    sa.Column(
                        "is_system",
                        sa.Boolean(),
                        nullable=False,
                        server_default=sa.false(),
                    )
                )
    op.execute(
        sa.text(
            "UPDATE saved_simulations SET is_system = TRUE WHERE user_id IS NULL AND client_session_id IS NULL"
        )
    )


def downgrade() -> None:
    has_table = _table_exists_for_downgrade()
    has_column = _column_exists_for_downgrade()

    # 1. Drop user_lesson_progress and its partial unique indexes
    if has_table("user_lesson_progress"):
        op.drop_index("ix_ulp_session_lesson", table_name="user_lesson_progress")
        op.drop_index("ix_ulp_user_lesson", table_name="user_lesson_progress")
        op.drop_table("user_lesson_progress")

    # 2. Reverse saved_simulations alterations
    has_ss_user = has_column("saved_simulations", "user_id")
    has_ss_cid = has_column("saved_simulations", "client_session_id")
    has_ss_sys = has_column("saved_simulations", "is_system")
    if has_ss_user or has_ss_cid or has_ss_sys:
        with op.batch_alter_table("saved_simulations") as batch_op:
            if has_ss_user:
                batch_op.drop_constraint("fk_saved_simulations_user_id_users", type_="foreignkey")
                batch_op.drop_index("ix_saved_simulations_user_id")
            if has_ss_cid:
                batch_op.drop_index("ix_saved_simulations_client_session_id")
            if has_ss_sys:
                batch_op.drop_column("is_system")
            if has_ss_cid:
                batch_op.drop_column("client_session_id")
            if has_ss_user:
                batch_op.drop_column("user_id")

    # 3. Reverse lesson_resources alterations
    has_lr_user = has_column("lesson_resources", "user_id")
    has_lr_cid = has_column("lesson_resources", "client_session_id")
    has_lr_sys = has_column("lesson_resources", "is_system")
    if has_lr_user or has_lr_cid or has_lr_sys:
        with op.batch_alter_table("lesson_resources") as batch_op:
            if has_lr_user:
                batch_op.drop_constraint("fk_lesson_resources_user_id_users", type_="foreignkey")
                batch_op.drop_index("ix_lesson_resources_user_id")
            if has_lr_cid:
                batch_op.drop_index("ix_lesson_resources_client_session_id")
            if has_lr_sys:
                batch_op.drop_column("is_system")
            if has_lr_cid:
                batch_op.drop_column("client_session_id")
            if has_lr_user:
                batch_op.drop_column("user_id")

    # 4. Reverse quiz_attempts alterations
    has_qa_user = has_column("quiz_attempts", "user_id")
    has_qa_cid = has_column("quiz_attempts", "client_session_id")
    if has_qa_user or has_qa_cid:
        with op.batch_alter_table("quiz_attempts") as batch_op:
            if has_qa_user:
                batch_op.drop_constraint("fk_quiz_attempts_user_id_users", type_="foreignkey")
                batch_op.drop_index("ix_quiz_attempts_user_id")
            if has_qa_cid:
                batch_op.drop_index("ix_quiz_attempts_client_session_id")
            if has_qa_cid:
                batch_op.drop_column("client_session_id")
            if has_qa_user:
                batch_op.drop_column("user_id")

    # 5. Reverse users alterations
    if has_column("users", "onboarding_completed"):
        with op.batch_alter_table("users") as batch_op:
            batch_op.drop_column("onboarding_completed")
