import React from "react";
import { SimType, SubjectId } from "../types";

export const SUBJECT_BADGE: Record<
  SubjectId,
  { label: string; pillClass: string; dotClass: string }
> = {
  physics: {
    label: "Vật Lí",
    pillClass: "bg-indigo-50 text-indigo-700 border-indigo-200",
    dotClass: "bg-indigo-500",
  },
  math: {
    label: "Toán Học",
    pillClass: "bg-sky-50 text-sky-700 border-sky-200",
    dotClass: "bg-sky-500",
  },
  chemistry: {
    label: "Hóa Học",
    pillClass: "bg-emerald-50 text-emerald-700 border-emerald-200",
    dotClass: "bg-emerald-500",
  },
};

export const SIM_LABELS: Record<SimType, string> = {
  geometry_3d: "Hình học 3D",
  cubic_func: "Khảo sát hàm số",
  spring_pendulum: "Con lắc 2D/3D",
  wave_interference: "Giao thoa sóng",
  em_wave: "Sóng điện từ 3D",
  sound_speed: "Đo tốc độ âm",
  sound_frequency: "Đo tần số âm",
  electric_field: "Điện trường 3D",
  dc_circuit: "Mạch điện & Pin",
  projectile_drag: "Ném xiên 2D",
  acid_base_titration: "Chuẩn độ pH",
  none: "",
};

/** Fold Vietnamese accents & lowercase so accent-free queries highlight original text accurately. */
export function normalizeVn(input: string): string {
  return (input || "")
    .replace(/đ/g, "d")
    .replace(/Đ/g, "D")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

/**
 * Render `text` with all accent-insensitive token matches highlighted cleanly.
 * Maps each character index in original text cleanly even when NFD decomposes accented glyphs.
 */
export function HighlightMatch({ text, query }: { text: string; query: string }) {
  const cleanQ = normalizeVn(query).trim();
  if (!cleanQ || !text) return <>{text}</>;

  const tokens = cleanQ.split(/\s+/).filter((t) => t.length >= 2);
  if (tokens.length === 0) return <>{text}</>;

  // Build char-by-char mapping from normalized string indices back to original indices
  const normChars: string[] = [];
  const origIndices: number[] = [];
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    const norm = normalizeVn(ch);
    for (let j = 0; j < norm.length; j++) {
      normChars.push(norm[j]);
      origIndices.push(i);
    }
  }
  const normStr = normChars.join("");

  const highlightMask = new Uint8Array(text.length);
  for (const tok of tokens) {
    let pos = 0;
    while ((pos = normStr.indexOf(tok, pos)) !== -1) {
      const prevChar = pos > 0 ? normStr[pos - 1] : " ";
      const nextChar = pos + tok.length < normStr.length ? normStr[pos + tok.length] : " ";
      const isAlphaNumBefore = /[a-z0-9]/.test(prevChar);
      const isAlphaNumAfter = /[a-z0-9]/.test(nextChar);
      // Avoid noisy partial matches inside unrelated words (especially short syllables)
      const validBoundary =
        tok.length <= 2 ? !isAlphaNumBefore && !isAlphaNumAfter : !isAlphaNumBefore;

      if (validBoundary) {
        const startOrig = origIndices[pos];
        const endOrig = origIndices[Math.min(pos + tok.length - 1, origIndices.length - 1)];
        for (let k = startOrig; k <= endOrig; k++) {
          highlightMask[k] = 1;
        }
      }
      pos += tok.length;
    }
  }

  const parts: React.ReactNode[] = [];
  let runStart = 0;
  let runMarked = highlightMask[0] === 1;
  for (let i = 1; i <= text.length; i++) {
    const curMarked = i < text.length ? highlightMask[i] === 1 : !runMarked;
    if (curMarked !== runMarked) {
      const slice = text.slice(runStart, i);
      parts.push(
        runMarked ? (
          <mark
            key={runStart}
            className="bg-amber-200/80 text-slate-950 rounded px-0.5 font-semibold"
          >
            {slice}
          </mark>
        ) : (
          <React.Fragment key={runStart}>{slice}</React.Fragment>
        )
      );
      runStart = i;
      runMarked = curMarked;
    }
  }
  return <>{parts}</>;
}
