import * as THREE from "three";
import { describe, expect, it, vi } from "vitest";
import {
  attachWebGLContextListeners,
  clearSceneObjects,
  disposeMaterial,
  disposeThreeScene,
} from "./threeCleanup";

const NAMED_TEXTURE_SLOTS = [
  "map",
  "normalMap",
  "roughnessMap",
  "metalnessMap",
  "emissiveMap",
  "alphaMap",
  "aoMap",
  "bumpMap",
  "envMap",
  "lightMap",
  "displacementMap",
  "specularMap",
  "gradientMap",
] as const;

describe("threeCleanup utilities", () => {
  it("disposes all 13 named texture slots plus extra THREE.Texture properties once", () => {
    const mat = new THREE.MeshStandardMaterial();
    const matRecord = mat as unknown as Record<string, unknown>;
    const spies: Array<ReturnType<typeof vi.spyOn>> = [];

    for (const slot of NAMED_TEXTURE_SLOTS) {
      const tex = new THREE.Texture();
      spies.push(vi.spyOn(tex, "dispose"));
      matRecord[slot] = tex;
    }

    const extraTex = new THREE.Texture();
    const extraSpy = vi.spyOn(extraTex, "dispose");
    matRecord.customMaskMap = extraTex;

    // Duplicate reference across two slots must only dispose once
    matRecord.secondAliasMap = matRecord.map;

    const matSpy = vi.spyOn(mat, "dispose");

    disposeMaterial(mat);

    for (const spy of spies) {
      expect(spy).toHaveBeenCalledTimes(1);
    }
    expect(extraSpy).toHaveBeenCalledTimes(1);
    expect(matSpy).toHaveBeenCalledTimes(1);
  });

  it("deduplicates shared geometries, material arrays, and textures across siblings while preserving Color background", () => {
    const scene = new THREE.Scene();
    const bgColor = new THREE.Color(0x112233);
    scene.background = bgColor;

    const sharedGeo = new THREE.BoxGeometry(1, 1, 1);
    const sharedTex = new THREE.Texture();
    const sharedMat = new THREE.MeshBasicMaterial({ map: sharedTex });
    const uniqueMat = new THREE.MeshBasicMaterial();

    const geoSpy = vi.spyOn(sharedGeo, "dispose");
    const texSpy = vi.spyOn(sharedTex, "dispose");
    const sharedMatSpy = vi.spyOn(sharedMat, "dispose");
    const uniqueMatSpy = vi.spyOn(uniqueMat, "dispose");

    const meshA = new THREE.Mesh(sharedGeo, [sharedMat, uniqueMat]);
    const meshB = new THREE.Mesh(sharedGeo, sharedMat);
    const group = new THREE.Group();
    group.add(meshB);
    scene.add(meshA);
    scene.add(group);

    clearSceneObjects(scene);

    expect(scene.children).toHaveLength(0);
    expect(scene.background).toBe(bgColor);
    expect(geoSpy).toHaveBeenCalledTimes(1);
    expect(texSpy).toHaveBeenCalledTimes(1);
    expect(sharedMatSpy).toHaveBeenCalledTimes(1);
    expect(uniqueMatSpy).toHaveBeenCalledTimes(1);
  });

  it("disposes scene, texture background/environment, controls, renderer, forceContextLoss, and canvas in order", () => {
    const order: string[] = [];
    const scene = new THREE.Scene();
    const geo = new THREE.BoxGeometry(1, 1, 1);
    const bgTex = new THREE.Texture();
    const envTex = new THREE.Texture();
    scene.background = bgTex;
    scene.environment = envTex;

    vi.spyOn(geo, "dispose").mockImplementation(() => {
      order.push("geometry");
    });
    vi.spyOn(bgTex, "dispose").mockImplementation(() => {
      order.push("bgTexture");
    });
    vi.spyOn(envTex, "dispose").mockImplementation(() => {
      order.push("envTexture");
    });

    scene.add(new THREE.Mesh(geo, new THREE.MeshBasicMaterial()));

    const controls = {
      dispose: vi.fn(() => {
        order.push("controls");
      }),
    };

    const container = document.createElement("div");
    const canvas = document.createElement("canvas");
    container.appendChild(canvas);

    const renderer = {
      domElement: canvas,
      dispose: vi.fn(() => {
        order.push("renderer.dispose");
      }),
      forceContextLoss: vi.fn(() => {
        order.push("renderer.forceContextLoss");
      }),
    } as unknown as THREE.WebGLRenderer;

    disposeThreeScene(scene, renderer, controls, {
      forceContextLoss: true,
      container,
    });

    expect(order).toEqual([
      "geometry",
      "bgTexture",
      "envTexture",
      "controls",
      "renderer.dispose",
      "renderer.forceContextLoss",
    ]);
    expect(scene.background).toBeNull();
    expect(scene.environment).toBeNull();
    expect(container.contains(canvas)).toBe(false);
  });

  it("attaches webglcontextlost/restored listeners, calls preventDefault, and detaches cleanly", () => {
    const canvas = document.createElement("canvas");
    const onLost = vi.fn();
    const onRestored = vi.fn();

    const detach = attachWebGLContextListeners(canvas, { onLost, onRestored });

    const lostEvent = new Event("webglcontextlost", { cancelable: true });
    canvas.dispatchEvent(lostEvent);
    expect(lostEvent.defaultPrevented).toBe(true);
    expect(onLost).toHaveBeenCalledTimes(1);

    const restoredEvent = new Event("webglcontextrestored");
    canvas.dispatchEvent(restoredEvent);
    expect(onRestored).toHaveBeenCalledTimes(1);

    detach();
    canvas.dispatchEvent(new Event("webglcontextlost", { cancelable: true }));
    canvas.dispatchEvent(new Event("webglcontextrestored"));
    expect(onLost).toHaveBeenCalledTimes(1);
    expect(onRestored).toHaveBeenCalledTimes(1);
  });

  it("guards renderer and controls disposal with WeakSets on repeated disposeThreeScene calls", () => {
    const controls = { dispose: vi.fn() };
    const renderer = {
      domElement: document.createElement("canvas"),
      dispose: vi.fn(),
      forceContextLoss: vi.fn(),
    } as unknown as THREE.WebGLRenderer;

    disposeThreeScene(new THREE.Scene(), renderer, controls, { forceContextLoss: true });
    disposeThreeScene(new THREE.Scene(), renderer, controls, { forceContextLoss: true });

    expect(controls.dispose).toHaveBeenCalledTimes(1);
    expect(renderer.dispose).toHaveBeenCalledTimes(1);
    expect(renderer.forceContextLoss).toHaveBeenCalledTimes(1);
  });

  it("disposes textures nested inside ShaderMaterial.uniforms (single and array)", () => {
    const singleTex = new THREE.Texture();
    const arrayTexA = new THREE.Texture();
    const arrayTexB = new THREE.Texture();
    const singleSpy = vi.spyOn(singleTex, "dispose");
    const arrASpy = vi.spyOn(arrayTexA, "dispose");
    const arrBSpy = vi.spyOn(arrayTexB, "dispose");

    const mat = new THREE.ShaderMaterial({
      uniforms: {
        uMap: { value: singleTex },
        uSharedAlias: { value: singleTex },
        uMaps: { value: [arrayTexA, arrayTexB] },
        uFloat: { value: 1.5 },
      },
    });
    const matSpy = vi.spyOn(mat, "dispose");

    disposeMaterial(mat);

    expect(singleSpy).toHaveBeenCalledTimes(1);
    expect(arrASpy).toHaveBeenCalledTimes(1);
    expect(arrBSpy).toHaveBeenCalledTimes(1);
    expect(matSpy).toHaveBeenCalledTimes(1);
  });

  it("handles cyclic Object3D graphs, nested material arrays, and throwing getters safely", () => {
    const nestedMat = new THREE.MeshBasicMaterial();
    const nestedMatSpy = vi.spyOn(nestedMat, "dispose");
    const geo = new THREE.BoxGeometry(1, 1, 1);
    const geoSpy = vi.spyOn(geo, "dispose");

    const cyclicMat = new THREE.MeshBasicMaterial();
    Object.defineProperty(cyclicMat, "badProp", {
      enumerable: true,
      get() {
        throw new Error("getter exploded");
      },
    });
    const cyclicMatSpy = vi.spyOn(cyclicMat, "dispose");

    const meshA = new THREE.Mesh(geo, [[nestedMat]] as unknown as THREE.Material[]);
    const meshB = new THREE.Mesh(geo, cyclicMat);
    const scene = new THREE.Scene();
    scene.add(meshA);
    scene.add(meshB);
    // Introduce intentional cycle in children array
    meshA.children.push(meshB);
    meshB.children.push(meshA);

    expect(() => clearSceneObjects(scene)).not.toThrow();
    expect(geoSpy).toHaveBeenCalledTimes(1);
    expect(nestedMatSpy).toHaveBeenCalledTimes(1);
    expect(cyclicMatSpy).toHaveBeenCalledTimes(1);
    expect(scene.children).toHaveLength(0);
  });
});
