import React, { useMemo } from "react";
import katex from "katex";
import "katex/dist/katex.min.css";
import { resolveMediaUrl } from "../api/client";

interface MathTextProps {
  text: string;
  className?: string;
  inline?: boolean;
}

function renderKatex(tex: string, displayMode: boolean): string {
  try {
    return katex.renderToString(tex.trim(), {
      displayMode,
      throwOnError: false,
      strict: false,
    });
  } catch {
    return tex;
  }
}

function escapeHtml(str: string): string {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function isEscaped(str: string, idx: number): boolean {
  let slashes = 0;
  for (let k = idx - 1; k >= 0 && str[k] === "\\"; k--) {
    slashes++;
  }
  return slashes % 2 === 1;
}

function formatInlineMarkdown(line: string, inheritColor = false): string {
  if (!line) return "";

  const mathTokens: string[] = [];
  let tokenized = "";
  let i = 0;

  while (i < line.length) {
    const ch = line[i];

    // Preserve escaped dollar signs outside math as literal $
    if (ch === "\\" && i + 1 < line.length && line[i + 1] === "$") {
      tokenized += "$";
      i += 2;
      continue;
    }

    if (ch === "$" && line[i + 1] !== "$") {
      let end = i + 1;
      while (end < line.length) {
        if (line[end] === "$" && !isEscaped(line, end)) {
          break;
        }
        end++;
      }
      if (end < line.length && end > i + 1) {
        const tex = line.slice(i + 1, end);
        const idx = mathTokens.length;
        mathTokens.push(renderKatex(tex, false));
        tokenized += `@@IMATH_${idx}@@`;
        i = end + 1;
        continue;
      }
    }

    tokenized += ch;
    i++;
  }

  let safe = escapeHtml(tokenized);
  const strongCls = inheritColor ? "font-semibold" : "font-semibold text-[#0F2152]";
  safe = safe.replace(/\*\*([^*]+)\*\*/g, `<strong class="${strongCls}">$1</strong>`);
  safe = safe.replace(
    /\*([^\s*](?:[^*\n]*?[^\s*])?)\*/g,
    '<em class="italic opacity-90">$1</em>'
  );
  safe = safe.replace(
    /`([^`]+)`/g,
    '<code class="px-1.5 py-0.5 rounded-md bg-indigo-50/90 border border-indigo-100 text-indigo-900 font-mono text-[0.85em]">$1</code>'
  );

  return safe.replace(/@@IMATH_(\d+)@@/g, (_, idxStr) => mathTokens[Number(idxStr)] ?? "");
}

function parseTableRow(line: string): string[] {
  let s = line.trim();
  if (s.startsWith("|")) s = s.slice(1);
  if (s.endsWith("|") && !isEscaped(s, s.length - 1)) s = s.slice(0, -1);

  const cells: string[] = [];
  let current = "";
  let inMath = false;

  for (let idx = 0; idx < s.length; idx++) {
    const ch = s[idx];
    const escaped = isEscaped(s, idx);

    if (ch === "$" && !escaped) {
      inMath = !inMath;
      current += ch;
      continue;
    }

    if (ch === "|" && !inMath) {
      if (escaped) {
        current = current.slice(0, -1) + "|";
      } else {
        cells.push(current.trim());
        current = "";
      }
      continue;
    }

    current += ch;
  }

  cells.push(current.trim());
  return cells;
}

function parseTableAlignments(line: string): Array<"left" | "center" | "right"> | null {
  const trimmed = line.trim();
  if (!trimmed.includes("|")) return null;
  const cells = parseTableRow(trimmed);
  if (cells.length === 0 || !cells.every((c) => /^:?-{2,}:?$/.test(c))) return null;
  return cells.map((c) => {
    if (c.startsWith(":") && c.endsWith(":")) return "center";
    if (c.endsWith(":")) return "right";
    return "left";
  });
}

// Inline SVG icons (Lucide-compatible strokes) for static HTML rendering
const ICONS = {
  target:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/></svg>',
  book:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>',
  formula:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 7V4H6l6 8-6 8h12v-3"/></svg>',
  warning:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg>',
  tip:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/></svg>',
  example:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
  globe:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>',
  bookmark:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/></svg>',
  diagram:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/></svg>',
  zoomIn:
    '<svg viewBox="0 0 24 24" class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/><path d="M11 8v6"/><path d="M8 11h6"/></svg>',
};

interface CalloutTheme {
  defaultLabel: string;
  icon: string;
  cardCls: string;
  badgeCls: string;
  subtitleCls: string;
  bodyCls: string;
}

const CALLOUT_THEMES: Record<string, CalloutTheme> = {
  goal: {
    defaultLabel: "Mục tiêu",
    icon: ICONS.target,
    cardCls:
      "border border-emerald-200/90 border-l-4 border-l-emerald-500 bg-gradient-to-br from-emerald-50/90 via-teal-50/50 to-white shadow-[0_6px_20px_-12px_rgba(16,185,129,0.28)]",
    badgeCls: "bg-emerald-100/90 text-emerald-800 border border-emerald-200/90",
    subtitleCls: "text-emerald-900",
    bodyCls: "text-emerald-950/95",
  },
  definition: {
    defaultLabel: "Định nghĩa",
    icon: ICONS.book,
    cardCls:
      "border border-indigo-200/90 border-l-4 border-l-indigo-500 bg-gradient-to-br from-indigo-50/90 via-blue-50/50 to-white shadow-[0_6px_20px_-12px_rgba(79,70,229,0.24)]",
    badgeCls: "bg-indigo-100/90 text-indigo-800 border border-indigo-200/90",
    subtitleCls: "text-indigo-950",
    bodyCls: "text-slate-800",
  },
  formula: {
    defaultLabel: "Công thức trọng tâm",
    icon: ICONS.formula,
    cardCls:
      "border border-violet-200/95 border-l-4 border-l-violet-600 bg-gradient-to-br from-violet-50/90 via-indigo-50/55 to-white ring-1 ring-violet-200/50 shadow-[0_8px_24px_-10px_rgba(124,58,237,0.26)]",
    badgeCls: "bg-violet-100/95 text-violet-800 border border-violet-200",
    subtitleCls: "text-violet-950",
    bodyCls: "text-slate-800",
  },
  warning: {
    defaultLabel: "Bẫy & Sai lầm thường gặp",
    icon: ICONS.warning,
    cardCls:
      "border border-amber-200/95 border-l-4 border-l-rose-500 bg-gradient-to-br from-amber-50/95 via-rose-50/45 to-white shadow-[0_6px_20px_-12px_rgba(244,63,94,0.22)]",
    badgeCls: "bg-rose-100/90 text-rose-800 border border-rose-200/90",
    subtitleCls: "text-rose-950",
    bodyCls: "text-amber-950/95",
  },
  tip: {
    defaultLabel: "Mẹo giải nhanh",
    icon: ICONS.tip,
    cardCls:
      "border border-sky-200/95 border-l-4 border-l-sky-500 bg-gradient-to-br from-sky-50/95 via-cyan-50/55 to-white shadow-[0_6px_20px_-12px_rgba(14,165,233,0.24)]",
    badgeCls: "bg-sky-100/95 text-sky-800 border border-sky-200/90",
    subtitleCls: "text-sky-950",
    bodyCls: "text-slate-800",
  },
  example: {
    defaultLabel: "Ví dụ minh họa",
    icon: ICONS.example,
    cardCls:
      "border border-blue-200/90 border-l-4 border-l-blue-600 bg-gradient-to-br from-slate-50/95 via-blue-50/45 to-white shadow-[0_6px_20px_-12px_rgba(37,99,235,0.22)]",
    badgeCls: "bg-blue-100/90 text-blue-800 border border-blue-200/90",
    subtitleCls: "text-[#0F2152]",
    bodyCls: "text-slate-800",
  },
  realworld: {
    defaultLabel: "Ứng dụng thực tế",
    icon: ICONS.globe,
    cardCls:
      "border border-teal-200/90 border-l-4 border-l-teal-500 bg-gradient-to-br from-teal-50/90 via-cyan-50/55 to-white shadow-[0_6px_20px_-12px_rgba(20,184,166,0.24)]",
    badgeCls: "bg-teal-100/90 text-teal-800 border border-teal-200/90",
    subtitleCls: "text-teal-950",
    bodyCls: "text-slate-800",
  },
  remember: {
    defaultLabel: "Ghi nhớ",
    icon: ICONS.bookmark,
    cardCls:
      "border border-amber-200/95 border-l-4 border-l-amber-500 bg-gradient-to-br from-amber-50/90 via-yellow-50/50 to-white shadow-[0_6px_20px_-12px_rgba(245,158,11,0.24)]",
    badgeCls: "bg-amber-100/95 text-amber-900 border border-amber-300/80",
    subtitleCls: "text-amber-950",
    bodyCls: "text-amber-950/95",
  },
  default: {
    defaultLabel: "",
    icon: ICONS.book,
    cardCls:
      "border border-indigo-200/80 border-l-4 border-l-indigo-500 bg-gradient-to-br from-[#F6F8FF] to-white shadow-[0_4px_16px_-10px_rgba(79,70,229,0.18)]",
    badgeCls: "bg-indigo-100/85 text-indigo-800 border border-indigo-200/80",
    subtitleCls: "text-indigo-950",
    bodyCls: "text-slate-800",
  },
};

function classifyCalloutTag(rawTag: string): { key: keyof typeof CALLOUT_THEMES; label: string; subtitle: string } | null {
  const cleaned = rawTag.trim().replace(/:\s*$/, "").trim();
  const splitMatch = cleaned.match(/^([^:–—-]+?)\s*[:–—-]\s*(.+)$/);
  const base = (splitMatch ? splitMatch[1] : cleaned).trim();
  const subtitle = splitMatch ? splitMatch[2].trim() : "";
  const lower = base.toLowerCase();

  if (/mục tiêu/.test(lower)) {
    return { key: "goal", label: base || "Mục tiêu", subtitle };
  }
  if (/định nghĩa|khái niệm cốt lõi|khái niệm/.test(lower)) {
    return { key: "definition", label: base, subtitle };
  }
  if (/công thức trọng tâm|định l[íý]|hệ quả/.test(lower)) {
    return { key: "formula", label: base, subtitle };
  }
  if (/bẫy|sai lầm|lưu ý|chú ý|cẩn thận/.test(lower)) {
    return { key: "warning", label: base, subtitle };
  }
  if (/mẹo giải nhanh|tư duy giải nhanh|mẹo|bấm máy/.test(lower)) {
    return { key: "tip", label: base, subtitle };
  }
  if (/ví dụ minh họa|ví dụ mẫu|ví dụ/.test(lower)) {
    return { key: "example", label: base, subtitle };
  }
  if (/ứng dụng thực tế|em có biết|thực tế|mở rộng/.test(lower)) {
    return { key: "realworld", label: base, subtitle };
  }
  if (/ghi nhớ|em đã học|kết luận|tóm tắt/.test(lower)) {
    return { key: "remember", label: base, subtitle };
  }
  return null;
}

function renderDisplayMathBox(tex: string, compact: boolean): string {
  const marginCls = compact ? "my-2.5 first:mt-0 last:mb-0" : "my-4 first:mt-0 last:mb-0";
  return `<div class="${marginCls} max-w-full overflow-x-auto rounded-xl bg-gradient-to-r from-[#F6F9FF] via-[#F9FAFF] to-[#EEF5FF] border border-indigo-200/80 border-l-4 border-l-indigo-600 px-3.5 sm:px-4 py-2.5 sm:py-3 shadow-[0_4px_14px_-6px_rgba(59,130,246,0.18)] [&_.katex-display]:!m-0 [&_.katex-display]:!p-0 [&_.katex-display]:!border-0 [&_.katex-display]:!bg-none [&_.katex-display]:!bg-transparent [&_.katex-display]:!rounded-none [&_.katex-display]:!shadow-none">${renderKatex(
    tex,
    true
  )}</div>`;
}

function renderCalloutBlock(rawLines: string[], blockTokens: string[]): string {
  const lines = rawLines.map((l) => l.replace(/^[ \t]*>[ \t]?/, ""));
  const firstNonEmptyIdx = lines.findIndex((l) => l.trim().length > 0);
  if (firstNonEmptyIdx === -1) return "";

  const firstLineRaw = lines[firstNonEmptyIdx].trim();
  // Strip optional leading emoji decorators like 💡, ⚠️, 🎯, 📌, ⚡, 📝
  const firstLineNoEmoji = firstLineRaw
    .replace(/^(?:[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]\uFE0F?\s*)+/u, "")
    .trim();

  let themeKey: keyof typeof CALLOUT_THEMES = "default";
  let badgeLabel = "";
  let badgeSubtitle = "";
  const bodyLines = [...lines];

  // 1. Check bracketed tags: **[Mục tiêu]**, **[Định nghĩa]:**, [Mẹo giải nhanh] ...
  const bracketMatch = firstLineNoEmoji.match(
    /^(?:\*\*)?\[([^\]\n]+)\]\s*:?(?:\*\*)?\s*(?:[:\-–—]\s*)?([\s\S]*)$/
  );
  if (bracketMatch) {
    const classified = classifyCalloutTag(bracketMatch[1]);
    if (classified) {
      themeKey = classified.key;
      badgeLabel = classified.label;
      badgeSubtitle = classified.subtitle;
    } else {
      themeKey = "default";
      badgeLabel = bracketMatch[1].trim();
    }
    bodyLines[firstNonEmptyIdx] = bracketMatch[2].trim();
  } else {
    // 2. Check bold prefix tags: **Bẫy & Sai lầm thường gặp:** ..., **Lưu ý giảng dạy:** ...
    const boldPrefixMatch = firstLineNoEmoji.match(/^\*\*([^*\n]+?):?\*\*\s*:?\s*([\s\S]*)$/);
    if (boldPrefixMatch) {
      const classified = classifyCalloutTag(boldPrefixMatch[1]);
      if (classified) {
        themeKey = classified.key;
        badgeLabel = classified.label;
        badgeSubtitle = classified.subtitle;
        bodyLines[firstNonEmptyIdx] = boldPrefixMatch[2].trim();
      }
    } else {
      // 3. Fallback keyword heuristic on plain single-tag legacy blockquotes
      const joinedPreview = firstLineNoEmoji.slice(0, 80).toLowerCase();
      if (/bẫy|sai lầm|lưu ý|chú ý|cẩn thận/.test(joinedPreview)) {
        themeKey = "warning";
      } else if (/em có biết|thực tế|mở rộng|ứng dụng/.test(joinedPreview)) {
        themeKey = "realworld";
      } else if (/ghi nhớ|em đã học|kết luận/.test(joinedPreview)) {
        themeKey = "remember";
      }
    }
  }

  const theme = CALLOUT_THEMES[themeKey] ?? CALLOUT_THEMES.default;
  const headerHtml = badgeLabel
    ? `<div class="flex flex-wrap items-center gap-2 mb-2"><span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold tracking-wide ${theme.badgeCls}">${theme.icon}<span>${escapeHtml(
        badgeLabel
      )}</span></span>${
        badgeSubtitle
          ? `<span class="text-xs sm:text-[13px] font-bold ${theme.subtitleCls}">${formatInlineMarkdown(
              badgeSubtitle,
              true
            )}</span>`
          : ""
      }</div>`
    : "";

  const innerHtml = renderLinesToHtml(bodyLines, blockTokens, true);

  return `<blockquote class="${theme.cardCls} ${theme.bodyCls} px-4 py-3.5 rounded-2xl rounded-l-lg text-[0.96em] my-4 first:mt-0 last:mb-0 leading-relaxed">${headerHtml}<div class="space-y-2 [&>p]:my-0 [&>ul]:my-1.5 [&>ol]:my-1.5">${innerHtml}</div></blockquote>`;
}

function renderLinesToHtml(lines: string[], blockTokens: string[], inCallout: boolean): string {
  const htmlParts: string[] = [];
  let listType: "ul" | "ol" | null = null;
  let i = 0;

  const closeList = () => {
    if (listType) {
      htmlParts.push(listType === "ul" ? "</ul>" : "</ol>");
      listType = null;
    }
  };

  while (i < lines.length) {
    const rawLine = lines[i];
    const trimmed = rawLine.trim();

    if (!trimmed) {
      closeList();
      i++;
      continue;
    }

    // Visual Diagram Card: ![caption](url)
    const imgMatch = trimmed.match(/^!\[([^\]]*)\]\(([^)\s]+)\)$/);
    if (imgMatch) {
      closeList();
      const altText = imgMatch[1].trim();
      const rawUrl = imgMatch[2].trim();
      const isDiagram = rawUrl.startsWith("/diagrams/") && !rawUrl.includes("..");
      const isSafe =
        isDiagram ||
        (rawUrl.startsWith("/uploads/") && !rawUrl.includes("..")) ||
        rawUrl.startsWith("https://") ||
        rawUrl.startsWith("http://");

      if (isSafe) {
        const resolvedUrl = isDiagram ? rawUrl : resolveMediaUrl(rawUrl);
        const escapedUrl = escapeHtml(resolvedUrl);
        const escapedAlt = escapeHtml(altText);
        const isSvg = resolvedUrl.toLowerCase().split("?")[0].endsWith(".svg");
        const imgSizeCls = isSvg
          ? "w-full max-w-[740px] max-h-[430px] h-auto object-contain"
          : "max-h-[380px] w-auto max-w-full h-auto object-contain";

        const capHtml = altText
          ? `<figcaption class="px-4 py-2.5 border-t border-indigo-100/80 bg-white/95 text-xs sm:text-[13px] text-slate-600 text-center leading-relaxed">${formatInlineMarkdown(
              altText
            )}</figcaption>`
          : "";

        htmlParts.push(
          `<figure class="my-5 max-w-full rounded-2xl border border-indigo-200/80 bg-gradient-to-b from-white via-[#F9FBFF] to-[#F3F7FF] shadow-[0_8px_24px_-12px_rgba(49,62,130,0.16)] overflow-hidden">` +
            `<div class="flex items-center justify-between gap-2 px-3.5 py-2 border-b border-indigo-100/90 bg-white/95">` +
            `<span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/75 text-[11px] font-bold text-indigo-700">${ICONS.diagram}<span>Sơ đồ trực quan</span></span>` +
            `<button type="button" data-lightbox-src="${escapedUrl}" data-lightbox-caption="${escapedAlt}" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-white hover:bg-indigo-50 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 transition-colors cursor-pointer">${ICONS.zoomIn}<span>Phóng to</span></button>` +
            `</div>` +
            `<div role="button" tabindex="0" aria-label="Phóng to sơ đồ trực quan" data-lightbox-src="${escapedUrl}" data-lightbox-caption="${escapedAlt}" class="relative p-3 sm:p-5 flex items-center justify-center cursor-zoom-in group" style="background-color:#fafcff;background-image:radial-gradient(rgba(79,70,229,0.14) 1px,transparent 1px);background-size:16px 16px;">` +
            `<img src="${escapedUrl}" alt="${escapedAlt}" loading="lazy" class="${imgSizeCls} rounded-lg transition-transform duration-200 group-hover:scale-[1.01]" />` +
            `</div>` +
            `${capHtml}</figure>`
        );
      }
      i++;
      continue;
    }

    // Standalone display math block
    const blockMatch = trimmed.match(/^@@MATH_BLOCK_(\d+)@@$/);
    if (blockMatch) {
      closeList();
      htmlParts.push(blockTokens[Number(blockMatch[1])] ?? "");
      i++;
      continue;
    }

    // Multi-line Semantic Callout Card (> ...)
    if (!inCallout && /^>/.test(trimmed)) {
      closeList();
      const quoteLines: string[] = [];
      while (i < lines.length && /^\s*>/.test(lines[i])) {
        quoteLines.push(lines[i]);
        i++;
      }
      const renderedCallout = renderCalloutBlock(quoteLines, blockTokens);
      if (renderedCallout) {
        htmlParts.push(renderedCallout);
      }
      continue;
    }

    // Markdown Table detection (KaTeX-pipe-safe)
    if (trimmed.startsWith("|") && i + 1 < lines.length) {
      const alignments = parseTableAlignments(lines[i + 1]);
      if (alignments) {
        closeList();
        const headers = parseTableRow(trimmed);
        i += 2; // skip header & separator
        const rows: string[][] = [];
        while (i < lines.length && lines[i].trim().startsWith("|")) {
          rows.push(parseTableRow(lines[i]));
          i++;
        }

        const alignCls = (colIdx: number) => {
          const a = alignments[colIdx] || "left";
          return a === "center" ? "text-center" : a === "right" ? "text-right" : "text-left";
        };

        const thHtml = headers
          .map(
            (h, colIdx) =>
              `<th class="px-3.5 py-2.5 ${alignCls(
                colIdx
              )} text-[12px] sm:text-[12.5px] font-extrabold text-[#0F2152] tracking-wide leading-snug border-b border-indigo-200/80">${formatInlineMarkdown(
                h
              )}</th>`
          )
          .join("");

        const trHtml = rows
          .map(
            (r) =>
              `<tr class="border-b border-indigo-50/90 last:border-b-0 odd:bg-white even:bg-[#F8FAFF]/80 hover:bg-indigo-50/60 transition-colors">${r
                .map(
                  (cell, colIdx) =>
                    `<td class="px-3.5 py-2.5 ${alignCls(
                      colIdx
                    )} text-[12.5px] sm:text-[13.5px] text-slate-700 align-top leading-relaxed">${formatInlineMarkdown(
                      cell
                    )}</td>`
                )
                .join("")}</tr>`
          )
          .join("");

        htmlParts.push(
          `<div class="my-4 first:mt-0 last:mb-0 max-w-full overflow-x-auto rounded-2xl border border-indigo-200/80 bg-white shadow-[0_6px_20px_-10px_rgba(49,62,130,0.14)]"><table class="w-full border-collapse bg-white"><thead class="bg-gradient-to-r from-[#EEF3FF] via-[#F2F5FF] to-[#ECF4FF]"><tr>${thHtml}</tr></thead><tbody>${trHtml}</tbody></table></div>`
        );
        continue;
      }
    }

    if (trimmed === "---") {
      closeList();
      htmlParts.push(
        '<div class="my-6 flex items-center gap-3" aria-hidden="true"><div class="h-px flex-1 bg-gradient-to-r from-transparent via-indigo-200/85 to-indigo-100"></div><span class="w-1.5 h-1.5 rounded-full bg-indigo-300"></span><div class="h-px flex-1 bg-gradient-to-l from-transparent via-indigo-200/85 to-indigo-100"></div></div>'
      );
    } else if (trimmed.startsWith("#### ")) {
      closeList();
      htmlParts.push(
        `<h4 class="font-display text-[15px] sm:text-[15.5px] font-bold text-[#1E2E68] mt-5 first:mt-0 mb-2 flex items-center gap-2"><span class="w-1.5 h-1.5 rounded-full bg-indigo-500 shrink-0"></span><span class="leading-snug">${formatInlineMarkdown(
          trimmed.slice(5)
        )}</span></h4>`
      );
    } else if (trimmed.startsWith("### ")) {
      closeList();
      const rawHeading = trimmed.slice(4);
      const slug = rawHeading
        .toLowerCase()
        .replace(/[^a-z0-9\u00C0-\u1EF9]+/g, "-")
        .replace(/^-|-$/g, "");
      const numMatch = rawHeading.match(/^((?:\d+|[IVX]+))\.\s+(.+)$/i);
      if (numMatch) {
        const badgeNum = escapeHtml(numMatch[1].toUpperCase());
        const headingTitle = numMatch[2].trim();
        htmlParts.push(
          `<h3 id="sec-${slug}" class="scroll-mt-24 font-display text-[16.5px] sm:text-[18px] font-extrabold text-[#0F2152] mt-7 first:mt-0 mb-3 pb-2.5 border-b border-indigo-100 flex items-center gap-2.5"><span class="inline-flex items-center justify-center min-w-[28px] h-7 px-2 rounded-lg bg-gradient-to-br from-[#4F46E5] to-[#2563EB] text-white text-xs font-mono-num font-extrabold shadow-[0_3px_10px_rgba(79,70,229,0.28)] shrink-0">${badgeNum}</span><span class="leading-snug">${formatInlineMarkdown(
            headingTitle
          )}</span></h3>`
        );
      } else {
        htmlParts.push(
          `<h3 id="sec-${slug}" class="scroll-mt-24 font-display text-[16.5px] sm:text-[18px] font-extrabold text-[#0F2152] mt-7 first:mt-0 mb-3 pb-2.5 border-b border-indigo-100 flex items-center gap-2.5"><span class="w-1.5 h-5 rounded-full bg-gradient-to-b from-[#4F46E5] to-[#0EA5E9] shrink-0"></span><span class="leading-snug">${formatInlineMarkdown(
            rawHeading
          )}</span></h3>`
        );
      }
    } else if (trimmed.startsWith("## ")) {
      closeList();
      htmlParts.push(
        `<h2 class="font-display text-lg sm:text-xl font-extrabold text-[#0F2152] mt-6 first:mt-0 mb-2.5 tracking-tight">${formatInlineMarkdown(
          trimmed.slice(3)
        )}</h2>`
      );
    } else if (trimmed.startsWith("- ") || trimmed.startsWith("* ")) {
      if (listType !== "ul") {
        closeList();
        htmlParts.push(
          `<ul class="list-disc pl-5 space-y-2 my-3 first:mt-0 last:mb-0 ${
            inCallout ? "text-inherit" : "text-slate-700"
          } marker:text-indigo-500">`
        );
        listType = "ul";
      }
      htmlParts.push(`<li class="leading-relaxed pl-0.5">${formatInlineMarkdown(trimmed.slice(2))}</li>`);
    } else if (/^(\d+)\.\s+/.test(trimmed)) {
      const olMatch = trimmed.match(/^(\d+)\.\s+([\s\S]*)$/);
      const itemNum = olMatch ? Number(olMatch[1]) : 1;
      const itemText = olMatch ? olMatch[2] : trimmed;
      if (listType !== "ol") {
        closeList();
        const startAttr = itemNum > 1 ? ` start="${itemNum}"` : "";
        htmlParts.push(
          `<ol${startAttr} class="list-decimal pl-5 space-y-2 my-3 first:mt-0 last:mb-0 ${
            inCallout ? "text-inherit" : "text-slate-700"
          } marker:font-bold marker:text-indigo-600">`
        );
        listType = "ol";
      }
      htmlParts.push(
        `<li value="${itemNum}" class="leading-relaxed pl-0.5">${formatInlineMarkdown(itemText)}</li>`
      );
    } else {
      closeList();
      htmlParts.push(
        `<p class="leading-relaxed ${inCallout ? "text-inherit" : "text-slate-700"} my-2.5 first:mt-0 last:mb-0">${formatInlineMarkdown(
          trimmed
        )}</p>`
      );
    }
    i++;
  }

  closeList();
  return htmlParts.join("");
}

function renderMarkdownWithMath(input: string): string {
  if (!input) return "";

  const blockTokens: string[] = [];
  const withPlaceholders = input.replace(/\$\$([\s\S]+?)\$\$/g, (match, tex, offset, fullStr) => {
    const idx = blockTokens.length;
    const lastNl = fullStr.lastIndexOf("\n", offset - 1);
    const linePrefix = fullStr.slice(lastNl + 1, offset);
    const insideQuote = /^[ \t]*>/.test(linePrefix);

    const cleanedTex = String(tex)
      .split(/\r?\n/)
      .map((l) => l.replace(/^[ \t]*>[ \t]?/, ""))
      .join("\n")
      .trim();

    blockTokens.push(renderDisplayMathBox(cleanedTex, insideQuote));

    if (insideQuote) {
      const onlyQuotePrefix = /^[ \t]*>[ \t]*$/.test(linePrefix);
      const afterSlice = fullStr.slice(offset + match.length);
      const hasTrailingInline = /^[^\r\n]*\S/.test(afterSlice);
      const before = onlyQuotePrefix ? "" : "\n> ";
      const after = hasTrailingInline ? "\n> " : "";
      return `${before}@@MATH_BLOCK_${idx}@@${after}`;
    }

    return `\n@@MATH_BLOCK_${idx}@@\n`;
  });

  const lines = withPlaceholders.split(/\r?\n/);
  return renderLinesToHtml(lines, blockTokens, false);
}

const MATH_HTML_CACHE = new Map<string, string>();
const INLINE_HTML_CACHE = new Map<string, string>();
const MAX_MATH_CACHE = 500;

function renderMarkdownCached(input: string): string {
  if (!input) return "";
  const hit = MATH_HTML_CACHE.get(input);
  if (hit !== undefined) return hit;
  const rendered = renderMarkdownWithMath(input);
  if (MATH_HTML_CACHE.size >= MAX_MATH_CACHE) {
    const oldestKey = MATH_HTML_CACHE.keys().next().value;
    if (oldestKey !== undefined) MATH_HTML_CACHE.delete(oldestKey);
  }
  MATH_HTML_CACHE.set(input, rendered);
  return rendered;
}

function renderInlineCached(input: string): string {
  if (!input) return "";
  const hit = INLINE_HTML_CACHE.get(input);
  if (hit !== undefined) return hit;
  const rendered = formatInlineMarkdown(input, true);
  if (INLINE_HTML_CACHE.size >= MAX_MATH_CACHE) {
    const oldestKey = INLINE_HTML_CACHE.keys().next().value;
    if (oldestKey !== undefined) INLINE_HTML_CACHE.delete(oldestKey);
  }
  INLINE_HTML_CACHE.set(input, rendered);
  return rendered;
}

export const MathText: React.FC<MathTextProps> = React.memo(({ text, className = "", inline = false }) => {
  const html = useMemo(
    () => (inline ? renderInlineCached(text) : renderMarkdownCached(text)),
    [text, inline]
  );

  if (inline) {
    return (
      <span
        className={`inline break-words [&_.katex]:text-[1em] ${className}`}
        dangerouslySetInnerHTML={{ __html: html }}
      />
    );
  }

  return (
    <div
      className={`text-[15px] leading-[1.74] break-words min-w-0 max-w-full overflow-x-clip [&_.katex-display]:max-w-full [&_.katex-display]:overflow-x-auto ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
});
MathText.displayName = "MathText";
