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

// Guardado del progreso. La clave es nueva para que cualquier prueba anterior
// (en cualquier móvil o tablet) se ignore y todo empiece de cero.
try {
  ["regalo-progreso"].forEach((k) => localStorage.removeItem(k));
  if (params.has("reset")) localStorage.removeItem("ainara-regalo-v2");
} catch {}
const store = {
  key: "ainara-regalo-v2",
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

// ---------- Fotos: tarjetas holográficas que se forman con partículas ----------
const emojis = ["💑", "🌅", "✈️", "🏖️", "🌙", "🎡", "🍷", "🐾", "🌸", "🎶"];
const FOCUS = 0.3; // 0 = encuadra arriba, 0.5 = centro (0.3 deja ver bien las caras)
function loadImg(src) {
  return new Promise((res) => {
    if (!src) return res(null);
    const im = new Image();
    im.onload = () => res(im);
    im.onerror = () => res(null);
    im.src = src;
  });
}
function placeholderCanvas(i) {
  const c = document.createElement("canvas");
  c.width = 384; c.height = 512;
  const g = c.getContext("2d");
  const hue = (i * 47) % 360;
  const grd = g.createLinearGradient(0, 0, 384, 512);
  grd.addColorStop(0, `hsl(${hue},70%,62%)`);
  grd.addColorStop(1, `hsl(${(hue + 60) % 360},70%,40%)`);
  g.fillStyle = grd; g.fillRect(0, 0, 384, 512);
  g.font = "150px serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText(emojis[i % emojis.length], 192, 256);
  return c;
}

const CARD_W = 3, CARD_H = 4;
const cardGeo = new THREE.PlaneGeometry(CARD_W, CARD_H, 24, 32);
const CARD_VS = `
  uniform float uTime, uReveal;
  varying vec2 vUv;
  void main() {
    vUv = uv;
    vec3 p = position;
    float w = 1.0 - uReveal;
    p.z += (sin(p.y * 2.4 + uTime * 3.0) * 0.28 + sin(p.x * 3.0 + uTime * 2.2) * 0.16) * w;
    p.z += sin(p.y * 1.3 + p.x * 0.6 + uTime * 1.2) * 0.05;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
  }`;
const CARD_FS = `
  uniform sampler2D uTex;
  uniform float uTime, uReveal, uImgAspect, uCardAspect, uSeed, uOpacity, uFocus;
  varying vec2 vUv;
  float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float noise(vec2 p) {
    vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
    return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
  }
  float sdRound(vec2 p, vec2 b, float r) { vec2 q = abs(p) - b + r; return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r; }
  void main() {
    vec2 p = (vUv - 0.5) * vec2(uCardAspect, 1.0);
    vec2 half_ = vec2(uCardAspect * 0.5, 0.5);
    float d = sdRound(p, half_ - 0.004, 0.07);
    float din = sdRound(p, half_ - 0.035, 0.05);
    if (d > 0.0) discard;

    // disolución mágica
    float n = noise(vUv * 7.0 + uSeed) * 0.7 + noise(vUv * 24.0 + uSeed) * 0.3;
    float edge = uReveal * 1.25 - n;
    if (edge < 0.0) discard;

    // foto con recorte tipo "cover"
    vec2 uv = vUv;
    float r = uImgAspect / uCardAspect;
    if (r > 1.0) uv.x = (uv.x - 0.5) / r + 0.5;
    else uv.y = 1.0 - (1.0 - uv.y) * r - (1.0 - r) * uFocus;
    vec3 col = texture2D(uTex, uv).rgb;

    // borde neón animado (rosa, dorado, violeta)
    float ang = atan(p.y, p.x) / 6.2832 + uTime * 0.12;
    vec3 c1 = vec3(1.0, 0.37, 0.64), c2 = vec3(1.0, 0.82, 0.48), c3 = vec3(0.54, 0.36, 1.0);
    float k = fract(ang) * 3.0;
    vec3 neon = k < 1.0 ? mix(c1, c2, k) : k < 2.0 ? mix(c2, c3, k - 1.0) : mix(c3, c1, k - 2.0);
    if (din > 0.0) col = neon * 1.25;
    else col += neon * smoothstep(-0.04, 0.0, din) * 0.3;

    // brillo holográfico que barre la foto
    float sweep = fract(uTime * 0.12 + uSeed * 0.13) * 4.0 - 2.0;
    float band = smoothstep(0.18, 0.0, abs(p.x * 0.8 + p.y - sweep));
    col += band * 0.2 * vec3(1.0, 0.9, 1.0);
    col += 0.06 * sin(vec3(0.0, 2.0, 4.0) + (p.x + p.y) * 6.0 + uTime) * band;

    // borde encendido mientras aparece
    float burn = smoothstep(0.09, 0.0, edge) * (1.0 - step(0.999, uReveal));
    col += mix(vec3(1.0, 0.4, 0.75), vec3(1.0, 0.85, 0.5), n) * burn * 2.2;

    float aa = 1.0 - smoothstep(-0.006, 0.0, d);
    gl_FragColor = vec4(col, aa * uOpacity);
  }`;

const POINTS_VS = `
  attribute vec3 aStart, aTarget;
  attribute float aDelay;
  uniform float uProgress, uTime, uPx;
  varying vec3 vColor;
  varying float vT;
  void main() {
    vColor = color;
    float t = clamp((uProgress - aDelay * 0.45) / 0.55, 0.0, 1.0);
    t = 1.0 - pow(1.0 - t, 3.0);
    vT = t;
    vec3 s = aStart;
    float ang = (1.0 - t) * 4.0;
    s.xz = mat2(cos(ang), -sin(ang), sin(ang), cos(ang)) * s.xz;
    vec3 p = mix(s, aTarget, t);
    p += (1.0 - t) * vec3(sin(uTime * 2.0 + aDelay * 40.0), cos(uTime * 1.7 + aDelay * 30.0), 0.0) * 0.3;
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    gl_PointSize = uPx * (1.0 + (1.0 - t) * 1.8) / -mv.z;
  }`;
const POINTS_FS = `
  uniform float uFade;
  varying vec3 vColor;
  varying float vT;
  void main() {
    float d = length(gl_PointCoord - 0.5);
    if (d > 0.5) discard;
    vec3 c = mix(vColor + vec3(0.35, 0.15, 0.3), vColor, vT);
    gl_FragColor = vec4(c, (1.0 - smoothstep(0.3, 0.5, d)) * uFade);
  }`;
const assemblers = [];

function buildAssembler(source, card) {
  const GX = isMobile ? 54 : 72, GY = Math.round(GX * CARD_H / CARD_W);
  const c = document.createElement("canvas");
  c.width = GX; c.height = GY;
  const g = c.getContext("2d");
  const sw = source.width, sh = source.height;
  const sc = Math.max(GX / sw, GY / sh);
  g.drawImage(source, (GX - sw * sc) / 2, (GY - sh * sc) * FOCUS, sw * sc, sh * sc);
  const px = g.getImageData(0, 0, GX, GY).data;
  const n = GX * GY;
  const tgt = new Float32Array(n * 3), st = new Float32Array(n * 3), col = new Float32Array(n * 3), del = new Float32Array(n);
  for (let y = 0; y < GY; y++) for (let x = 0; x < GX; x++) {
    const i = y * GX + x, j = (y * GX + x) * 4;
    tgt.set([(x / (GX - 1) - 0.5) * CARD_W, (0.5 - y / (GY - 1)) * CARD_H, 0.02], i * 3);
    const a = Math.random() * Math.PI * 2, r = 3 + Math.random() * 7;
    st.set([Math.cos(a) * r, (Math.random() - 0.5) * 9, Math.sin(a) * r * 0.6 + 2], i * 3);
    col.set([px[j] / 255, px[j + 1] / 255, px[j + 2] / 255], i * 3);
    del[i] = Math.random();
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(tgt, 3));
  geo.setAttribute("aTarget", new THREE.BufferAttribute(tgt, 3));
  geo.setAttribute("aStart", new THREE.BufferAttribute(st, 3));
  geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  geo.setAttribute("aDelay", new THREE.BufferAttribute(del, 1));
  const pts = new THREE.Points(geo, new THREE.ShaderMaterial({
    vertexShader: POINTS_VS, fragmentShader: POINTS_FS, vertexColors: true, transparent: true, depthWrite: false,
    uniforms: { uProgress: { value: 0 }, uTime: { value: 0 }, uPx: { value: 300 }, uFade: { value: 1 } },
  }));
  pts.frustumCulled = false;
  card.add(pts);
  card.userData.points = pts;
  assemblers.push(pts);
}

function makeCard(src, i, { assemble = false } = {}) {
  const mat = new THREE.ShaderMaterial({
    vertexShader: CARD_VS, fragmentShader: CARD_FS, transparent: true, side: THREE.DoubleSide,
    uniforms: {
      uTex: { value: null }, uTime: { value: 0 }, uReveal: { value: assemble ? 0 : 1 },
      uImgAspect: { value: 0.75 }, uCardAspect: { value: CARD_W / CARD_H }, uSeed: { value: i * 7.31 },
      uOpacity: { value: 1 }, uFocus: { value: FOCUS },
    },
  });
  const mesh = new THREE.Mesh(cardGeo, mat);
  mesh.userData.isPhoto = true;
  const glow = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 6.4), new THREE.MeshBasicMaterial({ map: DOT, color: "#ff5fa2", transparent: true, opacity: assemble ? 0 : 0.5, depthWrite: false, blending: THREE.AdditiveBlending }));
  glow.position.z = -0.08;
  mesh.add(glow);
  mesh.userData.glow = glow;
  loadImg(src).then((im) => {
    const source = im || placeholderCanvas(i);
    const tex = new THREE.Texture(source);
    tex.colorSpace = THREE.NoColorSpace;
    tex.anisotropy = 4;
    tex.needsUpdate = true;
    mat.uniforms.uTex.value = tex;
    mat.uniforms.uImgAspect.value = source.width / source.height;
    if (assemble) buildAssembler(source, mesh);
  });
  return mesh;
}

const memMeshes = CONFIG.memories.map((m, i) => {
  const p = makeCard(m.img, i, { assemble: true });
  p.position.copy(memPos[i]);
  p.userData.base = memPos[i].clone();
  p.userData.k = 2 + i; // keyframe de cámara de este capítulo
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
    const p = makeCard(srcs[i % srcs.length], i + 3);
    const r = 6 + (i / n) * 10, a = i * 2.4;
    p.position.set(Math.cos(a) * r, (Math.random() - 0.5) * 2, Math.sin(a) * r);
    p.scale.setScalar(0.55);
    p.userData.orbit = true;
    galaxy.add(p);
  }
  const core = new THREE.PointLight("#ffd27a", 30, 40);
  galaxy.add(core);
}

// ---------- Orbe misterioso (búsqueda del tesoro) ----------
const ORB = new THREE.Vector3(-15, 0.5, G.z - 46);
const orb = new THREE.Group();
orb.position.copy(ORB);
scene.add(orb);
{
  const gold = new THREE.MeshStandardMaterial({ color: "#ffd27a", metalness: 0.8, roughness: 0.25, emissive: "#6b4400", emissiveIntensity: 0.5 });
  const shell = new THREE.Mesh(new THREE.IcosahedronGeometry(2.2, 1), new THREE.MeshBasicMaterial({ color: "#ffd27a", wireframe: true, transparent: true, opacity: 0.55 }));
  shell.name = "shell";
  orb.add(shell);
  const core = new THREE.Mesh(new THREE.SphereGeometry(0.9, 32, 32), new THREE.MeshStandardMaterial({ color: "#8a5cff", emissive: "#8a5cff", emissiveIntensity: 1.4 }));
  core.name = "core";
  orb.add(core);
  for (let i = 0; i < 3; i++) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(3 + i * 0.55, 0.04, 8, 96), gold);
    ring.rotation.set(Math.random() * 3, Math.random() * 3, 0);
    ring.userData.spin = new THREE.Vector3(0.3 + i * 0.15, 0.2 - i * 0.1, 0.1);
    ring.name = "ring" + i;
    orb.add(ring);
  }
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: DOT, color: "#b69cff", transparent: true, opacity: 0.9, depthWrite: false, blending: THREE.AdditiveBlending }));
  glow.scale.setScalar(7);
  orb.add(glow);
  const light = new THREE.PointLight("#b69cff", 20, 25);
  orb.add(light);
  const pos = [], col = [];
  for (let i = 0; i < 800; i++) {
    const a = Math.random() * Math.PI * 2, r = 4 + Math.random() * 6;
    pos.push(Math.cos(a) * r, (Math.random() - 0.5) * 8, Math.sin(a) * r);
    const c = Math.random() < 0.5 ? new THREE.Color("#ffd27a") : new THREE.Color("#b69cff");
    col.push(c.r, c.g, c.b);
  }
  orb.add(makePoints(pos, col, { size: 1.0 }));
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
  const boxMat = new THREE.MeshStandardMaterial({ color: "#c8102e", roughness: 0.4, metalness: 0.1 }); // rojo Navidad, como la caja de verdad
  const ribMat = new THREE.MeshStandardMaterial({ color: "#8e0018", roughness: 0.15, metalness: 0.35, emissive: "#3a0008", emissiveIntensity: 0.4 }); // lazo rojo satinado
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
kf([-6, 1.5, G.z - 34], [ORB.x, ORB.y - 1.2, ORB.z]); // búsqueda del tesoro
kf([0, 4, G.z - 34], [0, 0, GIFT.z]); // carta
kf([0, 3.5, GIFT.z + 24], [0, 0.5, GIFT.z]); // mensaje de voz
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

// ---------- Tocar una foto: sale de la galaxia y vuela hacia ti ----------
const raycaster = new THREE.Raycaster();
const zoom = { card: null, phase: null, from: null, scale: 1 };
const camDir = new THREE.Vector3();
let down = null;
addEventListener("pointerdown", (e) => { down = { x: e.clientX, y: e.clientY, t: performance.now() }; }, { passive: true });
addEventListener("pointerup", (e) => {
  if (!down || !started) return;
  const moved = Math.hypot(e.clientX - down.x, e.clientY - down.y), dtp = performance.now() - down.t;
  down = null;
  if (moved > 10 || dtp > 450) return;
  if (e.target.closest && e.target.closest(".glass, button, .card, .modal, .surprise, #gate")) return;
  if (zoom.card && zoom.phase === "in") { zoom.phase = "out"; document.body.classList.remove("zoomed"); return; }
  if (zoom.card) return;
  raycaster.setFromCamera(new THREE.Vector2((e.clientX / innerWidth) * 2 - 1, -(e.clientY / innerHeight) * 2 + 1), camera);
  const hit = raycaster.intersectObjects(galaxy.children.filter((c) => c.userData.orbit), false)[0];
  if (!hit) return;
  const c = hit.object;
  zoom.card = c;
  zoom.phase = "in";
  zoom.from = c.position.clone();
  zoom.scale = c.scale.x;
  c.userData.orbit = false;
  scene.attach(c);
  document.body.classList.add("zoomed");
  if (navigator.vibrate) navigator.vibrate(15);
});
addEventListener("scroll", () => { if (zoom.card && zoom.phase === "in" && Math.abs(kTarget - kNow) > 0.05) { zoom.phase = "out"; document.body.classList.remove("zoomed"); } }, { passive: true });

function updateZoom(dt, t) {
  const c = zoom.card;
  if (!c) return;
  const f = 1 - Math.pow(0.002, dt);
  c.material.uniforms.uTime.value = t;
  if (zoom.phase === "in") {
    camera.getWorldDirection(camDir);
    const target = camera.position.clone().add(camDir.multiplyScalar(5.2));
    c.position.lerp(target, f);
    c.quaternion.slerp(camera.quaternion, f);
    const s = c.scale.x + (1 - c.scale.x) * f;
    c.scale.setScalar(s);
  } else {
    const home = galaxy.localToWorld(zoom.from.clone());
    c.position.lerp(home, f);
    const s = c.scale.x + (zoom.scale - c.scale.x) * f;
    c.scale.setScalar(s);
    if (c.position.distanceTo(home) < 0.15) {
      galaxy.attach(c);
      c.position.copy(zoom.from);
      c.scale.setScalar(zoom.scale);
      c.userData.orbit = true;
      zoom.card = null;
    }
  }
}

// ============================================================
//  Bucle de animación
// ============================================================
let kNow = 0, kTarget = 0, intro = 1, introStart = 0, started = false;
let voiceLevel = 0, voiceTarget = () => 0;
let giftOpen = 0, giftOpening = false, ringVis = 1, ringTarget = 1;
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

  voiceLevel += (voiceTarget() - voiceLevel) * 0.35;
  floaters.forEach((m) => {
    if (!m.userData.s0) m.userData.s0 = m.scale.x;
    m.scale.setScalar(m.userData.s0 * (1 + voiceLevel * 0.9));
    m.rotation.y += m.userData.spin * dt;
    m.position.y = m.userData.y + Math.sin(t + m.userData.bob) * 0.4;
  });

  // fotos de los capítulos: se forman con partículas según haces scroll
  const pxScale = (renderer.domElement.height / (2 * Math.tan((camera.fov * Math.PI) / 360))) * 0.075;
  memMeshes.forEach((m, i) => {
    m.position.y = m.userData.base.y + Math.sin(t * 0.8 + i) * 0.15;
    const q = m.quaternion.clone();
    m.lookAt(camera.position);
    m.rotateZ((i % 2 ? 1 : -1) * 0.05);
    m.quaternion.copy(q).slerp(m.quaternion, 0.07);
    const pr = smooth(clamp((kNow - (m.userData.k - 1.05)) / 0.9, 0, 1));
    const reveal = smooth(clamp((pr - 0.62) / 0.38, 0, 1));
    m.material.uniforms.uTime.value = t;
    m.material.uniforms.uReveal.value = reveal;
    m.userData.glow.material.opacity = 0.5 * reveal;
    const pts = m.userData.points;
    if (pts) {
      pts.visible = reveal < 0.999;
      pts.material.uniforms.uProgress.value = pr;
      pts.material.uniforms.uTime.value = t;
      pts.material.uniforms.uPx.value = pxScale;
      pts.material.uniforms.uFade.value = 1 - smooth(clamp((reveal - 0.35) / 0.65, 0, 1));
    }
  });

  galaxy.rotation.y = t * 0.05 + kNow * 0.35;
  galaxy.children.forEach((c) => {
    if (!c.userData.orbit) return;
    c.material.uniforms.uTime.value = t;
    c.lookAt(camera.position);
  });
  updateZoom(dt, t);

  // orbe misterioso
  orb.getObjectByName("shell").rotation.y = t * 0.3;
  orb.getObjectByName("shell").rotation.x = t * 0.17;
  orb.getObjectByName("core").scale.setScalar(1 + Math.sin(t * 2.5) * 0.08);
  for (let i = 0; i < 3; i++) {
    const r = orb.getObjectByName("ring" + i);
    r.rotation.x += r.userData.spin.x * dt;
    r.rotation.y += r.userData.spin.y * dt;
  }
  orb.position.y = ORB.y + Math.sin(t * 0.9) * 0.3;

  // regalo
  gift.rotation.y = giftOpening ? gift.rotation.y * 0.95 : Math.sin(t * 0.6) * 0.3;
  gift.position.y = GIFT.y + Math.sin(t * 1.3) * 0.12;
  if (giftOpening) giftOpen = Math.min(1, giftOpen + dt * 0.6);
  const go = smooth(giftOpen);
  lid.rotation.x = -go * 2.6;
  lid.position.y = 2.2 + go * 7;
  lid.position.z = -1.4 - go * 6;
  const ring = gift.getObjectByName("ring");
  ringVis += (ringTarget - ringVis) * (1 - Math.pow(0.02, dt));
  ring.scale.setScalar(0.01 + go * 1.15 * ringVis);
  ring.position.y = 1.2 + go * 2.6 + (1 - ringVis) * 6 + Math.sin(t * 1.6) * 0.1 * go;
  ring.rotation.y = t * 1.2;
  ring.rotation.z = Math.sin(t * 0.8) * 0.15;
  ring.getObjectByName("gemGlow").material.opacity = 0.5 + 0.5 * Math.abs(Math.sin(t * 3));
  giftLight.intensity = 25 + go * 120 + (giftOpening ? 0 : Math.sin(t * 3) * 6) + voiceLevel * 160;
  sparkles.rotation.y = t * 0.2;

  progressBar.style.width = `${(scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight)) * 100}%`;

  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

// ============================================================
//  Interfaz: entrada, textos, contador
// ============================================================
// ---------- Banda sonora: cambia según la sección, con fundido ----------
const musicBtn = $("#music-btn");
const MUSIC_VOL = 0.55;
const tracks = {};
let curTrack = null, musicOn = true, ducked = false, silenced = false;
for (const [name, src] of Object.entries(CONFIG.music || {})) {
  if (!src) continue;
  const a = new Audio();
  a.src = src; a.loop = true; a.preload = name === "romantica" ? "auto" : "none"; a.volume = 0;
  tracks[name] = a;
}
const hasMusic = Object.keys(tracks).length > 0;
function fadeTo(a, to, ms = 1400, then) {
  clearInterval(a._fade);
  const from = a.volume, t0 = performance.now();
  a._fade = setInterval(() => {
    const k = Math.min(1, (performance.now() - t0) / ms);
    a.volume = Math.max(0, Math.min(1, from + (to - from) * k));
    if (k >= 1) { clearInterval(a._fade); then && then(); }
  }, 30);
}
const targetVol = () => (musicOn && !silenced ? (ducked ? 0.1 : MUSIC_VOL) : 0);
function playTrack(name) {
  if (!hasMusic || !tracks[name] || name === curTrack) return;
  const prev = tracks[curTrack];
  if (prev) fadeTo(prev, 0, 1400, () => prev.pause());
  curTrack = name;
  const a = tracks[name];
  if (musicOn && !silenced) { a.play().catch(() => {}); fadeTo(a, targetVol(), 1800); }
}
function duckMusic(on) { ducked = on; const a = tracks[curTrack]; if (a && musicOn && !silenced) fadeTo(a, targetVol(), 700); }
if (hasMusic) {
  musicBtn.hidden = false;
  musicBtn.onclick = () => {
    musicOn = !musicOn;
    musicBtn.classList.toggle("playing", musicOn);
    musicBtn.classList.toggle("off", !musicOn);
    const a = tracks[curTrack];
    if (!a) return;
    if (musicOn) { a.play().catch(() => {}); fadeTo(a, targetVol(), 800); }
    else fadeTo(a, 0, 500, () => a.pause());
  };
}
// qué música toca según dónde está ella
function musicForScroll() {
  if (!hasMusic || !started || overrideTrack) return;
  const i = Math.round(clamp(scrollToK(scrollY), 0, steps.length - 1));
  let name = "romantica";
  for (let j = 0; j <= i; j++) if (steps[j].dataset.music) name = steps[j].dataset.music;
  playTrack(name);
}
let overrideTrack = null;
function setOverride(name) { overrideTrack = name; if (name) playTrack(name); else musicForScroll(); }
addEventListener("scroll", () => musicForScroll(), { passive: true });

$("#envelope").addEventListener("click", async () => {
  if (started) return;
  if (window.DeviceOrientationEvent && typeof DeviceOrientationEvent.requestPermission === "function") {
    try { if ((await DeviceOrientationEvent.requestPermission()) === "granted") addEventListener("deviceorientation", onOrient); } catch {}
  } else addEventListener("deviceorientation", onOrient);
  if (hasMusic) {
    Object.values(tracks).forEach((a) => { a.muted = true; a.play().then(() => { a.pause(); a.muted = false; }).catch(() => { a.muted = false; }); });
    setTimeout(() => { musicBtn.classList.add("playing"); playTrack("romantica"); }, 120);
  }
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
$("#letter").innerHTML = CONFIG.letter.map((l, i) => `<p class="reveal${i === CONFIG.letter.length - 1 ? " sign" : ""}" style="transition-delay:.15s">${l}</p>`).join("");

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
// Confeti elegante: va DETRÁS del texto (dentro de la ventana que esté abierta),
// cae desde arriba y entra por los laterales, sin tapar nunca el centro.
const fxCanvas = document.createElement("canvas");
fxCanvas.className = "fx-canvas";
document.body.appendChild(fxCanvas);
const fx = window.confetti ? confetti.create(fxCanvas, { resize: true, useWorker: false }) : null;
let fxBusy = 0;
function fxHost() {
  for (const id of ["temple", "surprise", "modal"]) {
    const el = document.getElementById(id);
    if (el && !el.hidden) return el;
  }
  return document.body;
}
function burst(big = false) {
  if (!fx) return;
  requestAnimationFrame(() => {
    const host = fxHost();
    if (fxCanvas.parentNode !== host) host.prepend(fxCanvas);
    fxCanvas.classList.toggle("in-overlay", host !== document.body);
    const colors = ["#ffd27a", "#f6c453", "#ff9cc8", "#ff5fa2", "#fff4e0"];
    const base = { colors, shapes: ["square", "circle"], scalar: 0.85, ticks: 260, gravity: 0.7, drift: 0, disableForReducedMotion: true };
    // cañones suaves desde las esquinas de abajo, hacia los lados
    const side = big ? 55 : 30;
    fx({ ...base, particleCount: side, angle: 62, spread: 38, startVelocity: big ? 48 : 40, origin: { x: -0.02, y: 1 } });
    fx({ ...base, particleCount: side, angle: 118, spread: 38, startVelocity: big ? 48 : 40, origin: { x: 1.02, y: 1 } });
    if (!big) return;
    // lluvia fina desde arriba durante 2,5 s
    const end = performance.now() + 2500, id = ++fxBusy;
    (function rain() {
      if (id !== fxBusy || performance.now() > end) return;
      fx({ ...base, particleCount: 2, angle: 270, spread: 30, startVelocity: 4, gravity: 0.45, scalar: 0.75, ticks: 420,
           origin: { x: Math.random() < 0.5 ? Math.random() * 0.3 : 0.7 + Math.random() * 0.3, y: -0.05 } });
      requestAnimationFrame(rain);
    })();
  });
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
if (params.has("todo")) { done.memory = done.quiz = done.hunt = true; }
function complete(what) {
  done[what] = true;
  store.set(what, true);
  refreshChecklist();
}
function refreshChecklist() {
  $$("#checklist li").forEach((li) => li.classList.toggle("ok", !!done[li.dataset.c]));
  const ready = done.memory && done.quiz && done.hunt;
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
//  Mensaje de voz 🎙️
// ============================================================
(function voiceNote() {
  const V = CONFIG.voice, audio = $("#voice"), wave = $("#v-wave"), btn = $("#v-play");
  const BARS = 34;
  const shape = Array.from({ length: BARS }, (_, i) => 0.25 + 0.75 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.6)));
  wave.innerHTML = shape.map((h) => `<i style="height:${Math.round(h * 100)}%"></i>`).join("");
  const bars = $$("i", wave);
  const fmt = (x) => `${Math.floor(x / 60)}:${String(Math.floor(x % 60)).padStart(2, "0")}`;
  if (!V.src) {
    $("#v-time").textContent = "--:--";
    btn.onclick = () => showModal("🎙️", "Aquí irá tu mensaje de voz.<br><small>(Falta subir el audio)</small>");
    return;
  }
  audio.src = V.src;
  audio.onloadedmetadata = () => ($("#v-time").textContent = fmt(audio.duration));
  let analyser = null, data = null;
  function setupAnalyser() {
    if (analyser) return;
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const srcNode = ctx.createMediaElementSource(audio);
      analyser = ctx.createAnalyser();
      analyser.fftSize = 256;
      data = new Uint8Array(analyser.frequencyBinCount);
      srcNode.connect(analyser);
      analyser.connect(ctx.destination);
      if (ctx.state === "suspended") ctx.resume();
    } catch { analyser = null; }
  }
  let level = 0;
  voiceTarget = () => (audio.paused ? 0 : level);
  function tick() {
    if (audio.paused) return;
    const p = audio.currentTime / (audio.duration || 1);
    if (analyser) {
      analyser.getByteTimeDomainData(data);
      let sum = 0;
      for (let i = 0; i < data.length; i++) { const v = (data[i] - 128) / 128; sum += v * v; }
      level = Math.min(1, Math.sqrt(sum / data.length) * 4);
    } else level = 0.35 + Math.sin(performance.now() / 120) * 0.25;
    bars.forEach((b, i) => {
      b.classList.toggle("on", i / BARS <= p);
      b.style.transform = `scaleY(${1 + (i / BARS <= p + 0.06 && i / BARS >= p - 0.06 ? level * 1.4 : 0)})`;
    });
    $("#v-time").textContent = fmt(audio.currentTime);
    requestAnimationFrame(tick);
  }
  btn.onclick = () => {
    setupAnalyser();
    if (audio.paused) audio.play(); else audio.pause();
  };
  audio.onplay = () => {
    btn.textContent = "❚❚";
    $("#vnote").classList.add("playing");
    duckMusic(true);
    requestAnimationFrame(tick);
  };
  audio.onpause = () => {
    btn.textContent = "▶";
    $("#vnote").classList.remove("playing");
    bars.forEach((b) => (b.style.transform = ""));
    duckMusic(false);
  };
  audio.onended = () => {
    burst(true);
    if (navigator.vibrate) navigator.vibrate([40, 60, 40, 60, 200]);
    $("#v-after").innerHTML = V.after || "";
    $("#v-after").classList.add("in");
  };
})();

// ============================================================
//  Búsqueda del tesoro
// ============================================================
(function hunt() {
  const H = CONFIG.hunt, box = $("#hunt");
  const norm = (v) => (v || "").toString().toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9ñ]/g, "");
  let i = Math.min(store.get().huntStep || 0, H.clues.length);
  // Se lo ponemos fácil: vale con mayúsculas, sin tildes, con alguna falta o con texto alrededor
  const lev = (a, b) => {
    const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[a.length][b.length];
  };
  const closeEnough = (got, want) => {
    if (!got) return false;
    if (got.includes(want)) return true;
    const tol = want.length <= 5 ? 1 : 2;
    if (lev(got, want) <= tol) return true;
    if (got.length > want.length) {
      for (let k = 0; k + want.length <= got.length; k++)
        for (const L of [want.length - 1, want.length, want.length + 1])
          if (L > 0 && k + L <= got.length && lev(got.slice(k, k + L), want) <= tol) return true;
    }
    return false;
  };

  function dots() {
    return `<div class="hunt-dots">${H.clues.map((_, j) => `<span class="${j < i ? "ok" : j === i ? "cur" : ""}">${j < i ? "🔓" : "🔒"}</span>`).join("")}</div>`;
  }
  function type(el, html, speed = 28) {
    const text = html;
    let n = 0;
    el.textContent = "";
    el.classList.add("typing");
    const tick = () => {
      n++;
      el.textContent = text.slice(0, n);
      if (n < text.length) setTimeout(tick, speed);
      else el.classList.remove("typing");
    };
    tick();
  }
  function render() {
    if (i >= H.clues.length) {
      box.innerHTML = `${dots()}<p class="hunt-clue done">${H.end}</p>`;
      complete("hunt");
      return;
    }
    const c = H.clues[i];
    box.innerHTML = `${dots()}
      <p class="hunt-label">Pista ${i + 1} de ${H.clues.length}</p>
      <div class="hunt-paper"><p class="hunt-clue" id="hunt-clue"></p></div>
      ${c.code
        ? `<div class="hunt-form"><input id="hunt-code" type="text" autocomplete="off" autocapitalize="off" placeholder="Palabra de la notita..."><button class="btn" id="hunt-go">Abrir 🔓</button></div>`
        : `<button class="btn" id="hunt-go">¡La encontré! 🎁</button>`}
      <p class="hunt-msg" id="hunt-msg"></p>`;
    const clueEl = $("#hunt-clue");
    if (i === 0 && !box.dataset.introShown) {
      box.dataset.introShown = "1";
      clueEl.textContent = H.intro;
      // la primera pista se escribe cuando ella llega a esta parte
      let typed = false;
      const go = (delay) => { if (typed) return; typed = true; io2.disconnect(); setTimeout(() => type(clueEl, c.clue), delay); };
      const io2 = new IntersectionObserver((es) => { if (es[0].isIntersecting) go(2500); }, { threshold: 0.25 });
      io2.observe(box);
      // por si acaso: si toca el recuadro o escribe, la pista sale ya
      box.addEventListener("pointerdown", () => go(0), { once: true });
      box.addEventListener("focusin", () => go(0), { once: true });
    } else type(clueEl, c.clue);
  }
  box.addEventListener("click", (e) => {
    if (e.target.id !== "hunt-go") return;
    const c = H.clues[i];
    if (c.code) {
      const inp = $("#hunt-code");
      if (!closeEnough(norm(inp.value), norm(c.code))) {
        inp.classList.remove("bad"); void inp.offsetWidth; inp.classList.add("bad");
        const fails = ["Mmm... no 🤨 Sigue buscando 🔍", "Frío, frío... 🥶", "Esa no es. ¿Has mirado bien? 👀", "Casi... (mentira) 😂"];
        $("#hunt-msg").textContent = fails[Math.floor(Math.random() * fails.length)];
        return;
      }
    }
    box.classList.add("unlock");
    burst();
    if (navigator.vibrate) navigator.vibrate([30, 40, 30]);
    showModal("🔓", c.found);
    i++;
    store.set("huntStep", i);
    setTimeout(() => { box.classList.remove("unlock"); render(); }, 600);
  });
  box.addEventListener("keydown", (e) => { if (e.key === "Enter" && e.target.id === "hunt-code") $("#hunt-go").click(); });
  render();
})();

// ============================================================
//  La sorpresa definitiva
// ============================================================
$("#open-gift").addEventListener("click", () => {
  if (giftOpening) return;
  giftOpening = true;
  const voice = $("#voice");
  if (voice && !voice.paused) voice.pause();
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
  setOverride("emotiva");
  const P = CONFIG.proposal;
  const box = $("#surprise");
  box.hidden = false;
  const yes = $("#yes-btn"), no = $("#no-btn");
  let stage = 0, tries = 0;

  function show(st) {
    if (st.ring === false) ringTarget = 0;
    if (st.ring === true) { ringTarget = 1; setTimeout(() => burst(true), 300); }
    $("#surprise-inner").classList.remove("anim");
    void $("#surprise-inner").offsetWidth;
    $("#surprise-inner").classList.add("anim");
    $("#p-pre").innerHTML = st.pre || "";
    $("#p-question").innerHTML = st.question;
    $("#p-emoji").textContent = st.emoji || "";
    $("#p-final").innerHTML = st.text || "";
    $("#p-final").hidden = !st.text;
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
    const cur = P.steps[stage];
    if (cur.action === "temple") {
      box.hidden = true;
      runTemple(() => {
        box.hidden = false;
        stage++;
        show(P.steps[stage]);
      });
      return;
    }
    if (cur.confetti !== false) burst(true);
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
        setTimeout(() => burst(true), 1200);
        setTimeout(() => { $("#movie-btn").hidden = false; $("#movie-btn").classList.add("in"); }, 4500);
      }, 900);
    }
  };
  show(P.steps[0]);
}

// ============================================================
//  Mini juego: El Templo del Anillo Perdido 🗿
// ============================================================
function runTemple(onWin) {
  const T = $("#temple"), S = $("#t-screen");
  T.hidden = false;
  setOverride("aventura");
  document.body.classList.add("locked");
  // polvo flotando
  $("#t-dust").innerHTML = Array.from({ length: 26 }, () =>
    `<i style="left:${Math.random() * 100}%;top:${Math.random() * 100}%;animation-delay:${-Math.random() * 8}s;animation-duration:${6 + Math.random() * 6}s"></i>`).join("");
  const vib = (p) => navigator.vibrate && navigator.vibrate(p);
  const shake = () => { T.classList.remove("quake"); void T.offsetWidth; T.classList.add("quake"); vib([60, 40, 60]); };
  const screen = (html) => { S.innerHTML = html; S.classList.remove("in"); void S.offsetWidth; S.classList.add("in"); };
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  // ---------- Entrada ----------
  function intro() {
    screen(`<p class="t-kicker">Una aventura para Ainara</p>
      <h2 class="t-title">El Templo del<br>Anillo Perdido</h2>
      <div class="t-idol">💍</div>
      <p class="t-text">Tres pruebas te separan del anillo.<br>Si fallas... vuelves a empezar la prueba 😈</p>
      <button class="t-btn" id="t-go">Entrar al templo 🔥</button>`);
    $("#t-go").onclick = trial1;
  }

  // ---------- Prueba 1: el suelo de las trampas ----------
  function trial1() {
    const ROWS = 5, COLS = 3;
    const path = [];
    let c = Math.floor(Math.random() * COLS);
    for (let r = 0; r < ROWS; r++) { path.push(c); c = clamp(c + Math.floor(Math.random() * 3) - 1, 0, COLS - 1); }
    let row = 0, locked = true;
    screen(`<p class="t-kicker">Prueba 1 de 3</p><h3 class="t-sub">🐍 El suelo de las trampas</h3>
      <p class="t-text small" id="t-msg">Memoriza las baldosas seguras...</p>
      <div class="t-floor" id="t-floor">${Array.from({ length: ROWS }, (_, r) =>
        Array.from({ length: COLS }, (_, cc) => `<button class="t-tile" data-r="${ROWS - 1 - r}" data-c="${cc}"></button>`).join("")).join("")}</div>
      <p class="t-text small">⬆️ El anillo está al otro lado</p>`);
    const tile = (r, cc) => $(`.t-tile[data-r="${r}"][data-c="${cc}"]`);
    async function showPath() {
      locked = true;
      $("#t-msg").textContent = "Memoriza las baldosas seguras...";
      $$(".t-tile").forEach((t) => t.className = "t-tile");
      await sleep(600);
      for (let r = 0; r < ROWS; r++) { tile(r, path[r]).classList.add("hint"); await sleep(480); }
      await sleep(900);
      $$(".t-tile.hint").forEach((t) => t.classList.remove("hint"));
      $("#t-msg").textContent = "¡Ahora tú! Empieza por abajo 👇";
      row = 0; locked = false;
    }
    $("#t-floor").onclick = async (e) => {
      const t = e.target.closest(".t-tile");
      if (!t || locked) return;
      const r = +t.dataset.r, cc = +t.dataset.c;
      if (r !== row) return;
      if (cc === path[r]) {
        t.classList.add("safe"); vib(15); row++;
        if (row === ROWS) {
          locked = true;
          $("#t-msg").textContent = "¡Has cruzado! 🎉";
          await sleep(1100);
          trial2();
        }
      } else {
        locked = true;
        t.classList.add("trap"); shake();
        $("#t-msg").textContent = ["¡Trampa! 🐍 Otra vez...", "¡Uy! Esa se hundía 😵", "¡Serpientes! 🐍🐍 Repite"][Math.floor(Math.random() * 3)];
        await sleep(1500);
        showPath();
      }
    };
    showPath();
  }

  // ---------- Prueba 2: la roca gigante ----------
  function trial2() {
    screen(`<p class="t-kicker">Prueba 2 de 3</p><h3 class="t-sub">🪨 ¡La roca gigante!</h3>
      <p class="t-text small" id="t-msg">Una roca enorme viene rodando...<br><b>¡Toca la pantalla muy rápido para correr!</b></p>
      <div class="t-run"><div class="t-exit">🚪</div><div class="t-boulder" id="t-boulder"></div><div class="t-runner" id="t-runner">🏃‍♀️</div></div>
      <div class="t-bar"><div id="t-prog"></div></div>
      <button class="t-btn big" id="t-tap">¡Empezar!</button>`);
    let me = 28, rock = 0, running = false, over = false, last = 0, raf;
    const draw = () => {
      if (!$("#t-runner")) return;
      $("#t-runner").style.left = `calc(${me}% - 20px)`;
      $("#t-boulder").style.left = `calc(${rock}% - 60px)`;
      $("#t-boulder").style.transform = `rotate(${rock * 14}deg)`;
      $("#t-prog").style.width = `${me}%`;
    };
    draw();
    const loop = async (now) => {
      const dt = Math.min(0.05, (now - last) / 1000); last = now;
      rock += 11 * dt;
      draw();
      if (rock >= me - 4) {
        running = false;
        shake();
        $("#t-msg").innerHTML = "¡Aplastada! 😵 Más rápido...";
        $("#t-tap").textContent = "Otra vez 💪";
        me = 28; rock = 0;
        await sleep(400); draw();
        return;
      }
      if (me >= 92) {
        running = false;
        over = true;
        $("#t-msg").innerHTML = "¡Por los pelos! 😅";
        vib([30, 30, 30]);
        await sleep(1100);
        trial3();
        return;
      }
      raf = requestAnimationFrame(loop);
    };
    $("#t-tap").onpointerdown = (e) => {
      e.preventDefault();
      if (over) return;
      if (!running) {
        running = true; me = 28; rock = 0; last = performance.now();
        $("#t-tap").textContent = "¡CORRE! 👆👆👆";
        $("#t-msg").innerHTML = "¡Toca, toca, toca!";
        raf = requestAnimationFrame(loop);
        return;
      }
      me = Math.min(100, me + 4.2);
      $("#t-runner").classList.remove("step"); void $("#t-runner").offsetWidth; $("#t-runner").classList.add("step");
    };
  }

  // ---------- Prueba 3: el pedestal ----------
  function trial3() {
    screen(`<p class="t-kicker">Prueba 3 de 3</p><h3 class="t-sub">💍 El pedestal</h3>
      <p class="t-text small" id="t-msg">Cambia el anillo por la bolsa de arena...<br><b>toca justo cuando la aguja esté en la zona dorada</b></p>
      <div class="t-pedestal"><div class="t-ring" id="t-ring">💍</div><div class="t-stone"></div></div>
      <div class="t-meter"><div class="t-zone" id="t-zone"></div><div class="t-needle" id="t-needle"></div></div>
      <button class="t-btn big" id="t-grab">¡Coger el anillo! 🤏</button>`);
    let x = 0, dir = 1, speed = 70, raf, done = false, last = performance.now();
    const zone = { a: 40 + Math.random() * 30, w: 17 };
    $("#t-zone").style.left = zone.a + "%"; $("#t-zone").style.width = zone.w + "%";
    const loop = (now) => {
      const dt = Math.min(0.05, (now - last) / 1000); last = now;
      x += dir * speed * dt;
      if (x > 100) { x = 100; dir = -1; } if (x < 0) { x = 0; dir = 1; }
      $("#t-needle").style.left = x + "%";
      if (!done) raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    $("#t-grab").onclick = async () => {
      if (done) return;
      if (x >= zone.a - 1 && x <= zone.a + zone.w + 1) {
        done = true;
        $("#t-ring").classList.add("got");
        $("#t-msg").innerHTML = "<b>¡LO TIENES!</b> 💍✨";
        vib([40, 30, 40, 30, 120]);
        await sleep(1300);
        win();
      } else {
        shake();
        $("#t-msg").innerHTML = ["¡Casi! El templo tiembla... 😱", "¡Uy! Las paredes se mueven 🧱", "¡Rápido, otra vez! 😬"][Math.floor(Math.random() * 3)];
        speed = Math.max(50, speed - 5); // un poquito más fácil cada vez
      }
    };
  }

  // ---------- ¡Victoria! ----------
  function win() {
    T.classList.add("flash");
    setTimeout(() => {
      T.hidden = true;
      T.classList.remove("flash");
      document.body.classList.remove("locked");
      setOverride("emotiva");
      onWin();
    }, 900);
  }

  intro();
}

// Solo para pruebas automáticas: posición en pantalla de una foto de la galaxia
window.__galaxyPoint = () => {
  const v = new THREE.Vector3();
  for (const c of galaxy.children) {
    if (!c.userData.orbit) continue;
    c.getWorldPosition(v).project(camera);
    if (Math.abs(v.x) < 0.7 && Math.abs(v.y) < 0.7 && v.z < 1) return { x: (v.x + 1) / 2 * innerWidth, y: (1 - v.y) / 2 * innerHeight };
  }
  return null;
};
window.__music = () => ({ track: curTrack, vols: Object.fromEntries(Object.entries(tracks).map(([k, a]) => [k, +a.volume.toFixed(2)])) });

// ============================================================
//  El clip final 🎬
// ============================================================
(() => {
  const box = $("#movie"), v = $("#movie-video");
  const musicPause = (on) => {
    silenced = on;
    const voice = $("#voice");
    if (on && voice && !voice.paused) voice.pause();
    const a = tracks[curTrack];
    if (!a || !musicOn) return;
    if (on) fadeTo(a, 0, 400, () => a.pause());
    else { a.play().catch(() => {}); fadeTo(a, targetVol(), 1200); }
  };
  const play = () => { $("#movie-again").hidden = true; v.currentTime = 0; v.play().catch(() => {}); };
  $("#movie-btn").addEventListener("click", () => {
    box.hidden = false;
    musicPause(true);
    requestAnimationFrame(() => box.classList.add("show"));
    play();
  });
  $("#movie-again").addEventListener("click", play);
  v.addEventListener("ended", () => { $("#movie-again").hidden = false; burst(true); });
  $("#movie-close").addEventListener("click", () => {
    v.pause();
    box.classList.remove("show");
    setTimeout(() => (box.hidden = true), 500);
    musicPause(false);
  });
})();
