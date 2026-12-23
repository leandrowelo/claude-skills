// Shows a GLB made by scripts/logo_to_glb.py with the same studio light as the Cycles still.
// const view = await mountMetal(canvas, "/models/logo.glb", { draco: "/draco/" });  // null without WebGL
// view.object is the THREE.Group to animate; view.dispose() on unmount.
import * as THREE from "three";
import { DRACOLoader } from "three/examples/jsm/loaders/DRACOLoader.js";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";

// width, height, colour, power, position: keep it equal to STUDIO in logo_to_glb.py
const STUDIO = [
  [9, 8, "#fff0d8", 3.4, [10, 8, 7]],
  [14, 10, "#ffe9cc", 1.1, [3, 3, 13]],
  [20, 6, "#ffeed6", 1.2, [1, 12, 2]],
  [7, 1, "#fff7ea", 10, [4, 6, -7]],
  [12, 12, "#ffdcae", 1.5, [-11, -3, -8]],
  [5, 12, "#ffe2b8", 2.2, [-11, 1, 1]],
  [14, 8, "#d9a86c", 0.9, [2, -12, -4]],
];

/** A soft rectangle: hard-edged boxes look like stickers in a mirror bevel. */
function featherTexture(n = 128) {
  const data = new Uint8Array(n * n * 4).fill(255);
  const edge = (t) => 1 - THREE.MathUtils.smoothstep(Math.abs(t / (n - 1) - 0.5) * 2, 0.55, 1);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) data[(y * n + x) * 4 + 3] = 255 * edge(x) * edge(y);
  const texture = new THREE.DataTexture(data, n, n);
  texture.magFilter = texture.minFilter = THREE.LinearFilter;
  texture.needsUpdate = true;
  return texture;
}

function studioEnvironment(renderer) {
  const scene = new THREE.Scene();
  const trash = [];
  const add = (geometry, material) => {
    trash.push(geometry, material);
    const mesh = new THREE.Mesh(geometry, material);
    scene.add(mesh);
    return mesh;
  };
  add(new THREE.BoxGeometry(40, 40, 40), new THREE.MeshBasicMaterial({ color: 0x020203, side: THREE.BackSide }));
  const map = featherTexture();
  for (const [w, h, colour, power, position] of STUDIO) {
    const color = new THREE.Color(colour).multiplyScalar(power);
    const box = add(
      new THREE.PlaneGeometry(w, h),
      new THREE.MeshBasicMaterial({ map, color, transparent: true, side: THREE.DoubleSide }),
    );
    box.position.set(...position);
    box.lookAt(0, 0, 0);
  }
  const pmrem = new THREE.PMREMGenerator(renderer);
  const target = pmrem.fromScene(scene, 0.015);
  pmrem.dispose();
  map.dispose();
  trash.forEach((item) => item.dispose());
  return target;
}

export async function mountMetal(canvas, url, { draco = "/draco/", pose = [-17, 20, 3], onFrame } = {}) {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
  } catch {
    return null; // keep the Cycles still on the page
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.AgXToneMapping;
  renderer.toneMappingExposure = 1.1;

  const decoder = new DRACOLoader().setDecoderPath(draco);
  const { scene: model } = await new GLTFLoader().setDRACOLoader(decoder).loadAsync(url);
  decoder.dispose();

  const scene = new THREE.Scene();
  const environment = studioEnvironment(renderer);
  scene.environment = environment.texture;
  const object = new THREE.Group().add(model);
  object.rotation.set(...pose.map(THREE.MathUtils.degToRad));
  scene.add(object);

  // A long lens far away: the object is 2 units wide in a 2.6 unit frame, as in the still.
  const camera = new THREE.PerspectiveCamera(THREE.MathUtils.radToDeg(2 * Math.atan(1.3 / 14)), 1, 0.1, 50);
  camera.position.z = 14;

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const draw = (time = 0) => {
    if (!reduced.matches) onFrame?.(object, time / 1000);
    renderer.render(scene, camera);
  };
  const resize = new ResizeObserver(() => {
    const { clientWidth: w, clientHeight: h } = canvas;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    draw();
  });
  resize.observe(canvas);
  // Nothing runs while the canvas is off screen.
  const seen = new IntersectionObserver(([entry]) => renderer.setAnimationLoop(entry.isIntersecting && onFrame ? draw : null));
  seen.observe(canvas);

  return {
    object,
    draw,
    dispose() {
      resize.disconnect();
      seen.disconnect();
      renderer.setAnimationLoop(null);
      model.traverse((node) => {
        node.geometry?.dispose();
        [node.material].flat().forEach((material) => material?.dispose());
      });
      environment.dispose();
      renderer.dispose();
    },
  };
}
