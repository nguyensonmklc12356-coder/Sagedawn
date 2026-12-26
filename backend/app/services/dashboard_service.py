from __future__ import annotations

from datetime import date, datetime, timedelta
from typing import Any, Dict, List, Literal, Optional, Set, Tuple

from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from ..models import (
    CommunityCollection,
    CommunityResource,
    ExamAttempt,
    Lesson,
    LessonResource,
    QuizAttempt,
    SavedSimulation,
    Subject,
    User,
    UserLessonProgress,
)
from ..schemas import (
    AchievementBadgeOut,
    CommunityResourceSummaryOut,
    DashboardOut,
    DashboardOverviewOut,
    ExamAttemptSummaryOut,
    GradeProgressOut,
    LeaderboardEntryOut,
    LeaderboardOut,
    LessonResourceOut,
    RecentQuizAttemptOut,
    SavedSimulationOut,
    StreakStatsOut,
    SubjectSummary,
    WeakChapterOut,
)
from ..utils.time import utc_now
from .auth_service import user_to_out

VN_UTC_OFFSET = timedelta(hours=7)


def _to_vn_date(dt: Optional[datetime]) -> Optional[date]:
    if dt is None:
        return None
    return (dt + VN_UTC_OFFSET).date()


def _compute_streak(timestamps: List[Optional[datetime]]) -> StreakStatsOut:
    date_set: Set[date] = set()
    for ts in timestamps:
        d = _to_vn_date(ts)
        if d is not None:
            date_set.add(d)

    if not date_set:
        return StreakStatsOut(
            current_streak=0,
            longest_streak=0,
            active_days_total=0,
            last_active_date=None,
            studied_today=False,
        )

    sorted_dates = sorted(date_set)
    longest_streak = 1
    run = 1
    for i in range(1, len(sorted_dates)):
        if sorted_dates[i] - sorted_dates[i - 1] == timedelta(days=1):
            run += 1
            if run > longest_streak:
                longest_streak = run
        else:
            run = 1

    today_vn = (utc_now() + VN_UTC_OFFSET).date()
    studied_today = today_vn in date_set
    yesterday_vn = today_vn - timedelta(days=1)

    if studied_today:
        cursor: Optional[date] = today_vn
    elif yesterday_vn in date_set:
        cursor = yesterday_vn
    else:
        cursor = None

    current_streak = 0
    while cursor is not None and cursor in date_set:
        current_streak += 1
        cursor -= timedelta(days=1)

    return StreakStatsOut(
        current_streak=current_streak,
        longest_streak=longest_streak,
        active_days_total=len(sorted_dates),
        last_active_date=sorted_dates[-1].isoformat(),
        studied_today=studied_today,
    )


def _build_achievements(
    *,
    total_completed_lessons: int,
    longest_streak: int,
    total_exam_attempts: int,
    best_exam_score: float,
    saved_simulations_count: int,
) -> List[AchievementBadgeOut]:
    return [
        AchievementBadgeOut(
            id="first_lesson",
            title="Khởi đầu STEM",
            description="Hoàn thành bài học đầu tiên trong chương trình GDPT 2018",
            icon="BookOpen",
            unlocked=total_completed_lessons >= 1,
            progress=float(min(total_completed_lessons, 1)),
            target=1.0,
        ),
        AchievementBadgeOut(
            id="five_lessons",
            title="Học giả chăm chỉ",
            description="Hoàn thành 5 bài học kèm trắc nghiệm hoặc thí nghiệm ảo",
            icon="Award",
            unlocked=total_completed_lessons >= 5,
            progress=float(min(total_completed_lessons, 5)),
            target=5.0,
        ),
        AchievementBadgeOut(
            id="twenty_lessons",
            title="Chinh phục GDPT 2018",
            description="Hoàn thành từ 20 bài học Toán – Lý – Hóa trở lên",
            icon="Trophy",
            unlocked=total_completed_lessons >= 20,
            progress=float(min(total_completed_lessons, 20)),
            target=20.0,
        ),
        AchievementBadgeOut(
            id="streak_3",
            title="Chuỗi 3 ngày bền bỉ",
            description="Duy trì thói quen học tập 3 ngày liên tiếp",
            icon="Flame",
            unlocked=longest_streak >= 3,
            progress=float(min(longest_streak, 3)),
            target=3.0,
        ),
        AchievementBadgeOut(
            id="streak_7",
            title="Chiến binh 7 ngày",
            description="Đạt chuỗi học tập 7 ngày liên tiếp không gián đoạn",
            icon="Zap",
            unlocked=longest_streak >= 7,
            progress=float(min(longest_streak, 7)),
            target=7.0,
        ),
        AchievementBadgeOut(
            id="first_exam",
            title="Thử lửa THPTQG",
            description="Nộp bài thi thử THPTQG đầu tiên trên Sagedawn",
            icon="Target",
            unlocked=total_exam_attempts >= 1,
            progress=float(min(total_exam_attempts, 1)),
            target=1.0,
        ),
        AchievementBadgeOut(
            id="exam_8plus",
            title="Bứt phá điểm 8+",
            description="Đạt từ 8.0 điểm trở lên trong một đề thi thử",
            icon="Star",
            unlocked=best_exam_score >= 8.0,
            progress=round(float(min(best_exam_score, 8.0)), 2),
            target=8.0,
        ),
        AchievementBadgeOut(
            id="lab_explorer",
            title="Nhà thí nghiệm ảo",
            description="Lưu cấu hình phòng Lab 2D/3D cá nhân đầu tiên",
            icon="FlaskConical",
            unlocked=saved_simulations_count >= 1,
            progress=float(min(saved_simulations_count, 1)),
            target=1.0,
        ),
    ]


def build_user_dashboard(
    db: Session,
    user: Optional[User],
    client_session_id: Optional[str],
) -> DashboardOut:
    from ..routers.community import _get_saved_and_rating_maps, _resource_to_summary

    subjects = db.query(Subject).order_by(Subject.sort_order.asc()).all()
    all_lessons = (
        db.query(Lesson)
        .order_by(Lesson.grade.asc(), Lesson.sort_order.asc(), Lesson.created_at.asc())
        .all()
    )
    subject_name_map = {s.id: s.name for s in subjects}
    lesson_map = {l.id: l for l in all_lessons}

    has_owner = user is not None or bool(client_session_id)

    progress_rows: List[UserLessonProgress] = []
    quiz_rows: List[QuizAttempt] = []
    exam_rows: List[ExamAttempt] = []
    saved_sims: List[SavedSimulation] = []
    saved_simulations_count = 0
    bookmark_cols: List[CommunityCollection] = []
    bookmarks_count = 0
    personal_resources: List[LessonResource] = []

    if has_owner:
        if user is not None:
            progress_rows = (
                db.query(UserLessonProgress)
                .filter(UserLessonProgress.user_id == user.id)
                .all()
            )
            quiz_rows = (
                db.query(QuizAttempt)
                .filter(QuizAttempt.user_id == user.id)
                .order_by(QuizAttempt.submitted_at.desc())
                .all()
            )
            exam_rows = (
                db.query(ExamAttempt)
                .options(joinedload(ExamAttempt.exam))
                .filter(ExamAttempt.user_id == user.id)
                .order_by(ExamAttempt.started_at.desc())
                .all()
            )
            saved_sim_q = db.query(SavedSimulation).filter(
                SavedSimulation.is_system.is_(False),
                SavedSimulation.user_id == user.id,
            )
            personal_res_q = db.query(LessonResource).filter(
                LessonResource.is_system.is_(False),
                LessonResource.user_id == user.id,
            )
            bookmark_q = (
                db.query(CommunityCollection)
                .join(
                    CommunityResource,
                    CommunityCollection.resource_id == CommunityResource.id,
                )
                .options(
                    joinedload(CommunityCollection.resource).joinedload(
                        CommunityResource.linked_exam
                    )
                )
                .filter(
                    CommunityResource.is_published.is_(True),
                    CommunityCollection.user_id == user.id,
                )
            )
        else:
            progress_rows = (
                db.query(UserLessonProgress)
                .filter(
                    UserLessonProgress.user_id.is_(None),
                    UserLessonProgress.client_session_id == client_session_id,
                )
                .all()
            )
            quiz_rows = (
                db.query(QuizAttempt)
                .filter(
                    QuizAttempt.user_id.is_(None),
                    QuizAttempt.client_session_id == client_session_id,
                )
                .order_by(QuizAttempt.submitted_at.desc())
                .all()
            )
            exam_rows = (
                db.query(ExamAttempt)
                .options(joinedload(ExamAttempt.exam))
                .filter(
                    ExamAttempt.user_id.is_(None),
                    ExamAttempt.client_session_id == client_session_id,
                )
                .order_by(ExamAttempt.started_at.desc())
                .all()
            )
            saved_sim_q = db.query(SavedSimulation).filter(
                SavedSimulation.is_system.is_(False),
                SavedSimulation.user_id.is_(None),
                SavedSimulation.client_session_id == client_session_id,
            )
            personal_res_q = db.query(LessonResource).filter(
                LessonResource.is_system.is_(False),
                LessonResource.user_id.is_(None),
                LessonResource.client_session_id == client_session_id,
            )
            bookmark_q = (
                db.query(CommunityCollection)
                .join(
                    CommunityResource,
                    CommunityCollection.resource_id == CommunityResource.id,
                )
                .options(
                    joinedload(CommunityCollection.resource).joinedload(
                        CommunityResource.linked_exam
                    )
                )
                .filter(
                    CommunityResource.is_published.is_(True),
                    CommunityCollection.user_id.is_(None),
                    CommunityCollection.client_session_id == client_session_id,
                )
            )

        saved_simulations_count = int(
            saved_sim_q.with_entities(func.count(SavedSimulation.id)).scalar() or 0
        )
        saved_sims = saved_sim_q.order_by(SavedSimulation.created_at.desc()).limit(20).all()
        all_sim_timestamps = (
            [row[0] for row in saved_sim_q.with_entities(SavedSimulation.created_at).all()]
            if saved_simulations_count > len(saved_sims)
            else [s.created_at for s in saved_sims]
        )

        personal_resources = (
            personal_res_q.order_by(LessonResource.created_at.desc()).limit(20).all()
        )
        all_res_timestamps = (
            [row[0] for row in personal_res_q.with_entities(LessonResource.created_at).all()]
            if len(personal_resources) >= 20
            else [r.created_at for r in personal_resources]
        )

        bookmarks_count = int(
            bookmark_q.with_entities(func.count(CommunityCollection.id)).scalar() or 0
        )
        bookmark_cols = (
            bookmark_q.order_by(CommunityCollection.created_at.desc()).limit(20).all()
        )
    else:
        all_sim_timestamps = []
        all_res_timestamps = []

    # Streak timestamps across all activity sources
    submitted_exams = [e for e in exam_rows if e.status == "submitted"]
    streak_timestamps: List[Optional[datetime]] = []
    for p in progress_rows:
        streak_timestamps.append(p.last_studied_at)
        if p.completed_at is not None:
            streak_timestamps.append(p.completed_at)
    for qa in quiz_rows:
        streak_timestamps.append(qa.submitted_at)
    for ea in submitted_exams:
        streak_timestamps.append(ea.submitted_at)
    streak_timestamps.extend(all_sim_timestamps)
    streak_timestamps.extend(all_res_timestamps)

    streak = _compute_streak(streak_timestamps)

    completed_ids = {p.lesson_id for p in progress_rows if p.is_completed}

    # Subject progress
    subject_progress: List[SubjectSummary] = []
    for sub in subjects:
        sub_lessons = [l for l in all_lessons if l.subject_id == sub.id]
        total = len(sub_lessons)
        labs = sum(1 for l in sub_lessons if l.has_lab)
        done = sum(1 for l in sub_lessons if l.id in completed_ids)
        pct = round((done / total) * 100) if total > 0 else 0
        subject_progress.append(
            SubjectSummary(
                id=sub.id,
                name=sub.name,
                tagline=sub.tagline,
                color_hex=sub.color_hex,
                total_lessons=total,
                lab_lessons=labs,
                completed_lessons=done,
                progress_percent=pct,
            )
        )

    # Grade progress (10, 11, 12)
    grade_progress: List[GradeProgressOut] = []
    for grade_val in (10, 11, 12):
        g_lessons = [l for l in all_lessons if l.grade == grade_val]
        g_total = len(g_lessons)
        g_done = sum(1 for l in g_lessons if l.id in completed_ids)
        g_pct = round((g_done / g_total) * 100) if g_total > 0 else 0
        g_subjects: List[SubjectSummary] = []
        for sub in subjects:
            gs_lessons = [l for l in g_lessons if l.subject_id == sub.id]
            gs_total = len(gs_lessons)
            gs_labs = sum(1 for l in gs_lessons if l.has_lab)
            gs_done = sum(1 for l in gs_lessons if l.id in completed_ids)
            gs_pct = round((gs_done / gs_total) * 100) if gs_total > 0 else 0
            g_subjects.append(
                SubjectSummary(
                    id=sub.id,
                    name=sub.name,
                    tagline=sub.tagline,
                    color_hex=sub.color_hex,
                    total_lessons=gs_total,
                    lab_lessons=gs_labs,
                    completed_lessons=gs_done,
                    progress_percent=gs_pct,
                )
            )
        grade_progress.append(
            GradeProgressOut(
                grade=grade_val,
                total_lessons=g_total,
                completed_lessons=g_done,
                progress_percent=g_pct,
                subjects=g_subjects,
            )
        )

    # Overview metrics
    total_lessons = len(all_lessons)
    total_completed_lessons = sum(1 for l in all_lessons if l.id in completed_ids)
    overall_progress_percent = (
        round((total_completed_lessons / total_lessons) * 100) if total_lessons > 0 else 0
    )

    total_quiz_attempts = len(quiz_rows)
    quiz_pcts = [
        (float(qa.score) / float(qa.total)) * 100.0
        for qa in quiz_rows
        if float(qa.total or 0.0) > 0.0
    ]
    average_quiz_percent = (
        round(sum(quiz_pcts) / len(quiz_pcts), 1) if quiz_pcts else 0.0
    )

    total_exam_attempts = len(submitted_exams)
    exam_scores = [float(ea.score or 0.0) for ea in submitted_exams]
    average_exam_score = (
        round(sum(exam_scores) / len(exam_scores), 2) if exam_scores else 0.0
    )
    best_exam_score = round(max(exam_scores), 2) if exam_scores else 0.0

    overview = DashboardOverviewOut(
        total_lessons=total_lessons,
        total_completed_lessons=total_completed_lessons,
        overall_progress_percent=overall_progress_percent,
        total_quiz_attempts=total_quiz_attempts,
        average_quiz_percent=average_quiz_percent,
        total_exam_attempts=total_exam_attempts,
        average_exam_score=average_exam_score,
        best_exam_score=best_exam_score,
        saved_simulations_count=saved_simulations_count,
        bookmarks_count=bookmarks_count,
    )

    # Weak chapters (< 75% accuracy across exam + quiz attempts)
    chap_acc: Dict[Tuple[str, str], Dict[str, Any]] = {}
    for att in submitted_exams:
        if att.exam is None:
            continue
        sid = att.exam.subject_id
        for cs in (att.chapter_stats_json or []):
            if not isinstance(cs, dict):
                continue
            chap_name = cs.get("chapter")
            if not chap_name:
                continue
            key = (sid, str(chap_name))
            entry = chap_acc.setdefault(
                key,
                {
                    "earned": 0.0,
                    "possible": 0.0,
                    "attempts": 0,
                    "has_exam": False,
                    "has_quiz": False,
                },
            )
            entry["earned"] += float(cs.get("earned") or 0.0)
            entry["possible"] += float(cs.get("possible") or 0.0)
            entry["attempts"] += 1
            entry["has_exam"] = True

    for qa in quiz_rows:
        lesson = lesson_map.get(qa.lesson_id)
        if lesson is None or not lesson.chapter:
            continue
        key = (lesson.subject_id, lesson.chapter)
        entry = chap_acc.setdefault(
            key,
            {
                "earned": 0.0,
                "possible": 0.0,
                "attempts": 0,
                "has_exam": False,
                "has_quiz": False,
            },
        )
        entry["earned"] += float(qa.score or 0.0)
        entry["possible"] += float(qa.total or 0.0)
        entry["attempts"] += 1
        entry["has_quiz"] = True

    weak_chapters: List[WeakChapterOut] = []
    for (sid, chap_name), agg in chap_acc.items():
        if agg["possible"] <= 0 or sid not in ("math", "physics", "chemistry"):
            continue
        acc_pct = round((agg["earned"] / agg["possible"]) * 100.0, 1)
        if acc_pct < 75.0:
            src: Literal["exam", "quiz", "combined"] = (
                "combined"
                if (agg["has_exam"] and agg["has_quiz"])
                else ("exam" if agg["has_exam"] else "quiz")
            )
            typed_sid: Literal["math", "physics", "chemistry"] = sid  # type: ignore[assignment]
            weak_chapters.append(
                WeakChapterOut(
                    subject_id=typed_sid,
                    subject_name=subject_name_map.get(sid, sid),
                    chapter=chap_name,
                    accuracy_percent=acc_pct,
                    attempts=int(agg["attempts"]),
                    source=src,
                )
            )
    weak_chapters.sort(key=lambda w: (w.accuracy_percent, -w.attempts))
    weak_chapters = weak_chapters[:6]

    # Recent quiz attempts (top 10)
    recent_quiz_attempts: List[RecentQuizAttemptOut] = []
    for qa in quiz_rows[:10]:
        lesson = lesson_map.get(qa.lesson_id)
        if lesson is None or lesson.subject_id not in ("math", "physics", "chemistry"):
            continue
        tot = float(qa.total or 0.0)
        sc = float(qa.score or 0.0)
        pct_val = round((sc / tot) * 100.0, 1) if tot > 0 else 0.0
        typed_sid_q: Literal["math", "physics", "chemistry"] = lesson.subject_id  # type: ignore[assignment]
        recent_quiz_attempts.append(
            RecentQuizAttemptOut(
                id=qa.id,
                lesson_id=qa.lesson_id,
                lesson_title=lesson.title,
                subject_id=typed_sid_q,
                grade=lesson.grade,
                score=round(sc, 4),
                total=round(tot, 4),
                percentage=pct_val,
                submitted_at=qa.submitted_at,
            )
        )

    # Recent exam attempts (top 10)
    recent_exam_attempts: List[ExamAttemptSummaryOut] = []
    for ea in exam_rows[:10]:
        if ea.exam is None:
            continue
        mode_val: Literal["timed_mock", "instant_practice"] = (
            "instant_practice" if ea.mode == "instant_practice" else "timed_mock"
        )
        recent_exam_attempts.append(
            ExamAttemptSummaryOut(
                attempt_id=ea.id,
                exam_id=ea.exam_id,
                exam_slug=ea.exam.slug,
                exam_title=ea.exam.title,
                subject_id=ea.exam.subject_id,
                grade=ea.exam.grade,
                mode=mode_val,
                status=ea.status,
                score=float(ea.score) if ea.score is not None else None,
                max_score=float(ea.max_score),
                correct_count=int(ea.correct_count or 0),
                total_questions=int(ea.total_questions or 0),
                time_spent_seconds=int(ea.time_spent_seconds or 0),
                started_at=ea.started_at,
                submitted_at=ea.submitted_at,
            )
        )

    saved_sim_outs = [
        SavedSimulationOut(
            id=s.id,
            lesson_id=s.lesson_id,
            sim_type=s.sim_type,
            title=s.title,
            author_role=s.author_role,
            description=s.description,
            params_json=s.params_json or {},
            is_system=bool(getattr(s, "is_system", False)),
            created_at=s.created_at,
        )
        for s in saved_sims
    ]

    bookmark_resources = [c.resource for c in bookmark_cols if c.resource is not None]
    _, rating_map = _get_saved_and_rating_maps(
        db, [r.id for r in bookmark_resources], user, client_session_id
    )
    bookmarks_out: List[CommunityResourceSummaryOut] = [
        _resource_to_summary(
            r,
            is_saved=True,
            user_rating=rating_map.get(r.id),
        )
        for r in bookmark_resources
    ]

    personal_res_outs = [
        LessonResourceOut(
            id=r.id,
            lesson_id=r.lesson_id,
            resource_type=r.resource_type,
            title=r.title,
            content=r.content,
            file_url=r.file_url,
            file_name=r.file_name,
            is_system=bool(getattr(r, "is_system", False)),
            created_at=r.created_at,
        )
        for r in personal_resources
    ]

    achievements = _build_achievements(
        total_completed_lessons=total_completed_lessons,
        longest_streak=streak.longest_streak,
        total_exam_attempts=total_exam_attempts,
        best_exam_score=best_exam_score,
        saved_simulations_count=saved_simulations_count,
    )

    return DashboardOut(
        is_authenticated=user is not None,
        user=user_to_out(user) if user is not None else None,
        streak=streak,
        overview=overview,
        subject_progress=subject_progress,
        grade_progress=grade_progress,
        weak_chapters=weak_chapters,
        recent_quiz_attempts=recent_quiz_attempts,
        recent_exam_attempts=recent_exam_attempts,
        saved_simulations=saved_sim_outs,
        bookmarks=bookmarks_out,
        personal_resources=personal_res_outs,
        achievements=achievements,
    )


def _anonymize_public_user_id(user_id: str) -> str:
    import hashlib

    return f"pub-{hashlib.sha256(user_id.encode('utf-8')).hexdigest()[:10]}"


def build_leaderboard(
    db: Session,
    current_user: Optional[User] = None,
    *,
    grade: Optional[int] = None,
    sort_by: str = "xp",
    limit: int = 50,
) -> LeaderboardOut:
    """Compute real-user leaderboard ranked by composite XP or active streak with minimized public PII."""
    users_q = db.query(
        User.id,
        User.full_name,
        User.avatar_url,
        User.role,
        User.grade,
        User.school,
        User.province,
        User.created_at,
    ).filter(User.is_active.is_(True))
    if grade in (10, 11, 12):
        users_q = users_q.filter(User.grade == grade)
    users = users_q.all()

    if not users:
        return LeaderboardOut(
            total_users=0,
            sort_by="streak" if sort_by == "streak" else "xp",
            grade_filter=grade if grade in (10, 11, 12) else None,
            current_user_entry=None,
            entries=[],
        )

    user_ids = [u.id for u in users]
    is_authenticated = current_user is not None

    progress_rows = (
        db.query(
            UserLessonProgress.user_id,
            UserLessonProgress.is_completed,
            UserLessonProgress.last_studied_at,
            UserLessonProgress.completed_at,
        )
        .filter(UserLessonProgress.user_id.in_(user_ids))
        .all()
    )
    quiz_rows = (
        db.query(
            QuizAttempt.user_id,
            QuizAttempt.score,
            QuizAttempt.submitted_at,
        )
        .filter(QuizAttempt.user_id.in_(user_ids))
        .all()
    )
    exam_rows = (
        db.query(
            ExamAttempt.user_id,
            ExamAttempt.score,
            ExamAttempt.submitted_at,
            ExamAttempt.started_at,
        )
        .filter(ExamAttempt.user_id.in_(user_ids), ExamAttempt.status == "submitted")
        .all()
    )
    sim_counts: Dict[str, int] = dict(
        db.query(SavedSimulation.user_id, func.count(SavedSimulation.id))
        .filter(SavedSimulation.user_id.in_(user_ids), SavedSimulation.is_system.is_(False))
        .group_by(SavedSimulation.user_id)
        .all()
    )

    progress_by_user: Dict[str, list] = {}
    for row in progress_rows:
        if row.user_id:
            progress_by_user.setdefault(row.user_id, []).append(row)

    quiz_by_user: Dict[str, list] = {}
    for row in quiz_rows:
        if row.user_id:
            quiz_by_user.setdefault(row.user_id, []).append(row)

    exam_by_user: Dict[str, list] = {}
    for row in exam_rows:
        if row.user_id:
            exam_by_user.setdefault(row.user_id, []).append(row)

    scored_rows: List[Tuple[tuple, Any, LeaderboardEntryOut]] = []
    for u in users:
        u_prog = progress_by_user.get(u.id, [])
        u_quiz = quiz_by_user.get(u.id, [])
        u_exam = exam_by_user.get(u.id, [])

        completed_lessons = sum(1 for p in u_prog if p.is_completed)
        timestamps: List[Optional[datetime]] = []
        for p in u_prog:
            timestamps.append(p.last_studied_at)
            if p.completed_at:
                timestamps.append(p.completed_at)
        for q in u_quiz:
            timestamps.append(q.submitted_at)
        for ex in u_exam:
            timestamps.append(ex.submitted_at or ex.started_at)

        streak = _compute_streak(timestamps)
        exam_scores = [float(ex.score) for ex in u_exam if ex.score is not None]
        avg_exam_score = round(sum(exam_scores) / len(exam_scores), 2) if exam_scores else None
        best_exam_score = round(max(exam_scores), 2) if exam_scores else 0.0

        badges = _build_achievements(
            total_completed_lessons=completed_lessons,
            longest_streak=streak.longest_streak,
            total_exam_attempts=len(u_exam),
            best_exam_score=best_exam_score,
            saved_simulations_count=sim_counts.get(u.id, 0),
        )
        badges_unlocked = sum(1 for b in badges if b.unlocked)

        quiz_xp = sum(max(0.0, float(q.score or 0.0)) * 5.0 for q in u_quiz)
        exam_xp = sum(max(0.0, float(ex.score or 0.0)) * 10.0 for ex in u_exam)
        xp = int(
            round(
                completed_lessons * 20
                + streak.current_streak * 15
                + badges_unlocked * 30
                + quiz_xp
                + exam_xp
            )
        )

        is_self = bool(current_user and current_user.id == u.id)
        entry = LeaderboardEntryOut(
            rank=0,
            user_id=u.id if is_self else _anonymize_public_user_id(u.id),
            full_name=u.full_name,
            avatar_url=u.avatar_url if is_authenticated else None,
            role=u.role or "student",
            grade=u.grade,
            school=u.school if is_authenticated else None,
            province=u.province if is_authenticated else None,
            xp=xp,
            current_streak=streak.current_streak,
            longest_streak=streak.longest_streak,
            completed_lessons=completed_lessons,
            exams_submitted=len(u_exam),
            avg_exam_score=avg_exam_score,
            badges_unlocked=badges_unlocked,
            is_current_user=is_self,
        )

        if sort_by == "streak":
            sort_key = (
                -streak.current_streak,
                -streak.longest_streak,
                -xp,
                -completed_lessons,
                u.created_at,
            )
        else:
            sort_key = (
                -xp,
                -streak.current_streak,
                -completed_lessons,
                -(avg_exam_score or 0.0),
                u.created_at,
            )
        scored_rows.append((sort_key, u, entry))

    scored_rows.sort(key=lambda item: item[0])

    ranked_entries: List[LeaderboardEntryOut] = []
    current_entry: Optional[LeaderboardEntryOut] = None
    for idx, (_, _, entry) in enumerate(scored_rows, start=1):
        entry.rank = idx
        if entry.is_current_user:
            current_entry = entry
        if len(ranked_entries) < limit:
            ranked_entries.append(entry)

    return LeaderboardOut(
        total_users=len(scored_rows),
        sort_by="streak" if sort_by == "streak" else "xp",
        grade_filter=grade if grade in (10, 11, 12) else None,
        current_user_entry=current_entry,
        entries=ranked_entries,
    )
