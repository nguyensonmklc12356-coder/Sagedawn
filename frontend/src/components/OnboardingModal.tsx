import React, { useEffect, useState } from "react";
import { GraduationCap, MapPin, School, Sparkles, UserCheck } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { GradeFilter } from "../types";

interface OnboardingModalProps {
  isOpen: boolean;
  defaultGrade: GradeFilter;
  onClose: () => void;
  onGradeSync?: (grade: GradeFilter) => void;
}

const VIETNAM_PROVINCES = [
  "Hà Nội",
  "TP. Hồ Chí Minh",
  "Đà Nẵng",
  "Hải Phòng",
  "Cần Thơ",
  "An Giang",
  "Bà Rịa - Vũng Tàu",
  "Bắc Giang",
  "Bắc Ninh",
  "Bến Tre",
  "Bình Định",
  "Bình Dương",
  "Bình Phước",
  "Bình Thuận",
  "Cà Mau",
  "Đắk Lắk",
  "Đồng Nai",
  "Đồng Tháp",
  "Gia Lai",
  "Hà Giang",
  "Hà Nam",
  "Hà Tĩnh",
  "Hải Dương",
  "Hòa Bình",
  "Huế",
  "Hưng Yên",
  "Khánh Hòa",
  "Kiên Giang",
  "Lâm Đồng",
  "Lạng Sơn",
  "Lào Cai",
  "Long An",
  "Nam Định",
  "Nghệ An",
  "Ninh Bình",
  "Phú Thọ",
  "Phú Yên",
  "Quảng Bình",
  "Quảng Nam",
  "Quảng Ngãi",
  "Quảng Ninh",
  "Quảng Trị",
  "Sóc Trăng",
  "Sơn La",
  "Tây Ninh",
  "Thái Bình",
  "Thái Nguyên",
  "Thanh Hóa",
  "Tiền Giang",
  "Trà Vinh",
  "Tuyên Quang",
  "Vĩnh Long",
  "Vĩnh Phúc",
  "Yên Bái",
];

export const OnboardingModal: React.FC<OnboardingModalProps> = ({
  isOpen,
  defaultGrade,
  onClose,
  onGradeSync,
}) => {
  const { user, updateProfile, skipOnboarding } = useAuth();

  const resolvedDefaultGrade: 10 | 11 | 12 =
    user?.grade === 10 || user?.grade === 11 || user?.grade === 12
      ? user.grade
      : defaultGrade === 10 || defaultGrade === 11 || defaultGrade === 12
      ? defaultGrade
      : 12;

  const [selectedGrade, setSelectedGrade] = useState<10 | 11 | 12>(resolvedDefaultGrade);
  const [role, setRole] = useState<"student" | "teacher">(
    user?.role === "teacher" ? "teacher" : "student"
  );
  const [school, setSchool] = useState(user?.school || "");
  const [province, setProvince] = useState(user?.province || "");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    if (!isOpen) return;
    setSelectedGrade(
      user?.grade === 10 || user?.grade === 11 || user?.grade === 12
        ? user.grade
        : defaultGrade === 10 || defaultGrade === 11 || defaultGrade === 12
        ? defaultGrade
        : 12
    );
    setRole(user?.role === "teacher" ? "teacher" : "student");
    setSchool(user?.school || "");
    setProvince(user?.province || "");
    setErr(null);
  }, [isOpen, user, defaultGrade]);

  if (!isOpen || !user) return null;

  const handleComplete = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setErr(null);
    try {
      const updated = await updateProfile({
        grade: selectedGrade,
        role,
        school: school.trim() || null,
        province: province.trim() || null,
        onboarding_completed: true,
      });
      if (updated.grade && onGradeSync) {
        onGradeSync(updated.grade);
      } else if (onGradeSync) {
        onGradeSync(selectedGrade);
      }
      onClose();
    } catch (error) {
      setErr(error instanceof Error ? error.message : "Không thể hoàn tất thiết lập hồ sơ");
    } finally {
      setBusy(false);
    }
  };

  const handleSkip = async () => {
    setBusy(true);
    setErr(null);
    try {
      await skipOnboarding();
      onClose();
    } catch (error) {
      setErr(error instanceof Error ? error.message : "Không thể bỏ qua thiết lập");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div
      data-testid="onboarding-modal"
      className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 overflow-y-auto"
    >
      <div className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-4 sm:p-6 text-slate-900 space-y-5 my-auto min-w-0">
        <div className="flex items-start gap-3">
          <div className="w-11 h-11 rounded-2xl bg-gradient-to-br from-indigo-600 to-sky-500 text-white flex items-center justify-center shadow-md shrink-0">
            <Sparkles className="w-5 h-5" />
          </div>
          <div className="min-w-0">
            <h3 className="font-display font-extrabold text-lg text-slate-900 leading-tight">
              Chào mừng {user.full_name} đến với Sagedawn!
            </h3>
            <p className="text-xs text-slate-500 mt-1">
              Chọn nhanh thông tin học tập để cá nhân hóa lộ trình Toán – Lý – Hóa GDPT 2018.
            </p>
          </div>
        </div>

        {err && (
          <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-medium text-rose-700">
            {err}
          </div>
        )}

        <form onSubmit={handleComplete} className="space-y-4">
          <div className="space-y-1.5">
            <span className="text-xs font-bold text-slate-700 flex items-center gap-1.5">
              <GraduationCap className="w-3.5 h-3.5 text-indigo-600" />
              Khối lớp đang theo học / giảng dạy
            </span>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
              {([10, 11, 12] as const).map((g) => (
                <button
                  key={g}
                  type="button"
                  disabled={busy}
                  onClick={() => setSelectedGrade(g)}
                  className={`py-2.5 rounded-xl text-xs font-bold border transition-all ${
                    selectedGrade === g
                      ? "bg-indigo-600 text-white border-indigo-600 shadow-sm"
                      : "bg-slate-50 hover:bg-indigo-50/60 border-slate-200 text-slate-700"
                  }`}
                >
                  Lớp {g}
                </button>
              ))}
            </div>
          </div>

          <div className="space-y-1.5">
            <span className="text-xs font-bold text-slate-700 flex items-center gap-1.5">
              <UserCheck className="w-3.5 h-3.5 text-indigo-600" />
              Vai trò
            </span>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
              {(
                [
                  { id: "student", label: "Học sinh" },
                  { id: "teacher", label: "Giáo viên" },
                ] as const
              ).map((item) => (
                <button
                  key={item.id}
                  type="button"
                  disabled={busy}
                  onClick={() => setRole(item.id)}
                  className={`py-2.5 rounded-xl text-xs font-bold border transition-all ${
                    role === item.id
                      ? "bg-indigo-50 text-indigo-700 border-indigo-400"
                      : "bg-slate-50 hover:bg-slate-100 border-slate-200 text-slate-700"
                  }`}
                >
                  {item.label}
                </button>
              ))}
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
            <label className="block space-y-1">
              <span className="text-[11px] font-bold text-slate-600 flex items-center gap-1">
                <School className="w-3 h-3 text-indigo-500" />
                Trường THPT (tùy chọn)
              </span>
              <input
                type="text"
                value={school}
                onChange={(e) => setSchool(e.target.value)}
                placeholder="VD: THPT Chu Văn An"
                className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs focus:outline-none focus:ring-2 focus:ring-indigo-200"
              />
            </label>

            <label className="block space-y-1">
              <span className="text-[11px] font-bold text-slate-600 flex items-center gap-1">
                <MapPin className="w-3 h-3 text-indigo-500" />
                Tỉnh / Thành phố (tùy chọn)
              </span>
              <input
                type="text"
                list="sagedawn-vn-provinces"
                value={province}
                onChange={(e) => setProvince(e.target.value)}
                placeholder="VD: Hà Nội"
                className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs focus:outline-none focus:ring-2 focus:ring-indigo-200"
              />
              <datalist id="sagedawn-vn-provinces">
                {VIETNAM_PROVINCES.map((p) => (
                  <option key={p} value={p} />
                ))}
              </datalist>
            </label>
          </div>

          <div className="pt-2 flex flex-wrap items-center gap-2.5">
            <button
              type="submit"
              disabled={busy}
              className="flex-1 py-2.5 px-4 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 hover:brightness-105 text-white text-xs font-bold shadow-md disabled:opacity-50"
            >
              {busy ? "Đang lưu..." : "Hoàn tất & Bắt đầu học"}
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => void handleSkip()}
              className="px-4 py-2.5 rounded-xl border border-slate-200 bg-slate-50 hover:bg-slate-100 text-slate-600 text-xs font-bold disabled:opacity-50"
            >
              Bỏ qua
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
