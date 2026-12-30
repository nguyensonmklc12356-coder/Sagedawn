import type {
  ExamQuestionType,
  QuizBreakdownItem,
  QuizQuestion,
  SgkExercise,
  SubjectId,
  WorkspaceLaunchMode,
} from "../../types";

export type FocusSection = "theory" | "practice" | "lab" | "resources";
export type PracticeTab = "exercises" | "quiz";
export type ExerciseDifficultyFilter = "all" | "basic" | "apply" | "advanced";

export type QuizDraftAnswer =
  | { choice: number }
  | { tf: (boolean | null)[] }
  | { text: string };

const TF_MULTIPLIER: Record<number, number> = { 0: 0, 1: 0.1, 2: 0.25, 3: 0.5, 4: 1.0 };

export function formatQuizScore(s: number): string {
  const rounded = Number.isInteger(s) ? s : Number(s.toFixed(2));
  return String(rounded);
}

export function normalizeShortNum(raw: string | null | undefined): string {
  if (!raw) return "";
  return raw.trim().replace(/,/g, ".").replace(/\s+/g, "");
}

export function isQuizQuestionAnswered(q: QuizQuestion, ans?: QuizDraftAnswer): boolean {
  if (!ans) return false;
  const qType: ExamQuestionType = q.question_type || "multiple_choice";
  if (qType === "true_false") {
    return "tf" in ans && Array.isArray(ans.tf) && ans.tf.length === 4 && ans.tf.every((v) => typeof v === "boolean");
  }
  if (qType === "short_answer") {
    return "text" in ans && Boolean(ans.text.trim());
  }
  return "choice" in ans && typeof ans.choice === "number";
}

export function gradeQuizQuestionLocal(q: QuizQuestion, ans?: QuizDraftAnswer): QuizBreakdownItem {
  const qType: ExamQuestionType = q.question_type || "multiple_choice";
  const ca = q.correct_answer || null;

  if (qType === "true_false") {
    const correctVals =
      ca && "values" in ca && Array.isArray(ca.values)
        ? ca.values.map(Boolean)
        : [false, false, false, false];
    const studentTf = ans && "tf" in ans && Array.isArray(ans.tf) ? ans.tf : [null, null, null, null];
    let matches = 0;
    for (let i = 0; i < 4; i += 1) {
      if (studentTf[i] !== null && studentTf[i] !== undefined && Boolean(studentTf[i]) === correctVals[i]) {
        matches += 1;
      }
    }
    const earned = TF_MULTIPLIER[matches] ?? 0;
    return {
      question_id: q.id,
      selected_index: null,
      correct_index: null,
      is_correct: matches === 4,
      explanation_markdown: q.explanation_markdown,
      question_type: "true_false",
      student_answer: { tf: studentTf },
      correct_answer: {
        values: [
          Boolean(correctVals[0]),
          Boolean(correctVals[1]),
          Boolean(correctVals[2]),
          Boolean(correctVals[3]),
        ],
      },
      earned_points: earned,
      max_points: 1,
    };
  }

  if (qType === "short_answer") {
    const textVal = ans && "text" in ans ? ans.text : "";
    const normRaw = normalizeShortNum(textVal);
    let isCorrect = false;
    if (normRaw && ca && "accepted" in ca) {
      const accepted = (ca.accepted || []).map((a) => normalizeShortNum(a)).filter(Boolean);
      if (accepted.includes(normRaw)) {
        isCorrect = true;
      } else if (typeof ca.numeric_value === "number") {
        const parsed = Number(normRaw);
        const tol = typeof ca.tolerance === "number" ? ca.tolerance : 0.01;
        if (Number.isFinite(parsed) && Math.abs(parsed - ca.numeric_value) <= tol) {
          isCorrect = true;
        }
      }
    }
    return {
      question_id: q.id,
      selected_index: null,
      correct_index: null,
      is_correct: isCorrect,
      explanation_markdown: q.explanation_markdown,
      question_type: "short_answer",
      student_answer: { text: textVal },
      correct_answer: ca,
      earned_points: isCorrect ? 1 : 0,
      max_points: 1,
    };
  }

  const chosen = ans && "choice" in ans ? ans.choice : null;
  const correctIdx =
    typeof q.correct_index === "number"
      ? q.correct_index
      : ca && "index" in ca
        ? ca.index
        : 0;
  const isCorrect = chosen !== null && chosen === correctIdx;
  return {
    question_id: q.id,
    selected_index: chosen,
    correct_index: correctIdx,
    is_correct: isCorrect,
    explanation_markdown: q.explanation_markdown,
    question_type: "multiple_choice",
    student_answer: chosen !== null ? { choice: chosen } : null,
    correct_answer: { index: correctIdx },
    earned_points: isCorrect ? 1 : 0,
    max_points: 1,
  };
}

export function resolveSectionFromMode(mode: WorkspaceLaunchMode, hasLab: boolean): FocusSection {
  if (mode === "lab" && hasLab) return "lab";
  if (mode === "practice") return "practice";
  return "theory";
}

export function getSubjectBadgeClass(subjectId: SubjectId): string {
  if (subjectId === "math") return "text-blue-600 bg-blue-50 border-blue-200";
  if (subjectId === "physics") return "text-orange-600 bg-orange-50 border-orange-200";
  return "text-emerald-600 bg-emerald-50 border-emerald-200";
}

export function filterExercisesByDifficulty(
  exercises: SgkExercise[],
  filter: ExerciseDifficultyFilter
): SgkExercise[] {
  if (filter === "all") return exercises;
  return exercises.filter((ex) => {
    const lbl = ex.source_label.toLowerCase();
    if (filter === "basic") {
      return (
        lbl.includes("nhận biết") ||
        lbl.includes("cơ bản") ||
        lbl.includes("khởi động") ||
        lbl.includes("bài 1")
      );
    }
    if (filter === "apply") {
      return (
        lbl.includes("thông hiểu") ||
        (lbl.includes("vận dụng") && !lbl.includes("vận dụng cao")) ||
        lbl.includes("luyện tập") ||
        lbl.includes("phiếu") ||
        lbl.includes("pht")
      );
    }
    return (
      lbl.includes("vận dụng cao") ||
      lbl.includes("thực hành") ||
      lbl.includes("nâng cao") ||
      lbl.includes("mở rộng")
    );
  });
}
