import React, { useState } from "react";
import { Ban, X } from "lucide-react";
import type {
  AdminUserCreatePayload,
  AdminUserOut,
  AdminUserUpdatePayload,
  UserRole,
} from "../../types";

interface AddUserModalProps {
  busy: boolean;
  onClose: () => void;
  onSubmit: (payload: AdminUserCreatePayload) => Promise<boolean>;
}

export const AddUserModal: React.FC<AddUserModalProps> = ({ busy, onClose, onSubmit }) => {
  const [email, setEmail] = useState("");
  const [fullName, setFullName] = useState("");
  const [role, setRole] = useState<UserRole>("student");
  const [grade, setGrade] = useState<10 | 11 | 12 | "">("");
  const [school, setSchool] = useState("");
  const [province, setProvince] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = await onSubmit({
      email: email.trim(),
      full_name: fullName.trim(),
      role,
      grade: grade === "" ? null : grade,
      school: school.trim() || null,
      province: province.trim() || null,
    });
    if (ok) onClose();
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-4"
      >
        <div className="flex items-center justify-between">
          <h3 className="font-display font-extrabold text-lg text-slate-900">Thêm tài khoản mới</h3>
          <button type="button" onClick={onClose} className="p-1.5 rounded-full bg-slate-100">
            <X className="w-4 h-4" />
          </button>
        </div>
        <div className="space-y-3">
          <label className="block space-y-1">
            <span className="text-xs font-bold text-slate-600">Email *</span>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="user@gmail.com"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </label>
          <label className="block space-y-1">
            <span className="text-xs font-bold text-slate-600">Họ và tên *</span>
            <input
              type="text"
              required
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              placeholder="Nguyễn Văn A"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </label>
          <div className="grid grid-cols-2 gap-2.5">
            <label className="block space-y-1">
              <span className="text-xs font-bold text-slate-600">Vai trò</span>
              <select
                value={role}
                onChange={(e) => setRole(e.target.value as UserRole)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
              >
                <option value="student">Học sinh</option>
                <option value="teacher">Giáo viên</option>
                <option value="admin">Admin</option>
              </select>
            </label>
            <label className="block space-y-1">
              <span className="text-xs font-bold text-slate-600">Khối lớp</span>
              <select
                value={grade}
                onChange={(e) =>
                  setGrade(e.target.value === "" ? "" : (Number(e.target.value) as 10 | 11 | 12))
                }
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
              >
                <option value="">Không chọn</option>
                <option value={10}>Lớp 10</option>
                <option value={11}>Lớp 11</option>
                <option value={12}>Lớp 12</option>
              </select>
            </label>
          </div>
          <div className="grid grid-cols-2 gap-2.5">
            <input
              type="text"
              value={school}
              onChange={(e) => setSchool(e.target.value)}
              placeholder="Trường học"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <input
              type="text"
              value={province}
              onChange={(e) => setProvince(e.target.value)}
              placeholder="Tỉnh / Thành phố"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </div>
        </div>
        <div className="flex justify-end gap-2 pt-2">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
          >
            Hủy
          </button>
          <button
            type="submit"
            disabled={busy}
            className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
          >
            {busy ? "Đang tạo..." : "Tạo tài khoản"}
          </button>
        </div>
      </form>
    </div>
  );
};

interface EditUserModalProps {
  user: AdminUserOut;
  busy: boolean;
  onClose: () => void;
  onSubmit: (userId: string, payload: AdminUserUpdatePayload) => Promise<boolean>;
}

export const EditUserModal: React.FC<EditUserModalProps> = ({ user, busy, onClose, onSubmit }) => {
  const [fullName, setFullName] = useState(user.full_name);
  const [email, setEmail] = useState(user.email);
  const [role, setRole] = useState<UserRole>(user.role);
  const [grade, setGrade] = useState<10 | 11 | 12 | "">(user.grade ?? "");
  const [school, setSchool] = useState(user.school || "");
  const [province, setProvince] = useState(user.province || "");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = await onSubmit(user.id, {
      full_name: fullName.trim(),
      email: email.trim(),
      role,
      grade: grade === "" ? null : grade,
      school: school.trim() || null,
      province: province.trim() || null,
    });
    if (ok) onClose();
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-4"
      >
        <div className="flex items-center justify-between">
          <h3 className="font-display font-extrabold text-lg text-slate-900">Chỉnh sửa tài khoản</h3>
          <button type="button" onClick={onClose} className="p-1.5 rounded-full bg-slate-100">
            <X className="w-4 h-4" />
          </button>
        </div>
        <div className="space-y-3">
          <label className="block space-y-1">
            <span className="text-xs font-bold text-slate-600">Email</span>
            <input
              type="email"
              required
              disabled={user.is_super_admin}
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm disabled:bg-slate-100"
            />
          </label>
          <label className="block space-y-1">
            <span className="text-xs font-bold text-slate-600">Họ và tên</span>
            <input
              type="text"
              required
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </label>
          <div className="grid grid-cols-2 gap-2.5">
            <label className="block space-y-1">
              <span className="text-xs font-bold text-slate-600">Vai trò</span>
              <select
                disabled={user.is_super_admin}
                value={role}
                onChange={(e) => setRole(e.target.value as UserRole)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm disabled:bg-slate-100"
              >
                <option value="student">Học sinh</option>
                <option value="teacher">Giáo viên</option>
                <option value="admin">Admin</option>
              </select>
            </label>
            <label className="block space-y-1">
              <span className="text-xs font-bold text-slate-600">Khối lớp</span>
              <select
                value={grade}
                onChange={(e) =>
                  setGrade(e.target.value === "" ? "" : (Number(e.target.value) as 10 | 11 | 12))
                }
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
              >
                <option value="">Không chọn</option>
                <option value={10}>Lớp 10</option>
                <option value={11}>Lớp 11</option>
                <option value={12}>Lớp 12</option>
              </select>
            </label>
          </div>
          <div className="grid grid-cols-2 gap-2.5">
            <input
              type="text"
              value={school}
              onChange={(e) => setSchool(e.target.value)}
              placeholder="Trường học"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <input
              type="text"
              value={province}
              onChange={(e) => setProvince(e.target.value)}
              placeholder="Tỉnh / Thành phố"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </div>
        </div>
        <div className="flex justify-end gap-2 pt-2">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
          >
            Hủy
          </button>
          <button
            type="submit"
            disabled={busy}
            className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
          >
            {busy ? "Đang lưu..." : "Lưu thay đổi"}
          </button>
        </div>
      </form>
    </div>
  );
};

interface BanUserModalProps {
  target: AdminUserOut;
  busy: boolean;
  onClose: () => void;
  onSubmit: (target: AdminUserOut, reason: string) => Promise<boolean>;
}

export const BanUserModal: React.FC<BanUserModalProps> = ({ target, busy, onClose, onSubmit }) => {
  const [reason, setReason] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = await onSubmit(target, reason);
    if (ok) onClose();
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md rounded-3xl bg-white border border-rose-200 shadow-2xl p-6 space-y-4"
      >
        <div className="flex items-center justify-between">
          <h3 className="font-display font-extrabold text-lg text-rose-700 flex items-center gap-2">
            <Ban className="w-5 h-5" />
            Khóa (Ban) tài khoản
          </h3>
          <button type="button" onClick={onClose} className="p-1.5 rounded-full bg-slate-100">
            <X className="w-4 h-4" />
          </button>
        </div>
        <p className="text-xs text-slate-600">
          Tài khoản <b>{target.full_name}</b> ({target.email}) sẽ bị đăng xuất và không thể đăng nhập
          lại cho đến khi được mở khóa.
        </p>
        <label className="block space-y-1">
          <span className="text-xs font-bold text-slate-600">Lý do khóa (tùy chọn)</span>
          <textarea
            rows={3}
            value={reason}
            onChange={(e) => setReason(e.target.value)}
            placeholder="VD: Spam bình luận / vi phạm nội quy..."
            className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
          />
        </label>
        <div className="flex justify-end gap-2 pt-1">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
          >
            Hủy
          </button>
          <button
            type="submit"
            disabled={busy}
            className="px-5 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-bold shadow-md disabled:opacity-50"
          >
            {busy ? "Đang khóa..." : "Xác nhận Ban"}
          </button>
        </div>
      </form>
    </div>
  );
};
