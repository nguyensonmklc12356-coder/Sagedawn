import { ArrowUpRight, FlaskConical } from "lucide-react";
import type { BookSeries, GradeFilter, StudyMode, SubjectId, SubjectSummary } from "../types";
import { useLanguage } from "../context/LanguageContext";
import { GradePicker, ModePicker, subjectIds, useStudyNames } from "./lesson/StudyControls";

interface SubjectViewProps {
  subjects: SubjectSummary[];
  loading: boolean;
  selectedSubject: SubjectId;
  studyMode: StudyMode;
  grade: GradeFilter;
  book: BookSeries;
  onSelectSubject: (id: SubjectId) => void;
  onStudyModeChange: (mode: StudyMode) => void;
  onGradeChange: (g: GradeFilter) => void;
  onBookChange: (b: BookSeries) => void;
  onEnterStudy: (overrideSubject?: SubjectId) => void;
  onOpenSandbox?: () => void;
  onBack: () => void;
}

export function SubjectView(props: SubjectViewProps) {
  const { t } = useLanguage();
  const names = useStudyNames();
  const { subjects, loading, studyMode, onEnterStudy, onOpenSandbox } = props;
  return <div className="dawn-wrap study-page">
    <section className="study-hero">
      <img src="/dawn-study.webp" width="2172" height="724" alt="" />
      <div>
        <h1>{t("Hôm nay bạn", "What will you")}<br/><em>{t("học gì?", "study today?")}</em></h1>
        <GradePicker {...props}/>
      </div>
    </section>
    <div className="study-row study-pick">
      <h2>{t("Chọn môn học", "Pick a subject")}</h2>
      <ModePicker {...props}/>
    </div>
    <div className="dawn-trio" aria-busy={loading}>
      {subjectIds.map(id => {
        const data = subjects.find(s => s.id === id);
        const count = studyMode === "simulation" ? data?.lab_lessons : data?.total_lessons;
        return <button key={id} className={"dawn-subject dawn-" + id} onClick={() => onEnterStudy(id)}>
          <span className="dawn-still" aria-hidden="true"/>
          <span className="dawn-subject-copy">
            <strong>{names[id]}</strong>
            <span>{loading ? "…" : count === undefined ? t("Xem bài học", "View lessons") :
              count + (studyMode === "simulation" ? t(" mô phỏng", " labs") : t(" bài học", " lessons"))}</span>
            <span className="dawn-round"><ArrowUpRight size={19}/></span>
          </span>
          {!!data?.completed_lessons && studyMode !== "simulation" &&
            <progress className="study-progress" value={data.completed_lessons} max={data.total_lessons} aria-label={t("Đã học", "Completed")}/>}
        </button>;
      })}
    </div>
    {studyMode === "simulation" && onOpenSandbox && <button className="study-link" onClick={onOpenSandbox}><FlaskConical size={18}/>{t("Mở phòng thí nghiệm tự do", "Open sandbox")}</button>}
  </div>;
}
