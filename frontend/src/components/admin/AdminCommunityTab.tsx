import React from "react";
import { Eye, EyeOff, MessageSquare, Search, Store, Trash2 } from "lucide-react";
import type { AdminCommentItemOut, AdminCommunityResourceItemOut } from "../../types";
import { SUBJECT_LABELS } from "./constants";

interface AdminCommunityTabProps {
  subTab: "resources" | "comments";
  onSubTabChange: (tab: "resources" | "comments") => void;
  resources: AdminCommunityResourceItemOut[];
  comments: AdminCommentItemOut[];
  loading: boolean;
  busy: boolean;
  search: string;
  onSearchChange: (val: string) => void;
  onToggleResourcePublish: (res: AdminCommunityResourceItemOut) => void;
  onDeleteResource: (res: AdminCommunityResourceItemOut) => void;
  onToggleCommentStatus: (cmt: AdminCommentItemOut) => void;
  onDeleteComment: (cmt: AdminCommentItemOut) => void;
}

export const AdminCommunityTab: React.FC<AdminCommunityTabProps> = ({
  subTab,
  onSubTabChange,
  resources,
  comments,
  loading,
  busy,
  search,
  onSearchChange,
  onToggleResourcePublish,
  onDeleteResource,
  onToggleCommentStatus,
  onDeleteComment,
}) => (
  <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
    <div className="flex flex-wrap items-center justify-between gap-3">
      <div className="inline-flex rounded-xl bg-slate-100 p-1 gap-1">
        <button
          type="button"
          onClick={() => onSubTabChange("resources")}
          className={`px-3.5 py-1.5 rounded-lg text-xs font-bold inline-flex items-center gap-1.5 ${
            subTab === "resources"
              ? "bg-white text-indigo-700 shadow-xs"
              : "text-slate-600"
          }`}
        >
          <Store className="w-3.5 h-3.5" />
          Học liệu ({resources.length})
        </button>
        <button
          type="button"
          onClick={() => onSubTabChange("comments")}
          className={`px-3.5 py-1.5 rounded-lg text-xs font-bold inline-flex items-center gap-1.5 ${
            subTab === "comments"
              ? "bg-white text-indigo-700 shadow-xs"
              : "text-slate-600"
          }`}
        >
          <MessageSquare className="w-3.5 h-3.5" />
          Bình luận / Báo lỗi ({comments.length})
        </button>
      </div>

      {subTab === "resources" && (
        <div className="relative flex-1 max-w-sm">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Tìm học liệu, tác giả..."
            className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm"
          />
        </div>
      )}
    </div>

    {subTab === "resources" ? (
      <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
        {resources.map((res) => (
          <div
            key={res.id}
            className="p-3.5 rounded-2xl bg-white/90 border border-slate-200 flex flex-wrap items-center justify-between gap-3"
          >
            <div className="min-w-0 flex-1 space-y-0.5">
              <div className="flex items-center gap-2 flex-wrap">
                <span className="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[10.5px] font-bold">
                  {SUBJECT_LABELS[res.subject_id] || res.subject_id} · Lớp {res.grade}
                </span>
                <span className="text-[11px] text-slate-500">
                  Tác giả: <b>{res.author_name || "Ẩn danh"}</b> · ★ {res.avg_rating} ({res.rating_count})
                </span>
                <span
                  className={`px-2 py-0.5 rounded-md text-[10.5px] font-bold ${
                    res.is_published
                      ? "bg-blue-50 text-blue-700"
                      : "bg-slate-200 text-slate-600"
                  }`}
                >
                  {res.is_published ? "Đang hiện" : "Đang ẩn"}
                </span>
              </div>
              <div className="font-bold text-sm text-slate-900">{res.title}</div>
            </div>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                disabled={busy}
                onClick={() => onToggleResourcePublish(res)}
                className="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold inline-flex items-center gap-1"
              >
                {res.is_published ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                {res.is_published ? "Ẩn" : "Hiện"}
              </button>
              <button
                type="button"
                disabled={busy}
                onClick={() => onDeleteResource(res)}
                className="px-3 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
              >
                <Trash2 className="w-3.5 h-3.5" />
                Xóa
              </button>
            </div>
          </div>
        ))}
        {!loading && resources.length === 0 && (
          <div className="py-8 text-center text-slate-400 text-sm">Chưa có học liệu nào.</div>
        )}
      </div>
    ) : (
      <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
        {comments.map((cmt) => (
          <div
            key={cmt.id}
            className="p-3.5 rounded-2xl bg-white/90 border border-slate-200 flex flex-wrap items-start justify-between gap-3"
          >
            <div className="min-w-0 flex-1 space-y-1">
              <div className="flex items-center gap-2 flex-wrap text-[11px]">
                <span className="font-bold text-slate-900">{cmt.author_name}</span>
                <span
                  className={`px-2 py-0.5 rounded-md font-bold ${
                    cmt.kind === "issue_report"
                      ? "bg-rose-50 text-rose-700"
                      : "bg-indigo-50 text-indigo-700"
                  }`}
                >
                  {cmt.kind === "issue_report" ? "Báo lỗi" : "Bình luận"}
                </span>
                <span
                  className={`px-2 py-0.5 rounded-md font-bold ${
                    cmt.status === "resolved"
                      ? "bg-emerald-50 text-emerald-700"
                      : "bg-amber-50 text-amber-700"
                  }`}
                >
                  {cmt.status === "resolved" ? "Đã xử lý" : "Đang mở"}
                </span>
                <span className="text-slate-400">trên "{cmt.resource_title}"</span>
              </div>
              <p className="text-xs text-slate-700 whitespace-pre-wrap">{cmt.body_markdown}</p>
            </div>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                disabled={busy}
                onClick={() => onToggleCommentStatus(cmt)}
                className="px-2.5 py-1.5 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-bold"
              >
                {cmt.status === "resolved" ? "Mở lại" : "Đã xử lý"}
              </button>
              <button
                type="button"
                disabled={busy}
                onClick={() => onDeleteComment(cmt)}
                className="px-2.5 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
              >
                <Trash2 className="w-3.5 h-3.5" />
                Xóa
              </button>
            </div>
          </div>
        ))}
        {!loading && comments.length === 0 && (
          <div className="py-8 text-center text-slate-400 text-sm">Chưa có bình luận nào.</div>
        )}
      </div>
    )}
  </div>
);
