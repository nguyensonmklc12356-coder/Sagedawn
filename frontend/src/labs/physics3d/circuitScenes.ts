import * as THREE from "three";
import type { Physics3DParams, SceneController } from "./types";

function buildMicroWireScene(dynamicGroup: THREE.Group): SceneController {
  let simTime = 0;

  const glassTube = new THREE.Mesh(
    new THREE.CylinderGeometry(1.45, 1.45, 7.6, 28, 1, true),
    new THREE.MeshStandardMaterial({
      color: 0xf59e0b,
      transparent: true,
      opacity: 0.22,
      roughness: 0.15,
      side: THREE.DoubleSide,
    })
  );
  glassTube.rotation.z = Math.PI / 2;
  dynamicGroup.add(glassTube);

  // End rings showing (+) right end and (-) left end matching wireEArrow (-1,0,0)
  const posRing = new THREE.Mesh(
    new THREE.TorusGeometry(1.46, 0.06, 12, 32),
    new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x991b1b })
  );
  posRing.rotation.y = Math.PI / 2;
  posRing.position.x = 3.8;
  const negRing = new THREE.Mesh(
    new THREE.TorusGeometry(1.46, 0.06, 12, 32),
    new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e40af })
  );
  negRing.rotation.y = Math.PI / 2;
  negRing.position.x = -3.8;
  dynamicGroup.add(posRing, negRing);

  // E-field & drift acceleration arrows inside wire
  const wireEArrow = new THREE.ArrowHelper(
    new THREE.Vector3(-1, 0, 0),
    new THREE.Vector3(1.5, 1.85, 0),
    3.0,
    0xfacc15,
    0.25,
    0.14
  );
  const wireAArrow = new THREE.ArrowHelper(
    new THREE.Vector3(1, 0, 0),
    new THREE.Vector3(-1.5, -1.85, 0),
    3.0,
    0xef4444,
    0.25,
    0.14
  );
  dynamicGroup.add(wireEArrow, wireAArrow);

  const ionCores: THREE.Mesh[] = [];
  const ionGeo = new THREE.SphereGeometry(0.18, 16, 16);
  const ionMat = new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0x7c2d12 });
  for (let ix = -2.8; ix <= 2.8; ix += 1.4) {
    for (let iy = -0.65; iy <= 0.65; iy += 0.65) {
      for (let iz = -0.5; iz <= 0.5; iz += 1.0) {
        const ion = new THREE.Mesh(ionGeo, ionMat);
        ion.userData = { bx: ix, by: iy, bz: iz, phase: ix * 1.7 + iy * 2.3 + iz };
        ion.position.set(ix, iy, iz);
        dynamicGroup.add(ion);
        ionCores.push(ion);
      }
    }
  }

  const driftElectrons: THREE.Mesh[] = [];
  const eGeo = new THREE.SphereGeometry(0.11, 14, 14);
  const eMat = new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0284c7, emissiveIntensity: 0.7 });
  for (let i = 0; i < 36; i++) {
    const e = new THREE.Mesh(eGeo, eMat);
    e.userData = {
      x: -3.6 + (i / 36) * 7.2,
      y: Math.sin(i * 2.1) * 0.9,
      z: Math.cos(i * 1.7) * 0.9,
    };
    dynamicGroup.add(e);
    driftElectrons.push(e);
  }

  return {
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }
      const driftSpd = Math.min(4.5, ((p.microI ?? 2) / Math.max(0.2, p.wireAreaMm2 ?? 1)) * 0.85);
      ionCores.forEach((ion) => {
        const { bx, by, bz, phase } = ion.userData as { bx: number; by: number; bz: number; phase: number };
        ion.position.set(
          bx + Math.sin(simTime * 11 + phase) * 0.03,
          by + Math.cos(simTime * 13 + phase) * 0.03,
          bz
        );
      });
      driftElectrons.forEach((e) => {
        const d = e.userData as { x: number; y: number; z: number };
        d.x += driftSpd * dt;
        if (d.x > 3.6) d.x = -3.6;
        e.position.set(d.x, d.y + Math.sin(simTime * 6 + d.x) * 0.04, d.z);
      });
    },
  };
}

function buildMacroCircuitScene(dynamicGroup: THREE.Group): SceneController {
  let simTime = 0;

  const board = new THREE.Mesh(
    new THREE.BoxGeometry(8.8, 0.24, 5.4),
    new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.65 })
  );
  board.position.y = -0.5;
  dynamicGroup.add(board);

  // Battery unit on left rail with explicit (+) red & (-) blue terminals
  const batBody = new THREE.Mesh(
    new THREE.BoxGeometry(1.25, 0.92, 1.95),
    new THREE.MeshStandardMaterial({ color: 0x0f766e, roughness: 0.4 })
  );
  batBody.position.set(-3.0, 0.1, 0);
  const batCapPos = new THREE.Mesh(
    new THREE.CylinderGeometry(0.16, 0.16, 0.28, 16),
    new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d })
  );
  batCapPos.position.set(-3.0, 0.68, -0.62);
  const batCapNeg = new THREE.Mesh(
    new THREE.CylinderGeometry(0.16, 0.16, 0.28, 16),
    new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a })
  );
  batCapNeg.position.set(-3.0, 0.68, 0.62);
  dynamicGroup.add(batBody, batCapPos, batCapNeg);

  // Rheostat R_N on back rail: ceramic cylinder + copper coils + sliding wiper
  const rheoBase = new THREE.Mesh(
    new THREE.CylinderGeometry(0.3, 0.3, 3.2, 20),
    new THREE.MeshStandardMaterial({ color: 0x475569, metalness: 0.45 })
  );
  rheoBase.rotation.z = Math.PI / 2;
  rheoBase.position.set(0.1, 0.25, -1.65);
  dynamicGroup.add(rheoBase);

  const coilMat = new THREE.MeshStandardMaterial({ color: 0xd97706, metalness: 0.75, roughness: 0.25 });
  for (let cx = -1.35; cx <= 1.55; cx += 0.24) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.035, 8, 18), coilMat);
    ring.rotation.y = Math.PI / 2;
    ring.position.set(cx, 0.25, -1.65);
    dynamicGroup.add(ring);
  }

  const sliderRail = new THREE.Mesh(
    new THREE.CylinderGeometry(0.05, 0.05, 3.4, 10),
    new THREE.MeshStandardMaterial({ color: 0x94a3b8, metalness: 0.8 })
  );
  sliderRail.rotation.z = Math.PI / 2;
  sliderRail.position.set(0.1, 0.88, -1.65);
  dynamicGroup.add(sliderRail);

  const rheostatSliderMesh = new THREE.Mesh(
    new THREE.BoxGeometry(0.42, 0.55, 0.54),
    new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0x9a3412, emissiveIntensity: 0.25 })
  );
  rheostatSliderMesh.position.set(0.1, 0.72, -1.65);
  dynamicGroup.add(rheostatSliderMesh);

  // Analog Ammeter unit on front rail with rotating needle
  const ammeterBody = new THREE.Mesh(
    new THREE.BoxGeometry(1.5, 0.55, 1.05),
    new THREE.MeshStandardMaterial({ color: 0x0f172a, roughness: 0.4 })
  );
  ammeterBody.position.set(0.0, -0.05, 1.65);
  const ammeterFace = new THREE.Mesh(
    new THREE.CylinderGeometry(0.42, 0.42, 0.08, 24),
    new THREE.MeshStandardMaterial({ color: 0xf8fafc, roughness: 0.2 })
  );
  ammeterFace.position.set(0.0, 0.24, 1.65);
  const ammeterNeedlePivot = new THREE.Group();
  ammeterNeedlePivot.position.set(0.0, 0.3, 1.65);
  const needle = new THREE.Mesh(
    new THREE.BoxGeometry(0.05, 0.03, 0.36),
    new THREE.MeshBasicMaterial({ color: 0xef4444 })
  );
  needle.position.z = -0.14;
  ammeterNeedlePivot.add(needle);
  dynamicGroup.add(ammeterBody, ammeterFace, ammeterNeedlePivot);

  // Light bulb / load on right rail
  const bulbSocket = new THREE.Mesh(
    new THREE.CylinderGeometry(0.36, 0.42, 0.45, 20),
    new THREE.MeshStandardMaterial({ color: 0x94a3b8, metalness: 0.7 })
  );
  bulbSocket.position.set(3.0, -0.1, 0.15);
  const bulbGlass = new THREE.Mesh(
    new THREE.SphereGeometry(0.68, 24, 24),
    new THREE.MeshStandardMaterial({ color: 0xfef9c3, transparent: true, opacity: 0.32, roughness: 0.1 })
  );
  bulbGlass.position.set(3.0, 0.62, 0.15);
  const bulbFilamentMat = new THREE.MeshStandardMaterial({
    color: 0xfef08a,
    emissive: 0xf59e0b,
    emissiveIntensity: 1.0,
  });
  const filament = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.05, 10, 24), bulbFilamentMat);
  filament.position.set(3.0, 0.58, 0.15);
  const bulbPointLight = new THREE.PointLight(0xfde047, 2.0, 9);
  bulbPointLight.position.set(3.0, 0.7, 0.15);
  dynamicGroup.add(bulbSocket, bulbGlass, filament, bulbPointLight);

  // 3D Copper bus rails forming closed loop
  const wireMat = new THREE.MeshStandardMaterial({ color: 0xd97706, metalness: 0.7, roughness: 0.3 });
  const topWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 6.0, 12), wireMat);
  topWire.rotation.z = Math.PI / 2;
  topWire.position.set(0, -0.1, -1.65);
  const botWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 6.0, 12), wireMat);
  botWire.rotation.z = Math.PI / 2;
  botWire.position.set(0, -0.1, 1.65);
  const leftWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 3.3, 12), wireMat);
  leftWire.rotation.x = Math.PI / 2;
  leftWire.position.set(-3.0, -0.1, 0);
  const rightWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 3.3, 12), wireMat);
  rightWire.rotation.x = Math.PI / 2;
  rightWire.position.set(3.0, -0.1, 0);
  dynamicGroup.add(topWire, botWire, leftWire, rightWire);

  const circuitLoopCharges: THREE.Mesh[] = [];
  const cGeo = new THREE.SphereGeometry(0.11, 12, 12);
  const cMat = new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0284c7, emissiveIntensity: 0.8 });
  for (let i = 0; i < 24; i++) {
    const c = new THREE.Mesh(cGeo, cMat);
    c.userData = { u: i / 24 };
    dynamicGroup.add(c);
    circuitLoopCharges.push(c);
  }

  return {
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }
      const rExt = p.rExt ?? 4.5;
      const emfVal = p.emf ?? 12;
      const rIntVal = p.rInt ?? 1.5;
      const isOpen = Boolean(p.switchOpen);
      const curI = isOpen ? 0 : emfVal / Math.max(0.05, rExt + rIntVal);
      const pwr = isOpen ? 0 : p.shortCircuit ? 0.1 : Math.min(1.6, p.loadPowerRatio ?? 0.8);

      const ratio = Math.min(1, Math.max(0, rExt / 20));
      const targetX = -1.3 + ratio * 2.8;
      rheostatSliderMesh.position.x += (targetX - rheostatSliderMesh.position.x) * Math.min(1, dt * 10 + 0.15);

      const iNorm = Math.min(1, curI / 10);
      const targetRot = (0.55 - iNorm * 1.1) * Math.PI * 0.55;
      ammeterNeedlePivot.rotation.y += (targetRot - ammeterNeedlePivot.rotation.y) * Math.min(1, dt * 8 + 0.12);

      bulbFilamentMat.emissive.setHex(p.shortCircuit && !isOpen ? 0xef4444 : 0xf59e0b);
      bulbFilamentMat.emissiveIntensity = isOpen
        ? 0.05
        : p.shortCircuit
          ? 0.4 + Math.abs(Math.sin(simTime * 12)) * 1.4
          : 0.3 + pwr * 2.2;

      bulbPointLight.intensity = isOpen ? 0 : p.shortCircuit ? 0.6 : 0.35 + pwr * 2.8;

      // Constant linear speed around true loop perimeter (6.0 top + 3.3 right + 6.0 bottom + 3.3 left = 18.6)
      const chargeSpd = isOpen ? 0 : p.shortCircuit ? 0.78 : Math.min(0.65, 0.08 + curI * 0.065);
      const wLoop = 6.0;
      const hLoop = 3.3;
      const perim = 2 * (wLoop + hLoop);
      circuitLoopCharges.forEach((c) => {
        const ud = c.userData as { u: number };
        ud.u = (ud.u + chargeSpd * dt) % 1;
        let d = ud.u * perim;
        let x = 0;
        let z = 0;
        if (d <= wLoop) {
          x = -3.0 + d;
          z = -1.65;
        } else if ((d -= wLoop) <= hLoop) {
          x = 3.0;
          z = -1.65 + d;
        } else if ((d -= hLoop) <= wLoop) {
          x = 3.0 - d;
          z = 1.65;
        } else {
          d -= wLoop;
          x = -3.0;
          z = 1.65 - d;
        }
        c.position.set(x, -0.02, z);
      });
    },
  };
}

export function buildCircuitScene(dynamicGroup: THREE.Group, cur: Physics3DParams): SceneController {
  if (cur.circuitMode === "micro") return buildMicroWireScene(dynamicGroup);
  return buildMacroCircuitScene(dynamicGroup);
}
