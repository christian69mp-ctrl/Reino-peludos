// Bloque 03 · N.º 8 · ORINA PARA LOS DIENTES (Roma, siglo I a. C.: Catulo y Egnatius). Planos anclados a la voz b03_n08.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, hash, tr, FONT,
  J, nuevo, recolor, sinPelo, set, plano, tarjeta, voz, arranca, $, flecha, circulo, proyecta, humo, alReiniciar } from './comun.js';

await carga({ hdris: ['kloofendal_48d_partly_cloudy_puresky', 'fireplace'], modelos: ['marble_bust_01', 'ceramic_pot', 'wooden_crate_01'] });

// ===== FORO ROMANO soleado (x = 0): losas de mármol, templo con columnas estriadas, escalinata, macetas
const FORO = new THREE.Group();
const PLANTAS = [];
{ const g = FORO; const marmol = pbr('marble_01', [8, 8], { color: 0xf0ebe0, roughness: 0.6 });
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), pbr('sandstone_blocks_08', [14, 14], { color: 0xe8dcc4 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const piedra = mat(0xeee6d6, 0.55);
  for (let i = 0; i < 5; i++) caja(g, 16 - i * 0.4, 0.22, 2.2 - i * 0.35, marmol, 0, 0.11 + i * 0.22, -8 + i * 0.17);
  const col = (x, z, h = 5.2) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.4, h, 20), piedra); c.position.set(x, 1.1 + h / 2, z); c.castShadow = c.receiveShadow = true; g.add(c);
    for (let k = 0; k < 20; k++) { const a = k / 20 * Math.PI * 2; const e = new THREE.Mesh(new THREE.BoxGeometry(0.04, h, 0.04), mat(0xd8d0c0, 0.7)); e.position.set(x + Math.cos(a) * 0.37, 1.1 + h / 2, z + Math.sin(a) * 0.37); g.add(e); }
    caja(g, 0.95, 0.25, 0.95, piedra, x, 1.1 + h + 0.12, z); caja(g, 0.95, 0.2, 0.95, piedra, x, 1.2, z); };
  for (let i = 0; i < 7; i++) col(-6 + i * 2, -9.2);
  caja(g, 14.5, 0.8, 1.6, piedra, 0, 7.0, -9.2); const fr = new THREE.Mesh(new THREE.CylinderGeometry(7.6, 7.6, 1.4, 3, 1), piedra); fr.rotation.set(Math.PI / 2, 0, Math.PI / 2); fr.scale.set(0.28, 1, 1); fr.position.set(0, 8.0, -9.2); g.add(fr);
  caja(g, 14, 6, 0.3, mat(0xd8c8a8, 0.8), 0, 4, -11);
  // inscripción en el friso
  const ins = lienzo(8, 0.5, 1600); ins.x.fillStyle = '#e8e0cc'; ins.x.fillRect(0, 0, 1600, 100); ins.x.fillStyle = '#5a4a30'; ins.x.font = `700 70px serif`; ins.x.textAlign = 'center'; ins.x.fillText('SENATVS · POPVLVSQVE · ROMANVS', 800, 75); ins.t.needsUpdate = true; ins.m.position.set(0, 7.0, -8.39); g.add(ins.m);
  pon(g, 'marble_bust_01', -4.2, 1.1, -6.5, 2.2, 0.4);
  // pedestal con el busto y macetas con plantas (las que se marchitan en el remate)
  for (const [x, z] of [[2.2, -2.6], [3.0, -2.9], [1.4, -2.9]]) { const m = pon(g, 'ceramic_pot', x, 0, z, 1.0); const pl = new THREE.Group(); pl.position.set(x, 0.45, z); g.add(pl);
    for (let k = 0; k < 7; k++) { const h = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.6, 4), mat(0x3a8a2a, 0.8)); h.geometry.translate(0, 0.3, 0); h.rotation.set((hash(k + x) - 0.5) * 0.6, k, (hash(k + 2 + x) - 0.5) * 0.6); h.userData.r0 = h.rotation.clone(); pl.add(h); } PLANTAS.push(pl); }
  const sol = new THREE.DirectionalLight(0xfff2d8, 3.0); sol.position.set(8, 14, 8); sol.target.position.set(0, 0, -3); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12 }); g.add(sol, sol.target); g.add(new THREE.HemisphereLight(0xdde8ff, 0xb8a888, 0.6)); }
set('foro', FORO, { env: 'kloofendal_48d_partly_cloudy_puresky', envI: 0.7, bg: 'kloofendal_48d_partly_cloudy_puresky', exp: 1.0, bloom: 0.35 });

// ===== PEDESTAL del vaso dorado con foco (x = -100)
const PED = new THREE.Group(); PED.position.set(-100, 0, 0);
const VASO = new THREE.Group();
{ const suelo = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), mat(0x15120e, 0.9)); suelo.rotation.x = -Math.PI / 2; PED.add(suelo);
  const marmol = pbr('marble_01', [1, 2], { color: 0xf0ebe0, roughness: 0.5 }); cil(PED, 0.32, 0.36, 1.1, marmol, 0, 0.55, 0, 24); cil(PED, 0.42, 0.42, 0.08, marmol, 0, 1.14, 0, 24);
  const oro = mat(0xffc23a, 0.18, 1); const perfil = [[0, 0], [0.09, 0], [0.1, 0.02], [0.03, 0.04], [0.025, 0.14], [0.06, 0.17], [0.1, 0.24], [0.11, 0.34], [0.105, 0.34], [0.095, 0.25], [0.055, 0.18], [0, 0.17]].map(([a, b]) => new THREE.Vector2(a, b));
  const v = new THREE.Mesh(new THREE.LatheGeometry(perfil, 40), oro); v.castShadow = true; VASO.add(v);
  const liq = new THREE.Mesh(new THREE.CircleGeometry(0.098, 32), mat(0xe8c830, 0.1, 0, { emissive: 0x605010 })); liq.rotation.x = -Math.PI / 2; liq.position.y = 0.3; VASO.add(liq);
  VASO.position.set(0, 1.18, 0); PED.add(VASO);
  const foco = new THREE.SpotLight(0xfff2d0, 0, 8, 0.32, 0.4, 1); foco.position.set(0, 5, 0.6); foco.target = VASO; foco.castShadow = true; PED.add(foco); PED.userData.foco = foco;
  PED.add(new THREE.AmbientLight(0xffffff, 0.08)); }
set('ped', PED, { env: 'fireplace', envI: 0.35, fondo: 0x050403, exp: 1.0, bloom: 0.3 });

// ===== MAPA de Hispania (x = -200): pergamino, flecha a la Meseta, interrogación
const MAPA = new THREE.Group(); MAPA.position.set(-200, 0, 0); const MP = lienzo(4.0, 2.6, 1600); MP.m.material.transparent = false; MAPA.add(MP.m);
{ const l = new THREE.PointLight(0xffd8a0, 26, 12, 1.4); l.position.set(-1.2, 1.2, 3); MAPA.add(l); MAPA.add(new THREE.AmbientLight(0xffffff, 0.7)); }
set('mapa', MAPA, { fondo: 0x1a120a, exp: 1.0, bloom: 0.15 });
function hispania(flechaK, interK, interPulso = 0) { const kk = flechaK.toFixed(2) + interK.toFixed(2) + interPulso.toFixed(2); if (MP.k === kk) return; MP.k = kk; const x = MP.x; pergamino(x, 1600, 1040);
  x.fillStyle = 'rgba(120,150,160,0.35)'; x.fillRect(0, 0, 1600, 1040);
  x.fillStyle = '#e8d3a0'; x.strokeStyle = '#5a3a1a'; x.lineWidth = 8; x.beginPath();
  [[260, 260], [560, 200], [900, 230], [1180, 220], [1320, 300], [1260, 420], [1220, 560], [1120, 700], [1000, 820], [760, 880], [520, 860], [340, 780], [300, 640], [220, 520], [240, 380]].forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill(); x.stroke();
  x.fillStyle = '#3a2410'; x.font = `900 64px serif`; x.textAlign = 'center'; x.fillText('HISPANIA', 760, 330);
  if (flechaK > 0) { x.save(); x.globalAlpha = cl(flechaK * 3); const y = lerp(-200, 520, eo(flechaK)); x.strokeStyle = '#9a1a10'; x.lineWidth = 20; x.beginPath(); x.moveTo(840, y - 260); x.lineTo(840, y); x.stroke();
    x.fillStyle = '#9a1a10'; x.beginPath(); x.moveTo(800, y - 20); x.lineTo(880, y - 20); x.lineTo(840, y + 40); x.fill(); if (flechaK >= 1) { x.font = `900 56px ${FONT}`; x.fillText('CELTÍBEROS', 840, 650); } x.restore(); }
  if (interK > 0) { x.save(); x.globalAlpha = cl(interK * 2); x.fillStyle = '#9a1a10'; x.font = `900 ${Math.round(520 * (1 + interPulso * 0.06))}px ${FONT}`; x.textAlign = 'center'; x.fillText('?', 780, 760); x.restore(); }
  MP.t.needsUpdate = true; }

// ===== personajes: Catulo (toga con banda roja, ceño), Egnatius (sonrisa que deslumbra), dos romanos de fondo
const toga = (P, banda = 0x9a1a1a) => { const b = mat(banda, 0.8); const t = caja(P.tronco, 0.06, 0.62, 0.36, b, 0.1, 0.36, 0.02); t.rotation.z = -0.5; t.rotation.y = 0.2; return P; };
const CAT = toga(recolor(nuevo(null, 0.78, 3), { chaqueta: 0xf2ece0, calzon: 0xf2ece0, medias: 0xd8b890, zapato: 0x6a4a2a, pelo: 0x2a1a10 }));
const EGN = toga(recolor(nuevo(null, 0.78, 5), { chaqueta: 0xf6f2ea, calzon: 0xf6f2ea, medias: 0xd8b890, zapato: 0x6a4a2a, pelo: 0x1a1a1a }), 0x3a3a9a);
const DIENTES = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.05, 0.03), new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 2.2 })); DIENTES.position.set(0, -0.1, 0.305); EGN.cabeza.add(DIENTES);
const ROM = [0x7a5a3a, 0x4a3a2a].map((c, i) => toga(recolor(nuevo(null, 0.76, 11 + i), { chaqueta: 0xe8e0d0, calzon: 0xe8e0d0, medias: 0xd8b890, zapato: 0x6a4a2a, pelo: c }), 0x6a6a6a));
const ROLLO = new THREE.Group(); { const r = cil(ROLLO, 0.035, 0.035, 0.32, mat(0xe8d8b0, 0.9), 0, 0, 0, 12); r.rotation.z = Math.PI / 2; } S.add(ROLLO);
const ATAUD = caja(FORO, 1.9, 0.5, 0.7, mat(0x4a2a18, 0.6), 0, 0.25, 0.6); const ESTRADO = new THREE.Group(); FORO.add(ESTRADO);
{ caja(ESTRADO, 2.4, 0.6, 1.2, mat(0xeee6d6, 0.55), 0, 0.3, 0); const s = caja(ESTRADO, 0.8, 1.0, 0.6, mat(0x8a2a22, 0.7), 0, 1.1, 0); } ESTRADO.position.set(0, 0, -4.2);
// destellos ✦ (sprites)
const brilloTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.translate(64, 64);
  for (let i = 0; i < 4; i++) { x.rotate(Math.PI / 2); x.beginPath(); x.moveTo(0, 0); x.lineTo(8, 0); x.lineTo(0, 60); x.lineTo(-8, 0); x.fill(); } return new THREE.CanvasTexture(c); })();
const BRI = [0, 1, 2].map(() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilloTex, transparent: true, depthWrite: false, color: 0xfff6d0 })); s.visible = false; S.add(s); return s; });
function brilla(P, t, k = 1) { P.cabeza.updateMatrixWorld(); const c = P.cabeza.localToWorld(V3(0, -0.1, 0.34)); BRI.forEach((s, i) => { const f = (t * 1.6 + i / 3) % 1; s.visible = true; s.position.copy(c).add(V3((i - 1) * 0.12, Math.sin(i * 2) * 0.06, 0.02)); s.scale.setScalar(0.18 * Math.sin(f * Math.PI) * k); s.material.rotation = t * 2 + i; }); }
// molécula NH3 flotando sobre el vaso
const NH3 = new THREE.Group(); { const n = new THREE.Mesh(new THREE.SphereGeometry(0.09, 20, 14), mat(0x3a5ad8, 0.3)); NH3.add(n);
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2; const h = new THREE.Mesh(new THREE.SphereGeometry(0.055, 16, 12), mat(0xf4f4f4, 0.3)); h.position.set(Math.cos(a) * 0.16, -0.08, Math.sin(a) * 0.16); NH3.add(h);
    const e = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.17, 8), mat(0xc8c8c8, 0.4)); e.position.set(Math.cos(a) * 0.08, -0.04, Math.sin(a) * 0.08); e.lookAt(NH3.position); e.rotateX(Math.PI / 2); NH3.add(e); } }
NH3.position.set(-100, 1.85, 0); PED.add(NH3); NH3.position.set(0, 1.85, 0);
alReiniciar(() => { DIENTES.visible = false; BRI.forEach(s => s.visible = false); ROLLO.visible = false; ATAUD.visible = false; ESTRADO.visible = false; NH3.visible = false; PED.userData.foco.intensity = 0; VASO.position.set(0, 1.18, 0); VASO.rotation.set(0, 0, 0); if (VASO.parent !== PED) PED.add(VASO);
  PLANTAS.forEach(p => p.children.forEach(h => h.rotation.copy(h.userData.r0))); });

// ---- voz y tiempos
const V = await voz('b03_n08', { off: 2.6, huecos: [['pis', 1, 1.6], ['aqui', 1, 0.5], ['aliento', 1, 1.4]] });
const T = V.T, Tf = V.Tf;
const enMano = (P, obj, d = V3(0, -0.05, 0.08)) => { P.root.updateMatrixWorld(true); obj.position.copy(P.bD.mano.localToWorld(d)); };

plano(0, 2.6, tarjeta('8', 'ORINA PARA\nLOS DIENTES'));
// foro soleado, grúa que sube; Catulo con su rollo y cara de mala leche
plano(2.6, T('burlandose'), { set: 'foro', pone: (t, u) => { CAT.root.visible = true; CAT.root.position.set(-0.6, 0, -1.0); CAT.root.rotation.y = 0.3;
  CAT.aplica({ brazoD: [0.6, 1.5], frenteD: 1.0, brazoI: [0.3, 0.6], expr: 'enfado', mirar: 0.3 }, t, 0); ROLLO.visible = true; enMano(CAT, ROLLO); },
  cam: u => ({ p: V3(lerp(1.4, 0.8, u), lerp(1.2, 2.6, ease(u)), lerp(4.2, 5.4, ease(u))), t: V3(-0.4, lerp(1.2, 2.2, ease(u)), -2.0), fov: 44 }) });
// Egnatius: sonrisa que deslumbra
plano(T('burlandose'), T('siempre'), { set: 'foro', pone: (t, u, tb) => { EGN.root.visible = true; EGN.root.position.set(0.8, 0, -1.2); EGN.root.rotation.y = -0.2;
  EGN.aplica({ ...POSES.feliz, brazoD: [0.6, 1.2], frenteD: 0.6, expr: 'feliz', golpes: [T('egnatius', 1) + 0.2] }, t); DIENTES.visible = true; brilla(EGN, t); },
  cam: u => ({ p: V3(0.7, 1.45, lerp(1.0, 0.75, eo(u))), t: V3(0.8, 1.32, -1.2), fov: 32 }), rot: ['EGNATIUS', T('egnatius', 1), T('siempre')] });
// «siempre está sonriendo»: en un funeral y en un juicio (2 planos)
const tMid = (T('siempre') + T('y', 1)) / 2;
plano(T('siempre'), tMid, { set: 'foro', pone: (t, u) => { ATAUD.visible = true; ROM.forEach((R, i) => { R.root.visible = true; R.root.position.set(-0.9 + i * 1.8, 0, 0.2); R.root.rotation.y = i ? -0.6 : 0.6; R.aplica({ ...POSES.cansado, expr: 'triste' }, t); });
  EGN.root.visible = true; EGN.root.position.set(0, 0, -0.3); EGN.aplica({ ...POSES.saluda, expr: 'feliz' }, t); DIENTES.visible = true; brilla(EGN, t); },
  cam: u => ({ p: V3(0.2, 1.5, lerp(3.4, 3.1, u)), t: V3(0, 1.0, 0), fov: 42 }), rot: ['SIEMPRE', T('siempre'), tMid] });
plano(tMid, T('y', 1), { set: 'foro', pone: (t, u) => { ESTRADO.visible = true; ROM[0].root.visible = true; ROM[0].root.position.set(0, 0.6, -4.2); ROM[0].aplica({ ...POSES.enfado }, t);
  EGN.root.visible = true; EGN.root.position.set(0.6, 0, -2.4); EGN.root.rotation.y = 0.3; EGN.aplica({ ...POSES.feliz, brazosArriba: 1, expr: 'feliz' }, t); DIENTES.visible = true; brilla(EGN, t); },
  cam: u => ({ p: V3(1.6, 1.4, lerp(0.6, 0.2, u)), t: V3(0.3, 1.2, -3.2), fov: 40 }) });
// «¿Y su secreto?» Catulo susurra a cámara tapándose la boca
plano(T('y', 1), T('con', 1), { set: 'foro', pone: (t, u) => { CAT.root.visible = true; CAT.root.position.set(-0.6, 0, -1.0); CAT.root.rotation.y = 0.15;
  CAT.aplica({ brazoD: [0.9, 2.2], frenteD: 1.3, brazoI: [0.2, 0.4], inclina: 0.15, expr: 'duda', mirar: 0 }, t, 0.5); },
  cam: u => ({ p: V3(-0.45, 1.55, lerp(0.6, 0.35, eo(u))), t: V3(-0.58, 1.48, -1.0), fov: 30 }), rot: ['PSST…', T('secreto'), T('con', 1)] });
// «…con su propio pis»: el vaso dorado, foco que se enciende
plano(T('con', 1), Tf('pis') + 0.5, { set: 'ped', pone: (t, u, tb) => { PED.userData.foco.intensity = tb > T('pis') - 0.1 ? 14 : 1; VASO.rotation.y = t * 0.4; },
  cam: u => ({ p: V3(-100 + 0.1, 1.55, lerp(1.4, 1.15, eo(u))), t: V3(-100, 1.33, 0), fov: 34 }), rot: ['PIS', T('pis'), Tf('pis') + 0.5, 'am'], fija: true });
// ⟂ Jager se acerca el vaso a la boca y frena en seco: ¿EN SERIO?
plano(Tf('pis') + 0.5, T('y', 2), { set: 'foro', congela: [Tf('pis') + 1.05, Tf('pis') + 1.6], pone: (t, u) => { J.root.visible = true; J.root.position.set(0.2, 0, -0.8); J.root.rotation.y = 0;
  const k = eo(cl(u / 0.4)); J.aplica({ brazoD: [lerp(0.4, 0.9, k), lerp(0.6, 2.3, k)], frenteD: lerp(0.4, 1.3, k), brazoI: [0.2, 0.3], expr: k > 0.9 ? 'asco' : 'normal', mirar: k > 0.9 ? 0 : 0.3, cabezaX: k > 0.9 ? -0.15 : 0 }, t);
  enMano(J, VASO, V3(0, -0.02, 0.1)); S.add(VASO); VASO.scale.setScalar(0.8); },
  cam: u => ({ p: V3(0.25, 1.5, lerp(1.1, 0.75, eo(u))), t: V3(0.2, 1.36, -0.8), fov: 30 }), rot: ['¿EN SERIO?', Tf('pis') + 1.05, T('y', 2), 'am'] });
alReiniciar(() => VASO.scale.setScalar(1));
// mapa de Hispania: flecha que cae en la Meseta
plano(T('y', 2), T('vamos'), { set: 'mapa', pone: (t, u, tb) => { hispania(cl((tb - T('celtibero')) / 0.35), 0); },
  cam: u => ({ p: V3(-200 + lerp(-0.2, 0.1, u), 0, lerp(3.2, 2.9, eo(u))), t: V3(-200, 0, 0), fov: 46 }), rot: ['CELTÍBERO', T('celtibero'), T('vamos')] });
// «Vamos, que era de aquí»: Jager señala el mapa y mira a cámara
plano(T('vamos'), T('tampoco'), { set: 'mapa', pone: (t, u) => { hispania(1, 0); J.root.visible = true; J.root.position.set(-200 + 1.5, -1.25, 0.9); J.root.rotation.y = -0.5;
  J.aplica({ ...POSES.senala, brazoD: [1.3, 0.1], expr: 'feliz', mirar: 0, cabezaY: 0.4 }, t, 0.6); },
  cam: u => ({ p: V3(-200 + 0.9, 0.1, 3.4), t: V3(-200 + 0.6, -0.2, 0), fov: lerp(44, 41, u), }), rot: ['TU PUEBLO, MÁS O MENOS', T('vamos') + 0.3, T('tampoco')] });
// «Tampoco te creas a un poeta cabreado»: Catulo rojo de ira, humo por las orejas
plano(T('tampoco'), T('no', 1), { set: 'foro', pone: (t, u) => { CAT.root.visible = true; CAT.root.position.set(-0.6, 0, -1.0); CAT.root.rotation.y = 0.2;
  CAT.aplica({ ...POSES.enfado, expr: 'enfado', golpes: [T('cabreado')] }, t, 1); CAT.cabeza.updateMatrixWorld();
  for (const s of [-1, 1]) humo(CAT.cabeza.localToWorld(V3(s * 0.32, 0, 0)), V3(s * 0.3, 0.6, 0), t, 8, 0.8, 0.1, 0.6, s + 2, 0xf0f0f0); },
  cam: u => ({ p: V3(-0.3, 1.5, lerp(1.6, 1.2, eo(u))), t: V3(-0.6, 1.35, -1.0), fov: 34 }), rot: ['POETA CABREADO', T('cabreado'), T('no', 1)] });
// «…no sabemos lo extendido que estaba»: interrogación gigante sobre Hispania
plano(T('no', 1), T('pero'), { set: 'mapa', pone: (t, u) => { hispania(0, eo(cl(u * 3)), Math.sin(t * 6)); },
  cam: u => ({ p: V3(-200, 0, lerp(3.0, 2.8, u)), t: V3(-200, 0, 0), fov: 46 }), rot: ['¿CUÁNTOS?', T('sabemos'), T('pero')] });
// química: NH3 que gira sobre el vaso, burbujas
plano(T('pero'), T('lo', 3), { set: 'ped', pone: (t, u) => { PED.userData.foco.intensity = 10; NH3.visible = true; NH3.rotation.set(t * 0.8, t * 1.3, 0); VASO.rotation.y = t * 0.4;
  humo(V3(-100, 1.5, 0), V3(0, 0.3, 0), t, 10, 1.0, 0.03, 0.6, 7, 0xfff4c0); },
  cam: u => ({ p: V3(-100 + lerp(-0.3, 0.3, u), 1.7, 1.5), t: V3(-100, 1.55, 0), fov: 36 }), rot: ['NH₃ = LIMPIA', T('amoniaco', 1), T('lo', 3), 'am'] });
// ⟂ remate: Egnatius dice «hola» a Jager y se marchitan las plantas
plano(T('lo', 3), V.fin + 0.8, { set: 'foro', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(2.3, 0, -1.7); J.root.rotation.y = -1.3;
  EGN.root.visible = true; EGN.root.position.set(1.2, 0, -1.7); EGN.root.rotation.y = 1.3; DIENTES.visible = true;
  const kh = cl((tb - Tf('aliento') + 0.1) / 0.3); EGN.aplica(tr(kh, 0, 1, { ...POSES.feliz }, { ...POSES.saluda, inclina: 0.15, expr: 'feliz' }), t, kh > 0 ? 1 : 0);
  if (kh > 0) humo(EGN.cabeza.localToWorld(V3(0, -0.1, 0.35)), V3(0.8, 0, 0.1), tb, 10, 0.9, 0.12, 0.35, 5, 0x8ac04a);
  const km = cl((tb - Tf('aliento') - 0.2) / 0.6); J.aplica(km > 0 ? { ...POSES.asco, expr: 'asco', golpes: [Tf('aliento') + 0.25] } : { ...POSES.normal, expr: 'normal' }, t);
  PLANTAS.forEach((p, j) => p.children.forEach((h, k) => { h.rotation.x = h.userData.r0.x + eo(cl(km * 1.3 - j * 0.15)) * 1.3; })); },
  cam: u => ({ p: V3(1.75, 1.4, lerp(1.7, 1.4, eo(u))), t: V3(1.8, 1.05, -1.9), fov: 42 }), rot: ['PUAJ', Tf('aliento') + 0.4, V.fin + 0.8] });

await arranca({ V, clave: ['catulo', 'egnatius', 'dientes', 'pis', 'celtibero', 'aqui', 'cabreado', 'amoniaco', 'limpia', 'aliento'],
  placas: [[2.8, T('burlandose') - 0.1, 'ROMA · S. I a. C.']] });
