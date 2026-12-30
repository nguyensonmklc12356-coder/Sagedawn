import type { InputHTMLAttributes } from "react";

export function LabRange({min = 0, max = 100, value, style, ...input}: InputHTMLAttributes<HTMLInputElement>) {
  const width = Number(max) - Number(min);
  const fill = width > 0 ? Math.max(0, Math.min(1,(Number(value) - Number(min))/width)) : 0;
  return <input {...input} type="range" min={min} max={max} value={value}
    style={{...style, background:"linear-gradient(to right, var(--sp-accent) " + fill*100 + "%, #e2e7f6 0)"}}/>;
}
