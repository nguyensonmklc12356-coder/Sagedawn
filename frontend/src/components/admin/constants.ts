import type { UserRole } from "../../types";

export type AdminTab = "users" | "lessons" | "exams" | "community";

export const SUBJECT_LABELS: Readonly<Record<string, string>> = {
  math: "Toán học",
  physics: "Vật lý",
  chemistry: "Hóa học",
};

export const ROLE_BADGE: Readonly<Record<UserRole, { label: string; cls: string }>> = {
  admin: {
    label: "Admin",
    cls: "bg-amber-100 text-amber-800 border-amber-300",
  },
  teacher: {
    label: "Giáo viên",
    cls: "bg-indigo-100 text-indigo-800 border-indigo-200",
  },
  student: {
    label: "Học sinh",
    cls: "bg-slate-100 text-slate-700 border-slate-200",
  },
};

export function formatAdminDate(iso?: string | null): string {
  if (!iso) return "—";
  try {
    return new Date(iso).toLocaleString("vi-VN", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return iso;
  }
}
