import React, { useEffect, useRef, useState } from "react";
import {
  ArrowDown,
  ArrowLeft,
  ArrowUp,
  CheckCircle2,
  Eye,
  FileText,
  FlaskConical,
  Image as ImageIcon,
  Lock,
  Plus,
  Send,
  Sparkles,
  Trash2,
  Upload,
  Wand2,
  ZoomIn,
  ZoomOut,
} from "lucide-react";
import {
  extractExamWithAi,
  fetchSimulations,
  publishCommunityResource,
  resolveMediaUrl,
  uploadCommunityFile,
} from "../api/client";
import { useAuth } from "../context/AuthContext";
import {
  BookSeries,
  CommunityExamDraft,
  CommunityQuestionDraft,
  CommunityRemixOut,
  CommunityResourceDetailOut,
  CommunityResourceKind,
  ExamDifficulty,
  ExamQuestionType,
  ExamShortAnswerOptions,
  ExamType,
  SavedSimulation,
  SimType,
  SubjectId,
} from "../types";
import { MathText } from "./MathText";

interface SplitExamBuilderViewProps {
  initialRemix?: CommunityRemixOut | null;
  onBack: () => void;
  onPublished: (created: CommunityResourceDetailOut) => void;
  onOpenAuth: () => void;
}

const DEFAULT_CHAPTERS: Record<SubjectId, string> = {
  math: "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
  physics: "Chương I: Dao động",
  chemistry: "Chương I: Ester – Lipid",
};

const SIM_OPTIONS: { id: SimType; label: string; samplePreset: Record<string, unknown> }[] = [
  { id: "none", label: "Không gắn Lab", samplePreset: {} },
  {
    id: "cubic_func",
    label: "Hàm bậc ba & Tiếp tuyến (cubic_func)",
    samplePreset: { a: 1, b: -3, c: 0, d: 2, x0: 1 },
  },
  {
    id: "geometry_3d",
    label: "Hình học không gian 3D (geometry_3d)",
    samplePreset: { problemText: "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với đáy, SA = a." },
  },
  {
    id: "spring_pendulum",
    label: "Con lắc lò xo & Con lắc đơn (spring_pendulum)",
    samplePreset: { apparatus: "horizontal", k: 50, m: 0.5, amplitude: 0.1 },
  },
  {
    id: "wave_interference",
    label: "Sóng cơ & Giao thoa Young (wave_interference)",
    samplePreset: { mode: "young", slitAMm: 1.0, screenDM: 2.0, lightNm: 650 },
  },
  {
    id: "em_wave",
    label: "Sóng điện từ 3D (em_wave)",
    samplePreset: { viewDim: "3d", freq: 5.0 },
  },
  {
    id: "sound_speed",
    label: "Đo tốc độ truyền âm (sound_speed)",
    samplePreset: { freq: 440, speedOfSound: 340 },
  },
  {
    id: "sound_frequency",
    label: "Đo tần số sóng âm (sound_frequency)",
    samplePreset: { forkFreq: 440 },
  },
  {
    id: "electric_field",
    label: "Điện trường & Tụ điện (electric_field)",
    samplePreset: { mode: "uniform", U: 100, dCm: 5 },
  },
  {
    id: "dc_circuit",
    label: "Mạch điện một chiều (dc_circuit)",
    samplePreset: { mode: "source", emf: 12, rInt: 1, rExt: 5 },
  },
  {
    id: "projectile_drag",
    label: "Chuyển động ném xiên (projectile_drag)",
    samplePreset: { v0: 20, angle: 45, h0: 0 },
  },
  {
    id: "acid_base_titration",
    label: "Chuẩn độ Acid – Base (acid_base_titration)",
    samplePreset: { acidConc: 0.1, acidVol: 25, baseConc: 0.1, indicator: "phenolphthalein" },
  },
];

function newTempId(): string {
  return `tmp-${Math.random().toString(36).slice(2, 10)}`;
}

function makeStarterQuestion(
  qType: ExamQuestionType,
  sortOrder: number,
  subjectId: SubjectId
): CommunityQuestionDraft {
  const defaultChapter = DEFAULT_CHAPTERS[subjectId] || "Chuyên đề tổng hợp";
  if (qType === "true_false") {
    return {
      temp_id: newTempId(),
      sort_order: sortOrder,
      question_type: "true_false",
      part_number: 2,
      chapter: defaultChapter,
      difficulty: "medium",
      prompt_markdown: `Câu ${sortOrder}. Xét tính đúng/sai của các mệnh đề sau:`,
      options: ["a) Mệnh đề a", "b) Mệnh đề b", "c) Mệnh đề c", "d) Mệnh đề d"],
      correct_answer: { values: [true, true, false, false] },
      points: 1.0,
      explanation_markdown: "",
      lab_lesson_id: null,
      lab_sim_type: null,
      lab_preset_json: null,
    };
  }
  if (qType === "short_answer") {
    return {
      temp_id: newTempId(),
      sort_order: sortOrder,
      question_type: "short_answer",
      part_number: 3,
      chapter: defaultChapter,
      difficulty: "medium",
      prompt_markdown: `Câu ${sortOrder}. Tính giá trị biểu thức sau (làm tròn tối đa 4 ký tự):`,
      options: { unit: "", placeholder: "VD: 12,5" },
      correct_answer: { accepted: ["10", "10.0", "10,0"], numeric_value: 10, tolerance: 0.01 },
      points: subjectId === "math" ? 0.5 : 0.25,
      explanation_markdown: "",
      lab_lesson_id: null,
      lab_sim_type: null,
      lab_preset_json: null,
    };
  }
  return {
    temp_id: newTempId(),
    sort_order: sortOrder,
    question_type: "multiple_choice",
    part_number: 1,
    chapter: defaultChapter,
    difficulty: "easy",
    prompt_markdown: `Câu ${sortOrder}. Chọn phương án đúng:`,
    options: ["Phương án A", "Phương án B", "Phương án C", "Phương án D"],
    correct_answer: { index: 0 },
    points: 0.25,
    explanation_markdown: "",
    lab_lesson_id: null,
    lab_sim_type: null,
    lab_preset_json: null,
  };
}

function buildEmptyDraft(): CommunityExamDraft {
  return {
    title: "Đề luyện tập chuẩn GDPT 2018",
    description: "",
    subject_id: "math",
    grade: 12,
    book_series: "ALL",
    exam_type: "thptqg",
    duration_minutes: 50,
    questions: [
      makeStarterQuestion("multiple_choice", 1, "math"),
      makeStarterQuestion("true_false", 2, "math"),
      makeStarterQuestion("short_answer", 3, "math"),
    ],
  };
}

export const SplitExamBuilderView: React.FC<SplitExamBuilderViewProps> = ({
  initialRemix = null,
  onBack,
  onPublished,
  onOpenAuth,
}) => {
  const { user } = useAuth();
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const [mobilePane, setMobilePane] = useState<"source" | "editor">("editor");

  // Source file & raw text
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [sourceFileUrl, setSourceFileUrl] = useState<string | null>(
    initialRemix?.attachment_url ?? null
  );
  const [sourceFileName, setSourceFileName] = useState<string | null>(
    initialRemix?.attachment_name ?? null
  );
  const [sourceMimeType, setSourceMimeType] = useState<string | null>(
    initialRemix?.attachment_mime ?? null
  );
  const [rawText, setRawText] = useState("");
  const [showRawInput, setShowRawInput] = useState(false);
  const [imageZoom, setImageZoom] = useState(1);

  // Extraction state
  const [extractorSource, setExtractorSource] = useState<
    "gemini" | "local_parser" | "manual_fallback" | null
  >(null);
  const [warnings, setWarnings] = useState<string[]>([]);
  const [extracting, setExtracting] = useState(false);
  const [uploadingFile, setUploadingFile] = useState(false);

  // Resource & Draft metadata
  const [resourceKind, setResourceKind] = useState<CommunityResourceKind>("exam");
  const [chapter, setChapter] = useState(
    initialRemix?.exam_draft?.questions?.[0]?.chapter || DEFAULT_CHAPTERS.math
  );
  const [difficulty, setDifficulty] = useState<ExamDifficulty>("medium");
  const [tagsText, setTagsText] = useState("GDPT 2018, THPTQG");
  const [contentMarkdown, setContentMarkdown] = useState("");
  const [linkedSimId, setLinkedSimId] = useState<string>("");
  const [simulations, setSimulations] = useState<SavedSimulation[]>([]);

  const [draft, setDraft] = useState<CommunityExamDraft>(
    initialRemix?.exam_draft ?? buildEmptyDraft()
  );

  // Per-question preview / lab / json state
  const [previewIds, setPreviewIds] = useState<Record<string, boolean>>({});
  const [labOpenIds, setLabOpenIds] = useState<Record<string, boolean>>({});
  const [presetTextMap, setPresetTextMap] = useState<Record<string, string>>({});
  const [presetErrMap, setPresetErrMap] = useState<Record<string, string>>({});

  const [publishing, setPublishing] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [successMsg, setSuccessMsg] = useState<string | null>(null);

  useEffect(() => {
    if (initialRemix) {
      setDraft(initialRemix.exam_draft);
      setSourceFileUrl(initialRemix.attachment_url ?? null);
      setSourceFileName(initialRemix.attachment_name ?? null);
      setSourceMimeType(initialRemix.attachment_mime ?? null);
      const firstChap = initialRemix.exam_draft.questions[0]?.chapter;
      if (firstChap) setChapter(firstChap);
      const initJson: Record<string, string> = {};
      for (const q of initialRemix.exam_draft.questions) {
        if (q.lab_preset_json) {
          initJson[q.temp_id] = JSON.stringify(q.lab_preset_json, null, 2);
        }
      }
      setPresetTextMap(initJson);
    }
  }, [initialRemix]);

  useEffect(() => {
    fetchSimulations()
      .then((list) => setSimulations(list))
      .catch(() => setSimulations([]));
  }, []);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0] || null;
    setSelectedFile(file);
    setErrorMsg(null);
  };

  const handleUploadOnly = async () => {
    if (!user) {
      onOpenAuth();
      return;
    }
    if (!selectedFile) {
      setErrorMsg("Vui lòng chọn tệp PDF, ảnh hoặc văn bản trước khi tải lên.");
      return;
    }
    setUploadingFile(true);
    setErrorMsg(null);
    try {
      const stored = await uploadCommunityFile(selectedFile);
      setSourceFileUrl(stored.file_url);
      setSourceFileName(stored.file_name);
      setSourceMimeType(stored.mime_type);
      setSelectedFile(null);
      if (fileInputRef.current) fileInputRef.current.value = "";
      setSuccessMsg(`Đã tải lên ${stored.file_name} (${stored.storage_provider}).`);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải tệp lên");
    } finally {
      setUploadingFile(false);
    }
  };

  const handleExtract = async () => {
    if (!user) {
      onOpenAuth();
      return;
    }
    if (!selectedFile && !rawText.trim()) {
      setErrorMsg("Vui lòng chọn file đề thi (PDF/Ảnh/TXT) hoặc dán văn bản đề thi để bóc tách.");
      return;
    }
    setExtracting(true);
    setErrorMsg(null);
    setSuccessMsg(null);
    try {
      const res = await extractExamWithAi({
        file: selectedFile || undefined,
        raw_text: rawText.trim() || undefined,
        subject_id: draft.subject_id,
        grade: draft.grade,
        title: draft.title.trim() || undefined,
      });

      setExtractorSource(res.extractor_source);
      setWarnings(res.warnings || []);

      // Preserve existing uploaded file metadata when re-parsing pasted raw_text without a new file
      if (res.source_file_url) {
        setSourceFileUrl(res.source_file_url);
        setSourceFileName(res.source_file_name);
        setSourceMimeType(res.source_mime_type);
      }

      setDraft(res.draft);
      if (res.draft.questions[0]?.chapter) {
        setChapter(res.draft.questions[0].chapter);
      }
      setSelectedFile(null);
      if (fileInputRef.current) fileInputRef.current.value = "";
      if (res.extractor_source === "manual_fallback") {
        setShowRawInput(true);
      }
      setSuccessMsg(
        `Đã bóc tách ${res.draft.questions.length} câu hỏi (${
          res.extractor_source === "gemini"
            ? "Gemini Multimodal"
            : res.extractor_source === "local_parser"
              ? "Local Parser"
              : "Chế độ soạn thủ công"
        }).`
      );
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Lỗi bóc tách đề thi");
    } finally {
      setExtracting(false);
    }
  };

  const updateQuestion = (
    tempId: string,
    updater: (q: CommunityQuestionDraft) => CommunityQuestionDraft
  ) => {
    setDraft((prev) => ({
      ...prev,
      questions: prev.questions.map((q) => (q.temp_id === tempId ? updater(q) : q)),
    }));
  };

  const addQuestion = (qType: ExamQuestionType) => {
    setDraft((prev) => {
      const nextOrder = prev.questions.length + 1;
      const newQ = makeStarterQuestion(qType, nextOrder, prev.subject_id);
      return { ...prev, questions: [...prev.questions, newQ] };
    });
  };

  const removeQuestion = (tempId: string) => {
    setDraft((prev) => {
      const filtered = prev.questions
        .filter((q) => q.temp_id !== tempId)
        .map((q, idx) => ({ ...q, sort_order: idx + 1 }));
      return { ...prev, questions: filtered };
    });
  };

  const moveQuestion = (index: number, delta: -1 | 1) => {
    setDraft((prev) => {
      const target = index + delta;
      if (target < 0 || target >= prev.questions.length) return prev;
      const copy = [...prev.questions];
      const tmp = copy[index];
      copy[index] = copy[target];
      copy[target] = tmp;
      return {
        ...prev,
        questions: copy.map((q, i) => ({ ...q, sort_order: i + 1 })),
      };
    });
  };

  const handlePublish = async () => {
    if (!user) {
      onOpenAuth();
      return;
    }
    if (!draft.title.trim()) {
      setErrorMsg("Vui lòng nhập tiêu đề học liệu / đề thi.");
      return;
    }
    const isExamKind = resourceKind === "exam" || resourceKind === "question_set";
    if (isExamKind && draft.questions.length === 0) {
      setErrorMsg("Đề thi / Bộ câu hỏi cần ít nhất 1 câu hỏi trước khi xuất bản.");
      return;
    }
    const hasInvalidPreset = draft.questions.some((q) => Boolean(presetErrMap[q.temp_id]));
    if (hasInvalidPreset) {
      setErrorMsg("Có câu hỏi chứa JSON cấu hình Lab không hợp lệ. Vui lòng kiểm tra lại.");
      return;
    }

    setPublishing(true);
    setErrorMsg(null);
    try {
      const tags = tagsText
        .split(",")
        .map((t) => t.trim())
        .filter(Boolean);

      const created = await publishCommunityResource({
        title: draft.title.trim(),
        description: draft.description.trim(),
        resource_kind: resourceKind,
        subject_id: draft.subject_id,
        grade: draft.grade,
        book_series: draft.book_series,
        chapter: chapter.trim() || DEFAULT_CHAPTERS[draft.subject_id],
        difficulty,
        tags,
        content_markdown: contentMarkdown,
        attachment_url: sourceFileUrl,
        attachment_name: sourceFileName,
        attachment_mime: sourceMimeType,
        remixed_from_id: initialRemix?.remixed_from_id ?? null,
        remixed_from_exam_id: initialRemix?.remixed_from_exam_id ?? null,
        linked_simulation_id:
          resourceKind === "lab_preset" && linkedSimId ? linkedSimId : null,
        exam_draft: isExamKind ? draft : null,
      });
      onPublished(created);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể xuất bản học liệu");
    } finally {
      setPublishing(false);
    }
  };

  const isImageSource = Boolean(
    sourceFileUrl &&
      (sourceMimeType?.startsWith("image/") || /\.(png|jpe?g|webp)$/i.test(sourceFileUrl))
  );
  const isPdfSource = Boolean(
    sourceFileUrl &&
      (sourceMimeType === "application/pdf" || /\.pdf$/i.test(sourceFileUrl))
  );

  const totalDraftPoints = draft.questions.reduce((acc, q) => acc + (Number(q.points) || 0), 0);

  return (
    <div className="max-w-7xl mx-auto px-3 sm:px-6 py-5 space-y-4 min-w-0">
      {/* Top Breadcrumb + Title */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-3 min-w-0">
          <button
            type="button"
            onClick={onBack}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white border border-slate-200 hover:bg-slate-50 text-xs font-bold text-slate-700"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            Quay lại Chợ học liệu
          </button>
          <div className="min-w-0">
            <h1 className="font-display text-lg sm:text-2xl font-extrabold text-slate-900 truncate">
              {initialRemix
                ? "Remix & Tùy chỉnh Học liệu"
                : "Split-Screen Studio · Tạo & Bóc tách Đề AI"}
            </h1>
            <p className="text-xs text-slate-500">
              Đối chiếu File gốc (PDF / Ảnh) song song với trình soạn đề 3 phần GDPT 2018 &amp; KaTeX
            </p>
          </div>
        </div>

        <button
          type="button"
          data-testid="publish-community-btn"
          disabled={publishing}
          onClick={() => void handlePublish()}
          className="px-4 py-2.5 rounded-2xl bg-gradient-to-r from-indigo-600 to-blue-600 hover:brightness-105 text-white text-xs sm:text-sm font-extrabold shadow-md inline-flex items-center gap-2 disabled:opacity-50"
        >
          <Send className="w-4 h-4" />
          {publishing ? "Đang xuất bản..." : "Xuất bản lên Chợ học liệu"}
        </button>
      </div>

      {/* Auth Guard Banner */}
      {!user && (
        <div
          data-testid="builder-auth-guard"
          className="p-4 rounded-2xl bg-amber-50 border border-amber-300 text-amber-950 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
        >
          <div className="flex items-start gap-2.5">
            <Lock className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
            <div className="text-xs sm:text-sm">
              <strong className="font-extrabold">Yêu cầu đăng nhập:</strong> Bạn cần đăng nhập tài
              khoản giáo viên hoặc học sinh để tải tệp lên kho lưu trữ, bóc tách đề bằng AI và xuất
              bản lên Chợ học liệu.
            </div>
          </div>
          <button
            type="button"
            onClick={onOpenAuth}
            className="px-4 py-2 rounded-xl bg-amber-600 hover:bg-amber-700 text-white text-xs font-extrabold shrink-0"
          >
            Đăng nhập ngay
          </button>
        </div>
      )}

      {/* Top Upload & AI Extract Bar */}
      <div className="glass-card-3d rounded-3xl p-4 sm:p-5 space-y-3">
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2.5 min-w-0">
            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf,.png,.jpg,.jpeg,.webp,.md,.txt"
              onChange={handleFileChange}
              className="text-xs text-slate-600 file:mr-3 file:py-2 file:px-3.5 file:rounded-xl file:border-0 file:text-xs file:font-bold file:bg-indigo-50 file:text-indigo-700 hover:file:bg-indigo-100 max-w-full"
            />

            <button
              type="button"
              disabled={uploadingFile || !selectedFile}
              onClick={() => void handleUploadOnly()}
              className="px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 hover:bg-slate-100 text-xs font-bold text-slate-700 inline-flex items-center gap-1.5 disabled:opacity-50"
            >
              <Upload className="w-3.5 h-3.5" />
              {uploadingFile ? "Đang tải..." : "Chỉ đính kèm tệp"}
            </button>

            <button
              type="button"
              onClick={() => setShowRawInput((v) => !v)}
              className={`px-3 py-2 rounded-xl border text-xs font-bold inline-flex items-center gap-1.5 ${
                showRawInput
                  ? "bg-indigo-50 border-indigo-200 text-indigo-700"
                  : "bg-slate-50 border-slate-200 text-slate-700 hover:bg-slate-100"
              }`}
            >
              <FileText className="w-3.5 h-3.5" />
              {showRawInput ? "Ẩn ô dán văn bản" : "Dán văn bản đề thi"}
            </button>
          </div>

          <div className="flex flex-wrap items-center gap-2 shrink-0">
            {extractorSource && (
              <span className="px-2.5 py-1 rounded-full bg-indigo-50 border border-indigo-200 text-indigo-700 text-[11px] font-bold">
                Nguồn:{" "}
                {extractorSource === "gemini"
                  ? "Gemini Multimodal"
                  : extractorSource === "local_parser"
                    ? "Local Regex Parser"
                    : "Manual Fallback"}
              </span>
            )}
            <button
              type="button"
              data-testid="ai-extract-btn"
              disabled={extracting}
              onClick={() => void handleExtract()}
              className="px-4 py-2 rounded-xl bg-gradient-to-r from-violet-600 to-indigo-600 hover:brightness-105 text-white text-xs font-extrabold inline-flex items-center gap-1.5 shadow-sm disabled:opacity-50"
            >
              <Wand2 className="w-3.5 h-3.5" />
              {extracting ? "Đang bóc tách..." : "Bóc tách đề bằng AI / Parser"}
            </button>
          </div>
        </div>

        {showRawInput && (
          <div className="space-y-1.5">
            <label className="text-[11px] font-bold text-slate-600 block">
              Dán nội dung đề thi (hỗ trợ PHẦN I / PHẦN II / PHẦN III, Câu 1., A. B. C. D., a) b) c) d), Đáp án:)
            </label>
            <textarea
              rows={5}
              value={rawText}
              onChange={(e) => setRawText(e.target.value)}
              placeholder={"PHẦN I\nCâu 1. ...\nA. ...\nB. ...\nĐáp án: A"}
              className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs font-mono focus:outline-none focus:ring-2 focus:ring-indigo-200"
            />
          </div>
        )}

        {warnings.length > 0 && (
          <div className="p-3 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-900 space-y-1">
            {warnings.map((w, i) => (
              <div key={i}>• {w}</div>
            ))}
          </div>
        )}

        {errorMsg && (
          <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-medium text-rose-700">
            {errorMsg}
          </div>
        )}
        {successMsg && (
          <div className="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-xs font-medium text-emerald-800 flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
            <span>{successMsg}</span>
          </div>
        )}
      </div>

      {/* Mobile Tab Switcher (< lg) */}
      <div className="lg:hidden flex p-1 rounded-2xl bg-white border border-slate-200 shadow-xs">
        <button
          type="button"
          onClick={() => setMobilePane("source")}
          className={`flex-1 py-2 rounded-xl text-xs font-bold transition-colors ${
            mobilePane === "source" ? "bg-indigo-600 text-white" : "text-slate-600"
          }`}
        >
          File gốc
        </button>
        <button
          type="button"
          onClick={() => setMobilePane("editor")}
          className={`flex-1 py-2 rounded-xl text-xs font-bold transition-colors ${
            mobilePane === "editor" ? "bg-indigo-600 text-white" : "text-slate-600"
          }`}
        >
          Soạn &amp; Duyệt đề
        </button>
      </div>

      {/* Split-Screen Workspace */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
        {/* LEFT PANE: Source Viewer */}
        <section
          className={`lg:col-span-5 rounded-3xl bg-white border border-slate-200 p-4 shadow-xs space-y-3 min-w-0 lg:sticky lg:top-20 ${
            mobilePane === "source" ? "block" : "hidden lg:block"
          }`}
        >
          <div className="flex items-center justify-between gap-2">
            <h2 className="font-display font-extrabold text-sm text-slate-900 flex items-center gap-1.5">
              <Eye className="w-4 h-4 text-indigo-600" />
              Tài liệu nguồn (Đối chiếu)
            </h2>
            {isImageSource && (
              <div className="flex items-center gap-1">
                <button
                  type="button"
                  onClick={() => setImageZoom((z) => Math.max(0.5, Number((z - 0.25).toFixed(2))))}
                  aria-label="Thu nhỏ ảnh"
                  className="p-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700"
                >
                  <ZoomOut className="w-3.5 h-3.5" />
                </button>
                <span className="text-[11px] font-mono-num font-bold text-slate-600 w-10 text-center">
                  {Math.round(imageZoom * 100)}%
                </span>
                <button
                  type="button"
                  onClick={() => setImageZoom((z) => Math.min(2, Number((z + 0.25).toFixed(2))))}
                  aria-label="Phóng to ảnh"
                  className="p-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700"
                >
                  <ZoomIn className="w-3.5 h-3.5" />
                </button>
              </div>
            )}
          </div>

          {sourceFileUrl ? (() => {
            const safeSourceUrl = resolveMediaUrl(sourceFileUrl);
            if (!safeSourceUrl) {
              return (
                <div className="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs font-medium text-amber-800">
                  Đường dẫn tệp gốc không hợp lệ hoặc không an toàn.
                </div>
              );
            }
            const isPdfPath = /\.pdf$/i.test(safeSourceUrl.split(/[?#]/)[0]);
            return (
              <div className="space-y-2">
                <div className="flex items-center justify-between gap-2 text-xs text-slate-600 bg-slate-50 px-3 py-2 rounded-xl border border-slate-200">
                  <span className="truncate font-semibold">{sourceFileName || "Tệp gốc"}</span>
                  <a
                    href={safeSourceUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-indigo-600 font-bold hover:underline shrink-0"
                  >
                    Mở tab mới
                  </a>
                </div>

                {isImageSource ? (
                  <div className="overflow-auto max-h-[600px] rounded-2xl border border-slate-200 bg-slate-100 p-2">
                    <img
                      src={safeSourceUrl}
                      alt={sourceFileName || "Ảnh đề thi gốc"}
                      style={{ transform: `scale(${imageZoom})`, transformOrigin: "top left" }}
                      className="max-w-full rounded-lg transition-transform"
                    />
                  </div>
                ) : isPdfSource && isPdfPath ? (
                  <iframe
                    src={safeSourceUrl}
                    referrerPolicy="no-referrer"
                    title={sourceFileName || "PDF đề thi gốc"}
                    className="w-full h-[560px] rounded-2xl border border-slate-200 bg-white"
                  />
                ) : (
                  <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs text-slate-700 space-y-2">
                    <p>
                      Tệp đính kèm không được hiển thị trực tiếp để đảm bảo an toàn.{" "}
                      <a
                        href={safeSourceUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-indigo-600 font-bold hover:underline"
                      >
                        Tải / mở tệp gốc
                      </a>
                    </p>
                    {rawText && (
                      <pre className="whitespace-pre-wrap font-mono text-[11px] bg-white p-3 rounded-xl border border-slate-200 max-h-96 overflow-y-auto">
                        {rawText}
                      </pre>
                    )}
                  </div>
                )}
              </div>
            );
          })() : rawText.trim() ? (
            <pre className="whitespace-pre-wrap font-mono text-[11px] bg-slate-50 p-3.5 rounded-2xl border border-slate-200 max-h-[560px] overflow-y-auto text-slate-700">
              {rawText}
            </pre>
          ) : (
            <div className="rounded-2xl border-2 border-dashed border-slate-200 bg-slate-50/70 p-8 text-center space-y-2.5">
              <ImageIcon className="w-10 h-10 text-slate-300 mx-auto" />
              <div className="text-xs font-bold text-slate-700">Chưa có tệp PDF hoặc ảnh đề gốc</div>
              <p className="text-[11px] text-slate-500 leading-relaxed">
                Chọn file PDF / ảnh chụp đề thi ở thanh trên và bấm{" "}
                <strong>Bóc tách đề bằng AI / Parser</strong>. Bạn có thể vừa xem đề gốc bên trái,
                vừa chỉnh công thức KaTeX bên phải.
              </p>
            </div>
          )}
        </section>

        {/* RIGHT PANE: Metadata + 3-Part Question Editor */}
        <section
          className={`lg:col-span-7 space-y-4 min-w-0 ${
            mobilePane === "editor" ? "block" : "hidden lg:block"
          }`}
        >
          {/* Metadata Card */}
          <div className="rounded-3xl bg-white border border-slate-200 p-4 sm:p-5 shadow-xs space-y-3.5">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-display font-extrabold text-sm sm:text-base text-slate-900 flex items-center gap-1.5">
                <Sparkles className="w-4 h-4 text-indigo-600" />
                Thông tin học liệu &amp; Ma trận GDPT 2018
              </h2>
              <span className="text-xs font-mono-num font-bold text-indigo-700 bg-indigo-50 px-2.5 py-1 rounded-full">
                {draft.questions.length} câu · {totalDraftPoints.toFixed(2)} điểm
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <label className="block space-y-1 sm:col-span-2">
                <span className="text-[11px] font-bold text-slate-600">Tiêu đề học liệu / đề thi</span>
                <input
                  type="text"
                  value={draft.title}
                  onChange={(e) => setDraft((p) => ({ ...p, title: e.target.value }))}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-sm font-semibold focus:outline-none focus:ring-2 focus:ring-indigo-200"
                />
              </label>

              <label className="block space-y-1">
                <span className="text-[11px] font-bold text-slate-600">Loại học liệu</span>
                <select
                  value={resourceKind}
                  onChange={(e) => setResourceKind(e.target.value as CommunityResourceKind)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                >
                  <option value="exam">Đề thi tương tác (Exam)</option>
                  <option value="question_set">Bộ câu hỏi chuyên đề</option>
                  <option value="document">Tài liệu / Sổ tay công thức</option>
                  <option value="lab_preset">Kịch bản thí nghiệm Lab</option>
                </select>
              </label>

              <label className="block space-y-1">
                <span className="text-[11px] font-bold text-slate-600">Môn học</span>
                <select
                  value={draft.subject_id}
                  onChange={(e) => {
                    const subj = e.target.value as SubjectId;
                    setDraft((p) => ({ ...p, subject_id: subj }));
                    setChapter(DEFAULT_CHAPTERS[subj]);
                  }}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                >
                  <option value="math">Toán học</option>
                  <option value="physics">Vật lí</option>
                  <option value="chemistry">Hóa học</option>
                </select>
              </label>

              <label className="block space-y-1">
                <span className="text-[11px] font-bold text-slate-600">Khối lớp</span>
                <select
                  value={draft.grade}
                  onChange={(e) =>
                    setDraft((p) => ({ ...p, grade: Number(e.target.value) as 10 | 11 | 12 }))
                  }
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                >
                  <option value={12}>Lớp 12</option>
                  <option value={11}>Lớp 11</option>
                  <option value={10}>Lớp 10</option>
                </select>
              </label>

              <label className="block space-y-1">
                <span className="text-[11px] font-bold text-slate-600">Bộ sách giáo khoa</span>
                <select
                  value={draft.book_series}
                  onChange={(e) =>
                    setDraft((p) => ({ ...p, book_series: e.target.value as BookSeries }))
                  }
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                >
                  <option value="ALL">Dùng chung (ALL)</option>
                  <option value="KNTT">Kết nối tri thức (KNTT)</option>
                  <option value="CTST">Chân trời sáng tạo (CTST)</option>
                  <option value="CD">Cánh diều (CD)</option>
                </select>
              </label>

              <label className="block space-y-1">
                <span className="text-[11px] font-bold text-slate-600">Độ khó</span>
                <select
                  value={difficulty}
                  onChange={(e) => setDifficulty(e.target.value as ExamDifficulty)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                >
                  <option value="easy">Cơ bản</option>
                  <option value="medium">Vận dụng</option>
                  <option value="hard">Vận dụng cao</option>
                </select>
              </label>

              {(resourceKind === "exam" || resourceKind === "question_set") && (
                <>
                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600">Kỳ thi &amp; Thời lượng</span>
                    <div className="flex flex-wrap gap-2">
                      <select
                        value={draft.exam_type}
                        onChange={(e) =>
                          setDraft((p) => ({ ...p, exam_type: e.target.value as ExamType }))
                        }
                        className="flex-1 min-w-0 px-2.5 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                      >
                        <option value="thptqg">THPTQG 2018</option>
                        <option value="final">Cuối kỳ</option>
                        <option value="midterm">Giữa kỳ</option>
                        <option value="15m">15 phút</option>
                      </select>
                      <input
                        type="number"
                        min={5}
                        max={240}
                        value={draft.duration_minutes}
                        onChange={(e) =>
                          setDraft((p) => ({
                            ...p,
                            duration_minutes: Math.max(5, Math.min(240, Number(e.target.value) || 50)),
                          }))
                        }
                        className="w-20 px-2.5 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                        title="Thời lượng (phút)"
                      />
                    </div>
                  </label>
                </>
              )}

              <label className="block space-y-1 sm:col-span-2">
                <span className="text-[11px] font-bold text-slate-600">Chương / Chuyên đề</span>
                <input
                  type="text"
                  value={chapter}
                  onChange={(e) => setChapter(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs font-medium"
                />
              </label>

              <label className="block space-y-1 sm:col-span-2">
                <span className="text-[11px] font-bold text-slate-600">Mô tả ngắn</span>
                <textarea
                  rows={2}
                  value={draft.description}
                  onChange={(e) => setDraft((p) => ({ ...p, description: e.target.value }))}
                  placeholder="Giới thiệu nội dung trọng tâm của đề thi / tài liệu..."
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs"
                />
              </label>

              <label className="block space-y-1 sm:col-span-2">
                <span className="text-[11px] font-bold text-slate-600">Thẻ (cách nhau bằng dấu phẩy)</span>
                <input
                  type="text"
                  value={tagsText}
                  onChange={(e) => setTagsText(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs"
                />
              </label>
            </div>
          </div>

          {/* Document / Lab Preset Markdown Editor */}
          {(resourceKind === "document" || resourceKind === "lab_preset") && (
            <div className="rounded-3xl bg-white border border-slate-200 p-4 sm:p-5 shadow-xs space-y-3">
              {resourceKind === "lab_preset" && (
                <label className="block space-y-1">
                  <span className="text-[11px] font-bold text-slate-600">
                    Liên kết kịch bản Lab có sẵn (tuỳ chọn)
                  </span>
                  <select
                    value={linkedSimId}
                    onChange={(e) => setLinkedSimId(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold"
                  >
                    <option value="">-- Chọn kịch bản Lab --</option>
                    {simulations.map((s) => (
                      <option key={s.id} value={s.id}>
                        {s.title} ({s.sim_type})
                      </option>
                    ))}
                  </select>
                </label>
              )}

              <label className="block space-y-1">
                <span className="text-[11px] font-bold text-slate-600">
                  Nội dung Markdown + KaTeX ($...$)
                </span>
                <textarea
                  rows={6}
                  value={contentMarkdown}
                  onChange={(e) => setContentMarkdown(e.target.value)}
                  placeholder="### Tóm tắt công thức..."
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 font-mono text-xs"
                />
              </label>

              {contentMarkdown.trim() && (
                <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200">
                  <div className="text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1.5">
                    Xem trước KaTeX
                  </div>
                  <MathText text={contentMarkdown} />
                </div>
              )}
            </div>
          )}

          {/* 3-Part Question Editor */}
          {(resourceKind === "exam" || resourceKind === "question_set") && (
            <div className="space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2 bg-white border border-slate-200 rounded-2xl p-3 shadow-xs">
                <span className="text-xs font-extrabold text-slate-800">
                  Trình soạn câu hỏi 3 phần GDPT 2018
                </span>
                <div className="flex flex-wrap gap-1.5">
                  <button
                    type="button"
                    onClick={() => addQuestion("multiple_choice")}
                    className="px-2.5 py-1.5 rounded-xl bg-blue-50 hover:bg-blue-100 border border-blue-200 text-blue-700 text-[11px] font-bold inline-flex items-center gap-1"
                  >
                    <Plus className="w-3 h-3" />
                    Phần I (TN)
                  </button>
                  <button
                    type="button"
                    onClick={() => addQuestion("true_false")}
                    className="px-2.5 py-1.5 rounded-xl bg-violet-50 hover:bg-violet-100 border border-violet-200 text-violet-700 text-[11px] font-bold inline-flex items-center gap-1"
                  >
                    <Plus className="w-3 h-3" />
                    Phần II (Đ/S)
                  </button>
                  <button
                    type="button"
                    onClick={() => addQuestion("short_answer")}
                    className="px-2.5 py-1.5 rounded-xl bg-amber-50 hover:bg-amber-100 border border-amber-200 text-amber-800 text-[11px] font-bold inline-flex items-center gap-1"
                  >
                    <Plus className="w-3 h-3" />
                    Phần III (TLN)
                  </button>
                </div>
              </div>

              {draft.questions.map((q, idx) => {
                const showPreview = Boolean(previewIds[q.temp_id]);
                const showLab = Boolean(labOpenIds[q.temp_id]);
                const mcOpts = Array.isArray(q.options) ? q.options : ["", "", "", ""];
                const tfVals =
                  "values" in q.correct_answer
                    ? q.correct_answer.values
                    : ([false, false, false, false] as [boolean, boolean, boolean, boolean]);
                const saOpts =
                  !Array.isArray(q.options) && q.options
                    ? (q.options as ExamShortAnswerOptions)
                    : { unit: "", placeholder: "" };
                const saAccepted =
                  "accepted" in q.correct_answer ? q.correct_answer.accepted[0] || "" : "";

                return (
                  <div
                    key={q.temp_id}
                    className="rounded-2xl bg-white border border-slate-200 p-3.5 sm:p-4 shadow-xs space-y-3 min-w-0 break-words"
                  >
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className="px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200 text-indigo-700 text-[11px] font-extrabold">
                          Câu {idx + 1} · Phần {q.part_number} (
                          {q.question_type === "multiple_choice"
                            ? "Trắc nghiệm"
                            : q.question_type === "true_false"
                              ? "Đúng / Sai"
                              : "Trả lời ngắn"}
                          )
                        </span>
                        <label className="inline-flex items-center gap-1 text-[11px] font-bold text-slate-600">
                          Điểm:
                          <input
                            type="number"
                            step="0.05"
                            min="0.05"
                            value={q.points}
                            onChange={(e) =>
                              updateQuestion(q.temp_id, (cur) => ({
                                ...cur,
                                points: Number(e.target.value) || 0.25,
                              }))
                            }
                            className="w-16 px-2 py-1 rounded-lg border border-slate-200 bg-slate-50 text-xs font-mono-num"
                          />
                        </label>
                      </div>

                      <div className="flex flex-wrap items-center gap-1">
                        <button
                          type="button"
                          onClick={() =>
                            setPreviewIds((p) => ({ ...p, [q.temp_id]: !p[q.temp_id] }))
                          }
                          className={`px-2 py-1 rounded-lg text-[11px] font-bold border ${
                            showPreview
                              ? "bg-indigo-600 text-white border-indigo-600"
                              : "bg-slate-50 text-slate-600 border-slate-200"
                          }`}
                        >
                          {showPreview ? "Ẩn KaTeX" : "Xem KaTeX"}
                        </button>
                        <button
                          type="button"
                          onClick={() =>
                            setLabOpenIds((p) => ({ ...p, [q.temp_id]: !p[q.temp_id] }))
                          }
                          className={`px-2 py-1 rounded-lg text-[11px] font-bold border inline-flex items-center gap-1 ${
                            q.lab_sim_type
                              ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                              : "bg-slate-50 text-slate-600 border-slate-200"
                          }`}
                        >
                          <FlaskConical className="w-3 h-3" />
                          Lab
                        </button>
                        <button
                          type="button"
                          onClick={() => moveQuestion(idx, -1)}
                          aria-label="Di chuyển câu lên"
                          className="p-1 rounded-lg text-slate-500 hover:bg-slate-100"
                        >
                          <ArrowUp className="w-3.5 h-3.5" />
                        </button>
                        <button
                          type="button"
                          onClick={() => moveQuestion(idx, 1)}
                          aria-label="Di chuyển câu xuống"
                          className="p-1 rounded-lg text-slate-500 hover:bg-slate-100"
                        >
                          <ArrowDown className="w-3.5 h-3.5" />
                        </button>
                        <button
                          type="button"
                          onClick={() => removeQuestion(q.temp_id)}
                          aria-label="Xóa câu hỏi"
                          className="p-1 rounded-lg text-rose-500 hover:bg-rose-50"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </div>

                    {/* Prompt */}
                    <textarea
                      rows={2}
                      value={q.prompt_markdown}
                      onChange={(e) =>
                        updateQuestion(q.temp_id, (cur) => ({
                          ...cur,
                          prompt_markdown: e.target.value,
                        }))
                      }
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs font-medium"
                      placeholder="Nhập đề bài (hỗ trợ KaTeX $...$)..."
                    />

                    {showPreview && (
                      <div className="p-3 rounded-xl bg-indigo-50/50 border border-indigo-100">
                        <MathText text={q.prompt_markdown} />
                      </div>
                    )}

                    {/* Part 1: Multiple Choice */}
                    {q.question_type === "multiple_choice" && (
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                        {[0, 1, 2, 3].map((optIdx) => {
                          const isSelected =
                            "index" in q.correct_answer && q.correct_answer.index === optIdx;
                          return (
                            <div
                              key={optIdx}
                              className={`flex items-center gap-2 p-2 rounded-xl border ${
                                isSelected
                                  ? "border-emerald-400 bg-emerald-50/60"
                                  : "border-slate-200 bg-slate-50"
                              }`}
                            >
                              <button
                                type="button"
                                onClick={() =>
                                  updateQuestion(q.temp_id, (cur) => ({
                                    ...cur,
                                    correct_answer: { index: optIdx },
                                  }))
                                }
                                className={`w-6 h-6 rounded-full text-[11px] font-extrabold shrink-0 ${
                                  isSelected
                                    ? "bg-emerald-600 text-white"
                                    : "bg-white border border-slate-300 text-slate-700"
                                }`}
                              >
                                {String.fromCharCode(65 + optIdx)}
                              </button>
                              <input
                                type="text"
                                value={mcOpts[optIdx] || ""}
                                onChange={(e) =>
                                  updateQuestion(q.temp_id, (cur) => {
                                    const nextOpts = Array.isArray(cur.options)
                                      ? [...cur.options]
                                      : ["", "", "", ""];
                                    nextOpts[optIdx] = e.target.value;
                                    return { ...cur, options: nextOpts };
                                  })
                                }
                                className="flex-1 min-w-0 bg-transparent text-xs focus:outline-none"
                              />
                            </div>
                          );
                        })}
                      </div>
                    )}

                    {/* Part 2: True/False */}
                    {q.question_type === "true_false" && (
                      <div className="space-y-2">
                        {[0, 1, 2, 3].map((subIdx) => {
                          const val = Boolean(tfVals[subIdx]);
                          return (
                            <div
                              key={subIdx}
                              className="flex flex-col sm:flex-row sm:items-center gap-2 p-2 rounded-xl border border-slate-200 bg-slate-50"
                            >
                              <input
                                type="text"
                                value={mcOpts[subIdx] || ""}
                                onChange={(e) =>
                                  updateQuestion(q.temp_id, (cur) => {
                                    const nextOpts = Array.isArray(cur.options)
                                      ? [...cur.options]
                                      : ["a)", "b)", "c)", "d)"];
                                    nextOpts[subIdx] = e.target.value;
                                    return { ...cur, options: nextOpts };
                                  })
                                }
                                className="flex-1 min-w-0 px-2 py-1 rounded-lg bg-white border border-slate-200 text-xs"
                              />
                              <div className="flex items-center gap-1 shrink-0">
                                <button
                                  type="button"
                                  onClick={() =>
                                    updateQuestion(q.temp_id, (cur) => {
                                      const curVals =
                                        "values" in cur.correct_answer
                                          ? [...cur.correct_answer.values]
                                          : [false, false, false, false];
                                      curVals[subIdx] = true;
                                      return {
                                        ...cur,
                                        correct_answer: {
                                          values: curVals as [boolean, boolean, boolean, boolean],
                                        },
                                      };
                                    })
                                  }
                                  className={`px-2.5 py-1 rounded-lg text-[11px] font-bold ${
                                    val
                                      ? "bg-emerald-600 text-white"
                                      : "bg-white border border-slate-200 text-slate-600"
                                  }`}
                                >
                                  Đúng
                                </button>
                                <button
                                  type="button"
                                  onClick={() =>
                                    updateQuestion(q.temp_id, (cur) => {
                                      const curVals =
                                        "values" in cur.correct_answer
                                          ? [...cur.correct_answer.values]
                                          : [false, false, false, false];
                                      curVals[subIdx] = false;
                                      return {
                                        ...cur,
                                        correct_answer: {
                                          values: curVals as [boolean, boolean, boolean, boolean],
                                        },
                                      };
                                    })
                                  }
                                  className={`px-2.5 py-1 rounded-lg text-[11px] font-bold ${
                                    !val
                                      ? "bg-rose-600 text-white"
                                      : "bg-white border border-slate-200 text-slate-600"
                                  }`}
                                >
                                  Sai
                                </button>
                              </div>
                            </div>
                          );
                        })}
                      </div>
                    )}

                    {/* Part 3: Short Answer */}
                    {q.question_type === "short_answer" && (
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 p-2.5 rounded-xl bg-amber-50/50 border border-amber-200">
                        <label className="block space-y-1">
                          <span className="text-[11px] font-bold text-slate-700">
                            Đáp án số chuẩn (tối đa 4 ô OMR, VD: -1,5 hoặc 2026)
                          </span>
                          <input
                            type="text"
                            value={saAccepted}
                            onChange={(e) => {
                              const raw = e.target.value.trim();
                              const dot = raw.replace(",", ".");
                              const comma = dot.replace(".", ",");
                              const accepted = Array.from(
                                new Set([raw, dot, comma].filter(Boolean))
                              );
                              const num = Number(dot);
                              updateQuestion(q.temp_id, (cur) => ({
                                ...cur,
                                correct_answer: {
                                  accepted: accepted.length ? accepted : ["0"],
                                  numeric_value: Number.isFinite(num) ? num : 0,
                                  tolerance: 0.01,
                                },
                              }));
                            }}
                            className="w-full px-3 py-1.5 rounded-lg border border-amber-300 bg-white text-xs font-mono-num font-bold"
                          />
                          {saAccepted.length > 4 && (
                            <span className="text-[10px] text-amber-800 font-semibold block">
                              Lưu ý: Phiếu tô OMR GDPT 2018 tối đa 4 ký tự.
                            </span>
                          )}
                        </label>
                        <label className="block space-y-1">
                          <span className="text-[11px] font-bold text-slate-700">Đơn vị (tuỳ chọn)</span>
                          <input
                            type="text"
                            value={saOpts.unit || ""}
                            onChange={(e) =>
                              updateQuestion(q.temp_id, (cur) => ({
                                ...cur,
                                options: {
                                  ...(typeof cur.options === "object" && !Array.isArray(cur.options)
                                    ? cur.options
                                    : {}),
                                  unit: e.target.value,
                                  placeholder: "Tô tối đa 4 ký tự",
                                },
                              }))
                            }
                            placeholder="VD: cm, J, m/s"
                            className="w-full px-3 py-1.5 rounded-lg border border-slate-200 bg-white text-xs"
                          />
                        </label>
                      </div>
                    )}

                    {/* Lab Preset Linker */}
                    {showLab && (
                      <div className="p-3 rounded-xl bg-emerald-50/60 border border-emerald-200 space-y-2">
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                          <label className="block space-y-1">
                            <span className="text-[11px] font-bold text-emerald-900">
                              Loại mô phỏng Lab kiểm chứng
                            </span>
                            <select
                              value={q.lab_sim_type || "none"}
                              onChange={(e) => {
                                const val = e.target.value as SimType;
                                const found = SIM_OPTIONS.find((s) => s.id === val);
                                updateQuestion(q.temp_id, (cur) => ({
                                  ...cur,
                                  lab_sim_type: val === "none" ? null : val,
                                  lab_preset_json:
                                    val === "none" ? null : found?.samplePreset || {},
                                }));
                                if (val !== "none" && found) {
                                  setPresetTextMap((p) => ({
                                    ...p,
                                    [q.temp_id]: JSON.stringify(found.samplePreset, null, 2),
                                  }));
                                  setPresetErrMap((p) => ({ ...p, [q.temp_id]: "" }));
                                } else {
                                  setPresetErrMap((p) => ({ ...p, [q.temp_id]: "" }));
                                }
                              }}
                              className="w-full px-2.5 py-1.5 rounded-lg border border-emerald-200 bg-white text-xs font-semibold"
                            >
                              {SIM_OPTIONS.map((opt) => (
                                <option key={opt.id} value={opt.id}>
                                  {opt.label}
                                </option>
                              ))}
                            </select>
                          </label>
                          <label className="block space-y-1">
                            <span className="text-[11px] font-bold text-emerald-900">
                              ID bài học gắn Lab (tuỳ chọn)
                            </span>
                            <input
                              type="text"
                              value={q.lab_lesson_id || ""}
                              onChange={(e) =>
                                updateQuestion(q.temp_id, (cur) => ({
                                  ...cur,
                                  lab_lesson_id: e.target.value.trim() || null,
                                }))
                              }
                              placeholder="VD: phys-11-kntt-bai-12"
                              className="w-full px-2.5 py-1.5 rounded-lg border border-emerald-200 bg-white text-xs font-mono"
                            />
                          </label>
                        </div>

                        {q.lab_sim_type && (
                          <label className="block space-y-1">
                            <span className="text-[11px] font-bold text-emerald-900">
                              Thông số Preset (JSON)
                            </span>
                            <textarea
                              rows={2}
                              value={
                                presetTextMap[q.temp_id] ??
                                JSON.stringify(q.lab_preset_json || {}, null, 2)
                              }
                              onChange={(e) => {
                                const val = e.target.value;
                                setPresetTextMap((p) => ({ ...p, [q.temp_id]: val }));
                                try {
                                  const parsed = JSON.parse(val);
                                  if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
                                    setPresetErrMap((p) => ({ ...p, [q.temp_id]: "" }));
                                    updateQuestion(q.temp_id, (cur) => ({
                                      ...cur,
                                      lab_preset_json: parsed as Record<string, unknown>,
                                    }));
                                  } else {
                                    setPresetErrMap((p) => ({
                                      ...p,
                                      [q.temp_id]: "JSON phải là object {...}",
                                    }));
                                  }
                                } catch {
                                  setPresetErrMap((p) => ({
                                    ...p,
                                    [q.temp_id]: "Cú pháp JSON không hợp lệ",
                                  }));
                                }
                              }}
                              className="w-full px-2.5 py-1.5 rounded-lg border border-emerald-200 bg-white text-[11px] font-mono"
                            />
                            {presetErrMap[q.temp_id] && (
                              <span className="text-[11px] font-bold text-rose-600">
                                {presetErrMap[q.temp_id]}
                              </span>
                            )}
                          </label>
                        )}
                      </div>
                    )}

                    {/* Explanation */}
                    <div className="space-y-1">
                      <input
                        type="text"
                        value={q.explanation_markdown}
                        onChange={(e) =>
                          updateQuestion(q.temp_id, (cur) => ({
                            ...cur,
                            explanation_markdown: e.target.value,
                          }))
                        }
                        placeholder="Lời giải chi tiết (hỗ trợ KaTeX $...$)..."
                        className="w-full px-3 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-xs"
                      />
                      {showPreview && q.explanation_markdown.trim() && (
                        <div className="p-2.5 rounded-xl bg-emerald-50/50 border border-emerald-100 text-xs">
                          <MathText text={q.explanation_markdown} />
                        </div>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </section>
      </div>
    </div>
  );
};
