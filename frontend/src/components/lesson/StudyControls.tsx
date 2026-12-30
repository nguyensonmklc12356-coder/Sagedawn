import { BookOpen, ClipboardList, FlaskConical } from "lucide-react";
import type { GradeFilter, StudyMode, SubjectId } from "../../types";
import { useLanguage } from "../../context/LanguageContext";
import "./study.css";

export const subjectIds: SubjectId[] = ["math", "physics", "chemistry"];
export function useStudyNames() {
  const { t } = useLanguage();
  return { math: t("Toán", "Math"), physics: t("Vật lí", "Physics"), chemistry: t("Hóa học", "Chemistry") };
}

export function GradePicker({ grade, onGradeChange }: { grade: GradeFilter; onGradeChange: (g: GradeFilter) => void }) {
  const { t } = useLanguage();
  return <div className="dawn-grades" role="group" aria-label={t("Chọn lớp", "Grade")}>
    {([10, 11, 12, "all"] as const).map(g => <button key={g} aria-pressed={grade === g} onClick={() => onGradeChange(g)}>
      {g === "all" ? t("Tất cả", "All") : t("Lớp ", "Grade ") + g}
    </button>)}
  </div>;
}

export function ModePicker({ studyMode, onStudyModeChange }: { studyMode: StudyMode; onStudyModeChange: (mode: StudyMode) => void }) {
  const { t } = useLanguage();
  const modes = [
    ["theory", BookOpen, t("Lý thuyết", "Theory")],
    ["practice", ClipboardList, t("Bài tập", "Practice")],
    ["simulation", FlaskConical, t("Mô phỏng", "Labs")]
  ] as const;
  return <div className="study-modes" role="group" aria-label={t("Cách học", "Study mode")}>
    {modes.map(([value, Icon, label]) => <button key={value} aria-pressed={value === studyMode} onClick={() => onStudyModeChange(value)}>
      <Icon size={17}/>{label}
    </button>)}
  </div>;
}
