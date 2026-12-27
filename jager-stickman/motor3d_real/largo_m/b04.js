// Bloque 04 · N.º 7 · CACA DE COCODRILO (Egipto, papiro de Kahun). Planos anclados a la voz b04_n07.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, backOut, hash, tr, FONT,
  J, nuevo, recolor, set, plano, tarjeta, voz, arranca, $, humo, alReiniciar } from './comun.js';

await carga({ hdris: ['fireplace', 'qwantani_noon_puresky'], modelos: ['ceramic_pot'] });

// ---------- jeroglíficos dibujados (ojo, ave, agua, anj, cocodrilo, junco, sol)
function glifo(x, k, cx, cy, s, col = '#2a1a0a') { x.save(); x.translate(cx, cy); x.scale(s / 100, s / 100); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = 8; x.lineCap = 'round';
  const L = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.stroke(); };
  if (k === 0) { x.beginPath(); x.ellipse(0, 0, 40, 18, 0, 0, 7); x.stroke(); x.beginPath(); x.arc(0, 0, 10, 0, 7); x.fill(); L([[-10, 18], [-20, 45]]); L([[10, 18], [30, 40], [40, 30]]); }
  else if (k === 1) { x.beginPath(); x.ellipse(0, 0, 30, 20, -0.3, 0, 7); x.stroke(); L([[25, -12], [45, -30], [55, -22]]); L([[-5, 18], [-8, 45]]); L([[8, 18], [10, 45]]); L([[-28, 5], [-50, 15]]); }
  else if (k === 2) { for (let r = 0; r < 3; r++) { x.beginPath(); for (let i = 0; i <= 8; i++) x.lineTo(-48 + i * 12, -20 + r * 20 + (i % 2 ? -7 : 7)); x.stroke(); } }
  else if (k === 3) { x.beginPath(); x.ellipse(0, -28, 14, 20, 0, 0, 7); x.stroke(); L([[0, -8], [0, 48]]); L([[-26, 0], [26, 0]]); }
  else if (k === 4) { x.beginPath(); x.moveTo(-55, 5); x.quadraticCurveTo(-30, -16, 10, -12); x.lineTo(45, -6); x.lineTo(60, 2); x.lineTo(45, 8); x.quadraticCurveTo(0, 12, -55, 5); x.fill(); L([[-25, 8], [-30, 24]]); L([[15, 8], [10, 24]]); L([[-55, 5], [-75, -5]]); }
  else if (k === 5) { L([[0, 48], [0, -40]]); x.beginPath(); x.ellipse(8, -30, 10, 22, 0.4, 0, 7); x.stroke(); }
  else { x.beginPath(); x.arc(0, 0, 26, 0, 7); x.stroke(); x.beginPath(); x.arc(0, 0, 8, 0, 7); x.fill(); }
  x.restore(); }
function paredGlifos(w, h, semilla, cols = 7, filas = 5, col = '#3a2412', fondo = '#c8a468') { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d');
  x.fillStyle = fondo; x.fillRect(0, 0, w, h); for (let i = 0; i < 2000; i++) { x.fillStyle = `rgba(80,50,20,${hash(i + semilla) * 0.08})`; x.fillRect(hash(i * 3 + semilla) * w, hash(i * 7 + semilla) * h, 6, 6); }
  for (let cI = 0; cI < cols; cI++) { x.strokeStyle = 'rgba(60,36,18,0.5)'; x.lineWidth = 3; x.beginPath(); x.moveTo((cI + 1) * w / cols, 0); x.lineTo((cI + 1) * w / cols, h); x.stroke();
    for (let f = 0; f < filas; f++) glifo(x, Math.floor(hash(cI * 13 + f * 7 + semilla) * 7), (cI + 0.5) * w / cols, (f + 0.5) * h / filas, Math.min(w / cols, h / filas) * 0.55, col); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }

// ---------- COCODRILO procedural (mandíbula abrible, cola ondulante, pata que saluda)
function cocodrilo(esc = 1) { const R = new THREE.Group(); const verde = mat(0x3f5a22, 0.6), vientre = mat(0xb8b070, 0.6), blanco = mat(0xf4f0e0, 0.4);
  const cuerpo = new THREE.Mesh(new THREE.CapsuleGeometry(0.28, 0.9, 6, 16), verde); cuerpo.rotation.z = Math.PI / 2; cuerpo.scale.set(1, 1, 0.7); cuerpo.position.y = 0.26; cuerpo.castShadow = true; R.add(cuerpo);
  for (let i = 0; i < 9; i++) { const e = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.1, 4), verde); e.position.set(-0.55 + i * 0.13, 0.47, (i % 2 ? 0.07 : -0.07)); R.add(e); }
  const cab = new THREE.Group(); cab.position.set(0.72, 0.28, 0); R.add(cab);
  const sup = new THREE.Group(); cab.add(sup); const s1 = caja(sup, 0.7, 0.12, 0.3, verde, 0.35, 0.04, 0); s1.geometry.translate(0, 0, 0);
  for (const z of [-0.08, 0.08]) { const o = new THREE.Mesh(new THREE.SphereGeometry(0.065, 12, 10), verde); o.position.set(0.02, 0.13, z); sup.add(o); const p = new THREE.Mesh(new THREE.SphereGeometry(0.04, 10, 8), mat(0xe8d020, 0.3)); p.position.set(0.05, 0.15, z * 1.3); sup.add(p);
    const pu = new THREE.Mesh(new THREE.BoxGeometry(0.012, 0.05, 0.02), mat(0x111111, 0.3)); pu.position.set(0.085, 0.15, z * 1.35); sup.add(pu); }
  for (let i = 0; i < 6; i++) for (const z of [-0.13, 0.13]) { const d = new THREE.Mesh(new THREE.ConeGeometry(0.018, 0.05, 4), blanco); d.rotation.x = Math.PI; d.position.set(0.12 + i * 0.1, -0.04, z); sup.add(d); }
  const inf = new THREE.Group(); cab.add(inf); caja(inf, 0.66, 0.07, 0.27, vientre, 0.33, -0.06, 0);
  const cola = []; let padre = R; let x0 = -0.62; for (let i = 0; i < 6; i++) { const g = new THREE.Group(); g.position.set(i ? -0.2 : x0, i ? 0 : 0.24, 0); padre.add(g); const r = 0.2 * (1 - i / 7);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.8, r, 0.22, 10), verde); m.rotation.z = Math.PI / 2; m.position.x = -0.1; m.scale.set(1, 1, 0.7); g.add(m); cola.push(g); padre = g; }
  const patas = []; for (const [x, z] of [[0.42, 0.22], [0.42, -0.22], [-0.38, 0.22], [-0.38, -0.22]]) { const g = new THREE.Group(); g.position.set(x, 0.2, z); R.add(g); const p = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 0.16, 4, 8), verde); p.position.y = -0.1; g.add(p); patas.push(g); }
  R.scale.setScalar(esc); R.traverse(o => { if (o.isMesh) o.castShadow = true; });
  R.userData = { cab, sup, inf, cola, patas, anima(t, { abre = 0, saluda = 0, nada = 0, bosteza = 0 } = {}) {
    cola.forEach((g, i) => g.rotation.y = Math.sin(t * (2 + nada * 3) - i * 0.6) * (0.12 + nada * 0.15));
    const a = Math.max(abre, bosteza); sup.rotation.z = a * 0.7; inf.rotation.z = -a * 0.15; cab.rotation.z = bosteza * 0.25;
    patas[0].rotation.z = 0; patas[0].rotation.x = -saluda * (2.3 + Math.sin(t * 9) * 0.35); patas[0].position.y = 0.2 + saluda * 0.2; } };
  return R; }

// ===== TEMPLO egipcio (x = 0): suelo de arenisca, columnas papiriformes pintadas, paredes con jeroglíficos, antorchas
const TEM = new THREE.Group(); const LLAMAS = [];
const PAP = lienzo(1.4, 5.0, 1024); PAP.m.material.transparent = false;
{ const g = TEM; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), pbr('sandstone_blocks_08', [10, 10], { color: 0xd8b888 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const pared = (x, z, ry, w, s) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, 6), new THREE.MeshStandardMaterial({ map: paredGlifos(2048, 768, s, 12, 5), roughness: 0.9 })); m.position.set(x, 3, z); m.rotation.y = ry; m.receiveShadow = true; g.add(m); return m; };
  pared(0, -8, 0, 16, 1); pared(-4.5, 0, Math.PI / 2, 22, 2); pared(4.5, 0, -Math.PI / 2, 22, 3);
  const techo = new THREE.Mesh(new THREE.PlaneGeometry(10, 22), mat(0x1a2a5a, 0.9)); techo.rotation.x = Math.PI / 2; techo.position.y = 6; g.add(techo);
  const ocre = mat(0xd8b070, 0.8); const bandas = [0x2a6a8a, 0xb83a20, 0x2a7a4a];
  for (const z of [-5, -1, 3, 7]) for (const x of [-2.6, 2.6]) { const c = cil(g, 0.42, 0.5, 4.6, ocre, x, 2.3, z, 20);
    bandas.forEach((b, i) => cil(g, 0.43, 0.43, 0.14, mat(b, 0.7), x, 0.5 + i * 0.22, z, 20)); const cap = cil(g, 0.75, 0.42, 0.8, mat(0x6a9a5a, 0.7), x, 5.0, z, 20); caja(g, 1.2, 0.3, 1.2, ocre, x, 5.55, z); }
  for (const [x, z] of [[-3.9, -6], [3.9, -6], [-3.9, 0], [3.9, 0], [-3.9, 5], [3.9, 5]]) { cil(g, 0.05, 0.03, 0.5, mat(0x5a3a1a, 0.8), x, 2.6, z, 8); const cu = cil(g, 0.12, 0.07, 0.15, mat(0x8a6a3a, 0.4, 0.6), x, 2.9, z, 12);
    const ll = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.32, 10), new THREE.MeshBasicMaterial({ color: 0xffa030 })); ll.position.set(x, 3.12, z); g.add(ll);
    const pl = new THREE.PointLight(0xffb060, 5, 9, 1.6); pl.position.set(x * 0.92, 3.2, z); g.add(pl); LLAMAS.push([ll, pl, hash(x + z)]); }
  // papiro gigante que se desenrolla por el suelo
  PAP.m.rotation.x = -Math.PI / 2; PAP.m.position.set(0, 0.012, 0); g.add(PAP.m);
  { const x = PAP.x; x.fillStyle = '#e4cf98'; x.fillRect(0, 0, 1024, 3657); for (let i = 0; i < 3000; i++) { x.fillStyle = `rgba(120,90,40,${hash(i) * 0.12})`; x.fillRect(hash(i * 3) * 1024, hash(i * 7) * 3657, 3, 30); }
    for (let f = 0; f < 18; f++) for (let c = 0; c < 4; c++) glifo(x, Math.floor(hash(f * 4 + c + 9) * 7), 160 + c * 240, 200 + f * 190, 130, f === 9 && c === 1 ? '#9a1a10' : '#2a1a0a'); PAP.t.needsUpdate = true; }
  const rollo = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 1.42, 16), mat(0xd8c088, 0.8)); rollo.rotation.z = Math.PI / 2; g.add(rollo); TEM.userData.rollo = rollo;
  g.add(new THREE.HemisphereLight(0xfff6ea, 0x8a6a4a, 1.0)); const fill = new THREE.DirectionalLight(0xfff4e8, 0.9); fill.position.set(2, 5, 8); g.add(fill); }
function desenrolla(k) { const L = 5.0 * Math.max(0.02, k); PAP.m.scale.y = Math.max(0.02, k); PAP.m.position.z = 2.5 - L / 2 - 2.5 + 2.5; PAP.m.position.z = 2.5 - L / 2; PAP.t.offset.y = 0; PAP.t.repeat.y = Math.max(0.02, k); PAP.t.offset.y = 1 - Math.max(0.02, k);
  TEM.userData.rollo.position.set(0, 0.09, 2.5 - L); }
set('templo', TEM, { env: 'fireplace', envI: 0.4, fondo: 0x0a0604, niebla: [0x1a1008, 10, 26], exp: 1.05, bloom: 0.4 });

// ===== PIZARRA (x = -100)
const PIZ = new THREE.Group(); PIZ.position.set(-100, 0, 0); const PZ = lienzo(3.2, 2.0, 1600); PZ.m.material.transparent = false; PZ.m.position.y = 1.5; PIZ.add(PZ.m);
caja(PIZ, 3.4, 0.12, 0.1, mat(0x6a4a2a, 0.7), 0, 0.44, 0.03); caja(PIZ, 3.4, 0.12, 0.1, mat(0x6a4a2a, 0.7), 0, 2.56, 0.03); PIZ.add(new THREE.AmbientLight(0xffffff, 1.2));
set('pizarra', PIZ, { fondo: 0x2a2018, exp: 1.0, bloom: 0.1 });
function pizarra(k1, k2, cruz = 0) { const kk = [k1, k2, cruz].map(v => v.toFixed(2)).join(); if (PZ.k === kk) return; PZ.k = kk; const x = PZ.x; x.fillStyle = '#1e3a2a'; x.fillRect(0, 0, 1600, 1000);
  for (let i = 0; i < 400; i++) { x.fillStyle = `rgba(255,255,255,${hash(i) * 0.04})`; x.fillRect(hash(i * 3) * 1600, hash(i * 5) * 1000, 40, 4); }
  x.strokeStyle = 'rgba(240,240,230,0.85)'; x.lineWidth = 8; x.beginPath(); x.moveTo(800, 120); x.lineTo(800, 900); x.stroke();
  // cada palabra centrada en su mitad, con ≥100 px de margen a la línea central (ancho máx. 600 px), e icono de tiza debajo
  x.textAlign = 'center'; x.fillStyle = '#f2efe2';
  const tam = txt => { let f = 130; x.font = `900 ${f}px ${FONT}`; while (x.measureText(txt).width > 560 && f > 60) { f -= 4; x.font = `900 ${f}px ${FONT}`; } return f; };
  const fs = Math.min(tam('¿DENTRO?'), tam('¿QUEMADO?'));
  const esc = (txt, cx, k) => { if (k <= 0) return; x.font = `900 ${fs}px ${FONT}`; x.save(); const w = x.measureText(txt).width; x.beginPath(); x.rect(cx - w / 2 - 10, 0, (w + 20) * k, 1000); x.clip(); x.fillText(txt, cx, 250); x.restore(); };
  const tiza = (k, f) => { if (k <= 0) return; x.save(); x.globalAlpha = Math.min(1, k * 1.5); x.strokeStyle = '#f2efe2'; x.lineWidth = 12; x.lineCap = 'round'; x.lineJoin = 'round'; f(); x.restore(); };
  // vasija (izquierda): ánfora con asas y un cuerpo esquemático al lado
  tiza(k1, () => { const cx = 400, y0 = 330; x.beginPath(); x.moveTo(cx - 40, y0); x.lineTo(cx + 40, y0); x.moveTo(cx - 30, y0); x.bezierCurveTo(cx - 30, y0 + 50, cx - 120, y0 + 70, cx - 115, y0 + 170);
    x.bezierCurveTo(cx - 110, y0 + 260, cx - 40, y0 + 300, cx, y0 + 300); x.bezierCurveTo(cx + 40, y0 + 300, cx + 110, y0 + 260, cx + 115, y0 + 170); x.bezierCurveTo(cx + 120, y0 + 70, cx + 30, y0 + 50, cx + 30, y0);
    x.moveTo(cx - 70, y0 + 60); x.bezierCurveTo(cx - 150, y0 + 40, cx - 150, y0 + 130, cx - 105, y0 + 125); x.moveTo(cx + 70, y0 + 60); x.bezierCurveTo(cx + 150, y0 + 40, cx + 150, y0 + 130, cx + 105, y0 + 125);
    x.moveTo(cx - 90, y0 + 170); x.lineTo(cx + 90, y0 + 170); x.stroke();
    x.beginPath(); x.moveTo(cx, y0 + 360); x.lineTo(cx, y0 + 420); x.moveTo(cx - 25, y0 + 395); x.lineTo(cx, y0 + 365); x.lineTo(cx + 25, y0 + 395); x.stroke(); });
  // llama (derecha) sobre unas brasas
  tiza(k2, () => { const cx = 1200, yb = 640; const fl = (s, dx) => { x.beginPath(); x.moveTo(cx + dx, yb - 300 * s); x.bezierCurveTo(cx + dx + 110 * s, yb - 170 * s, cx + dx + 120 * s, yb - 40 * s, cx + dx, yb);
      x.bezierCurveTo(cx + dx - 120 * s, yb - 40 * s, cx + dx - 110 * s, yb - 170 * s, cx + dx - 25 * s, yb - 220 * s); x.bezierCurveTo(cx + dx - 20 * s, yb - 150 * s, cx + dx + 10 * s, yb - 200 * s, cx + dx, yb - 300 * s); x.stroke(); };
    fl(1, 0); fl(0.5, 0); x.beginPath(); x.moveTo(cx - 150, yb + 30); x.lineTo(cx + 150, yb + 30); x.moveTo(cx - 110, yb + 60); x.lineTo(cx + 110, yb + 60); x.stroke(); });
  esc('¿DENTRO?', 400, k1); esc('¿QUEMADO?', 1200, k2);
  if (cruz) { x.font = `900 ${Math.round(170 * cruz)}px ${FONT}`; x.fillStyle = '#ffd23a'; x.fillText('?', 400 + 190, 600); x.fillText('?', 1200 + 210, 470); }
  PZ.t.needsUpdate = true; }

// ===== RÍO con cocodrilos (x = -200)
const RIO = new THREE.Group(); RIO.position.set(-200, 0, 0); const CROCS = [];
{ const agua = new THREE.Mesh(new THREE.PlaneGeometry(60, 10), mat(0x2a6a6a, 0.12, 0.1)); agua.rotation.x = -Math.PI / 2; agua.position.set(0, 0.0, -2); RIO.add(agua); RIO.userData.agua = agua;
  for (const z of [3.5, -7.5]) { const o = new THREE.Mesh(new THREE.PlaneGeometry(60, 5), pbr('aerial_beach_01', [12, 1], { color: 0xe8d0a0 })); o.rotation.x = -Math.PI / 2; o.position.set(0, 0.05, z); RIO.add(o); }
  for (let i = 0; i < 9; i++) { const x = -14 + i * 3.6 + hash(i) * 1.5, z = -9 + hash(i + 3) * 1.5; const tr0 = cil(RIO, 0.09, 0.14, 4.2, mat(0x8a6a3a, 0.9), x, 2.1, z, 8); tr0.rotation.z = (hash(i + 5) - 0.5) * 0.3;
    for (let k = 0; k < 7; k++) { const h = new THREE.Mesh(new THREE.ConeGeometry(0.22, 1.8, 4), mat(0x3a7a2a, 0.8)); h.geometry.translate(0, 0.9, 0); h.position.set(x, 4.1, z); h.rotation.set(1.9, k * 0.9, 0); RIO.add(h); } }
  for (let i = 0; i < 8; i++) { const c = cocodrilo(1.2); c.position.set(-9 + i * 2.6 + hash(i + 11) * 0.5, -0.24, 0.3 - (i % 2) * 1.6 - hash(i + 2) * 0.4); c.rotation.y = (i % 3 === 2 ? Math.PI + 0.6 : -0.6) + (hash(i) - 0.5) * 0.4; RIO.add(c); CROCS.push(c); }
  const sol = new THREE.DirectionalLight(0xfff0d0, 2.8); sol.position.set(6, 12, 8); sol.target.position.set(0, 0, -2); sol.castShadow = true; Object.assign(sol.shadow.camera, { left: -12, right: 12, top: 10, bottom: -10 }); RIO.add(sol, sol.target); }
set('rio', RIO, { env: 'qwantani_noon_puresky', envI: 0.8, bg: 'qwantani_noon_puresky', exp: 1.0, bloom: 0.2 });

// ===== MACETAS de trigo y cebada (x = -300)
const MAC = new THREE.Group(); MAC.position.set(-300, 0, 0); const TALLOS = [[], []];
{ caja(MAC, 3, 0.9, 1.2, mat(0x8a6a4a, 0.7), 0, 0.45, 0); const fondo = new THREE.Mesh(new THREE.PlaneGeometry(8, 5), new THREE.MeshStandardMaterial({ map: paredGlifos(1600, 1000, 7, 8, 5, '#6a4a2a', '#d8b880'), roughness: 0.9 })); fondo.position.set(0, 2.3, -1.5); MAC.add(fondo);
  [-0.65, 0.65].forEach((x, j) => { pon(MAC, 'ceramic_pot', x, 0.9, 0, 1.6); for (let i = 0; i < 9; i++) { const g = new THREE.Group(); g.position.set(x + (hash(i + j * 9) - 0.5) * 0.22, 1.5, (hash(i * 3 + j) - 0.5) * 0.22); g.rotation.z = (hash(i + 4) - 0.5) * 0.3; MAC.add(g);
    const t = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.008, 0.6, 5), mat(0x7a9a3a, 0.7)); t.position.y = 0.3; g.add(t); const e = new THREE.Mesh(new THREE.CapsuleGeometry(0.018, 0.09, 4, 6), mat(j ? 0xd8c070 : 0xc8a050, 0.6)); e.position.y = 0.64; g.add(e); TALLOS[j].push(g); }
    const et = lienzo(0.6, 0.18, 512); et.x.fillStyle = '#f0e0b8'; et.x.fillRect(0, 0, 512, 154); et.x.fillStyle = '#3a2410'; et.x.font = `900 92px ${FONT}`; et.x.textAlign = 'center'; et.x.fillText(j ? 'CEBADA' : 'TRIGO', 256, 112); et.t.needsUpdate = true; et.m.position.set(x, 0.62, 0.61); MAC.add(et.m); });
  const l = new THREE.DirectionalLight(0xffe8c0, 2.4); l.position.set(2, 5, 4); MAC.add(l, l.target); MAC.add(new THREE.HemisphereLight(0xfff0d8, 0x6a4a2a, 0.7)); }
set('macetas', MAC, { env: 'fireplace', envI: 0.3, fondo: 0x2a1a0a, exp: 1.0, bloom: 0.2 });

// ---------- personajes: egipcios (lino blanco, peluca negra), Jager con gafas y con pinza; cocodrilo del templo
const egipcio = (semilla, pelo = 0x111111) => recolor(nuevo(null, 0.76, semilla), { chaqueta: 0xf2ecdc, calzon: 0xf2ecdc, medias: 0xb8845a, zapato: 0x8a6a3a, pelo });
const ESC = egipcio(4), PAR = [egipcio(7), egipcio(8, 0x2a1a10)];
const GAFAS = new THREE.Group(); for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.06, 0.008, 8, 24), mat(0x2a1a10, 0.4, 0.3)); r.position.set(s * 0.085, 0.02, 0.3); GAFAS.add(r); }
caja(GAFAS, 0.05, 0.008, 0.008, mat(0x2a1a10, 0.4), 0, 0.03, 0.31); J.cabeza.add(GAFAS);
const PINZA = new THREE.Group(); caja(PINZA, 0.03, 0.09, 0.03, mat(0xc8a060, 0.6), -0.02, 0, 0); caja(PINZA, 0.03, 0.09, 0.03, mat(0xc8a060, 0.6), 0.02, 0, 0); cil(PINZA, 0.018, 0.018, 0.06, mat(0xb0b0b0, 0.3, 1), 0, 0.01, 0, 8).rotation.z = Math.PI / 2;
PINZA.position.set(0, -0.02, 0.33); J.cabeza.add(PINZA);
const CROC = cocodrilo(1.15); S.add(CROC);
const NUBE = new THREE.Group(); S.add(NUBE);
alReiniciar(() => { GAFAS.visible = false; PINZA.visible = false; CROC.visible = false; CROC.scale.setScalar(1.15); });

// ---- voz y tiempos
const V = await voz('b04_n07', { off: 2.6, huecos: [['cocodrilo', 1, 1.8], ['funcionan', 1, 0.9], ['cocodrilo', 2, 0.6]] });
const T = V.T, Tf = V.Tf;
const flicker = t => LLAMAS.forEach(([ll, pl, h]) => { const f = 0.85 + Math.sin(t * 13 + h * 9) * 0.08 + Math.sin(t * 29 + h * 4) * 0.06; ll.scale.set(1, f, 1); pl.intensity = 5 * f; });

plano(0, 2.6, tarjeta('7', 'CACA DE\nCOCODRILO'));
// templo con antorchas: el papiro gigante se desenrolla por el suelo
plano(2.6, T('el', 1), { set: 'templo', pone: (t, u) => { flicker(t); desenrolla(eo(cl(u / 0.8))); },
  cam: u => ({ p: V3(lerp(1.6, 0.8, u), lerp(1.4, 2.6, ease(u)), lerp(6.4, 5.6, u)), t: V3(0, 0.2, lerp(1.5, 0.0, u)), fov: 48 }) });
// los jeroglíficos se iluminan uno a uno (primer plano del papiro)
plano(T('el', 1), T('entre'), { set: 'templo', pone: (t, u) => { flicker(t); desenrolla(1); },
  cam: u => ({ p: V3(lerp(-0.3, 0.3, u), 1.25, lerp(1.4, 0.6, u)), t: V3(lerp(-0.2, 0.2, u), 0, lerp(0.4, -0.6, u)), fov: 44 }), rot: ['CASI 4.000 AÑOS', T('cuatro'), T('entre'), 'am'] });
// Jager con gafas de lectura, inclinado sobre el papiro
plano(T('entre'), T('ingrediente'), { set: 'templo', pone: (t, u) => { flicker(t); desenrolla(1); J.root.visible = true; J.root.position.set(0.55, 0, -0.2); J.root.rotation.y = -0.6; GAFAS.visible = true;
  J.aplica({ ...POSES.piensa, inclina: 0.35, cabezaX: 0.35, expr: u > 0.6 ? 'sorpresa' : 'duda' }, t, 0.3); },
  cam: u => ({ p: V3(1.8, 1.75, lerp(2.2, 1.9, eo(u))), t: V3(0.4, 1.2, -0.2), fov: 42 }), rot: ['ANTICONCEPTIVO', T('anticonceptivo'), T('ingrediente')] });
// «Ingrediente principal:» redoble, el glifo del cocodrilo crece (rojo, en el papiro)
plano(T('ingrediente'), T('excremento'), { set: 'templo', pone: (t, u) => { flicker(t); desenrolla(1); },
  cam: u => ({ p: V3(-0.15, lerp(0.95, 0.5, eo(u)), lerp(0.55, 0.3, eo(u))), t: V3(-0.15, 0, 0.1), fov: lerp(46, 32, eo(u)), sacude: 0.012 + u * 0.02 }), rot: ['INGREDIENTE:', T('ingrediente'), T('excremento')] });
// ⟂ «excremento de cocodrilo»: un cocodrilo aparece detrás de Jager
const tPop = T('cocodrilo', 1);
plano(T('excremento'), Tf('cocodrilo', 1) + 0.5, { set: 'templo', pone: (t, u, tb) => { flicker(t); desenrolla(1); J.root.visible = true; J.root.position.set(0.3, 0, 0.6); J.root.rotation.y = 0.2; GAFAS.visible = true;
  const k = cl((tb - tPop) / 0.35); J.aplica(k > 0.5 ? { ...POSES.miedo, expr: 'miedo', golpes: [tPop + 0.2] } : { ...POSES.explica, expr: 'normal' }, t, 0.5);
  CROC.visible = k > 0; CROC.position.set(-0.6, 0, -0.8); CROC.rotation.y = -0.5; CROC.scale.setScalar(1.15 * backOut(k)); CROC.userData.anima(t, { abre: k > 0.6 ? 0.6 + Math.sin(t * 8) * 0.1 : 0 }); },
  cam: u => ({ p: V3(0.6, 1.25, 3.2), t: V3(0, 0.8, -0.1), fov: 42 }), rot: ['CACA DE COCODRILO', tPop + 0.05, Tf('cocodrilo', 1) + 0.5, 'am'] });
// silencio incómodo: plano y contraplano Jager ↔ cocodrilo
const tS = Tf('cocodrilo', 1) + 0.5, tS2 = tS + 0.75;
plano(tS, tS2, { set: 'templo', pone: (t) => { flicker(t); desenrolla(1); J.root.visible = true; J.root.position.set(0.3, 0, 0.6); J.root.rotation.y = -2.57; GAFAS.visible = true; J.aplica({ ...POSES.normal, expr: 'miedo', mirar: 0 }, t, 0);
  CROC.visible = true; CROC.position.set(-0.6, 0, -0.8); CROC.rotation.y = -0.5; CROC.userData.anima(t); },
  cam: () => ({ p: V3(-0.3, 1.15, -0.25), t: V3(0.3, 1.45, 0.6), fov: 36 }) });
plano(tS2, T('los', 1), { set: 'templo', pone: (t) => { flicker(t); desenrolla(1); J.root.visible = true; J.root.position.set(0.3, 0, 0.6); J.root.rotation.y = -2.57; GAFAS.visible = true; J.aplica({ ...POSES.normal, expr: 'miedo' }, t, 0);
  CROC.visible = true; CROC.position.set(-0.6, 0, -0.8); CROC.rotation.y = -0.5; CROC.userData.anima(t); CROC.userData.sup.children[5] && (CROC.userData.sup.children[5].visible = true); },
  cam: () => ({ p: V3(0.35, 0.65, 0.4), t: V3(-0.2, 0.35, -0.9), fov: 36 }) });
// pizarra: ¿DENTRO? / ¿QUEMADO?
plano(T('los', 1), T('ahuyentar'), { set: 'pizarra', pone: (t, u, tb) => { const t0 = T('los', 1); pizarra(cl((tb - t0 - 0.1) / 0.5), cl((tb - t0 - 0.5) / 0.5), eo(cl((tb - T('quemaba') - 0.6) / 0.3))); },
  cam: u => ({ p: V3(-100, 1.5, lerp(3.0, 2.75, u)), t: V3(-100, 1.5, 0), fov: 42 }), fija: true });
// «…ahuyentar el momento»: pareja egipcia que huye de una nube verde
plano(T('ahuyentar'), T('personalmente'), { set: 'templo', pone: (t, u, tb) => { flicker(t); desenrolla(1); const t0 = T('ahuyentar');
  PAR.forEach((P, i) => { P.root.visible = true; const k = cl((tb - t0 - 0.3) / 1.6); P.root.position.set(-1.3 + i * 1.1, 0, lerp(-1, 3.5, ease(k)) - i * 0.4); P.root.rotation.y = 0;
    P.aplica(k > 0 ? { ...andar(t * 1.8 + i), brazosArriba: 1, expr: 'asco' } : { ...POSES.feliz, expr: 'feliz' }, t); });
  humo(V3(-0.5, 0.4, lerp(-2.2, 1.8, ease(cl((tb - t0) / 2.0)))), V3(0, 0.3, 0.6), tb, 30, 1.6, 0.9, 0.6, 3, 0x7ac040); },
  cam: u => ({ p: V3(1.0, 1.4, 4.4), t: V3(-0.4, 1.0, 0.9), fov: 44 }), rot: ['AHUYENTA', T('ahuyentar'), T('personalmente')] });
// Jager con pinza en la nariz asiente a cámara
plano(T('personalmente'), Tf('funcionan') + 0.15, { set: 'templo', pone: (t, u, tb) => { flicker(t); desenrolla(1); J.root.visible = true; J.root.position.set(0, 0, 2.0); J.root.rotation.y = 0; PINZA.visible = true;
  J.aplica({ ...POSES.explica, expr: 'agotado', mirar: 0, cabezaX: Math.max(0, Math.sin((tb - T('funcionan')) * 9)) * 0.25 * cl((tb - T('funcionan')) * 3) }, t, 0.6); },
  cam: u => ({ p: V3(0.05, 1.55, lerp(3.8, 3.5, eo(u))), t: V3(0, 1.45, 2.0), fov: 34 }), rot: ['FUNCIONAN', T('funcionan'), Tf('funcionan') + 0.15, 'am'] });
// huida por el pasillo del templo; el cocodrilo bosteza
plano(Tf('funcionan') + 0.15, T('y', 1), { set: 'templo', pone: (t, u) => { flicker(t); desenrolla(1); J.root.visible = true; PINZA.visible = true; J.root.position.set(0.6, 0, lerp(2.0, 7.0, u)); J.root.rotation.y = 0;
  J.aplica({ ...andar(t * 2.4), inclina: 0.25, expr: 'miedo' }, t); CROC.visible = true; CROC.position.set(-0.9, 0, 1.0); CROC.rotation.y = 0.3; CROC.userData.anima(t, { bosteza: Math.sin(cl(u) * Math.PI) }); },
  cam: u => ({ p: V3(1.4, 1.3, 8.6), t: V3(0.2, 0.8, lerp(2.5, 4.5, u)), fov: 46 }) });
// ⟂ prueba de embarazo: trigo y cebada en time-lapse
plano(T('y', 1), T('prueba'), { set: 'templo', pone: (t, u, tb) => { flicker(t); desenrolla(1); J.root.visible = true; J.root.position.set(0.2, 0, 1.6); J.root.rotation.y = 0.5;
  const k = cl((tb - T('reirte')) / 0.3); J.aplica(tr(k, 0, 1, { ...POSES.feliz, brazoD: [1.4, 0.1], frenteD: 0.1, expr: 'feliz', ladeo: Math.sin(t * 14) * 0.08 }, { ...POSES.normal, expr: 'duda' }), t, 0.6);
  CROC.visible = true; CROC.position.set(-0.9, 0, 0.6); CROC.rotation.y = 0.6; CROC.userData.anima(t); },
  cam: u => ({ p: V3(0.9, 1.45, 4.3), t: V3(-0.2, 1.05, 1.2), fov: 42 }) });
plano(T('prueba'), T('segun'), { set: 'macetas', pone: (t, u, tb) => { TALLOS.forEach((L, j) => L.forEach((g, i) => { const k = eo(cl((tb - T('prueba') - j * 0.25 - i * 0.05) / 1.8)); g.scale.set(1, Math.max(0.01, k), 1); g.rotation.x = Math.sin(t * 2 + i) * 0.05; })); },
  cam: u => ({ p: V3(-300, 1.55, lerp(2.6, 2.2, u)), t: V3(-300, 1.4, 0), fov: 40 }), rot: ['TRIGO · CEBADA', T('trigo'), T('segun')] });
plano(T('segun'), T('los', 2), { set: 'macetas', pone: (t) => { TALLOS.forEach(L => L.forEach((g, i) => { g.scale.set(1, 1, 1); g.rotation.x = Math.sin(t * 2 + i) * 0.05; })); },
  cam: u => ({ p: V3(-300 + lerp(1.0, 0.7, u), 2.15, 1.1), t: V3(-300 + 0.5, 2.05, 0), fov: 36 }), rot: ['ALGO DE BASE', T('base'), T('los', 2), 'am'] });
// «Los egipcios no eran tontos»: el escriba se toca la sien
plano(T('los', 2), T('solo'), { set: 'templo', pone: (t, u) => { flicker(t); desenrolla(1); ESC.root.visible = true; ESC.root.position.set(0.3, 0, 1.4); ESC.root.rotation.y = -0.2;
  ESC.aplica({ brazoD: [0.8, 2.3], frenteD: 1.6, brazoI: [0.2, 0.3], expr: 'feliz', mirar: 0, ladeo: 0.15, golpes: [T('tontos')] }, t, 0.6); },
  cam: u => ({ p: V3(0.1, 1.55, lerp(3.6, 3.3, eo(u))), t: V3(0.3, 1.45, 1.4), fov: 36 }), rot: ['NO ERAN TONTOS', T('no'), T('solo')] });
// «Solo tenían mucho cocodrilo»: un río lleno de cocodrilos que saludan
plano(T('solo'), V.fin + 0.8, { set: 'rio', pone: (t, u, tb) => { CROCS.forEach((c, i) => c.userData.anima(t + i, { saluda: cl((tb - T('cocodrilo', 2) - i * 0.08) * 3), nada: 0.3, abre: 0.25 })); },
  cam: u => ({ p: V3(-200 + lerp(-3.5, 2.5, ease(u)), 0.95, 3.0), t: V3(-200 + lerp(-3, 2.2, ease(u)), 0.35, -0.6), fov: 42 }), rot: ['MUCHO COCODRILO', T('cocodrilo', 2), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['papiro', 'kahun', 'egipto', 'anticonceptivo', 'excremento', 'cocodrilo', 'dentro', 'quemaba', 'funcionan', 'trigo', 'cebada', 'tontos'],
  placas: [[2.8, T('el', 1) - 0.1, 'EGIPTO · h. 1800 a. C.']] });
