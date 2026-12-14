import math
from typing import Any, Dict, List, Optional, Tuple

from ..models import ExamQuestion

TRUE_FALSE_MULTIPLIER = {
    0: 0.0,
    1: 0.1,
    2: 0.25,
    3: 0.5,
    4: 1.0,
}


def _normalize_short_answer(text: Any) -> str:
    if text is None:
        return ""
    return str(text).strip().replace(",", ".").replace(" ", "")


def grade_question(
    question: ExamQuestion,
    student_answer: Optional[Dict[str, Any]],
) -> Tuple[float, bool]:
    """Grade a single GDPT 2018 question deterministically."""
    correct = question.correct_answer_json or {}
    points = float(question.points or 0.0)
    ans = student_answer if isinstance(student_answer, dict) else {}

    if question.question_type == "multiple_choice":
        choice = ans.get("choice")
        if isinstance(choice, int) and not isinstance(choice, bool):
            if choice == correct.get("index"):
                return round(points, 4), True
        return 0.0, False

    if question.question_type == "true_false":
        correct_values = correct.get("values") or []
        student_tf = ans.get("tf")
        if not isinstance(student_tf, list) or len(correct_values) < 4:
            return 0.0, False
        matches = sum(
            1
            for i in range(4)
            if i < len(student_tf)
            and student_tf[i] is not None
            and bool(student_tf[i]) is bool(correct_values[i])
        )
        multiplier = TRUE_FALSE_MULTIPLIER.get(matches, 0.0)
        earned = round(points * multiplier, 4)
        return earned, matches == 4

    if question.question_type == "short_answer":
        raw = _normalize_short_answer(ans.get("text"))
        if not raw:
            return 0.0, False

        accepted_list = [
            _normalize_short_answer(a)
            for a in (correct.get("accepted") or [])
            if _normalize_short_answer(a)
        ]
        if raw in accepted_list:
            return round(points, 4), True

        numeric_target = correct.get("numeric_value")
        if numeric_target is not None:
            try:
                val = float(raw)
            except ValueError:
                val = None
            if val is not None and math.isfinite(val):
                tolerance = float(correct.get("tolerance", 0.01))
                if abs(val - float(numeric_target)) <= tolerance:
                    return round(points, 4), True

        return 0.0, False

    return 0.0, False


def grade_exam(
    questions: List[ExamQuestion],
    answers_map: Optional[Dict[str, Any]],
    exam_total_points: float = 10.0,
) -> Dict[str, Any]:
    """Grade all questions in an exam and compute total score and per-chapter stats."""
    answers = answers_map if isinstance(answers_map, dict) else {}
    breakdown: List[Dict[str, Any]] = []
    chapter_acc: Dict[str, Dict[str, Any]] = {}

    total_earned_raw = 0.0
    correct_count = 0

    for q in questions:
        student_ans = answers.get(q.id)
        if not isinstance(student_ans, dict):
            student_ans = None

        earned, is_correct = grade_question(q, student_ans)
        max_pts = float(q.points or 0.0)
        total_earned_raw += earned
        if is_correct:
            correct_count += 1

        chapter_key = q.chapter
        if chapter_key not in chapter_acc:
            chapter_acc[chapter_key] = {
                "chapter": chapter_key,
                "earned": 0.0,
                "possible": 0.0,
                "correct": 0,
                "total": 0,
            }
        chapter_acc[chapter_key]["earned"] += earned
        chapter_acc[chapter_key]["possible"] += max_pts
        chapter_acc[chapter_key]["total"] += 1
        if is_correct:
            chapter_acc[chapter_key]["correct"] += 1

        breakdown.append(
            {
                "question_id": q.id,
                "sort_order": q.sort_order,
                "question_type": q.question_type,
                "part_number": q.part_number,
                "chapter": q.chapter,
                "prompt_markdown": q.prompt_markdown,
                "options": q.options_json,
                "student_answer": student_ans,
                "correct_answer": q.correct_answer_json or {},
                "earned_points": round(earned, 4),
                "max_points": round(max_pts, 4),
                "is_correct": is_correct,
                "explanation_markdown": q.explanation_markdown or "",
                "lab_lesson_id": q.lab_lesson_id,
                "lab_sim_type": q.lab_sim_type,
                "lab_preset_json": q.lab_preset_json,
            }
        )

    total_score = round(min(float(exam_total_points), total_earned_raw), 2)
    chapter_stats: List[Dict[str, Any]] = []
    for stat in chapter_acc.values():
        earned_r = round(stat["earned"], 2)
        possible_r = round(stat["possible"], 2)
        percent_r = round((earned_r / possible_r) * 100, 1) if possible_r > 0 else 0.0
        chapter_stats.append(
            {
                "chapter": stat["chapter"],
                "earned": earned_r,
                "possible": possible_r,
                "percent": percent_r,
                "correct": stat["correct"],
                "total": stat["total"],
            }
        )

    return {
        "score": total_score,
        "correct_count": correct_count,
        "total_questions": len(questions),
        "chapter_stats": chapter_stats,
        "breakdown": breakdown,
    }
