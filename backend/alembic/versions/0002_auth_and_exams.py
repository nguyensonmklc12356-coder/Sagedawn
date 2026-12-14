"""Add users, exams, exam_questions, and exam_attempts tables

Revision ID: 0002_auth_and_exams
Revises: 0001_baseline_core
Create Date: 2026-12-13 00:01:00

"""
from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0002_auth_and_exams"
down_revision: Union[str, None] = "0001_baseline_core"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _table_exists_for_upgrade() -> callable:
    if context.is_offline_mode():
        return lambda _name: False
    insp = sa.inspect(op.get_bind())
    return insp.has_table


def _table_exists_for_downgrade() -> callable:
    if context.is_offline_mode():
        return lambda _name: True
    insp = sa.inspect(op.get_bind())
    return insp.has_table


def upgrade() -> None:
    has_table = _table_exists_for_upgrade()

    if not has_table("users"):
        op.create_table(
            "users",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("email", sa.String(length=255), nullable=False),
            sa.Column("full_name", sa.String(length=255), nullable=False),
            sa.Column("avatar_url", sa.String(length=512), nullable=True),
            sa.Column("google_sub", sa.String(length=128), nullable=True),
            sa.Column("role", sa.String(length=32), nullable=False, server_default="student"),
            sa.Column("grade", sa.Integer(), nullable=True),
            sa.Column("school", sa.String(length=255), nullable=True),
            sa.Column("province", sa.String(length=128), nullable=True),
            sa.Column("auth_provider", sa.String(length=32), nullable=False, server_default="google"),
            sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
            sa.Column("created_at", sa.DateTime(), nullable=False),
            sa.Column("last_login_at", sa.DateTime(), nullable=False),
            sa.UniqueConstraint("google_sub", name="uq_users_google_sub"),
        )
        op.create_index("ix_users_email", "users", ["email"], unique=True)

    if not has_table("exams"):
        op.create_table(
            "exams",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("slug", sa.String(length=128), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("description", sa.Text(), nullable=False, server_default=""),
            sa.Column("subject_id", sa.String(length=32), sa.ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False),
            sa.Column("grade", sa.Integer(), nullable=False),
            sa.Column("exam_type", sa.String(length=32), nullable=False, server_default="thptqg"),
            sa.Column("duration_minutes", sa.Integer(), nullable=False, server_default="50"),
            sa.Column("total_points", sa.Float(), nullable=False, server_default="10.0"),
            sa.Column("is_published", sa.Boolean(), nullable=False, server_default=sa.true()),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_exams_slug", "exams", ["slug"], unique=True)
        op.create_index("ix_exams_subject_id", "exams", ["subject_id"])
        op.create_index("ix_exams_grade", "exams", ["grade"])

    if not has_table("exam_questions"):
        op.create_table(
            "exam_questions",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("exam_id", sa.String(length=64), sa.ForeignKey("exams.id", ondelete="CASCADE"), nullable=False),
            sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("question_type", sa.String(length=32), nullable=False),
            sa.Column("part_number", sa.Integer(), nullable=False, server_default="1"),
            sa.Column("chapter", sa.String(length=200), nullable=False),
            sa.Column("difficulty", sa.String(length=32), nullable=False, server_default="medium"),
            sa.Column("prompt_markdown", sa.Text(), nullable=False),
            sa.Column("options_json", sa.JSON(), nullable=True),
            sa.Column("correct_answer_json", sa.JSON(), nullable=False),
            sa.Column("points", sa.Float(), nullable=False),
            sa.Column("explanation_markdown", sa.Text(), nullable=False, server_default=""),
            sa.Column("lab_lesson_id", sa.String(length=64), nullable=True),
            sa.Column("lab_sim_type", sa.String(length=64), nullable=True),
            sa.Column("lab_preset_json", sa.JSON(), nullable=True),
        )
        op.create_index("ix_exam_questions_exam_id", "exam_questions", ["exam_id"])

    if not has_table("exam_attempts"):
        op.create_table(
            "exam_attempts",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("exam_id", sa.String(length=64), sa.ForeignKey("exams.id", ondelete="CASCADE"), nullable=False),
            sa.Column("user_id", sa.String(length=64), sa.ForeignKey("users.id", ondelete="SET NULL"), nullable=True),
            sa.Column("client_session_id", sa.String(length=64), nullable=True),
            sa.Column("status", sa.String(length=24), nullable=False, server_default="in_progress"),
            sa.Column("answers_json", sa.JSON(), nullable=False),
            sa.Column("flagged_ids_json", sa.JSON(), nullable=False),
            sa.Column("score", sa.Float(), nullable=True),
            sa.Column("max_score", sa.Float(), nullable=False, server_default="10.0"),
            sa.Column("correct_count", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("total_questions", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("chapter_stats_json", sa.JSON(), nullable=False),
            sa.Column("time_spent_seconds", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("started_at", sa.DateTime(), nullable=False),
            sa.Column("updated_at", sa.DateTime(), nullable=False),
            sa.Column("submitted_at", sa.DateTime(), nullable=True),
        )
        op.create_index("ix_exam_attempts_exam_id", "exam_attempts", ["exam_id"])
        op.create_index("ix_exam_attempts_user_id", "exam_attempts", ["user_id"])
        op.create_index("ix_exam_attempts_client_session_id", "exam_attempts", ["client_session_id"])


def downgrade() -> None:
    has_table = _table_exists_for_downgrade()

    for table_name in (
        "exam_attempts",
        "exam_questions",
        "exams",
        "users",
    ):
        if has_table(table_name):
            op.drop_table(table_name)
