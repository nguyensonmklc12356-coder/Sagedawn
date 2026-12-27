import type {
  BookSeries,
  CommunityCommentOut,
  CommunityListResponse,
  CommunityPublishPayload,
  CommunityRemixOut,
  CommunityResourceDetailOut,
  CommunityResourceKind,
  CommunityResourceSummaryOut,
  ExamExtractOut,
  SubjectId,
} from "../types";
import { ApiRequestOptions, UPLOAD_TIMEOUT_MS, apiFetch } from "./http";

// ---------------------------------------------------------------------------
// Community Marketplace & AI Exam Extractor Endpoints (SPEC.md §4.5)
// ---------------------------------------------------------------------------

export async function fetchCommunityResources(
  filters?: {
    kind?: CommunityResourceKind | "all";
    subject?: SubjectId | "all";
    grade?: number | "all";
    book?: BookSeries;
    min_rating?: number | "all";
    sort?: "newest" | "top_rated" | "most_saved" | "most_remixed";
    q?: string;
    limit?: number;
    offset?: number;
  },
  options?: ApiRequestOptions
): Promise<CommunityListResponse> {
  const params = new URLSearchParams();
  if (filters?.kind && filters.kind !== "all") params.set("kind", filters.kind);
  if (filters?.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters?.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters?.book && filters.book !== "ALL") params.set("book", filters.book);
  if (filters?.min_rating !== undefined && filters.min_rating !== "all") {
    params.set("min_rating", String(filters.min_rating));
  }
  if (filters?.sort) params.set("sort", filters.sort);
  if (filters?.q?.trim()) params.set("q", filters.q.trim());
  if (filters?.limit !== undefined) params.set("limit", String(filters.limit));
  if (filters?.offset !== undefined) params.set("offset", String(filters.offset));
  const qs = params.toString();
  return apiFetch<CommunityListResponse>(
    `/api/community/resources${qs ? `?${qs}` : ""}`,
    undefined,
    options
  );
}

export async function fetchCommunityCollections(): Promise<CommunityResourceSummaryOut[]> {
  return apiFetch<CommunityResourceSummaryOut[]>("/api/community/collections");
}

export async function fetchCommunityResourceDetail(
  resourceIdOrSlug: string
): Promise<CommunityResourceDetailOut> {
  return apiFetch<CommunityResourceDetailOut>(
    `/api/community/resources/${encodeURIComponent(resourceIdOrSlug)}`
  );
}

export async function uploadCommunityFile(
  file: File,
  options?: ApiRequestOptions
): Promise<{
  file_url: string;
  file_name: string;
  mime_type: string;
  size_bytes: number;
  storage_provider: string;
}> {
  const fd = new FormData();
  fd.append("file", file);
  return apiFetch(
    "/api/community/upload",
    {
      method: "POST",
      body: fd,
    },
    { timeoutMs: UPLOAD_TIMEOUT_MS, ...options }
  );
}

export async function extractExamWithAi(
  payload: {
    file?: File | null;
    raw_text?: string;
    subject_id?: SubjectId;
    grade?: number;
    title?: string;
  },
  options?: ApiRequestOptions
): Promise<ExamExtractOut> {
  const fd = new FormData();
  if (payload.file) fd.append("file", payload.file);
  if (payload.raw_text !== undefined) fd.append("raw_text", payload.raw_text);
  if (payload.subject_id) fd.append("subject_id", payload.subject_id);
  if (payload.grade !== undefined) fd.append("grade", String(payload.grade));
  if (payload.title) fd.append("title", payload.title);
  return apiFetch<ExamExtractOut>(
    "/api/ai/extract-exam",
    {
      method: "POST",
      body: fd,
    },
    { timeoutMs: UPLOAD_TIMEOUT_MS, ...options }
  );
}

export async function publishCommunityResource(
  payload: CommunityPublishPayload
): Promise<CommunityResourceDetailOut> {
  return apiFetch<CommunityResourceDetailOut>("/api/community/resources", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function rateCommunityResource(
  resourceId: string,
  stars: number,
  review_text = ""
): Promise<CommunityResourceDetailOut> {
  return apiFetch<CommunityResourceDetailOut>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/rate`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ stars, review_text }),
    }
  );
}

export async function postCommunityComment(
  resourceId: string,
  payload: {
    kind: "comment" | "issue_report";
    question_ref?: string;
    body_markdown: string;
  }
): Promise<CommunityCommentOut> {
  return apiFetch<CommunityCommentOut>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/comments`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export async function updateCommunityCommentStatus(
  commentId: string,
  status: "open" | "resolved"
): Promise<CommunityCommentOut> {
  return apiFetch<CommunityCommentOut>(
    `/api/community/comments/${encodeURIComponent(commentId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status }),
    }
  );
}

export async function deleteCommunityComment(commentId: string): Promise<void> {
  await apiFetch(`/api/community/comments/${encodeURIComponent(commentId)}`, {
    method: "DELETE",
  });
}

export async function toggleSaveCommunityResource(
  resourceId: string
): Promise<{ is_saved: boolean; saves_count: number }> {
  return apiFetch<{ is_saved: boolean; saves_count: number }>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/save`,
    {
      method: "POST",
    }
  );
}

export async function remixCommunityResource(
  resourceId: string
): Promise<CommunityRemixOut> {
  return apiFetch<CommunityRemixOut>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/remix`,
    {
      method: "POST",
    }
  );
}

export async function deleteCommunityResource(resourceId: string): Promise<void> {
  await apiFetch(`/api/community/resources/${encodeURIComponent(resourceId)}`, {
    method: "DELETE",
  });
}
