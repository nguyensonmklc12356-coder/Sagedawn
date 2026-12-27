import * as THREE from "three";
import { disposeObject3D } from "../threeCleanup";
import type { Physics3DParams, SceneController } from "./types";

function buildChargesScene(dynamicGroup: THREE.Group): SceneController {
  let simTime = 0;
  let lastFieldSignature = "";

  const chargeSphere1 = new THREE.Mesh(
    new THREE.SphereGeometry(0.42, 24, 24),
    new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d, roughness: 0.25 })
  );
  const chargeSphere2 = new THREE.Mesh(
    new THREE.SphereGeometry(0.42, 24, 24),
    new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a, roughness: 0.25 })
  );
  const probeSphere = new THREE.Mesh(
    new THREE.SphereGeometry(0.18, 18, 18),
    new THREE.MeshStandardMaterial({ color: 0x10b981, emissive: 0x065f46, roughness: 0.2 })
  );
  probeSphere.position.set(0, 1.35, 0);
  const probeFieldArrow = new THREE.ArrowHelper(
    new THREE.Vector3(1, 0, 0),
    new THREE.Vector3(0, 1.35, 0),
    1.1,
    0x10b981,
    0.24,
    0.13
  );
  const fieldLineGroup = new THREE.Group();
  const fieldTracerGroup = new THREE.Group();
  const forceArrow1 = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 1.2, 0xfacc15, 0.24, 0.14);
  const forceArrow2 = new THREE.ArrowHelper(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(), 1.2, 0xfacc15, 0.24, 0.14);

  dynamicGroup.add(
    chargeSphere1,
    chargeSphere2,
    probeSphere,
    probeFieldArrow,
    fieldLineGroup,
    fieldTracerGroup,
    forceArrow1,
    forceArrow2
  );

  return {
    onContextRestored() {
      lastFieldSignature = "";
    },
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }

      const halfSep = Math.max(0.9, ((p.distanceCm ?? 14) / 25) * 3.0);
      chargeSphere1.position.set(-halfSep, 0, 0);
      chargeSphere2.position.set(halfSep, 0, 0);

      const q1v = p.q1 ?? 4;
      const q2v = p.q2 ?? -4;
      const s1 = 0.8 + Math.min(0.45, Math.abs(q1v) * 0.05);
      const s2 = 0.8 + Math.min(0.45, Math.abs(q2v) * 0.05);
      chargeSphere1.scale.setScalar(s1);
      chargeSphere2.scale.setScalar(s2);
      (chargeSphere1.material as THREE.MeshStandardMaterial).color.setHex(
        q1v > 0 ? 0xef4444 : q1v < 0 ? 0x3b82f6 : 0x64748b
      );
      (chargeSphere1.material as THREE.MeshStandardMaterial).emissive.setHex(
        q1v > 0 ? 0x7f1d1d : q1v < 0 ? 0x1e3a8a : 0x1e293b
      );
      (chargeSphere2.material as THREE.MeshStandardMaterial).color.setHex(
        q2v > 0 ? 0xef4444 : q2v < 0 ? 0x3b82f6 : 0x64748b
      );
      (chargeSphere2.material as THREE.MeshStandardMaterial).emissive.setHex(
        q2v > 0 ? 0x7f1d1d : q2v < 0 ? 0x1e3a8a : 0x1e293b
      );

      // Update test probe +q0 resultant E-field vector at M = (0, 1.35, 0)
      const mx = 0;
      const my = 1.35;
      const r1sqP = Math.max(0.25, (mx + halfSep) ** 2 + my * my);
      const r2sqP = Math.max(0.25, (mx - halfSep) ** 2 + my * my);
      const r1P = Math.sqrt(r1sqP);
      const r2P = Math.sqrt(r2sqP);
      const exP = (q1v * (mx + halfSep)) / (r1sqP * r1P) + (q2v * (mx - halfSep)) / (r2sqP * r2P);
      const eyP = (q1v * my) / (r1sqP * r1P) + (q2v * my) / (r2sqP * r2P);
      const emag = Math.hypot(exP, eyP);
      if (emag > 0.05) {
        probeFieldArrow.visible = true;
        probeFieldArrow.setDirection(new THREE.Vector3(exP / emag, eyP / emag, 0));
        probeFieldArrow.setLength(Math.min(2.1, Math.max(0.65, emag * 0.7)), 0.24, 0.13);
      } else {
        probeFieldArrow.visible = false;
      }

      const sig = `${q1v}:${q2v}:${halfSep.toFixed(2)}`;
      if (sig !== lastFieldSignature) {
        lastFieldSignature = sig;
        disposeObject3D(fieldLineGroup);
        fieldLineGroup.clear();
        disposeObject3D(fieldTracerGroup);
        fieldTracerGroup.clear();

        const azCount = 8;
        const polarOffsets = [-0.85, -0.35, 0.35, 0.85];
        const sources = [
          { x: -halfSep, q: q1v },
          { x: halfSep, q: q2v },
        ];
        let lineIdx = 0;
        sources.forEach((src) => {
          if (Math.abs(src.q) < 0.2) return;
          const sign = src.q > 0 ? 1 : -1;
          for (let a = 0; a < azCount; a++) {
            const az = (a / azCount) * Math.PI * 2;
            for (const po of polarOffsets) {
              let px = src.x + 0.45 * Math.cos(po);
              let py = 0.45 * Math.sin(po) * Math.cos(az);
              let pz = 0.45 * Math.sin(po) * Math.sin(az);
              const pts = [new THREE.Vector3(px, py, pz)];
              for (let step = 0; step < 65; step++) {
                const r1sq = Math.max(0.18, (px + halfSep) ** 2 + py * py + pz * pz);
                const r2sq = Math.max(0.18, (px - halfSep) ** 2 + py * py + pz * pz);
                const r1 = Math.sqrt(r1sq);
                const r2 = Math.sqrt(r2sq);
                const ex = (q1v * (px + halfSep)) / (r1sq * r1) + (q2v * (px - halfSep)) / (r2sq * r2);
                const ey = (q1v * py) / (r1sq * r1) + (q2v * py) / (r2sq * r2);
                const ez = (q1v * pz) / (r1sq * r1) + (q2v * pz) / (r2sq * r2);
                const mag = Math.hypot(ex, ey, ez);
                if (mag < 1e-4) break;
                px += (sign * ex * 0.14) / mag;
                py += (sign * ey * 0.14) / mag;
                pz += (sign * ez * 0.14) / mag;
                pts.push(new THREE.Vector3(px, py, pz));
                if (Math.hypot(px, py, pz) > 6.5) break;
                if (Math.hypot(px + halfSep, py, pz) < 0.42 || Math.hypot(px - halfSep, py, pz) < 0.42) break;
              }
              const line = new THREE.Line(
                new THREE.BufferGeometry().setFromPoints(pts),
                new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.55 })
              );
              fieldLineGroup.add(line);

              // Add 2 smooth animated field-direction tracer dots on subset of field lines
              if (lineIdx % 3 === 0 && pts.length > 4) {
                const pathPts = sign > 0 ? pts : [...pts].reverse();
                for (const phaseShift of [0, 0.5]) {
                  const tracer = new THREE.Mesh(
                    new THREE.SphereGeometry(0.08, 12, 12),
                    new THREE.MeshBasicMaterial({ color: 0xfde047 })
                  );
                  tracer.userData = { pathPts, offset: (lineIdx * 0.17 + phaseShift) % 1 };
                  fieldTracerGroup.add(tracer);
                }
              }
              lineIdx++;
            }
          }
        });
      }

      probeSphere.scale.setScalar(1 + 0.1 * Math.sin(simTime * 4));

      fieldTracerGroup.children.forEach((obj) => {
        const tracer = obj as THREE.Mesh;
        const { pathPts, offset } = tracer.userData as { pathPts: THREE.Vector3[]; offset: number };
        if (!pathPts || pathPts.length < 2) return;
        const u = (((simTime * 0.38 + offset) % 1) + 1) % 1;
        const fIdx = u * (pathPts.length - 1);
        const i0 = Math.max(0, Math.min(pathPts.length - 2, Math.floor(fIdx)));
        const frac = fIdx - i0;
        tracer.position.lerpVectors(pathPts[i0], pathPts[i0 + 1], frac);
      });

      const hasPair = Math.abs(q1v) > 0.1 && Math.abs(q2v) > 0.1;
      forceArrow1.visible = hasPair;
      forceArrow2.visible = hasPair;
      if (hasPair) {
        const repel = q1v * q2v > 0;
        forceArrow1.position.set(-halfSep, 0.65, 0);
        forceArrow2.position.set(halfSep, 0.65, 0);
        forceArrow1.setDirection(new THREE.Vector3(repel ? -1 : 1, 0, 0));
        forceArrow2.setDirection(new THREE.Vector3(repel ? 1 : -1, 0, 0));
      }
    },
  };
}

function buildCapacitorScene(dynamicGroup: THREE.Group): SceneController {
  let simTime = 0;

  // Capacitor 3D: Two parallel conductive plates + dielectric slab + dipole polarization + breakdown arc
  const capTopMat = new THREE.MeshStandardMaterial({
    color: 0xef4444,
    emissive: 0x7f1d1d,
    emissiveIntensity: 0.35,
    metalness: 0.45,
    roughness: 0.3,
  });
  const capBotMat = new THREE.MeshStandardMaterial({
    color: 0x3b82f6,
    emissive: 0x1e3a8a,
    emissiveIntensity: 0.35,
    metalness: 0.45,
    roughness: 0.3,
  });
  const capTopPlate = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.22, 3.2), capTopMat);
  capTopPlate.position.set(0, 1.25, 0);
  const capBotPlate = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.22, 3.2), capBotMat);
  capBotPlate.position.set(0, -1.25, 0);

  const leadGeo = new THREE.CylinderGeometry(0.06, 0.06, 1.2, 12);
  const topLead = new THREE.Mesh(leadGeo, new THREE.MeshStandardMaterial({ color: 0xf87171, metalness: 0.6 }));
  topLead.position.set(0, 1.95, 0);
  const botLead = new THREE.Mesh(leadGeo, new THREE.MeshStandardMaterial({ color: 0x60a5fa, metalness: 0.6 }));
  botLead.position.set(0, -1.95, 0);

  const capDielectricMat = new THREE.MeshStandardMaterial({
    color: 0x38bdf8,
    transparent: true,
    opacity: 0.24,
    roughness: 0.15,
  });
  const dielectricSlab = new THREE.Mesh(new THREE.BoxGeometry(4.9, 2.2, 2.9), capDielectricMat);

  dynamicGroup.add(capTopPlate, capBotPlate, topLead, botLead, dielectricSlab);

  const capFieldArrows: THREE.ArrowHelper[] = [];
  for (let ix = -1.8; ix <= 1.8; ix += 1.2) {
    for (let iz = -0.8; iz <= 0.8; iz += 0.8) {
      const arr = new THREE.ArrowHelper(
        new THREE.Vector3(0, -1, 0),
        new THREE.Vector3(ix, 1.0, iz),
        2.0,
        0x38bdf8,
        0.24,
        0.12
      );
      dynamicGroup.add(arr);
      capFieldArrows.push(arr);
    }
  }

  // Polarized molecular dipoles inside dielectric (− near top + plate, + near bottom − plate)
  const capDipoles: THREE.Group[] = [];
  const dipPosGeo = new THREE.SphereGeometry(0.11, 10, 10);
  const dipPosMat = new THREE.MeshStandardMaterial({ color: 0xf87171, emissive: 0x991b1b });
  const dipNegMat = new THREE.MeshStandardMaterial({ color: 0x60a5fa, emissive: 0x1e40af });
  for (let ix = -1.2; ix <= 1.2; ix += 1.2) {
    for (let iz = -0.45; iz <= 0.45; iz += 0.9) {
      const grp = new THREE.Group();
      grp.position.set(ix, 0, iz);
      const negOrb = new THREE.Mesh(dipPosGeo, dipNegMat);
      negOrb.position.y = 0.14;
      const posOrb = new THREE.Mesh(dipPosGeo, dipPosMat);
      posOrb.position.y = -0.14;
      grp.add(negOrb, posOrb);
      dynamicGroup.add(grp);
      capDipoles.push(grp);
    }
  }

  const capSparkMesh = new THREE.Mesh(
    new THREE.CylinderGeometry(0.08, 0.08, 2.3, 8),
    new THREE.MeshBasicMaterial({ color: 0xfef08a })
  );
  capSparkMesh.visible = false;
  dynamicGroup.add(capSparkMesh);

  return {
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }

      const capUVal = p.capU ?? 120;
      const uRatio = Math.min(1, capUVal / 300);
      const epsVal = p.eps ?? 1;
      const isBreak = Boolean(p.capBreakdown);

      capTopMat.emissive.setHex(isBreak ? 0xdc2626 : 0x7f1d1d);
      capTopMat.emissiveIntensity = isBreak ? 1.1 + Math.abs(Math.sin(simTime * 16)) * 0.8 : 0.15 + uRatio * 0.85;
      capBotMat.emissiveIntensity = 0.15 + uRatio * 0.85;

      capDielectricMat.opacity = Math.min(0.45, 0.08 + ((epsVal - 1) / 8) * 0.35);
      capDielectricMat.color.setHex(isBreak ? 0xf87171 : epsVal > 1.2 ? 0x38bdf8 : 0x94a3b8);

      capFieldArrows.forEach((arr, idx) => {
        arr.visible = capUVal > 5;
        const pulse = 1.6 + 0.35 * Math.sin(simTime * 4 + idx * 0.6);
        arr.setLength(Math.max(0.5, pulse * (0.4 + 0.6 * uRatio)), 0.24, 0.12);
      });
      capDipoles.forEach((grp, idx) => {
        const stretch = 0.75 + uRatio * 0.65;
        grp.scale.set(1, stretch, 1);
        grp.rotation.z = Math.sin(simTime * 3.5 + idx) * (0.18 * (1 - uRatio * 0.7));
      });
      capSparkMesh.visible = isBreak && Math.sin(simTime * 35) > -0.2;
      capSparkMesh.position.x = Math.sin(simTime * 19) * 1.1;
      capSparkMesh.rotation.z = Math.sin(simTime * 27) * 0.25;
    },
  };
}

function buildUniformFieldScene(dynamicGroup: THREE.Group): SceneController {
  let simTime = 0;

  const topPlate = new THREE.Mesh(
    new THREE.BoxGeometry(6.2, 0.18, 3.0),
    new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d, emissiveIntensity: 0.25, roughness: 0.35 })
  );
  topPlate.position.set(0, 1.5, 0);
  const botPlate = new THREE.Mesh(
    new THREE.BoxGeometry(6.2, 0.18, 3.0),
    new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a, emissiveIntensity: 0.25, roughness: 0.35 })
  );
  botPlate.position.set(0, -1.5, 0);
  dynamicGroup.add(topPlate, botPlate);

  for (let ix = -2; ix <= 2; ix += 1.3) {
    for (let iz = -0.8; iz <= 0.8; iz += 0.8) {
      const eArr = new THREE.ArrowHelper(
        new THREE.Vector3(0, -1, 0),
        new THREE.Vector3(ix, 1.25, iz),
        2.5,
        0x38bdf8,
        0.24,
        0.12
      );
      dynamicGroup.add(eArr);
    }
  }

  const parabolaTrail = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-2.8, 0, 0), new THREE.Vector3(2.8, 0, 0)]),
    new THREE.LineBasicMaterial({ color: 0xfde047, transparent: true, opacity: 0.55 })
  );
  const electronOrb = new THREE.Mesh(
    new THREE.SphereGeometry(0.22, 20, 20),
    new THREE.MeshStandardMaterial({ color: 0xfacc15, emissive: 0xca8a04 })
  );
  const particleVelArrow = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 0.9, 0x22c55e, 0.2, 0.12);
  const particleAccArrow = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 0.9, 0xef4444, 0.22, 0.13);
  dynamicGroup.add(parabolaTrail, electronOrb, particleVelArrow, particleAccArrow);

  return {
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }

      const isProton = p.particleType === "proton";
      const orbMat = electronOrb.material as THREE.MeshStandardMaterial;
      orbMat.color.setHex(isProton ? 0xf87171 : 0xfacc15);
      orbMat.emissive.setHex(isProton ? 0xb91c1c : 0xca8a04);

      const cycle = (simTime * 0.65) % 1;
      const x = -2.8 + cycle * 5.6;
      const deflectSign = isProton ? -1 : 1;
      const v0Fac = Math.max(0.4, p.v0Factor ?? 1);
      const accel = ((p.plateU ?? 500) / Math.max(2, p.plateDCm ?? 10)) * 0.015;
      const calcY = (uCycle: number) => {
        const t = (uCycle * 2.2) / v0Fac;
        return Math.max(-1.25, Math.min(1.25, deflectSign * accel * t * t));
      };
      const y = calcY(cycle);
      electronOrb.position.set(x, y, 0);

      const trailPts: THREE.Vector3[] = [];
      for (let k = 0; k <= 28; k++) {
        const uk = k / 28;
        trailPts.push(new THREE.Vector3(-2.8 + uk * 5.6, calcY(uk), 0));
      }
      parabolaTrail.geometry.dispose();
      parabolaTrail.geometry = new THREE.BufferGeometry().setFromPoints(trailPts);

      particleVelArrow.position.set(x, y, 0);
      const vy = (deflectSign * accel * 2 * cycle * 2.2) / (v0Fac * v0Fac);
      const vDir = new THREE.Vector3(1.5, vy, 0).normalize();
      particleVelArrow.setDirection(vDir);

      particleAccArrow.position.set(x, y, 0);
      particleAccArrow.setDirection(new THREE.Vector3(0, deflectSign, 0));
    },
  };
}

export function buildElectricScene(dynamicGroup: THREE.Group, cur: Physics3DParams): SceneController {
  if (cur.elecMode === "charges") return buildChargesScene(dynamicGroup);
  if (cur.elecMode === "capacitor") return buildCapacitorScene(dynamicGroup);
  return buildUniformFieldScene(dynamicGroup);
}
