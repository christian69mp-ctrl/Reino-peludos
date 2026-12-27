// Bloque 11 · CIERRE: hoy, el futuro que se ríe de nosotros, la pregunta (3 o 1) y el loop que empalma con el gancho (boquilla del fuelle).
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, hash, tr, FONT,
  J, nuevo, recolor, set, plano, voz, arranca, $, humo, alReiniciar } from './comun.js';
import { MED_HDRIS, MED_MODELOS, montaMed } from './set_med.js';

await carga({ hdris: MED_HDRIS, modelos: [...MED_MODELOS] });
const M = montaMed(); const { G, DOC, F1, bombea, boquilla, animaTam } = M;

// ===== HOSPITAL DE HOY (x = 200): blanco, cama, monitor con latido
const HOS = new THREE.Group(); HOS.position.set(200, 0, 0);
{ const g = HOS; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), mat(0xdfe6ea, 0.35)); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  for (const [x, z, ry] of [[0, -3, 0], [-4, 0, Math.PI / 2], [4, 0, -Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(10, 4), mat(0xe6f0f2, 0.7)); p.position.set(x, 2, z); p.rotation.y = ry; g.add(p); }
  caja(g, 1.0, 0.5, 2.0, mat(0xc8ccd2, 0.4, 0.5), -1.6, 0.4, -1.6); caja(g, 0.95, 0.15, 1.9, mat(0xffffff, 0.9), -1.6, 0.72, -1.6); caja(g, 0.95, 0.1, 1.0, mat(0x6aa8d8, 0.9), -1.6, 0.8, -1.3);
  const ven = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.2), new THREE.MeshBasicMaterial({ color: 0xcfe8ff })); ven.position.set(1.4, 1.9, -2.98); g.add(ven);
  g.add(new THREE.HemisphereLight(0xffffff, 0xb0c0c8, 1.0)); const d = new THREE.DirectionalLight(0xfff4e8, 1.2); d.position.set(2, 5, 4); g.add(d); }
const MON = lienzo(0.7, 0.45, 700); MON.m.material.transparent = false; MON.m.position.set(-0.55, 1.55, -2.4); MON.m.rotation.y = 0.3; HOS.add(MON.m); caja(HOS, 0.76, 0.5, 0.06, mat(0x2a2a2e, 0.4), -0.55, 1.55, -2.44, 0.3);
function monDib(tb) { const x = MON.x, w = 700, h = 450; x.fillStyle = '#06140c'; x.fillRect(0, 0, w, h); x.strokeStyle = '#3aff7a'; x.lineWidth = 6; x.beginPath();
  for (let i = 0; i <= 140; i++) { const px = i * 5, f = ((i / 140) * 2 + tb * 0.9) % 1; const y = f > 0.45 && f < 0.5 ? 225 - 150 * Math.sin((f - 0.45) / 0.05 * Math.PI) : 225 + (f > 0.5 && f < 0.53 ? 50 : 0); i ? x.lineTo(px, y) : x.moveTo(px, y); } x.stroke();
  x.fillStyle = '#3aff7a'; x.font = `900 60px ${FONT}`; x.textAlign = 'right'; x.fillText('72 ♥', w - 20, 70); MON.t.needsUpdate = true; }
set('hospital', HOS, { env: 'fireplace', envI: 0.6, fondo: 0xe6f0f2, exp: 0.95, bloom: 0.12 });
const TIRITA = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.04, 0.02), mat(0xe8b890, 0.7)); TIRITA.position.set(-0.13, -0.05, 0.285); TIRITA.rotation.set(0, -0.35, 0.5); J.cabeza.add(TIRITA);

// ===== FUTURO · 2226 (x = 300): sala oscura con neón y holograma de este vídeo
const FUT = new THREE.Group(); FUT.position.set(300, 0, 0);
{ const g = FUT; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), mat(0x0a0c14, 0.2, 0.6)); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  for (let i = 0; i < 7; i++) { const n = new THREE.Mesh(new THREE.BoxGeometry(0.04, 3.2, 0.04), new THREE.MeshBasicMaterial({ color: i % 2 ? 0xff2ad8 : 0x2ae0ff })); n.position.set(-3 + i, 1.6, -3); g.add(n); }
  g.add(new THREE.HemisphereLight(0xdde4ff, 0x1a0a2a, 0.8)); const l = new THREE.PointLight(0x2ae0ff, 2.5, 6, 1.4); l.position.set(-0.5, 2.4, 1.5); g.add(l); const w = new THREE.DirectionalLight(0xffe8d8, 0.9); w.position.set(-2, 3, 4); g.add(w); }
const HOLO = lienzo(1.6, 0.9, 1200); HOLO.m.material.transparent = true; HOLO.m.material.opacity = 0.85; HOLO.m.material.emissive = new THREE.Color(0x2ae0ff); HOLO.m.material.emissiveIntensity = 0.35; HOLO.m.position.set(0.2, 1.55, -0.6); FUT.add(HOLO.m);
{ const x = HOLO.x, w = 1200, h = 675; x.fillStyle = 'rgba(10,40,70,0.85)'; x.fillRect(0, 0, w, h); x.strokeStyle = '#2ae0ff'; x.lineWidth = 10; x.strokeRect(10, 10, w - 20, h - 20);
  x.fillStyle = '#ffffff'; x.textAlign = 'center'; x.font = `900 64px ${FONT}`; x.fillText('Los 10 tratamientos', w / 2, 140); x.fillText('más ASQUEROSOS', w / 2, 220); x.font = `800 44px ${FONT}`; x.fillStyle = '#2ae0ff'; x.fillText('…de 2026', w / 2, 300);
  x.fillStyle = '#ffffff'; x.font = `900 120px ${FONT}`; x.fillText('💉 💊 🩹', w / 2, 480); x.font = `700 36px ${FONT}`; x.fillText('▶ 0:00 / 9:30', w / 2, 610); HOLO.t.needsUpdate = true; }
set('futuro', FUT, { fondo: 0x05060c, exp: 1.0, bloom: 0.5 });
const VISOR = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.09, 0.08), new THREE.MeshStandardMaterial({ color: 0x2ae0ff, emissive: 0x2ae0ff, emissiveIntensity: 0.8, transparent: true, opacity: 0.8 })); VISOR.position.set(0, 0.05, 0.27); J.cabeza.add(VISOR);

// ===== DUELO 3 contra 1 (x = 400): dos pedestales con foco; el fuelle frente a la cuchara de momia
const DUE = new THREE.Group(); DUE.position.set(400, 0, 0);
{ const g = DUE; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 10), mat(0x14141a, 0.4)); suelo.rotation.x = -Math.PI / 2; g.add(suelo);
  for (const s of [-1, 1]) { cil(g, 0.4, 0.45, 1.0, mat(s < 0 ? 0x3a2a6a : 0x6a2a2a, 0.5), s * 1.1, 0.5, 0, 24); const f = new THREE.SpotLight(0xffffff, 18, 6, 0.35, 0.5, 1); f.position.set(s * 1.1, 4, 1.5); f.target.position.set(s * 1.1, 1, 0); g.add(f, f.target); }
  const div = new THREE.Mesh(new THREE.PlaneGeometry(0.05, 6), new THREE.MeshBasicMaterial({ color: 0xffd21a })); div.position.set(0, 2, -0.8); g.add(div); g.add(new THREE.HemisphereLight(0xffffff, 0x1a1a2a, 0.5)); }
const F3 = M.fuelle(); F3.scale.setScalar(1.6); F3.position.set(-1.1, 1.2, 0); F3.rotation.set(0.15, 1.35, 0); DUE.add(F3);
const CU1 = new THREE.Group(); { cil(CU1, 0.012, 0.012, 0.4, mat(0xd8dce2, 0.2, 1), 0, 0.2, 0, 8); const c = new THREE.Mesh(new THREE.SphereGeometry(0.06, 14, 10), mat(0xd8dce2, 0.2, 1)); c.scale.set(1, 0.4, 1.4); c.position.y = 0.42; CU1.add(c);
  const polvo = new THREE.Mesh(new THREE.SphereGeometry(0.05, 12, 8), mat(0x8a6a3a, 0.95)); polvo.scale.set(1, 0.4, 1.3); polvo.position.y = 0.45; CU1.add(polvo); } CU1.position.set(1.1, 1.05, 0); CU1.rotation.z = 0.5; DUE.add(CU1);
set('duelo', DUE, { env: 'fireplace', envI: 0.3, fondo: 0x0a0a10, exp: 1.0, bloom: 0.3 });

alReiniciar(() => { TIRITA.visible = false; VISOR.visible = false; });

const V = await voz('b11_cierre', { off: 0.5, huecos: [['igual', 1, 0.5]] });
const T = V.T, Tf = V.Tf; const FIN = V.fin + 0.3, DUR = FIN + 3.4;

// hoy: Jager, sano y con tirita, junto al monitor
plano(0, T('pero'), { set: 'hospital', pone: (t, u, tb) => { monDib(tb); TIRITA.visible = true; J.root.visible = true; J.root.position.set(200 + 0.2, 0, -1.0); J.root.rotation.y = -0.2;
  J.aplica({ ...POSES.feliz, brazoD: [1.4, 0.6], frenteD: 1.6, expr: 'feliz', mirar: 0, golpes: [T('mejorado')] }, t); },
  cam: u => ({ p: V3(200 + lerp(0.5, 0.3, u), 1.5, lerp(2.0, 1.6, u)), t: V3(200 + 0.0, 1.3, -1.0), fov: 40 }), rot: ['HOY', 0.3, T('pero')] });
// 2226: un Jager del futuro ve este mismo vídeo en holograma y se ríe
plano(T('pero'), T('alguien'), { set: 'hospital', pone: (t, u, tb) => { monDib(tb); TIRITA.visible = true; J.root.visible = true; J.root.position.set(200 + 0.2, 0, -1.0); J.root.rotation.y = -0.1;
  J.aplica({ ...POSES.piensa, brazoD: [1.3, 2.3], frenteD: 2.2, expr: 'normal', mirar: 0, cabezaZ: 0.12, golpes: [T('pero')] }, t); },
  cam: u => ({ p: V3(200 + 0.1, 1.55, lerp(1.2, 1.0, u)), t: V3(200 + 0.15, 1.45, -1.0), fov: 34 }), rot: ['DENTRO DE 200 AÑOS…', T('dentro'), T('alguien'), 'am'] });
plano(T('alguien'), T('ahora'), { set: 'futuro', pone: (t, u, tb) => { VISOR.visible = true; J.root.visible = true; J.root.position.set(300 + 1.1, 0, 0.1); J.root.rotation.y = -0.95;
  const rie = tb > T('reira') - 0.2; J.aplica(rie ? { ...POSES.feliz, expr: 'feliz', inclina: Math.sin(tb * 18) * 0.12 + 0.1, cabezaX: Math.sin(tb * 18) * 0.1, golpes: [T('reira')] } : { ...POSES.piensa, expr: 'normal', mirar: -0.3 }, t);
  HOLO.m.material.opacity = 0.75 + Math.sin(tb * 23) * 0.08; HOLO.m.position.y = 1.55 + Math.sin(tb * 2) * 0.02; },
  cam: u => ({ p: V3(300 + lerp(-0.5, -0.3, u), 1.6, lerp(2.9, 2.5, u)), t: V3(300 + 0.5, 1.45, -0.3), fov: 44 }), rot: ['AÑO 2226', T('alguien'), T('ahora'), 'am'] });
// duelo: ¿el 3 o el 1?
const duelo = (t, u, tb, ancho = true) => { bombea(F3, tb, 5); F3.updateMatrixWorld(); humo(boquilla(F3), V3(0.3, 0.3, 0.3), tb, 12, 1.4, 0.15, 0.4);
  CU1.rotation.z = 0.5 + Math.sin(tb * 2) * 0.08; F3.position.y = 1.2 + Math.sin(tb * 2.2) * 0.03;
  const v3 = 0.3 + 0.25 * eo(cl((tb - T('tres')) / 0.5)), v1 = 0.3 + 0.27 * eo(cl((tb - T('uno')) / 0.5)), on = tb > T('cual');
  const k3 = spring(cl((tb - T('tres')) * 3)), k1 = spring(cl((tb - T('uno')) * 3));
  $('svg').innerHTML = (ancho ? `<text x="660" y="380" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="${200 + 50 * k3 * (1 - cl(tb - T('tres') - 0.4))}" fill="#ffd21a" stroke="#0b0b0d" stroke-width="16" paint-order="stroke">3</text>` +
    `<text x="1260" y="380" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="${200 + 50 * k1 * (1 - cl(tb - T('uno') - 0.4))}" fill="#ffd21a" stroke="#0b0b0d" stroke-width="16" paint-order="stroke">1</text>` : '') +
    (on ? `<rect x="460" y="720" width="${400 * v3 / 0.6}" height="44" rx="22" fill="#6a5aff" stroke="#0b0b0d" stroke-width="6"/><rect x="1060" y="720" width="${400 * v1 / 0.6}" height="44" rx="22" fill="#ff5a5a" stroke="#0b0b0d" stroke-width="6"/>` +
      `<text x="960" y="830" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="64" fill="#ffffff" stroke="#0b0b0d" stroke-width="10" paint-order="stroke">COMENTA: ¿3 O 1?</text>` : ''); };
plano(T('ahora'), T('si'), { set: 'duelo', pone: (t, u, tb) => duelo(t, u, tb, false), cam: u => ({ p: V3(400 + lerp(-1.6, -1.2, u), 1.5, lerp(2.4, 2.2, u)), t: V3(400 - 1.1, 1.25, 0), fov: 38 }), rot: ['3 · EL HUMO', T('ahora') + 0.1, T('comentarios')] });
plano(T('si'), FIN, { set: 'duelo', pone: duelo, cam: u => ({ p: V3(400, 1.6, lerp(4.4, 4.0, u)), t: V3(400, 1.2, 0), fov: 42 }), rot: ['¿CUÁL TE HARÍAS?', T('cual'), FIN] });
// loop: Jager pasea junto al Támesis; el médico de peluca le sale al paso con el fuelle; Jager huye
plano(FIN, DUR - 0.9, { set: 'tam', pone: (t, u, tb) => { animaTam(tb); const f = tb - FIN, sale = f > 0.9, huye = f > 1.5;
  J.root.visible = true; J.root.position.set(lerp(-1.5, 0.2, cl(f / 1.5)) + (huye ? (f - 1.5) * 3.2 : 0), 0, 3.6); J.root.rotation.y = huye ? Math.PI / 2 : Math.PI / 2;
  J.aplica(huye ? mezclaPose(andar(t * 2.4), { ...POSES.miedo, inclina: 0.3, expr: 'miedo' }, 0.35) : sale ? { ...POSES.miedo, expr: 'sorpresa', mirar: 0.6, golpes: [FIN + 0.95] } : mezclaPose(andar(t), { expr: 'feliz' }, 0.2), t);
  DOC.root.visible = sale; DOC.root.position.set(1.4, 0, 3.0); DOC.root.rotation.y = -1.2; DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz', inclina: 0.1 }, t);
  F1.visible = sale; if (sale) { F1.position.copy(DOC.root.position).add(V3(-0.45, 1.0, 0.25)); F1.rotation.set(0, -1.2, 0); bombea(F1, t, 7); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.4, 0.1, 0.2), tb, 14, 1.2, 0.18, 0.45); }
  if (sale && f < 2.4) $('svg').innerHTML = `<g transform="translate(1250 260) scale(${spring(cl((f - 0.9) * 3))})"><rect x="-300" y="-90" width="600" height="150" rx="40" fill="#ffffff" stroke="#0b0b0d" stroke-width="8"/><path d="M-40,58 L0,130 L40,58" fill="#ffffff" stroke="#0b0b0d" stroke-width="8"/><text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="52" fill="#0b0b0d">¿Se ha caído usted?</text></g>`; },
  cam: u => ({ p: V3(0.3, 1.5, 7.6), t: V3(0.2, 1.1, 3.3), fov: 40 }), rot: ['SÍGUEME', FIN + 1.6, DUR - 0.9, 'am'], sinSub: true });
// empalme con el gancho: la boquilla del fuelle humeante entra hacia la cámara (mismo plano que el 0:00)
plano(DUR - 0.9, DUR, { set: 'tam', pone: (t, u, tb) => { animaTam(tb); DOC.root.visible = true; DOC.root.position.set(0.5, 0, 1.75); DOC.root.rotation.y = 0;
  F1.visible = true; F1.position.set(0.5, 1.0, lerp(2.0, 2.1, eo(u))); F1.rotation.set(-0.05, 0, 0); bombea(F1, t, 7);
  DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, inclina: 0.1, expr: 'feliz' }, t); F1.updateMatrixWorld(); humo(boquilla(F1), V3(0.05, 0.12, 0.4), t, 22, 1.6, 0.22, 0.55); },
  cam: u => ({ p: V3(1.75, 1.08, 2.95), t: V3(0.5, 1.02, 2.55), fov: 30 }), sinSub: true });

await arranca({ V, clave: ['mejorado', 'doscientos', 'reira', 'comentarios', 'obligaran', 'harias', 'tres', 'uno'], duracion: DUR });
