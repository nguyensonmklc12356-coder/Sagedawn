import { useMemo } from "react";
import { ArrowRight, ArrowUpRight, BookOpen, ChevronRight, Compass, Flame, Play, Trophy } from "lucide-react";
import type { DashboardOut, GradeFilter, SubjectId, SubjectSummary, WorkspaceLaunchMode } from "../types";
import { useLanguage } from "../context/LanguageContext";
import { DawnBrand } from "./layout/DawnHeader";
import { PwaInstallPrompt } from "./PwaInstallPrompt";
import "./dawn.css";

interface WelcomeViewProps {
  grade: GradeFilter;
  onGradeChange: (grade: GradeFilter) => void;
  subjects: SubjectSummary[];
  dashboard?: DashboardOut | null;
  onStartExplore: () => void;
  onOpenYoungLab: () => void;
  onOpenExam: () => void;
  onOpenSubject: (subId: SubjectId) => void;
  onOpenLesson: (id: string, mode?: WorkspaceLaunchMode) => void;
  onOpenPractice: () => void;
  onOpenSandbox: () => void;
  onOpenCommunity: () => void;
  onOpenAchievements: () => void;
  onQuickGeometry3D: () => void;
  onSettings: () => void;
  onProfile: () => void;
  onStreak: () => void;
}

interface RecentLesson {
  id: string;
  title: string;
  mode?: WorkspaceLaunchMode;
  young?: boolean;
}

function readLastLesson(): RecentLesson | null {
  try {
    const cached = localStorage.getItem("sagedawn_last_lesson");
    if (!cached) return null;
    const item = JSON.parse(cached);
    return item?.id && item.title ? item : null;
  } catch {
    return null;
  }
}

const subjectsOrder: SubjectId[] = ["math", "physics", "chemistry"];

export function WelcomeView({
  grade, onGradeChange, subjects, dashboard, onStartExplore, onOpenYoungLab,
  onOpenExam, onOpenSubject, onOpenLesson, onOpenPractice, onOpenSandbox,
  onOpenCommunity, onOpenAchievements, onQuickGeometry3D, onSettings, onProfile, onStreak,
}: WelcomeViewProps) {
  const { t } = useLanguage();
  const last = useMemo(readLastLesson, []);
  const labels = { math: t("Toán học", "Math"), physics: t("Vật lí", "Physics"), chemistry: t("Hóa học", "Chemistry") };
  const labs = [
    { name: t("Con lắc lò xo", "Spring pendulum"), subject: labels.physics, art: "spring",
      open: () => onOpenLesson("phys-11-kntt-bai-01", "lab") },
    { name: t("Giao thoa khe Young", "Young’s double slit"), subject: labels.physics, art: "young", open: onOpenYoungLab },
    { name: t("Hình học không gian", "Solid geometry"), subject: labels.math, art: "solid", open: onQuickGeometry3D },
  ];
  const resume = () => {
    if (!last) return onOpenSandbox();
    if (last.young) return onOpenYoungLab();
    onOpenLesson(last.id, last.mode);
  };
  return (
    <div className="dawn-home">
      <section className="dawn-scene">
        <img className="dawn-landscape" alt="" src="/dawn-rooftop.webp" width="2172" height="724" />
        <div className="dawn-wrap">
          <div className="dawn-copy">
            <h1>{t("Để trí tò mò", "Let curiosity")}<br /><em>{t("dẫn lối.", "lead the way.")}</em></h1>
            <p>{last ? last.title : t("Tự tay làm thí nghiệm, khám phá quy luật và luyện tập Toán, Vật lí, Hóa học.", "Explore math, physics and chemistry through visual lessons and interactive experiments.")}</p>
            <div className="dawn-actions">
              <button className="dawn-primary" onClick={resume}>
                {last ? <Play size={17} /> : <Compass size={19} />}
                {last ? t("Học tiếp", "Resume") : t("Vào phòng lab", "Explore labs")}
              </button>
              <button className="dawn-secondary" onClick={last ? onOpenSandbox : onStartExplore}>
                {last ? t("Phòng lab", "Explore labs") : t("Xem bài học", "View lessons")}<ArrowRight size={18} />
              </button>
            </div>
          </div>
        </div>
      </section>

      <div className="dawn-wrap">
        <section className="dawn-section" id="dawn-subjects">
          <div className="dawn-heading">
            <h2>{t("Môn học của bạn", "Your subjects")}</h2>
            <div className="dawn-grades" role="group" aria-label={t("Chọn lớp", "Grade")}>
              {([10, 11, 12] as const).map(value =>
                <button key={value} aria-pressed={grade === value} onClick={() => onGradeChange(value)}>
                  {t("Lớp", "Grade")} {value}
                </button>)}
            </div>
          </div>
          <div className="dawn-trio">
            {subjectsOrder.map(id => {
              const subject = subjects.find(item => item.id === id);
              return <button className={"dawn-subject dawn-" + id} key={id} onClick={() => onOpenSubject(id)}>
                <span className="dawn-still" aria-hidden="true" />
                <span className="dawn-subject-copy">
                  <strong>{labels[id]}</strong>
                  <span>{subject ? subject.total_lessons + t(" bài học", " lessons") : t("Xem bài học", "View lessons")}</span>
                  <span className="dawn-round"><ArrowUpRight size={19} /></span>
                </span>
              </button>;
            })}
          </div>
        </section>

        <section className="dawn-section">
          <div className="dawn-heading">
            <h2>{t("Thí nghiệm nổi bật", "Featured labs")}</h2>
            <button className="dawn-link" onClick={onOpenSandbox}>{t("Xem tất cả", "All labs")} <ArrowRight size={17} /></button>
          </div>
          <div className="dawn-trio">
            {labs.map(lab => <button key={lab.art} onClick={lab.open} className="dawn-lab">
              <span className={"dawn-experiment dawn-" + lab.art} aria-hidden="true" />
              <span><small>{lab.subject} · {t("Lớp 11", "Grade 11")}</small><strong>{lab.name}</strong></span>
              <ChevronRight size={18} />
            </button>)}
          </div>
        </section>

        <section className="dawn-section dawn-tracker">
          <div>
            <h2>{t("Góc học tập", "Study space")}</h2>
            <button onClick={onStreak}><Flame size={17} />{dashboard?.streak.current_streak ?? 0} {t("ngày học liên tiếp", "day streak")}</button>
          </div>
          <button onClick={onOpenPractice}><BookOpen />{t("Luyện bài tập", "Practice")}<ChevronRight /></button>
          <button onClick={onOpenExam}><Play />{t("Thi thử", "Mock exams")}<ChevronRight /></button>
          <button onClick={onOpenAchievements}><Trophy />{t("Thành tích", "Achievements")}<ChevronRight /></button>
        </section>
        <footer className="dawn-footer">
          <a href="#dawn-top"><DawnBrand /></a>
          <button onClick={onOpenCommunity}>{t("Chợ học liệu", "Community")}</button>
          <button onClick={onProfile}>{t("Hồ sơ", "Profile")}</button>
          <button onClick={onSettings}>{t("Cài đặt", "Settings")}</button>
          <PwaInstallPrompt compact />
        </footer>
      </div>
    </div>
  );
}
