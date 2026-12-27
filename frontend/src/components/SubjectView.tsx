import React from "react";
import {
  ArrowLeft,
  ArrowRight,
  Atom,
  BookOpen,
  Calculator,
  Check,
  CheckCircle2,
  FlaskConical,
  GraduationCap,
  Layers,
  Pencil,
} from "lucide-react";
import { BookSeries, GradeFilter, StudyMode, SubjectId, SubjectSummary } from "../types";
import { useLanguage } from "../context/LanguageContext";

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

const SUBJECT_META: Record<
  SubjectId,
  {
    shortName: string;
    icon: React.ReactNode;
    badgeBg: string;
    barColor: string;
    thumbImg: string;
    thumbWidth: number;
    thumbHeight: number;
    accentRing: string;
  }
> = {
  physics: {
    shortName: "Vật lí",
    icon: <Atom className="w-6 h-6 text-indigo-600" />,
    badgeBg: "bg-indigo-50 border-indigo-200 text-indigo-700",
    barColor: "bg-gradient-to-r from-[#4F46E5] to-[#38BDF8]",
    thumbImg: "/card-physics-glow.webp",
    thumbWidth: 768,
    thumbHeight: 768,
    accentRing: "ring-2 ring-indigo-500 border-indigo-400",
  },
  math: {
    shortName: "Toán học",
    icon: <Calculator className="w-6 h-6 text-blue-600" />,
    badgeBg: "bg-blue-50 border-blue-200 text-blue-700",
    barColor: "bg-gradient-to-r from-[#2563EB] to-[#38BDF8]",
    thumbImg: "/card-math-glow.webp",
    thumbWidth: 768,
    thumbHeight: 768,
    accentRing: "ring-2 ring-blue-500 border-blue-400",
  },
  chemistry: {
    shortName: "Hóa học",
    icon: <FlaskConical className="w-6 h-6 text-emerald-600" />,
    badgeBg: "bg-emerald-50 border-emerald-200 text-emerald-700",
    barColor: "bg-gradient-to-r from-[#059669] to-[#38BDF8]",
    thumbImg: "/card-chem-glow.webp",
    thumbWidth: 404,
    thumbHeight: 526,
    accentRing: "ring-2 ring-emerald-500 border-emerald-400",
  },
};

const BOOK_OPTIONS: { value: BookSeries; label: string }[] = [
  { value: "ALL", label: "Chuẩn GDPT 2018" },
];

const MODE_META: Record<
  StudyMode,
  { label: string; headline: string; cta: string; icon: React.ReactNode }
> = {
  theory: {
    label: "Lý thuyết",
    headline: "Chọn Môn học & Lớp để học Lý thuyết",
    cta: "Vào học Lý thuyết",
    icon: <BookOpen className="w-4 h-4" />,
  },
  practice: {
    label: "Bài tập",
    headline: "Chọn Môn học & Lớp để làm Bài tập",
    cta: "Vào làm Bài tập",
    icon: <Pencil className="w-4 h-4" />,
  },
  simulation: {
    label: "Mô phỏng",
    headline: "Chọn Môn học & Lớp để mở Mô phỏng 2D/3D",
    cta: "Vào phòng Mô phỏng",
    icon: <FlaskConical className="w-4 h-4" />,
  },
};

export const SubjectView: React.FC<SubjectViewProps> = ({
  subjects,
  loading,
  selectedSubject,
  studyMode,
  grade,
  book: _book,
  onSelectSubject,
  onStudyModeChange,
  onGradeChange,
  onBookChange: _onBookChange,
  onEnterStudy,
  onOpenSandbox,
  onBack,
}) => {
  const { t } = useLanguage();
  const modeInfo = MODE_META[studyMode];
  const orderedSubjects = React.useMemo(() => {
    const order: SubjectId[] = ["physics", "math", "chemistry"];
    return [...subjects].sort((a, b) => order.indexOf(a.id) - order.indexOf(b.id));
  }, [subjects]);

  const activeSubjectMeta = SUBJECT_META[selectedSubject];
  const gradeSummary = grade === "all" ? "Lớp 10–12" : `Lớp ${grade}`;
  const bookSummary = "Chuẩn GDPT 2018";

  return (
    <div className="max-w-6xl mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0">
      {/* Top Header + Mode Switcher */}
      <div className="glass-card-3d rounded-[24px] p-4 sm:p-6 flex flex-wrap items-center justify-between gap-3 min-w-0">
        <div className="space-y-1.5 min-w-0">
          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full pill-3d-glass text-xs font-bold text-[#0F2152]"
            >
              <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
              {t("Quay lại Trang chủ", "Back to Home")}
            </button>

            <div className="inline-flex flex-wrap items-center p-1 rounded-2xl sm:rounded-full bg-white/95 border border-indigo-100 shadow-2xs gap-1 max-w-full">
              {(["theory", "practice", "simulation"] as StudyMode[]).map((m) => {
                const active = studyMode === m;
                return (
                  <button
                    key={m}
                    type="button"
                    onClick={() => onStudyModeChange(m)}
                    className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold transition-all ${
                      active
                        ? "bg-gradient-to-r from-[#4F46E5] to-[#2563EB] text-white shadow-xs"
                        : "text-slate-700 hover:bg-indigo-50"
                    }`}
                  >
                    {MODE_META[m].icon}
                    {m === "theory" ? t("Lý thuyết", "Theory") : m === "practice" ? t("Bài tập", "Practice") : t("Mô phỏng", "Labs")}
                  </button>
                );
              })}
            </div>
          </div>

          <h1 className="font-display text-2xl sm:text-3xl font-extrabold text-[#0F2152] tracking-tight pt-1">
            {studyMode === "theory"
              ? t("Chọn Môn học & Lớp để học Lý thuyết", "Choose Subject & Grade for Theory")
              : studyMode === "practice"
              ? t("Chọn Môn học & Lớp để làm Bài tập", "Choose Subject & Grade for Practice")
              : t("Chọn Môn học & Lớp để mở Mô phỏng 2D/3D", "Choose Subject & Grade for 2D/3D Labs")}
          </h1>
          <p className="text-xs sm:text-sm text-slate-600 leading-relaxed max-w-3xl">
            Chọn nhanh <strong className="text-[#0F2152]">Môn học</strong> bên trên → <strong className="text-[#0F2152]">Khối lớp</strong> bên dưới theo chuẩn GDPT 2018. Khi đã vào trong, bạn có thể chuyển qua lại{" "}
            <span className="font-bold text-indigo-700">Lý thuyết ↔ Bài tập ↔ Mô phỏng</span> ngay lập tức mà không cần chọn lại.
          </p>
        </div>

        {studyMode === "simulation" && onOpenSandbox && (
          <button
            type="button"
            onClick={onOpenSandbox}
            className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white text-indigo-700 text-xs font-bold btn-3d-white shrink-0"
          >
            <FlaskConical className="w-3.5 h-3.5 text-violet-600" />
            Mở Xưởng Lab tự do
          </button>
        )}
      </div>

      {/* STEP 1 (TOP): CHOOSE SUBJECT */}
      <section className="space-y-3">
        <div className="flex items-center gap-2">
          <span className="w-6 h-6 rounded-full bg-gradient-to-r from-[#4F46E5] to-[#2563EB] text-white text-xs font-extrabold flex items-center justify-center shadow-xs">
            1
          </span>
          <h3 className="font-display text-base font-extrabold text-[#0F2152]">
            Chọn Môn học
          </h3>
          <span className="text-xs text-slate-500 font-medium">
            (Nhấn đúp vào thẻ môn để vào học ngay)
          </span>
        </div>

        {loading && orderedSubjects.length === 0 ? (
          <div className="grid md:grid-cols-3 gap-5">
            {[1, 2, 3].map((i) => (
              <div key={i} className="h-60 rounded-2xl glass-card-3d animate-pulse p-5" />
            ))}
          </div>
        ) : (
          <div className="grid md:grid-cols-3 gap-4">
            {orderedSubjects.map((sub) => {
              const meta = SUBJECT_META[sub.id];
              const isSelected = selectedSubject === sub.id;
              return (
                <button
                  key={sub.id}
                  type="button"
                  onClick={() => onSelectSubject(sub.id)}
                  onDoubleClick={() => onEnterStudy(sub.id)}
                  className={`group text-left rounded-2xl overflow-hidden flex flex-col justify-between course-card-3d p-2.5 min-w-0 w-full ${
                    isSelected ? meta.accentRing : ""
                  }`}
                >
                  <div className="relative h-28 w-full rounded-xl overflow-hidden bg-[#0E1638] shadow-[inset_0_2px_6px_rgba(0,0,0,0.45)]">
                    <img
                      src={meta.thumbImg}
                      alt={sub.name}
                      width={meta.thumbWidth}
                      height={meta.thumbHeight}
                      loading="lazy"
                      decoding="async"
                      className="w-full h-full object-cover opacity-95 group-hover:scale-105 transition-transform duration-300"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-[#0B1437]/45 via-transparent to-transparent pointer-events-none" />
                    <div className="absolute top-2.5 left-2.5 right-2.5 flex items-center justify-between gap-2">
                      <div className="w-9 h-9 rounded-xl bg-white/95 border border-white flex items-center justify-center shadow-sm">
                        {meta.icon}
                      </div>
                      {isSelected ? (
                        <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-indigo-600 text-white text-[11px] font-extrabold shadow-sm">
                          <Check className="w-3 h-3" />
                          Đang chọn
                        </span>
                      ) : (
                        <span className={`px-2.5 py-1 rounded-full text-[11px] font-bold border bg-white/95 ${meta.badgeBg}`}>
                          {sub.lab_lessons} Phòng Lab
                        </span>
                      )}
                    </div>
                  </div>

                  <div className="px-2 pt-3 pb-1 flex-1 flex flex-col justify-between gap-3">
                    <div>
                      <div className="flex items-center justify-between gap-2">
                        <h4 className="font-display text-lg font-extrabold text-[#0F2152]">
                          {sub.name}
                        </h4>
                        <span className="text-[11px] font-bold text-indigo-600">
                          {sub.total_lessons} bài
                        </span>
                      </div>
                      <p className="text-xs text-slate-600 mt-1 line-clamp-2 leading-relaxed">
                        {sub.tagline}
                      </p>
                    </div>

                    <div className="space-y-1.5 pt-2 border-t border-indigo-100/80">
                      <div className="flex items-center justify-between text-[11px] text-slate-600">
                        <span className="inline-flex items-center gap-1 font-semibold">
                          <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />
                          {sub.completed_lessons}/{sub.total_lessons} bài ({gradeSummary})
                        </span>
                        <span className="font-mono-num font-bold text-[#0F2152]">
                          {sub.progress_percent}%
                        </span>
                      </div>
                      <div className="w-full h-1.5 rounded-full bg-indigo-100/90 overflow-hidden">
                        <div
                          className={`h-full rounded-full transition-all duration-300 ${meta.barColor}`}
                          style={{ width: `${Math.max(4, sub.progress_percent)}%` }}
                        />
                      </div>
                    </div>
                  </div>
                </button>
              );
            })}
          </div>
        )}
      </section>

      {/* STEP 2 (BELOW): CHOOSE GRADE + BOOK SERIES + ENTER BUTTON */}
      <section className="glass-card-3d rounded-[24px] p-4 sm:p-5 space-y-4 min-w-0">
        <div className="flex items-center gap-2">
          <span className="w-6 h-6 rounded-full bg-gradient-to-r from-[#7C3AED] to-[#635BFF] text-white text-xs font-extrabold flex items-center justify-center shadow-xs">
            2
          </span>
          <h3 className="font-display text-base font-extrabold text-[#0F2152]">
            Chọn Khối lớp &amp; Bắt đầu học
          </h3>
        </div>

        <div className="grid lg:grid-cols-12 gap-4 items-center">
          <div className="lg:col-span-8 space-y-3.5">
            {/* Grade Row */}
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 text-xs font-extrabold text-slate-700 w-full sm:w-24 shrink-0">
                <GraduationCap className="w-4 h-4 text-indigo-600" />
                Khối lớp:
              </span>
              <div className="flex flex-wrap items-center gap-2">
                {([10, 11, 12, "all"] as GradeFilter[]).map((g) => {
                  const active = grade === g;
                  return (
                    <button
                      key={String(g)}
                      type="button"
                      onClick={() => onGradeChange(g)}
                      className={`px-4 py-2 rounded-full text-xs font-bold transition-all ${
                        active
                          ? "bg-gradient-to-r from-[#2563EB] to-[#4F46E5] text-white btn-3d-primary"
                          : "pill-3d-glass text-slate-700"
                      }`}
                    >
                      {g === "all" ? "Tất cả lớp (10–12)" : `Lớp ${g}`}
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Program Row */}
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 text-xs font-extrabold text-slate-700 w-full sm:w-24 shrink-0">
                <Layers className="w-4 h-4 text-violet-600" />
                Chương trình:
              </span>
              <div className="flex flex-wrap items-center gap-2">
                {BOOK_OPTIONS.map((b) => (
                  <span
                    key={b.value}
                    className="px-3.5 py-2 rounded-full text-xs font-bold bg-gradient-to-r from-[#7C3AED] to-[#635BFF] text-white btn-3d-primary"
                  >
                    {b.label}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {/* Summary & Big 1-Click Enter CTA */}
          <div className="lg:col-span-4 flex flex-col items-stretch lg:items-end justify-center gap-2.5 lg:border-l lg:border-indigo-100 lg:pl-5">
            <div className="text-xs text-slate-600 lg:text-right">
              Lựa chọn hiện tại:{" "}
              <span className="font-extrabold text-[#0F2152]">
                {activeSubjectMeta.shortName} · {gradeSummary} · {bookSummary}
              </span>
            </div>
            <button
              type="button"
              onClick={() => onEnterStudy()}
              className="w-full lg:w-auto inline-flex items-center justify-center gap-2 px-6 py-3 rounded-full bg-gradient-to-r from-[#7C3AED] via-[#635BFF] to-[#38BDF8] text-white text-sm font-extrabold btn-3d-primary"
            >
              {modeInfo.icon}
              {modeInfo.cta}
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      </section>
    </div>
  );
};
