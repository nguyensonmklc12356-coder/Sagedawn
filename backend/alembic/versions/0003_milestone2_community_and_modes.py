"""Milestone 2: exam modes, 3-format lesson quizzes, and community marketplace

Revision ID: 0003_milestone2_community_and_modes
Revises: 0002_auth_and_exams
Create Date: 2026-12-13 00:02:00

"""
from typing import Callable, Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "0003_milestone2_community_and_modes"
down_revision: Union[str, None] = "0002_auth_and_exams"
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

    # 1. Alter exam_attempts: add mode
    if not has_column("exam_attempts", "mode"):
        with op.batch_alter_table("exam_attempts") as batch_op:
            batch_op.add_column(
                sa.Column("mode", sa.String(length=24), nullable=False, server_default="timed_mock")
            )

    # 2. Alter quiz_questions: add question_type, correct_answer_json; make correct_index nullable
    need_qq_type = not has_column("quiz_questions", "question_type")
    need_qq_ans = not has_column("quiz_questions", "correct_answer_json")
    with op.batch_alter_table("quiz_questions") as batch_op:
        if need_qq_type:
            batch_op.add_column(
                sa.Column(
                    "question_type",
                    sa.String(length=32),
                    nullable=False,
                    server_default="multiple_choice",
                )
            )
        if need_qq_ans:
            batch_op.add_column(sa.Column("correct_answer_json", sa.JSON(), nullable=True))
        batch_op.alter_column(
            "correct_index",
            existing_type=sa.Integer(),
            nullable=True,
        )

    # 3. Alter quiz_attempts: score & total to Float
    with op.batch_alter_table("quiz_attempts") as batch_op:
        batch_op.alter_column(
            "score",
            existing_type=sa.Integer(),
            type_=sa.Float(),
            existing_nullable=False,
        )
        batch_op.alter_column(
            "total",
            existing_type=sa.Integer(),
            type_=sa.Float(),
            existing_nullable=False,
        )

    # 4. Alter exams: author_id, source_type, book_series, remixed_from_exam_id, source_file_url, source_file_name
    need_ex_author = not has_column("exams", "author_id")
    need_ex_source_type = not has_column("exams", "source_type")
    need_ex_book_series = not has_column("exams", "book_series")
    need_ex_remix = not has_column("exams", "remixed_from_exam_id")
    need_ex_file_url = not has_column("exams", "source_file_url")
    need_ex_file_name = not has_column("exams", "source_file_name")

    if any(
        [
            need_ex_author,
            need_ex_source_type,
            need_ex_book_series,
            need_ex_remix,
            need_ex_file_url,
            need_ex_file_name,
        ]
    ):
        with op.batch_alter_table("exams") as batch_op:
            if need_ex_author:
                batch_op.add_column(sa.Column("author_id", sa.String(length=64), nullable=True))
            if need_ex_source_type:
                batch_op.add_column(
                    sa.Column(
                        "source_type",
                        sa.String(length=24),
                        nullable=False,
                        server_default="official",
                    )
                )
            if need_ex_book_series:
                batch_op.add_column(
                    sa.Column(
                        "book_series",
                        sa.String(length=32),
                        nullable=False,
                        server_default="ALL",
                    )
                )
            if need_ex_remix:
                batch_op.add_column(
                    sa.Column("remixed_from_exam_id", sa.String(length=64), nullable=True)
                )
            if need_ex_file_url:
                batch_op.add_column(
                    sa.Column("source_file_url", sa.String(length=512), nullable=True)
                )
            if need_ex_file_name:
                batch_op.add_column(
                    sa.Column("source_file_name", sa.String(length=255), nullable=True)
                )
            if need_ex_author:
                batch_op.create_foreign_key(
                    "fk_exams_author_id_users",
                    "users",
                    ["author_id"],
                    ["id"],
                    ondelete="SET NULL",
                )
                batch_op.create_index("ix_exams_author_id", ["author_id"])
            if need_ex_remix:
                batch_op.create_foreign_key(
                    "fk_exams_remixed_from_exam_id_exams",
                    "exams",
                    ["remixed_from_exam_id"],
                    ["id"],
                    ondelete="SET NULL",
                )

    # 5. Create community_resources
    if not has_table("community_resources"):
        op.create_table(
            "community_resources",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("slug", sa.String(length=160), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("description", sa.Text(), nullable=False, server_default=""),
            sa.Column("resource_kind", sa.String(length=32), nullable=False),
            sa.Column(
                "subject_id",
                sa.String(length=32),
                sa.ForeignKey("subjects.id", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column("grade", sa.Integer(), nullable=False),
            sa.Column("book_series", sa.String(length=32), nullable=False, server_default="ALL"),
            sa.Column("chapter", sa.String(length=200), nullable=False, server_default=""),
            sa.Column("difficulty", sa.String(length=32), nullable=False, server_default="medium"),
            sa.Column("tags_json", sa.JSON(), nullable=False),
            sa.Column(
                "author_id",
                sa.String(length=64),
                sa.ForeignKey("users.id", ondelete="SET NULL"),
                nullable=True,
            ),
            sa.Column("author_name", sa.String(length=255), nullable=False, server_default=""),
            sa.Column("author_role", sa.String(length=32), nullable=False, server_default="teacher"),
            sa.Column(
                "linked_exam_id",
                sa.String(length=64),
                sa.ForeignKey("exams.id", ondelete="SET NULL"),
                nullable=True,
            ),
            sa.Column(
                "linked_simulation_id",
                sa.String(length=64),
                sa.ForeignKey("saved_simulations.id", ondelete="SET NULL"),
                nullable=True,
            ),
            sa.Column("content_markdown", sa.Text(), nullable=False, server_default=""),
            sa.Column("attachment_url", sa.String(length=512), nullable=True),
            sa.Column("attachment_name", sa.String(length=255), nullable=True),
            sa.Column("attachment_mime", sa.String(length=128), nullable=True),
            sa.Column(
                "remixed_from_id",
                sa.String(length=64),
                sa.ForeignKey("community_resources.id", ondelete="SET NULL"),
                nullable=True,
            ),
            sa.Column("avg_rating", sa.Float(), nullable=False, server_default="0.0"),
            sa.Column("rating_count", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("saves_count", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("remix_count", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("is_published", sa.Boolean(), nullable=False, server_default=sa.true()),
            sa.Column("created_at", sa.DateTime(), nullable=False),
            sa.Column("updated_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_community_resources_slug", "community_resources", ["slug"], unique=True)
        op.create_index("ix_community_resources_resource_kind", "community_resources", ["resource_kind"])
        op.create_index("ix_community_resources_subject_id", "community_resources", ["subject_id"])
        op.create_index("ix_community_resources_grade", "community_resources", ["grade"])
        op.create_index("ix_community_resources_book_series", "community_resources", ["book_series"])
        op.create_index("ix_community_resources_author_id", "community_resources", ["author_id"])
        op.create_index("ix_community_resources_linked_exam_id", "community_resources", ["linked_exam_id"])

    # 6. Create community_ratings
    if not has_table("community_ratings"):
        op.create_table(
            "community_ratings",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column(
                "resource_id",
                sa.String(length=64),
                sa.ForeignKey("community_resources.id", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column(
                "user_id",
                sa.String(length=64),
                sa.ForeignKey("users.id", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column("stars", sa.Integer(), nullable=False),
            sa.Column("review_text", sa.Text(), nullable=False, server_default=""),
            sa.Column("created_at", sa.DateTime(), nullable=False),
            sa.Column("updated_at", sa.DateTime(), nullable=False),
            sa.UniqueConstraint("resource_id", "user_id", name="uq_community_ratings_resource_user"),
        )
        op.create_index("ix_community_ratings_resource_id", "community_ratings", ["resource_id"])
        op.create_index("ix_community_ratings_user_id", "community_ratings", ["user_id"])

    # 7. Create community_comments
    if not has_table("community_comments"):
        op.create_table(
            "community_comments",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column(
                "resource_id",
                sa.String(length=64),
                sa.ForeignKey("community_resources.id", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column(
                "user_id",
                sa.String(length=64),
                sa.ForeignKey("users.id", ondelete="SET NULL"),
                nullable=True,
            ),
            sa.Column("author_name", sa.String(length=255), nullable=False),
            sa.Column("author_role", sa.String(length=32), nullable=False, server_default="student"),
            sa.Column("kind", sa.String(length=24), nullable=False, server_default="comment"),
            sa.Column("question_ref", sa.String(length=64), nullable=True),
            sa.Column("body_markdown", sa.Text(), nullable=False),
            sa.Column("status", sa.String(length=24), nullable=False, server_default="open"),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_community_comments_resource_id", "community_comments", ["resource_id"])
        op.create_index("ix_community_comments_user_id", "community_comments", ["user_id"])

    # 8. Create community_collections
    if not has_table("community_collections"):
        op.create_table(
            "community_collections",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column(
                "resource_id",
                sa.String(length=64),
                sa.ForeignKey("community_resources.id", ondelete="CASCADE"),
                nullable=False,
            ),
            sa.Column(
                "user_id",
                sa.String(length=64),
                sa.ForeignKey("users.id", ondelete="CASCADE"),
                nullable=True,
            ),
            sa.Column("client_session_id", sa.String(length=64), nullable=True),
            sa.Column("created_at", sa.DateTime(), nullable=False),
        )
        op.create_index("ix_community_collections_resource_id", "community_collections", ["resource_id"])
        op.create_index("ix_community_collections_user_id", "community_collections", ["user_id"])
        op.create_index(
            "ix_community_collections_client_session_id",
            "community_collections",
            ["client_session_id"],
        )
        op.create_index(
            "ix_ccol_res_user",
            "community_collections",
            ["resource_id", "user_id"],
            unique=True,
            sqlite_where=sa.text("user_id IS NOT NULL"),
            postgresql_where=sa.text("user_id IS NOT NULL"),
        )
        op.create_index(
            "ix_ccol_res_session",
            "community_collections",
            ["resource_id", "client_session_id"],
            unique=True,
            sqlite_where=sa.text("user_id IS NULL"),
            postgresql_where=sa.text("user_id IS NULL"),
        )


def downgrade() -> None:
    has_table = _table_exists_for_downgrade()
    has_column = _column_exists_for_downgrade()

    for table_name in (
        "community_collections",
        "community_comments",
        "community_ratings",
        "community_resources",
    ):
        if has_table(table_name):
            op.drop_table(table_name)

    # Reverse exams alterations
    has_ex_author = has_column("exams", "author_id")
    has_ex_source_type = has_column("exams", "source_type")
    has_ex_book_series = has_column("exams", "book_series")
    has_ex_remix = has_column("exams", "remixed_from_exam_id")
    has_ex_file_url = has_column("exams", "source_file_url")
    has_ex_file_name = has_column("exams", "source_file_name")

    if any(
        [
            has_ex_author,
            has_ex_source_type,
            has_ex_book_series,
            has_ex_remix,
            has_ex_file_url,
            has_ex_file_name,
        ]
    ):
        with op.batch_alter_table("exams") as batch_op:
            if has_ex_remix:
                batch_op.drop_constraint("fk_exams_remixed_from_exam_id_exams", type_="foreignkey")
            if has_ex_author:
                batch_op.drop_constraint("fk_exams_author_id_users", type_="foreignkey")
                batch_op.drop_index("ix_exams_author_id")
            if has_ex_file_name:
                batch_op.drop_column("source_file_name")
            if has_ex_file_url:
                batch_op.drop_column("source_file_url")
            if has_ex_remix:
                batch_op.drop_column("remixed_from_exam_id")
            if has_ex_book_series:
                batch_op.drop_column("book_series")
            if has_ex_source_type:
                batch_op.drop_column("source_type")
            if has_ex_author:
                batch_op.drop_column("author_id")

    # Reverse quiz_attempts alterations
    if has_table("quiz_attempts"):
        with op.batch_alter_table("quiz_attempts") as batch_op:
            batch_op.alter_column(
                "total",
                existing_type=sa.Float(),
                type_=sa.Integer(),
                existing_nullable=False,
            )
            batch_op.alter_column(
                "score",
                existing_type=sa.Float(),
                type_=sa.Integer(),
                existing_nullable=False,
            )

    # Reverse quiz_questions alterations safely
    if has_table("quiz_questions"):
        if has_column("quiz_questions", "question_type"):
            op.execute(sa.text("DELETE FROM quiz_questions WHERE question_type != 'multiple_choice'"))
        op.execute(sa.text("UPDATE quiz_questions SET correct_index = 0 WHERE correct_index IS NULL"))
        has_qq_type = has_column("quiz_questions", "question_type")
        has_qq_ans = has_column("quiz_questions", "correct_answer_json")
        with op.batch_alter_table("quiz_questions") as batch_op:
            batch_op.alter_column(
                "correct_index",
                existing_type=sa.Integer(),
                nullable=False,
            )
            if has_qq_ans:
                batch_op.drop_column("correct_answer_json")
            if has_qq_type:
                batch_op.drop_column("question_type")

    # Reverse exam_attempts alterations
    if has_column("exam_attempts", "mode"):
        with op.batch_alter_table("exam_attempts") as batch_op:
            batch_op.drop_column("mode")
