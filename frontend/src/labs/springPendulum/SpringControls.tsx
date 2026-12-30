import { ChevronDown, SlidersHorizontal } from "lucide-react";
import type { ApparatusType } from "./constants";

interface SpringControlsProps {
  apparatus: ApparatusType;
  onApparatus: (ap: ApparatusType) => void;
  onMode: (mode: "forced" | "damped") => void;
  isForcedResonance: boolean;
  isDampingActive: boolean;
  dampingGamma: number;
  activeOmega: number;
  f0: number;
  k: number;
  m: number;
  amplitude: number;
  phi0Deg: number;
  driveFreq: number;
  pendulumLen: number;
  pendulumAngleDeg: number;
  gravityG: number;
  onSetOmegaDirect: (omega: number) => void;
  onPendulumLenChange: (val: number) => void;
  onPendulumAngleChange: (val: number) => void;
  onGravityChange: (val: number) => void;
  onPhi0Change: (val: number) => void;
  onKChange: (val: number) => void;
  onMChange: (val: number) => void;
  onAmplitudeChange: (val: number) => void;
  onDriveFreqChange: (val: number) => void;
  onToggleSpringDamping: (checked: boolean) => void;
  onDampingGammaChange: (val: number) => void;
}

interface RangeProps {
  name: string;
  symbol: string;
  unit: string;
  value: number;
  bounds: [number, number, number];
  change: (v: number) => void;
}

function Range({name, symbol, unit, value, bounds: [min, max, step], change}: RangeProps) {
  const fraction = Math.min(1, Math.max(0, (value - min) / (max - min)));
  const text = Number(value.toFixed(2)).toLocaleString("vi-VN") + (unit === "°" ? "" : " ") + unit;
  return <label className="sp-range">
    <span>{name} <i>{symbol}</i></span><strong>{text}</strong>
    <input type="range" aria-label={name} aria-valuetext={text} min={min} max={max} step={step}
      value={value} onChange={e => change(e.currentTarget.valueAsNumber)}
      style={{background: "linear-gradient(to right, var(--sp-accent) " + fraction * 100 + "%, #e2e7f6 0)"}}/>
  </label>;
}

export function SpringControls(p: SpringControlsProps) {
  const simple = p.apparatus === "pendulum";
  const locked = p.apparatus === "resonance" && !p.isForcedResonance;
  return <aside className="sp-controls">
    <h3><SlidersHorizontal size={18}/>Thông số</h3>
    <label className="sp-select">
      <select aria-label="Chọn mô hình" value={p.apparatus} onChange={e => p.onApparatus(e.target.value as ApparatusType)}>
        <option value="horizontal">Lò xo nằm ngang</option>
        <option value="vertical">Lò xo thẳng đứng</option>
        <option value="resonance">Tắt dần và cộng hưởng</option>
        <option value="pendulum">Con lắc đơn</option>
      </select><ChevronDown size={17}/>
    </label>
    {p.apparatus === "resonance" && <div className="sp-segment">
      <button type="button" aria-pressed={locked} onClick={() => p.onMode("damped")}>Tắt dần</button>
      <button type="button" aria-pressed={!locked} onClick={() => p.onMode("forced")}>Cưỡng bức</button>
    </div>}
    <div className="sp-ranges">
      {simple ? <>
        <Range name="Chiều dài" symbol="ℓ" unit="m" value={p.pendulumLen} bounds={[.15,3,.05]} change={p.onPendulumLenChange}/>
        <Range name="Biên độ góc" symbol="α₀" unit="°" value={p.pendulumAngleDeg} bounds={[4,20,1]} change={p.onPendulumAngleChange}/>
        <Range name="Gia tốc rơi tự do" symbol="g" unit="m/s²" value={p.gravityG} bounds={[1.62,15,.01]} change={p.onGravityChange}/>
      </> : <>
        <Range name="Độ cứng" symbol="k" unit="N/m" value={p.k} bounds={[2,240,1]} change={p.onKChange}/>
        <Range name="Khối lượng" symbol="m" unit="kg" value={p.m} bounds={[.1,2,.1]} change={p.onMChange}/>
        <Range name={p.isForcedResonance ? "Biên độ chuẩn" : "Biên độ"} symbol="A" unit="cm" value={p.amplitude * 100} bounds={[4,22,1]} change={v => p.onAmplitudeChange(v / 100)}/>
      </>}
      <Range name="Pha ban đầu" symbol="φ₀" unit="°" value={p.phi0Deg} bounds={[-180,180,15]} change={p.onPhi0Change}/>
      {p.isForcedResonance && <>
        <Range name="Tần số cưỡng bức" symbol="f" unit="Hz" value={p.driveFreq} bounds={[Math.min(.3, p.f0 * .25),Math.max(3.2,p.f0 * 2.1,p.driveFreq),.01]} change={p.onDriveFreqChange}/>
        <button className="sp-snap" type="button" onClick={() => p.onDriveFreqChange(p.f0)}>Đặt f = f₀ ≈ {p.f0.toFixed(2)} Hz</button>
      </>}
    </div>
    {!locked && <label className="sp-switch"><input type="checkbox" checked={p.isDampingActive} onChange={e => p.onToggleSpringDamping(e.target.checked)}/><span/>{simple ? "Lực cản" : "Ma sát"}</label>}
    {p.isDampingActive && <Range name="Hệ số tắt dần" symbol="γ" unit="s⁻¹" value={p.dampingGamma} bounds={[.12,.85,.01]} change={p.onDampingGammaChange}/>}
    <details className="sp-advanced">
      <summary>Điều chỉnh tần số góc<ChevronDown size={16}/></summary>
      <Range name="Tần số góc" symbol="ω" unit="rad/s" value={p.activeOmega} bounds={simple ? [1.8,8,.1] : [2,20,.1]} change={p.onSetOmegaDirect}/>
      <div className="sp-segment">
        {(simple ? [2.2,4,7] : [3,8,16]).map((v,i) =>
          <button key={i} type="button" title={v + " rad/s"} onClick={() => p.onSetOmegaDirect(v)}>{["Chậm","Vừa","Nhanh"][i]}</button>)}
      </div>
    </details>
  </aside>;
}
