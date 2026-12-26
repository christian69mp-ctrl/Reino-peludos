// PILOTO «película 3D» (D-ESTUDIO-049/058): gancho de Prehistoria (22,15 s tras el corte), un plano por frase con la acción,
// tribu con varios personajes, fondos llenos y assets CC0 de Poly Haven (D-ESTUDIO-057). window.renderAt(t) dibuja el segundo t.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Jager, POSES, mezclaPose, andar } from './jager.js';

const W = 1920, H = 1080, FPS = 30, CORTE = 15.65;
const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(1 - x, 3);
const lerp = (a, b, k) => a + (b - a) * k;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
let semilla = 7; const rnd = () => { semilla = (semilla * 16807) % 2147483647; return semilla / 2147483647; };

await document.fonts.load('800 100px "Inter Display"', 'Aá');
const env = (await fetch('guiones/v8_env.json').then(r => r.json())).gancho;

// ---------- render
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 0.95;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(R.domElement);
const S = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(38, W / H, 0.05, 600);
const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, cam));
const bokeh = new BokehPass(S, cam, { focus: 5, aperture: 0.0012, maxblur: 0.008 }); comp.addPass(bokeh);
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.35, 0.5, 0.85); comp.addPass(bloom);
comp.addPass(new OutputPass());

// ---------- assets CC0
const PH = 'assets/ph/';
const pmrem = new THREE.PMREMGenerator(R);
const hdr = await new RGBELoader().loadAsync(PH + 'hdri/horn-koppe_snow_2k.hdr');
hdr.mapping = THREE.EquirectangularReflectionMapping;
S.environment = pmrem.fromEquirectangular(hdr).texture; S.background = hdr; S.backgroundBlurriness = 0.35;
S.backgroundIntensity = 0.75; S.environmentIntensity = 0.55;
S.fog = new THREE.FogExp2(0xc9d3e0, 0.018);
const TL = new THREE.TextureLoader(); const CARGAS = [];
function pbr(nombre, rep, extra = {}) {
  const t = (k, srgb) => { const x = TL.load(`${PH}t/${nombre}/${k}.jpg`); CARGAS.push(new Promise(r => { const i = setInterval(() => { if (x.image && x.image.complete !== false && x.image.width) { clearInterval(i); r(); } }, 50); })); x.wrapS = x.wrapT = THREE.RepeatWrapping; x.repeat.set(rep, rep); if (srgb) x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; return x; };
  return new THREE.MeshStandardMaterial({ map: t('Diffuse', true), normalMap: t('nor_gl'), roughnessMap: t('Rough'), roughness: 1, ...extra });
}
const gl = new GLTFLoader();
const MOD = {};
await Promise.all(['boulder_01', 'dead_tree_trunk', 'dry_branches_medium_01', 'namaqualand_cliff_01', 'rock_07', 'rock_09', 'rock_face_01', 'rock_face_02', 'stone_fire_pit', 'tree_stump_01', 'wooden_bowl_01']
  .map(n => gl.loadAsync(`${PH}m/${n}/${n}_1k.gltf`).then(g => { g.scene.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; } }); MOD[n] = g.scene; })));
function pon(n, x, y, z, s = 1, ry = 0, tinte) {
  const o = MOD[n].clone(true); o.position.set(x, y, z); o.scale.setScalar(s); o.rotation.y = ry;
  if (tinte) o.traverse(m => { if (m.isMesh) { m.material = m.material.clone(); m.material.color.multiplyScalar(tinte); } });
  S.add(o); return o;
}

// ---------- luz
const sol = new THREE.DirectionalLight(0xfff0dc, 2.2); sol.position.set(-14, 18, 10); sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048); Object.assign(sol.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, near: 1, far: 60 }); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.03;
S.add(sol);
const frio = new THREE.HemisphereLight(0xbcd4ff, 0x40362e, 0.35); S.add(frio);

// ---------- terreno nevado con montículos
const suelo = (() => {
  const g = new THREE.PlaneGeometry(220, 220, 160, 160); g.rotateX(-Math.PI / 2);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); const d = Math.hypot(x, z);
    p.setY(i, (Math.sin(x * 0.21) * Math.cos(z * 0.17) * 0.35 + Math.sin(x * 0.05 + 1) * 0.9) * cl((d - 9) / 12) + cl((d - 40) / 60) * 6); }
  g.computeVertexNormals();
  const m = new THREE.Mesh(g, pbr('snow_02', 40, { color: 0xf4f7ff })); m.receiveShadow = true; S.add(m); return m;
})();

// ---------- abrigo rocoso (vives en la ENTRADA, bajo la roca) y cueva oscura detrás
const ROCA_T = 0.55;
pon('namaqualand_cliff_01', -2, -0.4, -9, 4.2, 0.3, ROCA_T);
pon('rock_face_01', -9, -0.5, -7, 5, 0.9, ROCA_T); pon('rock_face_02', 6, -0.5, -8.5, 5.5, -0.5, ROCA_T);
pon('rock_face_02', -1.5, 4.4, -6.2, 4.5, 3.4, ROCA_T * 0.9);   // visera del abrigo
// interior de la cueva (para el primer plano): bóveda oscura con textura de roca
const cueva = new THREE.Mesh(new THREE.SphereGeometry(4.5, 48, 32, Math.PI / 2 + 0.85, Math.PI * 2 - 1.7, 0, Math.PI * 0.62), pbr('dark_rock', 3, { side: THREE.DoubleSide, color: 0x3a322c }));
cueva.position.set(-2, -0.5, -7.2); cueva.castShadow = true; cueva.receiveShadow = true; S.add(cueva);

const cuevaAlt = new THREE.Mesh(new THREE.SphereGeometry(4.2, 40, 24), pbr('rock_face', 3, { side: THREE.BackSide, color: 0xb89a80, envMapIntensity: 0.05 })); cuevaAlt.position.set(60, -0.5, 0); cuevaAlt.castShadow = true; S.add(cuevaAlt);
const sueloAlt = new THREE.Mesh(new THREE.CircleGeometry(4.2, 40), pbr('dark_rock', 4, { color: 0x5a4a3c, envMapIntensity: 0.05 })); sueloAlt.rotation.x = -Math.PI / 2; sueloAlt.position.set(60, 0.01, 0); sueloAlt.receiveShadow = true; S.add(sueloAlt);

// ---------- bosque estilizado (abetos con nieve) en anillos alrededor del campamento
const abetoMat = new THREE.MeshStandardMaterial({ color: 0x24402e, roughness: 0.9, flatShading: true });
const nieveMat = new THREE.MeshStandardMaterial({ color: 0xf3f6ff, roughness: 0.8, flatShading: true });
const troncoMat = new THREE.MeshStandardMaterial({ color: 0x4a3324, roughness: 1 });
function abeto(x, z, h) {
  const g = new THREE.Group(); g.position.set(x, 0, z);
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.08 * h, 0.12 * h, h * 0.3, 7), troncoMat); tr.position.y = h * 0.15; tr.castShadow = true; g.add(tr);
  for (let k = 0; k < 4; k++) { const r = h * (0.36 - k * 0.07), y = h * (0.28 + k * 0.17);
    const c = new THREE.Mesh(new THREE.ConeGeometry(r, h * 0.32, 8), abetoMat); c.position.y = y; c.rotation.y = rnd() * 3; c.castShadow = true; g.add(c);
    const n = new THREE.Mesh(new THREE.ConeGeometry(r * 0.72, h * 0.14, 8), nieveMat); n.position.y = y + h * 0.1; n.rotation.y = c.rotation.y; g.add(n); }
  S.add(g); return g;
}
for (let i = 0; i < 140; i++) { const a = rnd() * Math.PI * 2, d = 13 + rnd() * 45; const x = Math.sin(a) * d, z = Math.cos(a) * d + 4;
  if (z < -4 && Math.abs(x) < 12) continue; abeto(x, z, 3 + rnd() * 5); }
for (const [x, z, s, r] of [[7, 3, 0.9, 0.3], [-8, 4, 1.1, 2], [10, -3, 1.3, 1], [-11, -2, 0.8, 4]]) pon('boulder_01', x, -0.2, z, s, r, 0.8);
pon('dead_tree_trunk', 5.5, 0, 5.5, 1.2, 1.2); pon('tree_stump_01', -4.6, 0, 2.6, 1.1, 0.4); pon('rock_07', 3.2, 0, -2.6, 1.4, 0); pon('rock_09', -5.8, 0, -1.2, 1.6, 1);
pon('dry_branches_medium_01', 2.2, 0, 1.9, 1.3, 0.6);

// ---------- tiendas de piel, secaderos y huesos de mamut
const piel = pbr('brown_leather', 2, { color: 0xc79a6c, side: THREE.DoubleSide });
function tienda(x, z, h, ry) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry;
  const c = new THREE.Mesh(new THREE.ConeGeometry(h * 0.62, h, 9, 1, true, 0.5, Math.PI * 1.85), piel); c.position.y = h / 2; c.castShadow = c.receiveShadow = true; g.add(c);
  for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; const p = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.04, h * 1.25, 5), troncoMat);
    p.position.set(Math.sin(a) * h * 0.08, h * 0.6, Math.cos(a) * h * 0.08); p.rotation.set(Math.cos(a) * 0.5, 0, -Math.sin(a) * 0.5); g.add(p); }
  S.add(g); return g;
}
tienda(-5.5, -3.2, 3.0, 0.6); tienda(4.6, -4.4, 3.4, -0.8); tienda(8.8, 0.2, 2.6, 2.2); tienda(-9, 1.5, 2.8, 1.4);
const huesoMat = new THREE.MeshStandardMaterial({ color: 0xece2cc, roughness: 0.6 });
function hueso(l = 0.5) { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, l, 10), huesoMat); c.rotation.z = Math.PI / 2; c.castShadow = true; g.add(c);
  for (const s of [-1, 1]) for (const d of [-1, 1]) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), huesoMat); b.position.set(s * l / 2, 0, d * 0.035); g.add(b); } return g; }
for (let i = 0; i < 5; i++) { const c = new THREE.Mesh(new THREE.TorusGeometry(1.1, 0.08, 8, 20, Math.PI * 0.9), huesoMat); c.position.set(-7.2 + i * 0.3, 0, 6 + i * 0.5); c.rotation.set(0, 0.8, 0); c.castShadow = true; S.add(c); }
const secadero = new THREE.Group(); secadero.position.set(-6.2, 0, -1.0); secadero.rotation.y = 0.9; S.add(secadero);
for (const x of [-0.9, 0.9]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.05, 2, 6), troncoMat); p.position.set(x, 1, 0); p.castShadow = true; secadero.add(p); }
{ const v = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 2.1, 6), troncoMat); v.rotation.z = Math.PI / 2; v.position.y = 1.9; secadero.add(v);
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.2, 8, 8), pbr('curly_teddy_natural', 1.5, { color: 0xb08a62, side: THREE.DoubleSide })); pl.position.y = 1.3; pl.castShadow = true; secadero.add(pl); }

// ---------- hoguera: piedras CC0, llamas animadas, chispas, humo y luz que parpadea
const FUEGO = V3(0, 0, 0);
pon('stone_fire_pit', 0, 0, 0, 1.0, 0);
const llamaTex = (() => { const c = document.createElement('canvas'); c.width = 128; c.height = 256; const x = c.getContext('2d');
  const g = x.createRadialGradient(64, 190, 6, 64, 170, 110); g.addColorStop(0, 'rgba(255,250,210,1)'); g.addColorStop(0.25, 'rgba(255,190,60,.95)'); g.addColorStop(0.6, 'rgba(240,90,20,.55)'); g.addColorStop(1, 'rgba(120,20,0,0)');
  x.fillStyle = g; x.beginPath(); x.moveTo(64, 10); x.bezierCurveTo(130, 120, 120, 250, 64, 250); x.bezierCurveTo(8, 250, -2, 120, 64, 10); x.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const llamas = [];
for (let i = 0; i < 9; i++) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: llamaTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false }));
  m.userData = { a: rnd() * 6, r: 0.08 + rnd() * 0.22, f: 0.8 + rnd() }; S.add(m); llamas.push(m); }
const luzFuego = new THREE.PointLight(0xff8a2a, 10, 14, 1.6); luzFuego.position.set(0, 0.8, 0); luzFuego.castShadow = true; luzFuego.shadow.mapSize.set(1024, 1024); S.add(luzFuego);
const humoTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const g = x.createRadialGradient(64, 64, 4, 64, 64, 62);
  g.addColorStop(0, 'rgba(200,200,205,.5)'); g.addColorStop(1, 'rgba(200,200,205,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
const humo = []; for (let i = 0; i < 14; i++) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: humoTex, transparent: true, depthWrite: false })); m.userData.f = i / 14; S.add(m); humo.push(m); }
// nieve que cae
const copos = (() => { const n = 2500, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { p[i * 3] = (rnd() - 0.5) * 40; p[i * 3 + 1] = rnd() * 14; p[i * 3 + 2] = (rnd() - 0.5) * 40; }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.userData.base = p.slice();
  const m = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 0.05, transparent: true, opacity: 0.85, depthWrite: false })); S.add(m); return m; })();

// ---------- personajes: Jager (original, con capa de piel) y la tribu (misma familia de dibujo, otra ropa y pelo)
const capaMat = pbr('curly_teddy_natural', 1, { color: 0xa98058 });
function capa(J) { const c = new THREE.Mesh(new THREE.SphereGeometry(0.3, 24, 12, 0, Math.PI * 2, 0, 1.1), capaMat); c.scale.set(1.2, 0.55, 0.95); c.position.y = 0.62; c.castShadow = true; J.tronco.add(c); }
function tribu({ pelo = 0x2a1a10, ropa = 0xc09a70, larga = false, barba = false, alto = 1 } = {}) {
  const J = new Jager();
  const cuero = pbr('brown_leather', 1, { color: ropa });
  J.root.traverse(o => { if (!o.isMesh || !o.material || !o.material.color) return;
    const m = o.material;
    if (m.map && !m.transparent) o.material = cuero;                                   // camiseta y pantalón → piel curtida
    else if (m.color.getHex() === 0xf4f4f4 || m.color.getHex() === 0xd8202a || m.color.getHex() === 0xf6f6f6 || m.color.getHex() === 0x9a9aa2 || m.color.getHex() === 0xf2f2f2) o.material = new THREE.MeshStandardMaterial({ color: 0x5c4030, roughness: 1 });   // calzado y medias → botas de piel
    else if (m.color.getHex() === 0x5a3519 || m.color.getHex() === 0xe0b55a) o.material = new THREE.MeshStandardMaterial({ color: pelo, roughness: 0.8 });
    else if (m.color.getHex() === 0x141418) o.material = cuero; });
  if (larga) { const h = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.2, 0.55, 16, 1, true, Math.PI * 0.75, Math.PI * 1.5), new THREE.MeshStandardMaterial({ color: pelo, roughness: 0.8, side: THREE.DoubleSide })); h.position.set(0, -0.12, -0.04); h.castShadow = true; J.cabeza.add(h); }
  if (barba) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.2, 16, 10, 0, Math.PI * 2, Math.PI * 0.55, Math.PI * 0.45), new THREE.MeshStandardMaterial({ color: pelo, roughness: 0.9 })); b.position.set(0, -0.12, 0.12); b.scale.set(1, 1, 0.7); J.cabeza.add(b); }
  capa(J); J.root.scale.setScalar(0.74 * alto); S.add(J.root); return J;
}
const J = new Jager(); J.root.scale.setScalar(0.74); S.add(J.root);
const brutus = tribu({ pelo: 0x1a120c, ropa: 0xb08860, barba: true, alto: 1.12 });
const ana = tribu({ pelo: 0x8a3a1a, ropa: 0xd8b088, larga: true });
const t3 = tribu({ pelo: 0x2a1a10, ropa: 0xc09a70, larga: true, alto: 0.95 });
const t4 = tribu({ pelo: 0x3a2414, ropa: 0xa07a58, barba: true });
const moderno = tribu({ pelo: 0x2a2a2a, ropa: 0x3d6fb4 });   // turista de hoy (sudadera azul) para el gag del cerebro
// atrezo de mano
const garrote = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.11, 0.9, 8), troncoMat); garrote.position.y = -0.1; garrote.rotation.x = Math.PI / 2;
brutus.bD.mano.add(garrote);
const huesoMano = hueso(0.42); J.bD.mano.add(huesoMano); huesoMano.position.set(0, -0.03, 0.05); huesoMano.rotation.y = Math.PI / 2;
const piedraMano = new THREE.Mesh(new THREE.DodecahedronGeometry(0.08), new THREE.MeshStandardMaterial({ color: 0x7a7670, roughness: 0.9, flatShading: true })); J.bI.mano.add(piedraMano);
const lanzaMat = new THREE.MeshStandardMaterial({ color: 0x8a6a48, roughness: 0.8 });
function lanza() { const g = new THREE.Group(); const a = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 2.2, 6), lanzaMat); a.rotation.x = Math.PI / 2; g.add(a);
  const p = new THREE.Mesh(new THREE.ConeGeometry(0.04, 0.16, 6), new THREE.MeshStandardMaterial({ color: 0x3a3a40, roughness: 0.4, metalness: 0.2 })); p.rotation.x = Math.PI / 2; p.position.z = 1.0; g.add(p); g.traverse(o => o.castShadow = true); return g; }
const lanzaVuela = lanza(); S.add(lanzaVuela);
const propulsor = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.03, 0.55), lanzaMat); J.bD.mano.add(propulsor); propulsor.position.set(0, -0.03, 0.2);
const lanzaMano = lanza(); J.bD.mano.add(lanzaMano); lanzaMano.position.set(0, 0.02, 0.6);
const antorcha = new THREE.Group(); { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.03, 0.6, 6), troncoMat); antorcha.add(p);
  const f = new THREE.Sprite(new THREE.SpriteMaterial({ map: llamaTex, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); f.scale.set(0.25, 0.45, 1); f.position.y = 0.42; antorcha.add(f); }
J.bI.mano.add(antorcha); antorcha.position.y = -0.05; antorcha.rotation.x = Math.PI;
const luzAntorcha = new THREE.PointLight(0xff9a40, 0, 6, 1.5); S.add(luzAntorcha);

// ---------- animales: reno (el «dinosaurio») y lobos (ojos en la oscuridad)
function reno() { const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: 0x8a6a4e, roughness: 0.9 }), cl2 = new THREE.MeshStandardMaterial({ color: 0xe8dccb, roughness: 0.9 });
  const c = new THREE.Mesh(new THREE.CapsuleGeometry(0.28, 0.7, 6, 12), m); c.rotation.z = Math.PI / 2; c.position.y = 1.0; g.add(c);
  const cu = new THREE.Mesh(new THREE.CapsuleGeometry(0.13, 0.4, 6, 10), m); cu.position.set(0.55, 1.35, 0); cu.rotation.z = -0.6; g.add(cu);
  const ca = new THREE.Mesh(new THREE.CapsuleGeometry(0.12, 0.25, 6, 10), m); ca.position.set(0.8, 1.55, 0); ca.rotation.z = Math.PI / 2 - 0.3; g.add(ca);
  for (const s of [-1, 1]) { const a = new THREE.Group(); a.position.set(0.72, 1.7, s * 0.08); g.add(a);
    for (let k = 0; k < 4; k++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.02, 0.3, 5), cl2); r.position.set(-0.05 * k, 0.12 + k * 0.1, s * 0.05 * k); r.rotation.set(s * 0.4, 0, -0.3 - k * 0.1); a.add(r); } }
  const patas = []; for (const [x, z] of [[0.38, 0.14], [0.38, -0.14], [-0.38, 0.14], [-0.38, -0.14]]) { const p = new THREE.Group(); p.position.set(x, 0.85, z); const l = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.035, 0.85, 6), m); l.position.y = -0.42; p.add(l); g.add(p); patas.push(p); }
  g.userData.patas = patas; g.traverse(o => o.castShadow = true); S.add(g); return g; }
const R1 = reno(); R1.scale.setScalar(0.55);
const sombraRex = (() => { const c = document.createElement('canvas'); c.width = 1024; c.height = 768; const x = c.getContext('2d'); x.fillStyle = 'rgba(10,8,8,0.82)';
  x.beginPath(); x.moveTo(80, 640); x.lineTo(230, 420); x.lineTo(420, 330); x.lineTo(560, 220); x.lineTo(640, 120); x.lineTo(800, 90); x.lineTo(900, 140); x.lineTo(860, 190); x.lineTo(760, 200); x.lineTo(720, 260);
  x.lineTo(660, 300); x.lineTo(690, 360); x.lineTo(640, 350); x.lineTo(600, 420); x.lineTo(620, 640); x.lineTo(560, 640); x.lineTo(530, 480); x.lineTo(430, 500); x.lineTo(420, 640); x.lineTo(360, 640); x.lineTo(360, 480); x.closePath(); x.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(7, 5.25), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false })); S.add(m); return m; })();
const ojos = []; for (let i = 0; i < 3; i++) { const g = new THREE.Group(); for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffe066, fog: false })); e.position.x = s * 0.09; g.add(e); } g.position.set(-4 + i * 3.6, 0.75, 13 + i); S.add(g); ojos.push(g); }

// ---------- Altamira: pared con bisonte en ocre y la mano en negativo que aparece
const paredArte = (() => { const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const x = c.getContext('2d');
  const bisonte = (ox, oy, sc, flip) => { x.save(); x.translate(ox, oy); x.scale(flip ? -sc : sc, sc);
    // cuerpo con joroba, cabeza baja, cuernos y patas; relleno ocre con manchas negras y contorno de carbón
    x.beginPath(); x.moveTo(-210, 10); x.bezierCurveTo(-230, -60, -170, -110, -90, -112); x.bezierCurveTo(-40, -150, 40, -150, 90, -110);
    x.bezierCurveTo(150, -100, 190, -70, 205, -20); x.bezierCurveTo(230, -10, 240, 30, 220, 55); x.bezierCurveTo(200, 75, 175, 70, 165, 50);
    x.lineTo(150, 60); x.lineTo(158, 140); x.lineTo(136, 142); x.lineTo(118, 70); x.lineTo(-60, 70); x.lineTo(-70, 140); x.lineTo(-92, 142); x.lineTo(-100, 68);
    x.bezierCurveTo(-150, 70, -200, 50, -210, 10); x.closePath();
    const g = x.createLinearGradient(0, -150, 0, 80); g.addColorStop(0, '#5a1e10'); g.addColorStop(0.45, '#b3401f'); g.addColorStop(1, '#c86a3a');
    x.fillStyle = g; x.fill(); x.lineWidth = 9; x.strokeStyle = '#17100c'; x.stroke();
    x.fillStyle = 'rgba(23,16,12,0.75)'; x.beginPath(); x.ellipse(10, -105, 95, 30, -0.1, 0, 7); x.fill();   // joroba oscura
    x.beginPath(); x.ellipse(195, 15, 30, 40, 0.2, 0, 7); x.fill();                                         // cara
    x.lineWidth = 7; x.beginPath(); x.moveTo(205, -18); x.quadraticCurveTo(240, -60, 215, -80); x.stroke();   // cuerno
    x.beginPath(); x.moveTo(-205, 5); x.quadraticCurveTo(-250, 10, -240, 60); x.stroke();                      // cola
    x.restore(); };
  bisonte(330, 250, 1.0, false); bisonte(780, 300, 0.62, true);
  x.fillStyle = 'rgba(25,18,14,0.8)'; for (let i = 0; i < 14; i++) { x.beginPath(); x.arc(560 + (i % 7) * 22, 440 + Math.floor(i / 7) * 22, 6, 0, 7); x.fill(); }   // puntos rituales
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 1.5), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 1, depthWrite: false, opacity: 0.88 })); m.position.set(59.8, 2.45, -2.86); S.add(m); return m; })();
const manoNeg = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
  const g = x.createRadialGradient(256, 256, 60, 256, 256, 240); g.addColorStop(0, 'rgba(170,40,25,.95)'); g.addColorStop(1, 'rgba(170,40,25,0)'); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  x.globalCompositeOperation = 'destination-out'; x.fillStyle = '#000';
  x.beginPath(); x.ellipse(256, 320, 70, 85, 0, 0, 7); x.fill();
  for (const [dx, l, a] of [[-60, 120, -0.35], [-25, 150, -0.1], [10, 160, 0], [45, 145, 0.12], [80, 90, 0.7]]) { x.save(); x.translate(256 + dx, 280); x.rotate(a); x.beginPath(); x.roundRect(-16, -l, 32, l, 16); x.fill(); x.restore(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.1), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 1, depthWrite: false, opacity: 0 })); m.position.set(61.5, 1.95, -2.84); S.add(m); return m; })();
const soplo = (() => { const n = 400, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xb03a22, size: 0.025, transparent: true, opacity: 0.9, depthWrite: false })); S.add(m); return m; })();

// ---------- cerebros (gag: el de Jager, más grande que el del turista de hoy)
function cerebro(r) { const g = new THREE.IcosahedronGeometry(r, 5); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const v = V3(p.getX(i), p.getY(i), p.getZ(i)); const n = 1 + 0.06 * Math.sin(v.x * 40) * Math.sin(v.y * 37) * Math.sin(v.z * 43) - (Math.abs(v.x) < r * 0.06 ? 0.08 : 0); v.multiplyScalar(n); p.setXYZ(i, v.x, v.y * 0.85, v.z * 1.15); }
  g.computeVertexNormals(); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0xf08aa0, roughness: 0.45, emissive: 0x401018, emissiveIntensity: 0.3 })); m.castShadow = true; S.add(m); return m; }
const cerJ = cerebro(0.36), cerM = cerebro(0.31);
const movil = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.15, 0.012), new THREE.MeshStandardMaterial({ color: 0x111111, emissive: 0x88bbff, emissiveIntensity: 0.6 })); moderno.bD.mano.add(movil); movil.position.set(0, -0.05, 0.04);

// ---------- rótulos (pocos y grandes, uno cada vez)
const rot = document.getElementById('rot'), flash = document.getElementById('flash');

// ---------- PLANOS: [t0, t1, función de colocación, cámara]
// cámara: p0,p1 (posición inicio/fin), t0,t1 (a dónde mira), fov, foco (distancia al objetivo para el bokeh)
const P = [];
function plano(t0, t1, pone, camara, texto) { P.push({ t0, t1, pone, camara, texto }); }
const todos = [J, brutus, ana, t3, t4, moderno];
function base() {   // estado por defecto: la tribu trabajando en el campamento
  for (const p of todos) { p.root.visible = true; p.root.rotation.set(0, 0, 0); }
  suelo.visible = true; copos.visible = true; moderno.root.visible = false; R1.visible = false; sombraRex.visible = false; lanzaVuela.visible = false; cerJ.visible = cerM.visible = false;
  huesoMano.visible = piedraMano.visible = propulsor.visible = lanzaMano.visible = antorcha.visible = false; garrote.visible = true; luzAntorcha.intensity = 0;
  manoNeg.material.opacity = 0; soplo.visible = false; ojos.forEach(o => o.visible = false);
  brutus.root.position.set(2.4, 0, -1.2); brutus.root.rotation.y = -0.7;
  ana.root.position.set(-5.4, 0, -0.2); ana.root.rotation.y = 2.5;        // raspa la piel del secadero
  t3.root.position.set(-1.6, 0, 1.6); t3.root.rotation.y = 2.4;           // aviva el fuego
  t4.root.position.set(4.2, 0, 1.8); t4.root.rotation.y = -2.0;           // talla sílex
}
const pose = (A, B, k) => mezclaPose(POSES[A] || A, POSES[B] || B, k);
const raspa = (t) => ({ brazoD: [0.4, 1.2 + Math.sin(t * 7) * 0.4], frenteD: 1.1 + Math.sin(t * 7) * 0.3, brazoI: [0.3, 1.0], frenteI: 0.9, inclina: 0.18, expr: 'normal' });
const talla = (t) => ({ brazoD: [0.3, 1.8 - Math.abs(Math.sin(t * 6)) * 0.9], frenteD: 0.9, brazoI: [0.3, 1.5], frenteI: 0.7, alturaCadera: -0.38, piernaI: [1.3, 1.6], piernaD: [1.3, 1.6], inclina: 0.3, expr: 'normal' });
const aviva = (t) => ({ brazoD: [0.4, 0.6], frenteD: 1.3 + Math.sin(t * 3) * 0.2, brazoI: [0.3, 0.6], frenteI: 1.2, alturaCadera: -0.38, piernaI: [1.3, 1.6], piernaD: [1.3, 1.6], inclina: 0.35, expr: 'feliz' });
function fondoTribu(t) { ana.aplica(raspa(t), t); t3.aplica(aviva(t), t); t4.aplica(talla(t + 1), t); brutus.aplica(POSES.normal, t); }

// S1 · «No vives dentro de una cueva»: desde la oscuridad de la cueva hacia la luz del campamento, en la entrada
plano(0, 1.75, (t, u) => { base(); fondoTribu(t); J.root.position.set(-1.6, 0, lerp(-7.6, -3.6, u)); J.root.rotation.y = 0.15; J.aplica(mezclaPose(andar(t), { expr: 'feliz' }, 0.5), t); },
  { p0: V3(-2.3, 1.5, -10.2), p1: V3(-2.2, 1.7, -6.4), t0: V3(-1.4, 1.2, -2), t1: V3(-0.6, 1.0, 1.5), fov: 40, foco: 4 });
// S2 · «No vas a ver un dinosaurio»: sombra de T-rex en la roca… es un reno pequeñito delante del fuego
plano(1.75, 3.35, (t, u) => { base(); fondoTribu(t); J.root.position.set(1.4, 0, -2.4); J.root.rotation.y = 0.5;
  sombraRex.visible = true; sombraRex.position.set(-1.6, 2.6, -6.0); sombraRex.rotation.y = 0.15; sombraRex.material.opacity = 1 - ease((u - 0.62) / 0.25);
  R1.visible = true; R1.position.set(0.3, 0, 1.4); R1.rotation.y = 2.6;
  J.aplica(u < 0.6 ? POSES.miedo : pose('miedo', { ...POSES.normal, expr: 'duda', mirar: -0.6 }, ease((u - 0.6) / 0.2)), t); },
  { p0: V3(3.6, 1.2, 2.6), p1: V3(3.2, 1.4, 3.6), t0: V3(-0.5, 2.0, -5), t1: V3(0.4, 0.8, 1.0), fov: 40, foco: 5 });
// S3 · «Y nadie arrastra a nadie del pelo»: el bruto va a por la melena de Ana… y es Ana quien se lo lleva a rastras del pie
plano(3.35, 5.6, (t, u) => { base(); fondoTribu(t);
  const k = ease((u - 0.35) / 0.65);
  ana.root.position.set(lerp(-0.4, -3.4, k), 0, lerp(2.4, 3.4, k)); ana.root.rotation.y = u < 0.35 ? 1.2 : -1.9;
  ana.aplica(u < 0.35 ? { ...POSES.enfado } : mezclaPose(andar(t, 0.7), { brazoD: [0.3, 0.1], frenteD: -0.9, brazoI: [0.3, 0.1], frenteI: -0.9, inclina: 0.25, expr: 'feliz' }, 0.8), t);
  if (u < 0.35) { brutus.root.position.set(1.1, 0, 2.6); brutus.root.rotation.y = -1.4; brutus.aplica({ brazoI: [1.2, 0.4], frenteI: 1.2, brazoD: [0.3, 0.3], expr: 'feliz' }, t); }
  else { brutus.root.position.set(lerp(-0.4, -3.4, k) + 0.35, 0.14, lerp(2.4, 3.4, k) + 0.1); brutus.root.rotation.set(-Math.PI / 2, 0, -1.75); brutus.aplica({ ...POSES.dormido, expr: 'sorpresa', brazoI: [2.6, 0.2], brazoD: [2.6, 0.2] }, t); }
  J.root.position.set(1.8, 0, 4.4); J.root.rotation.y = -2.4; J.aplica({ ...POSES.manosCabeza, expr: 'feliz' }, t); },
  { p0: V3(0.2, 1.2, 6.2), p1: V3(-1.9, 1.1, 6.3), t0: V3(0.2, 0.9, 2.6), t1: V3(-2.2, 0.6, 3.3), fov: 36, foco: 3.4 }, null);
// S4 · «Hoy vas a comer tuétano para desayunar»: primer plano, golpe de piedra al hueso y sorbo
plano(5.6, 8.1, (t, u) => { base(); fondoTribu(t); J.root.position.set(2.1, 0, 2.0); J.root.rotation.y = -0.5; huesoMano.visible = piedraMano.visible = u < 0.7;
  const golpe = u < 0.55 ? Math.abs(Math.sin(u * 22)) : 0;
  J.aplica(u < 0.55 ? { brazoD: [0.35, 1.5], frenteD: 1.1, brazoI: [0.5, 1.2 + golpe * 0.6], frenteI: 1.0 + golpe * 0.4, expr: 'normal', alturaCadera: -0.3, piernaI: [1.1, 1.5], piernaD: [1.1, 1.5], inclina: 0.25 }
    : { brazoD: [0.35, 2.3], frenteD: 1.5, brazoI: [0.3, 0.3], expr: 'feliz', alturaCadera: -0.3, piernaI: [1.1, 1.5], piernaD: [1.1, 1.5], cabezaX: -0.15 }, t, u > 0.6 ? 0.5 : 0); },
  { p0: V3(3.9, 1.15, 4.6), p1: V3(3.6, 1.1, 4.2), t0: V3(2.0, 0.95, 2.0), t1: V3(2.0, 1.0, 2.0), fov: 34, foco: 3.0 }, 'TUÉTANO');
// S5 · «vas a cazar con el invento más moderno del momento»: lanzamiento con propulsor y la cámara sigue la lanza
plano(8.1, 11.05, (t, u) => { base(); fondoTribu(t); J.root.position.set(-3, 0, 6); J.root.rotation.y = 1.4; propulsor.visible = true; lanzaMano.visible = u < 0.3;
  const k = cl((u - 0.25) / 0.05);
  J.aplica(u < 0.25 ? { brazoD: [1.2, 1.2], frenteD: -0.9, brazoI: [0.9, 0.2], frenteI: 1.3, giraTronco: 0.5, expr: 'enfado' } : { brazoD: [1.0, 0.1], frenteD: 1.6, brazoI: [0.4, 0.3], giraTronco: -0.4, inclina: 0.15, expr: 'feliz' }, t);
  const v = cl((u - 0.3) / 0.6); lanzaVuela.visible = u >= 0.3;
  lanzaVuela.position.set(lerp(-2.4, 9.5, v), 1.7 + Math.sin(v * Math.PI) * 1.4 - v * 0.9, 6 + v * 0.6); lanzaVuela.rotation.y = Math.PI / 2 - 0.05; lanzaVuela.rotation.x = lerp(-0.4, 0.5, v);
  R1.visible = true; const huye = ease((u - 0.8) / 0.2); R1.position.set(10.4 + huye * 6, 0, 6.6); R1.rotation.y = huye > 0 ? 0 : -Math.PI / 2;
  R1.userData.patas.forEach((p, i) => p.rotation.z = huye > 0 ? Math.sin(t * 18 + i * 1.6) * 0.6 : 0); },
  null, 'PROPULSOR');
P[P.length - 1].camara = (u) => u < 0.3 ? { p: V3(-4.6, 1.3, 7.9), t: V3(-2.6, 1.3, 6.1), fov: 36, foco: 2.6 }
  : { p: V3(lerp(-1.5, 7.0, eo((u - 0.3) / 0.6)), 1.9, 9.6), t: V3(lerp(-0.5, 10.0, eo((u - 0.3) / 0.6)), 1.4, 6.2), fov: 40, foco: 4 };
// S6 · «vas a pintar en Altamira»: antorcha, bisonte y la mano en negativo que aparece al soplar el ocre
plano(11.05, 12.75, (t, u) => { base(); fondoTribu(t); suelo.visible = false; copos.visible = false; J.root.position.set(61.3, 0, -1.4); J.root.rotation.y = Math.PI; antorcha.visible = true;
  luzAntorcha.intensity = 9 + Math.sin(t * 23) * 1.5; luzAntorcha.position.set(60.5, 1.9, -1.8);
  J.aplica({ brazoD: [0.9, 0.3], frenteD: 1.4, brazoI: [0.6, 1.4], frenteI: 0.8, expr: 'normal', cabezaX: -0.1 }, t);
  manoNeg.material.opacity = ease((u - 0.2) / 0.6); soplo.visible = u > 0.15 && u < 0.85;
  const p = soplo.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const f = ((i * 0.618 + t * 2.5) % 1); p.setXYZ(i, 61.1 + Math.sin(i * 12.9) * 0.3 * f + 0.4 * f, 1.95 + Math.sin(i * 7.3) * 0.28 * f, -1.8 - f * 1.0); } p.needsUpdate = true; },
  { p0: V3(59.0, 1.6, 1.6), p1: V3(59.4, 1.65, 1.2), t0: V3(60.6, 2.1, -2.9), t1: V3(60.8, 2.1, -2.9), fov: 46, foco: 4.0 }, 'ALTAMIRA');
// S7 · «y vas a descubrir que tu cerebro era más grande que el de ahora»: Jager contra el turista de hoy, cerebros flotando
plano(12.75, 16.4, (t, u) => { base(); fondoTribu(t); moderno.root.visible = true;
  J.root.position.set(-0.7, 0, 3.2); J.root.rotation.y = 0.35; moderno.root.position.set(0.7, 0, 3.2); moderno.root.rotation.y = -0.35;
  moderno.aplica({ brazoD: [0.3, 2.0], frenteD: 1.0, brazoI: [0.2, 0.3], cabezaX: 0.35, expr: u > 0.55 ? 'sorpresa' : 'normal' }, t);
  J.aplica(u < 0.5 ? { brazoD: [2.0, 2.4], frenteD: 0.3, brazoI: [0.2, 0.3], expr: 'feliz' } : { brazoI: [0.6, 2.0], brazoD: [0.6, 2.0], frenteI: -0.2, frenteD: -0.2, expr: 'feliz', cabezaX: -0.15 }, t, 0);
  cerJ.visible = cerM.visible = true; const s1 = spring((u - 0.15) * 3), s2 = spring((u - 0.3) * 3);
  cerJ.position.set(-0.75, 2.25 + Math.sin(t * 2) * 0.03, 3.2); cerJ.scale.setScalar(Math.max(0.001, s1)); cerJ.rotation.y = t * 0.6;
  cerM.position.set(0.75, 2.15 + Math.sin(t * 2 + 1) * 0.03, 3.2); cerM.scale.setScalar(Math.max(0.001, s2 * 0.88)); cerM.rotation.y = -t * 0.6; },
  { p0: V3(0, 1.5, 7.6), p1: V3(0, 1.6, 6.6), t0: V3(0, 1.6, 3.2), t1: V3(0, 1.7, 3.2), fov: 38, foco: 3.8 }, 'CEREBRO +10 %');
// S8 · «La pregunta de siempre»: Jager se gira a cámara, cae la tarde
plano(16.4, 17.9, (t, u) => { base(); fondoTribu(t); J.root.position.set(0.4, 0, 2.6); J.root.rotation.y = lerp(1.2, 0.1, ease(u / 0.4)); J.aplica({ ...POSES.piensa }, t); },
  { p0: V3(0.9, 1.45, 5.4), p1: V3(0.8, 1.5, 4.9), t0: V3(0.4, 1.4, 2.6), t1: V3(0.4, 1.45, 2.6), fov: 34, foco: 2.6 });
// S9 · «¿sobrevivirías un día en la prehistoria?»: plano heroico contrapicado, órbita, ojos de lobo en el bosque
plano(17.9, 20.35, (t, u) => { base(); fondoTribu(t); t3.root.visible = brutus.root.visible = false; J.root.position.set(0, 0, 3.2); J.root.rotation.y = Math.PI; J.aplica({ ...POSES.normal, expr: 'duda', brazoD: [0.25, 0.4], brazoI: [0.25, 0.4] }, t);
  ojos.forEach((o, i) => { o.visible = u > 0.25 + i * 0.12; }); },
  (u) => { const a = lerp(-0.6, 0.5, ease(u)); return { p: V3(Math.sin(a) * 3.2, 0.45, 3.2 - Math.cos(a) * 3.2), t: V3(0, 1.4, 7.5), fov: 42, foco: 3.2 }; }, '¿SOBREVIVIRÍAS?');
// S10 · «Vamos a comprobarlo»: coge la lanza, asiente y echa a andar hacia el bosque; grúa arriba
plano(20.35, 22.15, (t, u) => { base(); fondoTribu(t); lanzaMano.visible = true; const k = ease((u - 0.35) / 0.65);
  J.root.position.set(0, 0, lerp(3.2, 6.2, k)); J.root.rotation.y = 0;
  J.aplica(u < 0.35 ? { ...POSES.feliz, cabezaX: Math.sin(u * 40) * 0.12, brazoD: [0.4, 1.4], frenteD: 0.6 } : mezclaPose(andar(t), { brazoD: [0.4, 1.4], frenteD: 0.6, expr: 'feliz' }, 0.6), t); },
  { p0: V3(1.4, 1.0, 0.6), p1: V3(1.0, 4.0, -1.6), t0: V3(0, 1.2, 3.6), t1: V3(0, 1.0, 7.0), fov: 40, foco: 5 });

// ---------- tiempo
function tarde(tb) { return ease((tb - 15.5) / 3); }   // 0 = mañana, 1 = atardecer
window.renderAt = function (tb) {
  const e = P.find(p => tb >= p.t0 && tb < p.t1) || P[P.length - 1];
  const u = cl((tb - e.t0) / (e.t1 - e.t0)), lt = tb - e.t0;
  const voz = Math.min(1, (env[Math.min(env.length - 1, Math.floor((tb + CORTE) * FPS))] || 0) * 1.25);
  e.pone(tb, u);
  // boca: Jager habla (la voz es la suya) salvo en los planos donde come o tiene la boca ocupada
  const v = [3, 6].includes(P.indexOf(e)) ? 0 : voz;
  J.cara.dibuja(J.cara.k.split('|')[0] || 'normal', v, 0, 0);
  // luz del día → atardecer
  const ta = tarde(tb);
  sol.intensity = lerp(2.2, 0.6, ta); sol.color.setHSL(lerp(0.09, 0.05, ta), 0.8, lerp(0.92, 0.65, ta));
  S.environmentIntensity = lerp(0.55, 0.22, ta); S.backgroundIntensity = lerp(0.75, 0.3, ta); R.toneMappingExposure = lerp(0.95, 0.85, ta);
  S.fog.color.setRGB(lerp(0.79, 0.22, ta), lerp(0.83, 0.2, ta), lerp(0.88, 0.3, ta));
  // fuego, humo, nieve
  const fl = 1 + Math.sin(tb * 17) * 0.12 + Math.sin(tb * 31) * 0.08;
  luzFuego.intensity = lerp(8, 18, ta) * fl;
  llamas.forEach((m, i) => { const d = m.userData; const h = 0.55 + 0.25 * Math.sin(tb * 9 * d.f + d.a);
    m.position.set(Math.sin(d.a + tb * 0.7) * d.r, 0.28 + h * 0.45, Math.cos(d.a + tb * 0.6) * d.r); m.scale.set(0.34 * h + 0.1, 0.75 * h + 0.2, 1); });
  humo.forEach(m => { const f = (m.userData.f + tb * 0.12) % 1; m.position.set(Math.sin(f * 7) * 0.3 + f * 0.6, 0.9 + f * 5, f * 0.3); m.scale.setScalar(0.5 + f * 2.2); m.material.opacity = 0.35 * (1 - f); });
  const cp = copos.geometry.attributes.position, bs = copos.geometry.userData.base;
  for (let i = 0; i < cp.count; i++) { cp.setX(i, bs[i * 3] + Math.sin(tb * 0.8 + i) * 0.3); cp.setY(i, ((bs[i * 3 + 1] - tb * 0.9) % 14 + 14) % 14); } cp.needsUpdate = true;
  // cámara
  let c;
  if (typeof e.camara === 'function') { const r = e.camara(u); c = { p: r.p, t: r.t, fov: r.fov, foco: r.foco }; }
  else { const k = ease(u); c = { p: e.camara.p0.clone().lerp(e.camara.p1, k), t: e.camara.t0.clone().lerp(e.camara.t1, k), fov: e.camara.fov, foco: e.camara.foco }; }
  cam.position.copy(c.p); cam.position.x += Math.sin(tb * 1.3) * 0.02; cam.position.y += Math.sin(tb * 1.9) * 0.015;
  cam.lookAt(c.t); cam.fov = c.fov; cam.updateProjectionMatrix();
  copos.position.set(cam.position.x, 0, cam.position.z);
  bokeh.uniforms.focus.value = c.foco; bokeh.uniforms.aperture.value = 0.0011;
  // rótulo
  if (e.texto) { const a = cl(lt / 0.15) * cl((e.t1 - tb) / 0.15); rot.textContent = e.texto; rot.className = /\d|¿/.test(e.texto) ? 'am' : ''; rot.style.opacity = a;
    rot.style.transform = `translateX(-50%) scale(${0.7 + 0.3 * spring(lt * 1.6)})`; } else rot.style.opacity = 0;
  flash.style.opacity = lt < 0.08 && P.indexOf(e) > 0 ? 0.25 * (1 - lt / 0.08) : 0;
  comp.render();
};
function spring(x) { return x <= 0 ? 0 : 1 - Math.exp(-6 * x) * Math.cos(10 * x); }
await Promise.all(CARGAS);
window.duracion = 22.15;
window.ready = true;
