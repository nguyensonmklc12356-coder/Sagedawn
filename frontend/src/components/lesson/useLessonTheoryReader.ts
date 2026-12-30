import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import type { LessonDetail } from "../../types";
import { splitLessonContent } from "../../utils/lessonParser";
import type { FocusSection } from "./quizHelpers";

export interface TocItem {
  id: string;
  label: string;
}

export interface LightboxState {
  src: string;
  caption: string;
}

export function useLessonTheoryReader(
  lesson: LessonDetail,
  section: FocusSection,
  splitPracticeLab: boolean
) {
  const [activeTocSlug, setActiveTocSlug] = useState<string>("core-formulas");
  const [mobileTocOpen, setMobileTocOpen] = useState<boolean>(false);
  const [desktopTocCollapsed, setDesktopTocCollapsed] = useState<boolean>(false);
  const [readingProgress, setReadingProgress] = useState<number>(0);
  const [readerScale, setReaderScale] = useState<"normal" | "large">("normal");
  const [lightbox, setLightbox] = useState<LightboxState | null>(null);
  const [lightboxZoomed, setLightboxZoomed] = useState<boolean>(false);
  const theoryContentRef = useRef<HTMLDivElement | null>(null);

  const [isBookmarked, setIsBookmarked] = useState<boolean>(() => {
    try {
      const raw = localStorage.getItem("sagedawn_bookmarks");
      if (!raw) return false;
      const list = JSON.parse(raw) as string[];
      return Array.isArray(list) && list.includes(lesson.id);
    } catch {
      return false;
    }
  });

  const [personalNote, setPersonalNote] = useState<string>(() => {
    try {
      return localStorage.getItem(`sagedawn_notes_${lesson.id}`) || "";
    } catch {
      return "";
    }
  });
  const [noteSavedMsg, setNoteSavedMsg] = useState(false);

  const toggleBookmark = useCallback(() => {
    try {
      const raw = localStorage.getItem("sagedawn_bookmarks");
      const list: string[] = raw ? JSON.parse(raw) : [];
      const next = list.includes(lesson.id)
        ? list.filter((id) => id !== lesson.id)
        : [lesson.id, ...list];
      localStorage.setItem("sagedawn_bookmarks", JSON.stringify(next));
      setIsBookmarked(next.includes(lesson.id));
    } catch {
      setIsBookmarked((v) => !v);
    }
  }, [lesson.id]);

  const handleSaveNote = useCallback(
    (val: string) => {
      setPersonalNote(val);
      try {
        localStorage.setItem(`sagedawn_notes_${lesson.id}`, val);
        setNoteSavedMsg(true);
        window.setTimeout(() => setNoteSavedMsg(false), 1200);
      } catch {
        // ignore storage errors
      }
    },
    [lesson.id]
  );

  const splitData = useMemo(() => splitLessonContent(lesson), [lesson]);
  const featuredExamples = useMemo(() => lesson.exercises.slice(0, 2), [lesson.exercises]);
  const tocItems = useMemo<TocItem[]>(
    () => [
      ...(splitData.formulaHighlights.length > 0
        ? [{ id: "core-formulas", label: "Công thức trọng tâm" }]
        : []),
      ...splitData.studentSections.map((sec) => {
        const slug = sec.cleanHeading
          .toLowerCase()
          .replace(/[^a-z0-9\u00C0-\u1EF9]+/g, "-")
          .replace(/^-|-$/g, "");
        return { id: `sec-${slug}`, label: sec.cleanHeading };
      }),
      ...(featuredExamples.length > 0 ? [{ id: "quick-examples", label: "Ví dụ minh họa" }] : []),
    ],
    [splitData, featuredExamples.length]
  );

  useEffect(() => {
    if (tocItems.length > 0) {
      setActiveTocSlug((cur) => (tocItems.some((t) => t.id === cur) ? cur : tocItems[0].id));
    }
  }, [tocItems]);

  // Subtle reading progress bar + sticky TOC scroll spy in Theory tab
  useEffect(() => {
    if (section !== "theory" || splitPracticeLab) return;

    let rafId: number | null = null;
    const updateProgressAndToc = () => {
      rafId = null;
      const el = theoryContentRef.current;
      if (el) {
        const rect = el.getBoundingClientRect();
        const viewportH = window.innerHeight || 800;
        const totalScrollable = Math.max(1, rect.height - viewportH * 0.55);
        const scrolled = Math.max(0, 120 - rect.top);
        const pct = Math.min(100, Math.max(0, Math.round((scrolled / totalScrollable) * 100)));
        setReadingProgress(pct);
      }

      if (tocItems.length > 0) {
        const first = document.getElementById(tocItems[0].id);
        let currentId = first instanceof HTMLDetailsElement && !first.open
          ? tocItems[1]?.id ?? tocItems[0].id : tocItems[0].id;
        for (const item of tocItems) {
          const targetEl = document.getElementById(item.id);
          if (!targetEl || (targetEl instanceof HTMLDetailsElement && !targetEl.open)) continue;
          if (targetEl.getBoundingClientRect().top <= 165) {
            currentId = item.id;
          }
        }
        setActiveTocSlug((prev) => (prev === currentId ? prev : currentId));
      }
    };

    const onScroll = () => {
      if (rafId !== null) return;
      rafId = window.requestAnimationFrame(updateProgressAndToc);
    };

    updateProgressAndToc();
    const observer = typeof ResizeObserver === "undefined" ? null : new ResizeObserver(onScroll);
    if (theoryContentRef.current) observer?.observe(theoryContentRef.current);
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    return () => {
      observer?.disconnect();
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
      if (rafId !== null) window.cancelAnimationFrame(rafId);
    };
  }, [section, splitPracticeLab, tocItems]);

  // Lightbox ESC key + body scroll lock
  useEffect(() => {
    if (!lightbox) return;
    setLightboxZoomed(false);
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKeyDown = (ev: KeyboardEvent) => {
      if (ev.key === "Escape") {
        setLightbox(null);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener("keydown", onKeyDown);
    };
  }, [lightbox]);

  const openLightboxFromTarget = useCallback((target: EventTarget | null) => {
    if (!(target instanceof HTMLElement)) return;
    const trigger = target.closest<HTMLElement>("[data-lightbox-src]");
    if (!trigger) return;
    const src = trigger.getAttribute("data-lightbox-src");
    if (!src) return;
    const caption = trigger.getAttribute("data-lightbox-caption") || "";
    setLightbox({ src, caption });
  }, []);

  const handleTheoryClick = useCallback(
    (e: React.MouseEvent<HTMLDivElement>) => {
      openLightboxFromTarget(e.target);
    },
    [openLightboxFromTarget]
  );

  const handleTheoryKeyDown = useCallback(
    (e: React.KeyboardEvent<HTMLDivElement>) => {
      if (e.key !== "Enter" && e.key !== " ") return;
      const target = e.target;
      if (!(target instanceof HTMLElement)) return;
      if (target.closest("[data-lightbox-src]") && target.tagName !== "BUTTON") {
        e.preventDefault();
        openLightboxFromTarget(target);
      }
    },
    [openLightboxFromTarget]
  );

  const resetTheoryReader = useCallback(() => {
    setActiveTocSlug("core-formulas");
    setMobileTocOpen(false);
    setReadingProgress(0);
    setLightbox(null);
  }, []);

  return {
    splitData,
    featuredExamples,
    tocItems,
    activeTocSlug,
    setActiveTocSlug,
    mobileTocOpen,
    setMobileTocOpen,
    desktopTocCollapsed,
    setDesktopTocCollapsed,
    readingProgress,
    readerScale,
    setReaderScale,
    lightbox,
    setLightbox,
    lightboxZoomed,
    setLightboxZoomed,
    theoryContentRef,
    isBookmarked,
    toggleBookmark,
    personalNote,
    noteSavedMsg,
    handleSaveNote,
    handleTheoryClick,
    handleTheoryKeyDown,
    resetTheoryReader,
  };
}
