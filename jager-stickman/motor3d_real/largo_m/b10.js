// Bloque 10 · N.º 1 · MOMIA EN POLVO («mumia»). Planos anclados a la voz b10_n01.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, backOut, hash, tr, FONT,
  J, nuevo, recolor, sinPelo, peluca, bigote, set, plano, tarjeta, voz, arranca, $, humo, alReiniciar, flecha, circulo, proyecta } from './comun.js';

await carga({ hdris: ['fireplace', 'cobblestone_street_night'], modelos: ['painted_wooden_table', 'wooden_bookshelf_worn', 'wooden_crate_01', 'wooden_candlestick', 'vintage_oil_lamp', 'wooden_lantern_01', 'barrel_03', 'fancy_picture_frame_01', 'vintage_suitcase'] });
const VEN = mat(0xd8ccae, 0.95), VEN2 = mat(0xc4b48e, 0.95), NEGRO = mat(0x0a0a0a, 0.5);

// ---------- personajes
// momia: vendas en el cuerpo y en la cabeza, ceja vendada que se levanta
const MOM = recolor(nuevo(null, 0.76, 71), { chaqueta: 0xd8ccae, calzon: 0xd0c4a4, medias: 0xd8ccae, zapato: 0xb8a888 }); sinPelo(MOM);
{ for (let i = 0; i < 6; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.025, 6, 28), i % 2 ? VEN : VEN2); r.position.y = [0.27, 0.2, 0.14, -0.18, -0.24, -0.3][i]; r.rotation.set(Math.PI / 2 + (hash(i) - 0.5) * 0.5, 0, (hash(i + 3) - 0.5) * 0.4); r.scale.set(1.0, 1.0, 1); MOM.cabeza.add(r); }
  const ceja = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.025, 0.02), VEN2); ceja.position.set(0.1, 0.11, 0.29); MOM.cabeza.add(ceja); MOM.ceja = ceja;
  const tira = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.25, 0.01), VEN); tira.position.set(-0.08, -0.32, 0.12); tira.rotation.z = 0.3; MOM.tronco?.add(tira); }
// boticario del s. XVII: hábito oscuro, gorro, gafas
const BOT = bigote(recolor(nuevo(null, 0.78, 72), { chaqueta: 0x2a2018, calzon: 0x2a2018, medias: 0x1a1a1a, pelo: 0x9a9aa0 }), 0x8a8a90);
{ const g = cil(BOT.cabeza, 0.2, 0.24, 0.16, mat(0x1a1410, 0.9), 0, 0.3, -0.03, 16); g.rotation.x = -0.15; }
// rallador
const RALL = new THREE.Group(); { const tex = (() => { const c = document.createElement('canvas'); c.width = 128; c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#c8ccd2'; x.fillRect(0, 0, 128, 256); x.fillStyle = '#2a2a2a';
    for (let i = 0; i < 6; i++) for (let j = 0; j < 12; j++) { x.beginPath(); x.ellipse(14 + i * 20 + (j % 2) * 10, 12 + j * 20, 5, 3, 0, 0, 7); x.fill(); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const p = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.26, 0.01), new THREE.MeshStandardMaterial({ map: tex, metalness: 0.8, roughness: 0.35 })); p.position.y = 0.16; RALL.add(p);
  cil(RALL, 0.012, 0.012, 0.1, mat(0x5a3a1a, 0.7), 0, 0.33, 0, 8); } BOT.bD.mano.add(RALL); RALL.rotation.set(0, 0, Math.PI);
// clientes: chichón, pañuelo en la nariz, venda de muelas
const CLI = [0, 1, 2].map(i => recolor(nuevo(null, 0.74, 73 + i), { chaqueta: [0x3a4a2a, 0x5a3a2a, 0x2a3a5a][i], calzon: [0x2a2a1a, 0x3a2a1a, 0x1a1a2a][i], medias: 0xe8e4dc, pelo: [0x3a2a1a, 0x8a6a3a, 0x1a1a1a][i] }));
{ const ch = new THREE.Mesh(new THREE.SphereGeometry(0.08, 14, 10), mat(0xe89a8a, 0.6)); ch.position.set(0.05, 0.3, 0.12); CLI[0].cabeza.add(ch); CLI[0].chichon = ch;
  const pa = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 10), mat(0xffffff, 0.9)); CLI[1].bD.mano.add(pa); pa.position.set(0, 0.03, 0.04);
  const vd = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.035, 6, 24), mat(0xffffff, 0.9)); vd.rotation.x = 0.0; vd.rotation.y = Math.PI / 2; vd.position.y = -0.03; CLI[2].cabeza.add(vd);
  const nudo = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), mat(0xffffff, 0.9)); nudo.position.set(0, 0.3, 0); CLI[2].cabeza.add(nudo); }
// sombra del callejón
const SOM = recolor(nuevo(null, 0.8, 76), { chaqueta: 0x0a0a0c, calzon: 0x0a0a0c, medias: 0x0a0a0c, zapato: 0x050505, pelo: 0x0a0a0c });
{ cil(SOM.cabeza, 0.2, 0.2, 0.22, NEGRO, 0, 0.36, 0, 16); cil(SOM.cabeza, 0.36, 0.36, 0.02, NEGRO, 0, 0.26, 0, 20); }
// familia de los años 20
const FAM = [0, 1, 2].map(i => recolor(nuevo(null, [0.8, 0.74, 0.55][i], 77 + i), { chaqueta: [0x2a2a2e, 0x6a4a5a, 0x3a4a6a][i], calzon: [0x2a2a2e, 0x6a4a5a, 0x2a2a2a][i], medias: 0x222222, pelo: [0x1a1410, 0x5a3a20, 0x8a6a3a][i] }));
bigote(FAM[0]); { const s = cil(FAM[0].cabeza, 0.22, 0.24, 0.16, mat(0x1a1a1a, 0.6), 0, 0.32, 0, 18); cil(FAM[0].cabeza, 0.36, 0.36, 0.015, mat(0x1a1a1a, 0.6), 0, 0.25, 0, 20); }
{ const s = new THREE.Mesh(new THREE.SphereGeometry(0.32, 16, 10, 0, Math.PI * 2, 0, Math.PI * 0.45), mat(0x6a2a3a, 0.8)); s.position.y = 0.06; FAM[1].cabeza.add(s); }
// cuchara de Jager
const CUCH = new THREE.Group(); { cil(CUCH, 0.006, 0.006, 0.2, mat(0xd8dce2, 0.2, 1), 0, 0.1, 0, 6); const c = new THREE.Mesh(new THREE.SphereGeometry(0.028, 12, 8), mat(0xd8dce2, 0.2, 1)); c.scale.set(1, 0.4, 1.4); c.position.y = 0.21; CUCH.add(c); } S.add(CUCH);

// ---------- tarros de botica con etiquetas
const ETQ = {}; for (const n of ['MUMIA', 'THERIACA', 'OPIUM', 'ALOE', 'MYRRHA', 'SAL', 'CASTOREUM', 'SULPHUR']) { const L = lienzo(0.12, 0.07, 256); const x = L.x; pergamino(x, 256, 150); x.strokeStyle = '#3a2410'; x.lineWidth = 6; x.strokeRect(8, 8, 240, 134);
  x.fillStyle = n === 'MUMIA' ? '#8a1a10' : '#2a1a08'; x.textAlign = 'center'; x.font = `900 ${n.length > 7 ? 34 : 44}px serif`; x.fillText(n, 128, 92); L.t.needsUpdate = true; ETQ[n] = L.m.material; }
function tarro(n, alto = 0.24) { const g = new THREE.Group(); const cu = cil(g, 0.085, 0.085, alto, mat(n === 'MUMIA' ? 0xe8dcc0 : [0x2a4a6a, 0xe8e4d8, 0x3a5a3a][Math.floor(hash(n.length) * 3)], 0.25), 0, alto / 2, 0, 20);
  const tapa = cil(g, 0.09, 0.09, 0.04, mat(0x4a2a14, 0.6), 0, alto + 0.02, 0, 20); g.userData.tapa = tapa; const e = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.07), ETQ[n]); e.position.set(0, alto * 0.55, 0.087); g.add(e); return g; }

// ===== BOTICA (x = 0): estanterías de tarros, mostrador, caja con la momia
const BOTI = new THREE.Group(); const TARROS = []; let TMUM;
{ const g = BOTI; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), pbr('old_wood_floor', [5, 5])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  for (const [x, z, ry] of [[0, -3.2, 0], [-5, 0, Math.PI / 2], [5, 0, -Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(12, 4.5), pbr('plastered_stone_wall', [4, 1.5])); p.position.set(x, 2.25, z); p.rotation.y = ry; g.add(p); }
  const mad = mat(0x4a2a14, 0.7);
  for (let k = 0; k < 4; k++) { const y = 0.55 + k * 0.55; caja(g, 7.0, 0.05, 0.35, mad, 0, y, -3.0); }
  for (const x of [-3.5, -1.75, 0, 1.75, 3.5]) caja(g, 0.06, 2.4, 0.35, mad, x, 1.2, -3.0);
  const noms = ['THERIACA', 'OPIUM', 'ALOE', 'MYRRHA', 'SAL', 'CASTOREUM', 'SULPHUR'];
  for (let k = 0; k < 4; k++) for (let i = 0; i < 16; i++) { const x = -3.3 + i * 0.44; if (Math.abs(x + 0.0) < 0.01) continue; const esM = k === 2 && i === 9;
    const t = tarro(esM ? 'MUMIA' : noms[(i + k * 3) % noms.length], 0.2 + hash(i + k * 16) * 0.08); t.position.set(x, 0.58 + k * 0.55, -2.95); g.add(t); TARROS.push(t); if (esM) TMUM = t; }
  // mostrador
  caja(g, 3.2, 1.0, 0.7, mad, 0, 0.5, -0.6); caja(g, 3.3, 0.06, 0.8, mat(0x6a4a2a, 0.5), 0, 1.03, -0.6);
  pon(g, 'vintage_oil_lamp', -1.2, 1.06, -0.6, 1.0); pon(g, 'wooden_crate_01', 2.4, 0, 0.6, 1.1, 0.3);
  g.add(new THREE.HemisphereLight(0xffeed8, 0x3a2a18, 0.85)); const d = new THREE.DirectionalLight(0xfff0d8, 1.2); d.position.set(2, 5, 4); d.castShadow = true; g.add(d);
  const vel = new THREE.PointLight(0xffb060, 2.5, 5, 1.6); vel.position.set(-1.2, 1.9, -0.3); g.add(vel); }
const BRILLO = new THREE.PointLight(0xffe0a0, 0, 1.2, 2); BOTI.add(BRILLO); BRILLO.position.copy(TMUM.position).add(V3(0, 0.2, 0.6));
// tarro grande de MUMIA en el mostrador
const TGR = tarro('MUMIA', 0.3); TGR.scale.setScalar(1.3); TGR.position.set(0.45, 1.06, -0.55); BOTI.add(TGR);
set('botica', BOTI, { env: 'fireplace', envI: 0.5, fondo: 0x1a120a, niebla: [0x1a120a, 9, 20], exp: 1.0, bloom: 0.25 });

// ===== DICCIONARIO y BALANZA (x = -100): mesa con libro abierto
const DIC = new THREE.Group(); DIC.position.set(-100, 0, 0);
{ const g = DIC; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), pbr('old_wood_floor', [4, 4])); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  const p = new THREE.Mesh(new THREE.PlaneGeometry(10, 4), pbr('plastered_stone_wall', [3, 1.2])); p.position.set(0, 2, -2.5); g.add(p);
  pon(g, 'painted_wooden_table', 0, 0, 0, 1); pon(g, 'wooden_candlestick', -0.8, 0.96, -0.2, 1.3); pon(g, 'wooden_bookshelf_worn', 1.8, 0, -2.1, 1);
  g.add(new THREE.HemisphereLight(0xffeed8, 0x3a2a18, 0.7)); const v = new THREE.PointLight(0xffc080, 5, 5, 1.5); v.position.set(-0.6, 1.8, 0.5); g.add(v); }
const LIB = lienzo(1.0, 0.66, 1400); LIB.m.material.transparent = false; LIB.m.rotation.x = -Math.PI / 2 + 0.12; LIB.m.position.set(0, 0.985, 0.05); DIC.add(LIB.m);
caja(DIC, 1.04, 0.03, 0.7, mat(0x5a1a10, 0.7), 0, 0.97, 0.05);
function dicDib(tacha, nueva) { const kk = tacha.toFixed(2) + nueva.toFixed(2); if (LIB.k === kk) return; LIB.k = kk; const x = LIB.x, w = 1400, h = 924; pergamino(x, w, h);
  x.fillStyle = 'rgba(60,30,10,0.35)'; x.fillRect(w / 2 - 6, 0, 12, h); x.fillStyle = '#2a1a08'; x.textAlign = 'left';
  x.font = `italic 600 34px serif`; for (let i = 0; i < 9; i++) { x.fillStyle = 'rgba(42,26,8,0.35)'; x.fillRect(60, 80 + i * 90, 560, 10); x.fillRect(60, 110 + i * 90, 480, 10); }
  x.fillStyle = '#2a1a08'; x.font = `900 64px serif`; x.fillText('MUMIA.', 760, 180); x.font = `italic 600 44px serif`; x.fillText('Betún mineral de Persia,', 760, 260); x.fillText('usado en medicina.', 760, 320);
  if (tacha > 0) { x.strokeStyle = '#c01818'; x.lineWidth = 14; x.lineCap = 'round'; x.beginPath(); x.moveTo(750, 240); x.lineTo(lerp(750, 1300, cl(tacha * 2)), 240); x.stroke(); if (tacha > 0.5) { x.beginPath(); x.moveTo(750, 300); x.lineTo(lerp(750, 1200, cl(tacha * 2 - 1)), 300); x.stroke(); } }
  if (nueva > 0) { x.save(); x.globalAlpha = cl(nueva * 2); x.fillStyle = '#c01818'; x.font = `900 60px ${FONT}`; x.fillText('→ «MOMIA»', 760, 470); x.font = `800 38px ${FONT}`; x.fillText('(cuerpo embalsamado)', 760, 530); x.restore(); }
  LIB.t.needsUpdate = true; }
// balanza: betún contra momia
const BAL = new THREE.Group(); DIC.add(BAL); BAL.position.set(0, 0.96, -0.1); const LAT = mat(0xd8a850, 0.3, 1);
{ cil(BAL, 0.12, 0.14, 0.04, LAT, 0, 0.02, 0, 20); cil(BAL, 0.015, 0.015, 0.6, LAT, 0, 0.32, 0, 8); const brazo = new THREE.Group(); brazo.position.y = 0.62; BAL.add(brazo); BAL.userData.brazo = brazo;
  caja(brazo, 0.8, 0.02, 0.02, LAT, 0, 0, 0); BAL.userData.platos = [-1, 1].map(s => { const p = new THREE.Group(); p.position.x = s * 0.4; brazo.add(p);
    for (const a of [0, 2.1, 4.2]) { const c = cil(p, 0.002, 0.002, 0.3, LAT, Math.cos(a) * 0.06, -0.15, Math.sin(a) * 0.06, 4); }
    const pl = cil(p, 0.12, 0.1, 0.015, LAT, 0, -0.3, 0, 20); return p; });
  const bet = cil(BAL.userData.platos[0], 0.05, 0.05, 0.08, mat(0x0a0a0a, 0.15), 0, -0.25, 0, 16);
  const mm = new THREE.Group(); BAL.userData.platos[1].add(mm); mm.position.y = -0.26; const cu = new THREE.Mesh(new THREE.CapsuleGeometry(0.03, 0.09, 4, 10), VEN); cu.rotation.z = Math.PI / 2; mm.add(cu);
  for (let i = 0; i < 4; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.031, 0.004, 4, 12), VEN2); r.rotation.y = Math.PI / 2; r.position.x = -0.05 + i * 0.033; mm.add(r); } }
set('dic', DIC, { env: 'fireplace', envI: 0.45, fondo: 0x120a06, exp: 1.0, bloom: 0.22 });

// ===== CALLEJÓN de noche (x = -200): la sombra venda un bulto; cartel «MOMIA AUTÉNTICA™»
const CAL = new THREE.Group(); CAL.position.set(-200, 0, 0);
{ const g = CAL; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(6, 16), pbr('cobblestone_floor_04', [3, 8])); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(16, 6), pbr('red_brick_03', [6, 2.2])); p.position.set(s * 2.2, 3, -2); p.rotation.y = -s * Math.PI / 2; g.add(p); }
  pon(g, 'barrel_03', -1.6, 0, -1.2, 1, 0.3); pon(g, 'wooden_crate_01', 0.6, 0, -0.9, 1.0, 0.4); pon(g, 'wooden_lantern_01', 2.05, 2.4, -0.4, 1.4);
  const fa = new THREE.PointLight(0xffb060, 6, 6, 1.6); fa.position.set(1.8, 2.3, -0.4); g.add(fa); const luna = new THREE.DirectionalLight(0x8aa8ff, 1.0); luna.position.set(-2, 6, 2); g.add(luna);
  g.add(new THREE.HemisphereLight(0x3a4a7a, 0x0a0a10, 0.5)); }
const BULTO = new THREE.Group(); CAL.add(BULTO); BULTO.position.set(0.6, 0.62, -0.9);
{ const cu = new THREE.Mesh(new THREE.CapsuleGeometry(0.16, 0.7, 6, 14), VEN); cu.rotation.z = Math.PI / 2; BULTO.add(cu); BULTO.userData.vendas = [];
  for (let i = 0; i < 9; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.165, 0.018, 6, 20), VEN2); r.rotation.y = Math.PI / 2; r.position.x = -0.42 + i * 0.105; BULTO.add(r); BULTO.userData.vendas.push(r); } }
const CART = lienzo(0.9, 0.5, 900); CART.m.material.transparent = false; CART.m.position.set(-1.0, 1.0, -1.8); CART.m.rotation.y = 0.25; CAL.add(CART.m);
{ const x = CART.x; pergamino(x, 900, 500); x.strokeStyle = '#3a2410'; x.lineWidth = 14; x.strokeRect(16, 16, 868, 468); x.fillStyle = '#8a1a10'; x.textAlign = 'center'; x.font = `900 110px ${FONT}`; x.fillText('MOMIA', 450, 200);
  x.font = `900 96px ${FONT}`; x.fillText('AUTÉNTICA™', 450, 330); x.fillStyle = '#3a2410'; x.font = `italic 700 50px serif`; x.fillText('(palabra de honor)', 450, 430); CART.t.needsUpdate = true; }
set('callejon', CAL, { env: 'cobblestone_street_night', envI: 0.25, fondo: 0x060a14, niebla: [0x0a1020, 3, 14], exp: 1.1, bloom: 0.3 });

// ===== PANTALLA NEGRA (x = -600)
const NEG = new THREE.Group(); NEG.position.set(-600, 0, 0); set('negro', NEG, { fondo: 0x000000, exp: 1.0, bloom: 0 });

// ===== LISTA DE PRECIOS DE 1924 (x = -300): papel que se despliega sobre un escritorio
const LIS = new THREE.Group(); LIS.position.set(-300, 0, 0);
{ const g = LIS; const f = new THREE.Mesh(new THREE.PlaneGeometry(8, 6), mat(0x2a1a10, 0.8)); f.position.set(0, 1.5, -0.3); g.add(f); g.add(new THREE.AmbientLight(0xffffff, 0.9)); const l = new THREE.PointLight(0xffe0b0, 14, 8, 1.4); l.position.set(-0.8, 2.4, 2.4); g.add(l); }
const LP = lienzo(1.3, 1.9, 1300); LP.m.material.transparent = false; LIS.add(LP.m); LP.m.position.set(0, 1.5, 0);
const LIN = [['Morphium hydrochloricum', ''], ['Moschus tonquinensis', ''], ['Mel depuratum', ''], ['Mumia vera Aegyptiaca', '12 M/kg'], ['Myrrha electa', ''], ['Natrium bicarbonicum', ''], ['Oleum Menthae', '']];
function listaDib(marca, sello) { const kk = marca.toFixed(2) + sello.toFixed(2); if (LP.k === kk) return; LP.k = kk; const x = LP.x, w = 1300, h = 1900;
  x.fillStyle = '#efe6cf'; x.fillRect(0, 0, w, h); for (let i = 0; i < 600; i++) { x.fillStyle = `rgba(120,90,40,${hash(i) * 0.05})`; x.fillRect(hash(i + 1) * w, hash(i + 2) * h, 3 + hash(i + 3) * 8, 3); }
  x.fillStyle = '#1a1a1a'; x.textAlign = 'center'; x.font = `900 76px serif`; x.fillText('E. MERCK · DARMSTADT', w / 2, 170); x.font = `italic 600 54px serif`; x.fillText('Preisliste · 1924', w / 2, 260);
  x.font = `700 34px ${FONT}`; x.fillStyle = '#7a6a50'; x.fillText('(recreación)', w / 2, 320); x.fillStyle = '#1a1a1a'; x.fillRect(120, 360, w - 240, 6);
  LIN.forEach(([n, p], i) => { const y = 480 + i * 150; const esM = i === 3;
    if (esM && marca > 0) { x.fillStyle = `rgba(255,214,40,${0.75 * cl(marca * 3)})`; x.fillRect(100, y - 70, lerp(0, w - 200, eo(cl(marca * 1.5))), 100); }
    x.fillStyle = '#1a1a1a'; x.textAlign = 'left'; x.font = `${esM ? 900 : 600} ${esM ? 58 : 52}px serif`; x.fillText(n, 130, y); x.textAlign = 'right'; x.fillText(p || '. . . . .', w - 130, y); });
  if (sello > 0) { x.save(); x.translate(w * 0.68, 1640); x.rotate(-0.18); x.globalAlpha = cl(sello * 3); x.strokeStyle = '#a81818'; x.lineWidth = 12; x.strokeRect(-260, -80, 520, 160); x.fillStyle = '#a81818'; x.textAlign = 'center';
    x.font = `900 58px ${FONT}`; x.fillText('ARCHIVO', 0, -10); x.font = `800 40px ${FONT}`; x.fillText('HISTÓRICO MERCK', 0, 50); x.restore(); }
  LP.t.needsUpdate = true; }
set('lista', LIS, { fondo: 0x1a120a, exp: 1.0, bloom: 0.18 });

// ===== 1924 (x = -400): número gigante, coche, radio, gramófono, notas de jazz
const AÑO = new THREE.Group(); AÑO.position.set(-400, 0, 0); const NUM = lienzo(4.4, 1.8, 1600); AÑO.add(NUM.m); NUM.m.position.set(0, 2.2, -1.5);
{ const x = NUM.x; x.clearRect(0, 0, 1600, 655); x.fillStyle = '#ffd21a'; x.strokeStyle = '#0b0b0d'; x.lineWidth = 34; x.textAlign = 'center'; x.font = `900 560px ${FONT}`; x.strokeText('1924', 800, 560); x.fillText('1924', 800, 560); NUM.t.needsUpdate = true; }
{ const g = AÑO; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 10), mat(0x1a1a22, 0.4)); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  const rayos = new THREE.Mesh(new THREE.CircleGeometry(6, 24), new THREE.MeshBasicMaterial({ color: 0x2a1a4a })); rayos.position.set(0, 2.2, -2.5); g.add(rayos); AÑO.userData.fondo = rayos;
  // coche de época
  const coche = new THREE.Group(); coche.position.set(-2.2, 0, 0.2); coche.rotation.y = 0.5; g.add(coche); const roj = mat(0x8a1a1a, 0.3, 0.3);
  caja(coche, 1.6, 0.35, 0.7, roj, 0, 0.5, 0); caja(coche, 0.7, 0.4, 0.66, mat(0x111111, 0.4), -0.25, 0.88, 0); caja(coche, 0.5, 0.3, 0.6, roj, 0.6, 0.78, 0);
  for (const [x, z] of [[-0.5, 0.36], [0.55, 0.36], [-0.5, -0.36], [0.55, -0.36]]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.07, 8, 18), mat(0x111111, 0.6)); r.position.set(x, 0.27, z); coche.add(r); }
  for (const z of [-0.2, 0.2]) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), mat(0xffffd0, 0.2, 0, { emissive: 0xffffa0, emissiveIntensity: 1.5 })); f.position.set(0.86, 0.75, z); coche.add(f); }
  // radio
  const radio = new THREE.Group(); radio.position.set(2.0, 0.55, 0.4); radio.rotation.y = -0.5; g.add(radio); caja(radio, 0.5, 0.6, 0.3, mat(0x6a3a1a, 0.5), 0, 0, 0);
  const alt = new THREE.Mesh(new THREE.CircleGeometry(0.16, 20), mat(0xd8c090, 0.9)); alt.position.set(0, 0.08, 0.152); radio.add(alt); caja(g, 0.6, 0.25, 0.4, mat(0x3a2a1a, 0.6), 2.0, 0.12, 0.4);
  // gramófono
  const gra = new THREE.Group(); gra.position.set(1.0, 0, -0.5); g.add(gra); caja(gra, 0.4, 0.2, 0.4, mat(0x4a2a14, 0.5), 0, 0.5, 0); caja(gra, 0.08, 0.4, 0.08, mat(0x4a2a14, 0.5), 0, 0.2, 0);
  const cuerno = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.6, 20, 1, true), mat(0xd8a850, 0.3, 1, { side: THREE.DoubleSide })); cuerno.position.set(-0.1, 0.95, 0.15); cuerno.rotation.set(-0.9, 0, 0.4); gra.add(cuerno);
  g.add(new THREE.HemisphereLight(0xffffff, 0x2a2a3a, 1.0)); const d = new THREE.DirectionalLight(0xffffff, 1.4); d.position.set(2, 5, 4); g.add(d); AÑO.userData.luz = d; }
const NOTAS = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#ffd21a'; x.strokeStyle = '#0b0b0d'; x.lineWidth = 6; x.font = '900 110px serif'; x.textAlign = 'center'; x.strokeText('♪', 64, 104); x.fillText('♪', 64, 104);
  const t = new THREE.CanvasTexture(c); return Array.from({ length: 10 }, () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true })); s.scale.setScalar(0.3); AÑO.add(s); return s; }); })();
set('anio', AÑO, { env: 'fireplace', envI: 0.5, fondo: 0x14102a, exp: 1.0, bloom: 0.3 });

// ===== ESTUDIO DE FOTO de los años 20 (x = -500): telón pintado, familia y Jager colándose
const FOTO = new THREE.Group(); FOTO.position.set(-500, 0, 0);
{ const g = FOTO; const tel = lienzo(6, 3.4, 1200); const x = tel.x; const gr = x.createRadialGradient(600, 300, 50, 600, 340, 700); gr.addColorStop(0, '#8a8a7a'); gr.addColorStop(1, '#3a3a32'); x.fillStyle = gr; x.fillRect(0, 0, 1200, 680);
  x.fillStyle = 'rgba(255,255,255,0.08)'; for (let i = 0; i < 6; i++) { x.beginPath(); x.ellipse(200 + i * 170, 520, 120, 60, 0, 0, 7); x.fill(); } tel.t.needsUpdate = true; tel.m.material.transparent = false; tel.m.position.set(0, 1.7, -1.6); g.add(tel.m);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(8, 6), pbr('herringbone_parquet', [3, 3])); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  const l1 = new THREE.HemisphereLight(0xffffff, 0x3a3a3a, 1.0); g.add(l1); const l2 = new THREE.DirectionalLight(0xffffff, 1.3); l2.position.set(1, 4, 4); g.add(l2); FOTO.userData.luces = [l1, l2]; }
set('foto', FOTO, { env: 'fireplace', envI: 0.4, fondo: 0x1a1a16, exp: 1.0, bloom: 0.15 });

alReiniciar(() => { CUCH.visible = false; BRILLO.intensity = 0; MOM.ceja.position.y = 0.11; MOM.ceja.rotation.z = 0; TGR.userData.tapa.position.y = 0.32; NOTAS.forEach(n => n.visible = false); RALL.visible = true; BULTO.userData.vendas.forEach(v => v.visible = true); });

const V = await voz('b10_n01', { off: 2.6, huecos: [['molida', 1, 1.0], ['recientes', 1, 0.5], ['vender', 1, 0.6], ['1924', 1, 0.6], ['merck', 2, 0.4]] });
const T = V.T, Tf = V.Tf;
const momiaSentada = (t, tb, o = {}) => { MOM.root.visible = true; MOM.root.position.set(1.15, 0.45, -0.1); MOM.root.rotation.y = o.ry ?? -0.5;
  MOM.aplica({ ...POSES.sentado, alturaCadera: -0.4, sinRodillas: true, brazoI: [0.25, 0.4], brazoD: [0.9, 0.5], frenteD: 0.5, expr: 'enfado', mirar: -0.5, ...o }, t); };

plano(0, T('durante'), tarjeta('1', 'MOMIA\nEN POLVO'));
// travelling por los estantes: un tarro se ilumina, «MUMIA»
plano(T('durante'), T('momia', 1), { set: 'botica', pone: (t, u, tb) => { const k = cl((tb - T('mumia', 1) + 0.3) / 0.4); BRILLO.intensity = 0.5 * k; TMUM.scale.setScalar(1 + 0.15 * spring(k) * k);
  TMUM.children[0].material.emissive = new THREE.Color(0x1a1406).multiplyScalar(k); },
  cam: u => { const k = ease(cl(u / 0.8)); return { p: V3(lerp(-2.6, TMUM.position.x, k), lerp(1.6, TMUM.position.y + 0.1, k), lerp(-1.0, -1.85, k)), t: V3(lerp(-1.6, TMUM.position.x, k), lerp(1.4, TMUM.position.y + 0.12, k), -2.95), fov: lerp(46, 32, k) }; },
  rot: ['«MUMIA»', T('mumia', 1), T('momia', 1), 'am'] });
// el boticario ralla la momia como si fuera queso
plano(T('momia', 1), Tf('molida') + 0.05, { set: 'botica', pone: (t, u, tb) => { momiaSentada(t, tb, { expr: 'normal', mirar: 0.3, ry: -0.2 });
  BOT.root.visible = true; BOT.root.position.set(0.3, 0, 0.25); BOT.root.rotation.y = 1.25; const r = Math.sin(tb * 16); BOT.aplica({ brazoD: [0.7 + r * 0.12, 1.0], frenteD: 1.0 + r * 0.2, brazoI: [0.6, 1.1], frenteI: 1.1, inclina: 0.2, expr: 'feliz', mirar: 0.5 }, t);
  BOT.root.updateMatrixWorld(true); const p = MOM.bD.mano.getWorldPosition(V3()); humo(p.clone().add(V3(0, -0.05, 0.05)), V3(0, -0.5, 0.1), tb, 14, 0.9, 0.06, 0.6, 21); },
  cam: u => ({ p: V3(lerp(1.9, 1.75, u), 1.6, lerp(2.6, 2.3, u)), t: V3(0.8, 1.2, -0.1), fov: 42 }), rot: ['MOLIDA', T('molida'), Tf('molida') + 0.05, 'am'] });
// primer plano de la momia ofendida: la ceja vendada sube
plano(Tf('molida') + 0.05, T('empezo'), { set: 'botica', fija: true, pone: (t, u, tb) => { momiaSentada(t, tb, { expr: 'enfado', mirar: 0.0, calma: 0.3 }); const k = spring(cl((u - 0.2) * 2.5)); MOM.ceja.position.y = 0.11 + 0.05 * k; MOM.ceja.rotation.z = 0.25 * k; },
  cam: u => { const h = MOM.root.position; return { p: V3(h.x - 0.55, 1.72, h.z + 1.15), t: V3(h.x - 0.05, 1.67, h.z), fov: lerp(32, 26, eo(u)) }; }, rot: ['¬¬', T('molida') + 1.0, T('empezo')] });
// diccionario: «mumia = betún» → tachado → «momia»
plano(T('empezo'), T('mumia', 2), { set: 'dic', pone: (t, u, tb) => { dicDib(0, 0); BAL.visible = false; },
  cam: u => ({ p: V3(-100 + lerp(-0.6, -0.4, u), lerp(1.9, 1.8, u), lerp(1.6, 1.3, u)), t: V3(-100, 1.0, 0.0), fov: 44 }), rot: ['ERROR DE TRADUCCIÓN', T('error'), T('mumia', 2)] });
plano(T('mumia', 2), T('y', 1), { set: 'dic', pone: (t, u, tb) => { dicDib(cl((tb - T('embalsamados', 1) + 0.6) / 0.8), cl((tb - T('embalsamados', 1)) / 0.4)); BAL.visible = false; },
  cam: u => ({ p: V3(-100 + lerp(-0.1, 0.25, u), lerp(1.75, 1.6, u), lerp(0.75, 0.6, u)), t: V3(-100 + lerp(0, 0.18, eo(u)), 0.98, 0.0), fov: lerp(44, 36, u) }), rot: ['BETÚN ≠ MOMIA', T('embalsamados', 1), T('y', 1), 'rojo'] });
alReiniciar(() => { BAL.visible = true; });
// balanza: betún ≈ momia
plano(T('y', 1), T('resultado'), { set: 'dic', pone: (t, u, tb) => { dicDib(1, 1); BAL.userData.brazo.rotation.z = Math.sin(tb * 4) * 0.25 * Math.exp(-u * 1.2); BAL.userData.platos.forEach(p => p.rotation.z = -BAL.userData.brazo.rotation.z); },
  cam: u => ({ p: V3(-100 + 0.15, 1.65, lerp(1.2, 1.05, u)), t: V3(-100, 1.35, -0.1), fov: 40 }), rot: ['¿BETÚN = MOMIA?', T('y', 1) + 0.1, T('resultado'), 'am'] });
// cola de clientes en la botica: para todo
plano(T('resultado'), T('y', 2), { set: 'botica', pone: (t, u, tb) => { BOT.root.visible = true; BOT.root.position.set(0, 0, -1.3); BOT.root.rotation.y = 0; BOT.aplica({ brazoD: [0.8, 1.3], frenteD: 1.1, expr: 'feliz', mirar: 0.3 }, t);
  const pal = [T('golpes'), T('hemorragias'), T('dolores')];
  CLI.forEach((C, i) => { C.root.visible = true; const av = eo(cl((tb - T('resultado')) / 1.5)) * 0.4; C.root.position.set(0.9 + i * 0.75 - av, 0, 0.35 + i * 0.2); C.root.rotation.y = 2.6 - i * 0.05;
    C.aplica(i === 1 ? { brazoD: [0.6, 1.8], frenteD: 1.9, expr: 'triste', golpes: [pal[1]] } : i === 2 ? { brazoI: [0.6, 1.4], frenteI: 1.9, expr: 'triste', cabezaZ: 0.2, golpes: [pal[2]] } : { expr: 'agotado', mirar: 0.4, golpes: [pal[0]] }, t + i); });
  CLI[0].chichon.scale.setScalar(1 + 0.2 * Math.abs(Math.sin(tb * 5))); TGR.visible = true; },
  cam: u => ({ p: V3(lerp(2.8, 1.6, ease(u)), 1.75, lerp(3.9, 3.6, u)), t: V3(lerp(1.5, 0.9, ease(u)), 1.2, 0), fov: 42 }), rot: ['PARA TODO', T('golpes'), T('y', 2), 'am'] });
// callejón: la sombra envuelve un bulto en vendas
plano(T('y', 2), Tf('recientes') + 0.3, { set: 'callejon', pone: (t, u, tb) => { SOM.root.visible = true; const k = cl((tb - T('cadaveres')) / 1.2); SOM.root.position.set(-200 + lerp(0.2, 2.6, k * k), 0, -0.3 + k * 0.6); SOM.root.rotation.y = k > 0 ? 1.4 : 0.9;
  SOM.aplica(k > 0 ? mezclaPose(andar(t * 1.6), { inclina: 0.35, expr: 'miedo' }, 0.3) : { brazoD: [0.6, 1.2 + Math.sin(tb * 10) * 0.3], frenteD: 1.2, brazoI: [0.6, 1.1], frenteI: 1.1, inclina: 0.3, expr: 'normal', mirar: -0.5 }, t);
  const nv = Math.floor(cl((tb - T('y', 2)) / (T('cadaveres') - T('y', 2))) * 9); BULTO.userData.vendas.forEach((v, i) => v.visible = i < Math.max(2, nv)); },
  cam: u => ({ p: V3(-200 + lerp(-0.6, -0.3, u), 1.4, lerp(2.6, 2.3, u)), t: V3(-200 + 0.2, 0.9, -1.0), fov: 42 }), rot: ['FALSIFICADAS', T('falsificaban'), Tf('recientes') + 0.3, 'rojo'] });
// Jager con la cuchara frente al tarro: medidor «¿TE LO HARÍAS?» que revienta
plano(Tf('recientes') + 0.3, T('aqui'), { set: 'botica', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(-0.25, 0, -0.05); J.root.rotation.y = 1.25; TGR.visible = true;
  J.aplica({ brazoD: [0.6, 1.5], frenteD: 1.3, brazoI: [0.2, 0.2], expr: u > 0.6 ? 'asco' : 'miedo', mirar: 0, inclina: 0.1, golpes: [T('y', 3) + 0.8] }, t); J.root.updateMatrixWorld(true);
  CUCH.visible = true; CUCH.position.copy(J.bD.mano.getWorldPosition(V3())); CUCH.rotation.set(0.6, 0, 0.2); TGR.userData.tapa.position.y = 0.32 + 0.1 * eo(cl(u * 3));
  const k = cl(u / 0.65), rev = u > 0.68; const a = lerp(-80, 80, eo(k)) + (rev ? Math.sin(tb * 60) * 8 : 0), cx = 1640, cy = 360, r = 190;
  $('svg').innerHTML = `<path d="M${cx - r},${cy} A${r},${r} 0 0 1 ${cx + r},${cy}" fill="none" stroke="#0b0b0d" stroke-width="64"/><path d="M${cx - r},${cy} A${r},${r} 0 0 1 ${cx},${cy - r}" fill="none" stroke="#2ac040" stroke-width="44"/><path d="M${cx},${cy - r} A${r},${r} 0 0 1 ${cx + r * 0.7},${cy - r * 0.7}" fill="none" stroke="#ffd21a" stroke-width="44"/><path d="M${cx + r * 0.7},${cy - r * 0.7} A${r},${r} 0 0 1 ${cx + r},${cy}" fill="none" stroke="#e02a2a" stroke-width="44"/>` +
    `<line x1="${cx}" y1="${cy}" x2="${cx + Math.sin(a * Math.PI / 180) * (r - 20)}" y2="${cy - Math.cos(a * Math.PI / 180) * (r - 20)}" stroke="#0b0b0d" stroke-width="16" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="22" fill="#0b0b0d"/>` +
    (rev ? `<text x="${cx}" y="${cy - r - 50}" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="80" fill="#e02a2a" stroke="#0b0b0d" stroke-width="10" paint-order="stroke" transform="rotate(${Math.sin(tb * 40) * 6} ${cx} ${cy - r - 70})">¡NO!</text>` : ''); },
  cam: (u, tb) => ({ p: V3(1.4, 1.6, 1.9), t: V3(0.15, 1.3, -0.3), fov: 40, sacude: u > 0.68 ? 0.008 : 0 }), rot: ['¿TE LO HARÍAS?', Tf('recientes') + 0.4, T('aqui')] });
// pantalla negra: el giro
plano(T('aqui'), T('segun'), { set: 'negro', pone: () => {}, cam: u => ({ p: V3(-600, 1.5, 3), t: V3(-600, 1.5, 0), fov: 40 }), rot: ['EL GIRO', T('aqui') + 0.1, T('segun'), 'am'] });
// la lista de precios de 1924 se despliega
plano(T('segun'), T('1924'), { set: 'lista', pone: (t, u, tb) => { listaDib(0, 0); const k = eo(cl((tb - T('segun')) / 0.8)); LP.m.scale.y = Math.max(0.02, k); LP.m.position.y = 1.5 + 0.95 * (1 - k); },
  cam: u => ({ p: V3(-300, 1.55, lerp(2.6, 2.3, u)), t: V3(-300, 1.5, 0), fov: 44 }), rot: ['LISTA DE PRECIOS', T('lista'), T('1924')] });
alReiniciar(() => { LP.m.scale.y = 1; LP.m.position.y = 1.5; });
// «1924»: congelado y explosión de color con coche, radio, gramófono y jazz
plano(T('1924'), T('mumia', 3), { set: 'anio', congela: [T('1924') + 0.05, Tf('1924') + 0.5], pone: (t, u, tb) => { const k = cl((tb - Tf('1924') - 0.5) / 0.25);
  AÑO.userData.fondo.material.color.setHex(k > 0.5 ? 0x6a2ab0 : 0x2a1a4a); AÑO.userData.fondo.rotation.z = tb * 0.2; NUM.m.scale.setScalar(1 + 0.12 * spring(k) * k);
  NOTAS.forEach((n, i) => { const f = ((tb * 0.5 + hash(i)) % 1); n.visible = k > 0; n.position.set(lerp(-2.5, 2.5, hash(i + 4)) + Math.sin(tb * 2 + i) * 0.2, 0.6 + f * 2.8, 0.2 + hash(i + 8)); n.material.opacity = 1 - f; }); },
  cam: (u, tb) => ({ p: V3(-400 + Math.sin(tb * 0.6) * 0.3, 1.9, lerp(5.6, 5.0, u)), t: V3(-400, 1.7, -0.6), fov: 46 }), rot: ['1924', T('1924') + 0.05, T('mumia', 3), 'am'], flashIn: true, sinSub: false });
// la línea «Mumia vera Aegyptiaca … 12 M/kg» se ilumina
plano(T('mumia', 3), T('lo', 1), { set: 'lista', pone: (t, u, tb) => { listaDib(cl((tb - T('mumia', 3)) / 0.8), 0); cam.updateMatrixWorld();
  const [x, y] = proyecta(V3(-300 + 0.42, 1.5 + 0.95 - (480 + 3 * 150 - 20) / 1900 * 1.9, 0)); if (tb > T('doce')) $('svg').innerHTML = circulo(x, y, 150, eo(cl((tb - T('doce')) * 2.5)), '#e02a2a'); },
  cam: u => ({ p: V3(-300 + lerp(0.1, 0.25, u), 1.55, lerp(1.25, 1.1, u)), t: V3(-300 + 0.1, 1.5, 0), fov: 40 }), rot: ['12 MARCOS ORO / KILO', T('doce'), T('lo', 1), 'am'] });
// sello del archivo histórico
plano(T('lo', 1), T('tus'), { set: 'lista', pone: (t, u, tb) => { listaDib(1, cl((tb - T('archivo')) / 0.3)); },
  cam: u => ({ p: V3(-300 + 0.3, 1.0, lerp(1.4, 1.25, u)), t: V3(-300 + 0.3, 0.75, 0), fov: 42 }) });
// foto sepia de los años 20 en la que se cuela Jager; luego se colorea
plano(T('tus'), T('y', 4), { set: 'foto', pone: (t, u, tb) => { const col = cl((tb - T('nacido')) / 0.5);
  FAM.forEach((F, i) => { F.root.visible = true; F.root.position.set(-500 + [-0.55, 0.15, -0.2][i], 0, [0, 0, 0.45][i]); F.root.rotation.y = 0; F.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], expr: col > 0 ? 'feliz' : 'normal', calma: 0.2, mirar: 0 }, t + i); });
  J.root.visible = true; const asoma = eo(cl((tb - T('bisabuelos')) / 0.4)); J.root.position.set(-500 + lerp(1.6, 0.85, asoma), 0, -0.1); J.root.rotation.y = -0.2; J.aplica({ ...POSES.saluda, expr: 'feliz', mirar: 0, inclina: -0.1 }, t);
  const sep = new THREE.Color(0xc89a5a), blanco = new THREE.Color(0xffffff); FOTO.userData.luces.forEach(l => l.color.copy(sep.clone().lerp(blanco, col)));
  $('negro').style.opacity = 0; $('svg').innerHTML = `<rect x="40" y="30" width="1840" height="1020" fill="none" stroke="#f2ead8" stroke-width="44"/>`; },
  entorno: { env: null, fondo: 0x1a1a16, exp: 1.0, bloom: 0.12 },
  cam: u => ({ p: V3(-500 + 0.1, 1.35, lerp(4.0, 3.8, u)), t: V3(-500 + 0.1, 1.1, 0), fov: 40 }), rot: ['TUS BISABUELOS', T('bisabuelos'), T('y', 4)] });
// gag final: la momia le quita la cuchara a Jager y se va indignada
plano(T('y', 4), V.fin + 0.8, { set: 'botica', pone: (t, u, tb) => { TGR.visible = true; const q = T('comprando') + 0.2; const quita = tb > q;
  J.root.visible = true; J.root.position.set(0.1, 0, 0.6); J.root.rotation.y = 0.4; J.aplica(quita ? { ...POSES.miedo, expr: 'sorpresa', mirar: 0.6, golpes: [q] } : { brazoD: [0.6, 1.5], frenteD: 1.3, expr: 'feliz', mirar: 0.4 }, t); J.root.updateMatrixWorld(true);
  MOM.root.visible = true; const sal = cl((tb - q - 0.4) / 2.2); MOM.root.position.set(lerp(1.0, 0.7, cl((tb - T('y', 4)) / 0.6)) + sal * 2.2, 0, 0.5 - sal * 0.4); MOM.root.rotation.y = sal > 0 ? 1.4 : -1.2;
  MOM.aplica(sal > 0 ? mezclaPose(andar(t * 0.8), { brazoD: [1.4, 0.3], frenteD: 0.2, expr: 'enfado', cabezaX: -0.15 }, 0.4) : { brazoD: [0.9, 1.0], frenteD: 0.8, expr: 'enfado', mirar: -0.4, golpes: [q] }, t);
  MOM.root.updateMatrixWorld(true); CUCH.visible = true; CUCH.position.copy((quita ? MOM : J).bD.mano.getWorldPosition(V3())); CUCH.rotation.set(quita ? -2.6 : 0.6, 0, 0.2); MOM.ceja.position.y = 0.15; MOM.ceja.rotation.z = 0.25; },
  cam: u => ({ p: V3(lerp(0.6, 1.1, u), 1.5, lerp(3.4, 3.2, u)), t: V3(lerp(0.5, 1.2, ease(u)), 1.15, 0.4), fov: 42 }), rot: ['POR KILOS', T('kilos'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['siglos', 'europa', 'mumia', 'momia', 'egipcia', 'molida', 'error', 'traduccion', 'betun', 'mineral', 'embalsamados', 'golpes', 'hemorragias', 'dolores', 'falsificaban', 'recientes', 'vender', 'giro', 'merck', '1924', 'vera', 'aegyptiaca', 'doce', 'marcos', 'oro', 'kilo', 'bisabuelos', 'kilos'],
  placas: [[T('durante') + 0.2, T('momia', 1) - 0.1, 'BOTICA · SIGLO XVII'], [T('segun') + 0.2, T('1924') - 0.1, 'ALEMANIA · 1924']] });
