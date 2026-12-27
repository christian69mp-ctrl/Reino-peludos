// PILOTO M · decorados del n.º 9 (sanguijuelas, París, 1833).
// Sin tiempos de voz: solo fondos, personajes y props. renderAt(i) muestra la postal i (encuadres de los planos 1:55-2:31 del guion visual v3).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Jager, POSES, andar } from './jager.js';

const W = 1920, H = 1080;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const hash = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
await document.fonts.load('800 100px "Inter Display"', 'Aá');

const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(R.domElement);
const S = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(38, W / H, 0.03, 400);
const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.3, 0.5, 0.82); comp.addPass(bloom); comp.addPass(new OutputPass());

const PH = 'assets/ph/'; const pmrem = new THREE.PMREMGenerator(R); const ENV = {};
for (const h of ['misty_pines', 'fireplace']) { const x = await new RGBELoader().loadAsync(`${PH}hdri/${h}_2k.hdr`); x.mapping = THREE.EquirectangularReflectionMapping; ENV[h] = pmrem.fromEquirectangular(x).texture; ENV[h + '_bg'] = x; }
const TL = new THREE.TextureLoader(); const CARGAS = [];
function pbr(nombre, rep, extra = {}) {
  const t = (k, srgb) => { const x = TL.load(`${PH}t/${nombre}/${k}.jpg`); CARGAS.push(new Promise(r => { const i = setInterval(() => { if (x.image && x.image.width) { clearInterval(i); r(); } }, 50); })); x.wrapS = x.wrapT = THREE.RepeatWrapping; x.repeat.set(rep[0] ?? rep, rep[1] ?? rep); if (srgb) x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; return x; };
  return new THREE.MeshStandardMaterial({ map: t('Diffuse', true), normalMap: t('nor_gl'), roughnessMap: t('Rough'), roughness: 1, ...extra });
}
const gl = new GLTFLoader(); const MOD = {};
await Promise.all(['wooden_stool_01', 'wooden_bucket_01', 'painted_wooden_table', 'wooden_bookshelf_worn', 'rock_07', 'rock_09', 'boulder_01', 'tree_stump_01', 'wooden_crate_01']
  .map(n => gl.loadAsync(`${PH}m/${n}/${n}_1k.gltf`).then(g => { g.scene.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); MOD[n] = g.scene; })));
function pon(grupo, n, x, y, z, s = 1, ry = 0) { const o = MOD[n].clone(true); o.position.set(x, y, z); o.scale.setScalar(s); o.rotation.y = ry; grupo.add(o); return o; }
function caja(g, w, h, d, mat, x, y, z, ry = 0) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; g.add(m); return m; }
function cil(g, rt, rb, h, mat, x, y, z, seg = 16) { const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; g.add(m); return m; }
const mat = (color, rough = 0.7, metal = 0, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, ...extra });
const G = { sala: new THREE.Group(), estanque: new THREE.Group() }; S.add(G.sala, G.estanque);
const OFF = 100;

// ===== SALA DEL HOSPITAL (París, 1833): nave larga, ventanales en arco con luz fría, camas de hierro en fila
const PROPS = {}; const CAMAS = [];
const DIA = new THREE.HemisphereLight(0xe8f0ff, 0x8a7a68, 0); S.add(DIA);
{
  const g = G.sala;
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 30), pbr('old_wood_floor', [4, 12], { color: 0xc8b8a0 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('white_plaster_02', [6, 1.5], { color: 0xe6e2d8 });
  for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(30, 6), yeso); m.position.set(s * 5, 3, 0); m.rotation.y = -s * Math.PI / 2; m.receiveShadow = true; g.add(m); }
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(10, 6), yeso); fondo.position.set(0, 3, -15); g.add(fondo);
  const techo = new THREE.Mesh(new THREE.PlaneGeometry(10, 30), mat(0xe2ddd2, 0.95)); techo.rotation.x = Math.PI / 2; techo.position.y = 6; g.add(techo);
  for (let z = -14; z <= 14; z += 1.75) caja(g, 10, 0.25, 0.22, mat(0x5a4030, 0.8), 0, 5.85, z);
  // ventanales en arco (izquierda) con luz de día fría
  const cielo = new THREE.MeshBasicMaterial({ color: 0xcfe0f4 });
  for (let z = -12.25; z <= 12.25; z += 3.5) {
    const v = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 2.6), cielo); v.position.set(-4.98, 3.3, z); v.rotation.y = Math.PI / 2; g.add(v);
    const a = new THREE.Mesh(new THREE.CircleGeometry(0.65, 20, 0, Math.PI), cielo); a.position.set(-4.98, 4.6, z); a.rotation.y = Math.PI / 2; g.add(a);
    caja(g, 0.05, 2.6, 0.05, mat(0x3a3a3a, 0.6), -4.96, 3.3, z); caja(g, 0.05, 0.05, 1.3, mat(0x3a3a3a, 0.6), -4.96, 3.6, z);
    const sp = new THREE.SpotLight(0xd8e6ff, 22, 16, 0.42, 0.7, 1.1); sp.position.set(-7, 6, z); sp.target.position.set(1.5, 0, z + 0.8); sp.castShadow = z > -6 && z < 6; if (sp.castShadow) sp.shadow.mapSize.set(1024, 1024); g.add(sp, sp.target);
  }
  // camas de hierro con sábanas blancas, dos filas
  const hierro = mat(0x2a2c30, 0.5, 0.6), sab = mat(0xf4f2ec, 0.95), manta = mat(0x9aa4b0, 0.95);
  const cama = (x, z, ry) => { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; g.add(c);
    caja(c, 0.95, 0.12, 1.95, hierro, 0, 0.5, 0); caja(c, 0.9, 0.16, 1.9, sab, 0, 0.64, 0); caja(c, 0.92, 0.1, 1.1, manta, 0, 0.75, 0.35);
    const alm = new THREE.Mesh(new THREE.SphereGeometry(0.25, 12, 8), sab); alm.scale.set(1.4, 0.4, 0.7); alm.position.set(0, 0.78, -0.75); c.add(alm);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) cil(c, 0.02, 0.02, sz < 0 ? 1.1 : 0.8, hierro, sx * 0.46, sz < 0 ? 0.55 : 0.4, sz * 0.97, 6);
    caja(c, 0.92, 0.03, 0.03, hierro, 0, 1.05, -0.97); caja(c, 0.92, 0.03, 0.03, hierro, 0, 0.78, 0.97);
    CAMAS.push(c); return c; };
  for (let i = 0; i < 8; i++) { cama(-3.6, -12.25 + i * 3.5, Math.PI / 2); cama(3.6, -12.25 + i * 3.5, -Math.PI / 2); }
  // mesa del médico con el tarro gigante de sanguijuelas
  const mesa = pon(g, 'painted_wooden_table', 0.6, 0, 3.2, 0.8, 0); const mb = new THREE.Box3().setFromObject(mesa); PROPS.mesaY = mb.max.y;
  const vidrio = new THREE.MeshPhysicalMaterial({ color: 0xd8ecec, roughness: 0.05, transmission: 0.85, thickness: 0.05, transparent: true, opacity: 0.55 });
  const tarro = new THREE.Group(); tarro.position.set(0.6, mb.max.y, 3.2); g.add(tarro); PROPS.tarro = tarro;
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.3, 0.7, 28, 1, true), vidrio); cuerpo.position.y = 0.35; tarro.add(cuerpo);
  const agua = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.29, 0.5, 24), mat(0x5a6a3a, 0.2, 0, { transparent: true, opacity: 0.7 })); agua.position.y = 0.26; tarro.add(agua);
  const tapa = new THREE.Mesh(new THREE.CylinderGeometry(0.31, 0.31, 0.06, 28), mat(0x6a4a2a, 0.6)); tapa.position.y = 0.73; tarro.add(tapa); PROPS.tapa = tapa;
  const et = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 200; const x = c.getContext('2d'); x.fillStyle = '#efe2c0'; x.fillRect(0, 0, 512, 200); x.strokeStyle = '#3a2410'; x.lineWidth = 8; x.strokeRect(10, 10, 492, 180); x.fillStyle = '#3a2410'; x.font = '800 78px "Inter Display"'; x.textAlign = 'center'; x.fillText('SANGSUES', 256, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const etq = new THREE.Mesh(new THREE.CylinderGeometry(0.302, 0.302, 0.2, 28, 1, true, -0.8, 1.6), new THREE.MeshStandardMaterial({ map: et, roughness: 0.8 })); etq.position.y = 0.4; tarro.add(etq);
  PROPS.sang = []; for (let i = 0; i < 14; i++) { const s = new THREE.Mesh(new THREE.CapsuleGeometry(0.018, 0.06, 4, 8), mat(0x1a1410, 0.35)); s.position.set((hash(i) - 0.5) * 0.4, 0.08 + hash(i + 3) * 0.4, (hash(i + 7) - 0.5) * 0.4); s.rotation.set(hash(i) * 3, hash(i + 1) * 3, 0); tarro.add(s); PROPS.sang.push(s); }
  // cartel de Broussais (retrato con megáfono)
  const cv = document.createElement('canvas'); cv.width = 700; cv.height = 1000; const cx = cv.getContext('2d');
  cx.fillStyle = '#efe0b8'; cx.fillRect(0, 0, 700, 1000); for (let i = 0; i < 1500; i++) { cx.fillStyle = `rgba(90,60,20,${hash(i) * 0.07})`; cx.fillRect(hash(i + 1) * 700, hash(i + 2) * 1000, 4, 4); }
  cx.fillStyle = '#e8d8c0'; cx.beginPath(); cx.arc(350, 420, 190, 0, 7); cx.fill(); cx.lineWidth = 12; cx.strokeStyle = '#2a1a0a'; cx.stroke(); cx.fillStyle = '#8a8a8a'; cx.beginPath(); cx.arc(350, 320, 170, Math.PI, 0); cx.fill();
  cx.fillStyle = '#2a1a0a'; cx.beginPath(); cx.arc(290, 410, 16, 0, 7); cx.arc(410, 410, 16, 0, 7); cx.fill(); cx.fillStyle = '#6a6a6a'; cx.fillRect(270, 470, 160, 26); cx.fillStyle = '#c8a040'; cx.beginPath(); cx.moveTo(380, 520); cx.lineTo(600, 440); cx.lineTo(600, 640); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = '#2a2a3a'; cx.fillRect(170, 620, 360, 240);
  cx.fillStyle = '#7a1a1a'; cx.font = '900 92px "Inter Display"'; cx.textAlign = 'center'; cx.fillText('BROUSSAIS', 350, 130); cx.font = '800 44px "Inter Display"'; cx.fillStyle = '#2a1a0a'; cx.fillText('¡SANGSUES POUR TOUS!', 350, 930);
  const ct = new THREE.CanvasTexture(cv); ct.colorSpace = THREE.SRGBColorSpace; PROPS.cartel = { cv, cx, ct };
  const cartel = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 2.0), new THREE.MeshStandardMaterial({ map: ct, roughness: 0.85 })); cartel.position.set(4.97, 2.6, -1.0); cartel.rotation.y = -Math.PI / 2; g.add(cartel); PROPS.cartelM = cartel;
  // montaña de tarros vacíos (2:26)
  PROPS.monton = new THREE.Group(); g.add(PROPS.monton); PROPS.monton.position.set(0, 0, -10);
  for (let i = 0; i < 140; i++) { const r = Math.sqrt(hash(i)) * 1.6, a = hash(i + 1) * Math.PI * 2, h = Math.max(0, 2.4 - r * 1.4) * hash(i + 2);
    const t = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.13, 0.3, 12), vidrio); t.position.set(Math.cos(a) * r, 0.15 + h, Math.sin(a) * r); t.rotation.set((hash(i + 3) - 0.5) * 1.2, 0, (hash(i + 4) - 0.5) * 1.2); PROPS.monton.add(t); }
}

// ===== ESTANQUE VACÍO con el cartel «AGOTADO» (2:31)
{
  const g = G.estanque; g.position.x = OFF;
  const sh = new THREE.Shape(); sh.moveTo(-30, -30); sh.lineTo(30, -30); sh.lineTo(30, 30); sh.lineTo(-30, 30); const hole = new THREE.Path(); hole.absarc(0, 0, 3, 0, Math.PI * 2, true); sh.holes.push(hole);
  const hg = new THREE.ShapeGeometry(sh, 48); { const uv = hg.attributes.uv, ps = hg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, ps.getX(i) / 5, ps.getY(i) / 5); }
  const hierba = new THREE.Mesh(hg, pbr('forest_ground_04', [1, 1], { color: 0xa8b088 })); hierba.rotation.x = -Math.PI / 2; hierba.receiveShadow = true; g.add(hierba);
  const fondo = new THREE.Mesh(new THREE.CylinderGeometry(3, 2.6, 0.8, 40, 1, true), pbr('forest_ground_04', [6, 1], { color: 0x6a5a40, side: THREE.DoubleSide })); fondo.position.y = -0.38; g.add(fondo);
  const barro = new THREE.Mesh(new THREE.CircleGeometry(2.6, 40), pbr('forest_ground_04', [4, 4], { color: 0x5a4a32 })); barro.rotation.x = -Math.PI / 2; barro.position.y = -0.76; g.add(barro);
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; pon(g, i % 2 ? 'rock_07' : 'rock_09', Math.cos(a) * 3.1, 0, Math.sin(a) * 3.1, 0.5 + hash(i) * 0.3, a); }
  const poste = cil(g, 0.05, 0.05, 1.6, mat(0x6a4a2a, 0.8), 1.2, 0.8, 1.0, 8);
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#e8d8b0'; x.fillRect(0, 0, 512, 256); x.strokeStyle = '#3a2410'; x.lineWidth = 10; x.strokeRect(8, 8, 496, 240); x.fillStyle = '#a01818'; x.font = '900 96px "Inter Display"'; x.textAlign = 'center'; x.fillText('AGOTADO', 256, 160);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const tabla = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.5, 0.04), [mat(0x6a4a2a), mat(0x6a4a2a), mat(0x6a4a2a), mat(0x6a4a2a), new THREE.MeshStandardMaterial({ map: t, roughness: 0.8 }), mat(0x6a4a2a)]);
  tabla.position.set(1.2, 1.55, 1.04); tabla.rotation.z = -0.08; tabla.castShadow = true; g.add(tabla);
  pon(g, 'tree_stump_01', -3.6, 0, -1.5, 1.2); pon(g, 'wooden_bucket_01', -1.8, 0, 2.6, 0.9, 0.6);
  for (let i = 0; i < 18; i++) { const j = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.5 + hash(i) * 0.4, 4), mat(0x5a7a3a, 0.9)); j.position.set(-2.8 + hash(i + 1) * 0.8, 0.3, -2.0 + hash(i + 2) * 1.2); g.add(j); }
  const sol = new THREE.DirectionalLight(0xfff0d8, 2.6); sol.position.set(OFF + 6, 10, 6); sol.target.position.set(OFF, 0, 0); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048); sol.shadow.camera.left = sol.shadow.camera.bottom = -8; sol.shadow.camera.right = sol.shadow.camera.top = 8; S.add(sol, sol.target); PROPS.sol = sol;
  // rana triste
  const rana = new THREE.Group(); rana.position.set(0.3, -0.7, 0.2); g.add(rana); PROPS.rana = rana; const verde = mat(0x5a9a3a, 0.5);
  const cu = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 12), verde); cu.scale.set(1.1, 0.7, 1); cu.position.y = 0.1; rana.add(cu);
  for (const s of [-1, 1]) { const o = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), mat(0xffffff, 0.3)); o.position.set(s * 0.07, 0.2, 0.08); rana.add(o); const p = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), mat(0x111111, 0.3)); p.position.set(s * 0.07, 0.19, 0.125); rana.add(p); }
}

// ===== personajes: Jager original; médicos de 1833 (levita, chaleco, bigote, sin peluca); pacientes con camisón
function recolor(P, { chaqueta, calzon, medias = 0xf2f2f2, zapato = 0x111111, pelo = 0xf4f4f0 }) {
  const mc = mat(chaqueta, 0.75), mz = mat(calzon, 0.8);
  P.root.traverse(o => { if (!o.isMesh || !o.material || !o.material.color) return; const m = o.material, hx = m.color.getHex();
    if (m.map && !m.transparent && o.parent === P.tronco) o.material = mc; else if (m.map && !m.transparent) o.material = mz; else if (hx === 0x141418) o.material = mc;
    else if (hx === 0xf4f4f4 || hx === 0xd8202a) o.material = mat(zapato, 0.4); else if (hx === 0xf6f6f6 || hx === 0x9a9aa2 || hx === 0xf2f2f2) o.material = mat(medias, 0.8);
    else if (hx === 0x5a3519 || hx === 0xe0b55a) o.material = mat(pelo, 0.85); });
  return P;
}
const sinPelo = P => P.cabeza.children.forEach(c => { if (c.isGroup) c.visible = false; });
const POLVO = mat(0xc9ccd8, 0.95);
const J = new Jager(); J.root.scale.setScalar(0.74); S.add(J.root); J.vivo = true; J.semilla = 1;
function bigote(P, color = 0x2a1a10) { const m = mat(color, 0.8); for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.025, 0.09, 4, 8), m); b.rotation.z = s * 1.2; b.position.set(s * 0.06, -0.06, 0.29); P.cabeza.add(b); } }
const DOC = recolor(new Jager(), { chaqueta: 0x1c1c24, calzon: 0x3a3430, medias: 0x1a1a1a, zapato: 0x111111, pelo: 0x2a1a10 }); DOC.root.scale.setScalar(0.8); DOC.vivo = true; DOC.semilla = 4; S.add(DOC.root); bigote(DOC);
{ const ch = caja(DOC.tronco, 0.2, 0.3, 0.02, mat(0x8a2a2a, 0.7), 0, 0.42, 0.16); const pz = caja(DOC.tronco, 0.06, 0.06, 0.02, mat(0xffffff, 0.7), 0, 0.62, 0.17); }
const BROU = recolor(new Jager(), { chaqueta: 0x2a2a3a, calzon: 0x2a2a3a, medias: 0x1a1a1a, pelo: 0x8a8a8a }); BROU.root.scale.setScalar(0.8); S.add(BROU.root); bigote(BROU, 0x8a8a8a);
const MEGA = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.5, 20, 1, true), mat(0xc8a040, 0.3, 1, { side: THREE.DoubleSide })); MEGA.rotation.x = -Math.PI / 2; MEGA.position.set(0.02, -0.08, 0.5); BROU.cabeza.add(MEGA);
const PAC = [0, 1, 2].map(i => { const P = recolor(new Jager(), { chaqueta: 0xf0ece0, calzon: 0xf0ece0, medias: 0xf0ece0, zapato: 0xd8d0c0, pelo: [0x3a2a1a, 0x8a6a3a, 0x1a1a1a][i] }); P.root.scale.setScalar(0.72); P.vivo = true; P.semilla = 7 + i * 2; S.add(P.root); return P; });
const SANG = []; for (let i = 0; i < 24; i++) { const s = new THREE.Mesh(new THREE.CapsuleGeometry(0.03, 0.09, 4, 8), mat(0x6a5a2a, 0.22, 0.1)); s.castShadow = true; s.visible = false; S.add(s); SANG.push(s); }
function pegaSang(P, n) { SANG.forEach(s => { s.visible = false; if (s.parent !== S) S.add(s); }); const huesos = []; P.root.traverse(o => { if (o.isMesh && o.geometry.type === 'CapsuleGeometry' && o.material.color && o.material.color.getHex() === 0x111114) huesos.push(o); });
  for (let i = 0; i < n && huesos.length; i++) { const h = huesos[i % huesos.length]; const s = SANG[i]; h.add(s); s.visible = true; const a = hash(i + 9) * Math.PI * 2; s.position.set(Math.cos(a) * 0.075, -0.06 - hash(i + 2) * 0.28, Math.sin(a) * 0.075); s.rotation.set(0.3 + hash(i), a, 0.4); s.scale.setScalar(1.25); } }
// contador de sanguijuelas (canvas en pantalla)
const CONT = document.createElement('div'); CONT.style.cssText = 'position:absolute;right:90px;top:90px;color:#ffd21a;font:900 120px "Inter Display";-webkit-text-stroke:12px #0b0b0d;paint-order:stroke fill;opacity:0'; document.body.appendChild(CONT);

// ===== postales
const POST = []; const post = (nombre, o) => POST.push({ nombre, ...o });
function base(set, t) {
  G.sala.visible = set === 'sala'; G.estanque.visible = set === 'estanque'; PROPS.sol.visible = set === 'estanque';
  for (const P of [J, DOC, BROU, ...PAC]) { P.root.visible = false; P.root.rotation.set(0, 0, 0); }
  SANG.forEach(s => s.visible = false); MEGA.visible = false; CONT.style.opacity = 0; PROPS.monton.visible = false; PROPS.tapa.position.y = 0.73; PROPS.tapa.rotation.set(0, 0, 0);
  if (set === 'sala') { DIA.intensity = 1.6; S.environment = ENV.misty_pines; S.environmentIntensity = 0.7; S.background = new THREE.Color(0xd8dce4); S.fog = new THREE.Fog(0xd8dce4, 12, 32); R.toneMappingExposure = 1.0; bloom.strength = 0.25; }
  else { DIA.intensity = 0; S.environment = ENV.misty_pines; S.environmentIntensity = 0.8; S.background = ENV.misty_pines_bg; S.fog = null; R.toneMappingExposure = 1.0; bloom.strength = 0.15; }
}
function enCama(P, cama, pose, t) { P.root.visible = true; cama.updateMatrixWorld(); const p = cama.localToWorld(V3(0, 0.78, 0.62)); P.root.position.copy(p); P.root.rotation.set(-Math.PI / 2 + 0.12, cama.rotation.y, 0, 'YXZ'); P.aplica(pose, t); }
post('1:55 sala del hospital, 1833', { set: 'sala', pone: t => { PAC.forEach((P, i) => enCama(P, CAMAS[[5, 10, 12][i]], { ...POSES.cansado }, t)); }, cam: () => ({ p: V3(0.2, 1.7, 12.5), t: V3(0, 1.2, -6), fov: 46 }) });
post('1:59 médico con bigote abre el tarro', { set: 'sala', pone: t => { DOC.root.visible = true; DOC.root.position.set(1.35, 0, 3.0); DOC.root.rotation.y = -1.4; DOC.aplica({ brazoD: [1.0, 0.6], frenteD: 0.8, brazoI: [0.9, 0.9], frenteI: 0.9, expr: 'feliz', giraTronco: -0.2 }, t); PROPS.tapa.position.y = 1.0; PROPS.tapa.rotation.z = 0.5; },
  cam: () => ({ p: V3(-0.4, 1.6, 5.6), t: V3(0.9, 1.15, 3.1), fov: 40 }) });
post('2:03 sanguijuela en el brazo de Jager', { set: 'sala', pone: t => { J.root.visible = true; J.root.position.set(1.6, 0, 6.0); J.root.rotation.y = -0.4; J.aplica({ brazoI: [1.2, 0.3], frenteI: 0.3, brazoD: [0.3, 0.3], expr: 'asco', cabezaY: 0.5 }, t); pegaSang(J, 10); },
  cam: () => ({ p: V3(2.6, 1.45, 7.9), t: V3(1.5, 1.2, 6.0), fov: 40 }) });
post('2:06 cartel de Broussais', { set: 'sala', pone: t => { BROU.root.visible = true; BROU.root.position.set(4.2, 0, 1.0); BROU.root.rotation.y = -Math.PI / 2 - 0.5; BROU.aplica({ brazoD: [1.3, 0.2], frenteD: 0.1, brazoI: [0.6, 1.0], expr: 'enfado' }, t); MEGA.visible = true; },
  cam: () => ({ p: V3(1.6, 1.8, 1.6), t: V3(4.6, 1.9, -0.4), fov: 42 }) });
post('2:10 tres pacientes, a todos les cae una', { set: 'sala', pone: t => { PAC.forEach((P, i) => { P.root.visible = true; P.root.position.set(-1.0 + i * 1.0, 0, 7.5); P.root.rotation.y = 0; P.aplica(i === 0 ? { ...POSES.cansado } : i === 1 ? { ...POSES.miedo, piernaD: [0.5, 0.1] } : { ...POSES.asco }, t); pegaSang(PAC[1], 0); }); },
  cam: () => ({ p: V3(0, 1.4, 11.2), t: V3(0, 1.0, 7.5), fov: 36 }) });
post('2:14 Jager perchero de sanguijuelas', { set: 'sala', pone: t => { J.root.visible = true; J.root.position.set(0, 0, 6.5); J.aplica({ brazoI: [1.4, 0.2], brazoD: [1.4, 0.2], frenteI: 0.1, frenteD: 0.1, expr: 'agotado' }, t); pegaSang(J, 22); CONT.textContent = '× 30'; CONT.style.opacity = 1; },
  cam: () => ({ p: V3(0.4, 1.3, 9.2), t: V3(0, 1.0, 6.5), fov: 36 }) });
post('2:26 montaña de tarros', { set: 'sala', pone: () => { PROPS.monton.visible = true; }, cam: () => ({ p: V3(2.4, 1.4, -4.5), t: V3(0, 1.1, -10), fov: 44 }) });
post('2:31 estanque vacío, AGOTADO', { set: 'estanque', pone: () => {}, cam: () => ({ p: V3(OFF + 2.0, 1.5, 5.6), t: V3(OFF + 0.2, 0.0, 0.0), fov: 40 }) });

window.renderAt = function (i) {
  const p = POST[Math.floor(i)] || POST[0]; const t = 3 + (i % 1) * 10;
  base(p.set, t); const c = p.cam(t); cam.position.copy(c.p); cam.lookAt(c.t); cam.fov = c.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  p.pone(t); document.getElementById('placa').style.opacity = 0.9; document.getElementById('placa').textContent = p.nombre;
  comp.render();
};
window.postales = POST.map(p => p.nombre);
await Promise.all(CARGAS);
window.ready = true;
