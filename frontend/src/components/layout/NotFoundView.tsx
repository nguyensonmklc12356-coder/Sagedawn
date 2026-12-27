import React from "react";
import { BookOpen, Home } from "lucide-react";
import { useLanguage } from "../../context/LanguageContext";
import { EmptyStateCard } from "../ui/SagedawnUI";

interface NotFoundViewProps {
  notFoundPath: string;
  onGoHome: () => void;
  onBrowseTheory: () => void;
}

export const NotFoundView: React.FC<NotFoundViewProps> = ({
  notFoundPath,
  onGoHome,
  onBrowseTheory,
}) => {
  const { t } = useLanguage();

  return (
    <div className="max-w-2xl mx-auto w-full px-4 sm:px-7 py-14 sm:py-20">
      <EmptyStateCard
        icon={<span className="font-mono-num text-sm font-extrabold">404</span>}
        title={t("Không tìm thấy trang bạn yêu cầu", "Page not found")}
        description={
          notFoundPath
            ? t(
                `Đường dẫn "${notFoundPath}" không tồn tại hoặc không hợp lệ. Vui lòng quay lại Trang chủ để tiếp tục học tập.`,
                `The path "${notFoundPath}" does not exist or is invalid. Return home to continue learning.`
              )
            : t(
                "Đường dẫn bạn truy cập không tồn tại hoặc đã thay đổi.",
                "The page you requested does not exist or has moved."
              )
        }
        action={
          <div className="flex flex-wrap items-center justify-center gap-2.5">
            <button
              type="button"
              onClick={onGoHome}
              className="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] hover:brightness-105 text-white text-xs sm:text-sm font-bold shadow-md transition-all"
            >
              <Home className="w-4 h-4" />
              {t("Về Trang chủ", "Back to Home")}
            </button>
            <button
              type="button"
              onClick={onBrowseTheory}
              className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-white hover:bg-slate-50 border border-indigo-200 text-indigo-700 text-xs sm:text-sm font-bold shadow-xs transition-colors"
            >
              <BookOpen className="w-4 h-4" />
              {t("Xem Lý thuyết", "Browse Theory")}
            </button>
          </div>
        }
      />
    </div>
  );
};
