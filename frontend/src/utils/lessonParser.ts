import { LessonDetail } from "../types";

export interface TheorySectionBlock {
  id: string;
  heading: string;
  cleanHeading: string;
  body: string;
  isTeacherObjective: boolean;
  isActivityOrWorksheet: boolean;
}

export interface FormulaCard {
  id: string;
  label: string;
  tex: string;
}

export interface SplitLessonData {
  studentTheoryMarkdown: string;
  teacherObjectivesMarkdown: string;
  teacherSections: TheorySectionBlock[];
  studentSections: TheorySectionBlock[];
  formulaHighlights: FormulaCard[];
}

function slugifyHeading(title: string): string {
  return title
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9\u00C0-\u1EF9]+/g, "-")
    .replace(/^-|-$/g, "");
}

function stripTeacherTags(heading: string): string {
  return heading
    .replace(/\s*[*_]*\((?:Giáo án|Hoạt động|PHT|Phiếu học tập|SGK|Chuẩn GDPT 2018|Bản mới|Trang\s*\d+)[^)]*\)[*_]*/gi, "")
    .replace(/(?:^|\s)[*_]+(?=\s|$)/g, " ")
    .trim();
}

function cleanStudentBody(body: string): string {
  // Remove teacher facilitation lines while keeping all physics content, images, tables, formulas
  const lines = body.split("\n");
  const filtered = lines.filter((line) => {
    const trimmed = line.trim();
    if (/^\*\*Hoạt động của (?:GV|giáo viên)/i.test(trimmed)) return false;
    if (/^\*\*Mục tiêu năng lực/i.test(trimmed)) return false;
    if (/^\*\*Phẩm chất:/i.test(trimmed)) return false;
    return true;
  });
  return filtered.join("\n").trim();
}

export function extractDisplayFormulas(markdown: string, limit = 6): FormulaCard[] {
  const results: FormulaCard[] = [];
  const seen = new Set<string>();
  const lines = markdown.split("\n");

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    const match = line.match(/^\$\$(.+)\$\$$/);
    if (!match) continue;
    const tex = match[1].trim();
    if (seen.has(tex) || tex.includes("\\begin{cases}") || tex.includes("\\begin{aligned}")) {
      continue;
    }
    seen.add(tex);

    let label = "Công thức trọng tâm";
    for (let j = i - 1; j >= Math.max(0, i - 3); j--) {
      const prev = lines[j].trim();
      if (!prev || prev === "---") continue;
      const cleaned = prev
        .replace(/^#+\s*/, "")
        .replace(/^>\s*/, "")
        .replace(/\*\*/g, "")
        .replace(/:\s*$/, "")
        .trim();
      if (cleaned.length >= 4 && cleaned.length <= 72 && !cleaned.startsWith("|") && !cleaned.startsWith("![")) {
        label = cleaned;
        break;
      }
    }

    results.push({
      id: `f-${results.length + 1}`,
      label,
      tex,
    });
    if (results.length >= limit) break;
  }

  return results;
}

export function splitLessonContent(lesson: LessonDetail): SplitLessonData {
  const md = lesson.theory_markdown || "";
  const matches = [...md.matchAll(/^###\s+(.+)$/gm)];

  if (matches.length === 0) {
    return {
      studentTheoryMarkdown: md,
      teacherObjectivesMarkdown: "",
      teacherSections: [],
      studentSections: [],
      formulaHighlights: extractDisplayFormulas(md),
    };
  }

  const preamble = md.slice(0, matches[0].index ?? 0).trim();
  const blocks: TheorySectionBlock[] = [];

  matches.forEach((m, idx) => {
    const heading = m[1].trim();
    const bodyStart = (m.index ?? 0) + m[0].length;
    const bodyEnd = idx + 1 < matches.length ? (matches[idx + 1].index ?? md.length) : md.length;
    const rawBody = md.slice(bodyStart, bodyEnd).replace(/^\s*---\s*$/gm, "").trim();
    const lowerHeading = heading.toLowerCase();

    const isTeacherObjective =
      lowerHeading.includes("mục tiêu bài học") ||
      lowerHeading.includes("mục tiêu bài thực hành") ||
      lowerHeading.includes("chuẩn gdpt");

    const isActivityOrWorksheet =
      lowerHeading.includes("phiếu học tập") ||
      lowerHeading.includes("pht") ||
      lowerHeading.includes("hoạt động") ||
      lowerHeading.includes("giải đáp") ||
      lowerHeading.includes("quy trình") ||
      lowerHeading.includes("phương án");

    blocks.push({
      id: `sec-${slugifyHeading(heading)}`,
      heading,
      cleanHeading: stripTeacherTags(heading),
      body: rawBody,
      isTeacherObjective,
      isActivityOrWorksheet,
    });
  });

  const objectiveBlocks = blocks.filter((b) => b.isTeacherObjective);
  const studentBlocks = blocks.filter((b) => !b.isTeacherObjective);

  const renumberedStudentBlocks = studentBlocks.map((b) => {
    const h = b.cleanHeading.trim();
    return {
      ...b,
      cleanHeading: h,
      body: cleanStudentBody(b.body),
    };
  });

  const studentMarkdownParts: string[] = [];
  if (preamble) studentMarkdownParts.push(preamble);
  renumberedStudentBlocks.forEach((b) => {
    studentMarkdownParts.push(`### ${b.cleanHeading}\n\n${b.body}`);
  });
  const studentTheoryMarkdown = studentMarkdownParts.join("\n\n---\n\n");

  return {
    studentTheoryMarkdown,
    teacherObjectivesMarkdown: objectiveBlocks.map((b) => `### ${b.heading}\n\n${b.body}`).join("\n\n"),
    teacherSections: blocks,
    studentSections: renumberedStudentBlocks,
    formulaHighlights: extractDisplayFormulas(studentTheoryMarkdown),
  };
}
