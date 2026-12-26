from datetime import datetime
from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    JSON,
    String,
    Text,
    UniqueConstraint,
    false as sa_false,
    text,
    true as sa_true,
)
from sqlalchemy.orm import relationship
from .database import Base


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(String(32), primary_key=True)  # math | physics | chemistry
    name = Column(String(100), nullable=False)
    tagline = Column(String(255), nullable=False)
    color_hex = Column(String(16), nullable=False)
    sort_order = Column(Integer, default=0, nullable=False)

    lessons = relationship("Lesson", back_populates="subject", cascade="all, delete-orphan")
    exams = relationship("Exam", back_populates="subject", cascade="all, delete-orphan")


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(String(64), primary_key=True)
    subject_id = Column(String(32), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False, index=True)
    grade = Column(Integer, nullable=False, index=True)  # 10, 11, 12
    book_series = Column(String(32), nullable=False, default="ALL", index=True)  # KNTT | CTST | CD | ALL
    chapter = Column(String(200), nullable=False)
    title = Column(String(255), nullable=False)
    summary = Column(Text, nullable=False, default="")
    has_lab = Column(Boolean, default=False, nullable=False)
    sim_type = Column(String(64), nullable=False, default="none")
    sim_config = Column(JSON, nullable=False, default=dict)
    theory_markdown = Column(Text, nullable=False, default="")
    sort_order = Column(Integer, default=0, nullable=False)
    is_completed = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    subject = relationship("Subject", back_populates="lessons")
    exercises = relationship("SgkExercise", back_populates="lesson", cascade="all, delete-orphan", order_by="SgkExercise.sort_order")
    quiz_questions = relationship("QuizQuestion", back_populates="lesson", cascade="all, delete-orphan", order_by="QuizQuestion.sort_order")
    resources = relationship("LessonResource", back_populates="lesson", cascade="all, delete-orphan", order_by="LessonResource.created_at.desc()")
    quiz_attempts = relationship("QuizAttempt", back_populates="lesson", cascade="all, delete-orphan", order_by="QuizAttempt.submitted_at.desc()")
    saved_simulations = relationship("SavedSimulation", back_populates="lesson", cascade="all, delete-orphan", order_by="SavedSimulation.created_at.desc()")
    user_progress = relationship("UserLessonProgress", back_populates="lesson", cascade="all, delete-orphan")


class SgkExercise(Base):
    __tablename__ = "sgk_exercises"

    id = Column(String(64), primary_key=True)
    lesson_id = Column(String(64), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    source_label = Column(String(128), nullable=False)
    prompt_markdown = Column(Text, nullable=False)
    hint_markdown = Column(Text, nullable=False, default="")
    solution_markdown = Column(Text, nullable=False)
    lab_params = Column(JSON, nullable=True)  # Optional payload loaded directly into the Lab
    sort_order = Column(Integer, default=0, nullable=False)

    lesson = relationship("Lesson", back_populates="exercises")


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"

    id = Column(String(64), primary_key=True)
    lesson_id = Column(String(64), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    question_type = Column(String(32), nullable=False, default="multiple_choice", server_default="multiple_choice")
    prompt_markdown = Column(Text, nullable=False)
    options = Column(JSON, nullable=False)  # List[str] for MC/TF or Dict for short_answer
    correct_index = Column(Integer, nullable=True, default=0)
    correct_answer_json = Column(JSON, nullable=True)
    explanation_markdown = Column(Text, nullable=False, default="")
    sort_order = Column(Integer, default=0, nullable=False)

    lesson = relationship("Lesson", back_populates="quiz_questions")


class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"

    id = Column(String(64), primary_key=True)
    lesson_id = Column(String(64), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(
        String(64),
        ForeignKey("users.id", name="fk_quiz_attempts_user_id_users", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )
    client_session_id = Column(String(64), nullable=True, index=True)
    score = Column(Float, nullable=False)
    total = Column(Float, nullable=False)
    answers_json = Column(JSON, nullable=False)
    submitted_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    lesson = relationship("Lesson", back_populates="quiz_attempts")


class LessonResource(Base):
    __tablename__ = "lesson_resources"

    id = Column(String(64), primary_key=True)
    lesson_id = Column(String(64), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(
        String(64),
        ForeignKey("users.id", name="fk_lesson_resources_user_id_users", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )
    client_session_id = Column(String(64), nullable=True, index=True)
    is_system = Column(Boolean, nullable=False, default=False, server_default=sa_false())
    resource_type = Column(String(32), nullable=False)  # link | note | file
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False, default="")
    file_url = Column(String(500), nullable=True)
    file_name = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    lesson = relationship("Lesson", back_populates="resources")


class SavedSimulation(Base):
    __tablename__ = "saved_simulations"

    id = Column(String(64), primary_key=True)
    lesson_id = Column(String(64), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=True, index=True)
    user_id = Column(
        String(64),
        ForeignKey("users.id", name="fk_saved_simulations_user_id_users", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )
    client_session_id = Column(String(64), nullable=True, index=True)
    is_system = Column(Boolean, nullable=False, default=False, server_default=sa_false())
    sim_type = Column(String(64), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    author_role = Column(String(32), nullable=False, default="student")  # teacher | student
    description = Column(Text, nullable=False, default="")
    params_json = Column(JSON, nullable=False, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    lesson = relationship("Lesson", back_populates="saved_simulations")


class UserLessonProgress(Base):
    __tablename__ = "user_lesson_progress"
    __table_args__ = (
        Index(
            "ix_ulp_user_lesson",
            "user_id",
            "lesson_id",
            unique=True,
            sqlite_where=text("user_id IS NOT NULL"),
            postgresql_where=text("user_id IS NOT NULL"),
        ),
        Index(
            "ix_ulp_session_lesson",
            "client_session_id",
            "lesson_id",
            unique=True,
            sqlite_where=text("user_id IS NULL AND client_session_id IS NOT NULL"),
            postgresql_where=text("user_id IS NULL AND client_session_id IS NOT NULL"),
        ),
    )

    id = Column(String(64), primary_key=True)
    user_id = Column(
        String(64),
        ForeignKey("users.id", name="fk_ulp_user_id_users", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )
    client_session_id = Column(String(64), nullable=True, index=True)
    lesson_id = Column(
        String(64),
        ForeignKey("lessons.id", name="fk_ulp_lesson_id_lessons", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    is_completed = Column(Boolean, nullable=False, default=False, server_default=sa_false())
    completed_at = Column(DateTime, nullable=True)
    last_studied_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    lesson = relationship("Lesson", back_populates="user_progress")
    user = relationship("User")


class User(Base):
    __tablename__ = "users"

    id = Column(String(64), primary_key=True)  # usr-<hex12>
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    avatar_url = Column(String(512), nullable=True)
    banner_url = Column(String(512), nullable=True)
    bio = Column(Text, nullable=True)
    google_sub = Column(String(128), unique=True, nullable=True)
    role = Column(String(32), nullable=False, default="student")  # student | teacher | admin
    grade = Column(Integer, nullable=True)  # 10 | 11 | 12
    school = Column(String(255), nullable=True)
    province = Column(String(128), nullable=True)
    auth_provider = Column(String(32), nullable=False, default="google")  # google | dev
    is_active = Column(Boolean, nullable=False, default=True)
    banned_at = Column(DateTime, nullable=True)
    ban_reason = Column(Text, nullable=True)
    onboarding_completed = Column(Boolean, nullable=False, default=False, server_default=sa_false())
    token_version = Column(Integer, nullable=False, default=0, server_default="0")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    last_login_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    exam_attempts = relationship("ExamAttempt", back_populates="user")


class Exam(Base):
    __tablename__ = "exams"

    id = Column(String(64), primary_key=True)
    slug = Column(String(128), unique=True, index=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False, default="")
    subject_id = Column(String(32), ForeignKey("subjects.id", ondelete="CASCADE"), index=True, nullable=False)
    grade = Column(Integer, index=True, nullable=False)  # 10 | 11 | 12
    exam_type = Column(String(32), nullable=False, default="thptqg")  # 15m | midterm | final | thptqg
    duration_minutes = Column(Integer, nullable=False, default=50)
    total_points = Column(Float, nullable=False, default=10.0)
    is_published = Column(Boolean, nullable=False, default=True)
    author_id = Column(
        String(64),
        ForeignKey("users.id", name="fk_exams_author_id_users", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    source_type = Column(String(24), nullable=False, default="official", server_default="official")
    book_series = Column(String(32), nullable=False, default="ALL", server_default="ALL")
    remixed_from_exam_id = Column(
        String(64),
        ForeignKey("exams.id", name="fk_exams_remixed_from_exam_id_exams", ondelete="SET NULL"),
        nullable=True,
    )
    source_file_url = Column(String(512), nullable=True)
    source_file_name = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    subject = relationship("Subject", back_populates="exams")
    author = relationship("User", foreign_keys=[author_id])
    remixed_from_exam = relationship("Exam", remote_side=[id], foreign_keys=[remixed_from_exam_id])
    questions = relationship(
        "ExamQuestion",
        back_populates="exam",
        cascade="all, delete-orphan",
        order_by="ExamQuestion.sort_order",
    )
    attempts = relationship("ExamAttempt", back_populates="exam", cascade="all, delete-orphan")


class ExamQuestion(Base):
    __tablename__ = "exam_questions"

    id = Column(String(64), primary_key=True)
    exam_id = Column(String(64), ForeignKey("exams.id", ondelete="CASCADE"), index=True, nullable=False)
    sort_order = Column(Integer, nullable=False, default=0)
    question_type = Column(String(32), nullable=False)  # multiple_choice | true_false | short_answer
    part_number = Column(Integer, nullable=False, default=1)  # 1 | 2 | 3
    chapter = Column(String(200), nullable=False)
    difficulty = Column(String(32), nullable=False, default="medium")  # easy | medium | hard
    prompt_markdown = Column(Text, nullable=False)
    options_json = Column(JSON, nullable=True)
    correct_answer_json = Column(JSON, nullable=False)
    points = Column(Float, nullable=False)
    explanation_markdown = Column(Text, nullable=False, default="")
    lab_lesson_id = Column(String(64), nullable=True)
    lab_sim_type = Column(String(64), nullable=True)
    lab_preset_json = Column(JSON, nullable=True)

    exam = relationship("Exam", back_populates="questions")


class ExamAttempt(Base):
    __tablename__ = "exam_attempts"

    id = Column(String(64), primary_key=True)  # eatt-<hex12>
    exam_id = Column(String(64), ForeignKey("exams.id", ondelete="CASCADE"), index=True, nullable=False)
    user_id = Column(String(64), ForeignKey("users.id", ondelete="SET NULL"), index=True, nullable=True)
    client_session_id = Column(String(64), index=True, nullable=True)
    mode = Column(String(24), nullable=False, default="timed_mock", server_default="timed_mock")  # timed_mock | instant_practice
    status = Column(String(24), nullable=False, default="in_progress")  # in_progress | submitted
    answers_json = Column(JSON, nullable=False, default=dict)
    flagged_ids_json = Column(JSON, nullable=False, default=list)
    score = Column(Float, nullable=True)
    max_score = Column(Float, nullable=False, default=10.0)
    correct_count = Column(Integer, nullable=False, default=0)
    total_questions = Column(Integer, nullable=False, default=0)
    chapter_stats_json = Column(JSON, nullable=False, default=list)
    time_spent_seconds = Column(Integer, nullable=False, default=0)
    started_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    submitted_at = Column(DateTime, nullable=True)

    exam = relationship("Exam", back_populates="attempts")
    user = relationship("User", back_populates="exam_attempts")


class CommunityResource(Base):
    __tablename__ = "community_resources"

    id = Column(String(64), primary_key=True)
    slug = Column(String(160), unique=True, index=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False, default="")
    resource_kind = Column(String(32), nullable=False, index=True)  # exam | question_set | document | lab_preset
    subject_id = Column(String(32), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False, index=True)
    grade = Column(Integer, nullable=False, index=True)
    book_series = Column(String(32), nullable=False, default="ALL", server_default="ALL", index=True)
    chapter = Column(String(200), nullable=False, default="")
    difficulty = Column(String(32), nullable=False, default="medium", server_default="medium")
    tags_json = Column(JSON, nullable=False, default=list)
    author_id = Column(String(64), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    author_name = Column(String(255), nullable=False, default="")
    author_role = Column(String(32), nullable=False, default="teacher", server_default="teacher")
    linked_exam_id = Column(String(64), ForeignKey("exams.id", ondelete="SET NULL"), nullable=True, index=True)
    linked_simulation_id = Column(String(64), ForeignKey("saved_simulations.id", ondelete="SET NULL"), nullable=True)
    content_markdown = Column(Text, nullable=False, default="")
    attachment_url = Column(String(512), nullable=True)
    attachment_name = Column(String(255), nullable=True)
    attachment_mime = Column(String(128), nullable=True)
    remixed_from_id = Column(String(64), ForeignKey("community_resources.id", ondelete="SET NULL"), nullable=True)
    avg_rating = Column(Float, nullable=False, default=0.0, server_default="0.0")
    rating_count = Column(Integer, nullable=False, default=0, server_default="0")
    saves_count = Column(Integer, nullable=False, default=0, server_default="0")
    remix_count = Column(Integer, nullable=False, default=0, server_default="0")
    is_published = Column(Boolean, nullable=False, default=True, server_default=sa_true())
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    subject = relationship("Subject")
    author = relationship("User", foreign_keys=[author_id])
    linked_exam = relationship("Exam", foreign_keys=[linked_exam_id])
    linked_simulation = relationship("SavedSimulation", foreign_keys=[linked_simulation_id])
    remixed_from = relationship("CommunityResource", remote_side=[id], foreign_keys=[remixed_from_id])
    ratings = relationship("CommunityRating", back_populates="resource", cascade="all, delete-orphan")
    comments = relationship(
        "CommunityComment",
        back_populates="resource",
        cascade="all, delete-orphan",
        order_by="CommunityComment.created_at.desc()",
    )
    collections = relationship("CommunityCollection", back_populates="resource", cascade="all, delete-orphan")


class CommunityRating(Base):
    __tablename__ = "community_ratings"
    __table_args__ = (
        UniqueConstraint("resource_id", "user_id", name="uq_community_ratings_resource_user"),
    )

    id = Column(String(64), primary_key=True)
    resource_id = Column(String(64), ForeignKey("community_resources.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    stars = Column(Integer, nullable=False)
    review_text = Column(Text, nullable=False, default="")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    resource = relationship("CommunityResource", back_populates="ratings")
    user = relationship("User")


class CommunityComment(Base):
    __tablename__ = "community_comments"

    id = Column(String(64), primary_key=True)
    resource_id = Column(String(64), ForeignKey("community_resources.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(String(64), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    author_name = Column(String(255), nullable=False)
    author_role = Column(String(32), nullable=False, default="student")
    kind = Column(String(24), nullable=False, default="comment")  # comment | issue_report
    question_ref = Column(String(64), nullable=True)
    body_markdown = Column(Text, nullable=False)
    status = Column(String(24), nullable=False, default="open")  # open | resolved
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    resource = relationship("CommunityResource", back_populates="comments")
    user = relationship("User")


class CommunityCollection(Base):
    __tablename__ = "community_collections"
    __table_args__ = (
        Index(
            "ix_ccol_res_user",
            "resource_id",
            "user_id",
            unique=True,
            sqlite_where=text("user_id IS NOT NULL"),
            postgresql_where=text("user_id IS NOT NULL"),
        ),
        Index(
            "ix_ccol_res_session",
            "resource_id",
            "client_session_id",
            unique=True,
            sqlite_where=text("user_id IS NULL"),
            postgresql_where=text("user_id IS NULL"),
        ),
    )

    id = Column(String(64), primary_key=True)
    resource_id = Column(String(64), ForeignKey("community_resources.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    client_session_id = Column(String(64), nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    resource = relationship("CommunityResource", back_populates="collections")
    user = relationship("User")


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id = Column(String(64), primary_key=True)
    token_hash = Column(String(64), unique=True, index=True, nullable=False)
    family_id = Column(String(64), index=True, nullable=False)
    user_id = Column(
        String(64),
        ForeignKey("users.id", name="fk_refresh_tokens_user_id_users", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    expires_at = Column(DateTime, nullable=False)
    revoked_at = Column(DateTime, nullable=True)
    replaced_by_id = Column(String(64), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User")


class OAuthReplayToken(Base):
    __tablename__ = "oauth_replay_tokens"

    token_key = Column(String(128), primary_key=True)
    kind = Column(String(32), nullable=False)  # state_nonce | exchange_jti
    expires_at = Column(DateTime, index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(String(64), primary_key=True)
    actor_user_id = Column(String(64), index=True, nullable=True)
    action = Column(String(64), nullable=False)
    target_type = Column(String(64), nullable=False)
    target_id = Column(String(128), nullable=True)
    summary = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True, nullable=False)

