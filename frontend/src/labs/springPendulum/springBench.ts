import type { SpringRenderParams } from "./canvasRenderer";

const ink = "#20305a";
const accent = "#4854df";
const gold = "#ffca40";
const body = "'Be Vietnam Pro', sans-serif";

function box(c: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, r: number, color: string, line = 0) {
  c.beginPath();
  c.roundRect(x, y, w, h, r);
  c.fillStyle = color;
  c.fill();
  if (line) {
    c.lineWidth = line;
    c.strokeStyle = ink;
    c.stroke();
  }
}

function segment(c: CanvasRenderingContext2D, x: number, y: number, x2: number, y2: number, color: string, width: number) {
  c.beginPath();
  c.moveTo(x, y);
  c.lineTo(x2, y2);
  c.strokeStyle = color;
  c.lineWidth = width;
  c.stroke();
}

// Local coordinates along the spring axis, also used after rotating the vertical rig.
function coil(c: CanvasRenderingContext2D, length: number, radius: number, turns: number) {
  const lead = Math.min(radius * 1.1, length * .14);
  const pitch = (length - 2 * lead) / turns;
  const curl = Math.min(pitch * .52, radius * .83);
  c.save();
  c.lineCap = "round";
  c.lineJoin = "round";
  for (const [line, color] of [[radius * .34, ink], [radius * .15, "#9ca9ff"]] as const) {
    c.beginPath();
    c.moveTo(0, 0);
    c.lineTo(lead, 0);
    for (let i = 0; i < turns; i++) {
      const a = lead + pitch * i;
      const peak = a + pitch * .5 + curl * 2;
      c.bezierCurveTo(a + pitch/6, -radius * 1.34, peak - pitch/6, -radius * 1.34, peak, 0);
      c.bezierCurveTo(peak + pitch/6, radius * 1.34, a + pitch * 5/6, radius * 1.34, a + pitch, 0);
    }
    c.lineTo(length, 0);
    c.lineWidth = line;
    c.strokeStyle = color;
    c.stroke();
  }
  c.restore();
}

function mass(c: CanvasRenderingContext2D, x: number, y: number, s: number, wheels: boolean) {
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  if (wheels) {
    for (const dx of [-24, 24]) {
      box(c, dx - 10, 22, 20, 20, 10, "#6277a5", 3);
      box(c, dx - 4, 28, 8, 8, 4, "#ecf2ff");
    }
  }
  box(c, -41, -31, 82, 62, 13, "#ee9231", 3);
  box(c, -39, -29, 78, 52, 11, gold);
  box(c, -32, -23, 23, 5, 3, "#fff3af");
  box(c, -5, -23, 6, 5, 3, "#fff3af");
  c.fillStyle = ink;
  c.font = "italic bold 30px Georgia, serif";
  c.textAlign = "center";
  c.fillText("m", 0, 9);
  c.restore();
}

function vector(c: CanvasRenderingContext2D, x: number, y: number, dx: number, color: string, symbol: string) {
  if (Math.abs(dx) < 7) return;
  const sign = Math.sign(dx);
  segment(c, x, y, x + dx - sign * 5, y, color, 3.5);
  c.beginPath();
  c.moveTo(x + dx, y);
  c.lineTo(x + dx - sign * 10, y - 5);
  c.lineTo(x + dx - sign * 10, y + 5);
  c.closePath();
  c.fillStyle = color;
  c.fill();
  c.font = "italic bold 17px Georgia, serif";
  c.textAlign = sign > 0 ? "left" : "right";
  if (c.getTransform().b !== 0) {
    c.save();
    c.translate(x + dx, y);
    c.rotate(-Math.PI / 2);
    c.textAlign = "center";
    c.strokeStyle = "#f6f9ff";
    c.lineWidth = 4;
    c.strokeText(symbol, 0, sign > 0 ? 17 : -6);
    c.fillText(symbol, 0, sign > 0 ? 17 : -6);
    c.restore();
  } else c.fillText(symbol, x + dx + sign * 5, y + 5);
}

export function drawHorizontal(c: CanvasRenderingContext2D, p: SpringRenderParams) {
  const { w, h, kin, isDampingActive, isForcedResonance, showVectors } = p;
  const { x, v, omega, curA, phase } = kin;
  const s = Math.min(1.25, w / 650, h / 310);
  const left = .06 * w;
  const right = .94 * w;
  const origin = w * .55;
  const mid = h * .5;
  const rail = mid + s * 43;
  const amp = Math.max(.001, isForcedResonance ? curA : p.maxLinearAmp);
  const span = w * Math.min(.255, .105 + amp * .78);
  const pos = origin + x / amp * span;
  const start = left + 16 * s;
  const labelSize = w < 480 ? 11 : 13;
  c.save();
  c.lineCap = "round";
  c.textAlign = "center";
  c.font = "600 " + labelSize + "px " + body;
  const base = rail + 34;
  const value = Number((amp * 100).toFixed(1)) + " cm";
  for (const side of [-1, 0, 1]) {
    const px = origin + side * span;
    c.setLineDash([4, 6]);
    segment(c, px, mid - h * .25, px, rail, side ? "#b3bfde" : "#8a94fa", 1.5);
    c.setLineDash([]);
    c.fillStyle = side ? "#48577a" : accent;
    c.fillText(side === 0 ? "O" : (side < 0 ? "−" : "+") + value, px, base + 17);
  }
  // Scale below the rail, with a moving index on the same axis as the mass.
  segment(c, left + 4, base, right - 6, base, "#8a9abc", 1.4);
  const ticks = Math.floor((right - origin - 12) * 10 / span);
  for (let i = -ticks; i <= ticks; i++) {
    const px = origin + i * span / 10;
    segment(c, px, base, px, base - (i % 5 ? 5 : 10), i ? "#8191b6" : accent, i % 5 ? 1 : 2);
  }
  c.fillStyle = accent;
  c.beginPath();
  c.moveTo(pos, base - 2);
  c.lineTo(pos - 6, base - 14);
  c.lineTo(pos + 6, base - 14);
  c.fill();
  c.fillStyle = ink;
  c.font = "italic bold 16px Georgia, serif";
  c.fillText("x", right, base + 5);

  box(c, left - 3, rail + 5, right - left + 4, 13, 6, "#dce5f9");
  box(c, left - 5, rail, right - left + 8, 11, 5, isDampingActive ? "#ffba70" : "#a8bafa", 2.5);
  if (isDampingActive) {
    for (let i = left + 12; i < right; i += 10) segment(c, i - 5, rail + 8, i, rail + 3, "#ae6327", 1.5);
  }
  box(c, left - 6*s, mid - 62*s, 22*s, 105*s, 6*s, "#8496eb", 2.5);
  box(c, left - 3*s, mid - 59*s, 6*s, 98*s, 3*s, "#ccd8ff");
  for (const offset of [-49, 30]) box(c, left + s, mid + offset*s, 8*s, 8*s, 4*s, "#fff", 1.7);
  c.save();
  c.translate(start, mid);
  coil(c, pos - 41*s - start, s*19, w < 520 ? 8 : 11);
  c.restore();
  mass(c, pos, mid, s, true);
  if (showVectors) {
    const len = Math.min(w * .136, 122);
    const top = mid - s * 32 - 18;
    const gap = Math.min(25, (top - 15) / 4);
    const vel = v / (omega * amp);
    vector(c, pos, top - 2*gap, len * vel, "#008972", "v");
    vector(c, pos, top - gap, -len * x / amp, "#dc4254", "a");
    vector(c, pos, top, -len * x / amp * .78, accent, "F");
    if (isDampingActive) vector(c, pos, top - 3*gap, -.62 * len * vel, "#b45e16", "Fc");
    if (isForcedResonance) vector(c, pos, top - 4*gap, len * .8 * Math.cos(phase), "#853bb7", "F₀");
  }
  if (isDampingActive || isForcedResonance) {
    c.font = "600 " + labelSize + "px " + body;
    c.fillStyle = "#52618a";
    c.textAlign = "left";
    c.fillText("A = " + (curA * 100).toFixed(1) + " cm", left, 23);
  }
  c.restore();
}

export function drawVertical(c: CanvasRenderingContext2D, p: SpringRenderParams) {
  const { w, h, deltaL0, amplitude, kin, showVectors } = p;
  const x = .43*w;
  const s = Math.min(1, w / 460, h / 365);
  const eq = h * .565;
  const span = h * Math.min(.24, .1 + amplitude * .82);
  const y = eq + kin.x / amplitude * span;
  const natural = eq - deltaL0 / amplitude * span;
  c.save();
  c.lineCap = "round";
  c.textAlign = "left";
  c.font = "600 " + (w < 500 ? 11 : 13) + "px " + body;
  for (const [pos, label, color] of [[eq, "Cân bằng", accent], [natural, "Tự nhiên", "#546583"]] as const) {
    if (pos < 40) continue;
    c.setLineDash([4, 5]);
    segment(c, x, pos, .72*w, pos, color, 1.6);
    c.setLineDash([]);
    c.fillStyle = color;
    c.fillText(label, w * .74, pos + (pos === eq ? 12 : -5));
  }
  box(c, x - 76*s, 17, 152*s, 13, 5, "#a8bafa", 2.5);
  c.save();
  c.translate(x, 30);
  c.rotate(Math.PI / 2);
  coil(c, y - 31*s - 30, 16*s, 9);
  c.restore();
  mass(c, x, y, s, false);
  if (showVectors) {
    const length = h * .135;
    const vel = kin.v / (kin.omega * amplitude);
    c.save();
    c.translate(x, y);
    c.rotate(Math.PI / 2);
    vector(c, 0, 57*s, length * vel, "#008972", "v");
    vector(c, 0, -57*s, -length * kin.x / amplitude, "#dc4254", "a");
    vector(c, 0, -99*s, -length * (deltaL0 + kin.x) / (deltaL0 + amplitude), accent, "F");
    if (p.isDampingActive) vector(c, 0, 99*s, -.7 * length * vel, "#b45e16", "Fc");
    c.restore();
  }
  c.textAlign = "center";
  c.fillStyle = ink;
  c.fillText("Độ giãn cân bằng  " + (deltaL0 * 100).toFixed(1) + " cm", w/2, h-12);
  c.restore();
}
