import React, { useEffect, useState } from "react";
import { Box, Layers, Maximize2, Minimize2, SlidersHorizontal } from "lucide-react";
import "./springPendulum/spring.css";
import "./workbench.css";

type Slot = React.ReactNode;

export function LabViews({ view, onChange }: { view: "2d" | "3d"; onChange: (v: "2d" | "3d") => void }) {
  return <div role="group" aria-label="Góc quan sát" className="lab-views">
    <button type="button" aria-pressed={view === "2d"} onClick={() => onChange("2d")}><Layers size={17}/>2D</button>
    <button type="button" aria-pressed={view === "3d"} onClick={() => onChange("3d")}><Box size={17}/>3D</button>
  </div>;
}

export function LabMode<T extends string>({ value, options, onChange }: {
  value:T; options:Record<T,string>; onChange:(v:T) => void;
}) {
  return <select aria-label="Chọn mô hình" value={value} onChange={e => onChange(e.target.value as T)}>
    {(Object.keys(options) as T[]).map(key => <option key={key} value={key}>{options[key]}</option>)}
  </select>;
}

export function LabFrame({ children, className = "" }: {children:(expand: Slot) => Slot; className?:string}) {
  const [expanded, setExpanded] = useState(false);
  useEffect(() => {
    if (!expanded) return;
    const onKey = (e:KeyboardEvent) => { if (e.key === "Escape") setExpanded(false); };
    const old = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    document.addEventListener("keydown", onKey);
    return () => {
      document.body.style.overflow = old;
      document.removeEventListener("keydown", onKey);
    };
  }, [expanded]);
  const label = expanded ? "Thu nhỏ" : "Toàn màn hình";
  return <div className={"sp-lab lab-desk " + className + (expanded ? " sp-full" : "")}>
    {children(<button type="button" className="sp-expand" aria-label={label} title={label} onClick={() => setExpanded(v => !v)}>
      {expanded ? <Minimize2 size={18}/> : <Maximize2 size={18}/>}
    </button>)}
  </div>;
}

interface MobileLabShellProps {
  toolbar: Slot;
  strip?: Slot;
  readings?: Slot;
  actions?: Slot;
  viewport: Slot;
  controls: Slot;
  extra?: Slot;
  controlsLabel?: string;
  className?: string;
}

export function MobileLabShell({
  toolbar, strip, readings, actions, viewport, controls, extra, controlsLabel = "Thông số", className,
}: MobileLabShellProps) {
  return <LabFrame className={className}>{expand => <>
    <div className="sp-layout">
      <section className="sp-stage" aria-label="Bàn thí nghiệm">
        <div className="sp-tabs lab-bar">{toolbar}{expand}</div>
        <div className="sp-window">
          {readings && <div className="lab-readings">{readings}</div>}
          <div className="lab-scene">{viewport}</div>
          {actions && <div className="sp-play lab-actions">{actions}</div>}
        </div>
        {strip && <div className="lab-tip">{strip}</div>}
      </section>
      <aside className="sp-controls">
        <h3><SlidersHorizontal size={18}/>{controlsLabel}</h3>
        {controls}
      </aside>
    </div>
    <div className="lab-extra">{extra}</div>
  </>}</LabFrame>;
}
