import * as THREE from "three";
import {
  _aTotalVec,
  _dirVec,
  _normUnit,
  _tangUnit,
  createHelixGeometry,
  updateHelixBuffer,
  updateLineEndpoints,
} from "./materials";
import type { Physics3DParams, SceneController } from "./types";

export function buildSpringScene(dynamicGroup: THREE.Group, cur: Physics3DParams): SceneController {
  let simTime = 0;
  let prevDampingKey = `${cur.damping}-${cur.resSubMode}-${cur.dampingGamma}`;

  let springLine1: THREE.Line | null = null;
  let pendulumCord: THREE.Line | null = null;
  let block1: THREE.Mesh | null = null;
  let trackMat3D: THREE.MeshStandardMaterial | null = null;

  const matMetal = new THREE.MeshStandardMaterial({ color: 0x475569, roughness: 0.35, metalness: 0.65 });
  const matRail = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.6 });
  const matBlock1 = new THREE.MeshStandardMaterial({ color: cur.springMode === "pendulum" ? 0x3b82f6 : 0xffc436, roughness: 0.38, metalness: 0.12 });
  const lineMat1 = new THREE.LineBasicMaterial({ color: 0xbbc6ff });

  if (cur.springMode === "pendulum") {
    // Simple Pendulum 3D stand + pivot + cord + bob
    const post = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.14, 5.4, 16), matMetal);
    post.position.set(-1.9, 0.6, 0);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(2.3, 0.14, 0.2), matMetal);
    arm.position.set(-0.85, 3.25, 0);
    const base = new THREE.Mesh(new THREE.BoxGeometry(2.8, 0.18, 1.8), matRail);
    base.position.set(-0.9, -2.0, 0);
    const pivot = new THREE.Mesh(
      new THREE.SphereGeometry(0.14, 16, 16),
      new THREE.MeshStandardMaterial({ color: 0xf97316 })
    );
    pivot.position.set(0, 3.18, 0);

    // Dashed vertical equilibrium reference
    const eqPts = [new THREE.Vector3(0, 3.18, 0), new THREE.Vector3(0, -1.8, 0)];
    const eqLine = new THREE.Line(
      new THREE.BufferGeometry().setFromPoints(eqPts),
      new THREE.LineBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.55 })
    );

    pendulumCord = new THREE.Line(
      new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 3.18, 0), new THREE.Vector3(0, -0.5, 0)]),
      new THREE.LineBasicMaterial({ color: 0xf8fafc })
    );
    block1 = new THREE.Mesh(new THREE.SphereGeometry(0.38, 24, 24), matBlock1);
    dynamicGroup.add(post, arm, base, pivot, eqLine, pendulumCord, block1);
  } else if (cur.springMode === "vertical") {
    const post = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.14, 5.4, 16), matMetal);
    post.position.set(-1.6, 0.6, 0);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.16, 0.2), matMetal);
    arm.position.set(-0.6, 3.25, 0);
    const base = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.18, 1.8), matRail);
    base.position.set(-0.6, -2.0, 0);
    const eqRing = new THREE.Mesh(
      new THREE.TorusGeometry(0.75, 0.025, 10, 40),
      new THREE.MeshBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.6 })
    );
    eqRing.rotation.x = Math.PI / 2;
    dynamicGroup.add(post, arm, base, eqRing);

    springLine1 = new THREE.Line(createHelixGeometry(140), lineMat1);
    block1 = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.46, 0.72, 24), matBlock1);
    dynamicGroup.add(springLine1, block1);
  } else {
    // Horizontal spring (single isolated apparatus)
    trackMat3D = new THREE.MeshStandardMaterial({
      color: cur.damping ? 0x78350f : 0x1e293b,
      roughness: cur.damping ? 0.95 : 0.6,
    });
    const track = new THREE.Mesh(new THREE.BoxGeometry(8.6, 0.22, 2.2), trackMat3D);
    track.position.set(0.2, -0.55, 0);
    const springWall = new THREE.Mesh(new THREE.BoxGeometry(0.28, 2.2, 2.2), matMetal);
    springWall.position.set(-4.0, 0.45, 0);
    const eqBar = new THREE.Mesh(
      new THREE.BoxGeometry(0.05, 0.07, 2.25),
      new THREE.MeshBasicMaterial({ color: 0x10b981 })
    );
    eqBar.position.set(0.2, -0.42, 0);
    dynamicGroup.add(track, springWall, eqBar);

    springLine1 = new THREE.Line(createHelixGeometry(140), lineMat1);
    block1 = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.76, 0.76), matBlock1);
    block1.position.set(0.2, -0.06, 0);
    dynamicGroup.add(springLine1, block1);
  }

  // Separate velocity (green), acceleration (red), and restoring/tension force (amber)
  const arrowV = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 1, 0x22c55e, 0.22, 0.14);
  const arrowA = new THREE.ArrowHelper(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(), 1, 0xef4444, 0.24, 0.15);
  const arrowF = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 1, 0x7585ff, 0.2, 0.12);
  const arrowFriction = new THREE.ArrowHelper(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(), 1, 0xd97706, 0.22, 0.14);
  arrowFriction.visible = false;
  dynamicGroup.add(arrowV, arrowA, arrowF, arrowFriction);

  return {
    update(dt: number, p: Physics3DParams) {
      const spd = p.speed ?? 1;
      const showVec = p.showVectors !== false;
      if (p.running !== false) {
        simTime += dt * spd;
      }
      if (!block1) return;

      const curDampKey = `${p.damping}-${p.resSubMode}-${p.dampingGamma}`;
      if (curDampKey !== prevDampingKey) {
        prevDampingKey = curDampKey;
        simTime = 0;
      }
      if (p.springClock) simTime = p.springClock.current;
      const gamma3D = p.dampingGamma ?? 0.38;
      const isForced3D = p.springMode === "resonance" && p.resSubMode === "forced";
      if (trackMat3D) {
        trackMat3D.color.setHex(p.damping ? 0x78350f : 0x1e293b);
        trackMat3D.roughness = p.damping ? 0.95 : 0.6;
      }

      if (p.springMode === "pendulum" && pendulumCord) {
        const gVal = p.gravityG ?? 9.81;
        const lenM = p.pendulumLen ?? 1.2;
        const wP = p.omega0 ?? Math.sqrt(gVal / Math.max(0.15, lenM));
        const alpha0 = ((p.pendulumAngleDeg ?? 12) * Math.PI) / 180;
        const phi0 = ((p.phi0Deg ?? 0) * Math.PI) / 180;
        const dampF = p.damping ? Math.exp(-gamma3D * simTime) : 1;
        const alpha = alpha0 * dampF * Math.cos(wP * simTime + phi0);
        const omegaAng = -wP * alpha0 * dampF * Math.sin(wP * simTime + phi0);
        const visL = Math.min(4.2, Math.max(2.2, lenM * 2.3));
        const bx = visL * Math.sin(alpha);
        const by = 3.18 - visL * Math.cos(alpha);
        block1.position.set(bx, by, 0);

        updateLineEndpoints(pendulumCord, 0, 3.18, 0, bx, by, 0);

        _tangUnit.set(Math.cos(alpha), Math.sin(alpha), 0);
        _normUnit.set(-Math.sin(alpha), Math.cos(alpha), 0); // toward pivot
        const aTang = -gVal * Math.sin(alpha);
        const vTang = visL * omegaAng;
        const aNorm = (vTang * vTang) / visL;

        arrowV.visible = showVec && Math.abs(vTang) > 0.03;
        arrowV.position.set(bx, by, 0);
        _dirVec.copy(_tangUnit).multiplyScalar(vTang >= 0 ? 1 : -1);
        arrowV.setDirection(_dirVec);
        arrowV.setLength(Math.max(0.25, Math.min(1.6, Math.abs(vTang) * 0.9)), 0.22, 0.14);

        _aTotalVec
          .set(0, 0, 0)
          .addScaledVector(_tangUnit, aTang * 0.45)
          .addScaledVector(_normUnit, aNorm * 0.25);
        const aLen = _aTotalVec.length();
        arrowA.visible = showVec && aLen > 0.05;
        arrowA.position.set(bx, by, 0);
        if (aLen > 0.01) {
          arrowA.setDirection(_aTotalVec.normalize());
          arrowA.setLength(Math.max(0.3, Math.min(1.7, aLen)), 0.24, 0.15);
        }

        arrowF.visible = showVec;
        arrowF.position.set(bx, by, 0);
        arrowF.setDirection(_normUnit); // Tension T along string toward pivot
        arrowF.setLength(1.15, 0.2, 0.12);

        arrowFriction.visible = Boolean(p.damping) && showVec && Math.abs(vTang) > 0.04;
        arrowFriction.position.set(bx, by, 0);
        _dirVec.copy(_tangUnit).multiplyScalar(vTang >= 0 ? -1 : 1);
        arrowFriction.setDirection(_dirVec);
        arrowFriction.setLength(Math.max(0.35, Math.min(1.1, gamma3D * 1.4)), 0.2, 0.12);
      } else if (springLine1) {
        const w = p.omega0 ?? Math.sqrt((p.k ?? 50) / Math.max(0.05, p.m ?? 0.4));
        const A = isForced3D ? (p.resonanceAmp ?? 0.1) : (p.amplitude ?? 0.1);
        const phi0 = ((p.phi0Deg ?? 0) * Math.PI) / 180;
        const dampFactor = p.damping && !isForced3D ? Math.exp(-gamma3D * simTime) : 1;
        const wEff = isForced3D ? 2 * Math.PI * (p.driveFreq ?? 1.5) : w;
        const xMeters = A * dampFactor * Math.cos(wEff * simTime + phi0);
        const vMeters = -wEff * A * dampFactor * Math.sin(wEff * simTime + phi0);
        const aMeters = -wEff * wEff * xMeters;
        const visScale = Math.min(14, 3.1 / Math.max(.001, A));
        const disp = xMeters * visScale;

        if (p.springMode === "vertical") {
          const eqY = Math.max(-.45, .35 - (p.deltaL0 ?? 0.08) * 4);
          const massY = eqY - xMeters * Math.min(visScale, (1.45 + eqY) / Math.max(.001, A));
          block1.position.set(0, massY, 0);
          updateHelixBuffer(springLine1.geometry, 0, 3.15, 0, 0, massY + 0.36, 0, 12, 0.34);

          arrowV.visible = showVec && Math.abs(vMeters) > 0.02;
          arrowV.position.set(0.65, massY, 0);
          _dirVec.set(0, vMeters >= 0 ? -1 : 1, 0);
          arrowV.setDirection(_dirVec);
          arrowV.setLength(Math.max(0.25, Math.min(1.6, Math.abs(vMeters) * 1.1)), 0.22, 0.14);

          arrowA.visible = showVec && Math.abs(aMeters) > 0.05;
          arrowA.position.set(-0.65, massY, 0);
          _dirVec.set(0, aMeters >= 0 ? -1 : 1, 0);
          arrowA.setDirection(_dirVec);
          arrowA.setLength(Math.max(0.28, Math.min(1.7, Math.abs(aMeters) * 0.11)), 0.24, 0.15);

          const extension = (p.deltaL0 ?? .08) + xMeters;
          arrowF.visible = showVec && Math.abs(extension) > .001;
          arrowF.position.set(-1.14, massY, 0);
          _dirVec.set(0, extension >= 0 ? 1 : -1, 0);
          arrowF.setDirection(_dirVec);
          arrowF.setLength(Math.min(1.4, Math.abs(extension) * 7), .2, .12);

          arrowFriction.visible = Boolean(p.damping) && showVec && Math.abs(vMeters) > 0.02;
          arrowFriction.position.set(0, massY, 0.52);
          _dirVec.set(0, vMeters >= 0 ? 1 : -1, 0);
          arrowFriction.setDirection(_dirVec);
          arrowFriction.setLength(Math.max(0.4, Math.min(1.15, gamma3D * 1.4)), 0.22, 0.14);
        } else {
          const xWorld = 0.2 + disp;
          block1.position.set(xWorld, -0.06, 0);
          updateHelixBuffer(springLine1.geometry, -3.86, -0.06, 0, xWorld - 0.41, -0.06, 0, 12, 0.3);

          arrowV.visible = showVec && Math.abs(vMeters) > 0.02;
          arrowV.position.set(xWorld, 0.56, 0);
          _dirVec.set(vMeters >= 0 ? 1 : -1, 0, 0);
          arrowV.setDirection(_dirVec);
          arrowV.setLength(Math.max(0.25, Math.min(1.7, Math.abs(vMeters) * 1.1)), 0.22, 0.14);

          arrowA.visible = showVec && Math.abs(aMeters) > 0.05;
          arrowA.position.set(xWorld, 0.94, 0);
          _dirVec.set(aMeters >= 0 ? 1 : -1, 0, 0);
          arrowA.setDirection(_dirVec);
          arrowA.setLength(Math.max(0.28, Math.min(1.7, Math.abs(aMeters) * 0.11)), 0.24, 0.15);

          arrowF.visible = showVec && Math.abs(xMeters) > .001;
          arrowF.position.set(xWorld, 1.32, 0);
          _dirVec.set(xMeters > 0 ? -1 : 1, 0, 0);
          arrowF.setDirection(_dirVec);
          arrowF.setLength(Math.min(1.45, Math.abs(disp)), .2, .12);

          arrowFriction.visible = Boolean(p.damping) && showVec && Math.abs(vMeters) > 0.02;
          arrowFriction.position.set(xWorld, -0.4, 0.25);
          _dirVec.set(vMeters >= 0 ? -1 : 1, 0, 0);
          arrowFriction.setDirection(_dirVec);
          arrowFriction.setLength(Math.max(0.45, Math.min(1.25, gamma3D * 1.5)), 0.22, 0.14);
        }
      }
    },
  };
}
