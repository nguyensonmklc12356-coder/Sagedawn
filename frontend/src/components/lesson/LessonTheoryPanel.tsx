import React from "react";
import {
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  ClipboardCheck,
  FlaskConical,
  Lightbulb,
  PanelLeftClose,
  PanelLeftOpen,
  Sparkles,
  Star,
  StickyNote,
  Type,
} from "lucide-react";
import type { LessonDetail, SgkExercise } from "../../types";
import type { SplitLessonData } from "../../utils/lessonParser";
import { MathText } from "../MathText";
import type { TocItem } from "./useLessonTheoryReader";

interface LessonTheoryPanelProps {
  lesson: LessonDetail;
  splitPracticeLab: boolean;
  splitData: SplitLessonData;
  featuredExamples: SgkExercise[];
  tocItems: TocItem[];
  activeTocSlug: string;
  onSelectTocSlug: (slug: string) => void;
  mobileTocOpen: boolean;
  onToggleMobileToc: () => void;
  onCloseMobileToc: () => void;
  desktopTocCollapsed: boolean;
  onSetDesktopTocCollapsed: (collapsed: boolean) => void;
  readingProgress: number;
  readerScale: "normal" | "large";
  onToggleReaderScale: () => void;
  theoryContentRef: React.RefObject<HTMLDivElement>;
  isBookmarked: boolean;
  onToggleBookmark: () => void;
  personalNote: string;
  noteSavedMsg: boolean;
  onSaveNote: (val: string) => void;
  revealedHints: Record<string, boolean>;
  revealedSolutions: Record<string, boolean>;
  onToggleHint: (key: string) => void;
  onToggleSolution: (key: string) => void;
  onLaunchLab: () => void;
  onGoToExercises: () => void;
  onTheoryClick: (e: React.MouseEvent<HTMLDivElement>) => void;
  onTheoryKeyDown: (e: React.KeyboardEvent<HTMLDivElement>) => void;
}

export const LessonTheoryPanel: React.FC<LessonTheoryPanelProps> = ({
  lesson,
  splitPracticeLab,
  splitData,
  featuredExamples,
  tocItems,
  activeTocSlug,
  onSelectTocSlug,
  mobileTocOpen,
  onToggleMobileToc,
  onCloseMobileToc,
  desktopTocCollapsed,
  onSetDesktopTocCollapsed,
  readingProgress,
  readerScale,
  onToggleReaderScale,
  theoryContentRef,
  isBookmarked,
  onToggleBookmark,
  personalNote,
  noteSavedMsg,
  onSaveNote,
  revealedHints,
  revealedSolutions,
  onToggleHint,
  onToggleSolution,
  onLaunchLab,
  onGoToExercises,
  onTheoryClick,
  onTheoryKeyDown,
}) => {
  const hasToc = tocItems.length >= 2;
  const showDesktopToc = hasToc && !desktopTocCollapsed && !splitPracticeLab;
  const theoryScaleCls =
    readerScale === "large"
      ? "text-[17px] sm:text-[18px] leading-[1.86] [&_.katex]:text-[1.06em]"
      : "text-[15px] sm:text-[15.5px] leading-[1.78]";

  return (
    <div
      onClick={onTheoryClick}
      onKeyDown={onTheoryKeyDown}
      className="max-w-6xl mx-auto py-1 space-y-5"
    >
      {/* Subtle Sticky Reading Progress Bar */}
      {!splitPracticeLab && (
        <div className="sticky top-0 z-20 -mx-1 px-1 pt-0.5 pb-1 bg-white/85 backdrop-blur-md rounded-b-xl">
          <div className="flex items-center justify-between gap-3 mb-1">
            <div className="flex items-center gap-2 min-w-0">
              {hasToc && desktopTocCollapsed && (
                <button
                  type="button"
                  onClick={() => onSetDesktopTocCollapsed(false)}
                  className="hidden lg:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-indigo-50 hover:bg-indigo-100 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 transition-colors shrink-0"
                >
                  <PanelLeftOpen className="w-3.5 h-3.5" />
                  Hiện mục lục ({tocItems.length})
                </button>
              )}
              <span className="text-[11px] font-semibold text-slate-500 truncate">
                Tiến độ đọc lý thuyết
              </span>
            </div>
            <span className="text-[11px] font-mono-num font-bold text-indigo-700 shrink-0">
              {readingProgress}%
            </span>
          </div>
          <div className="h-1.5 w-full rounded-full bg-indigo-100/90 overflow-hidden">
            <div
              className="h-full rounded-full bg-gradient-to-r from-[#4F46E5] via-[#3B82F6] to-[#0EA5E9] transition-[width] duration-150 ease-out"
              style={{ width: `${readingProgress}%` }}
            />
          </div>
        </div>
      )}

      {/* Sunlit Daylight Glass Hero Banner for Theory */}
      <div className="relative rounded-[22px] overflow-hidden bg-gradient-to-br from-[#F7FAFF] via-[#EEF4FF] to-[#E2EEFF] border border-indigo-100 p-4 sm:p-6 text-[#0F2152] shadow-sm">
        <svg
          viewBox="0 0 420 180"
          className="absolute right-0 inset-y-0 h-full w-auto pointer-events-none opacity-85 hidden sm:block"
          aria-hidden="true"
        >
          <line x1="120" y1="142" x2="395" y2="142" stroke="#93C5FD" strokeOpacity="0.65" strokeWidth="1.2" />
          <line x1="255" y1="22" x2="255" y2="160" stroke="#93C5FD" strokeOpacity="0.65" strokeWidth="1.2" />
          <path d="M135 128 Q195 36 255 92 T385 52" fill="none" stroke="#3B82F6" strokeWidth="2.4" />
          <path d="M110 156 Q240 132 395 148" fill="none" stroke="#06B6D4" strokeOpacity="0.55" strokeWidth="1.6" />
          <circle cx="255" cy="92" r="4.5" fill="#06B6D4" />
        </svg>

        <div className="relative z-10 flex flex-wrap items-center justify-between gap-4 min-w-0">
          <div className="space-y-1.5 max-w-2xl min-w-0">
            <div className="inline-flex items-center gap-1.5 px-3 py-0.5 rounded-full bg-white/90 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 shadow-2xs">
              <Sparkles className="w-3.5 h-3.5 text-amber-500" />
              Lý thuyết trọng tâm · {lesson.chapter}
            </div>
            <h2 className="font-display text-xl sm:text-2xl font-extrabold tracking-tight leading-snug text-[#0F2152]">
              {lesson.title}
            </h2>
            <p className="text-xs sm:text-[13px] text-slate-600 leading-relaxed line-clamp-2">
              {lesson.summary}
            </p>
          </div>

          <div className="flex items-center gap-2 shrink-0 flex-wrap">
            <button
              type="button"
              onClick={onToggleBookmark}
              aria-pressed={isBookmarked}
              title={isBookmarked ? "Bỏ đánh dấu bài học" : "Đánh dấu bài học yêu thích"}
              className={`inline-flex items-center gap-1 px-3 py-2 rounded-full border text-xs font-bold shadow-2xs transition-colors ${
                isBookmarked
                  ? "bg-amber-50 border-amber-300 text-amber-800"
                  : "bg-white hover:bg-amber-50 border-indigo-200 text-[#0F2152]"
              }`}
            >
              <Star className={`w-3.5 h-3.5 ${isBookmarked ? "fill-amber-400 text-amber-500" : "text-amber-500"}`} />
              {isBookmarked ? "Đã lưu" : "Đánh dấu"}
            </button>

            <button
              type="button"
              onClick={onToggleReaderScale}
              title="Đổi cỡ chữ đọc bài"
              className="inline-flex items-center gap-1 px-3 py-2 rounded-full bg-white hover:bg-indigo-50 border border-indigo-200 text-[#0F2152] text-xs font-bold shadow-2xs transition-colors"
            >
              <Type className="w-3.5 h-3.5 text-indigo-600" />
              {readerScale === "large" ? "Cỡ chữ: Lớn" : "Cỡ chữ: Chuẩn"}
            </button>

            {lesson.has_lab && (
              <button
                type="button"
                onClick={onLaunchLab}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-orange-500 hover:bg-orange-600 text-white text-xs font-bold shadow-md transition-all"
              >
                <FlaskConical className="w-3.5 h-3.5" />
                Mở Lab 2D/3D
              </button>
            )}
          </div>
        </div>
      </div>

      {/* 2-Column Sagedawn Layout: Left Sticky Collapsible Section Pills + Right Reading Canvas */}
      <div className={`grid gap-6 items-start ${showDesktopToc ? "lg:grid-cols-12" : ""}`}>
        {hasToc && (
          <aside
            className={`${
              showDesktopToc
                ? "lg:col-span-4 xl:col-span-3 lg:sticky lg:top-16 lg:max-h-[calc(100vh-88px)] lg:flex lg:flex-col"
                : "lg:hidden"
            } rounded-2xl bg-[#F5F7FF] border border-indigo-100 p-3 space-y-2.5 shadow-2xs min-w-0`}
          >
            <button
              type="button"
              aria-expanded={mobileTocOpen}
              onClick={onToggleMobileToc}
              className="lg:hidden w-full flex items-center justify-between gap-2 px-2 py-1.5 rounded-xl text-left text-xs font-extrabold text-indigo-800 hover:bg-white/80 transition-colors"
            >
              <span className="flex items-center gap-2 min-w-0">
                <span>Mục lục bài học ({tocItems.length} phần)</span>
                <span className="px-2 py-0.5 rounded-full bg-indigo-100 text-[10px] font-mono-num text-indigo-700">
                  {readingProgress}%
                </span>
              </span>
              <ChevronDown
                className={`w-4 h-4 text-indigo-600 shrink-0 transition-transform ${
                  mobileTocOpen ? "rotate-180" : ""
                }`}
              />
            </button>

            <div className="hidden lg:flex px-2 pt-0.5 items-center justify-between gap-2">
              <div className="flex items-center gap-1.5 text-[11px] font-extrabold uppercase tracking-wider text-indigo-700 min-w-0">
                <span className="truncate">Mục lục bài học</span>
                <span className="px-1.5 py-0.5 rounded-md bg-white border border-indigo-100 text-[10px] font-mono-num text-indigo-600 shrink-0">
                  {tocItems.length}
                </span>
              </div>
              <button
                type="button"
                onClick={() => onSetDesktopTocCollapsed(true)}
                title="Thu gọn mục lục để đọc toàn màn hình"
                className="p-1 rounded-lg text-slate-500 hover:text-indigo-700 hover:bg-white transition-colors shrink-0"
              >
                <PanelLeftClose className="w-3.5 h-3.5" />
              </button>
            </div>

            <div className={`${mobileTocOpen ? "block" : "hidden"} lg:flex lg:flex-col lg:min-h-0 space-y-2.5`}>
              <div className="flex flex-col gap-1 lg:overflow-y-auto lg:pr-0.5">
                {tocItems.map((item, idx) => {
                  const isActive = activeTocSlug === item.id;
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => {
                        onSelectTocSlug(item.id);
                        onCloseMobileToc();
                        requestAnimationFrame(() => {
                          requestAnimationFrame(() => {
                            document.getElementById(item.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
                          });
                        });
                      }}
                      className={`w-full flex items-center justify-between gap-2 px-3 py-2 rounded-xl text-left text-xs font-bold transition-all ${
                        isActive
                          ? "bg-gradient-to-r from-[#6D5DF6] via-[#5E72EB] to-[#4F6AF5] text-white shadow-[0_6px_16px_rgba(99,91,255,0.28)]"
                          : "text-slate-700 hover:bg-white hover:text-indigo-700"
                      }`}
                    >
                      <span className="flex items-center gap-2 min-w-0">
                        <span
                          className={`w-5 h-5 rounded-md flex items-center justify-center text-[10px] font-mono-num shrink-0 ${
                            isActive ? "bg-white/20 text-white" : "bg-indigo-100 text-indigo-700"
                          }`}
                        >
                          {idx + 1}
                        </span>
                        <span className="truncate">
                          <MathText text={item.label} inline className="!text-xs font-bold" />
                        </span>
                      </span>
                      <ChevronRight className={`w-3.5 h-3.5 shrink-0 ${isActive ? "text-white" : "text-slate-400"}`} />
                    </button>
                  );
                })}
              </div>

              <div className="pt-2 border-t border-indigo-100 space-y-2.5 shrink-0">
                <button
                  type="button"
                  onClick={() => {
                    onCloseMobileToc();
                    onGoToExercises();
                  }}
                  className="w-full py-2 px-3 rounded-xl bg-white hover:bg-indigo-50 border border-indigo-200 text-indigo-700 text-xs font-bold flex items-center justify-center gap-1.5 transition-colors"
                >
                  <ClipboardCheck className="w-3.5 h-3.5" />
                  Làm {lesson.exercises.length + lesson.quiz_questions.length} bài tập →
                </button>

                <div className="rounded-xl bg-white/90 border border-indigo-100 p-2.5 space-y-1.5">
                  <div className="flex items-center justify-between text-[11px] font-bold text-slate-700">
                    <span className="inline-flex items-center gap-1">
                      <StickyNote className="w-3.5 h-3.5 text-amber-500" />
                      Ghi chú cá nhân
                    </span>
                    {noteSavedMsg && <span className="text-[10px] text-emerald-600">Đã lưu</span>}
                  </div>
                  <textarea
                    value={personalNote}
                    onChange={(e) => onSaveNote(e.target.value)}
                    rows={3}
                    placeholder="Ghi công thức cần nhớ hoặc câu hỏi của bạn..."
                    className="w-full rounded-lg border border-slate-200 bg-slate-50/70 px-2.5 py-1.5 text-xs text-slate-800 placeholder:text-slate-400 focus:bg-white focus:border-indigo-300 focus:outline-none resize-y"
                  />
                </div>
              </div>
            </div>
          </aside>
        )}

        <div
          ref={theoryContentRef}
          className={`${showDesktopToc ? "lg:col-span-8 xl:col-span-9" : ""} space-y-6 min-w-0`}
        >
          {/* Formula Highlights Grid */}
          {splitData.formulaHighlights.length > 0 && (
            <div
              id="core-formulas"
              className="scroll-mt-24 rounded-2xl border border-indigo-100 bg-gradient-to-br from-[#F7F9FF] via-white to-sky-50/70 p-4 sm:p-5 space-y-3 shadow-2xs"
            >
              <div className="flex items-center gap-1.5 text-sm font-extrabold text-[#0F2152]">
                <Star className="w-4 h-4 text-indigo-600 fill-indigo-600/20" />
                Công thức Cốt lõi cần nhớ ({splitData.formulaHighlights.length})
              </div>
              <div
                className={`grid gap-3 ${
                  splitData.formulaHighlights.length === 1 ? "grid-cols-1" : "sm:grid-cols-2"
                }`}
              >
                {splitData.formulaHighlights.map((f) => (
                  <div
                    key={f.id}
                    className="rounded-xl bg-white border border-indigo-100 hover:border-indigo-300 px-3.5 py-3 shadow-2xs overflow-x-auto transition-colors"
                  >
                    <div
                      className="text-[12px] font-bold text-indigo-700 leading-snug line-clamp-2 mb-2 min-w-0"
                      title={f.label.replace(/\$/g, "")}
                    >
                      <MathText text={f.label} inline className="!text-[12px] font-bold text-indigo-700" />
                    </div>
                    <div className="text-slate-900">
                      <MathText text={`$$${f.tex}$$`} />
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Core Student Markdown */}
          <div className="rounded-2xl border border-indigo-100/80 bg-white p-4 sm:p-7 shadow-2xs min-w-0">
            <MathText text={splitData.studentTheoryMarkdown} className={theoryScaleCls} />
          </div>

          {/* Quick Illustrated Worked Examples inside Theory */}
          {featuredExamples.length > 0 && (
            <div id="quick-examples" className="scroll-mt-24 pt-2 space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2 min-w-0">
                <h3 className="font-display font-bold text-base text-[#0F2152] flex items-center gap-1.5">
                  <Lightbulb className="w-4 h-4 text-amber-500" />
                  Ví dụ &amp; Vận dụng nhanh (Gợi ý trước → Hướng dẫn giải)
                </h3>
                <button
                  type="button"
                  onClick={onGoToExercises}
                  className="text-xs font-bold text-indigo-600 hover:underline"
                >
                  Xem toàn bộ {lesson.exercises.length} bài tập →
                </button>
              </div>
              <div className="grid gap-3">
                {featuredExamples.map((ex) => {
                  const hintKey = `preview-hint-${ex.id}`;
                  const solKey = `preview-sol-${ex.id}`;
                  const showHint = !!revealedHints[hintKey];
                  const showSol = !!revealedSolutions[solKey];
                  const hintText =
                    ex.hint_markdown?.trim() ||
                    "Bước 1: Tóm tắt các đại lượng đề bài cho, đổi về đơn vị chuẩn SI rồi chọn công thức phù hợp trong phần Công thức Cốt lõi.";

                  return (
                    <div key={ex.id} className="rounded-2xl border border-indigo-100 bg-[#F8FAFF] p-4 sm:p-5 space-y-3 min-w-0">
                      <div>
                        <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-indigo-100/80 border border-indigo-200 text-indigo-700">
                          {ex.source_label}
                        </span>
                      </div>
                      <MathText text={ex.prompt_markdown} className={theoryScaleCls} />
                      <div className="flex flex-wrap gap-2">
                        <button
                          type="button"
                          onClick={() => onToggleHint(hintKey)}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-amber-300 bg-amber-50 hover:bg-amber-100 text-amber-800 text-xs font-semibold"
                        >
                          <Lightbulb className="w-3.5 h-3.5" />
                          {showHint ? "Ẩn gợi ý" : "1. Xem gợi ý"}
                        </button>

                        {showHint && (
                          <button
                            type="button"
                            onClick={() => onToggleSolution(solKey)}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-emerald-300 bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-xs font-semibold"
                          >
                            <CheckCircle2 className="w-3.5 h-3.5" />
                            {showSol ? "Ẩn hướng dẫn giải" : "2. Vẫn chưa làm được? Xem hướng dẫn giải"}
                          </button>
                        )}
                      </div>

                      {showHint && (
                        <div className="p-3.5 rounded-xl bg-amber-50/75 border border-amber-200 text-sm">
                          <div className="text-xs font-bold text-amber-800 mb-1">Gợi ý hướng suy nghĩ:</div>
                          <MathText text={hintText} className={readerScale === "large" ? "text-[15.5px]" : "text-[14px]"} />
                        </div>
                      )}

                      {showHint && showSol && (
                        <div className="p-3.5 rounded-xl bg-emerald-50/75 border border-emerald-200 text-sm">
                          <div className="text-xs font-bold text-emerald-800 mb-1">Hướng dẫn giải chi tiết:</div>
                          <MathText text={ex.solution_markdown} className={readerScale === "large" ? "text-[15.5px]" : "text-[14px]"} />
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
