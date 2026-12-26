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

function isTextureLike(value: unknown): value is THREE.Texture {
  if (value instanceof THREE.Texture) {
    return true;
  }
  return (
    typeof value === "object" &&
    value !== null &&
    (value as { isTexture?: unknown }).isTexture === true &&
    typeof (value as { dispose?: unknown }).dispose === "function"
  );
}

function isDisposableGeometry(value: unknown): value is THREE.BufferGeometry {
  return (
    typeof value === "object" &&
    value !== null &&
    typeof (value as { dispose?: unknown }).dispose === "function"
  );
}

function isDisposableMaterial(value: unknown): value is THREE.Material {
  return (
    typeof value === "object" &&
    value !== null &&
    typeof (value as { dispose?: unknown }).dispose === "function"
  );
}

function disposeTextureOnce(texture: THREE.Texture, disposedTextures: Set<THREE.Texture>): void {
  if (disposedTextures.has(texture)) return;
  disposedTextures.add(texture);
  texture.dispose();
}

/**
 * Disposes all texture properties on a material (known PBR/classic maps plus any
 * additional Texture-valued own property) and then disposes the material itself.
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
    const val = record[key];
    if (isTextureLike(val)) {
      disposeTextureOnce(val, disposedTextures);
    }
  }
  for (const key of Object.keys(record)) {
    const val = record[key];
    if (isTextureLike(val)) {
      disposeTextureOnce(val, disposedTextures);
    }
  }

  if (typeof material.dispose === "function") {
    material.dispose();
  }
}

/**
 * Traverses an Object3D subtree (Mesh, Line, LineSegments, LineLoop, Points, Sprite,
 * Group, Helpers, etc.) and disposes each unique BufferGeometry, Material (single or
 * array), and referenced Texture exactly once within the traversal.
 */
export function disposeObject3D(
  root: THREE.Object3D,
  trackers: DisposeTrackers = createTrackers()
): void {
  if (!root || typeof root.traverse !== "function") return;

  root.traverse((obj) => {
    const candidate = obj as unknown as {
      geometry?: unknown;
      material?: unknown;
    };

    if (candidate.geometry && isDisposableGeometry(candidate.geometry)) {
      if (!trackers.geometries.has(candidate.geometry)) {
        trackers.geometries.add(candidate.geometry);
        candidate.geometry.dispose();
      }
    }

    const mat = candidate.material;
    if (Array.isArray(mat)) {
      for (const item of mat) {
        if (isDisposableMaterial(item)) {
          disposeMaterial(item, trackers.materials, trackers.textures);
        }
      }
    } else if (mat && isDisposableMaterial(mat)) {
      disposeMaterial(mat, trackers.materials, trackers.textures);
    }
  });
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
  const children = Array.isArray(scene.children) ? [...scene.children] : [];
  for (const child of children) {
    disposeObject3D(child, trackers);
    scene.remove(child);
  }
}

/**
 * Releases all scene objects, texture-valued scene background/environment, OrbitControls,
 * WebGLRenderer (with optional forceContextLoss), and detaches the canvas element safely.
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
    if (isTextureLike(scene.background)) {
      disposeTextureOnce(scene.background, trackers.textures);
      scene.background = null;
    }
    if (isTextureLike(scene.environment)) {
      disposeTextureOnce(scene.environment, trackers.textures);
      scene.environment = null;
    }
  }

  controls?.dispose();

  if (renderer) {
    renderer.dispose();
    if (options?.forceContextLoss) {
      try {
        renderer.forceContextLoss?.();
      } catch {
        // Context may already be lost or unsupported in mock/headless environments.
      }
    }

    const dom = renderer.domElement;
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
