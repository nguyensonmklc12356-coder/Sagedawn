import * as THREE from "three";
import { _colorScratch, _pM, _pS1, _pS2, updateLineEndpoints, wavelengthNmToColor } from "./materials";
import type { Physics3DParams, SceneController } from "./types";

function buildWaterInterferenceScene(dynamicGroup: THREE.Group): SceneController {
  let simTime = 0;

  // High-resolution smooth water surface (164 x 118 = >16 verts/wavelength, analytic normals)
  const geo = new THREE.PlaneGeometry(11.2, 8.0, 164, 118);
  geo.rotateX(-Math.PI / 2);
  const count = geo.attributes.position.count;
  geo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(count * 3), 3));
  const waterMesh = new THREE.Mesh(
    geo,
    new THREE.MeshStandardMaterial({
      vertexColors: true,
      roughness: 0.14,
      metalness: 0.18,
      side: THREE.DoubleSide,
    })
  );
  waterMesh.position.y = 0.2;

  // Sleek 3D Glass Ripple Tank Basin (floor + 4 tempered glass walls + 4 aluminum corner posts)
  const tankFloor = new THREE.Mesh(
    new THREE.BoxGeometry(11.4, 0.14, 8.2),
    new THREE.MeshStandardMaterial({ color: 0x081426, roughness: 0.85, metalness: 0.1 })
  );
  tankFloor.position.set(0, -0.42, 0);

  const glassMat = new THREE.MeshStandardMaterial({
    color: 0x38bdf8,
    transparent: true,
    opacity: 0.18,
    roughness: 0.08,
    metalness: 0.15,
  });
  const wallFront = new THREE.Mesh(new THREE.BoxGeometry(11.36, 0.96, 0.08), glassMat);
  wallFront.position.set(0, 0.06, 4.04);
  const wallBack = new THREE.Mesh(new THREE.BoxGeometry(11.36, 0.96, 0.08), glassMat);
  wallBack.position.set(0, 0.06, -4.04);
  const wallLeft = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.96, 8.08), glassMat);
  wallLeft.position.set(-5.64, 0.06, 0);
  const wallRight = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.96, 8.08), glassMat);
  wallRight.position.set(5.64, 0.06, 0);

  const matFrame = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.65, roughness: 0.3 });
  const cornerGeo = new THREE.BoxGeometry(0.14, 1.04, 0.14);
  const corners = [
    [-5.66, 0.06, -4.06],
    [5.66, 0.06, -4.06],
    [-5.66, 0.06, 4.06],
    [5.66, 0.06, 4.06],
  ].map(([cx, cy, cz]) => {
    const m = new THREE.Mesh(cornerGeo, matFrame);
    m.position.set(cx, cy, cz);
    return m;
  });

  // Overhead Vibrator Support Gantry positioned OUTSIDE the water tank rim (x = ±5.78)
  const crossbar = new THREE.Mesh(new THREE.BoxGeometry(11.75, 0.12, 0.16), matFrame);
  crossbar.position.set(0, 2.15, 0);
  const postL = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 2.75, 14), matFrame);
  postL.position.set(-5.78, 0.82, 0);
  const postR = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 2.75, 14), matFrame);
  postR.position.set(5.78, 0.82, 0);

  // Two Oscillating Plungers (Rods + Glowing Dipper Spheres + Surface Ripple Rings)
  const srcRod1 = new THREE.Mesh(
    new THREE.CylinderGeometry(0.045, 0.045, 1.8, 12),
    new THREE.MeshStandardMaterial({ color: 0xfdba74, metalness: 0.5 })
  );
  const srcRod2 = new THREE.Mesh(
    new THREE.CylinderGeometry(0.045, 0.045, 1.8, 12),
    new THREE.MeshStandardMaterial({ color: 0x7dd3fc, metalness: 0.5 })
  );
  const srcSphere1 = new THREE.Mesh(
    new THREE.SphereGeometry(0.22, 20, 20),
    new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0xc2410c, emissiveIntensity: 0.65 })
  );
  const srcSphere2 = new THREE.Mesh(
    new THREE.SphereGeometry(0.22, 20, 20),
    new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0284c7, emissiveIntensity: 0.65 })
  );
  const srcHalo1 = new THREE.Mesh(
    new THREE.TorusGeometry(0.32, 0.03, 10, 32),
    new THREE.MeshBasicMaterial({ color: 0xfb923c, transparent: true, opacity: 0.85 })
  );
  srcHalo1.rotation.x = Math.PI / 2;
  const srcHalo2 = new THREE.Mesh(
    new THREE.TorusGeometry(0.32, 0.03, 10, 32),
    new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.85 })
  );
  srcHalo2.rotation.x = Math.PI / 2;

  // Synchronized 3D Probe Point M + path lines d1 (S1->M) and d2 (S2->M)
  const waterProbeOrb = new THREE.Mesh(
    new THREE.SphereGeometry(0.17, 18, 18),
    new THREE.MeshStandardMaterial({ color: 0x10b981, emissive: 0x047857, emissiveIntensity: 0.65 })
  );
  const waterProbeLine1 = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-2, 0.25, 0), new THREE.Vector3(1, 0.25, -1)]),
    new THREE.LineBasicMaterial({ color: 0xfdba74, transparent: true, opacity: 0.9 })
  );
  const waterProbeLine2 = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(2, 0.25, 0), new THREE.Vector3(1, 0.25, -1)]),
    new THREE.LineBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.9 })
  );

  // Floating Medium Particle Buoys showing water elements oscillating UP & DOWN in place
  const waterBuoys: { mesh: THREE.Mesh; x: number; z: number }[] = [];
  const buoyCoords = [
    { x: 0, z: 1.9 },
    { x: -1.8, z: 2.3 },
    { x: 2.4, z: -1.7 },
  ];
  const buoyGeo = new THREE.SphereGeometry(0.13, 16, 16);
  buoyCoords.forEach((bc) => {
    const mesh = new THREE.Mesh(
      buoyGeo,
      new THREE.MeshStandardMaterial({ color: 0xfacc15, emissive: 0xca8a04, emissiveIntensity: 0.55 })
    );
    dynamicGroup.add(mesh);
    waterBuoys.push({ mesh, x: bc.x, z: bc.z });
  });

  dynamicGroup.add(
    waterMesh,
    tankFloor,
    wallFront,
    wallBack,
    wallLeft,
    wallRight,
    ...corners,
    crossbar,
    postL,
    postR,
    srcRod1,
    srcRod2,
    srcSphere1,
    srcSphere2,
    srcHalo1,
    srcHalo2,
    waterProbeOrb,
    waterProbeLine1,
    waterProbeLine2
  );

  return {
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }

      const posAttr = waterMesh.geometry.attributes.position as THREE.BufferAttribute;
      const normAttr = waterMesh.geometry.attributes.normal as THREE.BufferAttribute;
      const colAttr = waterMesh.geometry.attributes.color as THREE.BufferAttribute;
      const worldPerCm = 11.2 / 26;
      const sep = Math.max(1.2, (p.srcSepCm ?? 10) * worldPerCm);
      const halfSep = sep * 0.5;
      const lam = Math.max(0.48, (p.waterLambdaCm ?? 2.4) * worldPerCm);
      const kW = (2 * Math.PI) / lam;
      const baseAmp = Math.min(0.22, lam * 0.21);
      const w = 2 * Math.PI * 1.45;
      const phaseDiff = p.oppositePhase ? Math.PI : 0;

      // Oscillate the two physical source plungers S1 & S2 vertically in phase / opposite phase
      const osc1 = baseAmp * 1.35 * Math.cos(w * simTime);
      const osc2 = baseAmp * 1.35 * Math.cos(w * simTime + phaseDiff);
      const srcY1 = 0.34 + osc1;
      const srcY2 = 0.34 + osc2;
      srcSphere1.position.set(-halfSep, srcY1, 0);
      srcSphere2.position.set(halfSep, srcY2, 0);

      const len1 = Math.max(0.4, 2.15 - srcY1);
      srcRod1.scale.y = len1 / 1.8;
      srcRod1.position.set(-halfSep, srcY1 + len1 / 2, 0);

      const len2 = Math.max(0.4, 2.15 - srcY2);
      srcRod2.scale.y = len2 / 1.8;
      srcRod2.position.set(halfSep, srcY2 + len2 / 2, 0);

      const pulse1 = (simTime * 1.45) % 1;
      srcHalo1.position.set(-halfSep, 0.24 + osc1 * 0.35, 0);
      srcHalo1.scale.setScalar(0.65 + pulse1 * 2.0);
      (srcHalo1.material as THREE.MeshBasicMaterial).opacity = (1 - pulse1) * 0.8;

      const pulse2 = (simTime * 1.45 + (p.oppositePhase ? 0.5 : 0)) % 1;
      srcHalo2.position.set(halfSep, 0.24 + osc2 * 0.35, 0);
      srcHalo2.scale.setScalar(0.65 + pulse2 * 2.0);
      (srcHalo2.material as THREE.MeshBasicMaterial).opacity = (1 - pulse2) * 0.8;

      const evalWaterY = (wx: number, wz: number) => {
        const d1 = Math.hypot(wx + halfSep, wz);
        const d2 = Math.hypot(wx - halfSep, wz);
        const a1 = baseAmp / Math.sqrt(1 + 0.16 * d1);
        const a2 = baseAmp / Math.sqrt(1 + 0.16 * d2);
        return (
          a1 * Math.cos(w * simTime - kW * d1) +
          a2 * Math.cos(w * simTime - kW * d2 + phaseDiff)
        );
      };

      const posArr = posAttr.array as Float32Array;
      const normArr = normAttr.array as Float32Array;
      const colArr = colAttr.array as Float32Array;
      const maxPossibleY = Math.max(0.18, baseAmp * 2.0);
      const wt = w * simTime;

      for (let i = 0; i < posAttr.count; i++) {
        const i3 = i * 3;
        const x = posArr[i3];
        const z = posArr[i3 + 2];
        const dx1 = x + halfSep;
        const dx2 = x - halfSep;
        const d1 = Math.hypot(dx1, z);
        const d2 = Math.hypot(dx2, z);
        const r1Safe = Math.max(0.18, d1);
        const r2Safe = Math.max(0.18, d2);
        const a1 = baseAmp / Math.sqrt(1 + 0.16 * d1);
        const a2 = baseAmp / Math.sqrt(1 + 0.16 * d2);
        const ph1 = wt - kW * d1;
        const ph2 = wt - kW * d2 + phaseDiff;
        const c1 = Math.cos(ph1);
        const s1 = Math.sin(ph1);
        const c2 = Math.cos(ph2);
        const s2 = Math.sin(ph2);

        const y = a1 * c1 + a2 * c2;
        posArr[i3 + 1] = y;

        // Analytic surface normal for silky-smooth glossy lighting at 60 FPS
        const k1 = (a1 * kW * s1) / r1Safe;
        const k2 = (a2 * kW * s2) / r2Safe;
        const dydx = k1 * dx1 + k2 * dx2;
        const dydz = (k1 + k2) * z;
        const invLen = 1 / Math.sqrt(dydx * dydx + 1 + dydz * dydz);
        normArr[i3] = -dydx * invLen;
        normArr[i3 + 1] = invLen;
        normArr[i3 + 2] = -dydz * invLen;

        // Smooth ocean-blue color gradient (deep navy trough -> sapphire mid -> bright cyan-white crest)
        const u = Math.max(0, Math.min(1, (y / maxPossibleY + 1) * 0.5));
        if (u < 0.5) {
          const s = u * 2;
          colArr[i3] = 0.04 + s * 0.06;
          colArr[i3 + 1] = 0.18 + s * 0.34;
          colArr[i3 + 2] = 0.38 + s * 0.42;
        } else {
          const s = (u - 0.5) * 2;
          colArr[i3] = 0.1 + s * 0.78;
          colArr[i3 + 1] = 0.52 + s * 0.45;
          colArr[i3 + 2] = 0.8 + s * 0.2;
        }
      }
      posAttr.needsUpdate = true;
      normAttr.needsUpdate = true;
      colAttr.needsUpdate = true;

      // Update synchronized 3D Probe M & lines S1->M, S2->M
      const xM = ((p.waterProbeXNorm ?? 0.62) - 0.5) * 11.2;
      const zM = ((p.waterProbeYNorm ?? 0.34) - 0.5) * 8.0;
      const yM = 0.28 + evalWaterY(xM, zM);
      waterProbeOrb.position.set(xM, yM, zM);
      updateLineEndpoints(waterProbeLine1, -halfSep, srcY1, 0, xM, yM, zM);
      updateLineEndpoints(waterProbeLine2, halfSep, srcY2, 0, xM, yM, zM);

      // Update floating buoy markers to prove water particles oscillate UP & DOWN around equilibrium
      waterBuoys.forEach((b) => {
        b.mesh.position.set(b.x, 0.26 + evalWaterY(b.x, b.z), b.z);
      });
    },
  };
}

function buildYoungScene(dynamicGroup: THREE.Group, cur: Physics3DParams): SceneController {
  let simTime = 0;
  let prevYoungTexKey = "";

  const bench = new THREE.Mesh(
    new THREE.BoxGeometry(10.8, 0.22, 4.2),
    new THREE.MeshStandardMaterial({ color: 0x0f172a, roughness: 0.7 })
  );
  bench.position.set(0.2, -1.15, 0);
  const axisRail = new THREE.Mesh(
    new THREE.BoxGeometry(9.4, 0.02, 0.03),
    new THREE.MeshBasicMaterial({ color: 0x475569, transparent: true, opacity: 0.55 })
  );
  axisRail.position.set(0.1, -0.02, 0);

  const laserColor = cur.isWhiteLight ? new THREE.Color(0xe2e8f0) : wavelengthNmToColor(cur.lightNm ?? 600);
  const youngLaserMat = new THREE.MeshBasicMaterial({ color: laserColor, transparent: true, opacity: 0.45 });
  const laserBody = new THREE.Mesh(
    new THREE.CylinderGeometry(0.22, 0.24, 1.25, 18),
    new THREE.MeshStandardMaterial({ color: 0x475569, metalness: 0.4, roughness: 0.4 })
  );
  laserBody.rotation.z = Math.PI / 2;
  laserBody.position.set(-4.35, 0.2, 0);

  const beamIn = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.26, 2.75, 14, 1, true), youngLaserMat);
  beamIn.rotation.z = Math.PI / 2;
  beamIn.position.set(-2.38, 0.2, 0);

  // Animated incoming wavefront rings from source F toward slits F1, F2
  const youngIncomingRings: THREE.Mesh[] = [];
  for (let i = 0; i < 4; i++) {
    const ring = new THREE.Mesh(
      new THREE.RingGeometry(0.08, 0.11, 20),
      new THREE.MeshBasicMaterial({ color: laserColor, transparent: true, opacity: 0.55, side: THREE.DoubleSide })
    );
    ring.rotation.y = Math.PI / 2;
    ring.userData = { phaseOffset: i / 4 };
    dynamicGroup.add(ring);
    youngIncomingRings.push(ring);
  }

  // Dynamic Double-Slit Plate grounded flush onto optical bench (y = -1.04 .. 1.34)
  const barrierMat = new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.5 });
  const youngBarTop = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.38, 1.3), barrierMat);
  const youngBarMid = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.38, 0.65), barrierMat);
  const youngBarBot = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.38, 1.3), barrierMat);

  const slitDotMat = new THREE.MeshBasicMaterial({ color: 0xfef08a });
  const youngSlitDot1 = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 12), slitDotMat);
  const youngSlitDot2 = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 12), slitDotMat);

  // High-res 3D Dynamic Wave Interference Field Plane between slits (-0.95) and Screen (scrX)
  const fieldGeo = new THREE.PlaneGeometry(4.8, 3.5, 128, 96);
  fieldGeo.rotateX(-Math.PI / 2);
  const fCount = fieldGeo.attributes.position.count;
  fieldGeo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(fCount * 3), 3));
  const youngFieldMesh = new THREE.Mesh(
    fieldGeo,
    new THREE.MeshBasicMaterial({
      vertexColors: true,
      transparent: true,
      opacity: 0.9,
      side: THREE.DoubleSide,
    })
  );
  youngFieldMesh.position.set(1.45, -0.1, 0);

  // Animated optical paths d1 (F1 -> M) & d2 (F2 -> M) + traveling wave beads
  const youngRayLine1 = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.95, 0.25, -0.4), new THREE.Vector3(3.8, 0.25, 0)]),
    new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.9 })
  );
  const youngRayLine2 = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.95, 0.25, 0.4), new THREE.Vector3(3.8, 0.25, 0)]),
    new THREE.LineBasicMaterial({ color: 0xe879f9, transparent: true, opacity: 0.9 })
  );

  const youngPhotonBeads1: THREE.Mesh[] = [];
  const youngPhotonBeads2: THREE.Mesh[] = [];
  const beadGeo = new THREE.SphereGeometry(0.06, 10, 10);
  const beadMat1 = new THREE.MeshBasicMaterial({ color: 0x7dd3fc });
  const beadMat2 = new THREE.MeshBasicMaterial({ color: 0xf0abfc });
  for (let i = 0; i < 6; i++) {
    const b1 = new THREE.Mesh(beadGeo, beadMat1);
    const b2 = new THREE.Mesh(beadGeo, beadMat2);
    dynamicGroup.add(b1, b2);
    youngPhotonBeads1.push(b1);
    youngPhotonBeads2.push(b2);
  }

  // Observation Screen E + dark laboratory frame backing + glowing marker sphere M
  const scrCanvas = document.createElement("canvas");
  scrCanvas.width = 256;
  scrCanvas.height = 128;
  const tex = new THREE.CanvasTexture(scrCanvas);
  const youngScreenMat = new THREE.MeshBasicMaterial({ map: tex, side: THREE.DoubleSide });
  const youngScreenMesh = new THREE.Mesh(new THREE.PlaneGeometry(3.5, 2.4), youngScreenMat);
  youngScreenMesh.rotation.y = -Math.PI / 2;
  youngScreenMesh.position.set(3.85, 0.25, 0);
  const youngScreenBack = new THREE.Mesh(
    new THREE.BoxGeometry(0.1, 2.58, 3.66),
    new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.55, metalness: 0.35 })
  );
  youngScreenBack.position.set(3.92, 0.22, 0);

  const youngProbeM = new THREE.Mesh(
    new THREE.SphereGeometry(0.11, 14, 14),
    new THREE.MeshBasicMaterial({ color: 0xfbbf24 })
  );

  dynamicGroup.add(
    bench,
    axisRail,
    laserBody,
    beamIn,
    youngBarTop,
    youngBarMid,
    youngBarBot,
    youngSlitDot1,
    youngSlitDot2,
    youngFieldMesh,
    youngRayLine1,
    youngRayLine2,
    youngScreenMesh,
    youngScreenBack,
    youngProbeM
  );

  return {
    onContextRestored() {
      prevYoungTexKey = "";
    },
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }

      const isWhite = Boolean(p.isWhiteLight);
      const lamNm = p.lightNm ?? 600;
      const aMm = Math.max(0.2, p.slitAMm ?? 1.0);
      const dM = Math.max(0.5, p.screenDM ?? 2.0);
      const xMm = p.screenXMm ?? 0;
      const fringeI = ((lamNm * 1e-3) * dM) / aMm;
      const rgb = isWhite ? new THREE.Color(0xe2e8f0) : wavelengthNmToColor(lamNm);
      youngLaserMat.color.copy(rgb);

      const slitX = -1.0;
      const slitHalf = 0.22 + ((aMm - 0.2) / 2.8) * 0.62;
      const scrX = 1.65 + ((dM - 0.5) / 2.7) * 2.45;
      const scrW = 3.5;
      const X_MAX = 10.0;
      const iWorld = Math.max(0.08, (fringeI / X_MAX) * (scrW / 2));

      // Update dynamic double-slit barrier openings & glowing dots (grounded at y = 0.15)
      const slitGap = 0.08;
      const midSpan = Math.max(0.12, 2 * slitHalf - slitGap);
      youngBarMid.scale.set(1, 1, midSpan / 0.65);
      youngBarMid.position.set(slitX, 0.15, 0);
      const sideSpan = Math.max(0.2, 1.85 - (slitHalf + slitGap * 0.5));
      youngBarTop.scale.set(1, 1, sideSpan / 1.3);
      youngBarTop.position.set(slitX, 0.15, -(slitHalf + slitGap * 0.5 + sideSpan / 2));
      youngBarBot.scale.set(1, 1, sideSpan / 1.3);
      youngBarBot.position.set(slitX, 0.15, slitHalf + slitGap * 0.5 + sideSpan / 2);

      youngSlitDot1.position.set(slitX + 0.06, 0.2, -slitHalf);
      youngSlitDot2.position.set(slitX + 0.06, 0.2, slitHalf);

      // Move observation screen + backing frame dynamically with D
      youngScreenMesh.position.set(scrX, 0.25, 0);
      youngScreenBack.position.set(scrX + 0.06, 0.22, 0);

      // Animate incoming rings from laser toward slits
      youngIncomingRings.forEach((ring) => {
        const ud = ring.userData as { phaseOffset: number };
        const prog = (simTime * 0.8 + ud.phaseOffset) % 1;
        ring.position.set(-3.7 + prog * 2.6, 0.2, 0);
        ring.scale.setScalar(0.8 + prog * 2.4);
        const mat = ring.material as THREE.MeshBasicMaterial;
        mat.color.copy(rgb);
        mat.opacity = Math.max(0.08, 0.55 * (1 - prog * 0.5));
      });

      // Update 3D Wave Interference Field Mesh (exact bright & dark lanes leading to screen!)
      const fieldSpan = Math.max(0.8, scrX - (slitX + 0.06));
      youngFieldMesh.scale.set(fieldSpan / 4.8, 1, 1);
      youngFieldMesh.position.set(slitX + 0.06 + fieldSpan / 2, -0.05, 0);
      const geo = youngFieldMesh.geometry as THREE.PlaneGeometry;
      const pos = geo.attributes.position as THREE.BufferAttribute;
      const colAttr = geo.attributes.color as THREE.BufferAttribute;
      const dWorld = scrX - slitX;
      const envLambda = Math.max(0.05, (2 * slitHalf * iWorld) / dWorld);
      const kEnv = (2 * Math.PI) / envLambda;
      const kProp = 10.5;
      const wTime = simTime * 6.0;

      for (let idx = 0; idx < pos.count; idx++) {
        const localX = pos.getX(idx);
        const worldX = slitX + 0.06 + ((localX + 2.4) / 4.8) * fieldSpan;
        const worldZ = pos.getZ(idx);
        const r1 = Math.hypot(worldX - slitX, worldZ + slitHalf);
        const r2 = Math.hypot(worldX - slitX, worldZ - slitHalf);
        const env = Math.cos(0.5 * kEnv * (r2 - r1));
        const carrier = Math.sin(0.5 * kProp * (r1 + r2) - wTime);
        const atten = 1 / (1 + 0.12 * (r1 + r2));
        const waveY = 0.16 * env * carrier * atten;
        pos.setY(idx, waveY);

        const bright = Math.min(1, env * env * 0.85 + Math.max(0, env * carrier) * 0.45);
        colAttr.setXYZ(
          idx,
          0.04 + rgb.r * bright * 0.96,
          0.05 + rgb.g * bright * 0.95,
          0.08 + rgb.b * bright * 0.92
        );
      }
      pos.needsUpdate = true;
      colAttr.needsUpdate = true;

      // Update target sphere M on screen + animated photon rays d1, d2
      const zM = Math.max(-scrW / 2 + 0.05, Math.min(scrW / 2 - 0.05, (xMm / X_MAX) * (scrW / 2)));
      _pS1.set(slitX + 0.06, 0.2, -slitHalf);
      _pS2.set(slitX + 0.06, 0.2, slitHalf);
      _pM.set(scrX - 0.06, 0.25, zM);
      youngProbeM.position.copy(_pM);

      updateLineEndpoints(youngRayLine1, _pS1.x, _pS1.y, _pS1.z, _pM.x, _pM.y, _pM.z);
      updateLineEndpoints(youngRayLine2, _pS2.x, _pS2.y, _pS2.z, _pM.x, _pM.y, _pM.z);
      youngPhotonBeads1.forEach((b, i) => {
        const u = (simTime * 0.45 + i / youngPhotonBeads1.length) % 1;
        b.position.lerpVectors(_pS1, _pM, u);
      });
      youngPhotonBeads2.forEach((b, i) => {
        const u = (simTime * 0.45 + i / youngPhotonBeads2.length) % 1;
        b.position.lerpVectors(_pS2, _pM, u);
      });

      // Update Observation Screen canvas texture ONLY when optical parameters change
      const curYoungTexKey = `${isWhite ? 1 : 0}-${lamNm}-${aMm.toFixed(2)}-${dM.toFixed(2)}-${xMm.toFixed(2)}`;
      if (curYoungTexKey !== prevYoungTexKey) {
        prevYoungTexKey = curYoungTexKey;
        const map = youngScreenMat.map as THREE.CanvasTexture;
        const imgCanvas = map.image as HTMLCanvasElement;
        const ctx = imgCanvas.getContext("2d");
        if (ctx) {
          ctx.fillStyle = "#040812";
          ctx.fillRect(0, 0, imgCanvas.width, imgCanvas.height);
          for (let px = 0; px < imgCanvas.width; px++) {
            const xSampleMm = (px / (imgCanvas.width - 1)) * (2 * X_MAX) - X_MAX;
            let cr = 0;
            let cg = 0;
            let cb = 0;
            if (isWhite) {
              for (let l = 390; l <= 750; l += 20) {
                const iL = ((l * 1e-3) * dM) / aMm;
                const valW = Math.cos((Math.PI * xSampleMm) / iL) ** 2;
                const lc = _colorScratch.copy(wavelengthNmToColor(l));
                cr += lc.r * 255 * valW;
                cg += lc.g * 255 * valW;
                cb += lc.b * 255 * valW;
              }
              const sc = 3.0 / 19;
              cr = Math.min(255, Math.round(cr * sc));
              cg = Math.min(255, Math.round(cg * sc));
              cb = Math.min(255, Math.round(cb * sc));
            } else {
              const cosVal = Math.cos((Math.PI * xSampleMm) / Math.max(0.05, fringeI));
              const intensity = Math.pow(cosVal * cosVal, 0.88);
              cr = Math.round(rgb.r * 255 * intensity);
              cg = Math.round(rgb.g * 255 * intensity);
              cb = Math.round(rgb.b * 255 * intensity);
            }
            ctx.fillStyle = `rgb(${cr}, ${cg}, ${cb})`;
            ctx.fillRect(px, 0, 1, imgCanvas.height);
          }
          const cxO = imgCanvas.width / 2;
          ctx.fillStyle = "rgba(255,255,255,0.4)";
          ctx.fillRect(cxO - 1, 0, 2, imgCanvas.height);
          const mxPx = ((xMm + X_MAX) / (2 * X_MAX)) * imgCanvas.width;
          ctx.fillStyle = "#fbbf24";
          ctx.fillRect(mxPx - 1.5, 0, 3, imgCanvas.height);
          map.needsUpdate = true;
        }
      }
    },
  };
}

function buildStringWaveScene(dynamicGroup: THREE.Group, isStanding: boolean): SceneController {
  let simTime = 0;

  const rod = new THREE.Mesh(
    new THREE.CylinderGeometry(0.03, 0.03, 9.6, 12),
    new THREE.MeshBasicMaterial({ color: 0x475569, transparent: true, opacity: 0.45 })
  );
  rod.rotation.z = Math.PI / 2;
  dynamicGroup.add(rod);

  // Oscillating Source Vibrator Driver at left end driving the medium particles
  const driverStand = new THREE.Mesh(
    new THREE.CylinderGeometry(0.08, 0.1, 2.8, 12),
    new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.6 })
  );
  driverStand.position.set(-4.85, -0.5, 0);
  const waveSourceRod = new THREE.Mesh(
    new THREE.CylinderGeometry(0.04, 0.04, 0.7, 10),
    new THREE.MeshStandardMaterial({ color: 0xfdba74 })
  );
  const waveSourceOrb = new THREE.Mesh(
    new THREE.SphereGeometry(0.22, 18, 18),
    new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0xc2410c, emissiveIntensity: 0.65 })
  );
  dynamicGroup.add(driverStand, waveSourceRod, waveSourceOrb);

  const waveBeads: THREE.Mesh[] = [];
  const beadGeo = new THREE.SphereGeometry(0.13, 14, 14);
  for (let i = 0; i < 42; i++) {
    const isTracked = i === 14;
    const bead = new THREE.Mesh(
      beadGeo,
      new THREE.MeshStandardMaterial({
        color: isTracked ? 0xfacc15 : 0x38bdf8,
        emissive: isTracked ? 0xca8a04 : 0x0284c7,
        emissiveIntensity: isTracked ? 0.45 : 0.2,
        roughness: 0.25,
      })
    );
    if (isTracked) bead.scale.setScalar(1.38);
    dynamicGroup.add(bead);
    waveBeads.push(bead);
  }
  const waveBeadArrowV = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 0.7, 0x22c55e, 0.18, 0.11);
  const waveBeadArrowA = new THREE.ArrowHelper(new THREE.Vector3(0, -1, 0), new THREE.Vector3(), 0.7, 0xef4444, 0.2, 0.12);
  dynamicGroup.add(waveBeadArrowV, waveBeadArrowA);

  const waveNodeMarkers: THREE.Mesh[] = [];
  for (let i = 0; i < 16; i++) {
    const ring = new THREE.Mesh(
      new THREE.TorusGeometry(0.24, 0.035, 10, 24),
      new THREE.MeshBasicMaterial({ color: 0xef4444 })
    );
    ring.rotation.y = Math.PI / 2;
    ring.visible = false;
    dynamicGroup.add(ring);
    waveNodeMarkers.push(ring);
  }

  let standingRightClamp: THREE.Mesh | null = null;
  let standingFreeRod: THREE.Mesh | null = null;
  let standingFreeRing: THREE.Mesh | null = null;
  if (isStanding) {
    const rightStandMat = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.65, roughness: 0.35 });
    standingRightClamp = new THREE.Mesh(new THREE.BoxGeometry(0.28, 2.6, 0.35), rightStandMat);
    standingRightClamp.position.set(4.65, -0.4, 0);
    standingFreeRod = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 3.0, 12), rightStandMat);
    standingFreeRod.position.set(4.54, 0, 0);
    standingFreeRing = new THREE.Mesh(
      new THREE.TorusGeometry(0.14, 0.045, 10, 24),
      new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0x9a3412, emissiveIntensity: 0.45 })
    );
    standingFreeRing.rotation.x = Math.PI / 2;
    standingFreeRing.position.set(4.54, 0, 0);
    dynamicGroup.add(standingRightClamp, standingFreeRod, standingFreeRing);
  }

  return {
    update(dt: number, p: Physics3DParams) {
      if (p.running !== false) {
        simTime += dt * (p.speed ?? 1);
      }
      const n = waveBeads.length;

      if (p.waveMode === "standing") {
        const L = Math.max(0.4, p.stringLenM ?? 1.2);
        const vS = Math.max(5, p.standSpeed ?? 24);
        const fS = Math.max(5, p.standFreq ?? 30);
        const isTwoFixed = (p.fixedEnds ?? 2) === 2;
        const lam = vS / fS;
        const kWave = (2 * Math.PI) / lam;
        const totalLen = 9.0;

        let kLoops = 1;
        let detune = 0;
        let nodeCount = 2;
        if (isTwoFixed) {
          const kExact = (2 * L) / lam;
          kLoops = Math.max(1, Math.round(kExact));
          detune = Math.abs(kExact - kLoops);
          nodeCount = kLoops + 1;
        } else {
          const nHalfOdd = (4 * L) / lam;
          const kIdx = Math.max(0, Math.round((nHalfOdd - 1) / 2));
          detune = Math.abs(nHalfOdd - (2 * kIdx + 1)) / 2;
          kLoops = kIdx + 0.5;
          nodeCount = kIdx + 1;
        }
        const isResonant3D = detune < 0.08;
        const resFactor = Math.max(0.2, 1 - detune * 3.5);
        const kMode3D = (kLoops * Math.PI) / L;
        const timeCos3D = Math.cos(6.5 * simTime);

        const evalStanding3D = (xReal: number) => {
          const base = Math.sin(kMode3D * xReal) * timeCos3D * 1.15 * resFactor;
          if (isResonant3D) return base;
          const env = isTwoFixed ? Math.sin((Math.PI * xReal) / L) : Math.sin((0.5 * Math.PI * xReal) / L);
          return base + 0.16 * env * Math.sin(kWave * xReal - 6.5 * simTime);
        };

        for (let i = 0; i < n; i++) {
          const u = i / (n - 1);
          const xReal = u * L;
          const xWorld = -4.5 + u * totalLen;
          waveBeads[i].position.set(xWorld, evalStanding3D(xReal), 0);
        }
        if (standingRightClamp) standingRightClamp.visible = isTwoFixed;
        if (standingFreeRod) standingFreeRod.visible = !isTwoFixed;
        if (standingFreeRing) {
          standingFreeRing.visible = !isTwoFixed;
          standingFreeRing.position.set(4.54, evalStanding3D(L), 0);
        }
        const drvY = timeCos3D * 0.16;
        waveSourceOrb.position.set(-4.65, drvY, 0);
        waveSourceRod.position.set(-4.75, drvY * 0.5, 0);

        const tb = waveBeads[14].position;
        const vY = -Math.sin(kMode3D * ((14 / (n - 1)) * L)) * Math.sin(6.5 * simTime) * resFactor;
        const aY = -tb.y;
        waveBeadArrowV.visible = Math.abs(vY) > 0.05;
        waveBeadArrowV.position.set(tb.x + 0.25, tb.y, 0);
        waveBeadArrowV.setDirection(new THREE.Vector3(0, vY >= 0 ? 1 : -1, 0));
        waveBeadArrowV.setLength(Math.max(0.25, Math.abs(vY) * 0.9), 0.18, 0.11);

        waveBeadArrowA.visible = Math.abs(aY) > 0.05;
        waveBeadArrowA.position.set(tb.x - 0.25, tb.y, 0);
        waveBeadArrowA.setDirection(new THREE.Vector3(0, aY >= 0 ? 1 : -1, 0));
        waveBeadArrowA.setLength(Math.max(0.25, Math.abs(aY) * 0.9), 0.2, 0.12);

        const halfLoop3D = L / Math.max(0.5, kLoops);
        waveNodeMarkers.forEach((ring, idx) => {
          const xNode = idx * halfLoop3D;
          if (idx < nodeCount && xNode <= L + 0.02) {
            ring.visible = true;
            ring.position.set(-4.5 + (xNode / L) * totalLen, 0, 0);
          } else {
            ring.visible = false;
          }
        });
      } else {
        const kVis = (2 * Math.PI) / 3.2;
        const wVis = 2 * Math.PI * (p.freq ?? 2.0) * 0.55;
        for (let i = 0; i < n; i++) {
          const u = i / (n - 1);
          const x0 = -4.5 + u * 9.0;
          if (p.waveForm === "longitudinal") {
            const dx = 0.26 * Math.sin(wVis * simTime - kVis * (u * 9.0));
            waveBeads[i].position.set(x0 + dx, 0, 0);
          } else {
            const dy = 0.92 * Math.sin(wVis * simTime - kVis * (u * 9.0));
            waveBeads[i].position.set(x0, dy, 0);
          }
        }
        if (p.waveForm === "longitudinal") {
          const srcDx = 0.26 * Math.sin(wVis * simTime);
          waveSourceOrb.position.set(-4.72 + srcDx, 0, 0);
          waveSourceRod.rotation.z = Math.PI / 2;
          waveSourceRod.position.set(-4.9 + srcDx * 0.5, 0, 0);
        } else {
          const srcDy = 0.92 * Math.sin(wVis * simTime);
          waveSourceOrb.position.set(-4.72, srcDy, 0);
          waveSourceRod.rotation.z = 0;
          waveSourceRod.position.set(-4.78, srcDy * 0.5, 0);
        }
        const tb = waveBeads[14].position;
        const ph = wVis * simTime - kVis * ((14 / (n - 1)) * 9.0);
        const vSign = Math.cos(ph);
        const aSign = -Math.sin(ph);
        if (p.waveForm === "longitudinal") {
          waveBeadArrowV.visible = Math.abs(vSign) > 0.05;
          waveBeadArrowV.position.set(tb.x, 0.35, 0);
          waveBeadArrowV.setDirection(new THREE.Vector3(vSign >= 0 ? 1 : -1, 0, 0));
          waveBeadArrowV.setLength(Math.max(0.25, Math.abs(vSign) * 0.8), 0.18, 0.11);

          waveBeadArrowA.visible = Math.abs(aSign) > 0.05;
          waveBeadArrowA.position.set(tb.x, -0.35, 0);
          waveBeadArrowA.setDirection(new THREE.Vector3(aSign >= 0 ? 1 : -1, 0, 0));
          waveBeadArrowA.setLength(Math.max(0.25, Math.abs(aSign) * 0.8), 0.2, 0.12);
        } else {
          waveBeadArrowV.visible = Math.abs(vSign) > 0.05;
          waveBeadArrowV.position.set(tb.x + 0.25, tb.y, 0);
          waveBeadArrowV.setDirection(new THREE.Vector3(0, vSign >= 0 ? 1 : -1, 0));
          waveBeadArrowV.setLength(Math.max(0.25, Math.abs(vSign) * 0.8), 0.18, 0.11);

          waveBeadArrowA.visible = Math.abs(aSign) > 0.05;
          waveBeadArrowA.position.set(tb.x - 0.25, tb.y, 0);
          waveBeadArrowA.setDirection(new THREE.Vector3(0, aSign >= 0 ? 1 : -1, 0));
          waveBeadArrowA.setLength(Math.max(0.25, Math.abs(aSign) * 0.8), 0.2, 0.12);
        }
      }
    },
  };
}

export function buildWaveScene(dynamicGroup: THREE.Group, cur: Physics3DParams): SceneController {
  if (cur.waveMode === "water") return buildWaterInterferenceScene(dynamicGroup);
  if (cur.waveMode === "young") return buildYoungScene(dynamicGroup, cur);
  return buildStringWaveScene(dynamicGroup, cur.waveMode === "standing");
}
