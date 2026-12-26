import React from "react";
import { ExternalLink, FileUp, Link2, StickyNote, Trash2 } from "lucide-react";
import { resolveMediaUrl } from "../../api/http";
import type { LessonResource } from "../../types";
import { safeHref } from "../../utils/safeUrl";

interface LessonResourcesPanelProps {
  resources: LessonResource[];
  resType: "note" | "link" | "file";
  resTitle: string;
  resContent: string;
  resSaving: boolean;
  onResTypeChange: (type: "note" | "link" | "file") => void;
  onResTitleChange: (val: string) => void;
  onResContentChange: (val: string) => void;
  onResFileChange: (file: File | null) => void;
  onSubmit: (e: React.FormEvent) => void;
  onDelete: (resId: string) => void;
}

export const LessonResourcesPanel: React.FC<LessonResourcesPanelProps> = ({
  resources,
  resType,
  resTitle,
  resContent,
  resSaving,
  onResTypeChange,
  onResTitleChange,
  onResContentChange,
  onResFileChange,
  onSubmit,
  onDelete,
}) => (
  <div className="max-w-3xl mx-auto space-y-5 py-1">
    <form
      onSubmit={onSubmit}
      className="p-4 rounded-xl border border-slate-200 bg-slate-50/70 space-y-3"
    >
      <div className="text-xs font-bold text-slate-700 uppercase">
        Thêm tài liệu, ghi chú hoặc file bài tập
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
        {[
          { id: "note" as const, label: "Ghi chú", icon: <StickyNote className="w-3.5 h-3.5" /> },
          { id: "link" as const, label: "Liên kết", icon: <Link2 className="w-3.5 h-3.5" /> },
          { id: "file" as const, label: "Upload File", icon: <FileUp className="w-3.5 h-3.5" /> },
        ].map((item) => (
          <button
            key={item.id}
            type="button"
            onClick={() => onResTypeChange(item.id)}
            className={`flex items-center justify-center gap-1.5 py-2 rounded-lg border text-xs font-semibold ${
              resType === item.id
                ? "bg-slate-900 text-white border-slate-900"
                : "bg-white text-slate-600 border-slate-200"
            }`}
          >
            {item.icon}
            {item.label}
          </button>
        ))}
      </div>

      <input
        type="text"
        required
        value={resTitle}
        onChange={(e) => onResTitleChange(e.target.value)}
        placeholder="Tiêu đề tài liệu / ghi chú..."
        className="w-full px-3 py-2 rounded-lg border border-slate-200 bg-white text-sm"
      />

      {resType === "file" ? (
        <input
          type="file"
          required
          onChange={(e) => onResFileChange(e.target.files?.[0] || null)}
          className="w-full text-xs text-slate-600 file:mr-3 file:py-1.5 file:px-3 file:rounded-lg file:border-0 file:bg-blue-50 file:text-blue-700 file:font-semibold"
        />
      ) : (
        <textarea
          rows={2}
          value={resContent}
          onChange={(e) => onResContentChange(e.target.value)}
          placeholder={
            resType === "link"
              ? "Dán URL tài liệu tham khảo (https://...)"
              : "Nội dung ghi chú hoặc công thức cần nhớ..."
          }
          className="w-full px-3 py-2 rounded-lg border border-slate-200 bg-white text-sm"
        />
      )}

      <button
        type="submit"
        disabled={resSaving}
        className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-xs font-semibold disabled:opacity-50"
      >
        {resSaving ? "Đang lưu..." : "Lưu vào bài học"}
      </button>
    </form>

    <div className="space-y-2.5">
      {resources.length === 0 ? (
        <p className="text-sm text-slate-500">Chưa có tài liệu nào được đính kèm.</p>
      ) : (
        resources.map((res) => (
          <div
            key={res.id}
            className="p-3.5 rounded-xl border border-slate-200 bg-white flex items-start justify-between gap-3"
          >
            <div className="min-w-0 space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 text-[11px] font-semibold uppercase">
                  {res.resource_type}
                </span>
                <h5 className="font-semibold text-sm text-slate-900 truncate">{res.title}</h5>
              </div>
              {res.resource_type === "link" && res.content ? (
                (() => {
                  const safeLink = safeHref(res.content);
                  return safeLink ? (
                    <a
                      href={safeLink}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs text-blue-600 hover:underline break-all"
                    >
                      {res.content}
                      <ExternalLink className="w-3 h-3 shrink-0" />
                    </a>
                  ) : (
                    <p className="text-xs text-amber-700 font-medium break-all">
                      Liên kết không hợp lệ hoặc không an toàn: {res.content}
                    </p>
                  );
                })()
              ) : res.resource_type === "file" && res.file_url ? (
                (() => {
                  const safeFileUrl = resolveMediaUrl(res.file_url);
                  return safeFileUrl ? (
                    <a
                      href={safeFileUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs text-blue-600 hover:underline"
                    >
                      Tải xuống: {res.file_name || "Tệp đính kèm"}
                      <ExternalLink className="w-3 h-3 shrink-0" />
                    </a>
                  ) : (
                    <p className="text-xs text-amber-700 font-medium">
                      Đường dẫn tệp không hợp lệ hoặc không an toàn.
                    </p>
                  );
                })()
              ) : (
                <p className="text-sm text-slate-600 whitespace-pre-wrap">{res.content}</p>
              )}
            </div>
            <button
              type="button"
              onClick={() => onDelete(res.id)}
              title="Xóa tài liệu"
              className="p-1.5 rounded-lg text-slate-400 hover:text-red-600 hover:bg-red-50 shrink-0"
            >
              <Trash2 className="w-4 h-4" />
            </button>
          </div>
        ))
      )}
    </div>
  </div>
);
