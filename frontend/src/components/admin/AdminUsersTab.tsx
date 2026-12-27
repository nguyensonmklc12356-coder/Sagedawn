import React from "react";
import { Ban, Crown, Edit3, Search, Shield, Trash2, Unlock, UserPlus } from "lucide-react";
import type { AdminUserOut } from "../../types";
import { ROLE_BADGE, formatAdminDate } from "./constants";

interface AdminUsersTabProps {
  currentUserId: string;
  users: AdminUserOut[];
  loading: boolean;
  busy: boolean;
  search: string;
  roleFilter: string;
  statusFilter: "all" | "active" | "banned";
  onSearchChange: (val: string) => void;
  onRoleFilterChange: (val: string) => void;
  onStatusFilterChange: (val: "all" | "active" | "banned") => void;
  onAddUser: () => void;
  onEditUser: (u: AdminUserOut) => void;
  onBanUser: (u: AdminUserOut) => void;
  onUnbanUser: (u: AdminUserOut) => void;
  onDeleteUser: (u: AdminUserOut) => void;
}

export const AdminUsersTab: React.FC<AdminUsersTabProps> = ({
  currentUserId,
  users,
  loading,
  busy,
  search,
  roleFilter,
  statusFilter,
  onSearchChange,
  onRoleFilterChange,
  onStatusFilterChange,
  onAddUser,
  onEditUser,
  onBanUser,
  onUnbanUser,
  onDeleteUser,
}) => (
  <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
    <div className="flex flex-wrap items-center justify-between gap-3">
      <div className="flex flex-wrap items-center gap-2 flex-1 min-w-[240px]">
        <div className="relative flex-1 min-w-[200px]">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Tìm theo tên, email, trường..."
            className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
          />
        </div>
        <select
          value={roleFilter}
          onChange={(e) => onRoleFilterChange(e.target.value)}
          className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
        >
          <option value="all">Mọi vai trò</option>
          <option value="admin">Admin</option>
          <option value="teacher">Giáo viên</option>
          <option value="student">Học sinh</option>
        </select>
        <select
          value={statusFilter}
          onChange={(e) => onStatusFilterChange(e.target.value as "all" | "active" | "banned")}
          className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
        >
          <option value="all">Mọi trạng thái</option>
          <option value="active">Đang hoạt động</option>
          <option value="banned">Đã bị Ban</option>
        </select>
      </div>

      <button
        type="button"
        onClick={onAddUser}
        className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 text-white text-xs sm:text-sm font-bold shadow-md hover:brightness-105"
      >
        <UserPlus className="w-4 h-4" />
        Thêm tài khoản
      </button>
    </div>

    <div className="overflow-x-auto">
      <table className="w-full text-left border-collapse text-xs sm:text-sm">
        <thead>
          <tr className="border-b border-slate-200 text-[11px] uppercase tracking-wider text-slate-500">
            <th className="py-2.5 px-3">Người dùng</th>
            <th className="py-2.5 px-3">Vai trò</th>
            <th className="py-2.5 px-3">Trạng thái</th>
            <th className="py-2.5 px-3">Hoạt động</th>
            <th className="py-2.5 px-3 text-right">Thao tác</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {users.map((u) => {
            const badge = ROLE_BADGE[u.role] || ROLE_BADGE.student;
            return (
              <tr key={u.id} className="hover:bg-indigo-50/40 transition-colors">
                <td className="py-3 px-3">
                  <div className="flex items-center gap-2.5">
                    <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white font-bold text-xs flex items-center justify-center shrink-0">
                      {u.full_name.slice(0, 2).toUpperCase()}
                    </div>
                    <div className="min-w-0">
                      <div className="font-bold text-slate-900 flex items-center gap-1.5 flex-wrap">
                        <span className="truncate">{u.full_name}</span>
                        {u.is_super_admin && (
                          <span className="inline-flex items-center gap-0.5 px-1.5 py-0.5 rounded-md bg-amber-100 text-amber-800 text-[10px] font-extrabold border border-amber-300">
                            <Crown className="w-3 h-3" />
                            Super Admin
                          </span>
                        )}
                      </div>
                      <div className="text-[11px] text-slate-500 truncate">{u.email}</div>
                      {(u.grade || u.school) && (
                        <div className="text-[10.5px] text-slate-400 truncate">
                          {u.grade ? `Lớp ${u.grade}` : ""}
                          {u.grade && u.school ? " · " : ""}
                          {u.school || ""}
                        </div>
                      )}
                    </div>
                  </div>
                </td>
                <td className="py-3 px-3">
                  <span
                    className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${badge.cls}`}
                  >
                    <Shield className="w-3 h-3" />
                    {badge.label}
                  </span>
                </td>
                <td className="py-3 px-3">
                  {u.is_active ? (
                    <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200 text-[11px] font-bold">
                      Hoạt động
                    </span>
                  ) : (
                    <div className="space-y-0.5">
                      <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-rose-100 text-rose-700 border border-rose-300 text-[11px] font-bold">
                        <Ban className="w-3 h-3" />
                        Đã Ban
                      </span>
                      {u.ban_reason && (
                        <div
                          className="text-[10.5px] text-rose-600 max-w-[200px] truncate"
                          title={u.ban_reason}
                        >
                          {u.ban_reason}
                        </div>
                      )}
                    </div>
                  )}
                </td>
                <td className="py-3 px-3 text-[11px] text-slate-600">
                  <div>
                    {u.exam_attempts_count} lượt thi · {u.community_resources_count} học liệu
                  </div>
                  <div className="text-slate-400">Đăng nhập: {formatAdminDate(u.last_login_at)}</div>
                </td>
                <td className="py-3 px-3">
                  <div className="flex items-center justify-end gap-1.5 flex-wrap">
                    <button
                      type="button"
                      disabled={busy}
                      onClick={() => onEditUser(u)}
                      className="px-2.5 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-[11px] font-bold inline-flex items-center gap-1"
                    >
                      <Edit3 className="w-3.5 h-3.5" />
                      Sửa
                    </button>

                    {!u.is_super_admin && u.id !== currentUserId && (
                      <>
                        {u.is_active ? (
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => onBanUser(u)}
                            className="px-2.5 py-1.5 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 text-[11px] font-bold inline-flex items-center gap-1"
                          >
                            <Ban className="w-3.5 h-3.5" />
                            Ban
                          </button>
                        ) : (
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => onUnbanUser(u)}
                            className="px-2.5 py-1.5 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-[11px] font-bold inline-flex items-center gap-1"
                          >
                            <Unlock className="w-3.5 h-3.5" />
                            Mở khóa
                          </button>
                        )}

                        <button
                          type="button"
                          disabled={busy}
                          onClick={() => onDeleteUser(u)}
                          className="px-2.5 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-[11px] font-bold inline-flex items-center gap-1"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                          Xóa
                        </button>
                      </>
                    )}
                  </div>
                </td>
              </tr>
            );
          })}
          {!loading && users.length === 0 && (
            <tr>
              <td colSpan={5} className="py-8 text-center text-slate-400 text-sm">
                Không tìm thấy tài khoản nào phù hợp.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  </div>
);
