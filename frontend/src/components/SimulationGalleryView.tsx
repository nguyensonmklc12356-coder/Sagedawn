import React, { useMemo, useState } from "react";
import {
  Activity,
  ArrowLeft,
  Atom,
  Box,
  Calculator,
  Compass,
  FlaskConical,
  Play,
  Radio,
  Search,
  Sparkles,
  Volume2,
  Waves,
  Zap,
} from "lucide-react";
import { SimType, SubjectId } from "../types";
import { useLanguage } from "../context/LanguageContext";

interface SimulationGalleryViewProps {
  onLaunchLab: (simType: SimType, preset?: Record<string, unknown> | null) => void;
  onOpenLessonLab: (lessonId: string) => void;
  onBack: () => void;
}

interface LabCardItem {
  id: string;
  title: string;
  subtitle: string;
  simType: SimType;
  subjectId: SubjectId;
  dimBadge: "3D" | "2D + 3D" | "2D";
  coverImg: string;
  coverWidth: number;
  coverHeight: number;
  highlights: string[];
  preset?: Record<string, unknown>;
  sampleLessonId?: string;
  icon: React.ReactNode;
}

const LAB_CATALOG: LabCardItem[] = [
  {
    id: "geometry-3d",
    title: "Hình học không gian 3D (AI + SymPy)",
    subtitle: "Nhập đề toán tiếng Việt → tự dựng tọa độ không gian, nét đứt/liền & thiết diện 3D.",
    simType: "geometry_3d",
    subjectId: "math",
    dimBadge: "3D",
    coverImg: "/card-math-3d.webp",
    coverWidth: 896,
    coverHeight: 601,
    highlights: ["Three.js 3D", "SymPy Parser", "Thiết diện & Góc"],
    sampleLessonId: "math-11-geometry-3d",
    icon: <Box className="w-4 h-4" />,
  },
  {
    id: "cubic-func",
    title: "Khảo sát Hàm số & Tiếp tuyến",
    subtitle: "Đồ thị song song y = f(x) và y' = f'(x), tô vùng đồng biến/nghịch biến, kéo tiếp điểm M.",
    simType: "cubic_func",
    subjectId: "math",
    dimBadge: "2D",
    coverImg: "/card-math-glow.webp",
    coverWidth: 768,
    coverHeight: 768,
    highlights: ["Đạo hàm f'(x)", "Cực trị", "Kéo tiếp tuyến"],
    icon: <Compass className="w-4 h-4" />,
  },
  {
    id: "spring-pendulum-spring",
    title: "Con lắc lò xo & Đường tròn pha",
    subtitle: "Lò xo ngang/đứng, tắt dần, cộng hưởng cưỡng bức, đồ thị x-v-a và cơ năng Wđ/Wt.",
    simType: "spring_pendulum",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/card-physics-lab.webp",
    coverWidth: 896,
    coverHeight: 601,
    highlights: ["Đường tròn pha", "Đồ thị x-v-a", "Cộng hưởng"],
    preset: { apparatus: "horizontal", viewFocus: "model2d", k: 50, m: 0.4, amplitude: 0.1 },
    sampleLessonId: "phys-11-kntt-bai-01",
    icon: <Activity className="w-4 h-4" />,
  },
  {
    id: "spring-pendulum-pendulum",
    title: "Con lắc đơn (2D + 3D)",
    subtitle: "Khảo sát chu kỳ con lắc đơn theo chiều dài l, gia tốc g (Trái Đất / Mặt Trăng) & góc lệch.",
    simType: "spring_pendulum",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/lab-pendulum-thumb.webp",
    coverWidth: 896,
    coverHeight: 500,
    highlights: ["Chu kỳ T", "Trọng trường g", "Đồ thị pha"],
    preset: { apparatus: "pendulum", viewFocus: "model2d", pendulumLen: 1.2, pendulumAngleDeg: 12 },
    icon: <Activity className="w-4 h-4" />,
  },
  {
    id: "wave-water",
    title: "Giao thoa Sóng nước & Sóng dừng",
    subtitle: "Sóng ngang/dọc, hai nguồn kết hợp mặt nước 2D/3D với vân cực đại – cực tiểu trực quan.",
    simType: "wave_interference",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/card-physics-glow.webp",
    coverWidth: 768,
    coverHeight: 768,
    highlights: ["2 nguồn sóng", "Cực đại/tiểu", "Sóng dừng"],
    preset: { mode: "water", srcSepCm: 10, waterLambdaCm: 2.4, oppositePhase: false },
    icon: <Waves className="w-4 h-4" />,
  },
  {
    id: "wave-young",
    title: "Thí nghiệm Khe Y-âng (Ánh sáng)",
    subtitle: "Điều chỉnh bước sóng λ, khoảng cách khe a, màn D và đo khoảng vân i chính xác.",
    simType: "wave_interference",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/banner-daylight-physics.webp",
    coverWidth: 1376,
    coverHeight: 637,
    highlights: ["Khoảng vân i", "Phổ ánh sáng", "Vân sáng/tối"],
    preset: { mode: "young", slitAMm: 1.0, screenDM: 2.0, lightNm: 600, screenXMm: 1.2 },
    icon: <Sparkles className="w-4 h-4" />,
  },
  {
    id: "em-wave",
    title: "Sóng điện từ 3D (E ⊥ B ⊥ v)",
    subtitle: "Quan sát đồng pha hai vector điện trường E và từ trường B vuông góc lan truyền 360°.",
    simType: "em_wave",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/banner-physics-hero.webp",
    coverWidth: 1376,
    coverHeight: 584,
    highlights: ["Vector E ⊥ B", "Thang 7 dải sóng", "Xoay 360°"],
    icon: <Radio className="w-4 h-4" />,
  },
  {
    id: "sound-speed",
    title: "Đo Tốc độ Truyền âm (Ống cộng hưởng)",
    subtitle: "Kéo pít-tông tìm vị trí cộng hưởng âm l1, l2 trong ống cột khí kèm phát âm Web Audio.",
    simType: "sound_speed",
    subjectId: "physics",
    dimBadge: "2D",
    coverImg: "/thumb-pendulum-glass.webp",
    coverWidth: 896,
    coverHeight: 500,
    highlights: ["Cột khí cộng hưởng", "Phát âm thanh", "Tính v = λf"],
    icon: <Volume2 className="w-4 h-4" />,
  },
  {
    id: "sound-frequency",
    title: "Dao động kí Điện tử (Oscilloscope)",
    subtitle: "Kích thích âm thoa bằng búa gõ và đọc chu kỳ T, tần số f trực tiếp trên màn hình số.",
    simType: "sound_frequency",
    subjectId: "physics",
    dimBadge: "2D",
    coverImg: "/card-physics-lab.webp",
    coverWidth: 896,
    coverHeight: 601,
    highlights: ["Oscilloscope", "Đo chu kỳ T", "Âm thoa"],
    icon: <Activity className="w-4 h-4" />,
  },
  {
    id: "electric-field",
    title: "Điện trường, Đường sức & Tụ điện",
    subtitle: "Định luật Coulomb, phổ đường sức, đường đẳng thế, công lực điện và năng lượng tụ điện.",
    simType: "electric_field",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/card-physics-glow.webp",
    coverWidth: 768,
    coverHeight: 768,
    highlights: ["Coulomb", "Đường sức 3D", "Tụ điện C"],
    icon: <Zap className="w-4 h-4" />,
  },
  {
    id: "dc-circuit",
    title: "Dòng điện & Mạch điện Một chiều",
    subtitle: "Electron dẫn vi mô, định luật Ôm toàn mạch, công suất P(R) và thực hành đo suất điện động E, r.",
    simType: "dc_circuit",
    subjectId: "physics",
    dimBadge: "2D + 3D",
    coverImg: "/card-physics-lab.webp",
    coverWidth: 896,
    coverHeight: 601,
    highlights: ["Đo E, r Pin", "Electron vi mô", "Khóa K & Ampe kế"],
    icon: <Zap className="w-4 h-4" />,
  },
  {
    id: "projectile-drag",
    title: "Chuyển động Ném xiên & Trọng trường",
    subtitle: "So sánh quỹ đạo lý tưởng với lực cản không khí trên Trái Đất, Mặt Trăng và Sao Hỏa.",
    simType: "projectile_drag",
    subjectId: "physics",
    dimBadge: "2D",
    coverImg: "/banner-daylight-physics.webp",
    coverWidth: 1376,
    coverHeight: 637,
    highlights: ["Lực cản không khí", "3 hành tinh", "Tầm xa L"],
    icon: <Compass className="w-4 h-4" />,
  },
  {
    id: "acid-base-titration",
    title: "Chuẩn độ Acid – Base & Máy đo pH",
    subtitle: "Buret nhỏ giọt, bình tam giác có máy khuấy từ, 3 chất chỉ thị màu và đồ thị đường cong pH.",
    simType: "acid_base_titration",
    subjectId: "chemistry",
    dimBadge: "2D",
    coverImg: "/card-chem-lab.webp",
    coverWidth: 896,
    coverHeight: 601,
    highlights: ["Buret nhỏ giọt", "Đồ thị pH", "Chỉ thị màu"],
    icon: <FlaskConical className="w-4 h-4" />,
  },
];

const SUBJECT_FILTERS: { id: SubjectId | "all"; label: string; icon: React.ReactNode }[] = [
  { id: "all", label: "Tất cả môn", icon: <Sparkles className="w-3.5 h-3.5" /> },
  { id: "physics", label: "Vật lí", icon: <Atom className="w-3.5 h-3.5" /> },
  { id: "math", label: "Toán học", icon: <Calculator className="w-3.5 h-3.5" /> },
  { id: "chemistry", label: "Hóa học", icon: <FlaskConical className="w-3.5 h-3.5" /> },
];

export const SimulationGalleryView: React.FC<SimulationGalleryViewProps> = ({
  onLaunchLab,
  onOpenLessonLab,
  onBack,
}) => {
  const { t } = useLanguage();
  const [subjectFilter, setSubjectFilter] = useState<SubjectId | "all">("all");
  const [dimFilter, setDimFilter] = useState<"all" | "3D" | "2D">("all");
  const [query, setQuery] = useState("");

  const filteredLabs = useMemo(() => {
    const q = query.trim().toLowerCase();
    return LAB_CATALOG.filter((lab) => {
      if (subjectFilter !== "all" && lab.subjectId !== subjectFilter) return false;
      if (dimFilter === "3D" && !lab.dimBadge.includes("3D")) return false;
      if (dimFilter === "2D" && lab.dimBadge !== "2D") return false;
      if (
        q &&
        !lab.title.toLowerCase().includes(q) &&
        !lab.subtitle.toLowerCase().includes(q) &&
        !lab.highlights.some((h) => h.toLowerCase().includes(q))
      ) {
        return false;
      }
      return true;
    });
  }, [subjectFilter, dimFilter, query]);

  return (
    <div className="max-w-[1320px] mx-auto px-3.5 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0">
      {/* Futuristic Lab Gallery Hero */}
      <section className="slide-card-3d rounded-3xl bg-gradient-to-br from-[#0F172A] via-[#1E3A8A] to-[#06B6D4] text-white p-4 sm:p-7 relative overflow-hidden">
        <div
          className="pointer-events-none absolute -right-10 -top-10 w-64 h-64 rounded-full opacity-35"
          style={{ background: "radial-gradient(circle, #38BDF8 0%, transparent 70%)" }}
        />
        <div className="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-4 min-w-0">
          <div className="space-y-2.5 max-w-2xl min-w-0">
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={onBack}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/15 hover:bg-white/25 border border-white/25 text-xs font-bold text-white transition-colors"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                {t("Trang chủ", "Home")}
              </button>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-cyan-400/20 border border-cyan-300/40 text-cyan-100 text-[11px] font-bold">
                <Box className="w-3.5 h-3.5 text-cyan-300" />
                60 FPS WebGL Three.js + Canvas 2D
              </span>
            </div>

            <h1 className="font-display font-extrabold text-2xl sm:text-3xl tracking-tight">
              {t("Phòng Thí Nghiệm Ảo Tương tác 2D/3D", "Interactive 2D/3D Virtual Labs")}
            </h1>
            <p className="text-xs sm:text-sm text-sky-100/95">
              Bấm chọn bất kỳ mô hình thí nghiệm nào bên dưới để chạy trực tiếp ngay lập tức — kéo thanh trượt, đổi thông số, quan sát đồ thị thời gian thực và đối chiếu công thức.
            </p>
          </div>

          <button
            type="button"
            onClick={() => onLaunchLab("spring_pendulum", null)}
            className="btn-3d-white w-full sm:w-auto px-5 py-3 rounded-2xl bg-white text-[#0F2152] font-extrabold text-xs sm:text-sm inline-flex items-center justify-center gap-2 shrink-0"
          >
            <FlaskConical className="w-4 h-4 text-cyan-600" />
            {t("Mở Xưởng Lab Tự Do", "Open Sandbox Lab")}
          </button>
        </div>
      </section>

      {/* Filter Bar */}
      <section className="glass-card-3d rounded-3xl p-3.5 sm:p-4 flex flex-col lg:flex-row lg:items-center justify-between gap-3 min-w-0">
        <div className="flex flex-wrap items-center gap-2 min-w-0">
          {SUBJECT_FILTERS.map((f) => (
            <button
              key={f.id}
              type="button"
              onClick={() => setSubjectFilter(f.id)}
              className={`inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition-all ${
                subjectFilter === f.id
                  ? "btn-3d-primary bg-gradient-to-r from-[#0284C7] to-[#4F46E5] text-white"
                  : "pill-3d-glass text-slate-700"
              }`}
            >
              {f.icon}
              {f.label}
            </button>
          ))}

          <div className="h-5 w-px bg-slate-200 mx-1 hidden sm:block" />

          {(["all", "3D", "2D"] as const).map((dim) => (
            <button
              key={dim}
              type="button"
              onClick={() => setDimFilter(dim)}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold whitespace-nowrap transition-all ${
                dimFilter === dim
                  ? "bg-slate-900 text-white shadow-sm"
                  : "bg-white/85 hover:bg-white border border-slate-200 text-slate-700"
              }`}
            >
              {dim === "all" ? "Tất cả 2D/3D" : dim === "3D" ? "Mô hình 3D" : "Mô hình 2D"}
            </button>
          ))}
        </div>

        <div className="relative w-full lg:w-72 min-w-0">
          <Search className="w-4 h-4 text-cyan-600 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none z-10" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Tìm phòng thí nghiệm..."
            className="search-3d-glass w-full pl-9 pr-3 py-2 rounded-xl text-xs font-medium text-slate-800 placeholder:text-slate-400 focus:outline-none"
          />
        </div>
      </section>

      {/* Lab Gallery Cards */}
      {filteredLabs.length === 0 ? (
        <div className="glass-card-3d rounded-3xl p-10 text-center space-y-3">
          <FlaskConical className="w-10 h-10 text-indigo-400 mx-auto" />
          <div className="font-display font-extrabold text-lg text-[#0F2152]">
            Không tìm thấy mô phỏng phù hợp
          </div>
          <p className="text-xs sm:text-sm text-slate-600">
            Thử đổi bộ lọc môn học, chiều 2D/3D hoặc xóa từ khóa tìm kiếm để xem toàn bộ {LAB_CATALOG.length} phòng thí nghiệm.
          </p>
          <button
            type="button"
            onClick={() => {
              setSubjectFilter("all");
              setDimFilter("all");
              setQuery("");
            }}
            className="btn-3d-primary px-4 py-2 rounded-full bg-gradient-to-r from-[#0284C7] to-[#4F46E5] text-white text-xs font-bold"
          >
            Xem tất cả phòng Lab
          </button>
        </div>
      ) : (
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-5">
        {filteredLabs.map((lab) => (
          <div
            key={lab.id}
            className="course-card-3d rounded-3xl overflow-hidden flex flex-col justify-between group min-w-0"
          >
            <div>
              {/* Visual Cover */}
              <div className="relative h-40 overflow-hidden bg-gradient-to-br from-slate-800 via-indigo-950 to-slate-900">
                <img
                  src={lab.coverImg}
                  alt={lab.title}
                  width={lab.coverWidth}
                  height={lab.coverHeight}
                  loading="lazy"
                  decoding="async"
                  className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-slate-950/85 via-slate-950/25 to-transparent" />
                <div className="absolute top-3 left-3 flex items-center gap-1.5">
                  <span className="px-2.5 py-1 rounded-full bg-slate-950/80 backdrop-blur-md border border-white/25 text-[11px] font-extrabold text-cyan-200">
                    {lab.dimBadge}
                  </span>
                  <span className="px-2.5 py-1 rounded-full bg-white/95 text-[11px] font-bold text-[#0F2152] shadow-2xs">
                    {lab.subjectId === "physics"
                      ? "Vật lí"
                      : lab.subjectId === "math"
                      ? "Toán học"
                      : "Hóa học"}
                  </span>
                </div>
                <div className="absolute bottom-3 left-3.5 right-3.5 flex items-center gap-2 text-white min-w-0">
                  <span className="p-1.5 rounded-lg bg-white/20 backdrop-blur-md border border-white/20 shrink-0">{lab.icon}</span>
                  <h3 className="font-display font-extrabold text-sm sm:text-base leading-tight line-clamp-1 drop-shadow-xs min-w-0">
                    {lab.title}
                  </h3>
                </div>
              </div>

              {/* Body */}
              <div className="p-4 space-y-3">
                <p className="text-xs text-slate-600 leading-relaxed line-clamp-2">
                  {lab.subtitle}
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {lab.highlights.map((tag) => (
                    <span
                      key={tag}
                      className="px-2 py-0.5 rounded-md bg-sky-50/90 border border-sky-200/80 text-[10.5px] font-bold text-sky-800"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
            </div>

            <div className="px-4 pb-4 pt-1 flex flex-wrap sm:flex-nowrap items-center gap-2">
              <button
                type="button"
                onClick={() => onLaunchLab(lab.simType, lab.preset ?? null)}
                className="btn-3d-primary flex-1 min-w-[140px] py-2.5 px-3 rounded-xl bg-gradient-to-r from-[#0284C7] via-[#2563EB] to-[#4F46E5] text-white text-xs font-extrabold inline-flex items-center justify-center gap-1.5"
              >
                <Play className="w-3.5 h-3.5 fill-white shrink-0" />
                Chạy Lab ngay
              </button>
              {lab.sampleLessonId && (
                <button
                  type="button"
                  onClick={() => onOpenLessonLab(lab.sampleLessonId!)}
                  className="pill-3d-glass py-2.5 px-3 rounded-xl text-[#0F2152] text-xs font-bold shrink-0"
                >
                  Bài học
                </button>
              )}
            </div>
          </div>
        ))}
      </div>
      )}
    </div>
  );
};
