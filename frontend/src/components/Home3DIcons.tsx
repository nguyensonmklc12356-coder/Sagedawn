import React, { useId } from "react";

export const BrandCap3DIcon: React.FC<{ className?: string }> = ({ className = "w-14 h-12" }) => {
  const uid = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 72 72" className={className} aria-hidden="true">
      <defs>
        <linearGradient id={`${uid}-capTop`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#93C5FD" />
          <stop offset="50%" stopColor="#3B82F6" />
          <stop offset="100%" stopColor="#1D4ED8" />
        </linearGradient>
        <linearGradient id={`${uid}-capCrown`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#3B82F6" />
          <stop offset="100%" stopColor="#1E3A8A" />
        </linearGradient>
        <linearGradient id={`${uid}-capBook`} x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#BAE6FD" />
          <stop offset="50%" stopColor="#FFFFFF" />
          <stop offset="100%" stopColor="#7DD3FC" />
        </linearGradient>
      </defs>
      <ellipse cx="36" cy="56" rx="22" ry="6" fill="#38BDF8" opacity="0.28" />
      <path
        d="M13 49c9-3.5 17-2.2 23 2.5 6-4.7 14-6 23-2.5v8.5c-9-3.5-17-2.2-23 2.5-6-4.7-14-6-23-2.5V49z"
        fill={`url(#${uid}-capBook)`}
        stroke="#E0F2FE"
        strokeWidth="1"
      />
      <path d="M21 27v12.5c0 4.5 6.7 8 15 8s15-3.5 15-8V27H21z" fill={`url(#${uid}-capCrown)`} />
      <polygon
        points="36,10 62,22.5 36,35 10,22.5"
        fill={`url(#${uid}-capTop)`}
        stroke="#E0F2FE"
        strokeWidth="1.4"
        strokeLinejoin="round"
      />
      <polygon points="36,12 57,22 36,31 15,22" fill="#FFFFFF" opacity="0.16" />
      <ellipse cx="36" cy="22.5" rx="3.4" ry="1.8" fill="#FDE047" />
      <path d="M36 22.5 Q50 24.5 53 38" fill="none" stroke="#FACC15" strokeWidth="2.5" strokeLinecap="round" />
      <circle cx="53" cy="40" r="3" fill="#FDE047" />
    </svg>
  );
};

export const QuickFlask3DIcon: React.FC<{ className?: string }> = ({ className = "w-14 h-14" }) => {
  const uid = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 72 72" className={className} aria-hidden="true">
      <defs>
        <radialGradient id={`${uid}-flaskAura`} cx="50%" cy="55%" r="48%">
          <stop offset="0%" stopColor="#A78BFA" stopOpacity="0.45" />
          <stop offset="100%" stopColor="#6366F1" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${uid}-flaskShell`} x1="15%" y1="0%" x2="85%" y2="100%">
          <stop offset="0%" stopColor="#FFFFFF" stopOpacity="0.96" />
          <stop offset="50%" stopColor="#E0E7FF" stopOpacity="0.88" />
          <stop offset="100%" stopColor="#A5B4FC" stopOpacity="0.85" />
        </linearGradient>
        <linearGradient id={`${uid}-flaskFluid`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#8B5CF6" />
          <stop offset="52%" stopColor="#6366F1" />
          <stop offset="100%" stopColor="#4338CA" />
        </linearGradient>
        <linearGradient id={`${uid}-flaskCollar`} x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#A5B4FC" />
          <stop offset="50%" stopColor="#818CF8" />
          <stop offset="100%" stopColor="#6366F1" />
        </linearGradient>
      </defs>
      <circle cx="36" cy="39" r="28" fill={`url(#${uid}-flaskAura)`} />
      <ellipse cx="36" cy="61" rx="20" ry="5" fill="#6366F1" opacity="0.28" />
      <path
        d="M27.5 13h17v13l13.5 23c2.4 4.1-.5 9.2-5.3 9.2H19.3c-4.8 0-7.7-5.1-5.3-9.2l13.5-23V13z"
        fill={`url(#${uid}-flaskShell)`}
        stroke="#FFFFFF"
        strokeWidth="1.8"
        strokeLinejoin="round"
      />
      <path
        d="M20 40.5h32l4.8 8.3c1.5 2.7-.4 6-3.5 6H18.7c-3.1 0-5-3.3-3.5-6L20 40.5z"
        fill={`url(#${uid}-flaskFluid)`}
      />
      <ellipse cx="36" cy="40.5" rx="16" ry="3.2" fill="#C4B5FD" opacity="0.72" />
      <rect
        x="23.5"
        y="8.5"
        width="25"
        height="6"
        rx="3"
        fill={`url(#${uid}-flaskCollar)`}
        stroke="#E0E7FF"
        strokeWidth="1.2"
      />
      <path d="M29.5 19l-8.5 17.5" stroke="#FFFFFF" strokeWidth="2.4" strokeLinecap="round" opacity="0.75" />
      <circle cx="31" cy="48" r="2.6" fill="#E0F2FE" opacity="0.95" />
      <circle cx="40" cy="45" r="1.9" fill="#FFFFFF" opacity="0.9" />
      <circle cx="36" cy="33" r="1.8" fill="#A5B4FC" />
    </svg>
  );
};

export const QuickPlay3DIcon: React.FC<{ className?: string }> = ({ className = "w-14 h-14" }) => {
  const uid = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 72 72" className={className} aria-hidden="true">
      <defs>
        <radialGradient id={`${uid}-playAura`} cx="50%" cy="50%" r="48%">
          <stop offset="0%" stopColor="#34D399" stopOpacity="0.42" />
          <stop offset="100%" stopColor="#10B981" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${uid}-playDepth`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#059669" />
          <stop offset="100%" stopColor="#065F46" />
        </linearGradient>
        <linearGradient id={`${uid}-playFace`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#6EE7B7" />
          <stop offset="48%" stopColor="#10B981" />
          <stop offset="100%" stopColor="#0F766E" />
        </linearGradient>
      </defs>
      <circle cx="36" cy="37" r="28" fill={`url(#${uid}-playAura)`} />
      <ellipse cx="36" cy="60" rx="22" ry="5" fill="#059669" opacity="0.26" />
      <rect x="13" y="18" width="46" height="39" rx="13" fill={`url(#${uid}-playDepth)`} />
      <rect
        x="11"
        y="14"
        width="46"
        height="38"
        rx="13"
        fill={`url(#${uid}-playFace)`}
        stroke="#D1FAE5"
        strokeWidth="1.6"
      />
      <path d="M15 24c0-4.4 3.6-8 8-8h22c4.4 0 8 3.6 8 8v4c-12 4-26 4-38 0v-4z" fill="#FFFFFF" opacity="0.24" />
      <path
        d="M29 24.5l16.5 9-16.5 9v-18z"
        fill="#FFFFFF"
        stroke="#ECFDF5"
        strokeWidth="1.4"
        strokeLinejoin="round"
      />
      <rect x="20" y="55.5" width="32" height="3.5" rx="1.75" fill="#6EE7B7" opacity="0.85" />
    </svg>
  );
};

export const QuickFolder3DIcon: React.FC<{ className?: string }> = ({ className = "w-14 h-14" }) => {
  const uid = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 72 72" className={className} aria-hidden="true">
      <defs>
        <radialGradient id={`${uid}-folderAura`} cx="50%" cy="50%" r="48%">
          <stop offset="0%" stopColor="#38BDF8" stopOpacity="0.38" />
          <stop offset="100%" stopColor="#0284C7" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${uid}-folderBack`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#60A5FA" />
          <stop offset="100%" stopColor="#1D4ED8" />
        </linearGradient>
        <linearGradient id={`${uid}-folderFront`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#7DD3FC" />
          <stop offset="48%" stopColor="#0EA5E9" />
          <stop offset="100%" stopColor="#1D4ED8" />
        </linearGradient>
      </defs>
      <circle cx="36" cy="38" r="28" fill={`url(#${uid}-folderAura)`} />
      <ellipse cx="36" cy="60" rx="22" ry="5" fill="#0284C7" opacity="0.26" />
      <path
        d="M10 18c0-3.3 2.7-6 6-6h12.5l5 5.5H56c3.3 0 6 2.7 6 6V50c0 3.5-2.8 6.5-6.5 6.5h-39C12.8 56.5 10 53.5 10 50V18z"
        fill={`url(#${uid}-folderBack)`}
      />
      <rect x="16" y="19.5" width="40" height="17" rx="4" fill="#FFFFFF" stroke="#E0F2FE" strokeWidth="1" />
      <rect x="21" y="24" width="18" height="2.6" rx="1.3" fill="#BAE6FD" />
      <path
        d="M10 28c0-2.8 2.2-5 5-5h42c2.8 0 5 2.2 5 5v22c0 3.5-2.8 6.5-6.5 6.5h-39C12.8 56.5 10 53.5 10 50V28z"
        fill={`url(#${uid}-folderFront)`}
        stroke="#E0F2FE"
        strokeWidth="1.5"
      />
      <path d="M13 27h46c0 4-15 6.5-23 6.5S13 31 13 27z" fill="#FFFFFF" opacity="0.25" />
      <rect x="20" y="38" width="20" height="3.2" rx="1.6" fill="#FFFFFF" opacity="0.78" />
    </svg>
  );
};

export const QuickTrophy3DIcon: React.FC<{ className?: string }> = ({ className = "w-14 h-14" }) => {
  const uid = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 72 72" className={className} aria-hidden="true">
      <defs>
        <radialGradient id={`${uid}-trophyAura`} cx="50%" cy="45%" r="48%">
          <stop offset="0%" stopColor="#FDE047" stopOpacity="0.45" />
          <stop offset="100%" stopColor="#F59E0B" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${uid}-cupGold`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#FEF08A" />
          <stop offset="35%" stopColor="#FBBF24" />
          <stop offset="72%" stopColor="#EA580C" />
          <stop offset="100%" stopColor="#B45309" />
        </linearGradient>
        <linearGradient id={`${uid}-pedestal`} x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#B45309" />
          <stop offset="50%" stopColor="#FBBF24" />
          <stop offset="100%" stopColor="#92400E" />
        </linearGradient>
      </defs>
      <circle cx="36" cy="36" r="28" fill={`url(#${uid}-trophyAura)`} />
      <ellipse cx="36" cy="61" rx="18" ry="4.8" fill="#D97706" opacity="0.28" />
      <path
        d="M20 17h-6.5c-1.8 0-3 1.6-2.7 3.4 1 8 5.2 13 11.8 14"
        fill="none"
        stroke="#FBBF24"
        strokeWidth="4"
        strokeLinecap="round"
      />
      <path
        d="M52 17h6.5c1.8 0 3 1.6 2.7 3.4-1 8-5.2 13-11.8 14"
        fill="none"
        stroke="#D97706"
        strokeWidth="4"
        strokeLinecap="round"
      />
      <path
        d="M19.5 13h33v14.5c0 9.6-7.2 17.3-16.5 17.3S19.5 37.1 19.5 27.5V13z"
        fill={`url(#${uid}-cupGold)`}
        stroke="#FEF9C3"
        strokeWidth="1.4"
      />
      <ellipse cx="36" cy="13" rx="16.5" ry="3.2" fill="#FEF08A" stroke="#FEF9C3" strokeWidth="1" />
      <rect x="32" y="44.2" width="8" height="7.5" rx="1.5" fill="#D97706" />
      <rect
        x="23"
        y="51"
        width="26"
        height="7"
        rx="3"
        fill={`url(#${uid}-pedestal)`}
        stroke="#FDE68A"
        strokeWidth="1"
      />
      <path d="M27.5 18.5c0 7 2.2 12.5 5.5 16.2" stroke="#FFFFFF" strokeWidth="2.4" strokeLinecap="round" opacity="0.65" fill="none" />
      <path d="M55 10l1.4 3.4 3.4 1.4-3.4 1.4-1.4 3.4-1.4-3.4-3.4-1.4 3.4-1.4z" fill="#FEF08A" />
    </svg>
  );
};

export const Cube3DGlowIcon: React.FC<{ className?: string }> = ({ className = "w-16 h-16" }) => {
  const uid = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 72 72" className={className} aria-hidden="true">
      <defs>
        <radialGradient id={`${uid}-cubeAura`} cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#A5F3FC" stopOpacity="0.45" />
          <stop offset="100%" stopColor="#38BDF8" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${uid}-cubeTop`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#FFFFFF" />
          <stop offset="100%" stopColor="#38BDF8" />
        </linearGradient>
        <linearGradient id={`${uid}-cubeLeft`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#7DD3FC" />
          <stop offset="100%" stopColor="#2563EB" />
        </linearGradient>
        <linearGradient id={`${uid}-cubeRight`} x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#C4B5FD" />
          <stop offset="100%" stopColor="#4F46E5" />
        </linearGradient>
      </defs>
      <circle cx="36" cy="36" r="32" fill={`url(#${uid}-cubeAura)`} />
      <polygon
        points="36,12 58,24 36,36 14,24"
        fill={`url(#${uid}-cubeTop)`}
        stroke="#FFFFFF"
        strokeWidth="1.4"
        strokeLinejoin="round"
      />
      <polygon
        points="14,24 36,36 36,60 14,48"
        fill={`url(#${uid}-cubeLeft)`}
        stroke="#BAE6FD"
        strokeWidth="1.2"
        strokeLinejoin="round"
      />
      <polygon
        points="58,24 36,36 36,60 58,48"
        fill={`url(#${uid}-cubeRight)`}
        stroke="#E0E7FF"
        strokeWidth="1.2"
        strokeLinejoin="round"
      />
      <circle cx="36" cy="36" r="3" fill="#FFFFFF" />
      <circle cx="10" cy="18" r="1.4" fill="#E0F2FE" opacity="0.9" />
      <circle cx="62" cy="14" r="1.6" fill="#FFFFFF" opacity="0.9" />
      <circle cx="63" cy="54" r="1.3" fill="#BAE6FD" opacity="0.85" />
    </svg>
  );
};
