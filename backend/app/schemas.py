import math
from datetime import datetime
from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field, field_validator


class SubjectSummary(BaseModel):
    id: str
    name: str
    tagline: str
    color_hex: str
    total_lessons: int
    lab_lessons: int
    completed_lessons: int
    progress_percent: int


class LessonListItem(BaseModel):
    id: str
    subject_id: str
    grade: int
    book_series: str
    chapter: str
    title: str
    summary: str
    has_lab: bool
    sim_type: str
    is_completed: bool
    resource_count: int
    best_score: Optional[float] = None
    quiz_count: int = 0


class SgkExerciseOut(BaseModel):
    id: str
    source_label: str
    prompt_markdown: str
    hint_markdown: str
    solution_markdown: str
    lab_params: Optional[Dict[str, Any]] = None


class QuizQuestionOut(BaseModel):
    id: str
    question_type: Literal["multiple_choice", "true_false", "short_answer"] = "multiple_choice"
    prompt_markdown: str
    options: Any  # List[str] for MC/TF, Optional[Dict[str, Any]] for SA
    correct_index: Optional[int] = None
    correct_answer: Optional[Dict[str, Any]] = None
    explanation_markdown: str


class LessonResourceOut(BaseModel):
    id: str
    lesson_id: str
    resource_type: str
    title: str
    content: str
    file_url: Optional[str] = None
    file_name: Optional[str] = None
    is_system: bool = False
    created_at: datetime


class QuizAttemptOut(BaseModel):
    id: str
    score: float
    total: float
    submitted_at: datetime


class SavedSimulationOut(BaseModel):
    id: str
    lesson_id: Optional[str] = None
    sim_type: str
    title: str
    author_role: str
    description: str
    params_json: Dict[str, Any]
    is_system: bool = False
    created_at: datetime


class LessonProgressIn(BaseModel):
    is_completed: bool = False


class LessonProgressOut(BaseModel):
    lesson_id: str
    is_completed: bool
    last_studied_at: datetime
    completed_at: Optional[datetime] = None


class SavedSimulationCreateIn(BaseModel):
    lesson_id: Optional[str] = None
    sim_type: str = Field(..., min_length=2, max_length=64)
    title: str = Field(..., min_length=2, max_length=255)
    author_role: Literal["teacher", "student"] = "student"
    description: str = Field(default="", max_length=2000)
    params_json: Dict[str, Any] = Field(default_factory=dict)


class LessonDetailOut(BaseModel):
    id: str
    subject_id: str
    grade: int
    book_series: str
    chapter: str
    title: str
    summary: str
    has_lab: bool
    sim_type: str
    sim_config: Dict[str, Any]
    theory_markdown: str
    is_completed: bool
    exercises: List[SgkExerciseOut]
    quiz_questions: List[QuizQuestionOut]
    resources: List[LessonResourceOut]
    quiz_attempts: List[QuizAttemptOut]
    saved_simulations: List[SavedSimulationOut] = Field(default_factory=list)


class LessonCreateIn(BaseModel):
    subject_id: Literal["math", "physics", "chemistry"]
    grade: int = Field(..., ge=10, le=12)
    book_series: Literal["KNTT", "CTST", "CD", "ALL"] = "ALL"
    chapter: str = Field(..., min_length=2, max_length=200)
    title: str = Field(..., min_length=3, max_length=255)
    summary: str = Field(default="", max_length=2000)
    sim_type: str = Field(default="none", max_length=64)
    theory_markdown: str = Field(default="", max_length=200_000)


class QuizSubmitIn(BaseModel):
    answers: Dict[str, Any]  # question_id -> legacy int OR {"choice": int} | {"tf": [...]} | {"text": "..."}


class QuizBreakdownItem(BaseModel):
    question_id: str
    selected_index: Optional[int] = None
    correct_index: Optional[int] = None
    is_correct: bool
    explanation_markdown: str
    question_type: Literal["multiple_choice", "true_false", "short_answer"] = "multiple_choice"
    student_answer: Optional[Any] = None
    correct_answer: Optional[Dict[str, Any]] = None
    earned_points: float = 0.0
    max_points: float = 1.0


class QuizSubmitOut(BaseModel):
    attempt_id: str
    score: float
    total: float
    percentage: int
    is_completed: bool
    breakdown: List[QuizBreakdownItem]


# --- 3D Geometry Parser & SymPy Solver Schemas ---
class GeometryParseIn(BaseModel):
    problem_text: str = Field(..., min_length=5, max_length=3000)


class GeometryVertexOut(BaseModel):
    label: str
    coords: List[float]  # [x, y, z] in Three.js world (y is up)
    symbolic: List[str]  # ["0", "a*sqrt(2)", "0"]
    kind: str  # "base" | "apex" | "top" | "derived" | "section"


class GeometryEdgeOut(BaseModel):
    from_label: str = Field(..., alias="from")
    to_label: str = Field(..., alias="to")
    style_hint: str = "solid"  # "solid" | "section" | "altitude" | "aux"

    model_config = {"populate_by_name": True}


class GeometrySectionOut(BaseModel):
    label: str
    vertices: List[str]
    shape_name: str
    color: str = "#F59E0B"


class GeometryRightAngleOut(BaseModel):
    vertex: str
    leg1: str
    leg2: str


class GeometryMetricOut(BaseModel):
    label: str
    symbolic: str
    numeric: float


class GeometryParseOut(BaseModel):
    parser_source: Literal["gemini", "regex_sympy"]
    solid_title: str
    analysis_summary: str
    vertices: List[GeometryVertexOut]
    edges: List[GeometryEdgeOut]
    faces: List[List[str]]
    section: Optional[GeometrySectionOut] = None
    right_angles: List[GeometryRightAngleOut] = Field(default_factory=list)
    metrics: List[GeometryMetricOut] = Field(default_factory=list)
    steps_latex: List[str] = Field(default_factory=list)


class SearchHitItem(BaseModel):
    id: str
    subject_id: str
    grade: int
    book_series: str
    chapter: str
    title: str
    summary: str
    has_lab: bool
    sim_type: str
    is_completed: bool
    quiz_count: int = 0
    match_source: Literal["title", "chapter", "simulation", "summary", "theory"]
    snippet: str = ""
    score: int = 0


class GlobalSearchResponse(BaseModel):
    query: str
    total: int
    results: List[SearchHitItem]


# --- Authentication & User Profile Schemas ---
class UserOut(BaseModel):
    id: str
    email: str
    full_name: str
    avatar_url: Optional[str] = None
    banner_url: Optional[str] = None
    bio: Optional[str] = None
    role: Literal["student", "teacher", "admin"]
    grade: Optional[int] = None
    school: Optional[str] = None
    province: Optional[str] = None
    auth_provider: Literal["google", "dev"]
    is_active: bool = True
    banned_at: Optional[datetime] = None
    ban_reason: Optional[str] = None
    onboarding_completed: bool = False
    created_at: datetime


class AuthTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserOut
    csrf_token: Optional[str] = None


class LogoutIn(BaseModel):
    all_devices: bool = False


class AuthConfigOut(BaseModel):
    google_enabled: bool
    dev_login_enabled: bool
    google_login_url: Optional[str] = None


class OAuthExchangeIn(BaseModel):
    code: str = Field(..., min_length=10)


class GoogleTokenIn(BaseModel):
    id_token: str = Field(..., min_length=10)


class DevLoginIn(BaseModel):
    email: str = Field(default="student@sagedawn.local", min_length=5, max_length=255)
    full_name: str = Field(default="Học sinh Sagedawn", min_length=1, max_length=255)
    role: Literal["student", "teacher"] = "student"
    grade: Optional[Literal[10, 11, 12]] = None


class RefreshTokenIn(BaseModel):
    refresh_token: Optional[str] = None


class UserProfilePatchIn(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    grade: Optional[Literal[10, 11, 12]] = None
    school: Optional[str] = Field(default=None, max_length=255)
    province: Optional[str] = Field(default=None, max_length=128)
    role: Optional[Literal["student", "teacher"]] = None
    avatar_url: Optional[str] = Field(default=None, max_length=512)
    banner_url: Optional[str] = Field(default=None, max_length=512)
    bio: Optional[str] = Field(default=None, max_length=600)
    onboarding_completed: Optional[bool] = None


class ClaimGuestDataIn(BaseModel):
    client_session_id: Optional[str] = None


class ClaimGuestDataOut(BaseModel):
    claimed_lesson_progress: int = 0
    claimed_quiz_attempts: int = 0
    claimed_lesson_resources: int = 0
    claimed_saved_simulations: int = 0
    claimed_exam_attempts: int = 0
    claimed_collections: int = 0
    total_claimed: int = 0


# --- GDPT 2018 Exam Engine Schemas ---
class ExamPartCounts(BaseModel):
    multiple_choice: int
    true_false: int
    short_answer: int


class ExamSummaryOut(BaseModel):
    id: str
    slug: str
    title: str
    description: str
    subject_id: str
    grade: int
    exam_type: str
    duration_minutes: int
    total_points: float
    question_count: int
    part_counts: ExamPartCounts
    attempt_count: int
    best_score: Optional[float] = None


class ExamQuestionPublicOut(BaseModel):
    id: str
    sort_order: int
    question_type: str
    part_number: int
    chapter: str
    difficulty: str
    prompt_markdown: str
    options: Optional[Any] = None
    points: float
    lab_lesson_id: Optional[str] = None
    lab_sim_type: Optional[str] = None


class ExamDetailOut(ExamSummaryOut):
    questions: List[ExamQuestionPublicOut]


class ExamAttemptStartIn(BaseModel):
    force_new: bool = False
    mode: Literal["timed_mock", "instant_practice"] = "timed_mock"


class ExamAttemptStartOut(BaseModel):
    attempt_id: str
    exam_id: str
    mode: Literal["timed_mock", "instant_practice"] = "timed_mock"
    status: Literal["in_progress"] = "in_progress"
    started_at: datetime
    updated_at: datetime
    time_spent_seconds: int
    remaining_seconds: int
    answers: Dict[str, Any]
    flagged_ids: List[str]
    exam: ExamDetailOut


class ExamDraftSaveIn(BaseModel):
    answers: Dict[str, Any] = Field(default_factory=dict)
    flagged_ids: List[str] = Field(default_factory=list, max_length=200)
    time_spent_seconds: int = Field(default=0, ge=0, le=86400)


class ExamDraftSaveOut(BaseModel):
    attempt_id: str
    updated_at: datetime
    saved_count: int


class ExamChapterStat(BaseModel):
    chapter: str
    earned: float
    possible: float
    percent: float
    correct: int
    total: int


class ExamBreakdownItem(BaseModel):
    question_id: str
    sort_order: int
    question_type: str
    part_number: int
    chapter: str
    prompt_markdown: str
    options: Optional[Any] = None
    student_answer: Optional[Dict[str, Any]] = None
    correct_answer: Dict[str, Any]
    earned_points: float
    max_points: float
    is_correct: bool
    explanation_markdown: str
    lab_lesson_id: Optional[str] = None
    lab_sim_type: Optional[str] = None
    lab_preset_json: Optional[Dict[str, Any]] = None


class ExamSubmitIn(BaseModel):
    answers: Optional[Dict[str, Any]] = None
    flagged_ids: Optional[List[str]] = Field(default=None, max_length=200)
    time_spent_seconds: Optional[int] = Field(default=None, ge=0, le=86400)


class ExamSubmitOut(BaseModel):
    attempt_id: str
    exam_id: str
    exam_title: str
    subject_id: str
    grade: int
    mode: Literal["timed_mock", "instant_practice"] = "timed_mock"
    status: Literal["submitted"] = "submitted"
    score: float
    max_score: float
    percentage: int
    correct_count: int
    total_questions: int
    time_spent_seconds: int
    started_at: datetime
    submitted_at: datetime
    chapter_stats: List[ExamChapterStat]
    breakdown: List[ExamBreakdownItem]


class ExamAttemptSummaryOut(BaseModel):
    attempt_id: str
    exam_id: str
    exam_slug: str
    exam_title: str
    subject_id: str
    grade: int
    mode: Literal["timed_mock", "instant_practice"] = "timed_mock"
    status: str
    score: Optional[float] = None
    max_score: float
    correct_count: int
    total_questions: int
    time_spent_seconds: int
    started_at: datetime
    submitted_at: Optional[datetime] = None


class ExamCheckQuestionIn(BaseModel):
    question_id: str = Field(..., min_length=1, max_length=64)
    answer: Dict[str, Any] = Field(default_factory=dict)


class ExamCheckQuestionOut(BaseModel):
    question_id: str
    earned_points: float
    max_points: float
    is_correct: bool
    correct_answer: Dict[str, Any]
    explanation_markdown: str
    lab_lesson_id: Optional[str] = None
    lab_sim_type: Optional[str] = None
    lab_preset_json: Optional[Dict[str, Any]] = None


class ExamAnalyticsSubjectStat(BaseModel):
    subject_id: str
    attempts: int
    average_score: float
    best_score: float


class ExamAnalyticsChapterStat(BaseModel):
    subject_id: str
    chapter: str
    earned: float
    possible: float
    percent: float
    attempts: int


class ExamAnalyticsSummaryOut(BaseModel):
    total_attempts: int
    average_score: float
    best_score: float
    by_subject: List[ExamAnalyticsSubjectStat]
    chapter_mastery: List[ExamAnalyticsChapterStat]


class ExamAttemptClaimIn(BaseModel):
    client_session_id: Optional[str] = None


class ExamAttemptClaimOut(BaseModel):
    claimed_count: int


# --- Storage, AI Exam Extractor & Community Marketplace Schemas ---
class StoredFileOut(BaseModel):
    file_url: str
    file_name: str
    mime_type: str
    size_bytes: int
    storage_provider: str


class CommunityQuestionDraft(BaseModel):
    temp_id: str = Field(..., max_length=64)
    sort_order: int = Field(default=1, ge=0, le=500)
    question_type: Literal["multiple_choice", "true_false", "short_answer"] = "multiple_choice"
    part_number: Literal[1, 2, 3] = 1
    chapter: str = Field(default="", max_length=200)
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    prompt_markdown: str = Field(..., max_length=10_000)
    options: Optional[Any] = None
    correct_answer: Dict[str, Any]
    points: float = Field(default=0.25, ge=0.0, le=10.0)
    explanation_markdown: str = Field(default="", max_length=10_000)
    lab_lesson_id: Optional[str] = Field(default=None, max_length=64)
    lab_sim_type: Optional[str] = Field(default=None, max_length=64)
    lab_preset_json: Optional[Dict[str, Any]] = None

    @field_validator("points")
    @classmethod
    def _validate_finite_points(cls, v: float) -> float:
        if not math.isfinite(v):
            raise ValueError("Điểm câu hỏi phải là số hữu hạn")
        return v


class CommunityExamDraft(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str = Field(default="", max_length=5_000)
    subject_id: Literal["math", "physics", "chemistry"] = "math"
    grade: Literal[10, 11, 12] = 12
    book_series: Literal["KNTT", "CTST", "CD", "ALL"] = "ALL"
    exam_type: Literal["15m", "midterm", "final", "thptqg"] = "thptqg"
    duration_minutes: int = Field(default=50, ge=5, le=240)
    questions: List[CommunityQuestionDraft] = Field(default_factory=list, max_length=150)


class ExamExtractOut(BaseModel):
    extractor_source: Literal["gemini", "local_parser", "manual_fallback"]
    source_file_url: Optional[str] = None
    source_file_name: Optional[str] = None
    source_mime_type: Optional[str] = None
    warnings: List[str] = Field(default_factory=list)
    draft: CommunityExamDraft


class CommunityCommentOut(BaseModel):
    id: str
    resource_id: str
    user_id: Optional[str] = None
    author_name: str
    author_role: str
    kind: Literal["comment", "issue_report"]
    question_ref: Optional[str] = None
    body_markdown: str
    status: Literal["open", "resolved"]
    created_at: datetime


class CommunityResourceSummaryOut(BaseModel):
    id: str
    slug: str
    title: str
    description: str
    resource_kind: Literal["exam", "question_set", "document", "lab_preset"]
    subject_id: str
    grade: int
    book_series: str
    chapter: str
    difficulty: str
    tags: List[str] = Field(default_factory=list)
    author_id: Optional[str] = None
    author_name: str
    author_role: str
    linked_exam_id: Optional[str] = None
    linked_exam_slug: Optional[str] = None
    linked_simulation_id: Optional[str] = None
    attachment_url: Optional[str] = None
    attachment_name: Optional[str] = None
    attachment_mime: Optional[str] = None
    remixed_from_id: Optional[str] = None
    avg_rating: float = 0.0
    rating_count: int = 0
    saves_count: int = 0
    remix_count: int = 0
    is_saved: bool = False
    user_rating: Optional[int] = None
    created_at: datetime
    updated_at: datetime


class CommunityResourceDetailOut(CommunityResourceSummaryOut):
    content_markdown: str = ""
    exam_preview: Optional[ExamDetailOut] = None
    linked_simulation_sim_type: Optional[str] = None
    linked_simulation_params: Optional[Dict[str, Any]] = None
    comments: List[CommunityCommentOut] = Field(default_factory=list)


class CommunityListResponse(BaseModel):
    total: int
    items: List[CommunityResourceSummaryOut]


class CommunityPublishIn(BaseModel):
    title: str = Field(..., min_length=2, max_length=255)
    description: str = Field(default="", max_length=5_000)
    resource_kind: Literal["exam", "question_set", "document", "lab_preset"]
    subject_id: Literal["math", "physics", "chemistry"]
    grade: Literal[10, 11, 12]
    book_series: Literal["KNTT", "CTST", "CD", "ALL"] = "ALL"
    chapter: str = Field(default="", max_length=200)
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    tags: List[str] = Field(default_factory=list, max_length=30)
    content_markdown: str = Field(default="", max_length=200_000)
    attachment_url: Optional[str] = Field(default=None, max_length=512)
    attachment_name: Optional[str] = Field(default=None, max_length=255)
    attachment_mime: Optional[str] = Field(default=None, max_length=128)
    remixed_from_id: Optional[str] = Field(default=None, max_length=64)
    remixed_from_exam_id: Optional[str] = Field(default=None, max_length=64)
    linked_simulation_id: Optional[str] = Field(default=None, max_length=64)
    exam_draft: Optional[CommunityExamDraft] = None


class CommunityRateIn(BaseModel):
    stars: int = Field(..., ge=1, le=5)
    review_text: str = Field(default="", max_length=4_000)


class CommunityCommentIn(BaseModel):
    kind: Literal["comment", "issue_report"] = "comment"
    question_ref: Optional[str] = Field(default=None, max_length=64)
    body_markdown: str = Field(..., min_length=1, max_length=4000)


class CommunityCommentPatchIn(BaseModel):
    status: Literal["open", "resolved"]


class CommunitySaveOut(BaseModel):
    is_saved: bool
    saves_count: int


class CommunityRemixOut(BaseModel):
    remixed_from_id: str
    remixed_from_exam_id: Optional[str] = None
    attachment_url: Optional[str] = None
    attachment_name: Optional[str] = None
    attachment_mime: Optional[str] = None
    exam_draft: CommunityExamDraft


# --- User Dashboard, Streak & Achievements Schemas ---
class StreakStatsOut(BaseModel):
    current_streak: int
    longest_streak: int
    active_days_total: int
    last_active_date: Optional[str] = None
    studied_today: bool


class DashboardOverviewOut(BaseModel):
    total_lessons: int
    total_completed_lessons: int
    overall_progress_percent: int
    total_quiz_attempts: int
    average_quiz_percent: float
    total_exam_attempts: int
    average_exam_score: float
    best_exam_score: float
    saved_simulations_count: int
    bookmarks_count: int


class GradeProgressOut(BaseModel):
    grade: Literal[10, 11, 12]
    total_lessons: int
    completed_lessons: int
    progress_percent: int
    subjects: List[SubjectSummary]


class WeakChapterOut(BaseModel):
    subject_id: Literal["math", "physics", "chemistry"]
    subject_name: str
    chapter: str
    accuracy_percent: float
    attempts: int
    source: Literal["exam", "quiz", "combined"]


class RecentQuizAttemptOut(BaseModel):
    id: str
    lesson_id: str
    lesson_title: str
    subject_id: Literal["math", "physics", "chemistry"]
    grade: int
    score: float
    total: float
    percentage: float
    submitted_at: datetime


class AchievementBadgeOut(BaseModel):
    id: str
    title: str
    description: str
    icon: str
    unlocked: bool
    progress: float
    target: float


class DashboardOut(BaseModel):
    is_authenticated: bool
    user: Optional[UserOut] = None
    streak: StreakStatsOut
    overview: DashboardOverviewOut
    subject_progress: List[SubjectSummary]
    grade_progress: List[GradeProgressOut]
    weak_chapters: List[WeakChapterOut]
    recent_quiz_attempts: List[RecentQuizAttemptOut]
    recent_exam_attempts: List[ExamAttemptSummaryOut]
    saved_simulations: List[SavedSimulationOut]
    bookmarks: List[CommunityResourceSummaryOut]
    personal_resources: List[LessonResourceOut]
    achievements: List[AchievementBadgeOut]


class LeaderboardEntryOut(BaseModel):
    rank: int
    user_id: str
    full_name: str
    avatar_url: Optional[str] = None
    role: str = "student"
    grade: Optional[int] = None
    school: Optional[str] = None
    province: Optional[str] = None
    xp: int
    current_streak: int
    longest_streak: int
    completed_lessons: int
    exams_submitted: int
    avg_exam_score: Optional[float] = None
    badges_unlocked: int
    is_current_user: bool = False


class LeaderboardOut(BaseModel):
    total_users: int
    sort_by: Literal["xp", "streak"] = "xp"
    grade_filter: Optional[int] = None
    current_user_entry: Optional[LeaderboardEntryOut] = None
    entries: List[LeaderboardEntryOut]


# ---------------------------------------------------------------------------
# Admin Management Schemas
# ---------------------------------------------------------------------------
class AdminStatsOut(BaseModel):
    total_users: int = 0
    active_users: int = 0
    banned_users: int = 0
    admin_users: int = 0
    teacher_users: int = 0
    student_users: int = 0
    total_lessons: int = 0
    total_exams: int = 0
    total_community_resources: int = 0
    total_comments: int = 0
    total_exam_attempts: int = 0


class AdminUserOut(BaseModel):
    id: str
    email: str
    full_name: str
    avatar_url: Optional[str] = None
    role: Literal["student", "teacher", "admin"]
    grade: Optional[int] = None
    school: Optional[str] = None
    province: Optional[str] = None
    bio: Optional[str] = None
    auth_provider: Literal["google", "dev"]
    is_active: bool = True
    is_super_admin: bool = False
    banned_at: Optional[datetime] = None
    ban_reason: Optional[str] = None
    onboarding_completed: bool = False
    created_at: datetime
    last_login_at: datetime
    exam_attempts_count: int = 0
    community_resources_count: int = 0


class AdminUserCreateIn(BaseModel):
    email: str = Field(..., min_length=3, max_length=255)
    full_name: str = Field(..., min_length=1, max_length=255)
    role: Literal["student", "teacher", "admin"] = "student"
    grade: Optional[Literal[10, 11, 12]] = None
    school: Optional[str] = Field(default=None, max_length=255)
    province: Optional[str] = Field(default=None, max_length=128)
    bio: Optional[str] = Field(default=None, max_length=600)


class AdminUserUpdateIn(BaseModel):
    email: Optional[str] = Field(default=None, min_length=3, max_length=255)
    full_name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    role: Optional[Literal["student", "teacher", "admin"]] = None
    grade: Optional[Literal[10, 11, 12]] = None
    school: Optional[str] = Field(default=None, max_length=255)
    province: Optional[str] = Field(default=None, max_length=128)
    bio: Optional[str] = Field(default=None, max_length=600)
    is_active: Optional[bool] = None
    ban_reason: Optional[str] = Field(default=None, max_length=500)


class AdminBanIn(BaseModel):
    reason: Optional[str] = Field(default=None, max_length=500)


class AdminLessonItemOut(BaseModel):
    id: str
    subject_id: str
    grade: int
    book_series: str
    chapter: str
    title: str
    summary: str
    has_lab: bool
    sim_type: str
    theory_markdown: str
    sort_order: int = 0
    created_at: datetime


class AdminLessonUpdateIn(BaseModel):
    subject_id: Optional[Literal["math", "physics", "chemistry"]] = None
    grade: Optional[Literal[10, 11, 12]] = None
    book_series: Optional[Literal["KNTT", "CTST", "CD", "ALL"]] = None
    chapter: Optional[str] = Field(default=None, min_length=1, max_length=200)
    title: Optional[str] = Field(default=None, min_length=2, max_length=255)
    summary: Optional[str] = Field(default=None, max_length=2000)
    sim_type: Optional[str] = Field(default=None, max_length=64)
    has_lab: Optional[bool] = None
    theory_markdown: Optional[str] = Field(default=None, max_length=200_000)
    sort_order: Optional[int] = None


class AdminExamItemOut(BaseModel):
    id: str
    slug: str
    title: str
    description: str
    subject_id: str
    grade: int
    exam_type: str
    duration_minutes: int
    total_points: float
    is_published: bool
    source_type: str
    question_count: int = 0
    attempt_count: int = 0
    created_at: datetime


class AdminExamUpdateIn(BaseModel):
    title: Optional[str] = Field(default=None, min_length=2, max_length=255)
    description: Optional[str] = Field(default=None, max_length=5000)
    subject_id: Optional[Literal["math", "physics", "chemistry"]] = None
    grade: Optional[Literal[10, 11, 12]] = None
    exam_type: Optional[Literal["15m", "midterm", "final", "thptqg"]] = None
    duration_minutes: Optional[int] = Field(default=None, ge=5, le=240)
    is_published: Optional[bool] = None


class AdminCommunityResourceItemOut(BaseModel):
    id: str
    slug: str
    title: str
    description: str
    resource_kind: str
    subject_id: str
    grade: int
    book_series: str
    chapter: str
    difficulty: str
    author_id: Optional[str] = None
    author_name: str
    author_role: str
    avg_rating: float = 0.0
    rating_count: int = 0
    saves_count: int = 0
    is_published: bool = True
    created_at: datetime


class AdminCommunityResourceUpdateIn(BaseModel):
    title: Optional[str] = Field(default=None, min_length=2, max_length=255)
    description: Optional[str] = Field(default=None, max_length=5000)
    subject_id: Optional[Literal["math", "physics", "chemistry"]] = None
    grade: Optional[Literal[10, 11, 12]] = None
    difficulty: Optional[Literal["easy", "medium", "hard"]] = None
    is_published: Optional[bool] = None


class AdminCommentItemOut(BaseModel):
    id: str
    resource_id: str
    resource_title: str
    user_id: Optional[str] = None
    author_name: str
    author_role: str
    kind: Literal["comment", "issue_report"]
    body_markdown: str
    status: Literal["open", "resolved"]
    created_at: datetime


class AdminCommentPatchIn(BaseModel):
    status: Literal["open", "resolved"]
