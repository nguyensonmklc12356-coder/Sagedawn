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
  <div className="dp-card p-5 sm:p-6 space-y-5">
    <div className="flex flex-wrap items-center justify-between gap-3">
      <div className="dp-tabs">
        <button
          type="button"
          aria-pressed={subTab === "resources"}
          onClick={() => onSubTabChange("resources")}
        >
          <Store size={14} />
          Học liệu ({resources.length})
        </button>
        <button
          type="button"
          aria-pressed={subTab === "comments"}
          onClick={() => onSubTabChange("comments")}
        >
          <MessageSquare size={14} />
          Bình luận / Báo lỗi ({comments.length})
        </button>
      </div>

      {subTab === "resources" && (
        <div className="relative flex-1 max-w-sm">
          <Search className="w-4 h-4 text-[#64708c] absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Tìm học liệu, tác giả..."
            className="dp-input !pl-10 text-xs sm:text-sm"
          />
        </div>
      )}
    </div>

    {subTab === "resources" ? (
      <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
        {resources.map((res) => (
          <div
            key={res.id}
            className="p-4 rounded-2xl bg-[#fafbff] border border-[#222f5c1a] flex flex-wrap items-center justify-between gap-3"
          >
            <div className="min-w-0 flex-1 space-y-1">
              <div className="flex items-center gap-2 flex-wrap">
                <span className="px-2.5 py-0.5 rounded-full bg-[#dcf7f2] text-[#0f6d63] text-[11px] font-bold">
                  {SUBJECT_LABELS[res.subject_id] || res.subject_id} · Lớp {res.grade}
                </span>
                <span className="text-xs text-[#52607a]">
                  Tác giả: <b className="text-[#182449]">{res.author_name || "Ẩn danh"}</b> · ★{" "}
                  {res.avg_rating} ({res.rating_count})
                </span>
                <span
                  className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold ${
                    res.is_published
                      ? "bg-[#e0efff] text-[#1a5cb8]"
                      : "bg-[#eceefa] text-[#52607a]"
                  }`}
                >
                  {res.is_published ? "Đang hiện" : "Đang ẩn"}
                </span>
              </div>
              <div className="font-bold text-sm text-[#182449]">{res.title}</div>
            </div>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                disabled={busy}
                onClick={() => onToggleResourcePublish(res)}
                className="dp-btn-ghost text-xs py-1.5 px-3"
              >
                {res.is_published ? <EyeOff size={13} /> : <Eye size={13} />}
                {res.is_published ? "Ẩn" : "Hiện"}
              </button>
              <button
                type="button"
                disabled={busy}
                onClick={() => onDeleteResource(res)}
                className="px-3 py-1.5 rounded-lg bg-[#ffe8ec] hover:bg-[#ffd5dc] text-[#c23346] text-xs font-bold inline-flex items-center gap-1"
              >
                <Trash2 size={13} />
                Xóa
              </button>
            </div>
          </div>
        ))}
        {!loading && resources.length === 0 && (
          <div className="py-10 text-center text-[#75809c] text-sm">Chưa có học liệu nào.</div>
        )}
      </div>
    ) : (
      <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
        {comments.map((cmt) => (
          <div
            key={cmt.id}
            className="p-4 rounded-2xl bg-[#fafbff] border border-[#222f5c1a] flex flex-wrap items-start justify-between gap-3"
          >
            <div className="min-w-0 flex-1 space-y-1.5">
              <div className="flex items-center gap-2 flex-wrap text-xs">
                <span className="font-bold text-[#182449]">{cmt.author_name}</span>
                <span
                  className={`px-2 py-0.5 rounded-full text-[11px] font-bold ${
                    cmt.kind === "issue_report"
                      ? "bg-[#ffe8ec] text-[#c23346]"
                      : "bg-[#eceeff] text-[#3542c8]"
                  }`}
                >
                  {cmt.kind === "issue_report" ? "Báo lỗi" : "Bình luận"}
                </span>
                <span
                  className={`px-2 py-0.5 rounded-full text-[11px] font-bold ${
                    cmt.status === "resolved"
                      ? "bg-[#dcf7f2] text-[#0f6d63]"
                      : "bg-[#fff4d1] text-[#8a5108]"
                  }`}
                >
                  {cmt.status === "resolved" ? "Đã xử lý" : "Đang mở"}
                </span>
                <span className="text-[#75809c]">trên &ldquo;{cmt.resource_title}&rdquo;</span>
              </div>
              <p className="text-xs sm:text-sm text-[#3c4866] whitespace-pre-wrap">
                {cmt.body_markdown}
              </p>
            </div>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                disabled={busy}
                onClick={() => onToggleCommentStatus(cmt)}
                className="px-3 py-1.5 rounded-lg bg-[#dcf7f2] hover:bg-[#c5f0e8] text-[#0f6d63] text-xs font-bold"
              >
                {cmt.status === "resolved" ? "Mở lại" : "Đã xử lý"}
              </button>
              <button
                type="button"
                disabled={busy}
                onClick={() => onDeleteComment(cmt)}
                className="px-3 py-1.5 rounded-lg bg-[#ffe8ec] hover:bg-[#ffd5dc] text-[#c23346] text-xs font-bold inline-flex items-center gap-1"
              >
                <Trash2 size={13} />
                Xóa
              </button>
            </div>
          </div>
        ))}
        {!loading && comments.length === 0 && (
          <div className="py-10 text-center text-[#75809c] text-sm">Chưa có bình luận nào.</div>
        )}
      </div>
    )}
  </div>
);
