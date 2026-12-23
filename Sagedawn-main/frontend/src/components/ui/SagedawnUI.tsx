import React from "react";
import { Inbox } from "lucide-react";

export const PageSkeleton: React.FC<{ label?: string }> = ({
  label = "Đang tải không gian học tập...",
}) => (
  <div
    className="max-w-[1320px] mx-auto px-4 sm:px-7 py-6 space-y-5 animate-pulse"
    role="status"
    aria-live="polite"
    aria-label={label}
  >
    <div className="glass-card-3d rounded-[24px] p-5 sm:p-6 flex items-center justify-between gap-4">
      <div className="space-y-2.5">
        <div className="h-4 w-32 rounded-full bg-indigo-200/75" />
        <div className="h-7 w-64 max-w-[70vw] rounded-xl bg-indigo-100/90" />
      </div>
      <div className="h-9 w-28 rounded-full bg-indigo-100/80 shrink-0" />
    </div>
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      {[0, 1, 2].map((i) => (
        <div
          key={i}
          className="h-44 rounded-2xl glass-card-3d p-4 space-y-3"
        >
          <div className="h-4 w-24 rounded-full bg-indigo-100" />
          <div className="h-5 w-4/5 rounded-lg bg-slate-200/80" />
          <div className="h-3.5 w-full rounded bg-slate-100/90" />
          <div className="h-3.5 w-2/3 rounded bg-slate-100/90" />
        </div>
      ))}
    </div>
    <div className="text-center text-xs font-semibold text-slate-600 pt-1">{label}</div>
  </div>
);

export const EmptyStateCard: React.FC<{
  icon?: React.ReactNode;
  title: string;
  description: string;
  action?: React.ReactNode;
}> = ({ icon, title, description, action }) => (
  <div className="rounded-3xl glass-card-3d p-8 sm:p-10 text-center space-y-3.5">
    <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-indigo-50 to-sky-50 border border-indigo-200/80 text-indigo-600 flex items-center justify-center mx-auto shadow-2xs">
      {icon ?? <Inbox className="w-6 h-6" />}
    </div>
    <div className="space-y-1.5 max-w-md mx-auto">
      <h3 className="font-display font-extrabold text-base sm:text-lg text-[#0F2152]">{title}</h3>
      <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">{description}</p>
    </div>
    {action && <div className="pt-1.5">{action}</div>}
  </div>
);
