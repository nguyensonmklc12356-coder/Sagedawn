"""Baseline core schema (7 legacy tables)

Revision ID: 0001_baseline_core
Revises:
Create Date: 2026-12-13 00:00:00

"""
from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0001_baseline_core"
down_revision: Union[str, None] = None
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

    if not has_table("subjects"):
        op.create_table(
            "subjects",
            sa.Column("id", sa.String(length=32), primary_key=True),
            sa.Column("name", sa.String(length=100), nullable=False),
            sa.Column("tagline", sa.String(length=255), nullable=False),
            sa.Column("color_hex", sa.String(length=16), nullable=False),
            sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        )

    if not has_table("lessons"):
        op.create_table(
            "lessons",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("subject_id", sa.String(length=32), sa.ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False),
            sa.Column("grade", sa.Integer(), nullable=False),
            sa.Column("book_series", sa.String(length=32), nullable=False, server_default="ALL"),
            sa.Column("chapter", sa.String(length=200), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("summary", sa.Text(), nullable=False, server_default=""),
            sa.Column("has_lab", sa.Boolean(), nullable=False, server_default=sa.false()),
            sa.Column("sim_type", sa.String(length=64), nullable=False, server_default="none"),
            sa.Column("sim_config", sa.JSON(), nullable=False),
            sa.Column("theory_markdown", sa.Text(), nullable=False, server_default=""),
            sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("is_completed", sa.Boolean(), nullable=False, server_default=sa.false()),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_lessons_subject_id", "lessons", ["subject_id"])
        op.create_index("ix_lessons_grade", "lessons", ["grade"])
        op.create_index("ix_lessons_book_series", "lessons", ["book_series"])

    if not has_table("sgk_exercises"):
        op.create_table(
            "sgk_exercises",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("lesson_id", sa.String(length=64), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
            sa.Column("source_label", sa.String(length=128), nullable=False),
            sa.Column("prompt_markdown", sa.Text(), nullable=False),
            sa.Column("hint_markdown", sa.Text(), nullable=False, server_default=""),
            sa.Column("solution_markdown", sa.Text(), nullable=False),
            sa.Column("lab_params", sa.JSON(), nullable=True),
            sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        )
        op.create_index("ix_sgk_exercises_lesson_id", "sgk_exercises", ["lesson_id"])

    if not has_table("quiz_questions"):
        op.create_table(
            "quiz_questions",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("lesson_id", sa.String(length=64), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
            sa.Column("prompt_markdown", sa.Text(), nullable=False),
            sa.Column("options", sa.JSON(), nullable=False),
            sa.Column("correct_index", sa.Integer(), nullable=False),
            sa.Column("explanation_markdown", sa.Text(), nullable=False, server_default=""),
            sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        )
        op.create_index("ix_quiz_questions_lesson_id", "quiz_questions", ["lesson_id"])

    if not has_table("quiz_attempts"):
        op.create_table(
            "quiz_attempts",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("lesson_id", sa.String(length=64), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
            sa.Column("score", sa.Integer(), nullable=False),
            sa.Column("total", sa.Integer(), nullable=False),
            sa.Column("answers_json", sa.JSON(), nullable=False),
            sa.Column("submitted_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_quiz_attempts_lesson_id", "quiz_attempts", ["lesson_id"])

    if not has_table("lesson_resources"):
        op.create_table(
            "lesson_resources",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("lesson_id", sa.String(length=64), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
            sa.Column("resource_type", sa.String(length=32), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("content", sa.Text(), nullable=False, server_default=""),
            sa.Column("file_url", sa.String(length=500), nullable=True),
            sa.Column("file_name", sa.String(length=255), nullable=True),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_lesson_resources_lesson_id", "lesson_resources", ["lesson_id"])

    if not has_table("saved_simulations"):
        op.create_table(
            "saved_simulations",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("lesson_id", sa.String(length=64), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=True),
            sa.Column("sim_type", sa.String(length=64), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("author_role", sa.String(length=32), nullable=False, server_default="student"),
            sa.Column("description", sa.Text(), nullable=False, server_default=""),
            sa.Column("params_json", sa.JSON(), nullable=False),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_saved_simulations_lesson_id", "saved_simulations", ["lesson_id"])
        op.create_index("ix_saved_simulations_sim_type", "saved_simulations", ["sim_type"])


def downgrade() -> None:
    has_table = _table_exists_for_downgrade()

    for table_name in (
        "saved_simulations",
        "lesson_resources",
        "quiz_attempts",
        "quiz_questions",
        "sgk_exercises",
        "lessons",
        "subjects",
    ):
        if has_table(table_name):
            op.drop_table(table_name)
