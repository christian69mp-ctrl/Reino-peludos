// PILOTO M · motor común del vídeo largo. Cada bloque (largo_m/bNN.js) importa esto, monta sus decorados y sus planos,
// y llama a arranca(). Los tiempos salen de la voz grabada (largo_m/voz/*.words.json): los planos se anclan a palabras,
// los subtítulos se generan solos y los «huecos» (silencios de gag) se insertan en la voz y en el reloj del bloque.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Jager, POSES, mezclaPose, andar } from '../jager.js';
export { THREE, Jager, POSES, mezclaPose, andar };

export const W = 1920, H = 1080;
export const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
export const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(1 - x, 3);
export const lerp = (a, b, k) => a + (b - a) * k;
export const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const spring = x => x <= 0 ? 0 : 1 - Math.exp(-6 * x) * Math.cos(10 * x);
export const backOut = x => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2);
export const hash = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const tr = (u, u0, d, A, B) => mezclaPose(A, B, backOut(cl((u - u0) / d)));
export const FONT = '"Inter Display", Inter, sans-serif';
await document.fonts.load('800 100px "Inter Display"', 'Aá');
export const Q = new URLSearchParams(location.search);

// ---------- render
export const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.0;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(R.domElement);
export const S = new THREE.Scene();
export const cam = new THREE.PerspectiveCamera(38, W / H, 0.03, 400);
export const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, cam));
export const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.3, 0.5, 0.82); comp.addPass(bloom); comp.addPass(new OutputPass());
export const relleno = new THREE.PointLight(0xffe2c0, 0, 8, 1.5); S.add(relleno);
// Biblia cinematográfica (piloto N): capa de desenfoque de movimiento (promedio de subfotogramas), opcional por plano
const MB = document.createElement('canvas'); MB.width = W; MB.height = H; MB.style.cssText = 'position:absolute;left:0;top:0;display:none;pointer-events:none';
R.domElement.after(MB); const MBx = MB.getContext('2d');
// estirar y encoger que conserva el volumen: k > 0 estira en vertical, k < 0 aplasta
export function estira(P, k) { P._s ??= P.root.scale.x; const s = P._s; P.root.scale.set(s / Math.sqrt(1 + k), s * (1 + k), s / Math.sqrt(1 + k)); }
// rebote de llegada amortiguado (para el estirar/encoger tras un impacto): 0 en x<=0, oscila y se apaga
export const rebote = (x, a = 0.12) => x <= 0 ? 0 : a * Math.exp(-7 * x) * Math.sin(18 * x);

// ---------- assets CC0 (Poly Haven)
const PH = 'assets/ph/'; const pmrem = new THREE.PMREMGenerator(R);
export const ENV = {}, MOD = {}, CARGAS = [];
const TL = new THREE.TextureLoader(), GL = new GLTFLoader();
export async function carga({ hdris = [], modelos = [] }) {
  await Promise.all(hdris.map(async h => { const x = await new RGBELoader().loadAsync(`${PH}hdri/${h}_2k.hdr`); x.mapping = THREE.EquirectangularReflectionMapping; ENV[h] = pmrem.fromEquirectangular(x).texture; ENV[h + '_bg'] = x; }));
  await Promise.all(modelos.map(n => GL.loadAsync(`${PH}m/${n}/${n}_1k.gltf`).then(g => { g.scene.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); MOD[n] = g.scene; })));
}
export function pbr(nombre, rep, extra = {}) {
  const t = (k, srgb) => { const x = TL.load(`${PH}t/${nombre}/${k}.jpg`); CARGAS.push(new Promise(r => { const i = setInterval(() => { if (x.image && x.image.width) { clearInterval(i); r(); } }, 50); }));
    x.wrapS = x.wrapT = THREE.RepeatWrapping; x.repeat.set(rep[0] ?? rep, rep[1] ?? rep); if (srgb) x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; return x; };
  return new THREE.MeshStandardMaterial({ map: t('Diffuse', true), normalMap: t('nor_gl'), roughnessMap: t('Rough'), roughness: 1, ...extra });
}
export function pon(g, n, x, y, z, s = 1, ry = 0) { const o = MOD[n].clone(true); o.position.set(x, y, z); o.scale.setScalar(s); o.rotation.y = ry; g.add(o); return o; }
export function caja(g, w, h, d, m, x, y, z, ry = 0) { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.rotation.y = ry; o.castShadow = o.receiveShadow = true; g.add(o); return o; }
export function cil(g, rt, rb, h, m, x, y, z, seg = 16) { const o = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; g.add(o); return o; }
export const mat = (color, rough = 0.7, metal = 0, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, ...extra });
export function lienzo(w, h, px = 1024) {
  const c = document.createElement('canvas'); c.width = px; c.height = Math.round(px * h / w); const x = c.getContext('2d');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, transparent: true }));
  m.receiveShadow = true; return { m, c, x, t, k: null };
}
export function pergamino(x, w, h) {
  const g = x.createRadialGradient(w / 2, h / 2, h * 0.1, w / 2, h / 2, w * 0.7); g.addColorStop(0, '#f1dfb4'); g.addColorStop(1, '#b8945c');
  x.fillStyle = g; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(90,60,20,${hash(i) * 0.06})`; x.fillRect(hash(i + 1) * w, hash(i + 2) * h, 2 + hash(i + 3) * 6, 2 + hash(i + 4) * 6); }
}

// ---------- personajes
export function recolor(P, { chaqueta, calzon, medias = 0xf2f2f2, zapato = 0x111111, pelo = 0xf4f4f0 }) {
  const mc = mat(chaqueta, 0.75), mz = mat(calzon, 0.8);
  P.root.traverse(o => { if (!o.isMesh || !o.material || !o.material.color) return; const m = o.material, hx = m.color.getHex();
    if (m.map && !m.transparent && o.parent === P.tronco) o.material = mc; else if (m.map && !m.transparent) o.material = mz;
    else if (hx === 0x141418) o.material = mc; else if (hx === 0xf4f4f4 || hx === 0xd8202a) o.material = mat(zapato, 0.4);
    else if (hx === 0xf6f6f6 || hx === 0x9a9aa2 || hx === 0xf2f2f2) o.material = mat(medias, 0.8);
    else if (hx === 0x5a3519 || hx === 0xe0b55a) o.material = mat(pelo, 0.85); });
  return P;
}
export const sinPelo = P => P.cabeza.children.forEach(c => { if (c.isGroup) c.visible = false; });
export function bigote(P, color = 0x2a1a10) { const m = mat(color, 0.8); for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.025, 0.09, 4, 8), m); b.rotation.z = s * 1.2; b.position.set(s * 0.06, -0.06, 0.29); P.cabeza.add(b); } return P; }
export function peluca(P, color = 0xc9ccd8) { const m = mat(color, 0.95); sinPelo(P);
  const cas = new THREE.Mesh(new THREE.SphereGeometry(0.315, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), m); cas.position.y = 0.02; cas.rotation.x = -0.25; P.cabeza.add(cas);
  for (const s of [-1, 1]) for (const k of [0, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.04, 8, 16), m); r.position.set(s * 0.29, -0.02 - k * 0.11, -0.02); r.rotation.y = Math.PI / 2; P.cabeza.add(r); }
  const col = new THREE.Mesh(new THREE.CapsuleGeometry(0.05, 0.22, 4, 8), m); col.position.set(0, -0.2, -0.3); P.cabeza.add(col); return P; }
export const PERS = [];
export function nuevo(col, escala = 0.78, semilla = 1) { const P = col ? recolor(new Jager(), col) : new Jager(); P.root.scale.setScalar(escala); P.vivo = true; P.semilla = semilla; S.add(P.root); PERS.push(P); return P; }
export const J = nuevo(null, 0.74, 1);   // Jager original (camiseta 69, sin «NATOS Y WAOR»)

// ---------- humo (sprites deterministas)
const humoTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  for (let i = 0; i < 9; i++) { const cx = 64 + (hash(i) - 0.5) * 50, cy = 64 + (hash(i + 4) - 0.5) * 50, r = 22 + hash(i + 8) * 26; const g = x.createRadialGradient(cx, cy, 2, cx, cy, r);
    g.addColorStop(0, 'rgba(255,255,255,0.32)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); }
  return new THREE.CanvasTexture(c); })();
const HUMO = []; for (let i = 0; i < 120; i++) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: humoTex, transparent: true, depthWrite: false, color: 0x7c7e86 })); m.visible = false; S.add(m); HUMO.push(m); }
let humoI = 0;
export function humo(o, dir, t, n, vida, tam, opac = 0.5, semilla = 0, color = 0x7c7e86) {
  for (let i = 0; i < n; i++) { const m = HUMO[humoI++ % HUMO.length]; const f = ((t / vida) + hash(i + semilla * 31)) % 1;
    m.visible = true; m.material.color.setHex(color); m.material.opacity = opac * Math.sin(f * Math.PI);
    m.position.set(o.x + dir.x * f * vida + (hash(i + 5) - 0.5) * f * 0.5, o.y + dir.y * f * vida + (hash(i + 9) - 0.5) * f * 0.3, o.z + dir.z * f * vida + (hash(i + 13) - 0.5) * f * 0.5);
    m.scale.setScalar(tam * (0.3 + f * 1.4)); m.material.rotation = hash(i) * 6 + t * 0.3; } }
function humoReset() { HUMO.forEach(m => m.visible = false); humoI = 0; }

// ---------- capa HTML (rótulos, subtítulos, placa, flash, flechas)
const css = document.createElement('style'); css.textContent = `
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000;font-family:${FONT}}
canvas{position:absolute;inset:0}
#rot{position:absolute;left:50%;top:8%;transform:translateX(-50%);color:#fff;font-weight:900;font-size:92px;letter-spacing:1px;-webkit-text-stroke:11px #0b0b0d;paint-order:stroke fill;white-space:nowrap;opacity:0;text-shadow:0 8px 24px #000a}
#rot.am{color:#ffd21a} #rot.rojo{color:#ff3a2a}
#sub{position:absolute;left:50%;bottom:11%;transform:translateX(-50%);color:#fff;font-weight:900;font-size:72px;white-space:nowrap;-webkit-text-stroke:10px #0b0b0d;paint-order:stroke fill;text-transform:uppercase;text-shadow:0 6px 18px #000c}
#sub b{color:#ffd21a}
#placa{position:absolute;left:70px;top:70px;color:#fff;font-weight:800;font-size:44px;letter-spacing:3px;opacity:0;padding:10px 26px 12px;background:rgba(10,10,14,.72);border-left:8px solid #ffd21a}
#cont{position:absolute;right:90px;top:90px;color:#ffd21a;font-weight:900;font-size:130px;-webkit-text-stroke:12px #0b0b0d;paint-order:stroke fill;opacity:0}
#flash{position:absolute;inset:0;background:#fff;opacity:0} #negro{position:absolute;inset:0;background:#000;opacity:0}
#vin{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at center,transparent 55%,rgba(0,0,0,.6) 100%)}
#svg{position:absolute;inset:0}`; document.head.appendChild(css);
document.body.insertAdjacentHTML('beforeend', `<div id="vin"></div><svg id="svg" width="1920" height="1080" viewBox="0 0 1920 1080"></svg><div id="placa"></div><div id="cont"></div><div id="rot"></div><div id="sub"></div><div id="flash"></div><div id="negro"></div>`);
export const $ = id => document.getElementById(id);
export function flecha(x0, y0, x1, y1, k, color = '#ff2a2a') { const cx = (x0 + x1) / 2 + (y1 - y0) * 0.35, cy = (y0 + y1) / 2 - (x1 - x0) * 0.35;
  const d = `M${x0},${y0} Q${cx},${cy} ${x1},${y1}`; const L = 1400; const a = Math.atan2(y1 - cy, x1 - cx);
  return `<path d="${d}" fill="none" stroke="#0b0b0d" stroke-width="30" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}"/><path d="${d}" fill="none" stroke="${color}" stroke-width="18" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}"/>` +
    (k > 0.95 ? `<polygon points="${x1 + Math.cos(a) * 34},${y1 + Math.sin(a) * 34} ${x1 + Math.cos(a + 2.4) * 40},${y1 + Math.sin(a + 2.4) * 40} ${x1 + Math.cos(a - 2.4) * 40},${y1 + Math.sin(a - 2.4) * 40}" fill="${color}" stroke="#0b0b0d" stroke-width="6"/>` : ''); }
export function circulo(x, y, r, k, color = '#ff2a2a') { const L = 2 * Math.PI * r; return `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#0b0b0d" stroke-width="26" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}"/><circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${color}" stroke-width="14" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}"/>`; }
export function proyecta(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; }

// ---------- voz: palabras con tiempos del bloque (desfase de la tarjeta + huecos de gag)
// huecos: [[palabraQueTermina, n.º de aparición, segundos]]: el silencio va DESPUÉS de esa palabra.
export async function voz(nombre, { off = 0, huecos = [] } = {}) {
  const raw = (await (await fetch(`largo_m/voz/${nombre}.words.json`)).json());
  const ws = raw.filter(w => !/^\[.*\]$/.test(w.text));
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
  const cortes = huecos.map(([p, n, s]) => { const c = ws.filter(w => norm(w.text) === norm(p)); if (!c[n - 1]) throw new Error(`hueco: no encuentro «${p}» n.º ${n} en ${nombre}`); return [c[n - 1].end, s]; }).sort((a, b) => a[0] - b[0]);
  const mapa = vt => { let x = vt + off; for (const [c, s] of cortes) if (vt > c) x += s; return x; };   // tiempo de voz → tiempo de bloque
  const W2 = ws.map(w => ({ t: w.text, n: norm(w.text), a: mapa(w.start), b: mapa(w.end) }));
  const fin = W2[W2.length - 1].b;
  // T('palabra', n) = inicio de la n-ésima aparición; Tf = final
  const busca = (p, n = 1) => { const c = W2.filter(w => w.n === norm(p)); if (!c[n - 1]) throw new Error(`no encuentro «${p}» n.º ${n} en ${nombre}`); return c[n - 1]; };
  return { W: W2, fin, off, cortes: cortes.map(([c, s]) => [c + off, s]), T: (p, n) => busca(p, n).a, Tf: (p, n) => busca(p, n).b, mapa };
}
// subtítulos automáticos: golpes de 2-4 palabras, corte en puntuación; clave en amarillo (números y las palabras de CLAVE)
export function subtitulos(V, clave = []) {
  const K = new Set(clave.map(s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')));
  const out = []; let g = [];
  const cierra = () => { if (!g.length) return; out.push({ a: g[0].a, b: g[g.length - 1].b, w: g }); g = []; };
  for (const w of V.W) { g.push(w); const punt = /[.,:;?!…»]$/.test(w.t); const largo = g.map(x => x.t).join(' ').length;
    if ((punt && g.length >= 2) || g.length >= 4 || largo > 22 || (punt && /[.?!…]$/.test(w.t))) cierra(); }
  cierra();
  for (let i = 0; i < out.length; i++) { const nx = out[i + 1]; out[i].b = nx ? Math.min(nx.a, out[i].b + 0.6) : out[i].b + 0.8; }
  return out.map(s => ({ a: s.a, b: s.b, html: s.w.map(w => { const txt = w.t.replace(/[«»"]/g, ''); return (/\d/.test(w.n) || K.has(w.n)) ? `<b>${txt}</b>` : txt; }).join(' ') }));
}

// ---------- tarjeta de número (común a todos los bloques): pergamino, número gigante que entra con humo, título
const TARJ = new THREE.Group(); TARJ.position.set(0, -200, 0); S.add(TARJ);
const TJ = lienzo(6.4, 3.6, 1600); TJ.m.material.transparent = false; TARJ.add(TJ.m);
{ const l = new THREE.PointLight(0xffd8a0, 30, 14, 1.4); l.position.set(-1.5, 1.5, 3); TARJ.add(l); TARJ.add(new THREE.AmbientLight(0xffffff, 0.6)); }
function tarjDib(num, titulo, k) { const kk = num + titulo + k.toFixed(2); if (TJ.k === kk) return; TJ.k = kk; const x = TJ.x; pergamino(x, 1600, 900);
  x.save(); x.globalAlpha = Math.min(1, 0.25 + k * 1.6); x.filter = `blur(${Math.max(0, (1 - k) * 14)}px)`; x.fillStyle = '#1a120a'; x.textAlign = 'center'; x.font = `900 ${num.length > 1 ? 400 : 520}px ${FONT}`; x.fillText(num, 560, 620); x.restore();
  x.globalAlpha = cl((k - 0.3) * 2.5); x.fillStyle = '#9a1a10'; x.textAlign = 'left'; x.font = `900 140px ${FONT}`; x.fillText('N.º ' + num, 860, 360);
  x.fillStyle = '#1a120a'; const lin = titulo.split('\n'); x.font = `900 104px ${FONT}`; const anchoM = Math.max(...lin.map(l => x.measureText(l).width)); x.font = `900 ${Math.min(104, Math.floor(104 * 400 / anchoM))}px ${FONT}`; lin.forEach((l, i) => x.fillText(l, 840, 510 + i * 112)); x.globalAlpha = 1; TJ.t.needsUpdate = true; }
export function tarjeta(num, titulo) { return { set: '__tarj', pone: (t, u) => { tarjDib(num, titulo, eo(cl((u - 0.04) / 0.4))); humo(V3(-1.2, -200 + 0.1, 0.4), V3(0.3, 0.6, 0.1), t, 26, 2.2, 0.9, 0.35 * (1 - u)); },
  cam: u => ({ p: V3(0, -200 + 0.05, lerp(3.9, 3.5, eo(u))), t: V3(0, -200, 0), fov: 40 }), entorno: { env: null, fondo: 0x1a120a, exp: 1.0, bloom: 0.2 } }; }

// ---------- planos y reloj
export const P = []; export function plano(t0, t1, o) { P.push({ t0, t1, ...o }); }
const SETS = {}; export function set(nombre, grupo, entorno) { SETS[nombre] = { grupo, entorno }; S.add(grupo); }
export function reparto(...ps) { for (const p of ps) if (!PERS.includes(p)) PERS.push(p); }
const extrasReset = []; export function alReiniciar(f) { extrasReset.push(f); }
function aplicaEntorno(e) {
  S.environment = e.env ? ENV[e.env] : null; S.environmentIntensity = e.envI ?? 0.6;
  S.background = e.bg ? ENV[e.bg + '_bg'] : new THREE.Color(e.fondo ?? 0x101014); S.fog = e.niebla ? new THREE.Fog(e.niebla[0], e.niebla[1], e.niebla[2]) : null;
  R.toneMappingExposure = e.exp ?? 1.0; bloom.strength = e.bloom ?? 0.25; relleno.intensity = e.relleno ?? 0;
}
let SUBS = [], PLACAS = [];
// ?sinsubs=1 → sin la capa de subtítulos grabados (D-Christian 28-12-2026: van como .srt aparte en YouTube)
const SIN_SUBS = new URLSearchParams(location.search).get('sinsubs') === '1';
export function arranca({ V, clave = [], placas = [], duracion }) {
  SUBS = subtitulos(V, clave); PLACAS = placas; P.sort((a, b) => a.t0 - b.t0);
  function dibuja(tb) {
    const e = P.find(p => tb >= p.t0 && tb < p.t1) || P[P.length - 1];
    let ts = tb; if (e.congela && tb > e.congela[0]) ts = tb < e.congela[1] ? e.congela[0] : tb - (e.congela[1] - e.congela[0]);
    const u = cl((ts - e.t0) / (e.t1 - e.t0)), lt = tb - e.t0;
    TARJ.visible = e.set === '__tarj';
    for (const k in SETS) SETS[k].grupo.visible = k === e.set || (e.tambien || []).includes(k);
    for (const p of PERS) { p.root.visible = false; p.root.rotation.set(0, 0, 0); if (p._s) p.root.scale.setScalar(p._s); if (p.root.parent !== S) S.add(p.root); }
    humoReset(); extrasReset.forEach(f => f()); $('svg').innerHTML = ''; $('negro').style.opacity = 0; $('cont').style.opacity = 0;
    aplicaEntorno(e.entorno || SETS[e.set]?.entorno || {});
    const c = e.cam(u, tb); cam.position.copy(c.p); let fov = c.fov;
    // punch-in en cada remate: e.golpes = [t absolutos]; zoom del 12 % en 4 fotogramas, que se mantiene hasta el corte
    if (e.golpes) { const g = e.golpes.filter(x => x <= tb).length; const ult = e.golpes.filter(x => x <= tb).pop();
      if (g) fov = fov / (1 + (e.punch ?? 0.12) * (g - 1 + backOut(cl((tb - ult) / 0.13)))); } if (!e.fija) { cam.position.x += Math.sin(tb * 1.3) * 0.012; cam.position.y += Math.sin(tb * 1.9) * 0.01; }
    if (c.sacude) { cam.position.x += Math.sin(tb * 47) * c.sacude; cam.position.y += Math.cos(tb * 53) * c.sacude; }
    cam.lookAt(c.t); cam.fov = fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    relleno.position.copy(cam.position).add(V3(0.4, 0.5, 0));
    e.pone(ts, u, tb);
    const r = $('rot');
    if (e.rot && tb >= e.rot[1] && tb < e.rot[2]) { const a = cl((tb - e.rot[1]) / 0.12) * cl((e.rot[2] - tb) / 0.12); r.textContent = e.rot[0]; r.className = e.rot[3] || ''; r.style.fontSize = e.rot[0].length > 18 ? '64px' : '92px'; r.style.opacity = a;
      const cg = e.congela && tb > e.congela[0] && tb < e.congela[1]; r.style.transform = `translateX(-50%) scale(${0.6 + 0.4 * spring((tb - e.rot[1]) * 1.8)}) rotate(${cg ? Math.sin(tb * 60) * 1.5 : 0}deg)`; }
    else r.style.opacity = 0;
    const s = SUBS.find(x => tb >= x.a && tb < x.b), sb = $('sub');
    if (s && !e.sinSub && !SIN_SUBS) { sb.innerHTML = s.html; sb.style.opacity = 1; sb.style.transform = `translateX(-50%) scale(${0.82 + 0.18 * spring((tb - s.a) * 2.2)})`; } else sb.style.opacity = 0;
    const pl = PLACAS.find(x => tb >= x[0] && tb < x[1]), pe = $('placa'); if (pl) { pe.textContent = pl[2]; pe.style.opacity = cl((tb - pl[0]) / 0.2) * cl((pl[1] - tb) / 0.2); } else pe.style.opacity = 0;
    $('flash').style.opacity = (e.flashIn && lt < 0.1) ? 0.9 * (1 - lt / 0.1) : (e.congela && tb > e.congela[0] && tb < e.congela[0] + 0.06 ? 0.5 : 0);
    comp.render(); return e;
  }
  // desenfoque de movimiento: e.mb = [[t0, t1], ...] tramos rápidos → 5 subfotogramas en 1/2 de obturador (180°)
  window.renderAt = function (tb) {
    const e = P.find(p => tb >= p.t0 && tb < p.t1) || P[P.length - 1];
    const mb = e.mb && e.mb.some(([a, b]) => tb >= a && tb < b);
    if (!mb) { MB.style.display = 'none'; dibuja(tb); return; }
    const n = 5, dt = 1 / 30 / 2 / n;
    for (let k = n - 1, i = 1; k >= 0; k--, i++) { dibuja(Math.max(e.t0, tb - k * dt)); MBx.globalAlpha = 1 / i; MBx.drawImage(R.domElement, 0, 0); }
    MBx.globalAlpha = 1; MB.style.display = 'block';
  };
  window.duracion = duracion ?? (V.fin + 0.8);
  window.subs = SUBS; window.planos = P.map(p => [p.t0, p.t1]); window.planosInfo = P.map(p => ({ t0: p.t0, t1: p.t1, set: p.set, rot: p.rot ? [p.rot[0], p.rot[1], p.rot[2], p.rot[3] || ''] : null, flash: !!p.flashIn, congela: p.congela || null })); window.palabras = V.W; window.cortesVoz = V.cortes; window.offVoz = V.off;
  return Promise.all(CARGAS).then(() => { window.ready = true; });
}
