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
  <div className="dp-card p-5 sm:p-6 space-y-5">
    <div className="flex flex-wrap items-center justify-between gap-3">
      <div className="flex flex-wrap items-center gap-2.5 flex-1 min-w-[240px]">
        <div className="relative flex-1 min-w-[200px]">
          <Search className="w-4 h-4 text-[#64708c] absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Tìm theo tên, email, trường..."
            className="dp-input !pl-10 text-xs sm:text-sm"
          />
        </div>
        <select
          value={roleFilter}
          onChange={(e) => onRoleFilterChange(e.target.value)}
          className="dp-select !w-auto text-xs font-semibold"
        >
          <option value="all">Mọi vai trò</option>
          <option value="admin">Admin</option>
          <option value="teacher">Giáo viên</option>
          <option value="student">Học sinh</option>
        </select>
        <select
          value={statusFilter}
          onChange={(e) => onStatusFilterChange(e.target.value as "all" | "active" | "banned")}
          className="dp-select !w-auto text-xs font-semibold"
        >
          <option value="all">Mọi trạng thái</option>
          <option value="active">Đang hoạt động</option>
          <option value="banned">Đã bị Ban</option>
        </select>
      </div>

      <button type="button" onClick={onAddUser} className="dp-btn-primary text-xs sm:text-sm">
        <UserPlus size={15} />
        Thêm tài khoản
      </button>
    </div>

    <div className="overflow-x-auto rounded-2xl border border-[#222f5c1a]">
      <table className="w-full text-left border-collapse text-xs sm:text-sm">
        <thead className="bg-[#f5f7fe] border-b border-[#222f5c16] text-[11px] uppercase tracking-wider text-[#52607a]">
          <tr>
            <th className="py-3 px-4">Người dùng</th>
            <th className="py-3 px-4">Vai trò</th>
            <th className="py-3 px-4">Trạng thái</th>
            <th className="py-3 px-4">Hoạt động</th>
            <th className="py-3 px-4 text-right">Thao tác</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-[#222f5c10]">
          {users.map((u) => {
            const badge = ROLE_BADGE[u.role] || ROLE_BADGE.student;
            return (
              <tr key={u.id} className="hover:bg-[#fafbff] transition-colors">
                <td className="py-3.5 px-4">
                  <div className="flex items-center gap-3">
                    <div className="w-9 h-9 rounded-full bg-[#eceeff] text-[#414ee8] font-extrabold text-xs flex items-center justify-center shrink-0">
                      {u.full_name.slice(0, 2).toUpperCase()}
                    </div>
                    <div className="min-w-0">
                      <div className="font-bold text-[#182449] flex items-center gap-1.5 flex-wrap">
                        <span className="truncate">{u.full_name}</span>
                        {u.is_super_admin && (
                          <span className="inline-flex items-center gap-0.5 px-1.5 py-0.5 rounded-md bg-[#fff4d1] text-[#8a5108] text-[10px] font-extrabold border border-[#ecc054]">
                            <Crown className="w-3 h-3" />
                            Super Admin
                          </span>
                        )}
                      </div>
                      <div className="text-[11.5px] text-[#52607a] truncate">{u.email}</div>
                      {(u.grade || u.school) && (
                        <div className="text-[11px] text-[#75809c] truncate">
                          {u.grade ? `Lớp ${u.grade}` : ""}
                          {u.grade && u.school ? " · " : ""}
                          {u.school || ""}
                        </div>
                      )}
                    </div>
                  </div>
                </td>
                <td className="py-3.5 px-4">
                  <span
                    className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${badge.cls}`}
                  >
                    <Shield className="w-3 h-3" />
                    {badge.label}
                  </span>
                </td>
                <td className="py-3.5 px-4">
                  {u.is_active ? (
                    <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-[#dcf7f2] text-[#0f6d63] text-[11px] font-bold">
                      Hoạt động
                    </span>
                  ) : (
                    <div className="space-y-0.5">
                      <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-[#ffe8ec] text-[#c23346] text-[11px] font-bold">
                        <Ban className="w-3 h-3" />
                        Đã Ban
                      </span>
                      {u.ban_reason && (
                        <div
                          className="text-[10.5px] text-[#c23346] max-w-[200px] truncate"
                          title={u.ban_reason}
                        >
                          {u.ban_reason}
                        </div>
                      )}
                    </div>
                  )}
                </td>
                <td className="py-3.5 px-4 text-xs text-[#52607a]">
                  <div>
                    {u.exam_attempts_count} lượt thi · {u.community_resources_count} học liệu
                  </div>
                  <div className="text-[11px] text-[#75809c]">
                    Đăng nhập: {formatAdminDate(u.last_login_at)}
                  </div>
                </td>
                <td className="py-3.5 px-4">
                  <div className="flex items-center justify-end gap-1.5 flex-wrap">
                    <button
                      type="button"
                      disabled={busy}
                      onClick={() => onEditUser(u)}
                      className="px-2.5 py-1.5 rounded-lg bg-[#eceeff] hover:bg-[#dfe3ff] text-[#3542c8] text-xs font-bold inline-flex items-center gap-1"
                    >
                      <Edit3 size={13} />
                      Sửa
                    </button>

                    {!u.is_super_admin && u.id !== currentUserId && (
                      <>
                        {u.is_active ? (
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => onBanUser(u)}
                            className="px-2.5 py-1.5 rounded-lg bg-[#fff4d1] hover:bg-[#ffe9aa] text-[#8a5108] text-xs font-bold inline-flex items-center gap-1"
                          >
                            <Ban size={13} />
                            Ban
                          </button>
                        ) : (
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => onUnbanUser(u)}
                            className="px-2.5 py-1.5 rounded-lg bg-[#dcf7f2] hover:bg-[#c5f0e8] text-[#0f6d63] text-xs font-bold inline-flex items-center gap-1"
                          >
                            <Unlock size={13} />
                            Mở khóa
                          </button>
                        )}

                        <button
                          type="button"
                          disabled={busy}
                          onClick={() => onDeleteUser(u)}
                          className="px-2.5 py-1.5 rounded-lg bg-[#ffe8ec] hover:bg-[#ffd5dc] text-[#c23346] text-xs font-bold inline-flex items-center gap-1"
                        >
                          <Trash2 size={13} />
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
              <td colSpan={5} className="py-10 text-center text-[#75809c] text-sm">
                Không tìm thấy tài khoản nào phù hợp.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  </div>
);
