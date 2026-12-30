import React from "react";
import {
  CheckCircle2,
  ChevronDown,
  ClipboardCheck,
  Lightbulb,
  PanelLeftClose,
  PanelLeftOpen,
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
      className="study-reader"
    >
      <div className="study-read-tools">
        {hasToc && desktopTocCollapsed && !splitPracticeLab && (
          <button className="study-restore" onClick={() => onSetDesktopTocCollapsed(false)}>
            <PanelLeftOpen size={16}/> Mục lục
          </button>
        )}
        {!splitPracticeLab && <><progress aria-label="Tiến độ đọc" value={readingProgress} max={100}/><span>{readingProgress}%</span></>}
        <button aria-pressed={readerScale === "large"} onClick={onToggleReaderScale}>
          <Type size={16}/>{readerScale === "large" ? "Chữ lớn" : "Cỡ chữ"}
        </button>
        <button aria-pressed={isBookmarked} onClick={onToggleBookmark}>
          <Star size={16} fill={isBookmarked ? "#ffbf31" : "none"}/>{isBookmarked ? "Đã lưu" : "Lưu bài"}
        </button>
      </div>

      {/* 2-Column Sagedawn Layout: Left Sticky Collapsible Section Pills + Right Reading Canvas */}
      <div className={`grid gap-6 items-start ${showDesktopToc ? "lg:grid-cols-12" : ""}`}>
        {hasToc && (
          <aside
            className={`${
              showDesktopToc
                ? "lg:col-span-4 xl:col-span-3 lg:sticky lg:top-16 lg:max-h-[calc(100vh-88px)] lg:flex lg:flex-col"
                : "lg:hidden"
            } study-toc space-y-2.5 min-w-0`}
          >
            <button
              type="button"
              aria-expanded={mobileTocOpen}
              onClick={onToggleMobileToc}
              className="lg:hidden w-full flex items-center justify-between gap-2 px-2 py-1.5 rounded-xl text-left text-xs font-extrabold text-indigo-800 hover:bg-white/80 transition-colors"
            >
              <span className="flex items-center gap-2 min-w-0">
                <span>Mục lục và ghi chú</span>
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
                {tocItems.map((item) => {
                  const isActive = activeTocSlug === item.id;
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => {
                        const target = document.getElementById(item.id);
                        if (target instanceof HTMLDetailsElement) target.open = true;
                        onSelectTocSlug(item.id);
                        onCloseMobileToc();
                        requestAnimationFrame(() => {
                          requestAnimationFrame(() => {
                            target?.scrollIntoView({ behavior: "smooth", block: "start" });
                          });
                        });
                      }}
                      aria-current={isActive ? "location" : undefined}
                      className="study-toc-item"
                    >
                      <MathText text={item.label} inline />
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
          className={`${showDesktopToc ? "lg:col-span-8 xl:col-span-9" : "w-full max-w-[880px] mx-auto"} space-y-4 min-w-0`}
        >
          {/* Formula Highlights Grid */}
          {splitData.formulaHighlights.length > 0 && (
            <details id="core-formulas" className="study-formulas scroll-mt-24">
              <summary><Star size={17} fill="#ffbf31"/> Công thức trọng tâm ({splitData.formulaHighlights.length}) <ChevronDown size={18}/></summary>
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
            </details>
          )}

          {/* Core Student Markdown */}
          <div className="study-text min-w-0">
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
