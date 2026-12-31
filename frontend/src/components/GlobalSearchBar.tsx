import React, { useEffect, useMemo, useRef, useState } from "react";
import {
  ArrowRight,
  BookOpen,
  Box,
  ClipboardCheck,
  Clock,
  FlaskConical,
  History,
  Search,
  Settings,
  Sparkles,
  Trash2,
  X,
} from "lucide-react";
import { searchGlobal } from "../api/client";
import { useLanguage } from "../context/LanguageContext";
import { SearchHitItem, WorkspaceLaunchMode } from "../types";
import { HighlightMatch, SIM_LABELS, SUBJECT_BADGE, normalizeVn } from "../utils/vnSearch";

const RECENT_STORAGE_KEY = "sagedawn_recent_searches";
const LEGACY_RECENT_STORAGE_KEY = "sagedown_recent_searches";

const FEATURED_SHORTCUTS = [
  { label: "Sóng điện từ 3D", query: "Sóng điện từ" },
  { label: "Đo tốc độ âm", query: "tốc độ truyền âm" },
  { label: "Con lắc lò xo", query: "Con lắc" },
  { label: "Pin điện hoá", query: "suất điện động" },
  { label: "Hình học 3D", query: "Hình học" },
];

interface BuiltinToolItem {
  id: string;
  title: string;
  subtitle: string;
  keywords: string;
  badge: string;
  icon: React.ReactNode;
  action: () => void;
}

interface GlobalSearchBarProps {
  value: string;
  onChange: (val: string) => void;
  isOverlayTopbar: boolean;
  onSubmitFullSearch: (query: string) => void;
  onOpenLesson: (lessonId: string, mode: WorkspaceLaunchMode) => void;
  onOpenSandbox: () => void;
  onOpenGeometry3D: () => void;
  onOpenPractice: () => void;
  onOpenSettings: () => void;
}

function readRecentSearches(): string[] {
  try {
    let raw = localStorage.getItem(RECENT_STORAGE_KEY);
    if (raw === null) {
      const legacy = localStorage.getItem(LEGACY_RECENT_STORAGE_KEY);
      if (legacy !== null) {
        localStorage.setItem(RECENT_STORAGE_KEY, legacy);
        localStorage.removeItem(LEGACY_RECENT_STORAGE_KEY);
        raw = legacy;
      }
    }
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed.filter((s) => typeof s === "string").slice(0, 5) : [];
  } catch {
    return [];
  }
}

function writeRecentSearch(term: string): string[] {
  const clean = term.trim();
  if (!clean) return readRecentSearches();
  const existing = readRecentSearches().filter(
    (item) => normalizeVn(item) !== normalizeVn(clean)
  );
  const next = [clean, ...existing].slice(0, 5);
  try {
    localStorage.setItem(RECENT_STORAGE_KEY, JSON.stringify(next));
  } catch {
    // ignore quota errors
  }
  return next;
}

export const GlobalSearchBar: React.FC<GlobalSearchBarProps> = ({
  value,
  onChange,
  isOverlayTopbar,
  onSubmitFullSearch,
  onOpenLesson,
  onOpenSandbox,
  onOpenGeometry3D,
  onOpenPractice,
  onOpenSettings,
}) => {
  const { t } = useLanguage();
  const containerRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const [isOpen, setIsOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<SearchHitItem[]>([]);
  const [totalMatches, setTotalMatches] = useState(0);
  const [activeIndex, setActiveIndex] = useState<number>(-1);
  const [recentTerms, setRecentTerms] = useState<string[]>(() => readRecentSearches());

  const builtinTools: BuiltinToolItem[] = useMemo(
    () => [
      {
        id: "tool-sandbox",
        title: "Xưởng Thí nghiệm Tương tác 2D/3D",
        subtitle: "Tự do lắp ghép mạch điện, sóng nước, chuẩn độ & lưu kịch bản",
        keywords: "xuong mo phong thi nghiem sandbox 2d 3d cong cu",
        badge: "Công cụ",
        icon: <FlaskConical className="w-4 h-4 text-indigo-600" />,
        action: onOpenSandbox,
      },
      {
        id: "tool-geom3d",
        title: "Giải Toán Hình học không gian 3D",
        subtitle: "Nhập đề bài tự nhiên -> dựng khối đa diện, thiết diện & tọa độ Oxyz",
        keywords: "toan hinh hoc 3d tu dien hinh chop thiet dien oxyz cong cu",
        badge: "3D AI",
        icon: <Box className="w-4 h-4 text-sky-600" />,
        action: onOpenGeometry3D,
      },
      {
        id: "tool-practice",
        title: "Phòng Luyện tập & Trắc nghiệm nhanh",
        subtitle: "260 câu trắc nghiệm kèm lời giải chi tiết",
        keywords: "luyen tap trac nghiem bai tap kiem tra de thi",
        badge: "Luyện tập",
        icon: <ClipboardCheck className="w-4 h-4 text-emerald-600" />,
        action: onOpenPractice,
      },
      {
        id: "tool-settings",
        title: "Đổi Khối lớp & Cài đặt hệ thống",
        subtitle: "Chuyển nhanh Lớp 10 / 11 / 12 · Chuẩn GDPT 2018",
        keywords: "cai dat khoi lop chuong trinh gdpt 2018",
        badge: "Cài đặt",
        icon: <Settings className="w-4 h-4 text-slate-600" />,
        action: onOpenSettings,
      },
    ],
    [onOpenSandbox, onOpenGeometry3D, onOpenPractice, onOpenSettings]
  );

  const matchedTools = useMemo(() => {
    const q = normalizeVn(value).trim();
    if (!q) return [];
    const tokens = q.split(/\s+/).filter(Boolean);
    return builtinTools.filter((tool) => {
      const hay = normalizeVn(`${tool.title} ${tool.keywords}`);
      return tokens.every((tok) => {
        const escaped = tok.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
        const pat =
          tok.length <= 2
            ? new RegExp(`(?:^|[^a-z0-9])${escaped}(?:$|[^a-z0-9])`)
            : new RegExp(`(?:^|[^a-z0-9])${escaped}`);
        return pat.test(hay);
      });
    });
  }, [value, builtinTools]);

  // Global keyboard shortcut: Ctrl+K / Cmd+K or "/" opens & focuses search
  useEffect(() => {
    const onGlobalKey = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement | null;
      const isEditable =
        target?.tagName === "INPUT" ||
        target?.tagName === "TEXTAREA" ||
        target?.isContentEditable;

      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        inputRef.current?.focus();
        inputRef.current?.select();
        setIsOpen(true);
      } else if (!isEditable && e.key === "/" && !e.ctrlKey && !e.metaKey) {
        e.preventDefault();
        inputRef.current?.focus();
        setIsOpen(true);
      }
    };
    window.addEventListener("keydown", onGlobalKey);
    return () => window.removeEventListener("keydown", onGlobalKey);
  }, []);

  // Outside click closes dropdown cleanly
  useEffect(() => {
    const onPointerDown = (e: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setIsOpen(false);
      }
    };
    document.addEventListener("mousedown", onPointerDown);
    return () => document.removeEventListener("mousedown", onPointerDown);
  }, []);

  // Debounced live API search across all subjects & grades
  useEffect(() => {
    if (!isOpen) return;
    const trimmed = value.trim();
    if (!trimmed) {
      setResults([]);
      setTotalMatches(0);
      setLoading(false);
      setActiveIndex(-1);
      return;
    }

    const controller = new AbortController();
    setLoading(true);
    const timer = window.setTimeout(async () => {
      try {
        const res = await searchGlobal(
          { q: trimmed, limit: 7 },
          controller.signal
        );
        setResults(res.results);
        setTotalMatches(res.total);
        setActiveIndex(-1);
      } catch (err) {
        if ((err as Error).name !== "AbortError") {
          setResults([]);
          setTotalMatches(0);
        }
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }, 150);

    return () => {
      window.clearTimeout(timer);
      controller.abort();
    };
  }, [value, isOpen]);

  const navigableCount = matchedTools.length + results.length;

  const commitRecentAndRun = (term: string, fn: () => void) => {
    if (term.trim()) {
      setRecentTerms(writeRecentSearch(term));
    }
    setIsOpen(false);
    fn();
  };

  const triggerSubmitFull = (term?: string) => {
    const query = (term ?? value).trim();
    if (query) {
      setRecentTerms(writeRecentSearch(query));
    }
    setIsOpen(false);
    onSubmitFullSearch(query);
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (!isOpen && (e.key === "ArrowDown" || e.key === "Enter")) {
      setIsOpen(true);
    }

    if (e.key === "ArrowDown") {
      if (navigableCount > 0) {
        e.preventDefault();
        setActiveIndex((prev) => (prev + 1) % navigableCount);
      }
    } else if (e.key === "ArrowUp") {
      if (navigableCount > 0) {
        e.preventDefault();
        setActiveIndex((prev) => (prev <= 0 ? navigableCount - 1 : prev - 1));
      }
    } else if (e.key === "Escape") {
      setIsOpen(false);
      inputRef.current?.blur();
    } else if (e.key === "Enter") {
      e.preventDefault();
      if (activeIndex >= 0 && activeIndex < matchedTools.length) {
        const tool = matchedTools[activeIndex];
        commitRecentAndRun(value, tool.action);
      } else if (
        activeIndex >= matchedTools.length &&
        activeIndex < matchedTools.length + results.length
      ) {
        const hit = results[activeIndex - matchedTools.length];
        commitRecentAndRun(value, () => onOpenLesson(hit.id, "lesson"));
      } else {
        triggerSubmitFull();
      }
    }
  };

  const clearRecent = (e: React.MouseEvent) => {
    e.stopPropagation();
    localStorage.removeItem(RECENT_STORAGE_KEY);
    setRecentTerms([]);
  };

  const trimmedValue = value.trim();

  return (
    <div ref={containerRef} className="relative flex-1 min-w-0 max-w-[460px]">
      <form
        onSubmit={(e) => {
          e.preventDefault();
          triggerSubmitFull();
        }}
        className="relative"
      >
        <Search
          className={`w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none ${
            isOverlayTopbar ? "text-slate-700" : "text-slate-400"
          }`}
        />
        <input
          ref={inputRef}
          type="text"
          role="combobox"
          aria-expanded={isOpen}
          aria-label="Tìm kiếm bài học, mô phỏng, công cụ"
          value={value}
          onFocus={() => setIsOpen(true)}
          onChange={(e) => {
            onChange(e.target.value);
            setIsOpen(true);
          }}
          onKeyDown={handleKeyDown}
          placeholder={t("Tìm kiếm bài học, mô phỏng, công cụ...", "Search lessons, labs, tools...")}
          className={`w-full pl-9 sm:pl-10 pr-9 sm:pr-20 py-2 rounded-full text-xs sm:text-[13px] font-medium focus:outline-none ${
            isOverlayTopbar
              ? "search-3d-glass text-[#0F2152] placeholder:text-slate-600"
              : "bg-slate-100 text-slate-900 placeholder:text-slate-500 border border-slate-200 focus:bg-white focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 transition-all"
          }`}
        />

        <div className="absolute right-2.5 top-1/2 -translate-y-1/2 flex items-center gap-1.5">
          {value ? (
            <button
              type="button"
              aria-label="Xóa từ khóa"
              onClick={() => {
                onChange("");
                setActiveIndex(-1);
                inputRef.current?.focus();
              }}
              className="w-5 h-5 rounded-full bg-slate-200/85 hover:bg-slate-300 text-slate-700 flex items-center justify-center transition-colors"
            >
              <X className="w-3 h-3" />
            </button>
          ) : (
            <kbd
              className={`hidden sm:inline-flex items-center px-1.5 py-0.5 rounded-md text-[10px] font-bold border ${
                isOverlayTopbar
                  ? "bg-white/90 border-white text-slate-700 shadow-[0_1.5px_0_#CBD5E1]"
                  : "bg-white border-slate-200 text-slate-500"
              }`}
            >
              Ctrl+K
            </kbd>
          )}
        </div>
      </form>

      {/* Spotlight Search Dropdown */}
      {isOpen && (
        <div
          role="listbox"
          className="fixed left-3 right-3 top-[calc(4rem+env(safe-area-inset-top))] sm:absolute sm:top-auto sm:left-0 sm:right-auto sm:mt-2 sm:w-[560px] max-w-none sm:max-w-[92vw] rounded-2xl bg-white border border-indigo-100 shadow-[0_22px_50px_rgba(15,23,42,0.22)] overflow-hidden z-50"
        >
          {/* Empty query state: Recent Searches + Featured Shortcuts */}
          {!trimmedValue ? (
            <div className="p-4 space-y-4">
              {recentTerms.length > 0 && (
                <div>
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-[11px] font-bold uppercase tracking-wide text-slate-400 flex items-center gap-1.5">
                      <History className="w-3.5 h-3.5" />
                      Tìm kiếm gần đây
                    </span>
                    <button
                      type="button"
                      onClick={clearRecent}
                      className="text-[11px] font-semibold text-slate-400 hover:text-rose-600 flex items-center gap-1"
                    >
                      <Trash2 className="w-3 h-3" />
                      Xóa
                    </button>
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {recentTerms.map((term) => (
                      <button
                        key={term}
                        type="button"
                        onClick={() => {
                          onChange(term);
                          inputRef.current?.focus();
                        }}
                        className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium bg-slate-100 hover:bg-indigo-50 hover:text-indigo-700 text-slate-700 transition-colors"
                      >
                        <Clock className="w-3 h-3 opacity-60" />
                        {term}
                      </button>
                    ))}
                  </div>
                </div>
              )}

              <div>
                <div className="text-[11px] font-bold uppercase tracking-wide text-slate-400 flex items-center gap-1.5 mb-2">
                  <Sparkles className="w-3.5 h-3.5 text-indigo-500" />
                  Gợi ý tìm nhanh
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {FEATURED_SHORTCUTS.map((chip) => (
                    <button
                      key={chip.label}
                      type="button"
                      onClick={() => {
                        onChange(chip.query);
                        inputRef.current?.focus();
                      }}
                      className="px-3 py-1.5 rounded-full text-xs font-semibold bg-indigo-50/90 hover:bg-indigo-100 text-indigo-700 border border-indigo-100 transition-colors"
                    >
                      {chip.label}
                    </button>
                  ))}
                </div>
              </div>

              <div className="pt-2 border-t border-slate-100 grid grid-cols-1 sm:grid-cols-2 gap-2">
                {builtinTools.slice(0, 2).map((tool) => (
                  <button
                    key={tool.id}
                    type="button"
                    onClick={() => commitRecentAndRun("", tool.action)}
                    className="flex items-center gap-2.5 p-2.5 rounded-xl border border-slate-100 hover:border-indigo-200 hover:bg-indigo-50/40 text-left transition-colors"
                  >
                    <div className="w-8 h-8 rounded-lg bg-indigo-50 flex items-center justify-center shrink-0">
                      {tool.icon}
                    </div>
                    <div className="min-w-0">
                      <div className="text-xs font-bold text-slate-800 truncate">{tool.title}</div>
                      <div className="text-[11px] text-slate-500 truncate">{tool.badge}</div>
                    </div>
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="max-h-[70vh] overflow-y-auto divide-y divide-slate-100">
              {/* Built-in Tool Matches */}
              {matchedTools.length > 0 && (
                <div className="p-2.5 bg-slate-50/60 space-y-1">
                  <div className="px-2 text-[10px] font-bold uppercase tracking-wider text-slate-400">
                    Công cụ &amp; Tính năng nhanh
                  </div>
                  {matchedTools.map((tool, idx) => {
                    const selected = activeIndex === idx;
                    return (
                      <button
                        key={tool.id}
                        type="button"
                        onMouseEnter={() => setActiveIndex(idx)}
                        onClick={() => commitRecentAndRun(trimmedValue, tool.action)}
                        className={`w-full flex items-center justify-between gap-3 px-3 py-2 rounded-xl text-left transition-colors ${
                          selected ? "bg-indigo-50 border border-indigo-200" : "hover:bg-white border border-transparent"
                        }`}
                      >
                        <div className="flex items-center gap-2.5 min-w-0">
                          <div className="w-8 h-8 rounded-lg bg-white border border-slate-200 flex items-center justify-center shrink-0">
                            {tool.icon}
                          </div>
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-slate-900 truncate">
                              <HighlightMatch text={tool.title} query={trimmedValue} />
                            </div>
                            <div className="text-[11px] text-slate-500 truncate">{tool.subtitle}</div>
                          </div>
                        </div>
                        <span className="shrink-0 px-2 py-0.5 rounded-full text-[10px] font-bold bg-indigo-100 text-indigo-700">
                          {tool.badge}
                        </span>
                      </button>
                    );
                  })}
                </div>
              )}

              {/* Lesson Matches Across All Subjects */}
              <div className="p-2.5 space-y-1.5">
                <div className="px-2 flex items-center justify-between">
                  <span className="text-[10px] font-bold uppercase tracking-wider text-slate-400">
                    Bài học &amp; Mô phỏng ({loading ? "Đang tìm..." : `${totalMatches} kết quả`})
                  </span>
                  {totalMatches > 0 && (
                    <button
                      type="button"
                      onClick={() => triggerSubmitFull()}
                      className="text-[11px] font-bold text-indigo-600 hover:text-indigo-800 inline-flex items-center gap-1"
                    >
                      Xem toàn bộ
                      <ArrowRight className="w-3 h-3" />
                    </button>
                  )}
                </div>

                {loading && results.length === 0 && (
                  <div className="px-3 py-5 text-center text-xs text-slate-500">
                    Đang tìm kiếm xuyên suốt Vật Lí, Toán, Hóa học...
                  </div>
                )}

                {!loading && results.length === 0 && matchedTools.length === 0 && (
                  <div className="px-3 py-6 text-center space-y-2">
                    <div className="text-xs font-semibold text-slate-700">
                      Không tìm thấy kết quả cho &ldquo;{trimmedValue}&rdquo;
                    </div>
                    <p className="text-[11px] text-slate-500">
                      Thử gõ từ khóa ngắn hơn (vd: &ldquo;song am&rdquo;, &ldquo;giao thoa&rdquo;, &ldquo;con lac&rdquo;, &ldquo;chuan do&rdquo;)
                    </p>
                  </div>
                )}

                {results.map((hit, idx) => {
                  const rowIdx = matchedTools.length + idx;
                  const selected = activeIndex === rowIdx;
                  const badge = SUBJECT_BADGE[hit.subject_id];
                  const simLabel = SIM_LABELS[hit.sim_type];

                  return (
                    <div
                      key={hit.id}
                      onMouseEnter={() => setActiveIndex(rowIdx)}
                      className={`rounded-xl p-2.5 transition-colors border ${
                        selected
                          ? "bg-indigo-50/75 border-indigo-200"
                          : "bg-white border-transparent hover:bg-slate-50"
                      }`}
                    >
                      <button
                        type="button"
                        onClick={() => commitRecentAndRun(trimmedValue, () => onOpenLesson(hit.id, "lesson"))}
                        className="w-full text-left"
                      >
                        <div className="flex items-center justify-between gap-2 flex-wrap">
                          <div className="flex items-center gap-1.5 flex-wrap">
                            <span
                              className={`px-2 py-0.5 rounded-full text-[10px] font-bold border ${badge.pillClass}`}
                            >
                              {badge.label} {hit.grade} · GDPT 2018
                            </span>
                            {simLabel && (
                              <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-50 text-amber-700 border border-amber-200">
                                {simLabel}
                              </span>
                            )}
                          </div>
                          <span className="text-[10px] text-slate-400 truncate max-w-[180px]">
                            {hit.chapter}
                          </span>
                        </div>

                        <div className="text-[13px] font-bold text-slate-900 mt-1">
                          <HighlightMatch text={hit.title} query={trimmedValue} />
                        </div>

                        {hit.snippet && (
                          <p className="text-[11px] text-slate-500 line-clamp-1 mt-0.5">
                            <HighlightMatch text={hit.snippet} query={trimmedValue} />
                          </p>
                        )}
                      </button>

                      {/* Direct Quick-Action Pills */}
                      <div className="mt-2 flex items-center gap-1.5 flex-wrap">
                        <button
                          type="button"
                          onClick={() => commitRecentAndRun(trimmedValue, () => onOpenLesson(hit.id, "lesson"))}
                          className="inline-flex items-center gap-1 px-2 py-1 rounded-lg text-[11px] font-semibold bg-slate-100 hover:bg-indigo-100 hover:text-indigo-800 text-slate-700 transition-colors"
                        >
                          <BookOpen className="w-3 h-3" />
                          Bài học
                        </button>
                        {hit.has_lab && (
                          <button
                            type="button"
                            onClick={() => commitRecentAndRun(trimmedValue, () => onOpenLesson(hit.id, "lab"))}
                            className="inline-flex items-center gap-1 px-2 py-1 rounded-lg text-[11px] font-semibold bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200/70 transition-colors"
                          >
                            <FlaskConical className="w-3 h-3" />
                            Mô phỏng
                          </button>
                        )}
                        {hit.quiz_count > 0 && (
                          <button
                            type="button"
                            onClick={() => commitRecentAndRun(trimmedValue, () => onOpenLesson(hit.id, "practice"))}
                            className="inline-flex items-center gap-1 px-2 py-1 rounded-lg text-[11px] font-semibold bg-emerald-50 hover:bg-emerald-100 text-emerald-800 border border-emerald-200/70 transition-colors"
                          >
                            <ClipboardCheck className="w-3 h-3" />
                            Trắc nghiệm ({hit.quiz_count})
                          </button>
                        )}
                      </div>
                    </div>
                  );
                })}
              </div>

              {/* Footer keyboard guide */}
              <div className="px-3.5 py-2 bg-slate-50 text-[10px] text-slate-500 flex flex-wrap items-center justify-between gap-1.5">
                <span>Dùng ↑↓ chọn · Enter mở nhanh hoặc xem tất cả · Esc đóng</span>
                {totalMatches > 0 && (
                  <button
                    type="button"
                    onClick={() => triggerSubmitFull()}
                    className="font-bold text-indigo-600 hover:underline"
                  >
                    Enter: {totalMatches} kết quả →
                  </button>
                )}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
