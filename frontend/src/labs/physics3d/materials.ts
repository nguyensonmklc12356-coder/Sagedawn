import * as THREE from "three";
import type { Physics3DParams } from "./types";

export function wavelengthNmToColor(nm: number): THREE.Color {
  if (nm < 440) return new THREE.Color(0.55, 0.25, 0.95);
  if (nm < 490) return new THREE.Color(0.1, 0.65, 0.98);
  if (nm < 520) return new THREE.Color(0.1, 0.85, 0.55);
  if (nm < 580) return new THREE.Color(0.95, 0.85, 0.12);
  if (nm < 640) return new THREE.Color(0.98, 0.5, 0.1);
  return new THREE.Color(0.94, 0.2, 0.2);
}

const _unit = new THREE.Vector3();
export const _upY = new THREE.Vector3(0, 1, 0);
const _upX = new THREE.Vector3(1, 0, 0);
const _b1 = new THREE.Vector3();
const _b2 = new THREE.Vector3();
export const _dirVec = new THREE.Vector3();
export const _tangUnit = new THREE.Vector3();
export const _normUnit = new THREE.Vector3();
export const _aTotalVec = new THREE.Vector3();
export const _pS1 = new THREE.Vector3();
export const _pS2 = new THREE.Vector3();
export const _pM = new THREE.Vector3();
export const _colorScratch = new THREE.Color();

export function createHelixGeometry(segments = 140): THREE.BufferGeometry {
  const geo = new THREE.BufferGeometry();
  const positions = new Float32Array((segments + 1) * 3);
  geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  return geo;
}

export function updateHelixBuffer(
  geo: THREE.BufferGeometry,
  sx: number,
  sy: number,
  sz: number,
  ex: number,
  ey: number,
  ez: number,
  coils: number,
  radius: number,
  segments = 140
): void {
  const dx = ex - sx;
  const dy = ey - sy;
  const dz = ez - sz;
  const rawLen = Math.hypot(dx, dy, dz);
  const len = Math.max(0.2, rawLen);
  if (rawLen > 1e-6) {
    _unit.set(dx / rawLen, dy / rawLen, dz / rawLen);
  } else {
    _unit.set(0, -1, 0);
  }
  const upRef = Math.abs(_unit.y) < 0.9 ? _upY : _upX;
  _b1.crossVectors(_unit, upRef).normalize();
  _b2.crossVectors(_unit, _b1).normalize();

  const posAttr = geo.attributes.position as THREE.BufferAttribute;
  const arr = posAttr.array as Float32Array;
  for (let i = 0; i <= segments; i++) {
    const u = i / segments;
    const taper = u < 0.08 ? u / 0.08 : u > 0.92 ? (1 - u) / 0.08 : 1;
    const angle = u * coils * Math.PI * 2;
    const r = radius * taper;
    const c = Math.cos(angle) * r;
    const s = Math.sin(angle) * r;
    const base = i * 3;
    arr[base] = sx + _unit.x * u * len + _b1.x * c + _b2.x * s;
    arr[base + 1] = sy + _unit.y * u * len + _b1.y * c + _b2.y * s;
    arr[base + 2] = sz + _unit.z * u * len + _b1.z * c + _b2.z * s;
  }
  posAttr.needsUpdate = true;
}

export function updateLineEndpoints(
  line: THREE.Line,
  x1: number,
  y1: number,
  z1: number,
  x2: number,
  y2: number,
  z2: number
): void {
  const posAttr = line.geometry.attributes.position as THREE.BufferAttribute;
  const arr = posAttr.array as Float32Array;
  arr[0] = x1;
  arr[1] = y1;
  arr[2] = z1;
  arr[3] = x2;
  arr[4] = y2;
  arr[5] = z2;
  posAttr.needsUpdate = true;
}

export function getDefaultCameraPosition(params: Physics3DParams): THREE.Vector3 {
  if (params.scene === "wave" && params.waveMode === "water") {
    return new THREE.Vector3(0, 8.5, 10.5);
  }
  if (params.scene === "wave" && params.waveMode === "young") {
    return new THREE.Vector3(1.5, 5.2, 7.8);
  }
  return new THREE.Vector3(5.6, 4.4, 8.4);
}

export function createDefaultCameraTarget(): THREE.Vector3 {
  return new THREE.Vector3(0, 0.35, 0);
}

export function addStandardLightsAndGrid(scene: THREE.Scene): void {
  const ambient = new THREE.AmbientLight(0xffffff, 0.85);
  const dirLight = new THREE.DirectionalLight(0xffffff, 1.35);
  dirLight.position.set(6, 10, 7);
  const rimLight = new THREE.DirectionalLight(0x60a5fa, 0.55);
  rimLight.position.set(-7, 4, -6);
  scene.add(ambient, dirLight, rimLight);

  const grid = new THREE.GridHelper(16, 16, 0x334155, 0x1e293b);
  grid.position.y = -2.1;
  scene.add(grid);
}
