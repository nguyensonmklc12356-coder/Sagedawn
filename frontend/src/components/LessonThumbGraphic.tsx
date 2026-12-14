import React from "react";
import { SimType, SubjectId } from "../types";

interface LessonThumbGraphicProps {
  simType: SimType;
  subjectId: SubjectId;
  title: string;
  index: number;
}

type ThumbKind =
  | "sine"
  | "spring"
  | "pendulum"
  | "damped"
  | "swirl"
  | "interference"
  | "em_wave"
  | "sound"
  | "oscilloscope"
  | "electric"
  | "circuit"
  | "geometry"
  | "cubic"
  | "projectile"
  | "titration";

function resolveThumbKind(simType: SimType, subjectId: SubjectId, title: string, idx: number): ThumbKind {
  const lower = title.toLowerCase();
  if (lower.includes("con lắc") || lower.includes("vận tốc, gia tốc")) return idx % 2 === 0 ? "pendulum" : "sine";
  if (lower.includes("mô tả") || lower.includes("lò xo")) return "spring";
  if (lower.includes("tắt dần") || lower.includes("cộng hưởng")) return "damped";
  if (lower.includes("động năng") || lower.includes("thế năng") || lower.includes("năng lượng")) return "swirl";
  if (lower.includes("điện từ") || simType === "em_wave") return "em_wave";
  if (lower.includes("tần số") || simType === "sound_frequency") return "oscilloscope";
  if (lower.includes("tốc độ truyền âm") || simType === "sound_speed") return "sound";
  if (simType === "wave_interference") return lower.includes("dừng") ? "sine" : "interference";
  if (simType === "electric_field") return "electric";
  if (simType === "dc_circuit") return "circuit";
  if (simType === "spring_pendulum") {
    const cycle: ThumbKind[] = ["sine", "spring", "pendulum", "swirl", "damped"];
    return cycle[idx % cycle.length];
  }
  if (simType === "geometry_3d") return "geometry";
  if (simType === "cubic_func") return "cubic";
  if (simType === "projectile_drag") return "projectile";
  if (simType === "acid_base_titration") return "titration";
  if (subjectId === "math") return idx % 2 === 0 ? "geometry" : "cubic";
  if (subjectId === "chemistry") return "titration";
  return idx % 2 === 0 ? "sine" : "electric";
}

export const LessonThumbGraphic: React.FC<LessonThumbGraphicProps> = React.memo(
  ({ simType, subjectId, title, index }) => {
    const kind = resolveThumbKind(simType, subjectId, title, index);

    switch (kind) {
      case "spring":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#EFF6FF" />
            <rect x="6" y="10" width="6" height="40" rx="2" fill="#475569" />
            <path
              d="M12 30 L18 30 L22 18 L28 42 L34 18 L40 42 L46 18 L52 42 L58 18 L63 30 L69 30"
              fill="none"
              stroke="#2563EB"
              strokeWidth="2.4"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <rect x="69" y="19" width="18" height="22" rx="4" fill="#3B82F6" stroke="#1D4ED8" strokeWidth="1.5" />
          </svg>
        );
      case "pendulum":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#F1F5F9" />
            <line x1="18" y1="10" x2="78" y2="10" stroke="#334155" strokeWidth="2.8" strokeLinecap="round" />
            <line x1="34" y1="10" x2="26" y2="42" stroke="#64748B" strokeWidth="1.5" />
            <circle cx="26" cy="42" r="7" fill="#3B82F6" />
            <line x1="48" y1="10" x2="48" y2="44" stroke="#64748B" strokeWidth="1.5" />
            <circle cx="48" cy="44" r="7" fill="#6366F1" />
            <line x1="62" y1="10" x2="72" y2="40" stroke="#64748B" strokeWidth="1.5" />
            <circle cx="72" cy="40" r="7" fill="#0EA5E9" />
          </svg>
        );
      case "damped":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#F8FAFC" />
            <line x1="8" y1="30" x2="88" y2="30" stroke="#CBD5E1" strokeWidth="1" />
            <path d="M10 10 Q48 22 88 27" fill="none" stroke="#93C5FD" strokeDasharray="3 3" strokeWidth="1.2" />
            <path d="M10 50 Q48 38 88 33" fill="none" stroke="#93C5FD" strokeDasharray="3 3" strokeWidth="1.2" />
            <path
              d="M10 30 Q17 6 24 30 T38 30 T52 30 T66 30 T80 30 T88 30"
              fill="none"
              stroke="#2563EB"
              strokeWidth="2.2"
              strokeLinecap="round"
            />
          </svg>
        );
      case "swirl":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <defs>
              <radialGradient id={`sw-${index}`} cx="50%" cy="50%" r="55%">
                <stop offset="0%" stopColor="#67E8F9" />
                <stop offset="55%" stopColor="#3B82F6" />
                <stop offset="100%" stopColor="#1E1B4B" />
              </radialGradient>
            </defs>
            <rect width="96" height="60" fill={`url(#sw-${index})`} />
            <ellipse cx="48" cy="30" rx="32" ry="12" transform="rotate(-18 48 30)" fill="none" stroke="#E0F2FE" strokeWidth="1.6" opacity="0.85" />
            <ellipse cx="48" cy="30" rx="26" ry="10" transform="rotate(24 48 30)" fill="none" stroke="#BAE6FD" strokeWidth="1.6" opacity="0.75" />
            <circle cx="48" cy="30" r="6.5" fill="#FFFFFF" />
          </svg>
        );
      case "interference":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#0F172A" />
            {[10, 18, 26, 34].map((r) => (
              <circle key={`a-${r}`} cx="36" cy="30" r={r} fill="none" stroke="#38BDF8" strokeOpacity="0.65" strokeWidth="1.4" />
            ))}
            {[10, 18, 26, 34].map((r) => (
              <circle key={`b-${r}`} cx="60" cy="30" r={r} fill="none" stroke="#818CF8" strokeOpacity="0.65" strokeWidth="1.4" />
            ))}
            <circle cx="36" cy="30" r="3" fill="#38BDF8" />
            <circle cx="60" cy="30" r="3" fill="#A5B4FC" />
          </svg>
        );
      case "em_wave":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#172554" />
            <line x1="8" y1="30" x2="88" y2="30" stroke="#93C5FD" strokeWidth="1.2" />
            <path d="M10 30 Q22 10 34 30 T58 30 T82 30" fill="none" stroke="#38BDF8" strokeWidth="2.2" />
            <path d="M10 30 Q22 44 34 30 T58 30 T82 30" fill="none" stroke="#F472B6" strokeWidth="2" />
          </svg>
        );
      case "sound":
      case "oscilloscope":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#0B132B" />
            <line x1="8" y1="30" x2="88" y2="30" stroke="#1E3A8A" strokeWidth="1" />
            <path
              d="M8 30 L18 30 L24 14 L30 46 L36 20 L42 40 L48 12 L54 48 L60 22 L66 38 L74 30 L88 30"
              fill="none"
              stroke="#34D399"
              strokeWidth="2.2"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
        );
      case "electric":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#1E1B4B" />
            <path d="M26 30 C36 12, 60 12, 70 30" fill="none" stroke="#60A5FA" strokeWidth="1.5" />
            <path d="M26 30 C36 48, 60 48, 70 30" fill="none" stroke="#60A5FA" strokeWidth="1.5" />
            <line x1="26" y1="30" x2="70" y2="30" stroke="#93C5FD" strokeWidth="1.5" />
            <circle cx="26" cy="30" r="6.5" fill="#F43F5E" />
            <text x="23" y="33.5" fill="#FFF" fontSize="10" fontWeight="bold">+</text>
            <circle cx="70" cy="30" r="6.5" fill="#3B82F6" />
            <text x="67.5" y="33" fill="#FFF" fontSize="10" fontWeight="bold">−</text>
          </svg>
        );
      case "circuit":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#EFF6FF" />
            <rect x="18" y="14" width="60" height="32" rx="4" fill="none" stroke="#334155" strokeWidth="2.2" />
            <rect x="38" y="9" width="20" height="10" rx="2" fill="#3B82F6" />
            <circle cx="48" cy="46" r="6" fill="#FBBF24" stroke="#B45309" strokeWidth="1.5" />
            <line x1="13" y1="26" x2="23" y2="26" stroke="#EF4444" strokeWidth="2.5" />
            <line x1="15" y1="32" x2="21" y2="32" stroke="#1E293B" strokeWidth="2" />
          </svg>
        );
      case "geometry":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#1E1B4B" />
            <polygon points="48,9 22,46 66,50" fill="#4F46E5" fillOpacity="0.45" stroke="#A5B4FC" strokeWidth="1.6" />
            <polygon points="48,9 66,50 78,36" fill="#38BDF8" fillOpacity="0.32" stroke="#7DD3FC" strokeWidth="1.6" />
            <line x1="22" y1="46" x2="78" y2="36" stroke="#C7D2FE" strokeDasharray="3 3" strokeWidth="1.2" />
          </svg>
        );
      case "cubic":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#EFF6FF" />
            <line x1="10" y1="30" x2="86" y2="30" stroke="#94A3B8" strokeWidth="1.2" />
            <line x1="48" y1="8" x2="48" y2="52" stroke="#94A3B8" strokeWidth="1.2" />
            <path d="M16 48 C30 8, 42 50, 56 30 S72 10, 82 14" fill="none" stroke="#4F46E5" strokeWidth="2.4" />
          </svg>
        );
      case "titration":
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <rect width="96" height="60" fill="#ECFDF5" />
            <polygon points="40,16 56,16 68,48 28,48" fill="#FFFFFF" stroke="#059669" strokeWidth="2" />
            <polygon points="33,35 63,35 67,47 29,47" fill="#34D399" fillOpacity="0.7" />
            <line x1="48" y1="6" x2="48" y2="20" stroke="#047857" strokeWidth="2.5" />
          </svg>
        );
      default:
        // Crisp glowing sine wave matching item 01 in mockup
        return (
          <svg viewBox="0 0 96 60" className="w-full h-full" aria-hidden="true">
            <defs>
              <linearGradient id={`sine-${index}`} x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stopColor="#1D4ED8" />
                <stop offset="100%" stopColor="#1E1B4B" />
              </linearGradient>
            </defs>
            <rect width="96" height="60" fill={`url(#sine-${index})`} />
            <line x1="8" y1="30" x2="88" y2="30" stroke="#93C5FD" strokeOpacity="0.45" strokeWidth="1.1" />
            <path
              d="M8 30 Q20 9 32 30 T56 30 T80 30 T92 30"
              fill="none"
              stroke="#67E8F9"
              strokeWidth="2.6"
              strokeLinecap="round"
            />
            <circle cx="32" cy="30" r="3" fill="#FFFFFF" />
            <circle cx="56" cy="30" r="3" fill="#FFFFFF" />
          </svg>
        );
    }
  }
);
LessonThumbGraphic.displayName = "LessonThumbGraphic";

export const ChapterSpotlightEmblem: React.FC<{ chapterTitle: string; subjectId: SubjectId }> = React.memo(
  ({ chapterTitle, subjectId }) => {
    const lower = chapterTitle.toLowerCase();
    const isWaves = lower.includes("sóng");
    const isElectric = lower.includes("điện");
    const isMath = subjectId === "math";
    const isChem = subjectId === "chemistry";

    return (
      <svg viewBox="0 0 220 190" className="w-44 h-40 mx-auto drop-shadow-sm select-none" aria-hidden="true">
        <defs>
          <radialGradient id="spotSphere" cx="35%" cy="30%" r="70%">
            <stop offset="0%" stopColor="#E0F2FE" />
            <stop offset="45%" stopColor="#3B82F6" />
            <stop offset="100%" stopColor="#1E3A8A" />
          </radialGradient>
          <radialGradient id="spotRing" cx="50%" cy="50%" r="55%">
            <stop offset="0%" stopColor="#93C5FD" stopOpacity="0.35" />
            <stop offset="100%" stopColor="#C7D2FE" stopOpacity="0" />
          </radialGradient>
        </defs>
        <circle cx="110" cy="94" r="82" fill="url(#spotRing)" />

        {isWaves ? (
          <>
            <circle cx="110" cy="94" r="64" fill="none" stroke="#93C5FD" strokeWidth="1.5" strokeDasharray="4 4" />
            <path
              d="M36 94 Q60 44 85 94 T135 94 T184 94"
              fill="none"
              stroke="#2563EB"
              strokeWidth="4"
              strokeLinecap="round"
            />
            <path
              d="M36 94 Q60 144 85 94 T135 94 T184 94"
              fill="none"
              stroke="#38BDF8"
              strokeWidth="2.5"
              strokeLinecap="round"
              opacity="0.7"
            />
            <circle cx="110" cy="94" r="14" fill="url(#spotSphere)" />
          </>
        ) : isMath ? (
          <>
            <polygon points="110,24 46,138 148,154" fill="#6366F1" fillOpacity="0.22" stroke="#4F46E5" strokeWidth="2.5" />
            <polygon points="110,24 148,154 176,110" fill="#38BDF8" fillOpacity="0.28" stroke="#0284C7" strokeWidth="2.5" />
            <line x1="46" y1="138" x2="176" y2="110" stroke="#818CF8" strokeDasharray="5 4" strokeWidth="2" />
            <circle cx="110" cy="24" r="7" fill="url(#spotSphere)" />
          </>
        ) : isChem ? (
          <>
            <ellipse cx="110" cy="94" rx="70" ry="26" transform="rotate(-30 110 94)" fill="none" stroke="#10B981" strokeWidth="2.2" />
            <ellipse cx="110" cy="94" rx="70" ry="26" transform="rotate(30 110 94)" fill="none" stroke="#3B82F6" strokeWidth="2.2" />
            <circle cx="110" cy="94" r="18" fill="url(#spotSphere)" />
          </>
        ) : (
          /* Atom / Orbital 3D blue spheres matching mockup Chương I Dao động */
          <>
            <ellipse cx="110" cy="94" rx="74" ry="28" transform="rotate(-28 110 94)" fill="none" stroke="#60A5FA" strokeWidth="2.2" />
            <ellipse cx="110" cy="94" rx="74" ry="28" transform="rotate(28 110 94)" fill="none" stroke="#818CF8" strokeWidth="2.2" />
            <ellipse cx="110" cy="94" rx="28" ry="74" fill="none" stroke="#38BDF8" strokeWidth="2" opacity="0.75" />
            <circle cx="110" cy="94" r="20" fill="url(#spotSphere)" />
            <circle cx="50" cy="64" r="9" fill="url(#spotSphere)" />
            <circle cx="170" cy="66" r="8" fill="url(#spotSphere)" />
            <circle cx="164" cy="128" r="10" fill="url(#spotSphere)" />
            <circle cx="62" cy="132" r="7.5" fill="url(#spotSphere)" />
            {isElectric && (
              <path d="M112 64 L98 95 L112 95 L106 122 L124 89 L110 89 Z" fill="#FDE047" />
            )}
          </>
        )}
      </svg>
    );
  }
);
ChapterSpotlightEmblem.displayName = "ChapterSpotlightEmblem";
