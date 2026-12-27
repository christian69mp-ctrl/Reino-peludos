// PILOTO M · escena de prueba: PRÓLOGO + N.º 3 (enema de humo) de «Los 10 tratamientos médicos más ASQUEROSOS de la historia».
// Guion visual: guiones/PILOTO_M04_guion_visual.md. Sin voz: subtítulos dinámicos (2-4 palabras, clave en amarillo #FFD21A).
// Motor 3D real (three.js), assets CC0 de Poly Haven. window.renderAt(t) dibuja el segundo t.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Jager, POSES, mezclaPose, andar } from './jager.js';

const W = 1920, H = 1080;
const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(1 - x, 3);
const lerp = (a, b, k) => a + (b - a) * k;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const spring = x => x <= 0 ? 0 : 1 - Math.exp(-6 * x) * Math.cos(10 * x);
const hash = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
await document.fonts.load('800 100px "Inter Display"', 'Aá');
const FONT = '"Inter Display", Inter, sans-serif';

// ---------- render
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.0;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(R.domElement);
const S = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(38, W / H, 0.03, 400);
const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.5, 0.55, 0.8); comp.addPass(bloom);
comp.addPass(new OutputPass());

// ---------- assets CC0
const PH = 'assets/ph/';
const pmrem = new THREE.PMREMGenerator(R);
const ENV = {};
for (const h of ['cobblestone_street_night', 'fireplace']) { const x = await new RGBELoader().loadAsync(`${PH}hdri/${h}_2k.hdr`); x.mapping = THREE.EquirectangularReflectionMapping; ENV[h] = pmrem.fromEquirectangular(x).texture; }
const TL = new THREE.TextureLoader(); const CARGAS = [];
function pbr(nombre, rep, extra = {}) {
  const t = (k, srgb) => { const x = TL.load(`${PH}t/${nombre}/${k}.jpg`); CARGAS.push(new Promise(r => { const i = setInterval(() => { if (x.image && x.image.complete !== false && x.image.width) { clearInterval(i); r(); } }, 50); })); x.wrapS = x.wrapT = THREE.RepeatWrapping; x.repeat.set(rep[0] ?? rep, rep[1] ?? rep); if (srgb) x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; return x; };
  return new THREE.MeshStandardMaterial({ map: t('Diffuse', true), normalMap: t('nor_gl'), roughnessMap: t('Rough'), roughness: 1, ...extra });
}
const gl = new GLTFLoader(); const MOD = {};
await Promise.all(['barrel_03', 'wine_barrel_01', 'wooden_crate_01', 'wooden_bucket_01', 'wooden_lantern_01', 'vintage_oil_lamp', 'painted_wooden_table',
  'wooden_candlestick', 'ceramic_pot', 'brass_pot_01', 'metal_office_desk', 'modern_arm_chair_01', 'wooden_bookshelf_worn', 'mantel_clock_01', 'fancy_picture_frame_01', 'wooden_stool_01']
  .map(n => gl.loadAsync(`${PH}m/${n}/${n}_1k.gltf`).then(g => { g.scene.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; } }); MOD[n] = g.scene; })));
function pon(grupo, n, x, y, z, s = 1, ry = 0) { const o = MOD[n].clone(true); o.position.set(x, y, z); o.scale.setScalar(s); o.rotation.y = ry; grupo.add(o); return o; }
function caja(grupo, w, h, d, mat, x, y, z, ry = 0) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; grupo.add(m); return m; }
// cartel de lienzo (textura dibujada) sobre un plano
function lienzo(w, h, px = 1024) {
  const c = document.createElement('canvas'); c.width = px; c.height = Math.round(px * h / w); const x = c.getContext('2d');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, transparent: true }));
  m.receiveShadow = true; return { m, c, x, t, k: null };
}
function pergamino(x, w, h) {
  const g = x.createRadialGradient(w / 2, h / 2, h * 0.1, w / 2, h / 2, w * 0.7); g.addColorStop(0, '#f1dfb4'); g.addColorStop(1, '#b8945c');
  x.fillStyle = g; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(90,60,20,${hash(i) * 0.06})`; x.fillRect(hash(i + 1) * w, hash(i + 2) * h, 2 + hash(i + 3) * 6, 2 + hash(i + 4) * 6); }
}

// ---------- sets (cada uno en su sitio del mundo; se encienden por plano)
const G = {}; for (const k of ['tam', 'fach', 'blanco', 'mesa', 'ofi', 'tarj']) { G[k] = new THREE.Group(); S.add(G[k]); }
const NOCHE = new THREE.Color(0x0b1424);

// ===== TÁMESIS DE NOCHE (origen)
{
  const g = G.tam;
  const adoq = new THREE.Mesh(new THREE.PlaneGeometry(70, 16), pbr('cobblestone_floor_04', [14, 3.2], { color: 0x9a9aa4 }));
  adoq.rotation.x = -Math.PI / 2; adoq.position.set(0, 0, 8); adoq.receiveShadow = true; g.add(adoq);
  const muro = new THREE.Mesh(new THREE.BoxGeometry(70, 1.6, 0.8), pbr('stone_wall_04', [24, 0.6], { color: 0x8a8a90 })); muro.position.set(0, -0.8, -0.4); muro.receiveShadow = true; g.add(muro);
  const pretil = new THREE.Mesh(new THREE.BoxGeometry(70, 0.18, 0.5), pbr('stone_wall_04', [30, 0.2], { color: 0xa0a0a6 })); pretil.position.set(0, 0.09, -0.15); g.add(pretil);
  const agua = new THREE.Mesh(new THREE.PlaneGeometry(260, 90, 1, 1), new THREE.MeshStandardMaterial({ color: 0x0a1626, metalness: 0.6, roughness: 0.28, envMapIntensity: 0.12 }));
  agua.rotation.x = -Math.PI / 2; agua.position.set(0, -1.1, -45); g.add(agua); G.agua = agua;
  // reflejos que tiemblan en el agua (bajo cada farola y ventanas de la otra orilla)
  const refTex = (() => { const c = document.createElement('canvas'); c.width = 64; c.height = 256; const x = c.getContext('2d'); const gr = x.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, 'rgba(255,200,120,0.9)'); gr.addColorStop(1, 'rgba(255,200,120,0)'); x.fillStyle = gr; x.fillRect(16, 0, 32, 256); const t = new THREE.CanvasTexture(c); return t; })();
  G.reflejos = [];
  for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 6), new THREE.MeshBasicMaterial({ map: refTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.55, fog: false }));
    m.rotation.x = -Math.PI / 2; m.position.set(-30 + i * 2.4 + hash(i) * 1.5, -1.09, -4 - hash(i + 9) * 34); m.userData.f = hash(i + 3) * 6; g.add(m); G.reflejos.push(m); }
  // otra orilla: casas con ventanas encendidas y una cúpula
  const ventTex = (w, h, seed) => { const c = document.createElement('canvas'); c.width = 256; c.height = Math.round(256 * h / w); const x = c.getContext('2d'); x.fillStyle = '#05080e'; x.fillRect(0, 0, c.width, c.height);
    for (let yy = 14; yy < c.height - 10; yy += 26) for (let xx = 10; xx < 246; xx += 24) if (hash(seed + xx * 3 + yy * 7) > 0.55) { x.fillStyle = hash(seed + xx + yy) > 0.5 ? '#ffcf7a' : '#ffb04a'; x.fillRect(xx, yy, 10, 14); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  for (let i = 0; i < 22; i++) { const w = 5 + hash(i) * 6, h = 6 + hash(i + 5) * 10; const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 4), new THREE.MeshBasicMaterial({ map: ventTex(w, h, i * 31), fog: true }));
    m.position.set(-60 + i * 5.8, -1 + h / 2, -48 - hash(i + 2) * 6); g.add(m); }
  const cup = new THREE.Mesh(new THREE.SphereGeometry(5, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x0e1622 })); cup.position.set(8, 16, -56); g.add(cup);
  const tam = new THREE.Mesh(new THREE.CylinderGeometry(5.3, 5.3, 6, 24), new THREE.MeshBasicMaterial({ color: 0x0b121c })); tam.position.set(8, 13, -56); g.add(tam);
  // luna
  const luna = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); const gr = x.createRadialGradient(128, 128, 30, 128, 128, 128); gr.addColorStop(0, 'rgba(235,240,255,1)'); gr.addColorStop(0.28, 'rgba(220,230,255,0.95)'); gr.addColorStop(0.32, 'rgba(160,180,230,0.25)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); })(), fog: false, depthWrite: false }));
  luna.scale.setScalar(14); luna.position.set(-24, 30, -70); g.add(luna);
  // farolas de gas: poste de hierro + farol + luz + halo
  const hierro = new THREE.MeshStandardMaterial({ color: 0x15161a, roughness: 0.5, metalness: 0.6 });
  const halo = new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const gr = x.createRadialGradient(64, 64, 2, 64, 64, 64); gr.addColorStop(0, 'rgba(255,214,150,1)'); gr.addColorStop(0.25, 'rgba(255,180,90,0.45)'); gr.addColorStop(1, 'rgba(255,150,60,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true });
  G.luces = [];
  for (const [i, x] of [-14, -7, 10, 17, 24].entries()) {
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.08, 2.9, 10), hierro); p.position.set(x, 1.45, 0.5); p.castShadow = true; g.add(p);
    const f = pon(g, 'wooden_lantern_01', x, 2.9, 0.5, 1.5); const h = new THREE.Sprite(halo.clone()); h.scale.setScalar(1.25); h.material.opacity = 0.35; h.position.set(x, 3.12, 0.5); g.add(h);
    const l = new THREE.PointLight(0xffb36a, 9, 13, 1.7); l.position.set(x, 3.15, 0.55); l.castShadow = i === 1 || i === 2; if (l.castShadow) l.shadow.mapSize.set(1024, 1024); g.add(l); G.luces.push(l);
  }
  // casetas de la sociedad con su maletín
  const tablas = pbr('worn_planks', [1.5, 1.5], { color: 0x9c8264 });
  const tejado = new THREE.MeshStandardMaterial({ color: 0x2a2420, roughness: 0.9 });
  for (const x of [-12, 4, 20]) {
    caja(g, 1.8, 2.3, 1.5, tablas, x, 1.15, 4.6);
    const t = new THREE.Mesh(new THREE.ConeGeometry(1.45, 0.8, 4), tejado); t.position.set(x, 2.7, 4.6); t.rotation.y = Math.PI / 4; t.castShadow = true; g.add(t);
    const c = lienzo(1.4, 0.36, 512); pergamino(c.x, 512, 132); c.x.fillStyle = '#3a2410'; c.x.font = `800 40px ${FONT}`; c.x.textAlign = 'center'; c.x.fillText('AHOGADOS', 256, 80); c.t.needsUpdate = true;
    c.m.position.set(x, 1.95, 3.84); g.add(c.m);
  }
  for (const [x, z, r] of [[-3.2, 2.2, 0.3], [-2.4, 3.0, 1.2], [6.6, 2.5, 0.6], [10, 3.2, 2], [-9, 2.6, 0.1]]) pon(g, 'barrel_03', x, 0, z, 1, r);
  for (const [x, z, r] of [[-4.6, 3.4, 0.4], [7.4, 3.6, -0.3], [13, 2.4, 1.1]]) pon(g, 'wooden_crate_01', x, 0, z, 1, r);
  pon(g, 'wooden_bucket_01', 1.6, 0, 2.9, 1, 0.5);
}
// camilla de madera (se usa en el Támesis y en el plató blanco)
function camilla() {
  const g = new THREE.Group(); const mad = new THREE.MeshStandardMaterial({ color: 0x6a4a30, roughness: 0.8 });
  const tab = new THREE.Mesh(new THREE.BoxGeometry(0.75, 0.07, 2.0), mad); tab.position.y = 0.62; tab.castShadow = tab.receiveShadow = true; g.add(tab);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.6, 0.07), mad); p.position.set(sx * 0.32, 0.3, sz * 0.92); p.castShadow = true; g.add(p); }
  const sab = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.03, 1.7), new THREE.MeshStandardMaterial({ color: 0xe8e2d4, roughness: 0.95 })); sab.position.set(0, 0.67, -0.12); g.add(sab);
  return g;
}
const cam1 = camilla(); cam1.position.set(-0.6, 0, 1.6); cam1.rotation.y = 1.25; G.tam.add(cam1);

// ===== FACHADA GEORGIANA de la sociedad (x = 60)
{
  const g = G.fach; g.position.set(60, 0, 0);
  const adoq = new THREE.Mesh(new THREE.PlaneGeometry(30, 16), pbr('cobblestone_floor_04', [6, 3.2], { color: 0x9a9aa4 })); adoq.rotation.x = -Math.PI / 2; adoq.position.z = 6; adoq.receiveShadow = true; g.add(adoq);
  const lad = pbr('red_brick_03', [5, 3.4], { color: 0xb09080 });
  const pared = new THREE.Mesh(new THREE.BoxGeometry(18, 11, 0.6), lad); pared.position.set(0, 5.5, -0.3); pared.receiveShadow = true; g.add(pared);
  const piedra = new THREE.MeshStandardMaterial({ color: 0xd8d0c0, roughness: 0.8 });
  const vidrio = new THREE.MeshStandardMaterial({ color: 0x221a10, emissive: 0xffb860, emissiveIntensity: 1.3, roughness: 0.3 });
  for (const yy of [3.1, 6.6]) for (const xx of [-6, -2.6, 2.6, 6]) { caja(g, 1.3, 2.0, 0.1, vidrio, xx, yy, 0.02); caja(g, 1.6, 0.18, 0.3, piedra, xx, yy - 1.1, 0.1); for (const d of [-0.33, 0.33]) caja(g, 0.06, 2.0, 0.14, piedra, xx + d, yy, 0.06); caja(g, 1.3, 0.06, 0.14, piedra, xx, yy, 0.06); }
  caja(g, 1.6, 2.6, 0.12, new THREE.MeshStandardMaterial({ color: 0x14261c, roughness: 0.5 }), 0, 1.3, 0.04);   // puerta verde oscura
  caja(g, 2.4, 0.3, 0.5, piedra, 0, 2.8, 0.2); caja(g, 2.6, 0.2, 1.2, piedra, 0, 0.1, 0.6);
  const c = lienzo(7.6, 1.2, 1600); G.letrero = c;
  const dib = (real) => { const x = c.x, w = 1600, h = 252; const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#1c1a16'); gr.addColorStop(1, '#0c0b09'); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    x.strokeStyle = '#d6a640'; x.lineWidth = 10; x.strokeRect(12, 12, w - 24, h - 24); x.fillStyle = '#e8bd55'; x.textAlign = 'center';
    x.font = `800 62px ${FONT}`; x.fillText((real ? 'REAL ' : '') + 'SOCIEDAD PARA LA RECUPERACIÓN', w / 2, 108); x.fillText('DE PERSONAS AHOGADAS', w / 2, 188); c.t.needsUpdate = true; };
  dib(false); G.letreroDib = dib; c.m.position.set(0, 9.3, 0.04); g.add(c.m);
  const corona = new THREE.Group(); const oro = new THREE.MeshStandardMaterial({ color: 0xffc23a, metalness: 1, roughness: 0.25, emissive: 0x3a2200 });
  const aro = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.66, 0.34, 32, 1, true), oro); aro.material.side = THREE.DoubleSide; corona.add(aro);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; const p = new THREE.Mesh(new THREE.ConeGeometry(0.11, 0.42, 8), oro); p.position.set(Math.cos(a) * 0.62, 0.36, Math.sin(a) * 0.62); corona.add(p);
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), new THREE.MeshStandardMaterial({ color: 0xd8203a, roughness: 0.2 })); b.position.set(Math.cos(a) * 0.64, 0.02, Math.sin(a) * 0.64); corona.add(b); }
  corona.rotation.x = 0.25; g.add(corona); G.corona = corona;
  const l = new THREE.PointLight(0xffb36a, 14, 16, 1.6); l.position.set(-4, 4, 3); l.castShadow = true; g.add(l);
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.08, 2.9, 10), new THREE.MeshStandardMaterial({ color: 0x15161a, metalness: 0.6, roughness: 0.5 })); p.position.set(-4, 1.45, 2.6); g.add(p); pon(g, 'wooden_lantern_01', -4, 2.9, 2.6, 1.5);
}

// ===== PLATÓ BLANCO del «paciente» (x = -60)
{
  const g = G.blanco; g.position.set(-60, 0, 0);
  const fondo = new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), new THREE.MeshStandardMaterial({ color: 0xf2f0ec, side: THREE.BackSide, roughness: 1 })); g.add(fondo);
  const suelo = new THREE.Mesh(new THREE.CircleGeometry(30, 40), new THREE.MeshStandardMaterial({ color: 0xeeeae4, roughness: 0.9 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const cb = camilla(); cb.rotation.y = Math.PI / 2; g.add(cb);
  const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(4, 8, 6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.target.position.set(0, 0, 0); g.add(key); g.add(key.target);
  // cartas de la cuenta atrás (10 → 2 y el 1 escondido)
  G.cartas = [];
  for (let i = 0; i < 10; i++) { const n = 10 - i; const c = lienzo(0.9, 1.3, 360);
    const x = c.x; x.fillStyle = n === 1 ? '#1a1206' : '#141418'; x.fillRect(0, 0, 360, 520); x.strokeStyle = n === 1 ? '#ffd21a' : '#f2f2f2'; x.lineWidth = 14; x.strokeRect(14, 14, 332, 492);
    x.fillStyle = n === 1 ? '#ffd21a' : '#f2f2f2'; x.textAlign = 'center'; x.font = `900 ${n === 1 ? 230 : 200}px ${FONT}`; x.fillText(n === 1 ? '?' : String(n), 180, 330);
    x.font = `800 44px ${FONT}`; x.fillText(n === 1 ? 'N.º 1' : 'N.º ' + n, 180, 440); c.t.needsUpdate = true;
    const a = lerp(-1.05, 1.05, i / 9); c.m.position.set(Math.sin(a) * 3.4, 1.9 + Math.cos(a * 1.6) * 0.35, -2.4 - Math.cos(a) * 0.6); c.m.rotation.y = -a * 0.7;
    c.m.material.emissive = new THREE.Color(n === 1 ? 0x553a00 : 0x000000); g.add(c.m); G.cartas.push(c.m); }
}

// ===== MESA DE BOTICA: libros, tarro «MUMIA», calendario (x = -120)
{
  const g = G.mesa; g.position.set(-120, 0, 0);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), pbr('old_wood_floor', 3, { color: 0x8a7060 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('white_plaster_02', 2, { color: 0xc8b8a0 });
  const pared = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), yeso); pared.position.set(0, 3, -2.2); pared.receiveShadow = true; g.add(pared);
  pon(g, 'painted_wooden_table', 0, 0, 0, 1); pon(g, 'wooden_bookshelf_worn', -3.4, 0, -1.9, 1);
  pon(g, 'wooden_candlestick', 0.85, 0.96, -0.25, 1.4); pon(g, 'vintage_oil_lamp', -0.95, 0.96, -0.3, 0.8);
  const vela = new THREE.PointLight(0xffa24a, 6, 8, 1.6); vela.position.set(0.85, 1.4, -0.1); vela.castShadow = true; g.add(vela); G.vela = vela;
  const llama = new THREE.Sprite(new THREE.SpriteMaterial({ color: 0xffc060, blending: THREE.AdditiveBlending, depthWrite: false })); llama.scale.set(0.05, 0.09, 1); llama.position.set(0.85, 1.29, -0.25); g.add(llama);
  const fill = new THREE.DirectionalLight(0xffe0c0, 1.2); fill.position.set(2, 5, 4); fill.castShadow = true; fill.target.position.set(0, 1, 0); g.add(fill); g.add(fill.target);
  // libros: cada uno, tapa que se abre
  G.libros = [];
  const cuero = [0x5a1e18, 0x1e3a28, 0x2a2440, 0x6a4a1e];
  for (let i = 0; i < 4; i++) { const L = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: cuero[i], roughness: 0.6 }); const pag = new THREE.MeshStandardMaterial({ color: 0xeee0c0, roughness: 0.9 });
    const base = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.06, 0.46), pag); base.castShadow = true; L.add(base);
    const tapaB = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.012, 0.47), m); tapaB.position.y = -0.035; L.add(tapaB);
    const bis = new THREE.Group(); bis.position.set(-0.175, 0.035, 0); L.add(bis); const tapa = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.012, 0.47), m); tapa.position.x = 0.175; tapa.castShadow = true; bis.add(tapa);
    L.position.set(-0.45 + i * 0.05, 1.0 + i * 0.075, 0.1 - i * 0.02); L.rotation.y = (hash(i) - 0.5) * 0.4; L.userData.bis = bis; g.add(L); G.libros.push(L); }
  // tarro de botica con etiqueta MUMIA
  const tarro = new THREE.Group(); tarro.position.set(0.35, 0.96, 0.15); g.add(tarro); G.tarro = tarro;
  const cer = new THREE.MeshStandardMaterial({ color: 0xe8e2d2, roughness: 0.35 });
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.14, 0.38, 32), cer); cuerpo.position.y = 0.19; cuerpo.castShadow = true; tarro.add(cuerpo);
  const tapaT = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.05, 32), new THREE.MeshStandardMaterial({ color: 0x1e3a6a, roughness: 0.4 })); tapaT.position.y = 0.41; tarro.add(tapaT); G.tapaT = tapaT;
  const et = lienzo(0.24, 0.12, 512); const ex = et.x; ex.fillStyle = '#f4ecd6'; ex.fillRect(0, 0, 512, 256); ex.strokeStyle = '#1e3a6a'; ex.lineWidth = 16; ex.strokeRect(10, 10, 492, 236); ex.fillStyle = '#1e3a6a'; ex.textAlign = 'center'; ex.font = `900 112px ${FONT}`; ex.fillText('MUMIA', 256, 168); et.t.needsUpdate = true;
  et.m.geometry = new THREE.CylinderGeometry(0.161, 0.151, 0.13, 32, 1, true, -0.6, 1.2); et.m.position.y = 0.2; tarro.add(et.m);
  const cuchara = new THREE.Group(); const plata = new THREE.MeshStandardMaterial({ color: 0xd8d8e0, metalness: 1, roughness: 0.2 });
  const mango = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.01, 0.3, 8), plata); mango.position.y = 0.15; cuchara.add(mango);
  const conc = new THREE.Mesh(new THREE.SphereGeometry(0.035, 12, 8, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), plata); conc.scale.set(1, 0.5, 1.4); cuchara.add(conc); g.add(cuchara); G.cuchara = cuchara;
  // mano de momia (vendas)
  const vend = (() => { const c = document.createElement('canvas'); c.width = 128; c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#d8c8a0'; x.fillRect(0, 0, 128, 128); for (let i = 0; i < 12; i++) { x.strokeStyle = `rgba(120,96,60,${0.25 + hash(i) * 0.3})`; x.lineWidth = 3; x.beginPath(); x.moveTo(0, i * 11 + hash(i) * 6); x.lineTo(128, i * 11 + 10); x.stroke(); } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 3); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const vMat = new THREE.MeshStandardMaterial({ map: vend, roughness: 0.95 }); G.vMat = vMat;
  const manoM = new THREE.Group(); const brazoM = new THREE.Mesh(new THREE.CapsuleGeometry(0.045, 0.3, 6, 12), vMat); brazoM.position.y = 0.15; manoM.add(brazoM);
  for (let i = 0; i < 4; i++) { const d = new THREE.Mesh(new THREE.CapsuleGeometry(0.013, 0.07, 4, 8), vMat); d.position.set(-0.03 + i * 0.02, 0.36, 0.01); d.rotation.z = (i - 1.5) * 0.15; manoM.add(d); }
  manoM.position.set(0.58, 0.96, -0.05); g.add(manoM); G.manoM = manoM;
  // calendario de pared
  const cal = lienzo(0.9, 1.15, 600); cal.m.position.set(2.2, 2.1, -2.18); g.add(cal.m); G.cal = cal;
  G.calDib = (anio, hoja) => { if (cal.k === anio) return; cal.k = anio; const x = cal.x; x.fillStyle = '#f4efe2'; x.fillRect(0, 0, 600, 766); x.fillStyle = '#8a1a1a'; x.fillRect(0, 0, 600, 150);
    x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `800 70px ${FONT}`; x.fillText('ENERO', 300, 104); x.fillStyle = '#1a1a1a'; x.font = `900 210px ${FONT}`; x.fillText(String(anio), 300, 430);
    x.font = `600 34px ${FONT}`; for (let r = 0; r < 4; r++) for (let d = 0; d < 7; d++) x.fillText(String(r * 7 + d + 1), 70 + d * 77, 530 + r * 60); cal.t.needsUpdate = true; };
  const hojaMat = new THREE.MeshStandardMaterial({ color: 0xf4efe2, roughness: 0.9, side: THREE.DoubleSide });
  G.hojas = []; for (let i = 0; i < 14; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.85, 0.75), hojaMat); g.add(m); G.hojas.push(m); }
  pon(g, 'mantel_clock_01', 2.6, 0.96, -0.6, 1.4);
}

// ===== OFICINA DE HOY (x = 120)
{
  const g = G.ofi; g.position.set(120, 0, 0);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(16, 16), pbr('herringbone_parquet', 4, { color: 0xb09880 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('grey_plaster', 3, { color: 0xd8dce2 });
  const p1 = new THREE.Mesh(new THREE.PlaneGeometry(16, 5), yeso); p1.position.set(0, 2.5, -3); g.add(p1);
  const p2 = new THREE.Mesh(new THREE.PlaneGeometry(16, 5), yeso); p2.position.set(-4, 2.5, 0); p2.rotation.y = Math.PI / 2; g.add(p2);
  const ventana = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.2), new THREE.MeshBasicMaterial({ color: 0xcfe4ff })); ventana.position.set(1.2, 2.0, -2.98); g.add(ventana);
  pon(g, 'metal_office_desk', 0.4, 0, -1.2, 1, 0); pon(g, 'modern_arm_chair_01', 0.4, 0, -2.1, 1, 0);
  pon(g, 'fancy_picture_frame_01', -2.0, 1.6, -2.97, 1.4);
  const panel = new THREE.RectAreaLight ? null : null;
  const luz = new THREE.DirectionalLight(0xffffff, 2.6); luz.position.set(3, 6, 5); luz.castShadow = true; luz.shadow.mapSize.set(2048, 2048); luz.target.position.set(0, 1, -1); g.add(luz); g.add(luz.target);
  const hem = new THREE.HemisphereLight(0xeaf2ff, 0x6a5a4a, 0.8); g.add(hem);
}

// ===== TARJETAS de puesto (x = 0, y = -60): pergamino con número de humo
{
  const g = G.tarj; g.position.set(0, -60, 0);
  const c = lienzo(6.4, 3.6, 1600); pergamino(c.x, 1600, 900); c.t.needsUpdate = true; c.m.position.set(0, 0, 0); g.add(c.m); G.tarjFondo = c;
  const l = new THREE.PointLight(0xffd8a0, 30, 14, 1.4); l.position.set(-1.5, 1.5, 3); g.add(l); g.add(new THREE.AmbientLight(0xffffff, 0.6));
}

// ---------- humo (sprites reutilizables)
const humoTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  for (let i = 0; i < 9; i++) { const cx = 64 + (hash(i) - 0.5) * 50, cy = 64 + (hash(i + 4) - 0.5) * 50, r = 22 + hash(i + 8) * 26; const g = x.createRadialGradient(cx, cy, 2, cx, cy, r);
    g.addColorStop(0, 'rgba(255,255,255,0.32)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); }
  return new THREE.CanvasTexture(c); })();
const HUMO = []; for (let i = 0; i < 90; i++) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: humoTex, transparent: true, depthWrite: false, color: 0x7c7e86 })); m.visible = false; S.add(m); HUMO.push(m); }
let humoI = 0;
const DBG = new URLSearchParams(location.search);
function humo(origen, dir, t, n, vida, tam, opac = 0.5, semilla = 0) {   // emisor determinista: n partículas en vuelo
  if (DBG.has('nohumo')) return;
  for (let k = 0; k < n; k++) { const m = HUMO[humoI++ % HUMO.length]; const f = ((k / n + t / vida + hash(k + semilla) * 0.13) % 1);
    m.visible = true; m.position.set(origen.x + dir.x * f * 1.4 + Math.sin(k * 3.1 + t * 1.7) * 0.06 * (1 + f * 4), origen.y + dir.y * f * 1.4 + f * f * 0.5, origen.z + dir.z * f * 1.4 + Math.cos(k * 2.3 + t) * 0.06 * (1 + f * 4));
    m.scale.setScalar(tam * (0.3 + f * 1.8)); m.material.opacity = opac * Math.sin(Math.PI * Math.min(1, f * 1.15)); m.material.rotation = k + t * 0.3; }
}
// nube de humo «de tebeo»: bolas que crecen y se mueven (se lee mucho mejor que partículas sueltas)
const NUBE = new THREE.Group(); NUBE.visible = false; S.add(NUBE);
const nubeMat = new THREE.MeshStandardMaterial({ color: 0x9c9e98, roughness: 1, emissive: 0x18191a, flatShading: false });
for (let i = 0; i < 14; i++) { const a = i * 2.39996, r = 0.25 + 0.55 * Math.sqrt(i / 14), m = new THREE.Mesh(new THREE.IcosahedronGeometry(0.42 + hash(i) * 0.25, 3), nubeMat);
  m.userData.b = V3(Math.cos(a) * r, (hash(i + 3) - 0.3) * 0.7 + i * 0.03, Math.sin(a) * r * 0.6); m.castShadow = false; NUBE.add(m); }
function nube(pos, k, t) { NUBE.visible = k > 0; if (!NUBE.visible) return; NUBE.position.copy(pos); NUBE.scale.setScalar(Math.max(0.01, k));
  NUBE.children.forEach((m, i) => { const b = m.userData.b; m.position.set(b.x + Math.sin(t * 1.3 + i) * 0.05, b.y + Math.sin(t * 1.7 + i * 2) * 0.05 + k * 0.15, b.z); m.scale.setScalar(1 + 0.06 * Math.sin(t * 2.1 + i)); }); }
function humoReset() { NUBE.visible = false; HUMO.forEach(m => m.visible = false); humoI = 0; }

// ---------- gotas (Jager empapado)
const gotaMat = new THREE.MeshBasicMaterial({ color: 0xbfd8ff, transparent: true, opacity: 0.8 });
const GOTAS = []; for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.012, 6, 4), gotaMat); m.scale.y = 2.2; m.visible = false; S.add(m); GOTAS.push(m); }
// gaviotas
const gavMat = new THREE.MeshBasicMaterial({ color: 0xe8e8ee, side: THREE.DoubleSide });
const GAV = []; for (let i = 0; i < 6; i++) { const g = new THREE.Group(); for (const s of [-1, 1]) { const a = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.08), gavMat); a.position.x = s * 0.17; g.add(a); g.userData[s] = a; } g.visible = false; S.add(g); GAV.push(g); }

// ---------- personajes
const J = new Jager(); J.root.scale.setScalar(0.74); S.add(J.root);
function recolor(P, { chaqueta, calzon, medias = 0xf2f2f2, zapato = 0x111111, pelo = 0xf4f4f0 }) {
  const mc = new THREE.MeshStandardMaterial({ color: chaqueta, roughness: 0.75 }), mz = new THREE.MeshStandardMaterial({ color: calzon, roughness: 0.8 });
  P.root.traverse(o => { if (!o.isMesh || !o.material || !o.material.color) return; const m = o.material, hx = m.color.getHex();
    if (m.map && !m.transparent && o.parent === P.tronco) o.material = mc;            // camiseta → casaca
    else if (m.map && !m.transparent) o.material = mz;                                 // pantalón → calzón
    else if (hx === 0x141418) o.material = mc;
    else if (hx === 0xf4f4f4 || hx === 0xd8202a) o.material = new THREE.MeshStandardMaterial({ color: zapato, roughness: 0.4 });
    else if (hx === 0xf6f6f6 || hx === 0x9a9aa2 || hx === 0xf2f2f2) o.material = new THREE.MeshStandardMaterial({ color: medias, roughness: 0.8 });
    else if (hx === 0x5a3519 || hx === 0xe0b55a) o.material = new THREE.MeshStandardMaterial({ color: pelo, roughness: 0.85 }); });
  return P;
}
// médico georgiano: casaca granate con botones dorados, peluca empolvada con rizos laterales y coleta
const DOC = recolor(new Jager(), { chaqueta: 0x6a1a22, calzon: 0xd8c8a4, medias: 0xf0ece0 }); DOC.root.scale.setScalar(0.78); S.add(DOC.root);
{ const blanco = new THREE.MeshStandardMaterial({ color: 0xf4f2ec, roughness: 0.9 });
  for (const s of [-1, 1]) for (const k of [0, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.04, 8, 16), blanco); r.position.set(s * 0.29, -0.02 - k * 0.11, -0.02); r.rotation.y = Math.PI / 2; DOC.cabeza.add(r); }
  const col = new THREE.Mesh(new THREE.CapsuleGeometry(0.05, 0.22, 4, 8), blanco); col.position.set(0, -0.2, -0.3); DOC.cabeza.add(col);
  const lazo = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.02, 6, 12), new THREE.MeshStandardMaterial({ color: 0x111111 })); lazo.position.set(0, -0.1, -0.33); DOC.cabeza.add(lazo);
  const oro = new THREE.MeshStandardMaterial({ color: 0xffc23a, metalness: 1, roughness: 0.3 });
  for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.016, 8, 6), oro); b.position.set(0.04, 0.2 + i * 0.1, 0.16); DOC.tronco.add(b); }
  const chorrera = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.16, 10), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.9 })); chorrera.position.set(0, 0.6, 0.15); chorrera.rotation.x = Math.PI; DOC.tronco.add(chorrera); }
// jefe de oficina (hoy): traje gris, corbata
const JEFE = recolor(new Jager(), { chaqueta: 0x3a4250, calzon: 0x3a4250, medias: 0x222222, zapato: 0x1a1a1a, pelo: 0x2a1c12 }); JEFE.root.scale.setScalar(0.78); S.add(JEFE.root);
{ const corb = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.26, 0.02), new THREE.MeshStandardMaterial({ color: 0xb02030 })); corb.position.set(0, 0.5, 0.155); JEFE.tronco.add(corb); }

// ---------- utilería
const madera = new THREE.MeshStandardMaterial({ color: 0x7a5232, roughness: 0.7 });
const laton = new THREE.MeshStandardMaterial({ color: 0xd8a850, metalness: 1, roughness: 0.3 });
function fuelle() {   // fuelle de mano: dos palas de madera, cuero en acordeón y boquilla de latón
  const g = new THREE.Group(); const sh = new THREE.Shape(); sh.moveTo(0, 0.0); sh.quadraticCurveTo(0.2, 0.02, 0.17, 0.26); sh.quadraticCurveTo(0, 0.38, -0.17, 0.26); sh.quadraticCurveTo(-0.2, 0.02, 0, 0);
  const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.02, bevelEnabled: false }); geo.rotateX(-Math.PI / 2);
  const inf = new THREE.Mesh(geo, madera); inf.castShadow = true; g.add(inf);
  const bis = new THREE.Group(); g.add(bis); const sup = new THREE.Mesh(geo, madera); sup.position.y = 0.02; sup.castShadow = true; bis.add(sup);
  const cuero = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.08, 18, 3), new THREE.MeshStandardMaterial({ color: 0x3a2214, roughness: 0.6 })); cuero.position.set(0, 0.05, -0.17); g.add(cuero);
  const boq = new THREE.Mesh(new THREE.ConeGeometry(0.025, 0.28, 10), laton); boq.rotation.x = -Math.PI / 2; boq.position.set(0, 0.02, 0.14); g.add(boq);
  for (const s of [-1, 1]) { const asa = new THREE.Mesh(new THREE.TorusGeometry(0.04, 0.012, 6, 12), madera); asa.position.set(s * 0.06, 0.02, -0.42); g.add(asa); }
  g.userData = { bis, cuero, boq }; return g;
}
const F1 = fuelle(); F1.scale.setScalar(1.4); S.add(F1);
const pipa = new THREE.Group(); { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.025, 0.06, 12), madera); pipa.add(c); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.007, 0.22, 6), madera); b.rotation.z = Math.PI / 2; b.position.set(0.11, -0.02, 0); pipa.add(b);
  const brasa = new THREE.Mesh(new THREE.CircleGeometry(0.028, 12), new THREE.MeshBasicMaterial({ color: 0xff7a20 })); brasa.rotation.x = -Math.PI / 2; brasa.position.y = 0.031; pipa.add(brasa); pipa.userData.brasa = brasa; } S.add(pipa);
// maletín del kit (se abre): fuelle, tubo, tabaco
const KIT = new THREE.Group(); S.add(KIT);
{ const caoba = new THREE.MeshStandardMaterial({ color: 0x5a2a16, roughness: 0.45 }), terc = new THREE.MeshStandardMaterial({ color: 0x5a1020, roughness: 0.9 });
  const base = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.12, 0.55), caoba); base.position.y = 0.06; base.castShadow = true; KIT.add(base);
  const fondo = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.02, 0.49), terc); fondo.position.y = 0.11; KIT.add(fondo);
  const bis = new THREE.Group(); bis.position.set(0, 0.12, -0.275); KIT.add(bis); const tapa = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.08, 0.55), caoba); tapa.position.set(0, 0.04, 0.275); tapa.castShadow = true; bis.add(tapa);
  const terc2 = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.01, 0.49), terc); terc2.position.set(0, -0.001, 0.275); bis.add(terc2);
  const f = fuelle(); f.scale.setScalar(0.9); f.position.set(-0.18, 0.12, 0.02); f.rotation.y = Math.PI / 2; KIT.add(f);
  const tubo = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.012, 8, 24, Math.PI * 1.6), laton); tubo.rotation.x = -Math.PI / 2; tubo.position.set(0.2, 0.13, -0.08); KIT.add(tubo);
  const p = pipa.clone(true); p.position.set(0.24, 0.14, 0.14); KIT.add(p);
  const tab = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.05, 16), new THREE.MeshStandardMaterial({ color: 0x6a4020, roughness: 0.9 })); tab.position.set(0.32, 0.14, -0.14); KIT.add(tab);
  KIT.userData.bis = bis; }
// panfleto de 1795
const PANF = lienzo(1.2, 1.6, 900); S.add(PANF.m);
function panfDib(sello, tacha) {
  const k = sello.toFixed(2) + tacha.toFixed(2); if (PANF.k === k) return; PANF.k = k; const x = PANF.x, w = 900, h = 1200; pergamino(x, w, h);
  x.fillStyle = '#2a1a0c'; x.textAlign = 'center'; x.font = `700 46px Georgia, serif`; x.fillText('REPORTS', w / 2, 120); x.font = `italic 34px Georgia, serif`;
  ['of the', 'HUMANE SOCIETY,', 'Instituted in the Year 1774,', 'for the Recovery of Persons', 'apparently Drowned.'].forEach((s, i) => x.fillText(s, w / 2, 190 + i * 56));
  x.font = `700 60px Georgia, serif`; x.fillText('LONDON', w / 2, 560); x.font = `700 74px Georgia, serif`; x.fillText('M.DCC.XCV', w / 2, 650);
  x.strokeStyle = '#2a1a0c'; x.lineWidth = 3; x.beginPath(); x.moveTo(140, 700); x.lineTo(760, 700); x.stroke();
  for (let i = 0; i < 6; i++) { x.fillStyle = 'rgba(42,26,12,0.55)'; x.fillRect(160, 760 + i * 52, 580 - hash(i) * 120, 14); }
  if (sello > 0) { x.save(); x.translate(w / 2, 880); x.rotate(-0.18); x.scale(lerp(2.2, 1, sello), lerp(2.2, 1, sello)); x.globalAlpha = Math.min(1, sello * 1.5);
    x.strokeStyle = '#1a6a2a'; x.lineWidth = 12; x.strokeRect(-330, -70, 660, 140); x.fillStyle = '#1a6a2a'; x.font = `900 92px ${FONT}`; x.fillText('EFICACÍSIMO', 0, 34); x.restore(); }
  if (tacha > 0) { x.strokeStyle = '#e01a1a'; x.lineWidth = 34; x.lineCap = 'round'; x.beginPath(); x.moveTo(90, 90); x.lineTo(lerp(90, 810, Math.min(1, tacha * 2)), lerp(90, 1110, Math.min(1, tacha * 2))); x.stroke();
    if (tacha > 0.5) { x.beginPath(); x.moveTo(810, 90); x.lineTo(lerp(810, 90, (tacha - 0.5) * 2), lerp(90, 1110, (tacha - 0.5) * 2)); x.stroke(); } }
  PANF.t.needsUpdate = true;
}
// número «3» de humo para la tarjeta
const TRES = lienzo(4, 2.4, 1400); G.tarj.add(TRES.m); TRES.m.position.z = 0.05; TRES.m.material.transparent = true;
function tresDib(k) { const kk = k.toFixed(2); if (TRES.k === kk) return; TRES.k = kk; const x = TRES.x; x.clearRect(0, 0, 1400, 840);
  x.save(); x.globalAlpha = Math.min(1, 0.25 + k * 1.6); x.filter = `blur(${Math.max(0, (1 - k) * 14)}px)`; x.fillStyle = '#1a120a'; x.textAlign = 'center'; x.font = `900 520px ${FONT}`; x.fillText('3', 420, 600); x.restore();
  x.globalAlpha = cl((k - 0.3) * 2.5); x.fillStyle = '#9a1a10'; x.textAlign = 'left'; x.font = `900 140px ${FONT}`; x.fillText('N.º 3', 690, 340); x.fillStyle = '#1a120a'; x.font = `900 120px ${FONT}`; x.fillText('EL ENEMA', 690, 500); x.fillText('DE HUMO', 690, 640); x.globalAlpha = 1; TRES.t.needsUpdate = true; }

// ---------- animación: capa de vida en los tres personajes + transiciones con anticipación y rebote
[J, DOC, JEFE].forEach((P, i) => { P.vivo = true; P.semilla = i * 3.1 + 1; });
const backOut = x => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2);
const tr = (u, u0, d, A, B) => mezclaPose(A, B, backOut(cl((u - u0) / d)));

// ---------- HTML (rótulos, subtítulos, placa, fuente, flechas)
const rot = document.getElementById('rot'), sub = document.getElementById('sub'), placa = document.getElementById('placa'), fuente = document.getElementById('fuente');
const flash = document.getElementById('flash'), negro = document.getElementById('negro'), svg = document.getElementById('svg');
// subtítulos (el texto del guion en golpes de 2-4 palabras; *clave* en amarillo)
const SUBS = [
  [0.1, 1.1, 'Si en *1780*'], [1.1, 2.0, 'te caías al Támesis…'], [2.2, 3.6, 'esto te salvaba'], [3.6, 4.9, 'la *vida*.'], [5.0, 7.6, 'Sí. Por *ahí*.'],
  [8.0, 9.3, 'Hoy eres'], [9.3, 10.6, 'el *paciente*'], [10.6, 12.0, 'de 10 tratamientos'], [12.1, 13.4, 'todos *reales*,'], [13.4, 15.6, 'todos con *fuente*.'],
  [16.3, 17.6, 'Y el número uno…'], [17.6, 19.6, 'te lo *comías*.'], [20.0, 21.4, 'Y no en la Edad Media:'], [21.4, 23.8, 'en *1924*.'],
  [24.2, 25.6, 'Agárrate,'], [25.6, 27.6, 'empezamos *suave*.'], [28.2, 30.8, 'Bueno… *suave*.'],
  [35.2, 36.6, '¿Te acuerdas'], [36.6, 38.6, 'del *principio*?'],
  [39.2, 40.7, 'En *1774*'], [40.7, 42.3, 'nace en Londres'], [42.3, 44.7, 'una sociedad para *ahogados*'], [45.2, 47.0, 'que acabará siendo'], [47.0, 49.6, '*real*.'],
  [50.2, 51.8, 'Y pone junto al Támesis'], [51.8, 55.6, 'kits de *emergencia*.'], [56.2, 57.8, '¿Qué había dentro?'], [57.8, 59.6, 'Un *fuelle*…'], [59.6, 61.7, '…y *tabaco*.'],
  [66.2, 67.8, 'La idea: calentarte'], [67.8, 69.4, 'y *«estimularte»*…'], [69.4, 71.8, 'metiéndote el humo'], [72.4, 76.6, 'por el sitio que *no te imaginas*.'],
  [81.2, 82.8, 'Para algunos médicos'], [82.8, 85.0, 'era de lo más *eficaz*.'], [85.0, 87.6, 'Hoy:'], [88.2, 92.6, 'ninguna *prueba*.'],
  [93.3, 95.0, 'Se dice que de ahí viene'], [95.0, 97.4, '«soplar *humo*'], [97.4, 99.0, 'por el *culo*».'], [99.0, 100.2, 'No está *demostrado*.'], [100.3, 103.6, '¿Cuál te harías?'],
];
function pintaSub(tb) { const s = SUBS.find(x => tb >= x[0] && tb < x[1]); if (!s) { sub.style.opacity = 0; return; }
  const lt = tb - s[0]; sub.innerHTML = s[2].replace(/\*(.+?)\*/g, '<b>$1</b>'); sub.style.opacity = 1;
  sub.style.transform = `translateX(-50%) scale(${0.82 + 0.18 * spring(lt * 2.2)})`; }
const PLACAS = [[2.0, 5.0, 'LONDRES · 1780'], [39.0, 45.0, 'LONDRES · 1774'], [81.0, 85.0, 'INFORME · 1795'], [93.0, 99.0, 'HOY']];
const FUENTES = [[39.5, 44.5, 'Fuente: Royal Humane Society (fundada en 1774) · RCP London'], [56.0, 61.0, 'Fuente: kit de reanimación con tabaco, 1785 · Science Museum Group'], [81.5, 87.0, 'Fuente: informes de la Humane Society, 1795 (T. Cogan)']];
function pintaFranja(lista, el, tb) { const s = lista.find(x => tb >= x[0] && tb < x[1]); if (!s) { el.style.opacity = 0; return; } el.textContent = s[2]; el.style.opacity = cl((tb - s[0]) / 0.2) * cl((s[1] - tb) / 0.2); el.style.transform = `translateX(${(1 - eo((tb - s[0]) / 0.3)) * -40}px)`; }
function flecha(x0, y0, x1, y1, k, color = '#ff2a2a') { const cx = (x0 + x1) / 2 + (y1 - y0) * 0.35, cy = (y0 + y1) / 2 - (x1 - x0) * 0.35;
  const d = `M${x0},${y0} Q${cx},${cy} ${x1},${y1}`; const L = 1400; const a = Math.atan2(y1 - cy, x1 - cx);
  return `<path d="${d}" fill="none" stroke="#0b0b0d" stroke-width="30" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}"/><path d="${d}" fill="none" stroke="${color}" stroke-width="18" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}"/>` +
    (k > 0.95 ? `<polygon points="${x1 + Math.cos(a) * 34},${y1 + Math.sin(a) * 34} ${x1 + Math.cos(a + 2.4) * 40},${y1 + Math.sin(a + 2.4) * 40} ${x1 + Math.cos(a - 2.4) * 40},${y1 + Math.sin(a - 2.4) * 40}" fill="${color}" stroke="#0b0b0d" stroke-width="6"/>` : ''); }
function circulo(x, y, r, k, color = '#ff2a2a') { const L = 2 * Math.PI * r; return `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#0b0b0d" stroke-width="26" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}" transform="rotate(-90 ${x} ${y})"/><circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${color}" stroke-width="14" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - k)}" transform="rotate(-90 ${x} ${y})"/>`; }
function proyecta(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; }

// ---------- PLANOS
const P = []; function plano(t0, t1, o) { P.push({ t0, t1, ...o }); }
const todos = [J, DOC, JEFE];
function base(set) {
  for (const k in G) if (G[k].isGroup) G[k].visible = (k === set) || (k === 'reflejos');
  for (const p of todos) { p.root.visible = false; p.root.rotation.set(0, 0, 0); }
  F1.visible = pipa.visible = KIT.visible = PANF.m.visible = false; humoReset(); GOTAS.forEach(g => g.visible = false); GAV.forEach(g => g.visible = false);
  svg.innerHTML = ''; negro.style.opacity = 0;
  const noche = set === 'tam' || set === 'fach';
  S.environment = noche ? ENV.cobblestone_street_night : ENV.fireplace; S.environmentIntensity = noche ? 0.22 : set === 'blanco' || set === 'ofi' ? 0.9 : 0.5;
  S.background = set === 'blanco' ? new THREE.Color(0xf2f0ec) : set === 'ofi' ? new THREE.Color(0xdfe6ee) : NOCHE;
  S.fog = noche ? new THREE.FogExp2(0x0c1626, 0.022) : null;
  R.toneMappingExposure = noche ? 1.15 : set === 'blanco' ? 0.95 : 1.0;
  bloom.strength = noche ? 0.3 : 0.22; relleno.intensity = noche ? 2.2 : 0;
  if (J.root.parent !== S) S.add(J.root);
}
const JT = new THREE.Group(); JT.position.set(-0.6, 0, 1.6); JT.rotation.y = 1.25; G.tam.add(JT);
const tumbado = () => { JT.add(J.root); J.root.position.set(0, 0.78, -0.85); J.root.rotation.set(Math.PI / 2, 0, 0); };
// junto a la camilla: lado lejano (+p) para el médico; el fuelle apunta a la cadera
const DOCPOS = V3(-0.33, 0, 0.79), DOCROT = -0.32, FUEPOS = V3(-0.46, 0.95, 1.17);
const relleno = new THREE.PointLight(0xffe2c0, 0, 7, 1.5); S.add(relleno);
function goteo(t, centro, n = 16) { for (let i = 0; i < n; i++) { const g = GOTAS[i]; const f = (t * 1.3 + hash(i)) % 1; g.visible = true; g.position.set(centro.x + (hash(i + 3) - 0.5) * 0.5, centro.y - f * 1.2 + 0.3, centro.z + (hash(i + 7) - 0.5) * 0.3); } }
function bombea(F, t, vel = 5) { const k = (Math.sin(t * vel) + 1) / 2; F.userData.bis.rotation.x = -k * 0.45; F.userData.cuero.scale.y = 1 + k * 3.5; F.userData.cuero.position.y = 0.05 + k * 0.09; return k; }
function boquilla(F) { const v = V3(0, 0.02, 0.29); return F.localToWorld(v); }

// P1 0-2 · primerísimo plano: la boquilla del fuelle humeante entra hacia la cámara
plano(0, 2.0, { set: 'tam', pone: (t, u) => { DOC.root.visible = true; DOC.root.position.set(0.5, 0, 1.75); DOC.root.rotation.y = 0;
  F1.visible = true; F1.position.set(0.5, 1.0, lerp(2.1, 2.35, eo(u))); F1.rotation.set(-0.05, 0, 0); bombea(F1, t, 7);
  DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, inclina: 0.1, expr: 'feliz' }, t);
  F1.updateMatrixWorld(); humo(boquilla(F1), V3(0.05, 0.12, 0.4), t, 22, 1.6, 0.22, 0.55); },
  cam: u => ({ p: V3(1.75, 1.08, lerp(2.95, 2.85, u)), t: V3(0.5, 1.02, 2.55), fov: lerp(30, 27, u) }) });
// P2 2-5 · gran angular: Jager empapado boca abajo en la camilla, médico con fuelle, Támesis de noche
plano(2.0, 5.0, { set: 'tam', pone: (t, u) => { J.root.visible = true; tumbado(t);
  J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.1, expr: 'miedo', mirar: -0.4, calma: 0.6, golpes: [3.6] }, t);
  DOC.root.visible = true; DOC.root.position.copy(DOCPOS); DOC.root.rotation.y = DOCROT; DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz' }, t);
  F1.visible = true; F1.position.copy(FUEPOS); F1.rotation.set(0.35, DOCROT, 0); bombea(F1, t, 6); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.1, 0.3, 0.3), t, 18, 2.0, 0.3, 0.45);
  goteo(t, V3(-0.6, 0.95, 1.6)); },
  cam: u => ({ p: V3(lerp(2.6, 2.4, u), lerp(2.4, 1.9, ease(u)), lerp(5.6, 5.1, u)), t: V3(-0.3, 0.8, 1.2), fov: 44 }) });
// P3 5-8 · punch-in a la cara de Jager: gira los ojos hacia atrás; congelado + flecha
plano(5.0, 8.0, { set: 'tam', congela: [5.6, 6.2], pone: (t, u) => { J.root.visible = true; tumbado(t);
  J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.2, expr: u < 0.25 ? 'sorpresa' : 'miedo', mirar: u < 0.15 ? 0 : 1.0, calma: 0.7, golpes: [5.35] }, t);
  DOC.root.visible = true; DOC.root.position.copy(DOCPOS); DOC.root.rotation.y = DOCROT; DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz' }, t);
  F1.visible = true; F1.position.copy(FUEPOS); F1.rotation.set(0.35, DOCROT, 0); bombea(F1, t, 6); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.1, 0.3, 0.3), t, 14, 2.0, 0.3, 0.45); goteo(t, V3(-0.6, 0.95, 1.6), 8);
  const k = cl((u - 0.2) / 0.35); svg.innerHTML = flecha(1180, 300, 1500, 760, eo(k)); },
  cam: u => ({ p: V3(-0.05, 1.08, 2.75), t: V3(0.06, 0.84, 1.83), fov: lerp(32, 25, eo(u * 3)) }), rot: ['POR AHÍ', 5.6, 8.0, 'am'] });
// P4 8-12 · plató blanco: Jager paciente con babero; cartas de la cuenta atrás en cascada
plano(8.0, 12.0, { set: 'blanco', pone: (t, u) => { J.root.visible = true; J.root.position.set(-60, 0.2, 0.1); J.root.rotation.y = 0;
  J.aplica({ ...POSES.sentado, alturaCadera: -0.05, brazoI: [0.25, 0.6], brazoD: [0.25, 0.6], frenteI: 0.5, frenteD: 0.5, expr: u > 0.6 ? 'duda' : 'normal', mirar: Math.sin(t * 1.5) * 0.5, golpes: [8.25, 10.7], sinRodillas: true }, t);
  G.cartas.forEach((c, i) => { const k = spring(cl((u - 0.08 - i * 0.055) * 4)); c.scale.setScalar(Math.max(0.001, k)); c.visible = true; }); },
  cam: u => ({ p: V3(-60 + lerp(-0.4, 0.3, u), 1.5, lerp(6.4, 5.6, u)), t: V3(-60, 1.45, -0.6), fov: 40 }), rot: ['PACIENTE: TÚ', 8.3, 12.0] });
// P5 12-16 · libros que se abren uno a uno (10 · reales · con fuente)
plano(12.0, 16.0, { set: 'mesa', pone: (t, u) => { G.libros.forEach((L, i) => { L.userData.bis.rotation.z = -Math.PI * 0.92 * eo(cl((u - 0.1 - i * 0.18) * 4)); L.visible = true; });
  G.tarro.visible = G.cuchara.visible = G.manoM.visible = false; G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 + lerp(-1.2, -0.6, u), lerp(1.75, 1.6, u), lerp(1.3, 1.05, u)), t: V3(-120 - 0.3, 1.05, 0.1), fov: 40 }), rot: ['10 · REALES · CON FUENTE', 12.3, 16.0] });
// P6 16-20 · adelanto del n.º 1: la cuchara entra en el tarro MUMIA y asoma la mano de la momia
plano(16.0, 20.0, { set: 'mesa', pone: (t, u) => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = true;
  const tz = 0.15; G.tapaT.position.y = 0.41 + eo(cl((u - 0.05) / 0.15)) * 0.12; G.tapaT.position.x = eo(cl((u - 0.05) / 0.15)) * -0.25; G.tapaT.rotation.z = eo(cl((u - 0.05) / 0.15)) * 0.6;
  const k = eo(cl((u - 0.15) / 0.3)); G.cuchara.position.set(0.35 + lerp(-0.25, 0, k), 0.96 + lerp(0.9, 0.34, k), tz + lerp(0.15, 0, k)); G.cuchara.rotation.z = lerp(-0.6, 0.1, k);
  const m = spring(cl((u - 0.55) * 2.4)); G.manoM.position.set(0.6, 0.96 - 0.5 + m * 0.5, -0.12); G.manoM.rotation.z = 0.25 - m * 0.4 + Math.sin(t * 6) * 0.05 * m;
  G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; if (u > 0.5) svg.innerHTML = circulo(960, 590, 210, eo(cl((u - 0.5) * 3))); },
  cam: u => ({ p: V3(-120 + 0.45, lerp(1.55, 1.45, eo(u)), lerp(1.75, 1.45, eo(u))), t: V3(-120 + 0.45, 1.2, 0.1), fov: 34 }), rot: ['N.º 1: TE LO COMÍAS', 17.4, 20.0, 'am'], flashIn: true });
// P7 20-24 · el calendario pasa hojas de 1600 a 1924
plano(20.0, 24.0, { set: 'mesa', pone: (t, u) => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = false;
  const k = eo(cl(u / 0.7)); const anio = Math.round(lerp(1600, 1924, k)); G.calDib(anio);
  G.hojas.forEach((h, i) => { const f = cl(u * 1.4 - i * 0.06); h.visible = f > 0 && f < 1; h.position.set(2.2 + f * 1.6 + Math.sin(i) * 0.4 * f, 2.3 - f * 2.2 + Math.sin(f * 6 + i) * 0.2, -2.1 + f * 1.8); h.rotation.set(f * 3 + i, f * 4, f * 2); });
  G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 + 1.4, 1.9, lerp(1.4, 1.0, u)), t: V3(-120 + 2.2, 2.05, -2.1), fov: lerp(42, 36, eo(u)) }), rot: ['1924', 20.3, 24.0, 'am'] });
// P8 24-28 · «Agárrate, empezamos suave»: el médico saca una sierra… y se la guarda
plano(24.0, 28.0, { set: 'blanco', pone: (t, u) => { J.root.visible = true; J.root.position.set(-60, 0.2, 0.1); J.root.rotation.y = 0;
  J.aplica({ ...tr(u, 0.38, 0.14, { ...POSES.sentado, alturaCadera: -0.05, brazoI: [0.6, 0.3], brazoD: [0.6, 0.3], frenteI: 0.2, frenteD: 0.2, expr: 'normal' }, { ...POSES.sentado, alturaCadera: -0.05, brazoI: [1.0, 2.1], brazoD: [1.0, 2.1], frenteI: 1.0, frenteD: 1.0, inclina: -0.15, cabezaX: -0.1, expr: 'miedo', mirar: 0.8 }), golpes: [25.55], sinRodillas: true }, t);
  DOC.root.visible = true; DOC.root.position.set(-60 + lerp(-3.4, -1.0, eo(cl(u / 0.4))), 0, 0.5); DOC.root.rotation.y = 1.3;
  DOC.aplica(u < 0.4 ? mezclaPose(andar(t), { expr: 'feliz' }, 0.4) : u < 0.75 ? { ...tr(u, 0.4, 0.12, { expr: 'feliz' }, { brazoD: [1.6, 0.2], frenteD: 0.8, inclina: -0.08, expr: 'feliz' }), golpes: [25.6] } : { ...tr(u, 0.75, 0.12, { brazoD: [1.6, 0.2], frenteD: 0.8, expr: 'feliz' }, { brazoD: [0.2, 0.3], brazoI: [0.3, 1.9], frenteI: 1.2, expr: 'normal', mirar: -0.5, cabezaZ: 0.15 }), golpes: [27.0] }, t);
  G.cartas.forEach(c => c.visible = false); SIERRA.visible = u > 0.38 && u < 0.78; },
  cam: u => ({ p: V3(-60 + 0.6, 1.4, lerp(4.4, 4.0, u)), t: V3(-60 - 0.4, 1.2, 0.2), fov: 40 }), rot: ['EMPEZAMOS SUAVE', 24.3, 28.0] });
const SIERRA = new THREE.Group(); { const hoja = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.12, 0.005), new THREE.MeshStandardMaterial({ color: 0xc8ccd4, metalness: 1, roughness: 0.25 })); hoja.position.x = 0.3; SIERRA.add(hoja);
  for (let i = 0; i < 14; i++) { const d = new THREE.Mesh(new THREE.ConeGeometry(0.012, 0.03, 3), hoja.material); d.position.set(0.08 + i * 0.033, -0.07, 0); d.rotation.z = Math.PI; SIERRA.add(d); }
  const mango = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.13, 0.03), madera); SIERRA.add(mango); DOC.bD.mano.add(SIERRA); SIERRA.rotation.set(0, 0, -Math.PI / 2); SIERRA.visible = false; }
// P9 28-31 · primer plano, mirada a cámara: «…suave»
plano(28.0, 31.0, { set: 'blanco', pone: (t, u) => { J.root.visible = true; J.root.position.set(-60, 0.2, 0.1); J.root.rotation.y = 0;
  J.aplica({ ...POSES.sentado, alturaCadera: -0.05, brazoI: [0.6, 0.2], brazoD: [0.6, 0.2], expr: 'duda', mirar: 0, cabezaZ: 0.12, calma: 0.6, golpes: [28.45], sinRodillas: true }, t); G.cartas.forEach(c => c.visible = false); },
  cam: u => ({ p: V3(-60, 1.75, 2.3), t: V3(-60, 1.68, 0.1), fov: lerp(26, 23, eo(u * 2)) }), rot: ['…SUAVE', 28.4, 31.0] });
// P10 31-35 · TARJETA n.º 3: corte seco, silencio, golpe; el «3» de humo se forma en el pergamino
plano(31.0, 35.0, { set: 'tarj', pone: (t, u) => { tresDib(eo(cl((u - 0.04) / 0.4))); const o = V3(-1.2, -60 + 0.1, 0.4);
  humo(o, V3(0.3, 0.6, 0.1), t, 26, 2.2, 0.9, 0.35 * (1 - u)); },
  cam: u => ({ p: V3(0, -60 + 0.05, lerp(3.9, 3.5, eo(u))), t: V3(0, -60, 0), fov: 40 }), rot: null });
// Q1 35-39 · callback: mismo encuadre que 0:02 desde el otro lado (espejo)
plano(35.0, 39.0, { set: 'tam', pone: (t, u) => { J.root.visible = true; tumbado(t); J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.1, expr: 'miedo', mirar: -0.5, calma: 0.6 }, t);
  DOC.root.visible = true; DOC.root.position.copy(DOCPOS); DOC.root.rotation.y = DOCROT; DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz' }, t);
  F1.visible = true; F1.position.copy(FUEPOS); F1.rotation.set(0.35, DOCROT, 0); bombea(F1, t, 3); goteo(t, V3(-0.6, 0.95, 1.6), 10); },
  cam: u => ({ p: V3(lerp(-3.6, -3.3, u), lerp(1.5, 2.2, ease(u)), lerp(4.4, 4.9, u)), t: V3(-0.2, 0.8, 1.3), fov: 42 }), rot: ['¿TE ACUERDAS?', 35.3, 39.0] });
// Q2 39-45 · fachada georgiana con el letrero dorado
plano(39.0, 45.0, { set: 'fach', pone: (t, u) => { G.corona.visible = false; G.letreroDib(false); },
  cam: u => ({ p: V3(60 + lerp(-1.2, -0.4, u), lerp(2.0, 8.4, ease(u)), lerp(15.0, 7.6, ease(u))), t: V3(60, lerp(5.5, 9.4, ease(u)), 0), fov: 46 }) });
// Q3 45-50 · cae una corona sobre el letrero: «REAL»
plano(45.0, 50.0, { set: 'fach', pone: (t, u) => { const k = cl((u - 0.08) / 0.22); G.corona.visible = true;
  const y = k < 1 ? lerp(14, 10.3, k * k) : 10.3 + Math.abs(Math.sin((u - 0.3) * 18)) * 0.25 * Math.max(0, 1 - (u - 0.3) * 4); G.corona.position.set(0, y, 0.4); G.corona.rotation.y = t * 0.6;
  G.letreroDib(u > 0.32); },
  cam: u => ({ p: V3(60 + 0.4, 9.2, lerp(6.2, 5.4, u)), t: V3(60, 9.6, 0), fov: 44 }), rot: ['«REAL»', 46.6, 50.0, 'am'] });
// Q4 50-56 · travelling por la orilla: casetas, cada una con su maletín (flechas)
plano(50.0, 56.0, { set: 'tam', pone: (t, u) => { cam.updateMatrixWorld();
  const pts = [V3(-12, 1.95, 3.84), V3(4, 1.95, 3.84), V3(20, 1.95, 3.84)].map(proyecta);
  svg.innerHTML = pts.filter(p => p[0] > 120 && p[0] < 1800).map((p, i) => flecha(p[0] - 240, p[1] - 330, p[0], p[1] - 70, eo(cl((u - 0.1 - i * 0.12) * 3)), '#ffd21a')).join(''); },
  cam: u => ({ p: V3(lerp(-18, 14, ease(u)), 2.2, 10.8), t: V3(lerp(-14, 18, ease(u)), 1.5, 3.5), fov: 44 }), rot: ['KITS PÚBLICOS', 50.4, 56.0] });
// Q5 56-62 · el maletín se abre: fuelle, tubo, tabaco
plano(56.0, 62.0, { set: 'tam', pone: (t, u) => { KIT.visible = true; KIT.position.set(-3.2, 0.93, 2.2); KIT.rotation.y = 0.2; KIT.userData.bis.rotation.x = -eo(cl((u - 0.08) / 0.25)) * 1.9;
  cam.updateMatrixWorld(); const etiquetas = [[V3(-3.36, 1.1, 2.25), 'FUELLE'], [V3(-2.98, 1.1, 2.11), 'TUBO'], [V3(-2.9, 1.1, 2.4), 'TABACO']];
  svg.innerHTML = etiquetas.map(([v, s], i) => { const k = cl((u - 0.38 - i * 0.14) * 4); if (k <= 0) return ''; const [x, y] = proyecta(v); return circulo(x, y, 70 * eo(k) + 1, eo(k), '#ffd21a') + `<text x="${x}" y="${y - 100}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="900" font-size="54" fill="#fff" stroke="#0b0b0d" stroke-width="10" paint-order="stroke">${s}</text>`; }).join(''); },
  cam: u => ({ p: V3(-3.2 + lerp(0.35, 0.2, u), lerp(2.25, 2.05, u), lerp(3.4, 3.15, u)), t: V3(-3.15, 1.0, 2.2), fov: 38 }) });
// Q6 62-66 · Jager, chorreando, mira el kit con pánico (punch-in)
plano(62.0, 66.0, { set: 'tam', pone: (t, u) => { J.root.visible = true; J.root.position.set(-2.2, 0, 3.4); J.root.rotation.y = -2.4; J.aplica({ ...POSES.miedo, mirar: -0.3, golpes: [63.25] }, t); goteo(t, V3(-2.2, 1.6, 3.4), 22);
  KIT.visible = true; KIT.position.set(-3.2, 0.93, 2.2); KIT.rotation.y = 0.2; KIT.userData.bis.rotation.x = -1.9; },
  cam: u => ({ p: V3(-2.95, 1.5, 2.05), t: V3(-2.2, 1.36, 3.4), fov: lerp(34, 28, eo(cl((u - 0.3) * 4))) }) });
// Q7 66-72 · el médico enciende la pipa y bombea: «estimular»
plano(66.0, 72.0, { set: 'tam', pone: (t, u) => { DOC.root.visible = true; DOC.root.position.set(-3.6, 0, 3.0); DOC.root.rotation.y = -0.8;
  DOC.aplica({ ...tr(u, 0.42, 0.12, { brazoD: [0.4, 1.9], frenteD: 1.3, brazoI: [0.4, 1.5], frenteI: 1.0, expr: 'feliz', mirar: -0.3, cabezaX: -0.1 }, { brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz', inclina: 0.1 }), golpes: [68.6], gesto: u < 0.4 ? 0.25 : 0 }, t);
  pipa.visible = u < 0.5; pipa.position.copy(DOC.bD.mano.getWorldPosition(V3(0, 0, 0))).add(V3(0, 0.05, 0)); pipa.userData.brasa.material.color.setHSL(0.06, 1, 0.45 + 0.15 * Math.sin(t * 9));
  if (u < 0.5) humo(pipa.position.clone().add(V3(0, 0.05, 0)), V3(0.05, 0.6, 0), t, 12, 2.2, 0.12, 0.5);
  F1.visible = u >= 0.45; if (F1.visible) { F1.position.copy(DOC.root.position).add(V3(-0.45, 1.0, 0.45)); F1.rotation.set(0, -0.8, 0); bombea(F1, t, 8); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.4, 0.15, 0.4), t, 20, 1.4, 0.22, 0.55, 5); } },
  cam: u => ({ p: V3(-5.5, 1.55, 5.0), t: V3(-3.6, 1.35, 3.0), fov: lerp(36, 31, u) }), rot: ['«ESTIMULAR»', 66.8, 72.0] });
// Q8 72-77 · plano general lejano: nube de humo detrás de un barril; gaviotas que huyen
plano(72.0, 77.0, { set: 'tam', pone: (t, u) => { const o = V3(-2.4, 0.9, 3.0);
  nube(V3(-2.4, 1.0, 2.9), 1.7 * eo(cl(u * 2.2)) + (u > 0.08 && u < 0.2 ? Math.sin((u - 0.08) / 0.12 * Math.PI) * 0.25 : 0), t); humo(o, V3(0.2, 1.0, 0.1), t, 30, 2.4, 1.2, 0.5 * cl(u * 3), 11); GAV.forEach((g, i) => { const f = cl((u - 0.2 - i * 0.04) * 1.6); g.visible = f > 0; g.position.set(-2.4 + f * (4 + i) * (i % 2 ? 1 : -1), 1.5 + f * (4 + i * 0.6), 3 - f * 3); g.userData[-1].rotation.y = Math.sin(t * 20 + i) * 0.7; g.userData[1].rotation.y = -Math.sin(t * 20 + i) * 0.7; }); },
  cam: u => ({ p: V3(2.2, 2.0, 10.0), t: V3(-2.2, 1.6, 2.6), fov: lerp(34, 30, u) }) });
// Q9 77-81 · Jager asoma tras el barril con los ojos como platos
plano(77.0, 81.0, { set: 'tam', pone: (t, u) => { J.root.visible = true; J.root.position.set(-1.9, -0.2, 3.65); J.root.rotation.y = 0.6; J.aplica({ ...POSES.miedo, expr: 'sorpresa', mirar: -0.8, inclina: 0.2, golpes: [77.2] }, t);
  nube(V3(-3.6, 1.0, 1.8), 1.1, t); humo(V3(-3.0, 0.9, 2.9), V3(0.2, 1, 0), t, 16, 1.8, 0.8, 0.4, 11); },
  cam: (u, t) => ({ p: V3(-0.9, 1.25, 5.3), t: V3(-1.9, 1.2, 3.7), fov: 27 + Math.sin(t * 40) * 0.25 }) });
// Q10 81-88 · panfleto de 1795 con sello «EFICACÍSIMO»
plano(81.0, 88.0, { set: 'mesa', pone: (t, u) => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = false;
  PANF.m.visible = true; PANF.m.position.set(-120, 0.975, 0.15); PANF.m.rotation.set(-Math.PI / 2, 0, 0.08); panfDib(eo(cl((u - 0.45) / 0.12)), 0); G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 + 0.05, lerp(2.35, 2.0, ease(u)), 0.55), t: V3(-120, 0.97, 0.12), fov: 40 }) });
// Q11 88-93 · tachón rojo: «0 PRUEBAS»
plano(88.0, 93.0, { set: 'mesa', pone: (t, u) => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = false;
  PANF.m.visible = true; PANF.m.position.set(-120, 0.975, 0.15); PANF.m.rotation.set(-Math.PI / 2, 0, 0.08); panfDib(1, eo(cl((u - 0.1) / 0.5))); G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 - 0.2, 1.95, 0.7), t: V3(-120, 0.97, 0.12), fov: lerp(42, 38, u) }), rot: ['0 PRUEBAS', 89.6, 93.0, 'am'] });
// Q12 93-100 · oficina de hoy: Jager «sopla humo» al jefe con un fuelle; el jefe sonríe
plano(93.0, 100.0, { set: 'ofi', pone: (t, u) => { JEFE.root.visible = true; JEFE.root.position.set(120 + 0.4, 0, -1.9); JEFE.root.rotation.y = 0; JEFE.aplica({ ...POSES.sentado, alturaCadera: -0.4, brazoI: [0.3, 1.6], brazoD: [0.3, 1.6], frenteI: 0.9, frenteD: 0.9, expr: 'feliz', mirar: 0.5, golpes: [97.2], sinRodillas: true }, t);
  J.root.visible = true; J.root.position.set(120 + 1.5, 0, -0.3); J.root.rotation.y = -2.53; J.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz', inclina: 0.15, golpes: [93.6, 98.5] }, t);
  F1.visible = true; F1.position.copy(J.root.position).add(V3(-0.3, 0.98, -0.45)); F1.rotation.set(0, -2.53, 0); bombea(F1, t, 5); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.5, 0.2, -0.6), t, 16, 1.8, 0.2, 0.35, 3); },
  cam: u => ({ p: V3(120 + lerp(-1.6, -1.3, u), 1.55, lerp(2.4, 2.1, u)), t: V3(120 + 0.9, 1.0, -1.0), fov: 40 }), rot: ['«BLOWING SMOKE UP YOUR ASS»', 94.2, 100.0] });
// Q13 100-104 · cierre de la prueba: pregunta a cámara
plano(100.0, 104.0, { set: 'tam', pone: (t, u) => { J.root.visible = true; J.root.position.set(0.6, 0, 3.4); J.root.rotation.y = 0.2; J.aplica({ ...tr(u, 0.42, 0.14, POSES.piensa, { ...POSES.explica, brazoD: [0.6, 0.9], frenteD: 1.3, expr: 'feliz', cabezaZ: -0.1 }), golpes: [101.65] }, t); },
  cam: u => ({ p: V3(1.1, 1.45, 6.2), t: V3(0.6, 1.3, 3.4), fov: lerp(32, 28, eo(u)) }), rot: ['¿CUÁL TE HARÍAS?', 100.3, 104.0, 'am'] });

// ---------- tiempo
window.renderAt = function (tb) {
  const e = P.find(p => tb >= p.t0 && tb < p.t1) || P[P.length - 1];
  let ts = tb; if (e.congela && tb > e.congela[0]) ts = tb < e.congela[1] ? e.congela[0] : tb - (e.congela[1] - e.congela[0]);   // congelado
  const u = cl((ts - e.t0) / (e.t1 - e.t0)), lt = tb - e.t0;
  base(e.set);
  { const c = e.cam(u, tb); cam.position.copy(c.p); cam.position.x += Math.sin(tb * 1.3) * 0.012; cam.position.y += Math.sin(tb * 1.9) * 0.01; cam.lookAt(c.t); cam.fov = c.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); }
  relleno.position.copy(cam.position).add(V3(0.4, 0.5, 0)); e.pone(ts, u);
  if (DBG.has('nofill')) relleno.intensity = 0; if (DBG.has('nobloom')) bloom.strength = 0; if (DBG.has('nogota')) GOTAS.forEach(g => g.visible = false);
  // farolas que parpadean y reflejos que tiemblan
  G.luces.forEach((l, i) => l.intensity = 7 * (1 + Math.sin(tb * 13 + i * 2) * 0.04 + Math.sin(tb * 29 + i) * 0.03));
  G.reflejos.forEach(m => { m.scale.x = 1 + Math.sin(tb * 3 + m.userData.f) * 0.35; m.material.opacity = 0.4 + Math.sin(tb * 5 + m.userData.f * 2) * 0.15; });
  // cámara (deriva continua + temblor de mano leve)
  // rótulo grande
  if (e.rot && tb >= e.rot[1] && tb < e.rot[2]) { const r = e.rot; const a = cl((tb - r[1]) / 0.12) * cl((r[2] - tb) / 0.12); rot.textContent = r[0]; rot.className = r[3] || ''; rot.style.fontSize = r[0].length > 18 ? '64px' : '92px'; rot.style.opacity = a;
    const congelado = e.congela && tb > e.congela[0] && tb < e.congela[1]; rot.style.transform = `translateX(-50%) scale(${0.6 + 0.4 * spring((tb - r[1]) * 1.8)}) rotate(${congelado ? Math.sin(tb * 60) * 1.5 : 0}deg)`; }
  else rot.style.opacity = 0;
  pintaSub(tb); pintaFranja(PLACAS, placa, tb);   // regla de créditos: sin rótulos de fuente en la esquina (las fuentes van en CREDITOS_IMAGEN.txt y en el rótulo final)
  flash.style.opacity = (e.flashIn && lt < 0.1) ? 0.9 * (1 - lt / 0.1) : (e.congela && tb > e.congela[0] && tb < e.congela[0] + 0.06 ? 0.5 : 0);
  comp.render();
};
await Promise.all(CARGAS);
window.duracion = 104.0;
window.ready = true;
