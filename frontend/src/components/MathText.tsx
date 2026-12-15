import React, { useMemo } from "react";
import katex from "katex";
import "katex/dist/katex.min.css";
import { resolveMediaUrl } from "../api/client";

interface MathTextProps {
  text: string;
  className?: string;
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

function formatInlineMarkdown(line: string): string {
  const parts = line.split(/(\$[^$\n]+\$)/g);
  return parts
    .map((part) => {
      if (part.startsWith("$") && part.endsWith("$") && part.length >= 2) {
        return renderKatex(part.slice(1, -1), false);
      }
      let safe = escapeHtml(part);
      safe = safe.replace(/\*\*([^*]+)\*\*/g, '<strong class="font-semibold text-slate-900">$1</strong>');
      safe = safe.replace(/\*([^*]+)\*/g, '<em class="italic opacity-90">$1</em>');
      safe = safe.replace(
        /`([^`]+)`/g,
        '<code class="px-1.5 py-0.5 rounded bg-slate-100 text-slate-800 font-mono text-[0.85em]">$1</code>'
      );
      return safe;
    })
    .join("");
}

function parseTableRow(line: string): string[] {
  return line
    .trim()
    .replace(/^\|/, "")
    .replace(/\|$/, "")
    .split("|")
    .map((cell) => cell.trim());
}

function isTableSeparator(line: string): boolean {
  const trimmed = line.trim();
  if (!trimmed.includes("|")) return false;
  const cells = parseTableRow(trimmed);
  return cells.length > 0 && cells.every((c) => /^:?-{2,}:?$/.test(c));
}

function renderMarkdownWithMath(input: string): string {
  if (!input) return "";

  const blockTokens: string[] = [];
  const withPlaceholders = input.replace(/\$\$([\s\S]+?)\$\$/g, (_, tex) => {
    const idx = blockTokens.length;
    blockTokens.push(`<div class="max-w-full overflow-x-auto">${renderKatex(tex, true)}</div>`);
    return `\n@@MATH_BLOCK_${idx}@@\n`;
  });

  const lines = withPlaceholders.split(/\r?\n/);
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

    const imgMatch = trimmed.match(/^!\[([^\]]*)\]\(([^)\s]+)\)$/);
    if (imgMatch) {
      closeList();
      const altText = imgMatch[1].trim();
      const rawUrl = imgMatch[2].trim();
      const isSafe = rawUrl.startsWith("/uploads/") || rawUrl.startsWith("https://") || rawUrl.startsWith("http://");
      if (isSafe) {
        const resolvedUrl = resolveMediaUrl(rawUrl);
        const capHtml = altText
          ? `<figcaption class="mt-1.5 text-xs italic text-slate-500 text-center">${formatInlineMarkdown(altText)}</figcaption>`
          : "";
        htmlParts.push(
          `<figure class="my-3.5 max-w-full flex flex-col items-center rounded-xl border border-slate-200 bg-white p-3 shadow-2xs"><img src="${escapeHtml(
            resolvedUrl
          )}" alt="${escapeHtml(altText)}" loading="lazy" class="max-h-72 w-auto max-w-full h-auto object-contain rounded-lg" />${capHtml}</figure>`
        );
      }
      i++;
      continue;
    }

    const blockMatch = trimmed.match(/^@@MATH_BLOCK_(\d+)@@$/);
    if (blockMatch) {
      closeList();
      htmlParts.push(blockTokens[Number(blockMatch[1])]);
      i++;
      continue;
    }

    // Markdown Table detection
    if (trimmed.startsWith("|") && i + 1 < lines.length && isTableSeparator(lines[i + 1])) {
      closeList();
      const headers = parseTableRow(trimmed);
      i += 2; // skip header & separator
      const rows: string[][] = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) {
        rows.push(parseTableRow(lines[i]));
        i++;
      }
      const thHtml = headers
        .map(
          (h) =>
            `<th class="px-3 py-2 text-left text-xs font-bold text-slate-800 bg-slate-100 border-b border-slate-200">${formatInlineMarkdown(
              h
            )}</th>`
        )
        .join("");
      const trHtml = rows
        .map(
          (r) =>
            `<tr class="border-b border-slate-100 last:border-b-0">${r
              .map(
                (cell) =>
                  `<td class="px-3 py-2 text-xs sm:text-[13px] text-slate-700 align-top">${formatInlineMarkdown(
                    cell
                  )}</td>`
              )
              .join("")}</tr>`
        )
        .join("");
      htmlParts.push(
        `<div class="my-3 max-w-full overflow-x-auto rounded-xl border border-slate-200"><table class="w-full border-collapse bg-white"><thead><tr>${thHtml}</tr></thead><tbody>${trHtml}</tbody></table></div>`
      );
      continue;
    }

    if (trimmed === "---") {
      closeList();
      htmlParts.push('<hr class="my-4 border-slate-200" />');
    } else if (trimmed.startsWith("#### ")) {
      closeList();
      htmlParts.push(
        `<h4 class="font-display text-[14.5px] font-bold text-slate-800 mt-3.5 mb-1.5">${formatInlineMarkdown(
          trimmed.slice(5)
        )}</h4>`
      );
    } else if (trimmed.startsWith("### ")) {
      closeList();
      const rawHeading = trimmed.slice(4);
      const slug = rawHeading
        .toLowerCase()
        .replace(/[^a-z0-9\u00C0-\u1EF9]+/g, "-")
        .replace(/^-|-$/g, "");
      htmlParts.push(
        `<h3 id="sec-${slug}" class="scroll-mt-20 font-display text-base font-bold text-slate-900 mt-5 mb-2.5 pb-1.5 border-b border-slate-200">${formatInlineMarkdown(
          rawHeading
        )}</h3>`
      );
    } else if (trimmed.startsWith("## ")) {
      closeList();
      htmlParts.push(
        `<h2 class="font-display text-lg font-bold text-slate-900 mt-5 mb-2.5">${formatInlineMarkdown(
          trimmed.slice(3)
        )}</h2>`
      );
    } else if (trimmed.startsWith("> ")) {
      closeList();
      const quoteBody = trimmed.slice(2);
      const isWarning = /lưu ý|chú ý|cẩn thận/i.test(quoteBody);
      const isFact = /em có biết|thực tế|mở rộng|ứng dụng/i.test(quoteBody);
      const isSummary = /ghi nhớ|em đã học|kết luận/i.test(quoteBody);
      const boxCls = isWarning
        ? "border-l-4 border-amber-500 bg-amber-50/85 text-amber-950"
        : isFact
          ? "border-l-4 border-violet-500 bg-violet-50/80 text-indigo-950"
          : isSummary
            ? "border-l-4 border-emerald-500 bg-emerald-50/80 text-emerald-950"
            : "border-l-4 border-indigo-500 bg-indigo-50/75 text-slate-800";
      htmlParts.push(
        `<blockquote class="${boxCls} px-4 py-3 rounded-r-2xl text-[0.96em] shadow-2xs my-3.5 leading-relaxed">${formatInlineMarkdown(
          quoteBody
        )}</blockquote>`
      );
    } else if (trimmed.startsWith("- ") || trimmed.startsWith("* ")) {
      if (listType !== "ul") {
        closeList();
        htmlParts.push('<ul class="list-disc pl-5 space-y-1.5 my-2 text-slate-700">');
        listType = "ul";
      }
      htmlParts.push(`<li class="leading-relaxed">${formatInlineMarkdown(trimmed.slice(2))}</li>`);
    } else if (/^(\d+)\.\s+/.test(trimmed)) {
      const olMatch = trimmed.match(/^(\d+)\.\s+([\s\S]*)$/);
      const itemNum = olMatch ? Number(olMatch[1]) : 1;
      const itemText = olMatch ? olMatch[2] : trimmed;
      if (listType !== "ol") {
        closeList();
        const startAttr = itemNum > 1 ? ` start="${itemNum}"` : "";
        htmlParts.push(`<ol${startAttr} class="list-decimal pl-5 space-y-1.5 my-2 text-slate-700">`);
        listType = "ol";
      }
      htmlParts.push(
        `<li value="${itemNum}" class="leading-relaxed">${formatInlineMarkdown(itemText)}</li>`
      );
    } else {
      closeList();
      htmlParts.push(`<p class="leading-relaxed text-slate-700 my-2">${formatInlineMarkdown(trimmed)}</p>`);
    }
    i++;
  }
  closeList();
  return htmlParts.join("");
}

const MATH_HTML_CACHE = new Map<string, string>();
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

export const MathText: React.FC<MathTextProps> = React.memo(({ text, className = "" }) => {
  const html = useMemo(() => renderMarkdownCached(text), [text]);
  return (
    <div
      className={`text-[15px] leading-[1.72] break-words min-w-0 max-w-full overflow-x-clip [&_.katex-display]:max-w-full [&_.katex-display]:overflow-x-auto ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
});
MathText.displayName = "MathText";
