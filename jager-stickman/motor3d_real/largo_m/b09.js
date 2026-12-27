// Bloque 09 · N.º 2 · LAS GOTAS DEL REY (Carlos II de Inglaterra, 1685). Planos anclados a la voz b09_n02.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, backOut, hash, tr, FONT,
  J, nuevo, recolor, sinPelo, peluca, set, plano, tarjeta, voz, arranca, $, humo, alReiniciar, flecha, circulo, proyecta } from './comun.js';

await carga({ hdris: ['fireplace'], texturas: ['marble_01', 'stone_wall_04', 'old_wood_floor'], modelos: ['painted_wooden_table', 'painted_wooden_chair_01', 'wooden_candlestick', 'fancy_picture_frame_01', 'mantel_clock_01', 'wooden_bookshelf_worn', 'brass_pot_01', 'wooden_crate_01'] });
const ORO = mat(0xd8a850, 0.3, 1.0), PORC = mat(0xf6f2ea, 0.25), VIDRIO = new THREE.MeshPhysicalMaterial({ color: 0xd8f0ff, roughness: 0.05, transmission: 0.9, thickness: 0.02, transparent: true, opacity: 0.45 });
const COBRE = mat(0xc87a48, 0.3, 1.0);

// papel pintado de damasco rojo
const damasco = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); x.fillStyle = '#6a1420'; x.fillRect(0, 0, 512, 512);
  x.fillStyle = 'rgba(230,180,90,0.28)'; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { const cx = 128 + i * 256 + (j % 2) * 128, cy = 128 + j * 256; x.beginPath();
    for (let a = 0; a < 8; a++) { const r = a % 2 ? 40 : 90; x.lineTo(cx + Math.cos(a * Math.PI / 4) * r * 0.6, cy + Math.sin(a * Math.PI / 4) * r); } x.closePath(); x.fill(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(7, 2.5); t.colorSpace = THREE.SRGBColorSpace; return t; })();
function salaPalacio(g) { const suelo = new THREE.Mesh(new THREE.PlaneGeometry(16, 16), pbr('marble_01', [6, 6])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  for (const [x, z, ry] of [[0, -5, 0], [-5, 0, Math.PI / 2], [5, 0, -Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(10, 5), new THREE.MeshStandardMaterial({ map: damasco, roughness: 0.75 })); p.position.set(x, 2.5, z); p.rotation.y = ry; g.add(p);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(10, 0.12), ORO); m.position.set(x, 1.0, z); m.rotation.y = ry; m.position.add(V3(Math.sin(ry) * 0.02, 0, Math.cos(ry) * 0.02)); g.add(m);
    const z0 = new THREE.Mesh(new THREE.PlaneGeometry(10, 0.95), mat(0x2a1a10, 0.5)); z0.position.set(x, 0.47, z); z0.rotation.y = ry; z0.position.add(V3(Math.sin(ry) * 0.01, 0, Math.cos(ry) * 0.01)); g.add(z0); }
  g.add(new THREE.HemisphereLight(0xfff0dc, 0x3a2418, 0.9)); const v = new THREE.DirectionalLight(0xfff0e0, 1.4); v.position.set(3, 6, 5); v.castShadow = true; g.add(v); }

// ===== SALÓN DEL REY (x = 0): mesa con la taza de chocolate, sillón, retrato, candelabros
const SAL = new THREE.Group(); salaPalacio(SAL);
{ const g = SAL; pon(g, 'painted_wooden_table', 0, 0, 0, 1); pon(g, 'painted_wooden_chair_01', 0, 0, -0.9, 1); pon(g, 'fancy_picture_frame_01', -1.6, 2.4, -4.95, 1.8); pon(g, 'mantel_clock_01', 3.2, 1.0, -4.7, 1.3);
  for (const x of [-0.75, 0.75]) pon(g, 'wooden_candlestick', x, 0.96, -0.25, 1.3);
  const vel = new THREE.PointLight(0xffb060, 1.4, 4, 1.6); vel.position.set(0, 2.3, -0.3); g.add(vel); }
set('salon', SAL, { env: 'fireplace', envI: 0.5, fondo: 0x1a0a0a, niebla: [0x1a0e0a, 10, 22], exp: 1.0, bloom: 0.25 });
// taza de chocolate con cucharilla
const TAZA = new THREE.Group(); { cil(TAZA, 0.055, 0.04, 0.08, PORC, 0, 0.04, 0, 20); const ch = cil(TAZA, 0.05, 0.05, 0.005, mat(0x3a1a0a, 0.3), 0, 0.075, 0, 20);
  const asa = new THREE.Mesh(new THREE.TorusGeometry(0.025, 0.007, 6, 12), PORC); asa.position.set(0.06, 0.045, 0); TAZA.add(asa); const pl = cil(TAZA, 0.09, 0.09, 0.008, PORC, 0, 0.004, 0, 24);
  const cu = new THREE.Group(); cil(cu, 0.003, 0.003, 0.13, mat(0xd8dce2, 0.2, 1), 0, 0.065, 0, 6); cu.position.set(0, 0.06, 0); cu.rotation.z = 0.3; TAZA.add(cu); TAZA.userData.cu = cu; }
TAZA.position.set(0.15, 0.96, 0.05); SAL.add(TAZA);
// frasco «GOTAS DEL REY»
const ETQ = lienzo(0.12, 0.08, 512); function etiqueta() { const x = ETQ.x; pergamino(x, 512, 341); x.strokeStyle = '#6a4a1a'; x.lineWidth = 10; x.strokeRect(14, 14, 484, 313);
  x.fillStyle = '#3a1a08'; x.textAlign = 'center'; x.font = `italic 700 74px serif`; x.fillText('Gotas', 256, 130); x.font = `italic 700 60px serif`; x.fillText('del Rey', 256, 210);
  x.fillStyle = '#9a1a10'; x.font = `900 40px serif`; x.fillText('♛', 256, 290); ETQ.t.needsUpdate = true; } etiqueta();
const FRASCO = new THREE.Group(); { const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.075, 0.18, 24), mat(0x6a3a1a, 0.08, 0, { transparent: true, opacity: 0.85 })); cuerpo.position.y = 0.09; FRASCO.add(cuerpo);
  cil(FRASCO, 0.025, 0.04, 0.05, cuerpo.material, 0, 0.2, 0, 16); cil(FRASCO, 0.03, 0.026, 0.035, mat(0x8a5a30, 0.8), 0, 0.24, 0, 12);
  ETQ.m.position.set(0, 0.09, 0.076); ETQ.m.material.transparent = false; FRASCO.add(ETQ.m); } S.add(FRASCO);
// saco de monedas y monedas sueltas
const SACO = new THREE.Group(); { const s = new THREE.Mesh(new THREE.SphereGeometry(0.16, 20, 14), mat(0x8a6a3a, 0.95)); s.scale.set(1, 0.85, 1); s.position.y = 0.13; SACO.add(s);
  const cu = cil(SACO, 0.05, 0.08, 0.08, s.material, 0, 0.28, 0, 12); const cuerda = new THREE.Mesh(new THREE.TorusGeometry(0.055, 0.01, 6, 16), mat(0x4a2a10, 0.8)); cuerda.rotation.x = Math.PI / 2; cuerda.position.y = 0.26; SACO.add(cuerda); } S.add(SACO);
const MONEDAS = []; for (let i = 0; i < 18; i++) { const m = cil(S, 0.03, 0.03, 0.006, ORO, 0, 0, 0, 16); m.visible = false; MONEDAS.push(m); }
// bandeja de plata de Jager (lacayo)
const BANDEJA = cil(S, 0.2, 0.2, 0.012, mat(0xd8dce2, 0.15, 1), 0, 0, 0, 28);
// espirales en los ojos de Jager (gag del olor)
const ESPI = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.strokeStyle = '#111'; x.lineWidth = 7; x.beginPath();
  for (let a = 0; a < 18; a += 0.1) { const r = a * 3.2; x.lineTo(64 + Math.cos(a) * r, 64 + Math.sin(a) * r); } x.stroke(); const t = new THREE.CanvasTexture(c);
  return [-1, 1].map(s => { const m = new THREE.Mesh(new THREE.CircleGeometry(0.065, 24), new THREE.MeshBasicMaterial({ map: t, transparent: true })); m.position.set(s * 0.1, 0.04, 0.302); J.cabeza.add(m); m.visible = false; return m; }); })();

// ===== Carlos II: peluca negra enorme de rizos, casaca de terciopelo, corona
const REY = recolor(nuevo(null, 0.78, 61), { chaqueta: 0x5a0a2a, calzon: 0xe8e0d0, medias: 0xf6f2ea, zapato: 0x1a1a1a });
{ sinPelo(REY); const m = mat(0x141010, 0.9); const pel = new THREE.Group(); REY.cabeza.add(pel);
  const cas = new THREE.Mesh(new THREE.SphereGeometry(0.33, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.4), m); cas.position.y = 0.05; cas.rotation.x = -0.5; pel.add(cas);
  for (let i = 0; i < 46; i++) { const s = i % 2 ? -1 : 1, k = Math.floor(i / 2) / 23; const b = new THREE.Mesh(new THREE.SphereGeometry(0.075 + hash(i) * 0.03, 10, 8), m);
    b.position.set(s * (0.3 + hash(i + 5) * 0.08), 0.12 - k * 0.75, -0.08 - hash(i + 9) * 0.22 + (k > 0.5 ? 0.04 : 0)); pel.add(b); }
  const cor = new THREE.Group(); const aro = cil(cor, 0.16, 0.17, 0.08, ORO, 0, 0, 0, 20); for (let i = 0; i < 6; i++) { const p = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.08, 4), ORO); const a = i / 6 * Math.PI * 2; p.position.set(Math.cos(a) * 0.15, 0.07, Math.sin(a) * 0.15); cor.add(p); }
  const gem = new THREE.Mesh(new THREE.SphereGeometry(0.025, 10, 8), mat(0xc01020, 0.1, 0, { emissive: 0x400008 })); gem.position.set(0, 0.0, 0.17); cor.add(gem); cor.position.y = 0.32; REY.cabeza.add(cor); REY.corona = cor;
  for (const s of [-1, 1]) { const bg = new THREE.Mesh(new THREE.CapsuleGeometry(0.012, 0.06, 4, 6), m); bg.rotation.z = s * 1.35; bg.position.set(s * 0.05, -0.05, 0.295); REY.cabeza.add(bg); } }
// médicos de la corte (pelucas blancas, casacas negras)
const MEDS = [0, 1, 2].map(i => peluca(recolor(nuevo(null, 0.76, 62 + i), { chaqueta: [0x1a1a22, 0x2a1a12, 0x14202a][i], calzon: 0x1a1a1a, medias: 0xe8e4dc }), 0xe6e6ee));
const CUENCO = new THREE.Mesh(new THREE.SphereGeometry(0.09, 18, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), mat(0xe8e0d0, 0.3, 0, { side: THREE.DoubleSide })); MEDS[0].bD.mano.add(CUENCO); CUENCO.position.set(0, -0.02, 0.06);
const TARRO = new THREE.Group(); cil(TARRO, 0.06, 0.06, 0.14, mat(0x3a6a4a, 0.2), 0, 0, 0, 16); cil(TARRO, 0.065, 0.065, 0.03, mat(0x6a4a2a, 0.8), 0, 0.08, 0, 16); MEDS[1].bD.mano.add(TARRO); TARRO.position.set(0, 0.05, 0.06);
const FR2 = FRASCO.clone(true); MEDS[2].bD.mano.add(FR2); FR2.position.set(0, -0.05, 0.05); FR2.scale.setScalar(0.9);

// ===== ALCOBA REAL (x = 100): cama con dosel granate
const ALC = new THREE.Group(); ALC.position.set(100, 0, 0); salaPalacio(ALC);
{ const g = ALC, md = mat(0x3a1a10, 0.6), gr = mat(0x7a1020, 0.9); caja(g, 1.8, 0.5, 2.4, md, 0, 0.3, -2.6); caja(g, 1.7, 0.2, 2.3, mat(0xf6f2ea, 0.9), 0, 0.62, -2.6); caja(g, 1.75, 0.12, 1.4, gr, 0, 0.72, -2.2);
  caja(g, 1.0, 0.16, 0.4, mat(0xffffff, 0.9), 0, 0.78, -3.4); caja(g, 1.9, 1.4, 0.12, md, 0, 1.2, -3.85);
  for (const [x, z] of [[-0.85, -1.45], [0.85, -1.45], [-0.85, -3.8], [0.85, -3.8]]) cil(g, 0.05, 0.05, 2.6, md, x, 1.3, z, 10);
  caja(g, 1.9, 0.1, 2.5, gr, 0, 2.6, -2.6); for (const s of [-1, 1]) { const c = caja(g, 0.06, 2.2, 0.9, gr, s * 0.95, 1.5, -1.6); c.rotation.z = s * 0.05; }
  for (const x of [-1.6, 1.6]) pon(g, 'wooden_candlestick', x, 0, -2.0, 2.6); const l = new THREE.PointLight(0xffb060, 2.2, 6, 1.5); l.position.set(0, 2.9, -1.2); g.add(l); }
set('alcoba', ALC, { env: 'fireplace', envI: 0.4, fondo: 0x120606, niebla: [0x120806, 9, 20], exp: 1.0, bloom: 0.25 });
// corona que rueda (prop suelto)
const CORONA = new THREE.Group(); { cil(CORONA, 0.16, 0.17, 0.09, ORO, 0, 0, 0, 24); for (let i = 0; i < 8; i++) { const p = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.09, 4), ORO); const a = i / 8 * Math.PI * 2; p.position.set(Math.cos(a) * 0.155, 0.08, Math.sin(a) * 0.155); CORONA.add(p); }
  const gem = new THREE.Mesh(new THREE.SphereGeometry(0.028, 10, 8), mat(0xc01020, 0.1, 0, { emissive: 0x400008 })); gem.position.set(0, 0, 0.17); CORONA.add(gem); } S.add(CORONA);

// ===== LABORATORIO (x = -100): alambique de cobre con una calavera de porcelana estilizada
const LAB = new THREE.Group(); LAB.position.set(-100, 0, 0);
{ const g = LAB; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), pbr('old_wood_floor', [4, 4])); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  for (const [x, z, ry] of [[0, -3, 0], [-4, 0, Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(10, 5), pbr('stone_wall_04', [4, 2])); p.position.set(x, 2.5, z); p.rotation.y = ry; g.add(p); }
  pon(g, 'painted_wooden_table', 0, 0, 0, 1); pon(g, 'wooden_bookshelf_worn', -2.4, 0, -2.6, 1); pon(g, 'wooden_crate_01', 1.8, 0, -1.8, 1, 0.4); pon(g, 'brass_pot_01', -0.9, 0.96, -0.2, 1.0);
  g.add(new THREE.HemisphereLight(0xffe8d0, 0x2a1a10, 0.6)); const f = new THREE.PointLight(0xff8a30, 6, 5, 1.5); f.position.set(0.1, 1.1, 0.6); g.add(f); LAB.userData.fuego = f;
  const v = new THREE.SpotLight(0xfff0d8, 10, 8, 0.5, 0.6, 1); v.position.set(1.2, 3.2, 2.2); v.target.position.set(0, 1.0, 0); g.add(v, v.target); }
set('lab', LAB, { env: 'fireplace', envI: 0.4, fondo: 0x0a0806, exp: 1.0, bloom: 0.28 });
const ALAM = new THREE.Group(); LAB.add(ALAM); ALAM.position.set(0, 0.96, 0);
{ const g = ALAM; cil(g, 0.1, 0.12, 0.06, mat(0x2a2a2a, 0.6, 0.6), -0.15, 0.03, 0, 16);
  const olla = new THREE.Mesh(new THREE.SphereGeometry(0.17, 24, 16), COBRE); olla.position.set(-0.15, 0.22, 0); g.add(olla); const cuello = cil(g, 0.04, 0.09, 0.2, COBRE, -0.15, 0.45, 0, 16);
  const tubo = cil(g, 0.016, 0.016, 0.5, COBRE, 0.07, 0.5, 0, 8); tubo.rotation.z = -1.1; const rec = new THREE.Mesh(new THREE.SphereGeometry(0.08, 20, 14), VIDRIO); rec.position.set(0.32, 0.12, 0); g.add(rec);
  cil(g, 0.02, 0.02, 0.1, VIDRIO, 0.32, 0.23, 0, 10);
  // campana de vidrio con la calavera de porcelana (estilizada, sin realismo)
  const cam2 = new THREE.Mesh(new THREE.SphereGeometry(0.15, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2), VIDRIO); cam2.position.set(-0.6, 0, 0.1); cam2.scale.y = 1.4; g.add(cam2);
  const cal = new THREE.Group(); cal.position.set(-0.6, 0.08, 0.1); g.add(cal); ALAM.userData.cal = cal;
  const cr = new THREE.Mesh(new THREE.SphereGeometry(0.075, 20, 16), PORC); cr.scale.set(1, 0.95, 1.05); cal.add(cr); caja(cal, 0.08, 0.04, 0.06, PORC, 0, -0.06, 0.02);
  for (const s of [-1, 1]) { const o = new THREE.Mesh(new THREE.SphereGeometry(0.02, 10, 8), mat(0x1a1a2a, 0.6)); o.position.set(s * 0.028, 0.0, 0.066); cal.add(o); }
  const n = new THREE.Mesh(new THREE.ConeGeometry(0.01, 0.02, 3), mat(0x1a1a2a, 0.6)); n.position.set(0, -0.03, 0.074); n.rotation.x = Math.PI; cal.add(n);
  ALAM.userData.burb = []; for (let i = 0; i < 8; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.012, 8, 6), VIDRIO); g.add(b); ALAM.userData.burb.push(b); }
  ALAM.userData.gota = new THREE.Mesh(new THREE.SphereGeometry(0.012, 10, 8), mat(0x8a4a1a, 0.1, 0, { transparent: true, opacity: 0.9 })); g.add(ALAM.userData.gota); }

// ===== MAPA de Europa con boticas (x = -200) y sarcófago que asoma
const MAP = new THREE.Group(); MAP.position.set(-200, 0, 0); const MP = lienzo(4.0, 2.6, 1600); MP.m.material.transparent = false; MP.m.position.y = 1.5; MAP.add(MP.m);
{ const l = new THREE.PointLight(0xffd8a0, 26, 12, 1.4); l.position.set(-1.2, 2.6, 3); MAP.add(l); MAP.add(new THREE.AmbientLight(0xffffff, 0.75)); }
set('mapa', MAP, { fondo: 0x1a120a, exp: 1.0, bloom: 0.2 });
const BOT = Array.from({ length: 34 }, (_, i) => [260 + hash(i * 3) * 1050, 170 + hash(i * 3 + 1) * 520, hash(i * 3 + 2)]);
const costa = (x, pts) => { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill(); x.stroke(); };
function mapaDib(kB, kF) { const kk = kB.toFixed(2) + kF.toFixed(2); if (MP.k === kk) return; MP.k = kk; const x = MP.x, w = 1600, h = 1040; pergamino(x, w, h);
  x.fillStyle = 'rgba(120,150,160,0.35)'; x.fillRect(0, 0, w, h); x.fillStyle = '#e8d3a0'; x.strokeStyle = '#5a3a1a'; x.lineWidth = 6;
  costa(x, [[120, 560], [340, 520], [480, 560], [520, 680], [460, 800], [280, 840], [130, 780], [90, 670]]);
  costa(x, [[340, 520], [440, 340], [560, 220], [720, 200], [800, 300], [780, 440], [680, 520], [520, 560]]);
  costa(x, [[720, 200], [920, 120], [1220, 140], [1380, 280], [1320, 440], [1100, 480], [900, 480], [800, 440], [800, 300]]);
  costa(x, [[820, 480], [900, 480], [960, 620], [1040, 780], [1000, 800], [900, 640]]); costa(x, [[420, 120], [520, 60], [560, 160], [500, 250], [430, 230]]);
  costa(x, [[300, 960], [700, 900], [1100, 900], [1600, 880], [1600, 1040], [300, 1040]]); costa(x, [[1300, 880], [1420, 760], [1600, 740], [1600, 880]]);
  x.fillStyle = '#3a2410'; x.font = `900 46px ${FONT}`; x.textAlign = 'center'; x.fillText('EUROPA', 900, 330); x.fillText('EGIPTO', 1380, 990);
  BOT.forEach(([bx, by, r], i) => { const on = kB > r * 0.85; if (!on) return; const g = x.createRadialGradient(bx, by, 2, bx, by, 34); g.addColorStop(0, 'rgba(255,220,120,0.95)'); g.addColorStop(1, 'rgba(255,180,60,0)');
    x.fillStyle = g; x.beginPath(); x.arc(bx, by, 34, 0, 7); x.fill(); x.fillStyle = '#7a1a10'; x.font = `900 30px serif`; x.fillText('℞', bx, by + 10); });
  if (kF > 0) { x.save(); x.strokeStyle = '#9a1a10'; x.lineWidth = 16; x.setLineDash([30, 20]); x.beginPath(); const p0 = [800, 380], p1 = [1380, 930]; const n = 40;
    for (let i = 0; i <= n * kF; i++) { const f = i / n; const px = lerp(p0[0], p1[0], f) + Math.sin(f * Math.PI) * 160, py = lerp(p0[1], p1[1], f); i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); x.restore(); }
  MP.t.needsUpdate = true; }
const SARC = new THREE.Group(); MAP.add(SARC); { const oro = mat(0xc89a30, 0.35, 0.8), azul = mat(0x1a3a8a, 0.5); const cu = new THREE.Mesh(new THREE.CapsuleGeometry(0.32, 1.1, 6, 16), oro); cu.scale.z = 0.5; SARC.add(cu);
  for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.02, 6, 24), i % 2 ? azul : oro); b.position.y = -0.5 + i * 0.12; b.rotation.x = Math.PI / 2; b.scale.y = 0.5; SARC.add(b); }
  const cara = new THREE.Mesh(new THREE.SphereGeometry(0.2, 18, 14), mat(0xd8b060, 0.3, 0.6)); cara.position.set(0, 0.55, 0.2); cara.scale.z = 0.6; SARC.add(cara);
  for (const s of [-1, 1]) { const o = new THREE.Mesh(new THREE.SphereGeometry(0.03, 10, 8), mat(0x111111, 0.4)); o.position.set(s * 0.07, 0.58, 0.315); SARC.add(o); SARC.userData['o' + s] = o; }
  const toc = new THREE.Mesh(new THREE.SphereGeometry(0.28, 18, 12, 0, Math.PI * 2, 0, Math.PI * 0.6), azul); toc.position.set(0, 0.62, -0.1); toc.scale.set(1.15, 1, 0.8); SARC.add(toc); }

alReiniciar(() => { [TAZA, FRASCO, SACO, BANDEJA, CORONA, ...MONEDAS].forEach(o => { if (o !== TAZA) o.visible = false; }); FRASCO.visible = false; ESPI.forEach(e => e.visible = false); REY.corona.visible = true; SARC.visible = false; });

const V = await voz('b09_n02', { off: 2.6, huecos: [['estrella', 1, 0.6], ['destilado', 1, 0.5], ['dias', 1, 0.8], ['normal', 1, 0.5]] });
const T = V.T, Tf = V.Tf;
// el rey sentado a la mesa
const reySentado = (t, o = {}) => { REY.root.visible = true; REY.root.position.set(0, 0, -0.75); REY.root.rotation.y = 0; REY.aplica({ ...POSES.sentado, alturaCadera: -0.4, brazoI: [0.3, 1.4], brazoD: [0.3, 1.4], frenteI: 0.8, frenteD: 0.8, sinRodillas: true, ...o }, t); };
const lacayo = (t, x, z, ry, o = {}) => { J.root.visible = true; J.root.position.set(x, 0, z); J.root.rotation.y = ry; J.aplica({ brazoI: [0.4, 1.5], frenteI: 1.4, brazoD: [0.2, 0.1], ...o }, t);
  J.root.updateMatrixWorld(true); BANDEJA.visible = true; BANDEJA.position.copy(J.bI.mano.getWorldPosition(V3())).add(V3(0, 0.04, 0)); };

plano(0, 2.6, tarjeta('2', 'LAS GOTAS\nDEL REY'));
// Carlos II remueve su chocolate (dolly-in)
plano(2.6, T('compro'), { set: 'salon', pone: (t, u, tb) => { reySentado(t, { brazoD: [0.55, 1.0], frenteD: 1.2, expr: 'feliz', mirar: 0.2 }); TAZA.userData.cu.rotation.y = tb * 6;
  lacayo(t, 1.3, 0.5, -0.6, { expr: 'normal', mirar: -0.3 }); },
  cam: u => ({ p: V3(lerp(0.9, 0.6, u), lerp(1.6, 1.45, u), lerp(3.6, 2.6, ease(u))), t: V3(0.1, 1.25, -0.4), fov: 38 }), rot: ['CARLOS II', 2.9, T('compro')] });
// el saco de monedas cae sobre la mesa
plano(T('compro'), T('y', 1) + 0.2, { set: 'salon', pone: (t, u, tb) => { const t0 = T('compro') + 0.15, k = cl((tb - t0) / 0.3); SACO.visible = true;
  SACO.position.set(-0.25, 0.96 + (k < 1 ? (1 - k * k) * 1.4 : Math.abs(Math.sin((tb - t0 - 0.3) * 14)) * 0.06 * Math.max(0, 1 - (tb - t0 - 0.3) * 2)), 0.1); SACO.scale.set(1 + (k >= 1 ? Math.max(0, 0.25 - (tb - t0 - 0.3)) : 0), 1 - (k >= 1 ? Math.max(0, 0.25 - (tb - t0 - 0.3)) : 0), 1);
  MONEDAS.forEach((m, i) => { const f = tb - t0 - 0.3; if (f < 0) return; m.visible = true; const a = hash(i) * 6.28, v = 0.4 + hash(i + 3) * 0.5, tt = Math.min(f, 0.5 + hash(i + 7) * 0.3);
    m.position.set(-0.25 + Math.cos(a) * v * tt, 0.97 + Math.max(0, 1.6 * tt - 4.9 * tt * tt), 0.1 + Math.sin(a) * v * tt * 0.6); m.rotation.set(f < 0.8 ? f * 20 + i : 0, 0, f < 0.8 ? f * 14 : 0); });
  reySentado(t, { expr: tb > t0 + 0.35 ? 'feliz' : 'normal', mirar: -0.3, golpes: [t0 + 0.32] }); },
  cam: u => ({ p: V3(0.6, 1.55, 1.3), t: V3(-0.2, 1.05, 0.0), fov: 40 }), rot: ['UNA FORTUNA', T('fortuna'), T('y', 1) + 0.2, 'am'] });
// el frasco gira: «GOTAS DEL REY»
plano(T('y', 1) + 0.2, T('el', 1), { set: 'salon', pone: (t, u, tb) => { FRASCO.visible = true; FRASCO.position.set(0.15, 0.96, 0.25); FRASCO.rotation.y = lerp(-2.4, 0.15, eo(cl(u * 1.6))); },
  cam: u => ({ p: V3(0.2, 1.18, lerp(1.25, 1.1, u)), t: V3(0.15, 1.08, 0.25), fov: 30 }), rot: ['«GOTAS DEL REY»', T('gotas'), T('el', 1), 'am'] });
// Jager (lacayo) huele el frasco: ojos en espiral
plano(T('el', 1), T('craneo', 1), { set: 'salon', pone: (t, u, tb) => { const ts = T('estrella'); J.root.visible = true; J.root.position.set(0.15, 0, 0.75); J.root.rotation.y = Math.PI;
  const huele = tb > ts - 0.4; J.aplica({ brazoD: huele ? [0.5, 1.4] : [0.3, 0.6], frenteD: huele ? 1.6 : 0.4, brazoI: [0.2, 0.1], inclina: huele ? 0.3 : 0, expr: tb > ts ? 'asco' : 'normal', cabezaZ: tb > ts ? Math.sin(tb * 9) * 0.15 : 0, golpes: [ts] }, t);
  ESPI.forEach(e => { e.visible = tb > ts + 0.1; e.rotation.z = -tb * 9; });
  J.root.updateMatrixWorld(true); FRASCO.visible = true; if (huele) FRASCO.position.copy(J.bD.mano.getWorldPosition(V3())).add(V3(0, 0.0, -0.05)); else FRASCO.position.set(0.15, 0.96, 0.25); FRASCO.rotation.y = Math.PI; },
  cam: (u, tb) => ({ p: V3(0.25, 1.5, -0.6), t: V3(0.15, 1.42, 0.75), fov: lerp(36, 28, eo(u)), sacude: tb > T('estrella') ? 0.004 : 0 }), rot: ['INGREDIENTE ESTRELLA:', T('ingrediente', 1), T('craneo', 1)] });
// laboratorio: del frasco a la calavera de porcelana (cambio de foco)
plano(T('craneo', 1), Tf('destilado') + 0.15, { set: 'lab', pone: (t, u, tb) => { LAB.userData.fuego.intensity = 6 + Math.sin(tb * 17) * 1.2;
  ALAM.userData.burb.forEach((b, i) => { const f = (tb * 0.8 + hash(i)) % 1; b.position.set(-0.15 + (hash(i + 2) - 0.5) * 0.15, 0.3 + f * 0.25, (hash(i + 4) - 0.5) * 0.1); b.visible = tb > T('destilado') - 0.2; });
  const g = ALAM.userData.gota, f = ((tb - T('destilado')) * 1.4) % 1; g.visible = tb > T('destilado'); g.position.set(0.32, 0.33 - f * 0.18, 0); ALAM.userData.cal.rotation.y = Math.sin(tb * 0.8) * 0.15; },
  cam: u => { const k = eo(cl((u - 0.15) / 0.3)); return { p: V3(-100 + lerp(0.6, -0.25, k), lerp(1.4, 1.2, k), lerp(1.3, 0.75, k)), t: V3(-100 + lerp(0.15, -0.6, k), lerp(1.2, 1.06, k), 0.1), fov: lerp(36, 30, k) }; },
  rot: ['CRÁNEO. HUMANO.', T('craneo', 1) + 0.1, T('destilado'), 'rojo'] });
plano(Tf('destilado') + 0.15, T('se', 1), { set: 'lab', pone: (t, u, tb) => { LAB.userData.fuego.intensity = 6 + Math.sin(tb * 17) * 1.2;
  ALAM.userData.burb.forEach((b, i) => { const f = (tb * 0.8 + hash(i)) % 1; b.visible = true; b.position.set(-0.15 + (hash(i + 2) - 0.5) * 0.15, 0.3 + f * 0.25, (hash(i + 4) - 0.5) * 0.1); });
  const g = ALAM.userData.gota, f = (tb * 1.4) % 1; g.visible = true; g.position.set(0.32, 0.33 - f * 0.18, 0); },
  cam: u => ({ p: V3(-100 + 0.55, 1.3, lerp(1.0, 0.85, u)), t: V3(-100 + 0.25, 1.15, 0), fov: 34 }), rot: ['DESTILADO', T('destilado'), T('se', 1)] });
// el rey echa gotas en el chocolate y sorbe con el meñique levantado
plano(T('se', 1), T('y', 2), { set: 'salon', pone: (t, u, tb) => { const sorbo = tb > T('chocolate');
  reySentado(t, { brazoD: sorbo ? [0.7, 1.8] : [0.5, 1.2], frenteD: sorbo ? 1.9 : 1.3, brazoI: [0.6, 1.1], frenteI: 1.2, expr: 'feliz', mirar: sorbo ? 0.3 : -0.4, cabezaX: sorbo ? -0.15 : 0.15, golpes: [T('chocolate')] });
  REY.root.updateMatrixWorld(true); FRASCO.visible = !sorbo; if (!sorbo) { FRASCO.position.copy(REY.bI.mano.getWorldPosition(V3())).add(V3(0, -0.05, 0.03)); FRASCO.rotation.set(0, 0, -1.9); }
  if (sorbo) { TAZA.position.copy(REY.bD.mano.getWorldPosition(V3())).add(V3(0, -0.02, 0.03)); } else TAZA.position.set(0.15, 0.96, 0.05); },
  cam: u => ({ p: V3(0.35, 1.58, 0.75), t: V3(0.05, 1.45, -0.6), fov: 36 }), rot: ['+ CHOCOLATE', T('chocolate'), T('y', 2), 'am'] });
alReiniciar(() => { TAZA.position.set(0.15, 0.96, 0.05); FRASCO.rotation.set(0, 0, 0); });
// el rey enfermo en la cama; Jager preocupado
plano(T('y', 2), T('sus'), { set: 'alcoba', pone: (t, u, tb) => { REY.root.visible = true; REY.root.position.set(100, 0.3, -3.15); REY.root.rotation.set(0, 0, 0);
  REY.aplica({ ...POSES.sentado, alturaCadera: -0.4, sinRodillas: true, brazoI: [0.2, 0.3], brazoD: [0.2, 0.3], expr: 'agotado', calma: 0.5, mirar: 0, cabezaZ: 0.2 }, t);
  J.root.visible = true; J.root.position.set(101.15, 0, -1.4); J.root.rotation.y = -0.7; J.aplica({ ...POSES.miedo, mirar: -0.3, golpes: [T('enfermo')] }, t); },
  cam: u => ({ p: V3(100 + 0.3, lerp(2.1, 1.95, u), lerp(-0.2, -0.6, u)), t: V3(100, 1.25, -3.0), fov: 38 }), rot: ['1685', T('1685'), T('sus'), 'am'] });
// llegan los médicos: lista con tics
plano(T('sus'), T('murio'), { set: 'alcoba', pone: (t, u, tb) => { REY.root.visible = true; REY.root.position.set(100, 0.3, -3.15); REY.root.rotation.set(0, 0, 0);
  REY.aplica({ ...POSES.sentado, alturaCadera: -0.4, sinRodillas: true, brazoI: [0.2, 0.3], brazoD: [0.2, 0.3], expr: tb > T('purgas') ? 'miedo' : 'agotado', calma: 0.5, mirar: Math.sin(tb * 2) * 0.6 }, t);
  MEDS.forEach((M, i) => { const x0 = [-1.2, 1.2, 1.25][i], z0 = [-2.0, -2.0, -3.0][i]; const k = eo(cl((tb - T('sus') - i * 0.35) / 1.2)); M.root.visible = true;
    M.root.position.set(100 + lerp(x0 * 2.6, x0, k), 0, lerp(z0 + 2.4, z0, k)); M.root.rotation.y = k < 1 ? Math.atan2(-x0 * 1.6, -2.4) : Math.atan2(-x0, -2.6 - z0);
    M.aplica(k < 1 ? mezclaPose(andar(t + i), { brazoD: [0.5, 1.3], frenteD: 1.2, expr: 'feliz' }, 0.5) : { brazoD: [0.6, 1.5], frenteD: 1.3, inclina: 0.15, expr: 'feliz' }, t); });
  const L = [['GOTAS', T('dieron')], ['SANGRÍAS', T('sangrias')], ['PURGAS', T('purgas')], ['Y MÁS DE ESTA LISTA', T('lista')]];
  $('svg').innerHTML = `<rect x="1290" y="140" width="560" height="${80 + 84 * L.filter(l => tb > l[1]).length}" rx="18" fill="#f1dfb4" stroke="#3a2410" stroke-width="8"/>` +
    L.filter(l => tb > l[1]).map(([s, a], i) => `<text x="1320" y="${210 + i * 84}" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="${s.length > 10 ? 40 : 54}" fill="#3a2410">${s}</text><text x="1790" y="${212 + i * 84}" text-anchor="end" font-size="60" font-weight="900" fill="#1a8a2a" transform="translate(${(1 - spring(cl((tb - a) * 3))) * 0} 0)">✔</text>`).join(''); },
  cam: u => ({ p: V3(100 + 0.2, lerp(2.3, 2.1, u), lerp(0.9, 0.5, u)), t: V3(100, 1.1, -2.7), fov: 46 }) });
// la corona rueda por el suelo y se para
plano(T('murio'), T('pero'), { set: 'salon', pone: (t, u, tb) => { const f = tb - T('murio'), d = 1.6; CORONA.visible = true; REY.corona.visible = false;
  const k = cl(f / d), x = lerp(-1.3, -0.1, 1 - Math.pow(1 - k, 2)); const cae = cl((f - d) / 0.6);
  CORONA.position.set(x, 0.17 - cae * 0.12, 1.2); CORONA.rotation.set(Math.PI / 2 - cae * Math.PI / 2 + (cae > 0 && cae < 1 ? Math.sin(cae * 20) * 0.15 * (1 - cae) : 0), 0, -(x + 1.3) / 0.17);
  if (cae <= 0) CORONA.rotation.order = 'XZY'; },
  cam: u => ({ p: V3(-0.1, 0.4, 2.5), t: V3(-0.4, 0.15, 1.2), fov: 38 }) });
// Jager a cámara: «ojo»
plano(T('pero'), T('lo', 5), { set: 'salon', pone: (t, u, tb) => { lacayo(t, 0.3, 1.0, 0, { ...POSES.explica, brazoD: [1.2, 0.3], frenteD: 1.6, expr: tb > T('loco') ? 'sorpresa' : 'normal', mirar: 0, golpes: [T('ojo'), T('craneo', 2)] }); BANDEJA.visible = false;
  TAZA.visible = true; },
  cam: u => ({ p: V3(0.35, 1.55, lerp(3.3, 2.9, eo(u))), t: V3(0.3, 1.38, 1.0), fov: 36 }), rot: ['OJO', T('ojo'), T('ojo') + 0.9, 'am'] });
plano(T('lo', 5), T('media'), { set: 'salon', pone: (t, u, tb) => { lacayo(t, 0.3, 1.0, 0, { ...POSES.brazos, brazoI: [0.9, 0.4], brazoD: [0.9, 0.4], frenteI: 0.6, frenteD: 0.6, expr: 'feliz', mirar: 0, golpes: [T('normal')] }); BANDEJA.visible = false;
  MEDS.forEach((M, i) => { M.root.visible = true; M.root.position.set(-1.4 + i * 0.9, 0, -1.6); M.root.rotation.y = 0.3; const b = tb > T('eso'); M.aplica({ brazoD: b ? [0.7, 1.9] : [0.5, 1.2], frenteD: b ? 1.9 : 1.2, cabezaX: b ? -0.2 : 0, expr: 'feliz' }, t + i); }); },
  cam: u => ({ p: V3(0.3, 1.6, lerp(4.6, 4.2, u)), t: V3(-0.1, 1.25, -0.3), fov: 40 }), rot: ['ERA NORMAL', T('normal') - 0.1, T('media'), 'am'] });
// Europa: boticas que se encienden en cadena
plano(T('media'), T('y', 4), { set: 'mapa', pone: (t, u, tb) => { mapaDib(cl((tb - T('media')) / (T('medicina') - T('media'))), 0); },
  cam: u => ({ p: V3(-200 + lerp(-0.3, 0.1, u), 1.6, lerp(3.4, 3.0, u)), t: V3(-200, 1.55, 0), fov: 46 }), rot: ['MEDIA EUROPA', T('media'), T('y', 4)] });
// la flecha cruza hasta Egipto y asoma un sarcófago
plano(T('y', 4), V.fin + 0.8, { set: 'mapa', pone: (t, u, tb) => { mapaDib(1, cl((tb - T('caro')) / 0.9)); const k = spring(cl((tb - T('egipto')) * 1.6));
  SARC.visible = tb > T('egipto'); SARC.position.set(1.45, -0.6 + k * 1.25, 0.5); SARC.rotation.z = -0.15 + Math.sin(tb * 3) * 0.03; SARC.userData['o-1'].position.x = -0.07 + Math.sin(tb * 2) * 0.015; SARC.userData.o1.position.x = 0.07 + Math.sin(tb * 2) * 0.015; },
  cam: u => ({ p: V3(-200 + lerp(0.1, 0.5, u), 1.4, lerp(3.4, 3.1, u)), t: V3(-200 + 0.3, 1.2, 0), fov: 46 }), rot: ['→ EGIPTO', T('egipto'), V.fin + 0.8, 'rojo'] });

await arranca({ V, clave: ['inglaterra', 'favorito', 'fortuna', 'gotas', 'rey', 'estrella', 'craneo', 'humano', 'destilado', 'chocolate', '1685', 'sangrias', 'purgas', 'murio', 'loco', 'normal', 'europa', 'muertos', 'caro', 'egipto'],
  placas: [[2.8, T('compro') - 0.1, 'INGLATERRA · 1685']] });
