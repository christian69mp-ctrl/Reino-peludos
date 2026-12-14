import * as THREE from "./lib/three.module.min.js";
import { CONFIG } from "./config.js";

// ============================================================
//  Utilidades
// ============================================================
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;
const smooth = (t) => t * t * (3 - 2 * t);
const isMobile = matchMedia("(pointer: coarse)").matches || innerWidth < 700;
const params = new URLSearchParams(location.search);

const store = {
  key: "regalo-progreso",
  get() { try { return JSON.parse(localStorage.getItem(this.key)) || {}; } catch { return {}; } },
  set(k, v) { try { const d = this.get(); d[k] = v; localStorage.setItem(this.key, JSON.stringify(d)); } catch {} },
};

history.scrollRestoration = "manual";
scrollTo(0, 0);
document.body.classList.add("locked");
$$(".her-name").forEach((el) => (el.textContent = CONFIG.herName));

// ============================================================
//  Capítulos (HTML) generados desde la configuración
// ============================================================
const chaptersEl = $("#chapters");
CONFIG.memories.forEach((m) => {
  const s = document.createElement("section");
  s.className = "scene-step chapter";
  s.innerHTML = `<div class="glass reveal"><p class="eyebrow">${m.date}</p><h2>${m.title}</h2><p class="text">${m.text}</p></div>`;
  chaptersEl.appendChild(s);
});
const steps = $$(".scene-step");
steps.forEach((s, i) => (s.dataset.k = i));

// ============================================================
//  Escena 3D
// ============================================================
const canvas = $("#scene");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: !isMobile, alpha: false, powerPreference: "high-performance" });
renderer.setPixelRatio(Math.min(devicePixelRatio, isMobile ? 1.6 : 2));
renderer.setClearColor(0x07041a);
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0x07041a, 0.018);
const camera = new THREE.PerspectiveCamera(60, 1, 0.1, 400);

scene.add(new THREE.AmbientLight(0xffffff, 0.7));
const dir = new THREE.DirectionalLight(0xffe0f0, 1.2);
dir.position.set(5, 10, 8);
scene.add(dir);

// ---------- Textura de punto suave para partículas ----------
function dotTexture() {
  const c = document.createElement("canvas");
  c.width = c.height = 64;
  const g = c.getContext("2d");
  const grd = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  grd.addColorStop(0, "rgba(255,255,255,1)");
  grd.addColorStop(0.25, "rgba(255,255,255,.8)");
  grd.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = grd;
  g.fillRect(0, 0, 64, 64);
  const t = new THREE.CanvasTexture(c);
  return t;
}
const DOT = dotTexture();

// Material de partículas con shader (parpadeo, explosión, pulso)
function particleMaterial({ size = 1, explode = false } = {}) {
  return new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    vertexColors: true,
    uniforms: {
      uTime: { value: 0 },
      uExplode: { value: 0 },
      uSize: { value: size * renderer.getPixelRatio() },
      uTex: { value: DOT },
      uOpacity: { value: 1 },
    },
    vertexShader: `
      attribute float aSeed;
      attribute vec3 aDir;
      uniform float uTime, uExplode, uSize;
      varying vec3 vColor;
      varying float vTw;
      void main() {
        vColor = color;
        vec3 p = position;
        ${explode ? `
        float beat = 1.0 + 0.06 * pow(abs(sin(uTime * 2.2)), 6.0);
        p *= beat;
        p += aDir * uExplode * (10.0 + aSeed * 14.0);
        p.y += sin(uTime + aSeed * 20.0) * 0.05;` : `
        p.y += sin(uTime * 0.3 + aSeed * 30.0) * 0.3;`}
        vec4 mv = modelViewMatrix * vec4(p, 1.0);
        gl_Position = projectionMatrix * mv;
        vTw = 0.55 + 0.45 * sin(uTime * (1.5 + aSeed * 3.0) + aSeed * 50.0);
        gl_PointSize = uSize * (0.6 + aSeed) * (60.0 / -mv.z);
      }`,
    fragmentShader: `
      uniform sampler2D uTex;
      uniform float uOpacity;
      varying vec3 vColor;
      varying float vTw;
      void main() {
        vec4 t = texture2D(uTex, gl_PointCoord);
        gl_FragColor = vec4(vColor, t.a * vTw * uOpacity);
      }`,
  });
}

function makePoints(positions, colors, opts) {
  const n = positions.length / 3;
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute("color", new THREE.Float32BufferAttribute(colors, 3));
  const seeds = new Float32Array(n);
  const dirs = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    seeds[i] = Math.random();
    const v = new THREE.Vector3(positions[i * 3], positions[i * 3 + 1], positions[i * 3 + 2]);
    v.add(new THREE.Vector3((Math.random() - 0.5) * 0.8, (Math.random() - 0.5) * 0.8, (Math.random() - 0.5) * 0.8)).normalize();
    dirs.set([v.x, v.y, v.z], i * 3);
  }
  geo.setAttribute("aSeed", new THREE.BufferAttribute(seeds, 1));
  geo.setAttribute("aDir", new THREE.BufferAttribute(dirs, 3));
  const pts = new THREE.Points(geo, particleMaterial(opts));
  pts.frustumCulled = false;
  return pts;
}

const palette = [new THREE.Color("#ff5fa2"), new THREE.Color("#ff9cc8"), new THREE.Color("#ffd27a"), new THREE.Color("#b69cff"), new THREE.Color("#ffffff")];
const pick = () => palette[(Math.random() * palette.length) | 0];

// ---------- Layout del recorrido ----------
const N = CONFIG.memories.length;
const memPos = CONFIG.memories.map((_, i) => new THREE.Vector3(i % 2 ? 3.2 : -3.2, (i % 3) * 0.4 - 0.2, -26 - i * 18));
const lastZ = memPos.length ? memPos[memPos.length - 1].z : -20;
const G = new THREE.Vector3(0, 0, lastZ - 70); // centro de la galaxia
const GIFT = new THREE.Vector3(0, -1, G.z - 70); // caja regalo

// ---------- Cielo de estrellas ----------
{
  const count = isMobile ? 2200 : 4000;
  const pos = [], col = [];
  for (let i = 0; i < count; i++) {
    const r = 18 + Math.random() * 70;
    const a = Math.random() * Math.PI * 2;
    pos.push(Math.cos(a) * r, Math.sin(a) * r * 0.7, 30 - Math.random() * (30 - GIFT.z + 40));
    const c = Math.random() < 0.7 ? new THREE.Color("#ffffff") : pick();
    col.push(c.r, c.g, c.b);
  }
  scene.add(makePoints(pos, col, { size: 1.6 }));
}

// ---------- Corazón de partículas 3D ----------
const heart = (() => {
  const count = isMobile ? 3500 : 6000;
  const pos = [], col = [];
  let made = 0;
  while (made < count) {
    const x = (Math.random() * 2 - 1) * 1.3, y = (Math.random() * 2 - 1) * 1.3, z = (Math.random() * 2 - 1) * 1.3;
    const a = x * x + (9 / 4) * y * y + z * z - 1;
    const f = a * a * a - x * x * z * z * z - (9 / 80) * y * y * z * z * z;
    if (f < 0 && (f > -0.06 || Math.random() < 0.12)) {
      pos.push(x * 3.2, z * 3.2 + 0.4, y * 3.2);
      const c = Math.random() < 0.15 ? new THREE.Color("#ffd27a") : Math.random() < 0.5 ? new THREE.Color("#ff3d8b") : new THREE.Color("#ff8fc0");
      col.push(c.r, c.g, c.b);
      made++;
    }
  }
  const p = makePoints(pos, col, { size: 1.1, explode: true });
  scene.add(p);
  return p;
})();

// ---------- Forma de corazón (para mallas) ----------
function heartShape(s = 1) {
  const sh = new THREE.Shape();
  sh.moveTo(0, -0.9 * s);
  sh.bezierCurveTo(-0.2 * s, -0.6 * s, -1.0 * s, -0.2 * s, -1.0 * s, 0.3 * s);
  sh.bezierCurveTo(-1.0 * s, 0.9 * s, -0.25 * s, 1.0 * s, 0, 0.5 * s);
  sh.bezierCurveTo(0.25 * s, 1.0 * s, 1.0 * s, 0.9 * s, 1.0 * s, 0.3 * s);
  sh.bezierCurveTo(1.0 * s, -0.2 * s, 0.2 * s, -0.6 * s, 0, -0.9 * s);
  return sh;
}
const heartGeo = new THREE.ExtrudeGeometry(heartShape(0.5), { depth: 0.25, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.1, bevelSegments: 4, curveSegments: 16 });
heartGeo.center();

const floaters = [];
{
  const mats = [
    new THREE.MeshStandardMaterial({ color: "#ff3d8b", emissive: "#ff1f6d", emissiveIntensity: 0.6, roughness: 0.3, metalness: 0.2 }),
    new THREE.MeshStandardMaterial({ color: "#ff9cc8", emissive: "#ff5fa2", emissiveIntensity: 0.4, roughness: 0.3 }),
    new THREE.MeshStandardMaterial({ color: "#ffd27a", emissive: "#ffb347", emissiveIntensity: 0.5, roughness: 0.2, metalness: 0.6 }),
  ];
  const count = isMobile ? 40 : 70;
  for (let i = 0; i < count; i++) {
    const m = new THREE.Mesh(heartGeo, mats[i % 3]);
    const a = Math.random() * Math.PI * 2, r = 3 + Math.random() * 9;
    m.position.set(Math.cos(a) * r, Math.sin(a) * r * 0.8, -8 - Math.random() * (-GIFT.z - 8));
    m.scale.setScalar(0.4 + Math.random() * 0.9);
    m.userData = { spin: (Math.random() - 0.5) * 1.5, bob: Math.random() * 10, y: m.position.y };
    scene.add(m);
    floaters.push(m);
  }
}

// ---------- Polaroids (fotos en 3D) ----------
const fontReady = document.fonts ? document.fonts.load("40px 'Great Vibes'").catch(() => {}) : Promise.resolve();
const emojis = ["💑", "🌅", "✈️", "🏖️", "🌙", "🎡", "🍷", "🐾", "🌸", "🎶"];
function loadImg(src) {
  return new Promise((res) => {
    if (!src) return res(null);
    const im = new Image();
    im.onload = () => res(im);
    im.onerror = () => res(null);
    im.src = src;
  });
}
async function polaroidTexture(src, caption, i) {
  await fontReady;
  const W = 512, H = 620, P = 30, S = W - P * 2;
  const c = document.createElement("canvas");
  c.width = W; c.height = H;
  const g = c.getContext("2d");
  g.fillStyle = "#fffaf4";
  g.fillRect(0, 0, W, H);
  const im = await loadImg(src);
  if (im) {
    const r = Math.max(S / im.width, S / im.height);
    const w = im.width * r, h = im.height * r;
    g.save();
    g.beginPath(); g.rect(P, P, S, S); g.clip();
    g.drawImage(im, P + (S - w) / 2, P + (S - h) * 0.3, w, h); // 0.3: encuadra más arriba (caras)
    g.restore();
  } else {
    const hue = (i * 47) % 360;
    const grd = g.createLinearGradient(P, P, P + S, P + S);
    grd.addColorStop(0, `hsl(${hue},70%,62%)`);
    grd.addColorStop(1, `hsl(${(hue + 60) % 360},70%,40%)`);
    g.fillStyle = grd;
    g.fillRect(P, P, S, S);
    g.font = "150px serif"; g.textAlign = "center"; g.textBaseline = "middle";
    g.fillText(emojis[i % emojis.length], W / 2, P + S / 2 - 20);
    g.fillStyle = "rgba(255,255,255,.85)";
    g.font = "bold 26px Quicksand, sans-serif";
    g.fillText("Aquí irá una foto", W / 2, P + S - 50);
  }
  if (caption) {
    g.fillStyle = "#b0185a";
    g.font = "46px 'Great Vibes', cursive";
    g.textAlign = "center"; g.textBaseline = "middle";
    g.fillText(caption, W / 2, P + S + (H - P - S) / 2);
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}
const polaroidGeo = new THREE.PlaneGeometry(3.3, 4);
function makePolaroid(src, caption, i) {
  const mat = new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide, transparent: true });
  const mesh = new THREE.Mesh(polaroidGeo, mat);
  // brillo detrás
  const glow = new THREE.Mesh(new THREE.PlaneGeometry(5, 5.8), new THREE.MeshBasicMaterial({ map: DOT, color: "#ff5fa2", transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending }));
  glow.position.z = -0.05;
  mesh.add(glow);
  polaroidTexture(src, caption, i).then((t) => { mat.map = t; mat.needsUpdate = true; });
  return mesh;
}

const memMeshes = CONFIG.memories.map((m, i) => {
  const p = makePolaroid(m.img, m.title, i);
  p.position.copy(memPos[i]);
  p.rotation.z = (i % 2 ? 1 : -1) * 0.08;
  p.userData.base = memPos[i].clone();
  scene.add(p);
  return p;
});

// ---------- Galaxia de recuerdos ----------
const galaxy = new THREE.Group();
galaxy.position.copy(G);
galaxy.rotation.x = 0.35;
scene.add(galaxy);
{
  const arms = 3, count = isMobile ? 4500 : 9000;
  const pos = [], col = [];
  const inner = new THREE.Color("#ffd27a"), outer = new THREE.Color("#8a5cff"), mid = new THREE.Color("#ff5fa2");
  for (let i = 0; i < count; i++) {
    const r = Math.pow(Math.random(), 1.6) * 18;
    const arm = (i % arms) / arms * Math.PI * 2;
    const a = arm + r * 0.35;
    const sp = (Math.random() - 0.5) * (1.6 + r * 0.12);
    pos.push(Math.cos(a) * r + sp, (Math.random() - 0.5) * (1.2 - r * 0.04), Math.sin(a) * r + (Math.random() - 0.5) * (1.6 + r * 0.12));
    const c = r < 4 ? inner.clone().lerp(mid, r / 4) : mid.clone().lerp(outer, clamp((r - 4) / 12, 0, 1));
    col.push(c.r, c.g, c.b);
  }
  galaxy.add(makePoints(pos, col, { size: 1.2 }));
  const srcs = CONFIG.galaxy.length ? CONFIG.galaxy : CONFIG.memories.map((m) => m.img).concat(Array(8).fill(null));
  const n = Math.max(10, srcs.length);
  for (let i = 0; i < n; i++) {
    const p = makePolaroid(srcs[i % srcs.length], "", i + 3);
    const r = 6 + (i / n) * 10, a = i * 2.4;
    p.position.set(Math.cos(a) * r, (Math.random() - 0.5) * 2, Math.sin(a) * r);
    p.scale.setScalar(0.55);
    p.userData.orbit = true;
    galaxy.add(p);
  }
  const core = new THREE.PointLight("#ffd27a", 30, 40);
  galaxy.add(core);
}

// ---------- Caja regalo ----------
const gift = new THREE.Group();
gift.position.copy(GIFT);
scene.add(gift);
const giftLight = new THREE.PointLight("#ff8fc0", 25, 30);
giftLight.position.set(0, 4, 4);
gift.add(giftLight);
const lid = new THREE.Group();
{
  const boxMat = new THREE.MeshStandardMaterial({ color: "#d6125e", roughness: 0.35, metalness: 0.1 });
  const ribMat = new THREE.MeshStandardMaterial({ color: "#ffd27a", roughness: 0.2, metalness: 0.8, emissive: "#7a5200", emissiveIntensity: 0.3 });
  const body = new THREE.Mesh(new THREE.BoxGeometry(2.6, 2.2, 2.6), boxMat);
  body.position.y = 1.1;
  gift.add(body);
  const r1 = new THREE.Mesh(new THREE.BoxGeometry(2.64, 2.22, 0.4), ribMat); r1.position.y = 1.1; gift.add(r1);
  const r2 = new THREE.Mesh(new THREE.BoxGeometry(0.4, 2.22, 2.64), ribMat); r2.position.y = 1.1; gift.add(r2);
  // tapa con bisagra atrás
  lid.position.set(0, 2.2, -1.4);
  gift.add(lid);
  const top = new THREE.Mesh(new THREE.BoxGeometry(2.85, 0.5, 2.85), boxMat); top.position.set(0, 0.25, 1.4); lid.add(top);
  const l1 = new THREE.Mesh(new THREE.BoxGeometry(2.9, 0.52, 0.42), ribMat); l1.position.set(0, 0.25, 1.4); lid.add(l1);
  const l2 = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.52, 2.9), ribMat); l2.position.set(0, 0.25, 1.4); lid.add(l2);
  const loopGeo = new THREE.TorusGeometry(0.45, 0.13, 12, 32);
  const b1 = new THREE.Mesh(loopGeo, ribMat); b1.position.set(-0.4, 0.85, 1.4); b1.rotation.set(0, 0.3, 0.6); lid.add(b1);
  const b2 = new THREE.Mesh(loopGeo, ribMat); b2.position.set(0.4, 0.85, 1.4); b2.rotation.set(0, -0.3, -0.6); lid.add(b2);
  // anillo que sale de la caja
  const ring = new THREE.Group();
  ring.name = "ring";
  const band = new THREE.Mesh(
    new THREE.TorusGeometry(0.7, 0.11, 24, 64),
    new THREE.MeshStandardMaterial({ color: "#ffd27a", metalness: 0.7, roughness: 0.2, emissive: "#8a5a00", emissiveIntensity: 0.6 })
  );
  ring.add(band);
  const gem = new THREE.Mesh(
    new THREE.OctahedronGeometry(0.32, 0),
    new THREE.MeshStandardMaterial({ color: "#ffffff", metalness: 0.1, roughness: 0.05, emissive: "#bfe6ff", emissiveIntensity: 0.9, flatShading: true })
  );
  gem.scale.set(1, 1.25, 1);
  gem.position.y = 0.95;
  ring.add(gem);
  const prong = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.08, 0.25, 12), band.material);
  prong.position.y = 0.72;
  ring.add(prong);
  const gemGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: DOT, color: "#ffffff", transparent: true, opacity: 0.9, depthWrite: false, blending: THREE.AdditiveBlending }));
  gemGlow.scale.setScalar(1.6);
  gemGlow.position.y = 0.95;
  gemGlow.name = "gemGlow";
  ring.add(gemGlow);
  ring.position.y = 1.2;
  ring.scale.setScalar(0.01);
  gift.add(ring);
}
const sparkles = (() => {
  const pos = [], col = [];
  for (let i = 0; i < 600; i++) {
    const a = Math.random() * Math.PI * 2, r = 2.5 + Math.random() * 5;
    pos.push(Math.cos(a) * r, Math.random() * 7 - 1, Math.sin(a) * r);
    const c = Math.random() < 0.5 ? new THREE.Color("#ffd27a") : pick();
    col.push(c.r, c.g, c.b);
  }
  const p = makePoints(pos, col, { size: 1.1 });
  gift.add(p);
  return p;
})();

// ============================================================
//  Recorrido de cámara (keyframes por sección)
// ============================================================
const K = []; // { pos, look }
const kf = (pos, look) => K.push({ pos: new THREE.Vector3(...pos), look: new THREE.Vector3(...look) });
kf([0, 0.4, 14], [0, 0.4, 0]); // intro: corazón
kf([0, 0.4, -6], [0, 0, -26]); // atravesamos el corazón
memPos.forEach((p) => kf([p.x * 0.3, p.y + 0.3, p.z + 7.5], [p.x * 0.92, p.y - 1.1, p.z]));
kf([0, 0.5, lastZ - 18], [0, 0, lastZ - 45]); // contador
kf([0, 14, G.z + 26], [G.x, G.y, G.z]); // galaxia
kf([18, 5, G.z + 8], [G.x, G.y, G.z]); // juego
kf([14, -4, G.z - 16], [G.x, G.y, G.z]); // test
kf([0, 4, G.z - 34], [0, 0, GIFT.z]); // carta
kf([0, 2.2, GIFT.z + 10], [0, -0.6, GIFT.z]); // final

const posCurve = new THREE.CatmullRomCurve3(K.map((k) => k.pos), false, "centripetal");
const lookCurve = new THREE.CatmullRomCurve3(K.map((k) => k.look), false, "centripetal");
const maxK = K.length - 1;

// Posición de scroll -> k (índice de keyframe con decimales)
let centers = [];
function measure() {
  centers = steps.map((s) => s.offsetTop + s.offsetHeight / 2 - innerHeight / 2);
}
function scrollToK(y) {
  if (y <= centers[0]) return 0;
  for (let i = 0; i < centers.length - 1; i++) {
    if (y < centers[i + 1]) return i + (y - centers[i]) / (centers[i + 1] - centers[i]);
  }
  return centers.length - 1;
}

function resize() {
  const w = innerWidth, h = innerHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.fov = camera.aspect < 1 ? clamp((2 * Math.atan(0.36 / camera.aspect) * 180) / Math.PI, 55, 82) : 55;
  camera.updateProjectionMatrix();
  measure();
}
addEventListener("resize", resize);
resize();

// ---------- Movimiento con el móvil / ratón ----------
const tilt = { x: 0, y: 0, tx: 0, ty: 0 };
addEventListener("pointermove", (e) => {
  if (e.pointerType === "mouse") {
    tilt.tx = (e.clientX / innerWidth - 0.5) * 2;
    tilt.ty = (e.clientY / innerHeight - 0.5) * 2;
  }
});
function onOrient(e) {
  if (e.gamma == null) return;
  tilt.tx = clamp(e.gamma / 30, -1, 1);
  tilt.ty = clamp((e.beta - 45) / 30, -1, 1);
}

// ============================================================
//  Bucle de animación
// ============================================================
let kNow = 0, kTarget = 0, intro = 1, introStart = 0, started = false;
let giftOpen = 0, giftOpening = false;
const clock = new THREE.Clock();
const tmpLook = new THREE.Vector3();
const progressBar = $("#progress div");

function frame() {
  const dt = Math.min(clock.getDelta(), 0.05);
  const t = clock.elapsedTime;

  // scroll suave
  kTarget = scrollToK(scrollY);
  kNow += (kTarget - kNow) * (1 - Math.pow(0.0025, dt));
  const u = clamp(kNow / maxK, 0, 1);

  // entrada cinematográfica
  if (started && intro > 0) intro = Math.max(0, 1 - (t - introStart) / 3.5);
  const ie = smooth(intro);

  posCurve.getPoint(u, camera.position);
  lookCurve.getPoint(u, tmpLook);
  camera.position.z += ie * 45;
  camera.position.y += ie * 6;

  tilt.x += (tilt.tx - tilt.x) * 0.05;
  tilt.y += (tilt.ty - tilt.y) * 0.05;
  camera.position.x += tilt.x * 0.7;
  camera.position.y -= tilt.y * 0.5;
  camera.lookAt(tmpLook);
  camera.rotation.z += Math.sin(t * 0.4) * 0.01 + ie * 0.4;

  // corazón: late y explota al atravesarlo
  heart.material.uniforms.uTime.value = t;
  heart.material.uniforms.uExplode.value = smooth(clamp(kNow * 0.9, 0, 1));
  heart.rotation.y = Math.sin(t * 0.5) * 0.25 + kNow * 0.6;
  heart.material.uniforms.uOpacity.value = 1 - clamp((kNow - 0.8) * 1.5, 0, 1);

  scene.traverse((o) => { if (o.isPoints && o !== heart) o.material.uniforms.uTime.value = t; });

  floaters.forEach((m) => {
    m.rotation.y += m.userData.spin * dt;
    m.position.y = m.userData.y + Math.sin(t + m.userData.bob) * 0.4;
  });

  // polaroids miran suavemente a la cámara y flotan
  memMeshes.forEach((m, i) => {
    m.position.y = m.userData.base.y + Math.sin(t * 0.8 + i) * 0.15;
    const q = m.quaternion.clone();
    m.lookAt(camera.position);
    m.rotateZ((i % 2 ? 1 : -1) * 0.06);
    const target = m.quaternion.clone();
    m.quaternion.copy(q).slerp(target, 0.06);
  });

  galaxy.rotation.y = t * 0.05 + kNow * 0.35;
  galaxy.children.forEach((c) => { if (c.userData.orbit) c.lookAt(camera.position); });

  // regalo
  gift.rotation.y = giftOpening ? gift.rotation.y * 0.95 : Math.sin(t * 0.6) * 0.3;
  gift.position.y = GIFT.y + Math.sin(t * 1.3) * 0.12;
  if (giftOpening) giftOpen = Math.min(1, giftOpen + dt * 0.6);
  const go = smooth(giftOpen);
  lid.rotation.x = -go * 2.6;
  lid.position.y = 2.2 + go * 7;
  lid.position.z = -1.4 - go * 6;
  const ring = gift.getObjectByName("ring");
  ring.scale.setScalar(0.01 + go * 1.15);
  ring.position.y = 1.2 + go * 2.6 + Math.sin(t * 1.6) * 0.1 * go;
  ring.rotation.y = t * 1.2;
  ring.rotation.z = Math.sin(t * 0.8) * 0.15;
  ring.getObjectByName("gemGlow").material.opacity = 0.5 + 0.5 * Math.abs(Math.sin(t * 3));
  giftLight.intensity = 25 + go * 120 + (giftOpening ? 0 : Math.sin(t * 3) * 6);
  sparkles.rotation.y = t * 0.2;

  progressBar.style.width = `${(scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight)) * 100}%`;

  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

// ============================================================
//  Interfaz: entrada, textos, contador
// ============================================================
const music = $("#music");
const musicBtn = $("#music-btn");
if (CONFIG.music) {
  music.src = CONFIG.music;
  musicBtn.hidden = false;
  musicBtn.onclick = () => (music.paused ? music.play() : music.pause());
  music.onplay = () => musicBtn.classList.add("playing");
  music.onpause = () => musicBtn.classList.remove("playing");
}

$("#envelope").addEventListener("click", async () => {
  if (started) return;
  if (window.DeviceOrientationEvent && typeof DeviceOrientationEvent.requestPermission === "function") {
    try { if ((await DeviceOrientationEvent.requestPermission()) === "granted") addEventListener("deviceorientation", onOrient); } catch {}
  } else addEventListener("deviceorientation", onOrient);
  if (CONFIG.music) music.play().catch(() => {});
  $("#envelope").classList.add("open");
  setTimeout(() => {
    $("#gate").classList.add("gone");
    document.body.classList.remove("locked");
    started = true;
    introStart = clock.elapsedTime;
    measure();
    setTimeout(() => typewriter($(".intro h1"), `Hola, ${CONFIG.herName}`), 1800);
  }, 1500);
});

function typewriter(el, text) {
  let i = 0;
  const tick = () => {
    el.textContent = text.slice(0, ++i);
    if (i < text.length) setTimeout(tick, 90 + Math.random() * 90);
    else setTimeout(() => $$(".intro .reveal").forEach((r) => r.classList.add("in")), 300);
  };
  tick();
}

// palabras que aparecen una a una
$$(".reveal-words").forEach((el) => {
  el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => `<span class="w" style="transition-delay:${i * 0.09}s">${w}</span>`).join(" ");
});

// carta final
$("#letter").innerHTML = CONFIG.letter.map((l, i) => `<p class="reveal" style="transition-delay:${0.3 + i * 0.9}s">${l}</p>`).join("");

const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (e.isIntersecting) e.target.classList.add("in");
    else if (!e.target.closest(".intro")) e.target.classList.remove("in");
  });
}, { threshold: 0.25 });
$$(".reveal-words, .scene-step:not(.intro) .reveal").forEach((el) => io.observe(el));

// "Más de 10 años": los números cuentan hacia arriba al aparecer
let counted = false;
new IntersectionObserver((es) => {
  if (counted || !es[0].isIntersecting) return;
  counted = true;
  $$("#counter [data-to]").forEach((el) => {
    const to = +el.dataset.to, t0 = performance.now(), dur = 2200;
    const tick = (now) => {
      const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = "+" + String(Math.round(to * e)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });
}, { threshold: 0.4 }).observe($("#together"));

// corazones que siguen al dedo
let lastTrail = 0;
addEventListener("pointermove", (e) => {
  const now = performance.now();
  if (now - lastTrail < 70 || !started) return;
  lastTrail = now;
  const h = document.createElement("span");
  h.className = "trail";
  h.textContent = Math.random() < 0.7 ? "❤" : "✦";
  h.style.left = `${e.clientX - 8}px`;
  h.style.top = `${e.clientY - 10}px`;
  h.style.setProperty("--dx", `${(Math.random() - 0.5) * 60}px`);
  h.style.setProperty("--r", `${(Math.random() - 0.5) * 90}deg`);
  document.body.appendChild(h);
  setTimeout(() => h.remove(), 1100);
}, { passive: true });

// ============================================================
//  Confeti y ventanas
// ============================================================
let heartShape2D = null;
try { heartShape2D = confetti.shapeFromText({ text: "❤️", scalar: 2 }); } catch {}
function burst(big = false) {
  if (!window.confetti) return;
  const colors = ["#ff5fa2", "#ff9cc8", "#ffd27a", "#b69cff", "#ffffff"];
  const shapes = heartShape2D ? [heartShape2D, "circle", "square"] : undefined;
  confetti({ particleCount: big ? 160 : 90, spread: 100, startVelocity: big ? 55 : 40, origin: { y: 0.6 }, colors, shapes, scalar: heartShape2D ? 1.6 : 1 });
  if (big) {
    let n = 0;
    const iv = setInterval(() => {
      confetti({ particleCount: 40, angle: 60, spread: 70, origin: { x: 0, y: 0.7 }, colors, shapes, scalar: 1.5 });
      confetti({ particleCount: 40, angle: 120, spread: 70, origin: { x: 1, y: 0.7 }, colors, shapes, scalar: 1.5 });
      if (++n > 12) clearInterval(iv);
    }, 280);
  }
}
function showModal(title, html) {
  $("#modal-title").textContent = title;
  $("#modal-text").innerHTML = html;
  $("#modal").hidden = false;
}
$("#modal-close").onclick = () => ($("#modal").hidden = true);

// ============================================================
//  Progreso para desbloquear la sorpresa
// ============================================================
const done = store.get();
if (params.has("todo")) { done.memory = done.quiz = true; }
function complete(what) {
  done[what] = true;
  store.set(what, true);
  refreshChecklist();
}
function refreshChecklist() {
  $$("#checklist li").forEach((li) => li.classList.toggle("ok", !!done[li.dataset.c]));
  const ready = done.memory && done.quiz;
  const b = $("#open-gift");
  b.disabled = !ready;
  b.textContent = ready ? "🎁 Abrir regalo" : "🔒 Abrir regalo";
  b.classList.toggle("ready", ready);
}
refreshChecklist();

// ============================================================
//  Mini juego: parejas
// ============================================================
(function memoryGame() {
  const board = $("#memory");
  const isImg = (v) => /[./]/.test(v) && !/\p{Extended_Pictographic}/u.test(v);
  let deck, first, lock, matched, moves;
  function deal() {
    deck = [...CONFIG.memoryCards, ...CONFIG.memoryCards].map((v, i) => ({ v, i })).sort(() => Math.random() - 0.5);
    first = null; lock = false; matched = 0; moves = 0;
    $("#memory-moves").textContent = "Movimientos: 0";
    board.innerHTML = deck.map((c) => `<div class="card" data-v="${c.v}"><div class="back">❤</div><div class="face">${isImg(c.v) ? `<img src="${c.v}" alt="">` : c.v}</div></div>`).join("");
  }
  board.addEventListener("click", (e) => {
    const card = e.target.closest(".card");
    if (!card || lock || card === first || card.classList.contains("done")) return;
    card.classList.add("flip");
    if (!first) { first = card; return; }
    moves++;
    $("#memory-moves").textContent = `Movimientos: ${moves}`;
    if (first.dataset.v === card.dataset.v) {
      first.classList.add("done"); card.classList.add("done");
      first = null; matched++;
      if (matched === CONFIG.memoryCards.length) {
        setTimeout(() => {
          burst();
          showModal(CONFIG.memoryPrize.title, `${CONFIG.memoryPrize.text}<br><br><small>Lo has hecho en ${moves} movimientos</small>`);
          complete("memory");
        }, 700);
      }
    } else {
      lock = true;
      const a = first; first = null;
      setTimeout(() => { a.classList.remove("flip"); card.classList.remove("flip"); lock = false; }, 900);
    }
  });
  deal();
})();

// ============================================================
//  Test: ¿Cuánto me conoces?
// ============================================================
(function quiz() {
  const box = $("#quiz");
  const Q = CONFIG.quiz;
  let i = 0, score = 0, results = [];
  function bar() {
    return `<div class="q-progress">${Q.map((_, j) => `<i class="${results[j] === true ? "ok" : results[j] === false ? "ko" : j === i ? "cur" : ""}"></i>`).join("")}</div>`;
  }
  function render() {
    const q = Q[i];
    box.innerHTML = `${bar()}<div class="q-slide"><p class="q-title">${i + 1}. ${q.q}</p>
      <div class="q-opts">${q.options.map((o, j) => `<button class="q-opt" data-j="${j}">${o}</button>`).join("")}</div>
      <p class="q-feedback"></p></div>`;
  }
  box.addEventListener("click", (e) => {
    const b = e.target.closest(".q-opt");
    if (b && !box.dataset.answered) {
      box.dataset.answered = "1";
      const q = Q[i], j = +b.dataset.j, ok = j === q.correct;
      results[i] = ok;
      if (ok) { score++; b.classList.add("right"); }
      else { b.classList.add("wrong"); $$(".q-opt", box)[q.correct].classList.add("right"); }
      $(".q-feedback", box).innerHTML = (ok ? "¡Correcto! ✨" : q.wrong) +
        `<br><button class="btn" id="q-next">${i < Q.length - 1 ? "Siguiente →" : "Ver resultado"}</button>`;
      $(".q-progress", box).outerHTML = bar();
      return;
    }
    if (e.target.id === "q-next") {
      delete box.dataset.answered;
      if (++i < Q.length) return render();
      finish();
    }
    if (e.target.id === "q-retry") { i = 0; score = 0; results = []; render(); }
  });
  function finish() {
    complete("quiz");
    if (score === Q.length) {
      burst(true);
      showModal(CONFIG.quizPerfect.title, CONFIG.quizPerfect.text);
      box.innerHTML = `${bar()}<p class="q-title">💍 ${score}/${Q.length} — Boda confirmada (con condiciones 👶)</p><button class="btn" id="q-retry">Repetir test</button>`;
    } else {
      box.innerHTML = `${bar()}<p class="q-title">${CONFIG.quizNotPerfect.replace("{score}", score).replace("{total}", Q.length)}</p><button class="btn" id="q-retry">Repetir test</button>`;
    }
  }
  render();
})();

// ============================================================
//  La sorpresa definitiva
// ============================================================
$("#open-gift").addEventListener("click", () => {
  if (giftOpening) return;
  giftOpening = true;
  $("#open-gift").disabled = true;
  $("#open-gift").classList.remove("ready");
  $(".final-box").classList.add("hide");
  setTimeout(() => burst(true), 900);
  setTimeout(startProposal, 2200);
});

// ============================================================
//  La propuesta 💍
// ============================================================
function startProposal() {
  const P = CONFIG.proposal;
  const box = $("#surprise");
  box.hidden = false;
  const yes = $("#yes-btn"), no = $("#no-btn");
  let stage = 0, tries = 0;

  function show(st) {
    $("#surprise-inner").classList.remove("anim");
    void $("#surprise-inner").offsetWidth;
    $("#surprise-inner").classList.add("anim");
    $("#p-pre").innerHTML = st.pre || "";
    $("#p-question").innerHTML = st.question;
    $("#p-emoji").textContent = st.emoji || "";
    yes.textContent = st.yes;
    if (st.no) { no.textContent = st.no; no.hidden = false; } else no.hidden = true;
    resetNo();
  }
  function resetNo() {
    tries = 0;
    no.style.cssText = "";
    no.classList.remove("loose");
    yes.style.transform = "";
  }
  function runAway(e) {
    e.preventDefault();
    tries++;
    const msgs = P.noMessages;
    no.textContent = msgs[Math.min(tries - 1, msgs.length - 1)];
    no.classList.add("loose");
    const r = no.getBoundingClientRect();
    const yr = yes.getBoundingClientRect();
    let x, y, n = 0;
    do {
      x = 16 + Math.random() * (innerWidth - r.width - 32);
      y = 60 + Math.random() * (innerHeight - r.height - 120);
      n++;
    } while (n < 40 && x < yr.right + 30 && x + r.width > yr.left - 30 && y < yr.bottom + 40 && y + r.height > yr.top - 40);
    no.style.left = `${x}px`;
    no.style.top = `${y}px`;
    no.style.transform = `scale(${Math.max(0.35, 1 - tries * 0.12)}) rotate(${(Math.random() - 0.5) * 30}deg)`;
    yes.style.transform = `scale(${Math.min(1.8, 1 + tries * 0.12)})`;
    if (tries >= msgs.length + 2) no.hidden = true;
  }
  no.onpointerdown = runAway;
  no.onpointerenter = (e) => { if (e.pointerType === "mouse") runAway(e); };
  no.onclick = (e) => e.preventDefault();

  yes.onclick = () => {
    burst(true);
    stage++;
    if (stage < P.steps.length) {
      setTimeout(() => show(P.steps[stage]), 900);
    } else {
      setTimeout(() => {
        $("#p-actions").hidden = true;
        $("#p-pre").innerHTML = "";
        $("#p-question").innerHTML = P.final.title;
        $("#p-emoji").textContent = P.final.emoji || "";
        $("#p-final").innerHTML = P.final.text;
        $("#p-final").hidden = false;
        $("#surprise-inner").classList.remove("anim");
        void $("#surprise-inner").offsetWidth;
        $("#surprise-inner").classList.add("anim");
        store.set("dijoSi", true);
        setInterval(() => burst(false), 2500);
      }, 900);
    }
  };
  show(P.steps[0]);
}
