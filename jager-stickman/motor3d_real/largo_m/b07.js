// Bloque 07 · N.º 4 · AGUA RADIACTIVA (Radithor, Eben Byers). Planos anclados a la voz b07_n04.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, backOut, hash, tr, FONT,
  J, nuevo, recolor, bigote, set, plano, tarjeta, voz, arranca, $, humo, alReiniciar } from './comun.js';

await carga({ hdris: ['qwantani_noon_puresky', 'fireplace', 'misty_pines'], modelos: ['metal_office_desk', 'modern_arm_chair_01'] });
const VERDE = 0x6aff8a;
const VIDRIO_V = new THREE.MeshPhysicalMaterial({ color: 0x3a9a5a, roughness: 0.1, transmission: 0.6, thickness: 0.02, transparent: true, opacity: 0.8, emissive: 0x1a6a2a, emissiveIntensity: 0.6 });
function botella() { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.12, 14), VIDRIO_V); b.position.y = 0.06; g.add(b); const c = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.03, 0.05, 12), VIDRIO_V); c.position.y = 0.145; g.add(c);
  const t = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 0.02, 10), mat(0xd8c050, 0.3, 0.8)); t.position.y = 0.18; g.add(t); return g; }
const decoCanvas = (w, h, f) => { const c = lienzo(w, h, 1024); f(c.x, 1024, Math.round(1024 * h / w)); c.t.needsUpdate = true; return c; };

// ===== ESCAPARATE art déco (x = 0)
const ESC = new THREE.Group(); const GLOW = [];
const POSTER = lienzo(1.6, 2.2, 1024); POSTER.m.material.transparent = false;
function cartel(sello = 0) { const kk = sello.toFixed(2); if (POSTER.k === kk) return; POSTER.k = kk; const x = POSTER.x, w = 1024, h = 1408;
  x.fillStyle = '#10261a'; x.fillRect(0, 0, w, h); for (let i = 0; i < 24; i++) { x.strokeStyle = i % 2 ? '#c8a040' : '#2a5a3a'; x.lineWidth = 14; x.beginPath(); x.moveTo(w / 2, 560); const a = Math.PI + i / 23 * Math.PI; x.lineTo(w / 2 + Math.cos(a) * 900, 560 + Math.sin(a) * 900); x.stroke(); }
  x.fillStyle = '#c8a040'; x.fillRect(40, 40, w - 80, 16); x.fillRect(40, h - 56, w - 80, 16);
  x.fillStyle = '#9affb0'; x.shadowColor = '#6aff8a'; x.shadowBlur = 40; x.textAlign = 'center'; x.font = `900 170px ${FONT}`; x.fillText('RADITHOR', w / 2, 760); x.shadowBlur = 0;
  x.fillStyle = '#f2e6c0'; x.font = `900 84px ${FONT}`; x.fillText('¡ENERGÍA', w / 2, 920); x.fillText('PERPETUA!', w / 2, 1020); x.font = `700 50px ${FONT}`; x.fillText('agua con radio · 2 microcuries', w / 2, 1140);
  if (sello > 0) { x.save(); x.translate(w / 2, 720); x.rotate(-0.25); x.scale(1 + (1 - sello) * 1.5, 1 + (1 - sello) * 1.5); x.globalAlpha = cl(sello * 2); x.strokeStyle = '#d81a1a'; x.lineWidth = 26; x.strokeRect(-430, -130, 860, 260); x.fillStyle = '#d81a1a'; x.font = `900 170px ${FONT}`; x.fillText('PROHIBIDO', 0, 60); x.restore(); }
  POSTER.t.needsUpdate = true; }
{ const g = ESC; const tiles = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { x.fillStyle = (i + j) % 2 ? '#1a1a1a' : '#e8e0cc'; x.fillRect(i * 128, j * 128, 128, 128); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(10, 10); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), new THREE.MeshStandardMaterial({ map: tiles, roughness: 0.25, metalness: 0.1 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const pared = new THREE.Mesh(new THREE.PlaneGeometry(12, 5), mat(0x173a2a, 0.7)); pared.position.set(0, 2.5, -2.5); g.add(pared);
  for (let i = 0; i < 7; i++) caja(g, 0.06, 5, 0.04, mat(0xc8a040, 0.25, 1), -3 + i, 2.5, -2.46);
  // estanterías con productos que brillan
  const prod = (tipo, x, y) => { const gg = new THREE.Group(); gg.position.set(x, y, -2.15); g.add(gg); let m;
    if (tipo === 0) { m = cil(gg, 0.09, 0.09, 0.1, mat(0xf2ece0, 0.4), 0, 0.05, 0, 20); const t = new THREE.Mesh(new THREE.CylinderGeometry(0.092, 0.092, 0.03, 20), new THREE.MeshStandardMaterial({ color: VERDE, emissive: VERDE, emissiveIntensity: 1.2 })); t.position.y = 0.11; gg.add(t); GLOW.push(t.material); }
    else if (tipo === 1) { m = caja(gg, 0.22, 0.12, 0.04, mat(0x5a2a10, 0.5), 0, 0.06, 0); const l = new THREE.Mesh(new THREE.PlaneGeometry(0.16, 0.06), new THREE.MeshStandardMaterial({ color: VERDE, emissive: VERDE, emissiveIntensity: 1.0 })); l.position.set(0, 0.06, 0.021); gg.add(l); GLOW.push(l.material); }
    else { const tub = new THREE.Mesh(new THREE.CapsuleGeometry(0.035, 0.18, 4, 10), new THREE.MeshStandardMaterial({ color: 0xf0f0f0, emissive: VERDE, emissiveIntensity: 0.6 })); tub.rotation.z = Math.PI / 2; tub.position.y = 0.04; gg.add(tub); GLOW.push(tub.material); } };
  for (const y of [0.9, 1.5, 2.1]) { caja(g, 5.6, 0.05, 0.4, mat(0xc8a040, 0.25, 1), 0, y, -2.25); for (let i = 0; i < 9; i++) prod((i + Math.round(y * 3)) % 3, -2.4 + i * 0.6, y + 0.025); }
  const et = [['CREMA', -2.4], ['CHOCOLATE', 0], ['PASTA DE DIENTES', 2.4]];
  for (const [txt, x0] of et) { const c = decoCanvas(1.4, 0.22, (x, w, h) => { x.fillStyle = '#0a1a10'; x.fillRect(0, 0, w, h); x.fillStyle = '#c8a040'; x.font = `900 ${Math.round(h * 0.6)}px ${FONT}`; x.textAlign = 'center'; x.fillText(txt + ' AL RADIO', w / 2, h * 0.72); }); c.m.position.set(x0, 2.75, -2.44); g.add(c.m); }
  POSTER.m.position.set(3.6, 1.7, -2.4); g.add(POSTER.m); caja(g, 1.7, 2.3, 0.04, mat(0xc8a040, 0.25, 1), 3.6, 1.7, -2.46);
  const luzV = new THREE.PointLight(VERDE, 3, 5, 1.6); luzV.position.set(0, 1.6, -1.6); g.add(luzV);
  g.add(new THREE.HemisphereLight(0xfff4e0, 0x2a2a2a, 0.7)); const d = new THREE.DirectionalLight(0xfff0d8, 1.6); d.position.set(2, 5, 5); d.castShadow = true; g.add(d);
  // marco del escaparate (primer término)
  for (const x of [-3.2, 3.2]) caja(g, 0.25, 4, 0.25, mat(0x1a1a1a, 0.4, 0.6), x, 2, 2.0); caja(g, 6.6, 0.3, 0.25, mat(0x1a1a1a, 0.4, 0.6), 0, 3.6, 2.0); }
set('escaparate', ESC, { env: 'fireplace', envI: 0.4, fondo: 0x0a1a10, exp: 1.0, bloom: 0.55 });
const BOT_J = botella(); S.add(BOT_J);
const AURA = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(120,255,150,0.9)'); g.addColorStop(1, 'rgba(120,255,150,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); S.add(AURA);
const LUZ_J = new THREE.PointLight(VERDE, 0, 3, 1.4); S.add(LUZ_J);

// ===== CAMPO DE GOLF (x = 100)
const GOLF = new THREE.Group(); GOLF.position.set(100, 0, 0);
{ const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? '#4a8a3a' : '#559a42'; x.fillRect(0, i * 32, 512, 32); } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 6); t.colorSpace = THREE.SRGBColorSpace;
  const cesped = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ map: t, roughness: 0.9 })); cesped.rotation.x = -Math.PI / 2; cesped.receiveShadow = true; GOLF.add(cesped);
  cil(GOLF, 0.01, 0.01, 1.6, mat(0xf2f2f2, 0.4), -3, 0.8, -8, 6); const ban = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.32), new THREE.MeshStandardMaterial({ color: 0xd81a1a, side: THREE.DoubleSide })); ban.position.set(-2.75, 1.45, -8); GOLF.add(ban);
  for (let i = 0; i < 12; i++) { const x0 = -14 + i * 2.6, z0 = -14 - hash(i) * 6; cil(GOLF, 0.12, 0.18, 2.4, mat(0x5a3a1a, 0.9), x0, 1.2, z0, 8); const co = new THREE.Mesh(new THREE.SphereGeometry(1.2 + hash(i + 2) * 0.5, 14, 10), mat(0x2a6a2a, 0.9)); co.position.set(x0, 3.0, z0); co.castShadow = true; GOLF.add(co); }
  const sol = new THREE.DirectionalLight(0xfff4e0, 2.8); sol.position.set(5, 10, 6); sol.castShadow = true; GOLF.add(sol, sol.target); }
set('golf', GOLF, { env: 'qwantani_noon_puresky', envI: 0.8, bg: 'qwantani_noon_puresky', exp: 1.0, bloom: 0.2 });
const BYERS = recolor(nuevo(null, 0.78, 61), { chaqueta: 0xc8b088, calzon: 0x7a5a3a, medias: 0xd8c0a0, zapato: 0x5a3a1a, pelo: 0x3a2a1a });
{ const g = new THREE.Mesh(new THREE.SphereGeometry(0.32, 20, 10, 0, Math.PI * 2, 0, 1.3), mat(0x9a8a6a, 0.9)); g.position.y = 0.04; BYERS.cabeza.add(g); const v = caja(BYERS.cabeza, 0.3, 0.02, 0.18, mat(0x9a8a6a, 0.9), 0, 0.12, 0.3); }
const PALO = new THREE.Group(); cil(PALO, 0.008, 0.008, 0.95, mat(0xc8c8c8, 0.3, 1), 0, -0.45, 0, 6); caja(PALO, 0.1, 0.03, 0.04, mat(0x8a8a8a, 0.3, 1), 0.04, -0.93, 0); S.add(PALO);
const PELOTA = new THREE.Mesh(new THREE.SphereGeometry(0.022, 14, 10), mat(0xffffff, 0.3)); S.add(PELOTA);

// ===== CONSULTA del médico (x = -100) con receta y sello
const CON = new THREE.Group(); CON.position.set(-100, 0, 0); const REC = lienzo(0.3, 0.4, 600); REC.m.material.transparent = false;
{ const pared = new THREE.Mesh(new THREE.PlaneGeometry(10, 4), mat(0x6a7a6a, 0.8)); pared.position.set(0, 2, -1.5); CON.add(pared); const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 8), pbr('herringbone_parquet', [3, 3])); suelo.rotation.x = -Math.PI / 2; CON.add(suelo);
  pon(CON, 'metal_office_desk', 0, 0, 0, 1.0); REC.m.rotation.x = -Math.PI / 2; REC.m.position.set(0.1, 0.79, 0.25); CON.add(REC.m);
  for (let i = 0; i < 6; i++) { const b = botella(); b.position.set(-0.5 + (i % 3) * 0.09, 0.765, -0.1 + Math.floor(i / 3) * 0.09); CON.add(b); }
  CON.add(new THREE.HemisphereLight(0xfff4e0, 0x4a4a3a, 0.8)); const d = new THREE.DirectionalLight(0xfff0e0, 1.6); d.position.set(2, 4, 3); d.castShadow = true; CON.add(d, d.target); }
set('consulta', CON, { env: 'fireplace', envI: 0.4, fondo: 0x2a2a24, exp: 1.0, bloom: 0.3 });
function receta(sello) { const kk = sello.toFixed(2); if (REC.k === kk) return; REC.k = kk; const x = REC.x, w = 600, h = 800; x.fillStyle = '#f6f2e6'; x.fillRect(0, 0, w, h); x.fillStyle = '#2a2a3a'; x.textAlign = 'left';
  x.font = `700 44px serif`; x.fillText('Rx', 40, 90); x.font = `italic 500 36px serif`; ['Radithor', '3 botellas al día', 'durante meses'].forEach((l, i) => x.fillText(l, 60, 220 + i * 70));
  if (sello > 0) { x.save(); x.translate(w / 2, 600); x.rotate(-0.2); const s = 1 + (1 - sello) * 1.3; x.scale(s, s); x.globalAlpha = cl(sello * 2); x.strokeStyle = '#1a3ab8'; x.lineWidth = 12; x.strokeRect(-220, -60, 440, 120); x.fillStyle = '#1a3ab8'; x.font = `900 76px ${FONT}`; x.textAlign = 'center'; x.fillText('RECETADO', 0, 28); x.restore(); }
  REC.t.needsUpdate = true; }
const MEDICO = bigote(recolor(nuevo(null, 0.78, 62), { chaqueta: 0xf2f2f2, calzon: 0x2a2a34, medias: 0x1a1a1a, pelo: 0x2a2a2a }));

// ===== MONTAÑA de botellas (x = -200)
const MON = new THREE.Group(); MON.position.set(-200, 0, 0); const PILA = [];
{ const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 10), mat(0x2a2420, 0.9)); suelo.rotation.x = -Math.PI / 2; MON.add(suelo); const fondo = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), mat(0x1a2a20, 0.9)); fondo.position.set(0, 3, -3); MON.add(fondo);
  const geo = new THREE.CylinderGeometry(0.035, 0.035, 0.17, 8); const im = new THREE.InstancedMesh(geo, VIDRIO_V, 1400); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
  for (let i = 0; i < 1400; i++) { const r = Math.sqrt(hash(i * 3)) * 1.4, a = hash(i * 7) * Math.PI * 2; const h = Math.max(0, (1.4 - r)) * 1.1 * hash(i * 11 + 1) + 0.04; e.set(hash(i) * 3, hash(i + 1) * 3, hash(i + 2) * 3); q.setFromEuler(e);
    m4.compose(V3(Math.cos(a) * r, h, Math.sin(a) * r - 0.5), q, V3(1, 1, 1)); im.setMatrixAt(i, m4); PILA.push(h); }
  im.count = 0; MON.add(im); MON.userData.im = im; const sp = new THREE.SpotLight(0xfff4e0, 30, 8, 0.6, 0.5, 1.2); sp.position.set(0, 5, 2); sp.target.position.set(0, 0.5, -0.5); MON.add(sp, sp.target);
  MON.add(new THREE.HemisphereLight(0xe0ffe8, 0x1a1a1a, 0.5)); }
set('monton', MON, { env: 'fireplace', envI: 0.3, fondo: 0x0a120c, exp: 1.0, bloom: 0.5 });

// ===== LÁPIDA art déco en la niebla (x = -300)
const LAP = new THREE.Group(); LAP.position.set(-300, 0, 0);
{ const suelo = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), pbr('forest_ground_04', [5, 5])); suelo.rotation.x = -Math.PI / 2; LAP.add(suelo); const pie = mat(0x8a8a88, 0.7);
  caja(LAP, 1.1, 0.2, 0.4, pie, 0, 0.1, 0); caja(LAP, 0.9, 1.2, 0.25, pie, 0, 0.8, 0); caja(LAP, 0.7, 0.2, 0.25, pie, 0, 1.5, 0); caja(LAP, 0.5, 0.15, 0.25, pie, 0, 1.67, 0);
  const t = lienzo(0.8, 1.0, 512); { const x = t.x; x.fillStyle = 'rgba(0,0,0,0)'; x.clearRect(0, 0, 512, 640); x.fillStyle = '#3a3a38'; x.textAlign = 'center'; x.font = `900 64px ${FONT}`; x.fillText('EBEN', 256, 160); x.fillText('BYERS', 256, 240);
    x.font = `700 54px ${FONT}`; x.fillText('1880 – 1932', 256, 360); x.strokeStyle = '#3a3a38'; x.lineWidth = 6; x.beginPath(); x.moveTo(120, 420); x.lineTo(392, 420); x.stroke(); t.t.needsUpdate = true; }
  t.m.position.set(0, 0.85, 0.126); LAP.add(t.m);
  LAP.add(new THREE.HemisphereLight(0x8a9ab8, 0x1a1a20, 0.6)); const l = new THREE.DirectionalLight(0xb8c8e8, 1.4); l.position.set(-2, 4, 3); LAP.add(l, l.target); }
set('lapida', LAP, { env: 'misty_pines', envI: 0.4, fondo: 0x5a6070, niebla: [0x5a6070, 2, 9], exp: 0.95, bloom: 0.15 });

// ===== RAYOS X (x = -400): radiografía dibujada; la mandíbula parpadea (sin gore)
const RX = new THREE.Group(); RX.position.set(-400, 0, 0); const RXC = lienzo(3.2, 2.0, 1600); RXC.m.material.transparent = false; RX.add(RXC.m); RX.add(new THREE.AmbientLight(0xffffff, 1.2));
set('rayosx', RX, { fondo: 0x000000, exp: 1.0, bloom: 0.6 });
function rayos(t, mand = 1, alarma = 0) { const x = RXC.x, w = 1600, h = 1000; x.fillStyle = '#04140a'; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(80,255,140,0.12)'; x.lineWidth = 2; for (let i = 0; i < h; i += 8) { x.beginPath(); x.moveTo(0, i + (t * 40) % 8); x.lineTo(w, i + (t * 40) % 8); x.stroke(); }
  x.strokeStyle = '#8affb0'; x.fillStyle = 'rgba(140,255,180,0.18)'; x.lineWidth = 10; x.shadowColor = '#6aff8a'; x.shadowBlur = 24; const cx = 800;
  x.beginPath(); x.ellipse(cx, 230, 120, 135, 0, 0, 7); x.fill(); x.stroke(); for (const s of [-1, 1]) { x.beginPath(); x.ellipse(cx + s * 48, 230, 30, 34, 0, 0, 7); x.stroke(); }
  x.beginPath(); x.moveTo(cx - 14, 270); x.lineTo(cx, 300); x.lineTo(cx + 14, 270); x.stroke();
  x.save(); x.globalAlpha = mand; x.strokeStyle = alarma ? '#ff4a4a' : '#8affb0'; x.beginPath(); x.moveTo(cx - 95, 320); x.quadraticCurveTo(cx, 420, cx + 95, 320); x.stroke(); for (let i = -3; i <= 3; i++) { x.beginPath(); x.moveTo(cx + i * 22, 338 + Math.abs(i) * -4); x.lineTo(cx + i * 22, 362 - Math.abs(i) * 6); x.stroke(); } x.restore();
  x.beginPath(); x.moveTo(cx, 370); x.lineTo(cx, 860); x.stroke(); for (let i = 0; i < 6; i++) { const y = 470 + i * 48; x.beginPath(); x.ellipse(cx, y, 150 - i * 8, 26, 0, Math.PI * 0.05, Math.PI * 0.95); x.stroke(); }
  x.beginPath(); x.moveTo(cx - 170, 430); x.lineTo(cx + 170, 430); x.stroke(); for (const s of [-1, 1]) { x.beginPath(); x.moveTo(cx + s * 170, 430); x.lineTo(cx + s * 260, 640); x.lineTo(cx + s * (s > 0 ? 200 : 300), 820); x.stroke(); }
  x.beginPath(); x.ellipse(cx, 880, 130, 50, 0, 0, 7); x.stroke(); x.shadowBlur = 0;
  x.fillStyle = 'rgba(140,255,180,0.8)'; x.font = `700 36px monospace`; x.textAlign = 'left'; x.fillText('RX · 1931', 60, 70); RXC.t.needsUpdate = true; }

// ===== RECORTE de periódico de 1990 (x = -500)
const PER = new THREE.Group(); PER.position.set(-500, 0, 0); const PC = lienzo(2.4, 1.6, 1600); PC.m.material.transparent = false; PER.add(PC.m); PER.add(new THREE.AmbientLight(0xffffff, 1.2));
{ const x = PC.x, w = 1600, h = 1066; x.fillStyle = '#f0ece0'; x.fillRect(0, 0, w, h); x.fillStyle = '#1a1a1a'; x.textAlign = 'center'; x.font = `800 54px ${FONT}`; x.fillText('Wall Street Journal (recreación)', w / 2, 110);
  x.fillRect(80, 140, w - 160, 6); x.font = `600 34px serif`; x.fillText('1990', w / 2, 190); x.fillRect(80, 210, w - 160, 2);
  x.font = `900 82px serif`; ['«El agua de radio funcionó', 'muy bien… hasta que se le', 'cayó la mandíbula»'].forEach((l, i) => x.fillText(l, w / 2, 340 + i * 100));
  x.fillStyle = '#555'; for (let c = 0; c < 4; c++) for (let r = 0; r < 9; r++) x.fillRect(100 + c * 360, 680 + r * 38, 320 - (r === 8 ? 140 : 0), 14);
  x.font = `italic 500 28px serif`; x.fillStyle = '#333'; x.fillText('(titular traducido)', w / 2, 1040); PC.t.needsUpdate = true; }
set('periodico', PER, { fondo: 0x1a1a1a, exp: 1.0, bloom: 0.1 });
const PC2 = lienzo(2.4, 1.6, 1600); PC2.m.material.transparent = false; PER.add(PC2.m); PC2.m.position.z = 0.01;
{ const x = PC2.x, w = 1600, h = 1066; x.fillStyle = '#e8dcc0'; x.fillRect(0, 0, w, h); x.fillStyle = '#1a1a1a'; x.textAlign = 'center'; x.font = `800 50px ${FONT}`; x.fillText('Prensa de 1932 (recreación)', w / 2, 100); x.fillRect(80, 130, w - 160, 6);
  x.font = `900 110px ${FONT}`; x.fillText('MUERE EBEN BYERS', w / 2, 300); x.font = `800 70px ${FONT}`; x.fillText('envenenado por el «agua de radio»', w / 2, 420);
  x.fillStyle = '#555'; for (let c = 0; c < 4; c++) for (let r = 0; r < 12; r++) x.fillRect(100 + c * 360, 520 + r * 40, 320 - (r === 11 ? 120 : 0), 14); PC2.t.needsUpdate = true; }
alReiniciar(() => { PC.m.visible = true; PC2.m.visible = false; PC2.m.rotation.z = 0; PC2.m.scale.setScalar(1); });

alReiniciar(() => { BOT_J.visible = false; AURA.visible = false; LUZ_J.intensity = 0; PALO.visible = false; PELOTA.visible = false; MON.userData.im.count = 0; });

// ---- voz y tiempos
const V = await voz('b07_n04', { off: 2.6, huecos: [['beber', 1, 1.0], ['1932', 1, 0.8], ['mandibula', 2, 1.0]] });
const T = V.T, Tf = V.Tf;
const brillo = t => GLOW.forEach((m, i) => m.emissiveIntensity = 0.9 + Math.sin(t * 3 + i) * 0.3);

plano(0, 2.6, tarjeta('4', 'AGUA\nRADIACTIVA'));
// escaparate: crema, chocolate y pasta de dientes que brillan
plano(2.6, T('cremas'), { set: 'escaparate', pone: (t) => { brillo(t); cartel(0); }, cam: u => ({ p: V3(lerp(-0.6, 0.6, u), lerp(2.2, 1.8, u), lerp(5.6, 4.6, eo(u))), t: V3(0, 1.6, -2.2), fov: 46 }) });
plano(T('cremas'), T('y', 1), { set: 'escaparate', pone: (t) => { brillo(t); cartel(0); }, cam: u => ({ p: V3(lerp(-2.4, 2.2, ease(u)), 1.5, -0.6), t: V3(lerp(-2.4, 2.2, ease(u)), 1.45, -2.2), fov: 44 }), rot: ['RADIO EN TODO', T('cremas'), T('y', 1), 'am'] });
// cartel «RADITHOR · ¡ENERGÍA PERPETUA!» que se despliega
plano(T('y', 1), Tf('beber') + 0.1, { set: 'escaparate', pone: (t, u) => { brillo(t); cartel(0); POSTER.m.scale.y = Math.max(0.02, eo(cl(u / 0.4))); },
  cam: u => ({ p: V3(3.3, 1.75, lerp(0.6, 0.4, u)), t: V3(3.6, 1.7, -2.4), fov: 42 }), rot: ['«ENERGÍA PERPETUA»', T('radiactiva'), Tf('beber') + 0.1, 'am'] });
alReiniciar(() => POSTER.m.scale.y = 1);
// Jager brinda con una botellita verde y empieza a brillar
plano(Tf('beber') + 0.1, T('eben'), { set: 'escaparate', pone: (t, u) => { brillo(t); cartel(0); J.root.visible = true; J.root.position.set(0, 0, 0); J.root.rotation.y = 0; const k = eo(cl(u / 0.5));
  J.aplica({ brazoD: [lerp(0.9, 1.1, k), lerp(1.4, 2.4, k)], frenteD: 1.3, brazoI: [0.2, 0.3], expr: u > 0.55 ? 'feliz' : 'normal', cabezaX: -0.25 * k, mirar: 0 }, t, 0); BOT_J.visible = true;
  J.root.updateMatrixWorld(true); BOT_J.position.copy(J.bD.mano.localToWorld(V3(0, -0.04, 0.06))); BOT_J.rotation.set(-k * 1.6, 0, 0);
  const g = cl((u - 0.5) * 2); AURA.visible = g > 0; AURA.position.set(0, 1.2, -0.2); AURA.scale.setScalar(1.8 + g * 0.8 + Math.sin(t * 8) * 0.1); AURA.material.opacity = g * 0.8; LUZ_J.intensity = g * 4; LUZ_J.position.set(0, 1.3, 0.6); },
  cam: u => ({ p: V3(0.1, 1.5, lerp(2.4, 2.1, eo(u))), t: V3(0, 1.3, 0), fov: 40 }) });
// campo de golf: Byers se hace daño en el brazo con un swing
const tCrac = T('dano');
plano(T('eben'), T('su', 1), { set: 'golf', pone: (t, u, tb) => { BYERS.root.visible = true; BYERS.root.position.set(100, 0, 0); BYERS.root.rotation.y = -1.2; const sw = cl((tb - (tCrac - 0.6)) / 0.6);
  const ang = sw <= 0 ? 0 : Math.sin(sw * Math.PI) * 1; const k = cl((tb - tCrac) / 0.2);
  BYERS.aplica(k > 0 ? { brazoD: [0.4, 0.3], brazoI: [0.9, 1.4], frenteI: 1.4, inclina: 0.2, expr: 'miedo', golpes: [tCrac] } : { brazoD: [0.9 + ang * 0.8, 0.6 - ang * 1.2], brazoI: [0.9 + ang * 0.8, -0.2 - ang], frenteD: 0.2, frenteI: 0.2, giraTronco: -0.6 + ang * 1.4, inclina: 0.3, expr: 'normal' }, t, 0);
  PALO.visible = true; BYERS.root.updateMatrixWorld(true); PALO.position.copy(BYERS.bD.mano.getWorldPosition(V3())); PALO.rotation.set(0, -1.2, k > 0 ? 0.3 : -0.6 + ang * 1.6);
  PELOTA.visible = true; PELOTA.position.set(100 + 0.3, 0.022, 0.25); },
  cam: u => ({ p: V3(100 + 1.6, 1.3, 2.8), t: V3(100, 0.9, 0), fov: 40 }), rot: ['EBEN BYERS', T('eben'), T('su', 1)] });
// «Su médico le recomendó Radithor»: receta con sello
plano(T('su', 1), T('se', 4), { set: 'consulta', pone: (t, u, tb) => { receta(eo(cl((tb - T('radithor')) / 0.25))); MEDICO.root.visible = true; MEDICO.root.position.set(-100 + 0.1, 0, -0.75); MEDICO.root.rotation.y = 0;
  MEDICO.aplica({ brazoD: [0.8, 0.9], frenteD: 0.8, expr: 'feliz', mirar: 0, golpes: [T('radithor')] }, t, 0.3); },
  cam: u => ({ p: V3(-100 + 0.35, 1.6, lerp(1.9, 1.7, u)), t: V3(-100 + 0.05, 1.1, -0.2), fov: 46 }), rot: ['RECETADO', T('radithor'), T('se', 4)] });
// montaña de botellas vacías y contador hasta 1.400
plano(T('se', 4), T('murio'), { set: 'monton', pone: (t, u, tb) => { const k = eo(cl((tb - T('se', 4)) / (T('murio') - T('se', 4) - 0.3))); const n = Math.round(k * 1400); MON.userData.im.count = n;
  $('cont').textContent = n.toLocaleString('es-ES'); $('cont').style.opacity = 1; },
  cam: u => ({ p: V3(-200 + 0.3, lerp(1.0, 1.7, u), lerp(3.0, 3.6, u)), t: V3(-200, 0.5, -0.5), fov: 44 }), rot: ['1.400 BOTELLAS', T('cuatrocientas'), T('murio'), 'am'] });
// lápida art déco en la niebla
plano(T('murio'), T('antes'), { set: 'lapida', pone: () => {}, cam: u => ({ p: V3(-300 + lerp(0.6, 0.3, u), 1.0, lerp(3.2, 2.8, u)), t: V3(-300, 0.9, 0), fov: 40 }), rot: ['1932', T('1932'), T('antes')] });
// rayos X: la mandíbula parpadea (sin gore)
plano(T('antes'), T('decadas'), { set: 'rayosx', pone: (t, u, tb) => { const b = tb > T('mandibula', 1) ? (Math.sin(tb * 18) > 0 ? 1 : 0.15) : 1; rayos(t, b, tb > T('mandibula', 1)); },
  cam: u => ({ p: V3(-400, 0, lerp(2.9, 2.6, u)), t: V3(-400, 0, 0), fov: 42 }), fija: true, rot: ['PARTE DE LA MANDÍBULA', T('mandibula', 1), T('decadas'), 'rojo'] });
// recorte del Wall Street Journal (1990) que gira y se para
plano(T('decadas'), T('hasta'), { set: 'periodico', pone: (t, u) => { const k = eo(cl(u / 0.3)); PC.m.rotation.z = (1 - k) * 4; PC.m.scale.setScalar(0.2 + k * 0.8); },
  cam: u => ({ p: V3(-500, lerp(0.1, 0.15, u), lerp(2.6, 2.1, ease(u))), t: V3(-500, lerp(0, 0.15, u), 0), fov: 42 }), fija: true, rot: ['WALL STREET JOURNAL · 1990', T('wall'), T('hasta')] });
plano(T('hasta'), Tf('mandibula', 2) + 0.1, { set: 'rayosx', pone: (t, u, tb) => { const b = tb > T('cayo') ? (Math.sin(tb * 18) > 0 ? 1 : 0.15) : 1; rayos(t, b, tb > T('cayo')); },
  cam: u => ({ p: V3(-400, 0.55, lerp(1.6, 1.3, eo(u))), t: V3(-400, 0.55, 0), fov: 42 }), fija: true });
alReiniciar(() => { PC.m.rotation.z = 0; PC.m.scale.setScalar(1); });
// ⟂ reacción: Jager se tapa la boca con las dos manos; brilla en verde
plano(Tf('mandibula', 2) + 0.1, T('su', 2), { set: 'escaparate', pone: (t) => { brillo(t); cartel(0); J.root.visible = true; J.root.position.set(0, 0, 0); J.root.rotation.y = 0;
  J.aplica({ brazoI: [1.0, 2.3], brazoD: [1.0, 2.3], frenteI: 1.9, frenteD: 1.9, expr: 'miedo', mirar: 0 }, t, 0); AURA.visible = true; AURA.position.set(0, 1.2, -0.6); AURA.scale.setScalar(2.4 + Math.sin(t * 9) * 0.15); AURA.material.opacity = 0.45; LUZ_J.intensity = 1.5; LUZ_J.position.set(0, 1.3, 0.6); },
  cam: u => ({ p: V3(0.05, 1.55, lerp(1.6, 1.3, eo(u))), t: V3(0, 1.45, 0), fov: 38, sacude: 0.008 }) });
// sello rojo «PROHIBIDO» sobre el cartel
plano(T('su', 2), T('se', 6), { set: 'periodico', pone: (t, u) => { PC.m.visible = false; PC2.m.visible = true; const k = eo(cl(u / 0.3)); PC2.m.rotation.z = (1 - k) * -4; PC2.m.scale.setScalar(0.2 + k * 0.8); },
  cam: u => ({ p: V3(-500, 0, lerp(2.6, 2.3, u)), t: V3(-500, 0, 0), fov: 42 }), fija: true, rot: ['ESCÁNDALO', T('escandalosa'), T('se', 6), 'rojo'] });
plano(T('se', 6), T('por'), { set: 'escaparate', pone: (t, u, tb) => { brillo(t); cartel(eo(cl((tb - T('prohibieron')) / 0.25))); },
  cam: u => ({ p: V3(3.55, 1.7, lerp(0.9, 0.6, u)), t: V3(3.6, 1.7, -2.4), fov: 44 }), rot: ['PROHIBIDO', T('prohibieron'), T('por'), 'rojo'] });
// «Por fin.» Jager deja la botella y se le apaga el brillo
plano(T('por'), V.fin + 0.8, { set: 'escaparate', pone: (t, u) => { brillo(t); cartel(1); J.root.visible = true; J.root.position.set(0, 0, 0); J.root.rotation.y = 0; const k = eo(cl(u / 0.6));
  J.aplica({ ...POSES.cansado, brazoD: [0.3, 0.3], expr: 'feliz', mirar: 0 }, t, 0); AURA.visible = k < 1; AURA.position.set(0, 1.2, -0.2); AURA.scale.setScalar(2.4); AURA.material.opacity = 0.8 * (1 - k); LUZ_J.intensity = 4 * (1 - k); LUZ_J.position.set(0, 1.3, 0.6); },
  cam: u => ({ p: V3(0.05, 1.5, lerp(2.0, 2.3, u)), t: V3(0, 1.3, 0), fov: 40 }), rot: ['POR FIN', T('fin'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['radio', 'radiactiva', 'byers', 'golf', 'radithor', 'botellas', '1932', 'mandibula', '1990', 'prohibieron', 'fin'],
  placas: [[2.8, T('y', 1) - 0.1, 'EE. UU. · AÑOS 20']] });
