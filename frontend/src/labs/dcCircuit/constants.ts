import type { LegendItem } from "../SimulationLegend";

export type CircuitMode = "micro" | "iv_curve" | "source" | "practice26";
export type LoadType = "resistor" | "bulb" | "ntc";

export interface PracticePoint {
  rTotal: number;
  i: number;
  u: number;
}

export interface RecordedPoint {
  r: number;
  i: number;
  u: number;
}

export interface LinearFit {
  emfFit: number;
  rFit: number;
}

export interface DcCircuitLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

export function fitLinearUI(pts: PracticePoint[]): LinearFit | null {
  if (pts.length < 2) return null;
  const n = pts.length;
  const meanI = pts.reduce((s, p) => s + p.i, 0) / n;
  const meanU = pts.reduce((s, p) => s + p.u, 0) / n;
  let num = 0;
  let den = 0;
  for (const p of pts) {
    const di = p.i - meanI;
    num += di * (p.u - meanU);
    den += di * di;
  }
  if (den < 1e-8) return null;
  const slope = num / den; // U = E - I.r -> slope = -r
  const rFit = Math.max(0, -slope);
  const emfFit = meanU - slope * meanI;
  return { emfFit, rFit };
}

export function evalIV(u: number, lt: LoadType, r0: number): number {
  if (lt === "resistor") return u / Math.max(1, r0);
  if (lt === "bulb") {
    // Filament resistance increases strongly as U rises (I grows slower than linear)
    return (u / Math.max(1, r0)) / (1 + 0.14 * u);
  }
  // NTC thermistor: resistance drops as self-heating increases with U
  return (u / Math.max(1, r0 * 1.4)) * (1 + 0.12 * u);
}

export function getCircuitLegend(mode: CircuitMode): { formula: string; items: LegendItem[] } {
  if (mode === "micro") {
    return {
      formula: "I = S · n · v_trôi · e",
      items: [
        { symbol: "Ion Cu⁺", name: "Nút mạng tinh thể đồng (Cam/Đỏ)", role: "Dao động nhiệt tại chỗ quanh vị trí cân bằng, va chạm với electron gây ra điện trở kim loại.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "e⁻ trôi", name: "Electron tự do dẫn điện (Xanh)", role: "Dịch chuyển có hướng từ cực âm (−) sang cực dương (+) ngược chiều điện trường E với vận tốc trôi v_trôi.", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "E⃗, I", name: "Điện trường & Chiều dòng điện quy ước", role: "Luôn hướng từ cực dương (+) sang cực âm (−). Tăng I làm tốc độ trôi của electron tăng tỉ lệ thuận.", colorClass: "bg-amber-500 text-white border-amber-500" },
        { symbol: "S (mm²)", name: "Tiết diện dây dẫn", role: "Cùng một dòng điện I, dây dẫn càng lớn (S tăng) thì electron trôi chậm hơn (v_trôi giảm).", colorClass: "bg-slate-800 text-white border-slate-800" },
      ],
    };
  }
  if (mode === "iv_curve") {
    return {
      formula: "I = U / R_tđ(U)",
      items: [
        { symbol: "U (V)", name: "Hiệu điện thế đặt vào tải", role: "Tạo chênh lệch điện thế giữa hai đầu linh kiện để đẩy dòng điện chạy qua.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "I (A)", name: "Cường độ dòng điện (Ampe kế A)", role: "Tốc độ các hạt điện tích chạy trên vòng dây mạch kín và độ sáng bóng đèn tỉ lệ với I.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        { symbol: "Đường I(U)", name: "Đường đặc trưng Vôn–Ampe", role: "Điện trở chuẩn: thẳng tuyến tính; Đèn sợi đốt: cong thoải do R tăng khi nóng; NTC: cong dốc lên do R giảm khi nóng.", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "(U, I)", name: "Điểm làm việc tức thời (Chấm cam)", role: "Hiển thị giao điểm tức thời giữa giá trị áp đặt vào và dòng điện đo được trên đồ thị.", colorClass: "bg-slate-800 text-white border-slate-800" },
      ],
    };
  }
  if (mode === "practice26") {
    return {
      formula: "U = ℰ − I·r  ·  U₀ = ℰ  ·  r = (U_M − U_N) / (I_N − I_M)",
      items: [
        { symbol: "K (Đóng/Mở)", name: "Công tắc điện K & R₀ bảo vệ", role: "Chỉ đóng khoá K khi đọc số chỉ (I, U), ngắt khoá K ngay sau khi đo để pin không bị nóng làm sai số r.", colorClass: "bg-slate-800 text-white border-slate-800" },
        { symbol: "Pin cũ (Cam)", name: "Pin đã qua sử dụng", role: "Điện trở trong r lớn nên đường thẳng U(I) dốc gắt xuống nhiều hơn rõ rệt khi I tăng.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "Pin mới (Xanh)", name: "Pin mới chưa sử dụng", role: "Suất điện động ℰ ổn định và điện trở trong r rất nhỏ nên đồ thị U(I) gần như thoải ngang.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        { symbol: "U₀ & Độ dốc", name: "Giao điểm trục tung & Độ dốc −r", role: "Kéo dài đường thẳng U(I) cắt trục tung tại I = 0 cho ngay U₀ = ℰ; độ dốc |ΔU/ΔI| chính là điện trở trong r.", colorClass: "bg-blue-600 text-white border-blue-600" },
      ],
    };
  }
  return {
    formula: "I = ℰ/(R_N + r) · U_N = ℰ − I·r · H = R_N/(R_N + r)",
    items: [
      { symbol: "ℰ (V), r (Ω)", name: "Suất điện động & Điện trở trong nguồn", role: "Pin/nguồn có cực (+) đỏ, (−) xanh: ℰ cấp năng lượng cho mạch, còn r gây sụt thế bên trong nguồn (I·r).", colorClass: "bg-orange-500 text-white border-orange-500" },
      { symbol: "R_N (Ω)", name: "Biến trở mạch ngoài & Con chạy", role: "Kéo con chạy thay đổi R_N làm biến thiên I, U_N và độ sáng bóng đèn; khi R_N = 0 xảy ra đoản mạch cực nguy hiểm!", colorClass: "bg-blue-600 text-white border-blue-600" },
      { symbol: "A, V", name: "Ampe kế nối tiếp & Vôn kế song song", role: "Ampe kế đo dòng toàn mạch I; Vôn kế mắc song song R_N đo hiệu điện thế mạch ngoài U_N.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
      { symbol: "P_N, H (%)", name: "Công suất tiêu thụ & Hiệu suất nguồn", role: "P_N cực đại khi R_N = r; còn hiệu suất nguồn H = U_N/ℰ tăng dần khi R_N lớn hơn nhiều so với r.", colorClass: "bg-slate-800 text-white border-slate-800" },
    ],
  };
}
