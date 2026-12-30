import { ArrowLeft } from "lucide-react";
import type { GradeFilter, SubjectId } from "../types";
import { GradePicker, subjectIds, useStudyNames } from "./lesson/StudyControls";
import { useLanguage } from "../context/LanguageContext";
import "./lesson/practice.css";

interface PracticeHubViewProps {
  subjectId: SubjectId;
  grade: GradeFilter;
  onGradeChange: (grade: GradeFilter) => void;
  onSubjectChange: (id: SubjectId) => void;
  onBack: () => void;
}

// Both entry points share LessonListView's chapter navigation and results.
export function PracticeHubView(props: PracticeHubViewProps) {
  const names = useStudyNames();
  const { t } = useLanguage();
  return <header className="practice-banner">
    <img alt="" src="/dawn-practice.webp" width="1500" height="500"/>
    <button className="study-back" onClick={props.onBack}><ArrowLeft size={16}/>{t("Các môn học", "Subjects")}</button>
    <h1>{t("Luyện tập", "Practice")} <em>{names[props.subjectId]}</em></h1>
    <div className="study-filters">
      <select aria-label={t("Đổi môn học", "Subject")} value={props.subjectId} onChange={e => props.onSubjectChange(e.target.value as SubjectId)}>
        {subjectIds.map(id => <option key={id} value={id}>{names[id]}</option>)}
      </select>
      <GradePicker {...props}/>
    </div>
  </header>;
}
