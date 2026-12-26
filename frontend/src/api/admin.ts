import type {
  AdminCommentItemOut,
  AdminCommunityResourceItemOut,
  AdminCommunityResourceUpdatePayload,
  AdminExamItemOut,
  AdminExamUpdatePayload,
  AdminLessonCreatePayload,
  AdminLessonItemOut,
  AdminLessonUpdatePayload,
  AdminStatsOut,
  AdminUserCreatePayload,
  AdminUserOut,
  AdminUserUpdatePayload,
} from "../types";
import { invalidateLessonCache } from "./curriculum";
import { apiFetch } from "./http";

// ---------------------------------------------------------------------------
// Admin Management API
// ---------------------------------------------------------------------------

export async function fetchAdminStats(): Promise<AdminStatsOut> {
  return apiFetch<AdminStatsOut>("/api/admin/stats");
}

export async function fetchAdminUsers(params?: {
  q?: string;
  role?: string;
  status?: "all" | "active" | "banned";
}): Promise<AdminUserOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.role) sp.set("role", params.role);
  if (params?.status) sp.set("status", params.status);
  const qs = sp.toString();
  return apiFetch<AdminUserOut[]>(`/api/admin/users${qs ? `?${qs}` : ""}`);
}

export async function createAdminUser(payload: AdminUserCreatePayload): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>("/api/admin/users", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function updateAdminUser(
  userId: string,
  payload: AdminUserUpdatePayload
): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>(`/api/admin/users/${encodeURIComponent(userId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function banAdminUser(userId: string, reason?: string): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>(`/api/admin/users/${encodeURIComponent(userId)}/ban`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ reason: reason || null }),
  });
}

export async function unbanAdminUser(userId: string): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>(`/api/admin/users/${encodeURIComponent(userId)}/unban`, {
    method: "POST",
  });
}

export async function deleteAdminUser(userId: string): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/users/${encodeURIComponent(userId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminLessons(params?: {
  q?: string;
  subject?: string;
  grade?: number;
}): Promise<AdminLessonItemOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.subject) sp.set("subject", params.subject);
  if (params?.grade) sp.set("grade", String(params.grade));
  const qs = sp.toString();
  return apiFetch<AdminLessonItemOut[]>(`/api/admin/lessons${qs ? `?${qs}` : ""}`);
}

export async function createAdminLesson(
  payload: AdminLessonCreatePayload
): Promise<AdminLessonItemOut> {
  const created = await apiFetch<AdminLessonItemOut>("/api/admin/lessons", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  invalidateLessonCache();
  return created;
}

export async function updateAdminLesson(
  lessonId: string,
  payload: AdminLessonUpdatePayload
): Promise<AdminLessonItemOut> {
  const updated = await apiFetch<AdminLessonItemOut>(
    `/api/admin/lessons/${encodeURIComponent(lessonId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
  invalidateLessonCache();
  return updated;
}

export async function deleteAdminLesson(
  lessonId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  const deleted = await apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/lessons/${encodeURIComponent(lessonId)}`,
    { method: "DELETE" }
  );
  invalidateLessonCache();
  return deleted;
}

export async function fetchAdminExams(params?: {
  q?: string;
  subject?: string;
  grade?: number;
}): Promise<AdminExamItemOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.subject) sp.set("subject", params.subject);
  if (params?.grade) sp.set("grade", String(params.grade));
  const qs = sp.toString();
  return apiFetch<AdminExamItemOut[]>(`/api/admin/exams${qs ? `?${qs}` : ""}`);
}

export async function updateAdminExam(
  examId: string,
  payload: AdminExamUpdatePayload
): Promise<AdminExamItemOut> {
  return apiFetch<AdminExamItemOut>(`/api/admin/exams/${encodeURIComponent(examId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function deleteAdminExam(
  examId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/exams/${encodeURIComponent(examId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminCommunityResources(params?: {
  q?: string;
  subject?: string;
}): Promise<AdminCommunityResourceItemOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.subject) sp.set("subject", params.subject);
  const qs = sp.toString();
  return apiFetch<AdminCommunityResourceItemOut[]>(
    `/api/admin/community/resources${qs ? `?${qs}` : ""}`
  );
}

export async function updateAdminCommunityResource(
  resourceId: string,
  payload: AdminCommunityResourceUpdatePayload
): Promise<AdminCommunityResourceItemOut> {
  return apiFetch<AdminCommunityResourceItemOut>(
    `/api/admin/community/resources/${encodeURIComponent(resourceId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export async function deleteAdminCommunityResource(
  resourceId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/community/resources/${encodeURIComponent(resourceId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminComments(): Promise<AdminCommentItemOut[]> {
  return apiFetch<AdminCommentItemOut[]>("/api/admin/community/comments");
}

export async function updateAdminComment(
  commentId: string,
  status: "open" | "resolved"
): Promise<AdminCommentItemOut> {
  return apiFetch<AdminCommentItemOut>(
    `/api/admin/community/comments/${encodeURIComponent(commentId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status }),
    }
  );
}

export async function deleteAdminComment(
  commentId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/community/comments/${encodeURIComponent(commentId)}`,
    { method: "DELETE" }
  );
}
