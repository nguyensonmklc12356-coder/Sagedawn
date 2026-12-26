import * as THREE from "three";

const TEXTURE_KEYS = [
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

export interface DisposeTrackers {
  geometries: Set<THREE.BufferGeometry>;
  materials: Set<THREE.Material>;
  textures: Set<THREE.Texture>;
}

export interface DisposeThreeSceneOptions {
  forceContextLoss?: boolean;
  container?: HTMLElement | null;
}

export interface WebGLContextListenerOptions {
  onLost?: (event: Event) => void;
  onRestored?: (event: Event) => void;
}

function createTrackers(): DisposeTrackers {
  return {
    geometries: new Set<THREE.BufferGeometry>(),
    materials: new Set<THREE.Material>(),
    textures: new Set<THREE.Texture>(),
  };
}

const disposedControls = new WeakSet<object>();
const disposedRenderers = new WeakSet<object>();

function safeReadProp(obj: Record<string, unknown>, key: string): unknown {
  try {
    return obj[key];
  } catch {
    return undefined;
  }
}

function isTextureLike(value: unknown): value is THREE.Texture {
  try {
    if (value instanceof THREE.Texture) {
      return true;
    }
    return (
      typeof value === "object" &&
      value !== null &&
      (value as { isTexture?: unknown }).isTexture === true &&
      typeof (value as { dispose?: unknown }).dispose === "function"
    );
  } catch {
    return false;
  }
}

function isDisposableGeometry(value: unknown): value is THREE.BufferGeometry {
  try {
    return (
      typeof value === "object" &&
      value !== null &&
      typeof (value as { dispose?: unknown }).dispose === "function"
    );
  } catch {
    return false;
  }
}

function isDisposableMaterial(value: unknown): value is THREE.Material {
  try {
    return (
      typeof value === "object" &&
      value !== null &&
      typeof (value as { dispose?: unknown }).dispose === "function"
    );
  } catch {
    return false;
  }
}

function disposeTextureOnce(texture: THREE.Texture, disposedTextures: Set<THREE.Texture>): void {
  if (disposedTextures.has(texture)) return;
  disposedTextures.add(texture);
  texture.dispose();
}

function disposeUniformTextures(
  uniforms: unknown,
  disposedTextures: Set<THREE.Texture>
): void {
  if (!uniforms || typeof uniforms !== "object" || Array.isArray(uniforms)) return;
  const record = uniforms as Record<string, unknown>;
  for (const key of Object.keys(record)) {
    const entry = safeReadProp(record, key);
    if (isTextureLike(entry)) {
      disposeTextureOnce(entry, disposedTextures);
      continue;
    }
    if (!entry || typeof entry !== "object") continue;
    const value = safeReadProp(entry as Record<string, unknown>, "value");
    if (isTextureLike(value)) {
      disposeTextureOnce(value, disposedTextures);
    } else if (Array.isArray(value)) {
      for (const item of value) {
        if (isTextureLike(item)) {
          disposeTextureOnce(item, disposedTextures);
        }
      }
    }
  }
}

/**
 * Disposes all texture properties on a material (known PBR/classic maps, any
 * additional Texture-valued own property, and ShaderMaterial uniforms textures)
 * and then disposes the material itself.
 * Deduplicates resources via Sets so shared materials/textures are never double-disposed.
 */
export function disposeMaterial(
  material: THREE.Material,
  disposedMaterials: Set<THREE.Material> = new Set<THREE.Material>(),
  disposedTextures: Set<THREE.Texture> = new Set<THREE.Texture>()
): void {
  if (!material || disposedMaterials.has(material)) return;
  disposedMaterials.add(material);

  const record = material as unknown as Record<string, unknown>;
  for (const key of TEXTURE_KEYS) {
    const val = safeReadProp(record, key);
    if (isTextureLike(val)) {
      disposeTextureOnce(val, disposedTextures);
    }
  }
  for (const key of Object.keys(record)) {
    const val = safeReadProp(record, key);
    if (isTextureLike(val)) {
      disposeTextureOnce(val, disposedTextures);
    }
  }
  disposeUniformTextures(safeReadProp(record, "uniforms"), disposedTextures);

  if (typeof material.dispose === "function") {
    material.dispose();
  }
}

function disposeMaterialValue(
  value: unknown,
  disposedMaterials: Set<THREE.Material>,
  disposedTextures: Set<THREE.Texture>
): void {
  if (!value) return;
  const visitedArrays = new Set<unknown[]>();
  const stack: unknown[] = [value];

  while (stack.length > 0) {
    const item = stack.pop();
    if (!item) continue;
    if (Array.isArray(item)) {
      if (visitedArrays.has(item)) continue;
      visitedArrays.add(item);
      for (let i = item.length - 1; i >= 0; i -= 1) {
        stack.push(item[i]);
      }
      continue;
    }
    if (isDisposableMaterial(item)) {
      disposeMaterial(item, disposedMaterials, disposedTextures);
    }
  }
}

/**
 * Iteratively traverses an Object3D subtree (safe against cyclic graphs) and disposes
 * each unique BufferGeometry, Material (including arbitrarily nested arrays), and
 * referenced Texture exactly once within the traversal.
 */
export function disposeObject3D(
  root: THREE.Object3D,
  trackers: DisposeTrackers = createTrackers()
): void {
  if (!root || typeof root !== "object") return;

  const visited = new Set<unknown>();
  const stack: unknown[] = [root];

  while (stack.length > 0) {
    const current = stack.pop();
    if (!current || typeof current !== "object" || visited.has(current)) continue;
    visited.add(current);

    const candidate = current as Record<string, unknown>;
    const geometry = safeReadProp(candidate, "geometry");
    if (geometry && isDisposableGeometry(geometry)) {
      if (!trackers.geometries.has(geometry)) {
        trackers.geometries.add(geometry);
        geometry.dispose();
      }
    }

    disposeMaterialValue(
      safeReadProp(candidate, "material"),
      trackers.materials,
      trackers.textures
    );

    const children = safeReadProp(candidate, "children");
    if (Array.isArray(children)) {
      for (let i = children.length - 1; i >= 0; i -= 1) {
        const child = children[i];
        if (child && typeof child === "object" && !visited.has(child)) {
          stack.push(child);
        }
      }
    }
  }
}

/**
 * Disposes every child in the scene using shared deduplication Sets (so resources
 * shared across sibling meshes are only disposed once) and removes them from the scene.
 */
export function clearSceneObjects(
  scene: THREE.Scene,
  trackers: DisposeTrackers = createTrackers()
): void {
  if (!scene) return;
  const rawChildren = safeReadProp(scene as unknown as Record<string, unknown>, "children");
  const children = Array.isArray(rawChildren) ? [...rawChildren] : [];
  for (const child of children) {
    disposeObject3D(child as THREE.Object3D, trackers);
    scene.remove(child as THREE.Object3D);
  }
}

/**
 * Releases all scene objects, texture-valued scene background/environment, OrbitControls,
 * WebGLRenderer (with optional forceContextLoss), and detaches the canvas element safely.
 * Renderer and controls disposal is guarded by WeakSets for idempotency.
 * Callers remain responsible for cancelling their own requestAnimationFrame loop.
 */
export function disposeThreeScene(
  scene: THREE.Scene | null | undefined,
  renderer: THREE.WebGLRenderer | null | undefined,
  controls?: { dispose: () => void } | null,
  options?: DisposeThreeSceneOptions
): void {
  const trackers = createTrackers();

  if (scene) {
    clearSceneObjects(scene, trackers);
    const sceneRec = scene as unknown as Record<string, unknown>;
    const bg = safeReadProp(sceneRec, "background");
    if (isTextureLike(bg)) {
      disposeTextureOnce(bg, trackers.textures);
      scene.background = null;
    }
    const env = safeReadProp(sceneRec, "environment");
    if (isTextureLike(env)) {
      disposeTextureOnce(env, trackers.textures);
      scene.environment = null;
    }
  }

  if (
    controls &&
    typeof controls === "object" &&
    typeof controls.dispose === "function" &&
    !disposedControls.has(controls)
  ) {
    disposedControls.add(controls);
    controls.dispose();
  }

  if (renderer && typeof renderer === "object" && !disposedRenderers.has(renderer)) {
    disposedRenderers.add(renderer);
    renderer.dispose();
    if (options?.forceContextLoss) {
      try {
        renderer.forceContextLoss?.();
      } catch {
        // Context may already be lost or unsupported in mock/headless environments.
      }
    }

    const dom = safeReadProp(
      renderer as unknown as Record<string, unknown>,
      "domElement"
    ) as HTMLElement | undefined;
    if (dom) {
      if (options?.container) {
        if (dom.parentNode === options.container) {
          options.container.removeChild(dom);
        }
      } else if (dom.parentNode) {
        dom.parentNode.removeChild(dom);
      }
    }
  }
}

/**
 * Attaches webglcontextlost (calling preventDefault() to allow recovery) and
 * webglcontextrestored listeners to a canvas. Returns a cleanup detach function.
 */
export function attachWebGLContextListeners(
  canvas: Pick<HTMLCanvasElement, "addEventListener" | "removeEventListener"> | null | undefined,
  handlers: WebGLContextListenerOptions
): () => void {
  if (!canvas) return () => {};

  const handleLost = (event: Event) => {
    if (typeof event.preventDefault === "function") {
      event.preventDefault();
    }
    handlers.onLost?.(event);
  };

  const handleRestored = (event: Event) => {
    handlers.onRestored?.(event);
  };

  canvas.addEventListener("webglcontextlost", handleLost, false);
  canvas.addEventListener("webglcontextrestored", handleRestored, false);

  return () => {
    canvas.removeEventListener("webglcontextlost", handleLost, false);
    canvas.removeEventListener("webglcontextrestored", handleRestored, false);
  };
}
