// Bloque 02 · N.º 9 · LAS SANGUIJUELAS (París, 1833). Planos anclados a la voz b02_n09.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, caja, cil, mat, lienzo, pergamino, V3, lerp, eo, ease, cl, spring, hash, tr, FONT,
  J, nuevo, recolor, peluca, set, plano, tarjeta, voz, arranca, $, flecha, circulo, proyecta, humo, alReiniciar, reparto } from './comun.js';
import { N09_HDRIS, N09_MODELOS, montaN09 } from './set_n09.js';

await carga({ hdris: [...N09_HDRIS], modelos: [...N09_MODELOS] });
const N = await montaN09(); const { G, OFF, PROPS, CAMAS, DOC, BROU, MEGA, PAC, SANG, pegaSang } = N;
const SALA = { env: 'misty_pines', envI: 0.7, fondo: 0xd8dce4, niebla: [0xd8dce4, 12, 32], exp: 1.0, bloom: 0.25 };
set('sala', G.sala, SALA);
set('estanque', G.estanque, { env: 'misty_pines', envI: 0.8, bg: 'misty_pines', exp: 1.0, bloom: 0.15 });
const dia = () => { N.DIA.intensity = 1.6; };

// ---- MAPA de Europa en pergamino (x = -100): España y Hungría → Francia, con barcos y carros
const MAPA = new THREE.Group(); MAPA.position.set(-100, 0, 0);
const MP = lienzo(4.0, 2.6, 1600); MAPA.add(MP.m); MP.m.material.transparent = false;
{ const l = new THREE.PointLight(0xffd8a0, 26, 12, 1.4); l.position.set(-1.2, 1.2, 3); MAPA.add(l); MAPA.add(new THREE.AmbientLight(0xffffff, 0.7)); }
set('mapa', MAPA, { fondo: 0x1a120a, exp: 1.0, bloom: 0.15 });
const costa = (x, pts) => { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill(); x.stroke(); };
function mapaDib(k) { const kk = k.toFixed(2); if (MP.k === kk) return; MP.k = kk; const x = MP.x, w = 1600, h = 1040; pergamino(x, w, h);
  x.fillStyle = 'rgba(120,150,160,0.35)'; x.fillRect(0, 0, w, h);   // mar
  x.fillStyle = '#e8d3a0'; x.strokeStyle = '#5a3a1a'; x.lineWidth = 6;
  costa(x, [[180, 640], [420, 600], [560, 640], [600, 760], [540, 900], [360, 940], [200, 880], [150, 760]]);                       // península ibérica
  costa(x, [[420, 600], [520, 420], [640, 300], [800, 280], [880, 380], [860, 520], [760, 600], [600, 640]]);                        // Francia
  costa(x, [[800, 280], [1000, 200], [1300, 220], [1460, 360], [1400, 520], [1180, 560], [980, 560], [880, 520], [880, 380]]);       // centro de Europa
  costa(x, [[900, 560], [980, 560], [1040, 700], [1120, 860], [1080, 880], [980, 720]]);                                             // Italia
  x.fillStyle = '#3a2410'; x.font = `900 48px ${FONT}`; x.textAlign = 'center';
  x.fillText('ESPAÑA', 380, 790); x.fillText('FRANCIA', 680, 470); x.fillText('HUNGRÍA', 1260, 420);
  x.fillStyle = '#9a1a10'; x.beginPath(); x.arc(690, 370, 16, 0, 7); x.fill(); x.font = `800 34px ${FONT}`; x.fillText('París', 690, 345);
  const ruta = (pts, f, col) => { x.save(); x.strokeStyle = col; x.lineWidth = 12; x.setLineDash([26, 18]); x.beginPath(); const n = Math.max(2, Math.ceil(pts.length * f));
    pts.slice(0, n).forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.stroke(); x.restore(); return pts[n - 1]; };
  const r1 = [[380, 760], [420, 680], [520, 600], [620, 470], [690, 380]], r2 = [[1260, 440], [1100, 440], [960, 420], [820, 400], [700, 375]];
  const p1 = ruta(r1, cl(k * 1.4), '#9a1a10'), p2 = ruta(r2, cl(k * 1.4 - 0.15), '#9a1a10');
  // tarros en camino
  for (const [p, s] of [[p1, 1], [p2, 1]]) { x.fillStyle = '#d8ecec'; x.strokeStyle = '#3a2410'; x.lineWidth = 5; x.beginPath(); x.roundRect(p[0] - 24, p[1] - 36, 48, 60, 8); x.fill(); x.stroke(); x.fillStyle = '#3a2a10'; x.fillRect(p[0] - 14, p[1] - 6, 28, 22); }
  MP.t.needsUpdate = true; }

// ---- QUIRÓFANO MODERNO (x = -200): blanco, lámpara, mesa con paño verde, mano reimplantada con una sanguijuela
const QX = new THREE.Group(); QX.position.set(-200, 0, 0);
{ const bl = mat(0xf2f4f6, 0.6), suelo = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), mat(0xdfe6ea, 0.35)); suelo.rotation.x = -Math.PI / 2; QX.add(suelo);
  for (const [w, x, z, ry] of [[12, 0, -5, 0], [12, -6, 0, Math.PI / 2], [12, 6, 0, -Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, 4), mat(0xe8f0f2, 0.7)); p.position.set(x, 2, z); p.rotation.y = ry; QX.add(p); }
  caja(QX, 6, 0.04, 0.02, mat(0x5ab0c0, 0.5), 0, 1.0, -4.98);
  const mesa = caja(QX, 0.9, 0.08, 2.0, mat(0x9aa4ac, 0.3, 0.8), 0, 0.95, 0); caja(QX, 0.92, 0.04, 2.02, mat(0x2a8a6a, 0.9), 0, 1.0, 0); cil(QX, 0.08, 0.12, 0.9, mat(0x9aa4ac, 0.3, 0.8), 0, 0.45, 0, 12);
  const lamp = new THREE.Group(); lamp.position.set(0, 2.6, 0); QX.add(lamp); const d = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.55, 0.12, 32), bl); lamp.add(d);
  const luz = new THREE.Mesh(new THREE.CircleGeometry(0.45, 32), new THREE.MeshBasicMaterial({ color: 0xffffff })); luz.rotation.x = Math.PI / 2; luz.position.y = -0.065; lamp.add(luz);
  cil(QX, 0.03, 0.03, 1.4, bl, 0, 3.3, 0, 8);
  const sp = new THREE.SpotLight(0xffffff, 14, 6, 0.5, 0.4, 1); sp.position.set(0, 2.5, 0); sp.target.position.set(0, 1, 0); sp.castShadow = true; QX.add(sp, sp.target);
  QX.add(new THREE.HemisphereLight(0xffffff, 0xb8c8d0, 0.7));
  // mano (palma + dedos) con una sanguijuela en el índice
  const piel = mat(0xe8b890, 0.6); const mano = new THREE.Group(); mano.position.set(0, 1.06, 0.35); QX.add(mano); QX.userData.mano = mano;
  const palma = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.06, 0.24), piel); mano.add(palma);
  [-0.08, -0.027, 0.027, 0.08].forEach((x, i) => { const f = new THREE.Mesh(new THREE.CapsuleGeometry(0.022, 0.12 + (i === 1 || i === 2 ? 0.03 : 0), 4, 8), piel); f.rotation.x = Math.PI / 2; f.position.set(x, 0, -0.2); mano.add(f); });
  const pul = new THREE.Mesh(new THREE.CapsuleGeometry(0.024, 0.08, 4, 8), piel); pul.rotation.set(Math.PI / 2, 0, -0.9); pul.position.set(0.14, 0, -0.04); mano.add(pul);
  const ven = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.1, 16), mat(0xffffff, 0.9)); ven.rotation.x = Math.PI / 2; ven.position.set(0, 0, 0.16); mano.add(ven);
  const s = new THREE.Mesh(new THREE.CapsuleGeometry(0.018, 0.07, 4, 8), mat(0x4a3a1a, 0.2, 0.1)); s.position.set(-0.027, 0.03, -0.24); s.rotation.set(Math.PI / 2, 0, 0.3); mano.add(s); QX.userData.sang = s;
  // puerta lateral con ventanuco (para el reenganche)
  caja(QX, 1.2, 2.3, 0.08, mat(0xc8d4da, 0.5), 3.5, 1.15, -4.95); caja(QX, 0.5, 0.4, 0.02, mat(0x223040, 0.2), 3.5, 1.7, -4.9); }
set('quiro', QX, { fondo: 0xf0f4f6, exp: 0.8, bloom: 0.12 });
// Jager con bata verde de cirujano (mismo Jager, pelo y cara; solo la ropa) y el médico georgiano del fuelle (reenganche)
const JB = recolor(nuevo(null, 0.74, 2), { chaqueta: 0x2a8a7a, calzon: 0x2a8a7a, medias: 0xf2f2f2, zapato: 0xf4f4f4, pelo: 0x5a3519 });
{ const gorro = new THREE.Mesh(new THREE.SphereGeometry(0.33, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), mat(0x2a8a7a, 0.9)); gorro.position.y = 0.05; JB.cabeza.add(gorro); }
const GEO = peluca(recolor(nuevo(null, 0.78, 6), { chaqueta: 0x6a1a22, calzon: 0xd8c8a4, medias: 0xf0ece0 }));
const FUE = new THREE.Group(); { const m = mat(0x7a5232, 0.7); caja(FUE, 0.16, 0.03, 0.26, m, 0, 0.03, 0); caja(FUE, 0.16, 0.03, 0.26, m, 0, -0.03, 0); cil(FUE, 0.012, 0.02, 0.12, mat(0xd8a850, 0.3, 1), 0, 0, 0.18, 8).rotation.x = Math.PI / 2; } S.add(FUE);
alReiniciar(() => { FUE.visible = false; });

// ---- voz y tiempos
const V = await voz('b02_n09', { off: 2.6, huecos: [['chuparan', 1, 0.4], ['treinta', 2, 0.9], ['europa', 1, 1.2], ['hospital', 1, 0.6]] });
const T = V.T, Tf = V.Tf;

plano(0, 2.6, tarjeta('9', 'LAS\nSANGUIJUELAS'));
// sala de hospital de París: travelling lateral
plano(T('francia', 1), T('que', 1), { set: 'sala', pone: (t, u) => { dia(); PROPS.sang.forEach((s, i) => { s.rotation.z = Math.sin(t * 6 + i) * 0.8; }); },
  cam: u => ({ p: V3(lerp(1.8, 1.4, eo(u)), lerp(1.55, 1.45, u), lerp(4.6, 4.2, eo(u))), t: V3(0.6, 1.2, 3.2), fov: 34 }), rot: ['«ELEGANTE»', T('elegante'), T('que', 1)] });
plano(2.6, T('francia', 1), { set: 'sala', pone: (t, u) => { dia(); PAC.forEach((P, i) => { const c = CAMAS[[5, 10, 12][i]]; c.updateMatrixWorld(); const p = c.localToWorld(V3(0, 0.78, 0.62)); P.root.visible = true; P.root.position.copy(p); P.root.rotation.set(-Math.PI / 2 + 0.12, c.rotation.y, 0, 'YXZ'); P.aplica({ ...POSES.cansado }, t + i); }); },
  cam: u => ({ p: V3(lerp(1.2, -0.6, ease(u)), 1.7, 12.5), t: V3(lerp(0.6, -0.4, ease(u)), 1.2, -6), fov: 46 }) });
// el médico con bigote abre el tarro: la tapa salta
plano(T('que', 1), T('el', 1), { set: 'sala', pone: (t, u, tb) => { dia(); DOC.root.visible = true; DOC.root.position.set(1.35, 0, 3.0); DOC.root.rotation.y = -1.4;
  const k = spring(cl((tb - T('chuparan')) * 2.5)); DOC.aplica(tr(u, 0.3, 0.15, { brazoD: [0.6, 0.9], frenteD: 0.8, brazoI: [0.6, 0.9], frenteI: 0.9, expr: 'normal' }, { brazoD: [1.0, 0.6], frenteD: 0.8, brazoI: [0.9, 0.9], frenteI: 0.9, expr: 'feliz', golpes: [T('chuparan')] }), t);
  PROPS.tapa.position.y = 0.73 + k * 0.3; PROPS.tapa.rotation.z = k * 0.6; PROPS.sang.forEach((s, i) => { s.rotation.z = Math.sin(t * 6 + i) * 0.8; }); },
  cam: u => ({ p: V3(-0.4, 1.6, lerp(5.8, 5.4, u)), t: V3(0.9, 1.15, 3.1), fov: 40 }) });
// cartel de Broussais y Broussais con el megáfono
plano(T('el', 1), T('que', 2), { set: 'sala', pone: (t, u, tb) => { dia(); BROU.root.visible = true; BROU.root.position.set(4.2, 0, 1.0); BROU.root.rotation.y = -Math.PI / 2 - 0.5;
  BROU.aplica({ brazoD: [1.3, 0.2], frenteD: 0.1, brazoI: [0.6, 1.0], expr: 'enfado', golpes: [T('treinta', 1)] }, t, 1); MEGA.visible = true; PROPS.cartelM.rotation.z = Math.sin(tb * 30) * 0.01 * cl(1 - (tb - T('broussais')) * 2); },
  cam: u => ({ p: V3(1.6, 1.8, lerp(1.8, 1.4, u)), t: V3(4.6, 1.9, -0.4), fov: 42 }), rot: ['BROUSSAIS', T('broussais'), T('que', 2)] });
// «¿Qué tenías? Daba igual.» tres pacientes; a todos les cae una
plano(T('que', 2), T('treinta', 2), { set: 'sala', pone: (t, u, tb) => { dia(); PAC.forEach((P, i) => { P.root.visible = true; P.root.position.set(-1.0 + i * 1.0, 0, 7.5); P.aplica(i === 0 ? { ...POSES.cansado } : i === 1 ? { ...POSES.miedo, piernaD: [0.5, 0.1] } : { ...POSES.asco }, t); });
  SANG.forEach(s => s.visible = false); const t0 = T('daba'); PAC.forEach((P, i) => { const s = SANG[i]; const k = cl((tb - t0 - i * 0.3) / 0.25); if (tb < t0 + i * 0.3) return; if (s.parent !== S) S.add(s); s.visible = true; s.scale.setScalar(1.4);
    s.position.set(-1.0 + i * 1.0 + 0.25, lerp(2.6, 1.25, eo(k)) + (k >= 1 ? Math.abs(Math.sin((tb - t0 - i * 0.3) * 18)) * 0.04 * Math.max(0, 1 - (tb - t0 - i * 0.3 - 0.25) * 3) : 0), 7.65); s.rotation.set(1.2, 0, 0.3); }); },
  cam: u => ({ p: V3(0, 1.4, 11.2), t: V3(0, 1.0, 7.5), fov: 36 }), rot: ['DA IGUAL', T('daba'), T('treinta', 2)] });
// «Treinta.» Jager perchero de sanguijuelas, contador hasta 30
plano(T('treinta', 2), T('la', 3), { set: 'sala', pone: (t, u, tb) => { dia(); J.root.visible = true; J.root.position.set(0, 0, 6.5);
  const k = cl((tb - T('treinta', 2)) / 1.3); const n = Math.round(eo(k) * 30); J.aplica({ brazoI: [1.4, 0.2], brazoD: [1.4, 0.2], frenteI: 0.1, frenteD: 0.1, expr: n > 20 ? 'agotado' : 'asco' }, t);
  pegaSang(J, Math.min(22, Math.round(n * 22 / 30))); $('cont').textContent = n === 30 ? '× 30' : String(n); $('cont').style.opacity = 1; },
  cam: u => ({ p: V3(0.4, 1.3, lerp(9.4, 8.6, eo(u))), t: V3(0, 1.0, 6.5), fov: 36 }) });
// mapa: 42 millones en 1833
plano(T('la', 3), T('en', 3), { set: 'mapa', pone: (t, u) => { mapaDib(eo(cl(u / 0.85))); },
  cam: u => ({ p: V3(-100 + lerp(-0.3, 0.2, u), lerp(0.1, 0, u), lerp(3.3, 2.9, eo(u))), t: V3(-100, 0, 0), fov: 46 }), rot: ['42.000.000 · 1833', T('cuarenta'), T('en', 3), 'am'] });
// «En un solo año»: la montaña de tarros crece
plano(T('en', 3), T('casi'), { set: 'sala', pone: (t, u, tb) => { dia(); PROPS.monton.visible = true; const k = eo(cl(u / 0.7)); PROPS.monton.scale.set(1, Math.max(0.05, k), 1); },
  cam: u => ({ p: V3(2.4, 1.4, lerp(-4.2, -4.8, u)), t: V3(0, 1.1, -10), fov: 44 }), rot: ['1 AÑO', T('ano'), T('casi'), 'am'] });
alReiniciar(() => PROPS.monton.scale.set(1, 1, 1));
// estanque vacío «AGOTADO»: la rana se encoge de hombros
plano(T('casi'), T('lo', 1), { set: 'estanque', pone: (t, u, tb) => { PROPS.sol.visible = true; const r = PROPS.rana; const k = cl((tb - Tf('europa')) / 1.0);
  r.position.set(lerp(-1.2, 0.3, eo(cl(u * 1.6))), -0.7 + Math.abs(Math.sin(u * 14)) * 0.12 * (1 - k), 0.2); r.rotation.y = lerp(0.8, 0, k); r.scale.set(1, 1 - Math.sin(k * Math.PI) * 0.25, 1); },
  cam: u => ({ p: V3(OFF + 2.0, 1.5, lerp(5.8, 5.2, u)), t: V3(OFF + 0.2, 0.0, 0.0), fov: 40 }),  });
// ⟂ HOY: quirófano moderno, mano reimplantada con una sanguijuela
plano(T('lo', 1), T('asi'), { set: 'quiro', flashIn: true, pone: (t, u) => { QX.userData.sang.scale.set(1, 1 + Math.sin(t * 5) * 0.12, 1); },
  cam: u => ({ p: V3(-200 + lerp(0.6, 0.35, eo(u)), lerp(1.55, 1.4, eo(u)), lerp(1.0, 0.75, eo(u))), t: V3(-200, 1.05, 0.15), fov: 36 }), rot: ['HOY · CIRUGÍA', T('hoy'), T('asi')] });
// Jager cirujano guiña el ojo a la sanguijuela
plano(T('asi'), T('y', 3), { set: 'quiro', pone: (t, u, tb) => { JB.root.visible = true; JB.root.position.set(-200 + 0.75, 0, 0.6); JB.root.rotation.y = -1.6;
  JB.aplica(tr(u, 0.5, 0.15, { ...POSES.explica, expr: 'normal', mirar: 0.4 }, { brazoD: [0.9, 1.6], frenteD: 1.2, expr: tb > Tf('hospital') - 0.2 && tb < Tf('hospital') + 0.35 ? 'dormido' : 'feliz', mirar: 0, golpes: [Tf('hospital')] }), t, 0.6); },
  cam: u => ({ p: V3(-200 + 0.15, 1.6, lerp(2.9, 2.5, eo(u))), t: V3(-200 + 0.6, 1.45, 0.5), fov: lerp(40, 35, eo(u)) }), rot: ['AMBAS', T('tambien'), T('y', 3), 'am'] });
// REENGANCHE: el médico georgiano se asoma por la puerta del quirófano con el fuelle
plano(T('y', 3), V.fin + 0.8, { set: 'quiro', pone: (t, u, tb) => { GEO.root.visible = true; const k = Math.sin(cl(u / 0.9) * Math.PI); GEO.root.position.set(-200 + 3.5 + lerp(1.0, 0.0, k), 0, -4.4); GEO.root.rotation.y = 0.3;
  GEO.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz', ladeo: -0.25 * k }, t); GEO.root.updateMatrixWorld();
  FUE.visible = true; FUE.position.copy(GEO.root.position).add(V3(-0.3, 0.98, 0.35)); FUE.rotation.y = 0.3; if (tb > T('soplar')) humo(FUE.position.clone().add(V3(0, 0, 0.2)), V3(-0.2, 0.2, 0.4), tb, 10, 1.2, 0.12, 0.4); },
  cam: u => ({ p: V3(-200 + 1.2, 1.55, lerp(-0.4, -1.4, eo(u))), t: V3(-200 + 3.3, 1.35, -4.6), fov: 38 }), rot: ['N.º 3 → 👀', T('numero'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['elegante', 'chuparan', 'broussais', 'treinta', 'sanguijuelas', 'millones', 'europa', 'cirugia', 'hospital', 'fuelle'],
  placas: [[2.8, T('que', 1) - 0.1, 'PARÍS · 1833']] });
