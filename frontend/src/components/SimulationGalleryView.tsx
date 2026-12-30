import { useState } from "react";
import { ArrowLeft, ArrowUpRight, BookOpen, Search, X } from "lucide-react";
import type { SimType, SubjectId } from "../types";
import { SANDBOX_LABS } from "./labCatalog";
import { LabDrawing } from "./LabDrawing";
import { subjectIds, useStudyNames } from "./lesson/StudyControls";

interface SimulationGalleryViewProps {
  onLaunchLab: (simType: SimType, preset?: Record<string, unknown> | null) => void;
  onOpenLessonLab: (lessonId: string) => void;
  onBack: () => void;
}

const simplify = (s: string) => s.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "").replace(/đ/g, "d").replace(/[-–]/g, " ");

export function SimulationGalleryView({ onLaunchLab, onOpenLessonLab, onBack }: SimulationGalleryViewProps) {
  const [subject, setSubject] = useState<SubjectId | "all">("all");
  const [dim, setDim] = useState("all");
  const [query, setQuery] = useState("");
  const names = useStudyNames();
  const term = simplify(query.trim());
  const labs = SANDBOX_LABS.filter(l =>
    (subject === "all" || subject === l.subjectId) && (dim === "all" || l.dimBadge.includes(dim)) &&
    simplify([names[l.subjectId], l.shortLabel, l.description, l.dimBadge, l.id === "wave_young_lab" ? "khe Y-âng" : ""].join(" ")).includes(term)
  );
  return <div className="dawn-wrap study-page explore">
    <header className="explore-hero lab-hero">
      <img alt="" src="/dawn-lab.webp" width="1740" height="580"/>
      <button className="study-back" onClick={onBack}><ArrowLeft size={16}/> Trang chủ</button>
      <h1>Phòng <em>thí nghiệm</em></h1>
      <label className="study-search"><Search size={18}/>
        <input aria-label="Tìm thí nghiệm" placeholder="Tìm con lắc, giao thoa, điện trường…" value={query} onChange={e=>setQuery(e.target.value)}/>
        {query && <button aria-label="Xóa tìm kiếm" onClick={()=>setQuery("")}><X size={17}/></button>}
      </label>
    </header>
    <div className="study-row">
      <div role="group" className="study-modes" aria-label="Chọn môn">
        <button aria-pressed={subject==="all"} onClick={()=>setSubject("all")}>Tất cả</button>
        {subjectIds.map(id=><button key={id} aria-pressed={id===subject} onClick={()=>setSubject(id)}>{names[id]}</button>)}
      </div>
      <div className="study-filters"><span aria-live="polite">{labs.length} thí nghiệm</span>
        <select value={dim} onChange={e=>setDim(e.target.value)} aria-label="Kiểu mô phỏng">
          <option value="all">2D và 3D</option><option>2D</option><option>3D</option>
        </select>
      </div>
    </div>
    {!labs.length && <div className="study-empty">Không có thí nghiệm phù hợp.
      <button className="study-link" onClick={()=>{setQuery("");setDim("all");setSubject("all");}}>Xóa bộ lọc</button>
    </div>}
    <div className="lab-shelf">
      {labs.map(l => <article key={l.id} className={"lab-tile dawn-" + l.subjectId}>
        <button className="lab-launch" onClick={()=>onLaunchLab(l.simType, l.defaultConfig)} aria-label={"Mở " + l.shortLabel}>
          <span className="lab-cover"><LabDrawing id={l.id}/><span>{l.dimBadge}</span></span>
          <strong>{l.shortLabel}<ArrowUpRight size={20}/></strong>
          <span className="lab-caption">{l.description}</span>
        </button>
        {l.lessonId && <button className="study-link" onClick={()=>onOpenLessonLab(l.lessonId!)}><BookOpen size={15}/> Mở trong bài học</button>}
      </article>)}
    </div>
  </div>;
}
