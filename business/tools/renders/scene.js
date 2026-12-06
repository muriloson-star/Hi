import * as THREE from 'three';
import { RoomEnvironment } from './node_modules/three/examples/jsm/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from './node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';

const P = new URLSearchParams(location.search);
const W = +P.get('w') || 1600, H = +P.get('h') || 1600;
const SHOT = P.get('shot') || 'head', FIN = P.get('finish') || 'gunmetal', BG = P.get('bg') || 'ivory';

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = BG === 'onyx' ? 0.9 : 1.05;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.VSMShadowMap;
document.getElementById('stage').appendChild(renderer.domElement);

const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = BG === 'onyx' ? 0.55 : 1.25;

const cam = new THREE.PerspectiveCamera(24, W / H, 0.1, 100);

// ---------- materials
const finishes = {
  gunmetal: new THREE.MeshPhysicalMaterial({ color: 0x5b5e62, metalness: 1, roughness: 0.26, clearcoat: 1, clearcoatRoughness: 0.12 }),
  chalk: new THREE.MeshPhysicalMaterial({ color: 0xe9e5dd, metalness: 0, roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.35, sheen: 0.2 }),
};
const body = finishes[FIN];
const plate = new THREE.MeshPhysicalMaterial({ color: FIN === 'chalk' ? 0xd9d4ca : 0x16171a, metalness: FIN === 'chalk' ? 0 : 0.6, roughness: 0.55 });
const nozzle = new THREE.MeshPhysicalMaterial({ color: 0x0f1011, roughness: 0.6, metalness: 0 });
const glass = new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: 0, roughness: 0.04, transmission: 1, thickness: 0.06, ior: 1.46, transparent: true, opacity: 1, envMapIntensity: 1.2 });
const bands = [0xe3dccd, 0xa7b7b8, 0x9a6447, 0x6a786b].map((c, i) => new THREE.MeshPhysicalMaterial({ color: c, roughness: i === 2 ? 0.55 : 0.85, metalness: i === 2 ? 0.35 : 0 }));
const capMat = new THREE.MeshPhysicalMaterial({ color: 0xdedbd3, roughness: 0.5 });

// ---------- builders
function lathe(points, mat, seg = 128) { const g = new THREE.LatheGeometry(points.map(p => new THREE.Vector2(p[0], p[1])), seg); const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m; }

function cartridge() {
  const g = new THREE.Group();
  const r = 0.118, seg = [0, 0.34, 0.68, 1.02, 1.36];
  for (let i = 0; i < 4; i++) {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, seg[i + 1] - seg[i] - 0.004, 96), bands[i]);
    c.position.y = (seg[i] + seg[i + 1]) / 2; c.castShadow = c.receiveShadow = true; g.add(c);
  }
  const shell = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.012, r + 0.012, 1.36, 96, 1, true), glass); shell.position.y = 0.68; g.add(shell);
  for (const y of [-0.04, 1.4]) { const cap = lathe([[0, 0], [r + 0.022, 0], [r + 0.028, 0.012], [r + 0.028, 0.068], [r + 0.02, 0.08], [0.05, 0.08], [0.045, 0.1], [0, 0.1]], capMat); cap.position.y = y === -0.04 ? -0.08 : 1.36; if (y < 0) { cap.rotation.x = Math.PI; cap.position.y = 0.02; } g.add(cap); }
  return g;
}

function head() {
  const g = new THREE.Group();
  // handle: tapered body with a window cut (window is a glass sleeve over an internal cartridge)
  const handleLower = lathe([[0, 0], [0.13, 0], [0.152, 0.02], [0.156, 0.06], [0.156, 0.42], [0.152, 0.44], [0, 0.44]], body); g.add(handleLower);
  const win = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.148, 1.0, 128, 1, true), glass); win.position.y = 0.94; g.add(win);
  const inner = cartridge(); inner.scale.set(1, 0.7, 1); inner.position.y = 0.46; g.add(inner);
  const handleUpper = lathe([[0, 0], [0.148, 0], [0.152, 0.02], [0.15, 0.3], [0.142, 0.55], [0.13, 0.72], [0.0, 0.72]], body); handleUpper.position.y = 1.44; g.add(handleUpper);
  // thin accent rings at the window edges, same finish
  for (const y of [0.44, 1.44]) { const ring = new THREE.Mesh(new THREE.TorusGeometry(0.153, 0.008, 16, 128), body); ring.rotation.x = Math.PI / 2; ring.position.y = y; g.add(ring); }
  // head disc
  const hd = new THREE.Group();
  const R = 0.62;
  const disc = lathe([[0, -0.07], [R - 0.08, -0.07], [R - 0.02, -0.055], [R, -0.02], [R, 0.04], [R - 0.03, 0.075], [R - 0.06, 0.082], [0, 0.082]], body, 160);
  hd.add(disc);
  const face = new THREE.Mesh(new THREE.CylinderGeometry(R - 0.075, R - 0.075, 0.012, 160), plate); face.position.y = 0.088; face.receiveShadow = true; hd.add(face);
  const ng = new THREE.CylinderGeometry(0.014, 0.017, 0.022, 20);
  const rings = [[0, 1], [0.1, 8], [0.19, 14], [0.28, 20], [0.37, 26], [0.45, 32]];
  for (const [rr, n] of rings) for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2 + rr * 3; const m = new THREE.Mesh(ng, nozzle); m.position.set(Math.cos(a) * rr, 0.1, Math.sin(a) * rr); hd.add(m); }
  hd.rotation.x = Math.PI / 2 - 0.42; // face tilts toward the user
  hd.position.set(0, 2.16 + 0.45, 0.16);
  g.add(hd);
  // neck joining handle top to the disc back
  const neck = lathe([[0, 0], [0.13, 0], [0.12, 0.18], [0.1, 0.32], [0, 0.32]], body); neck.position.y = 2.1; neck.rotation.x = -0.18; g.add(neck);
  // threaded connector at bottom
  const conn = lathe([[0, 0], [0.085, 0], [0.085, -0.12], [0.08, -0.13], [0, -0.13]], body); g.add(conn);
  for (let i = 0; i < 5; i++) { const t = new THREE.Mesh(new THREE.TorusGeometry(0.086, 0.006, 8, 64), body); t.rotation.x = Math.PI / 2; t.position.y = -0.02 - i * 0.022; g.add(t); }
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}

// ---------- ground + lights
const ground = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.ShadowMaterial({ opacity: BG === 'onyx' ? 0.5 : 0.18 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
const key = new THREE.DirectionalLight(0xfff4e6, BG === 'onyx' ? 2.2 : 1.6); key.position.set(-4, 7, 5); key.castShadow = true;
key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 14; key.shadow.blurSamples = 25; key.shadow.camera.left = -4; key.shadow.camera.right = 4; key.shadow.camera.top = 4; key.shadow.camera.bottom = -4; key.shadow.bias = -0.0004;
scene.add(key);
const rim = new THREE.DirectionalLight(0xdfe8ff, BG === 'onyx' ? 2.4 : 0.8); rim.position.set(5, 3, -4); scene.add(rim);
const fill = new THREE.HemisphereLight(0xffffff, 0xe8e2d6, BG === 'onyx' ? 0.1 : 0.35); scene.add(fill);

function blob(x, z, sx, sz, op) {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, `rgba(20,18,15,${op})`); gr.addColorStop(0.55, `rgba(20,18,15,${op*0.35})`); gr.addColorStop(1, 'rgba(20,18,15,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.set(x, 0.002, z); m.scale.set(sx, sz, 1); scene.add(m); return m;
}
// ---------- compositions
function lieDown(obj, yaw) { obj.rotation.z = Math.PI / 2; const w = new THREE.Group(); w.add(obj); w.rotation.y = yaw; return w; }
const look = new THREE.Vector3();
key.castShadow = false;
if (SHOT === 'head' || SHOT === 'hero') {
  key.castShadow = false;
  const h = head(); const pivot = new THREE.Group(); pivot.add(h); scene.add(pivot);
  h.rotation.y = -0.75; pivot.rotation.z = -0.16; pivot.position.y = 0.42;
  blob(0.1, 0.05, 2.2, 0.9, 0.3); blob(0.1, 0.05, 0.9, 0.34, 0.42);
  if (SHOT === 'hero') { pivot.position.x = 1.35; scene.children.filter(o=>o.isMesh&&o.material.map).forEach(m=>m.position.x+=1.35); cam.position.set(-0.9, 1.6, 9.8); look.set(-1.25, 1.45, 0); cam.fov = 27; }
  else { cam.position.set(0, 1.55, 9.6); look.set(0.12, 1.5, 0); cam.fov = 25; }
} else if (SHOT === 'cartridge') {
  const c = cartridge(); c.position.y = 0.1; c.rotation.y = 0.4; scene.add(c); blob(0, 0, 0.9, 0.36, 0.35); blob(0, 0, 0.42, 0.16, 0.45);
  cam.position.set(0, 1.0, 5.6); look.set(0, 0.74, 0); cam.fov = 24;
} else if (SHOT === 'four') {
  [[-0.48, 0.12], [-0.16, -0.22], [0.16, 0.08], [0.48, -0.18]].forEach(([x, z], i) => { const c = cartridge(); c.position.set(x, 0.02, z); c.rotation.y = i * 0.7; scene.add(c); blob(x, z, 0.7, 0.3, 0.3); });
  cam.position.set(0, 1.2, 6.4); look.set(0, 0.72, 0); cam.fov = 26;
} else if (SHOT === 'kit') {
  const h = head(); h.rotation.set(0, -0.6, -0.16); h.position.set(-0.55, 0.42, 0); scene.add(h);
  blob(-0.45, 0.05, 1.8, 0.7, 0.28); [[0.75, 0.25], [1.07, -0.05], [1.39, 0.2]].forEach(([x, z], i) => { const c = cartridge(); c.position.set(x, 0.02, z); c.rotation.y = i; scene.add(c); blob(x, z, 0.6, 0.26, 0.32); });
  cam.position.set(0.3, 1.7, 11.6); look.set(0.3, 1.45, 0); cam.fov = 25;
} else if (SHOT === 'window') {
  const h = head(); h.rotation.set(0, -0.35, 0); scene.add(h);
  cam.position.set(0.2, 1.15, 4.4); look.set(0, 1.25, 0); cam.fov = 30;
}
cam.updateProjectionMatrix(); cam.lookAt(look);
renderer.render(scene, cam);
window.__done = true;
