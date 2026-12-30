import React, { useState } from "react";
import { BookOpen, ChevronDown, ChevronUp } from "lucide-react";

export interface LegendItem {
  symbol: string;
  name: string;
  role: string;
  colorClass?: string;
}

interface SimulationLegendProps {
  title?: string;
  formula?: string;
  items: LegendItem[];
  defaultOpen?: boolean;
}

export const SimulationLegend: React.FC<SimulationLegendProps> = ({
  title = "Chú thích đại lượng, ký hiệu & vai trò",
  formula,
  items,
  defaultOpen = false,
}) => {
  const [open, setOpen] = useState(defaultOpen);

  if (items.length === 0) return null;

  return (
    <section className="lab-notes">
      <button type="button" aria-expanded={open} onClick={() => setOpen(v => !v)}>
        <BookOpen size={17}/>Ghi chú thí nghiệm
        {open ? <ChevronUp size={16}/> : <ChevronDown size={16}/>}
      </button>
      {open && <div>
        <h4>{title}</h4>
        {formula && <p className="lab-formula">{formula}</p>}
        <dl>
          {items.map(item => <div key={item.symbol + item.name}>
            <dt><span className={item.colorClass}>{item.symbol}</span>{item.name}</dt>
            <dd>{item.role}</dd>
          </div>)}
        </dl>
      </div>}
    </section>
  );
};
