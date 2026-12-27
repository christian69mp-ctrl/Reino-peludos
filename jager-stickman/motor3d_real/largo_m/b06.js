// Bloque 06 · N.º 5 · LA PÍLDORA ETERNA (antimonio). Planos anclados a la voz b06_n05.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, backOut, hash, tr, FONT,
  J, nuevo, recolor, bigote, set, plano, tarjeta, voz, arranca, $, humo, alReiniciar } from './comun.js';

await carga({ hdris: ['fireplace'], modelos: ['modern_arm_chair_01', 'mantel_clock_01', 'fancy_picture_frame_01', 'vintage_oil_lamp', 'wooden_bookshelf_worn', 'metal_office_desk'] });
const PLATA = mat(0xd8dce2, 0.08, 1.0);

// ===== SALÓN victoriano (x = 0): parqué, papel pintado de rayas, chimenea encendida, sillón, reloj, lámpara; cama del abuelo al fondo
const SAL = new THREE.Group(); const FUEGO = [];
const papel = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 512; const x = c.getContext('2d'); x.fillStyle = '#4a1e26'; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? '#5a2830' : '#3e1820'; x.fillRect(i * 64, 0, 32, 512); } x.fillStyle = 'rgba(220,180,100,0.35)';
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { x.beginPath(); x.ellipse(32 + i * 128 + (j % 2) * 64, 64 + j * 128, 10, 18, 0, 0, 7); x.fill(); } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 2); t.colorSpace = THREE.SRGBColorSpace; return t; })();
{ const g = SAL; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), pbr('herringbone_parquet', [5, 5])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  for (const [x, z, ry] of [[0, -4, 0], [-4, 0, Math.PI / 2], [4, 0, -Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(9, 4.2), new THREE.MeshStandardMaterial({ map: papel, roughness: 0.8 })); p.position.set(x, 2.1, z); p.rotation.y = ry; p.receiveShadow = true; g.add(p);
    const z0 = new THREE.Mesh(new THREE.PlaneGeometry(9, 0.9), mat(0x3a2414, 0.6)); z0.position.set(x, 0.45, z); z0.rotation.y = ry; z0.position.add(V3(Math.sin(ry) * 0.01, 0, Math.cos(ry) * 0.01)); g.add(z0); }
  // chimenea
  const pied = mat(0xe8e0d0, 0.5); caja(g, 1.8, 1.2, 0.5, pied, 0, 0.6, -3.75); caja(g, 2.1, 0.1, 0.65, pied, 0, 1.25, -3.7); const hogar = caja(g, 0.9, 0.7, 0.3, mat(0x111111, 0.9), 0, 0.4, -3.5);
  for (let i = 0; i < 5; i++) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.08 + hash(i) * 0.05, 0.3 + hash(i + 1) * 0.2, 8), new THREE.MeshBasicMaterial({ color: i % 2 ? 0xffb030 : 0xff6a10 })); f.position.set(-0.25 + i * 0.12, 0.25, -3.42); g.add(f); FUEGO.push(f); }
  const fl = new THREE.PointLight(0xff8a30, 6, 7, 1.5); fl.position.set(0, 0.5, -3.1); g.add(fl); FUEGO.luz = fl;
  pon(g, 'mantel_clock_01', 0.5, 1.3, -3.7, 1.2); pon(g, 'fancy_picture_frame_01', 0, 2.3, -3.95, 1.4); pon(g, 'modern_arm_chair_01', -1.6, 0, -2.2, 1.0, 0.6); pon(g, 'vintage_oil_lamp', 1.3, 1.3, -3.7, 1.0);
  pon(g, 'wooden_bookshelf_worn', 3.7, 0, -1.5, 1.0, -Math.PI / 2);
  // cama del abuelo con dosel
  const mad = mat(0x4a2a18, 0.7); caja(g, 1.4, 0.4, 2.1, mad, -2.6, 0.35, 1.6); caja(g, 1.3, 0.16, 2.0, mat(0xf2ece0, 0.9), -2.6, 0.6, 1.6); caja(g, 1.35, 0.1, 1.3, mat(0x2a3a6a, 0.9), -2.6, 0.68, 1.95); caja(g, 0.8, 0.14, 0.35, mat(0xffffff, 0.9), -2.6, 0.74, 0.8);
  for (const [x, z] of [[-3.25, 0.55], [-1.95, 0.55], [-3.25, 2.65], [-1.95, 2.65]]) cil(g, 0.04, 0.04, 2.2, mad, x, 1.1, z, 8); caja(g, 1.4, 0.06, 2.2, mat(0x6a1a22, 0.9), -2.6, 2.2, 1.6);
  g.add(new THREE.HemisphereLight(0xffe8d0, 0x3a2418, 0.55)); const v = new THREE.DirectionalLight(0xfff0e0, 1.2); v.position.set(3, 5, 5); g.add(v);
  // escritorio con el testamento
  pon(g, 'metal_office_desk', 2.2, 0, 1.2, 1.0, -Math.PI / 2); }
set('salon', SAL, { env: 'fireplace', envI: 0.45, fondo: 0x1a0a0a, niebla: [0x1a0e0a, 9, 20], exp: 1.05, bloom: 0.3 });
// cajita de terciopelo con la bolita
const CAJA = new THREE.Group(); { const t = mat(0x6a1020, 0.95); caja(CAJA, 0.12, 0.05, 0.1, t, 0, 0.025, 0); const tapa = new THREE.Group(); tapa.position.set(0, 0.05, -0.05); CAJA.add(tapa); caja(tapa, 0.12, 0.03, 0.1, t, 0, 0.015, 0.05); CAJA.userData.tapa = tapa;
  const b = new THREE.Mesh(new THREE.SphereGeometry(0.022, 24, 16), PLATA); b.position.y = 0.06; CAJA.add(b); CAJA.userData.bola = b; } S.add(CAJA);
const BOLA = new THREE.Mesh(new THREE.SphereGeometry(0.022, 24, 16), PLATA); S.add(BOLA);
// guantes amarillos, colador y orinal
const GUANTES = [J.bI.mano, J.bD.mano].map(m => { const gl = new THREE.Mesh(new THREE.SphereGeometry(0.062, 16, 12), mat(0xf0c020, 0.35)); gl.scale.set(1.05, 1.25, 1.05); m.add(gl); return gl; });
const COLADOR = new THREE.Group(); { const c = new THREE.Mesh(new THREE.SphereGeometry(0.1, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0xc8ccd0, metalness: 1, roughness: 0.3, side: THREE.DoubleSide, wireframe: false })); COLADOR.add(c);
  cil(COLADOR, 0.008, 0.008, 0.22, mat(0xc8ccd0, 0.3, 1), 0.2, 0, 0, 8).rotation.z = Math.PI / 2; } S.add(COLADOR);
const ORINAL = new THREE.Group(); { const b = mat(0xf6f4ee, 0.25); cil(ORINAL, 0.17, 0.13, 0.2, b, 0, 0.1, 0, 24); const r = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.02, 8, 24), b); r.rotation.x = Math.PI / 2; r.position.y = 0.2; ORINAL.add(r);
  const a = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.012, 6, 12, Math.PI), b); a.position.set(0.19, 0.12, 0); a.rotation.z = -Math.PI / 2; ORINAL.add(a); } S.add(ORINAL);
// familia victoriana: abuelo (pelo blanco, bigote), padre
const ABU = bigote(recolor(nuevo(null, 0.74, 51), { chaqueta: 0x2a2a34, calzon: 0x2a2a34, medias: 0x1a1a1a, pelo: 0xf0f0f0 }), 0xf0f0f0);
const PAD = bigote(recolor(nuevo(null, 0.76, 52), { chaqueta: 0x3a2a1a, calzon: 0x3a2a1a, medias: 0x1a1a1a, pelo: 0x4a3018 }));
// testamento: hoja que se escribe, lacre y pluma
const TES = lienzo(0.42, 0.56, 900); TES.m.material.transparent = false; S.add(TES.m);
function testamento(k) { const kk = k.toFixed(2); if (TES.k === kk) return; TES.k = kk; const x = TES.x, w = 900, h = 1200; pergamino(x, w, h);
  x.fillStyle = '#2a1a0a'; x.textAlign = 'center'; x.font = `italic 700 78px serif`; x.fillText('Testamento', w / 2, 150);
  const lin = ['Yo, en plenas facultades,', 'a mi hijo le dejo…', '', 'LA PÍLDORA.']; const tot = lin.join('').length; let n = Math.floor(k * tot);
  lin.forEach((l, i) => { const s = l.slice(0, Math.max(0, n)); n -= l.length; x.font = i === 3 ? `900 92px ${FONT}` : `italic 600 58px serif`; x.fillStyle = i === 3 ? '#9a1a10' : '#2a1a0a'; x.fillText(s, w / 2, 340 + i * 150); });
  if (k >= 1) { x.fillStyle = '#a8141a'; x.beginPath(); x.arc(w * 0.72, 1020, 70, 0, 7); x.fill(); x.fillStyle = '#7a0a10'; x.font = `900 60px serif`; x.fillText('L', w * 0.72, 1042); }
  TES.t.needsUpdate = true; }
const PLUMA = new THREE.Group(); { const p = new THREE.Mesh(new THREE.ConeGeometry(0.025, 0.3, 6), mat(0xf4f0e8, 0.8)); p.position.y = 0.15; PLUMA.add(p); cil(PLUMA, 0.003, 0.003, 0.06, mat(0x222222, 0.4, 0.5), 0, -0.02, 0, 6); } S.add(PLUMA);
const CELESTE = new THREE.SpotLight(0xfff6d0, 0, 6, 0.35, 0.6, 1); CELESTE.position.set(-2.6, 3.8, 1.2); CELESTE.target.position.set(-2.6, 0.8, 1.2); SAL.add(CELESTE, CELESTE.target);

// ===== TOBOGÁN digestivo (x = -100): diagrama cómico dibujado
const TOB = new THREE.Group(); TOB.position.set(-100, 0, 0); const TB = lienzo(3.6, 2.2, 1600); TB.m.material.transparent = false; TOB.add(TB.m); TOB.add(new THREE.AmbientLight(0xffffff, 1.3));
set('tobogan', TOB, { fondo: 0x0a1a2a, exp: 1.0, bloom: 0.2 });
const RUTA = (() => { const p = []; p.push([800, 120], [800, 230]); for (let i = 0; i < 5; i++) { const y = 260 + i * 90; p.push([i % 2 ? 1060 : 540, y], [i % 2 ? 1060 : 540, y + 45], [i % 2 ? 540 : 1060, y + 90]); } p.push([800, 800], [800, 880]); return p; })();
const enRuta = k => { let L = 0; const seg = []; for (let i = 1; i < RUTA.length; i++) { const d = Math.hypot(RUTA[i][0] - RUTA[i - 1][0], RUTA[i][1] - RUTA[i - 1][1]); seg.push(d); L += d; } let r = k * L;
  for (let i = 0; i < seg.length; i++) { if (r <= seg[i]) { const f = r / seg[i]; return [lerp(RUTA[i][0], RUTA[i + 1][0], f), lerp(RUTA[i][1], RUTA[i + 1][1], f)]; } r -= seg[i]; } return RUTA[RUTA.length - 1]; };
function tobogan(k, sale = 0) { const kk = k.toFixed(3) + sale.toFixed(2); if (TB.k === kk) return; TB.k = kk; const x = TB.x, w = 1600, h = 980;
  const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#8ad8f0'); gr.addColorStop(1, '#3a98c8'); x.fillStyle = gr; x.fillRect(0, 0, w, h);
  // silueta del cuerpo
  x.fillStyle = '#f4e0c8'; x.strokeStyle = '#2a1a10'; x.lineWidth = 10; x.beginPath(); x.ellipse(800, 90, 80, 70, 0, 0, 7); x.fill(); x.stroke(); x.beginPath(); x.roundRect(470, 170, 660, 720, 120); x.fill(); x.stroke();
  // tobogán (doble trazo) con escaleras y bañador
  x.lineCap = 'round'; x.lineJoin = 'round'; x.strokeStyle = '#e8402a'; x.lineWidth = 46; x.beginPath(); RUTA.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.stroke();
  x.strokeStyle = '#ffb02a'; x.lineWidth = 18; x.stroke(); x.fillStyle = '#1a1a1a'; x.font = `900 56px ${FONT}`; x.textAlign = 'left'; x.fillText('AQUAPARK', 1180, 300); x.fillText('INTESTINAL', 1180, 360);
  x.font = `700 40px ${FONT}`; x.fillText('¡SIN PARADAS!', 1180, 430);
  // la bolita
  let [bx, by] = enRuta(k); if (sale > 0) { bx = 800 + sale * 300; by = 880 + Math.sin(sale * Math.PI) * -260 + sale * 40; }
  const rg = x.createRadialGradient(bx - 8, by - 8, 2, bx, by, 26); rg.addColorStop(0, '#ffffff'); rg.addColorStop(1, '#8a929a'); x.fillStyle = rg; x.beginPath(); x.arc(bx, by, 24, 0, 7); x.fill();
  if (sale > 0.6) { x.strokeStyle = '#fff6a0'; x.lineWidth = 8; for (let i = 0; i < 8; i++) { const a = i / 8 * 7; x.beginPath(); x.moveTo(bx + Math.cos(a) * 36, by + Math.sin(a) * 36); x.lineTo(bx + Math.cos(a) * 60, by + Math.sin(a) * 60); x.stroke(); } }
  TB.t.needsUpdate = true; }

// ===== LISTA de pergamino (x = -200): del 10 al 5, tachados
const LIS = new THREE.Group(); LIS.position.set(-200, 0, 0); const LS = lienzo(2.2, 2.6, 1200); LS.m.material.transparent = false; LIS.add(LS.m); LIS.add(new THREE.AmbientLight(0xffffff, 1.2));
set('lista', LIS, { fondo: 0x1a120a, exp: 1.0, bloom: 0.1 });
function lista(k) { const kk = k.toFixed(2); if (LS.k === kk) return; LS.k = kk; const x = LS.x, w = 1200, h = 1418; pergamino(x, w, h); x.fillStyle = '#3a2410'; x.textAlign = 'left';
  x.font = `900 76px ${FONT}`; x.fillText('CURANDEROS Y', 130, 170); x.fillText('MÉDICOS ANTIGUOS', 130, 250);
  [['10', 'Sangría'], ['9', 'Sanguijuelas'], ['8', 'Pis en los dientes'], ['7', 'Caca de cocodrilo'], ['6', 'Mercurio'], ['5', 'Píldora eterna']].forEach(([n, l], i) => { const y = 420 + i * 150;
    x.fillStyle = '#9a1a10'; x.font = `900 70px ${FONT}`; x.fillText(n, 130, y); x.fillStyle = '#2a1a0a'; x.font = `700 64px ${FONT}`; x.fillText(l, 280, y);
    const kk2 = cl(k * 7 - i); if (kk2 > 0) { x.strokeStyle = '#1a7a2a'; x.lineWidth = 14; x.beginPath(); x.moveTo(1010, y - 30); x.lineTo(1040, y); x.lineTo(1040 + 50 * kk2, y - 60 * kk2); x.stroke(); } });
  LS.t.needsUpdate = true; }

// ===== CONSULTA 1927 (x = -300): diploma enmarcado, estetoscopio, puerta entreabierta con luz verde
const CON = new THREE.Group(); CON.position.set(-300, 0, 0);
{ const g = CON; const pared = new THREE.Mesh(new THREE.PlaneGeometry(10, 4), pbr('white_plaster_02', [3, 1.3], { color: 0xd8d0b8 })); pared.position.set(0, 2, -1); g.add(pared);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 8), pbr('herringbone_parquet', [3, 3])); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  const dip = lienzo(0.9, 0.65, 1024); { const x = dip.x; x.fillStyle = '#f4ecd8'; x.fillRect(0, 0, 1024, 740); x.strokeStyle = '#8a6a2a'; x.lineWidth = 18; x.strokeRect(30, 30, 964, 680); x.fillStyle = '#2a1a0a'; x.textAlign = 'center';
    x.font = `italic 700 72px serif`; x.fillText('Diploma', 512, 170); x.font = `700 54px serif`; x.fillText('DOCTOR EN MEDICINA', 512, 320); x.font = `italic 600 44px serif`; x.fillText('con todos los honores', 512, 410); x.font = `900 80px serif`; x.fillText('1927', 512, 560);
    x.fillStyle = '#a8141a'; x.beginPath(); x.arc(860, 600, 60, 0, 7); x.fill(); dip.t.needsUpdate = true; }
  dip.m.position.set(-0.6, 1.9, -0.97); g.add(dip.m); caja(g, 1.02, 0.77, 0.04, mat(0x6a4a1a, 0.4, 0.4), -0.6, 1.9, -0.99);
  const est = new THREE.Group(); est.position.set(-0.6, 1.2, -0.94); g.add(est); const tubo = new THREE.Mesh(new THREE.TorusGeometry(0.18, 0.014, 8, 32, Math.PI * 1.3), mat(0x1a1a1a, 0.4)); tubo.rotation.z = Math.PI * 1.15; est.add(tubo);
  const camp = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.025, 20), mat(0xd0d4d8, 0.2, 1)); camp.rotation.x = Math.PI / 2; camp.position.set(0, -0.3, 0.02); est.add(camp); cil(est, 0.008, 0.008, 0.14, mat(0x1a1a1a, 0.4), 0, -0.22, 0.01, 6);
  // puerta entreabierta
  const marco = mat(0x5a3a1a, 0.6); caja(g, 0.1, 2.3, 0.12, marco, 1.0, 1.15, -0.95); caja(g, 0.1, 2.3, 0.12, marco, 2.1, 1.15, -0.95); caja(g, 1.2, 0.1, 0.12, marco, 1.55, 2.35, -0.95);
  const hoja = new THREE.Group(); hoja.position.set(1.05, 0, -0.95); g.add(hoja); caja(hoja, 1.0, 2.2, 0.05, mat(0x7a5232, 0.6), 0.5, 1.1, 0); hoja.rotation.y = 0.5;
  const verde = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 2.2), new THREE.MeshBasicMaterial({ color: 0x5aff7a })); verde.position.set(1.55, 1.1, -1.0); g.add(verde); CON.userData.verde = verde;
  const lv = new THREE.PointLight(0x5aff7a, 3, 5, 1.4); lv.position.set(1.55, 1.2, -0.6); g.add(lv); CON.userData.lv = lv;
  g.add(new THREE.HemisphereLight(0xfff4e0, 0x5a4a3a, 0.7)); const d = new THREE.DirectionalLight(0xfff0e0, 1.2); d.position.set(-2, 4, 4); g.add(d); }
set('consulta', CON, { env: 'fireplace', envI: 0.3, fondo: 0x1a1a14, exp: 1.0, bloom: 0.45 });

alReiniciar(() => { CAJA.visible = false; BOLA.visible = false; GUANTES.forEach(g => g.visible = false); COLADOR.visible = false; ORINAL.visible = false; TES.m.visible = false; PLUMA.visible = false; CELESTE.intensity = 0; CAJA.userData.tapa.rotation.x = 0; });

// ---- voz y tiempos
const V = await voz('b06_n05', { off: 2.6, huecos: [['nuevo', 1, 0.5], ['usar', 1, 0.8], ['momento', 1, 1.1]] });
const T = V.T, Tf = V.Tf;
const fuego = t => { FUEGO.forEach((f, i) => { f.scale.y = 0.8 + Math.sin(t * 12 + i * 2) * 0.2 + Math.sin(t * 27 + i) * 0.1; }); FUEGO.luz.intensity = 6 * (0.85 + Math.sin(t * 13) * 0.1 + Math.sin(t * 29) * 0.05); };
const enMano = (P, o, d = V3(0, -0.06, 0.06), lado = 'bD') => { P.root.updateMatrixWorld(true); o.position.copy(P[lado].mano.localToWorld(d)); };

plano(0, 2.6, tarjeta('5', 'LA PÍLDORA\nETERNA'));
// salón victoriano: se abre la cajita de terciopelo y aparece la bolita
plano(2.6, T('era'), { set: 'salon', pone: (t, u, tb) => { fuego(t); CAJA.visible = true; CAJA.position.set(0.3, 1.31, -3.62); CAJA.rotation.y = 0; const k = eo(cl((tb - T('pildora')) / 0.6)); CAJA.userData.tapa.rotation.x = -k * 1.9; CAJA.userData.bola.rotation.y = t; },
  cam: u => ({ p: V3(lerp(0.6, 0.38, eo(u)), lerp(1.75, 1.52, eo(u)), lerp(-1.8, -3.0, eo(u))), t: V3(0.3, 1.36, -3.62), fov: 36 }), rot: ['ANTIMONIO', T('antimonio'), T('era')] });
// «Era un purgante: te la tragabas…» Jager se la traga; el vientre vibra (tubería)
plano(T('era'), T('te', 2), { set: 'salon', pone: (t, u, tb) => { fuego(t); const k = cl((tb - T('tragabas')) / 0.3); const v = tb > T('tragabas') + 0.3 ? Math.sin(tb * 60) * 0.012 : 0;
  J.root.visible = true; J.root.position.set(0.3 + v, 0, -1.5); J.root.rotation.y = 0.2; J.aplica(k > 0.99 ? { ...POSES.normal, brazoI: [0.4, 0.4], frenteI: 1.2, expr: 'sorpresa' } : { brazoD: [0.9, lerp(1.6, 2.3, k)], frenteD: 1.3, expr: 'duda' }, t, 0.6);
  if (k < 1) { BOLA.visible = true; enMano(J, BOLA, V3(0, -0.06, 0.06)); } },
  cam: u => ({ p: V3(0.55, 1.62, lerp(0.9, 0.7, u)), t: V3(0.3, 1.42, -1.5), fov: 40 }), rot: ['PURGANTE', T('purgante'), T('te', 2)] });
// diagrama: el aquapark intestinal
plano(T('te', 2), T('y', 1), { set: 'tobogan', pone: (t, u) => { tobogan(eo(cl(u)) * 0.85); }, cam: u => ({ p: V3(-100, 0, lerp(3.0, 2.75, u)), t: V3(-100, 0, 0), fov: 44 }), fija: true });
// «…te dejaba el intestino… como nuevo»
plano(T('y', 1), T('y', 2), { set: 'salon', pone: (t, u, tb) => { fuego(t); J.root.visible = true; J.root.position.set(0.3, 0, -1.5); J.root.rotation.y = 0.2; const k = cl((tb - T('como')) / 0.3);
  J.aplica(k > 0 ? { ...POSES.feliz, expr: 'feliz', golpes: [T('como') + 0.1] } : { ...POSES.cansado, expr: 'agotado' }, t, 0.6); },
  cam: u => ({ p: V3(0.4, 1.45, lerp(1.0, 0.7, eo(u))), t: V3(0.3, 1.25, -1.5), fov: 40 }), rot: ['COMO NUEVO', T('como'), T('y', 2), 'am'] });
// «Y aquí viene lo bueno. El metal no se deshace.» Jager se acerca a cámara
plano(T('y', 2), T('sale'), { set: 'salon', pone: (t, u, tb) => { fuego(t); J.root.visible = true; J.root.position.set(0.3, 0, -1.5); J.root.rotation.y = 0; J.aplica({ ...POSES.explica, inclina: 0.2, expr: 'duda', mirar: 0 }, t, 0.7); },
  cam: u => ({ p: V3(0.3, 1.6, lerp(0.5, 0.0, eo(u))), t: V3(0.3, 1.5, -1.5), fov: 40 }), rot: ['NO SE DESHACE', T('deshace'), T('sale')] });
// la bolita sale disparada al final del tobogán: INTACTA
plano(T('sale'), T('asi'), { set: 'tobogan', pone: (t, u, tb) => { const k = cl((tb - T('sale')) / 0.35); tobogan(lerp(0.85, 1, k), cl((tb - T('sale') - 0.35) / 0.4)); },
  cam: u => ({ p: V3(-100, -0.3, lerp(2.4, 2.2, u)), t: V3(-100, -0.35, 0), fov: 44 }), fija: true, rot: ['INTACTA', T('entera'), T('asi'), 'am'] });
// «la buscabas… la lavabas…»: guantes de goma y colador, de espaldas, junto al orinal
plano(T('asi'), T('y', 3), { set: 'salon', pone: (t, u, tb) => { fuego(t); J.root.visible = true; J.root.position.set(1.6, 0, 0.8); J.root.rotation.y = Math.PI - 0.4; GUANTES.forEach(g => g.visible = true);
  const lav = tb > T('lavabas'); J.aplica({ brazoD: [0.9, 0.8 + Math.sin(t * (lav ? 14 : 6)) * 0.25], frenteD: 0.8, brazoI: [0.5, 0.5], inclina: 0.35, expr: 'asco' }, t, 0.6);
  ORINAL.visible = true; ORINAL.position.set(1.85, 0, 0.35); COLADOR.visible = true; enMano(J, COLADOR, V3(0, -0.05, 0.1)); COLADOR.rotation.z = Math.sin(t * (lav ? 14 : 6)) * 0.3; },
  cam: u => ({ p: V3(1.4, 1.55, 2.9), t: V3(1.7, 0.8, 0.5), fov: 42 }), rot: ['BUSCA · LAVA', T('buscabas'), T('y', 3)] });
// ⟂ «…y la volvías a usar»: mira a cámara con la bolita en dos dedos; congelado
plano(T('y', 3), T('un', 3), { set: 'salon', congela: [Tf('usar'), Tf('usar') + 0.8], pone: (t, u) => { fuego(t); J.root.visible = true; J.root.position.set(0.3, 0, -1.5); J.root.rotation.y = 0; GUANTES.forEach(g => g.visible = true);
  J.aplica({ brazoD: [0.9, 1.9], frenteD: 1.6, brazoI: [0.2, 0.3], expr: 'feliz', mirar: 0, ladeo: 0.12 }, t, 0.6); BOLA.visible = true; enMano(J, BOLA, V3(0, 0.03, 0.08)); },
  cam: u => ({ p: V3(0.35, 1.62, 0.1), t: V3(0.3, 1.5, -1.5), fov: 40 }), rot: ['REUTILIZABLE ♻', Tf('usar') - 0.1, T('un', 3), 'am'] });
// «una sola píldora… a una familia entera»: abuelo, padre e hijo se pasan la cajita
plano(T('un', 3), T('y', 4), { set: 'salon', pone: (t, u, tb) => { fuego(t); const ps = [ABU, PAD, J]; ps.forEach((P, i) => { P.root.visible = true; P.root.position.set(-1.0 + i * 0.95, 0, -2.6); P.root.rotation.y = 0; });
  const k = cl((tb - T('familia')) / 1.5) * 2; const quien = Math.min(2, Math.floor(k)); ps.forEach((P, i) => P.aplica(i === quien ? { brazoD: [0.8, 0.9], frenteD: 0.9, expr: 'feliz', mirar: 0 } : { ...POSES.normal, expr: i === 2 && quien < 2 ? 'duda' : 'normal', mirar: 0 }, t + i, 0));
  CAJA.visible = true; const a = (() => { ps[quien].root.updateMatrixWorld(true); return ps[quien].bD.mano.localToWorld(V3(0, -0.06, 0.07)); })(); CAJA.position.copy(a); CAJA.userData.tapa.rotation.x = 0; },
  cam: u => ({ p: V3(-0.05, 1.55, lerp(0.7, 0.5, u)), t: V3(-0.05, 1.3, -2.6), fov: 42 }), rot: ['1 PÍLDORA = 1 FAMILIA', T('familia'), T('y', 4), 'am'] });
// «…y pasarse en herencia»: testamento con lacre
plano(T('y', 4), T('imaginate'), { set: 'salon', pone: (t, u, tb) => { fuego(t); TES.m.visible = true; TES.m.position.set(2.2, 0.79, 1.2); TES.m.rotation.set(-Math.PI / 2, 0, Math.PI / 2 - 0.1); const k = cl((tb - T('y', 4)) / (T('imaginate') - T('y', 4) - 0.3)); testamento(k);
  PLUMA.visible = k < 1; PLUMA.position.set(2.2 + lerp(0.15, -0.1, k), 0.81, 1.2 + Math.sin(t * 20) * 0.03); PLUMA.rotation.set(0, 0, -0.5); },
  cam: u => ({ p: V3(2.25, 1.55, 1.2 + 0.01), t: V3(2.2, 0.79, 1.2), fov: 44 }), rot: ['EN HERENCIA', T('herencia'), T('imaginate')] });
// «Imagínate a tu abuelo en su lecho de muerte: "Hijo… ha llegado el momento"»
plano(T('imaginate'), Tf('momento') + 0.15, { set: 'salon', pone: (t, u, tb) => { fuego(t); ABU.root.visible = true; ABU.root.position.set(-2.6, 0.66, 2.25); ABU.root.rotation.set(-Math.PI / 2 + 0.25, 0, 0, 'YXZ');
  ABU.aplica({ brazoD: [1.1, 0.4], frenteD: 0.3, expr: 'agotado', mirar: 0 }, t, tb > T('hijo') ? 0.5 : 0); CELESTE.intensity = tb > T('ha') ? 18 : 0;
  J.root.visible = true; J.root.position.set(-1.8, 0, 2.6); J.root.rotation.y = -2.3; J.aplica({ ...POSES.normal, brazoD: [0.8, 0.6], frenteD: 0.5, expr: 'duda' }, t, 0);
  CAJA.visible = tb > T('ha'); ABU.root.updateMatrixWorld(true); CAJA.position.copy(ABU.bD.mano.localToWorld(V3(0, -0.06, 0.06))); },
  cam: u => ({ p: V3(-0.6, 1.8, lerp(1.0, 1.3, eo(u))), t: V3(-2.4, 0.9, 1.6), fov: 46 }), rot: ['«HA LLEGADO EL MOMENTO»', T('ha'), Tf('momento') + 0.15] });
// reacción: horror absoluto
plano(Tf('momento') + 0.15, T('hasta'), { set: 'salon', pone: (t, u) => { fuego(t); J.root.visible = true; J.root.position.set(-1.8, 0, 2.6); J.root.rotation.y = 0.2; J.aplica({ ...POSES.miedo, expr: 'miedo', mirar: 0 }, t, 0); },
  cam: u => ({ p: V3(-1.6, 1.62, lerp(4.2, 3.8, eo(u))), t: V3(-1.8, 1.5, 2.6), fov: lerp(40, 32, eo(u)), sacude: 0.01 }) });
// «Hasta aquí, curanderos y médicos antiguos»: lista tachada
plano(T('hasta'), T('pero'), { set: 'lista', pone: (t, u) => { lista(eo(cl(u / 0.85))); }, cam: u => ({ p: V3(-200, lerp(0.25, -0.3, u), lerp(3.0, 2.85, u)), t: V3(-200, lerp(0.25, -0.3, u), 0), fov: 50 }), fija: true });
// «…el número cuatro te lo recetaba un médico con título… en 1927»
plano(T('pero'), V.fin + 0.8, { set: 'consulta', pone: (t, u, tb) => { const p = 0.7 + Math.sin(t * 5) * 0.3; CON.userData.lv.intensity = 3 * p; CON.userData.verde.material.color.setHSL(0.36, 1, 0.45 + p * 0.15); },
  cam: u => ({ p: V3(-300 + lerp(-0.4, 0.7, ease(u)), 1.6, lerp(2.2, 2.6, u)), t: V3(-300 + lerp(-0.6, 1.3, ease(u)), 1.5, -1.0), fov: 44 }), rot: ['CON TÍTULO · 1927', T('titulo'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['antimonio', 'metal', 'purgante', 'nuevo', 'deshace', 'entera', 'usar', 'familia', 'herencia', 'momento', 'titulo', '1927'],
  placas: [[2.8, T('era') - 0.1, 'INGLATERRA · S. XVIII']] });
