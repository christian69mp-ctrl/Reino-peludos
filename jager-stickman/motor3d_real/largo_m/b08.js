// Bloque 08 · N.º 3 · EL ENEMA DE HUMO (Royal Humane Society, Londres). Reutiliza los sets de la escena de prueba, retemporizados a la voz b08_n03.
import { THREE, POSES, mezclaPose, andar, S, cam, carga, V3, lerp, eo, ease, cl, spring, hash, tr, J, set, plano, tarjeta, voz, arranca, $, flecha, circulo, proyecta, humo } from './comun.js';
import { MED_HDRIS, MED_MODELOS, montaMed } from './set_med.js';

await carga({ hdris: MED_HDRIS, modelos: MED_MODELOS });
const M = montaMed(); const { G, DOC, JEFE, F1, pipa, KIT, PANF, panfDib, NUBE, nube, GAV, tumbado, DOCPOS, DOCROT, FUEPOS, goteo, bombea, boquilla, animaTam } = M;

const V = await voz('b08_n03', { off: 2.6, huecos: [['tabaco', 1, 0.5], ['imaginas', 1, 0.9], ['funcionara', 1, 0.4]] });
const T = V.T, Tf = V.Tf;
const docFuelle = (t, vel = 6) => { DOC.root.visible = true; DOC.root.position.copy(DOCPOS); DOC.root.rotation.y = DOCROT; DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz' }, t);
  F1.visible = true; F1.position.copy(FUEPOS); F1.rotation.set(0.35, DOCROT, 0); bombea(F1, t, vel); F1.updateMatrixWorld(); };

plano(0, 2.6, tarjeta('3', 'EL ENEMA\nDE HUMO'));
// callback: mismo encuadre que al principio, desde el otro lado del río
plano(2.6, T('en', 1), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; tumbado(t); J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.1, expr: 'miedo', mirar: -0.5, calma: 0.6 }, t);
  docFuelle(t, 3); goteo(t, V3(-0.6, 0.95, 1.6), 10); },
  cam: u => ({ p: V3(lerp(-3.6, -3.3, u), lerp(1.5, 2.2, ease(u)), lerp(4.4, 4.9, u)), t: V3(-0.2, 0.8, 1.3), fov: 42 }), rot: ['¿TE ACUERDAS?', 2.75, T('en', 1)] });
// fachada georgiana con el letrero dorado
plano(T('reanimar'), T('real'), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; tumbado(t);
  J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.1, expr: 'miedo', mirar: -0.4, calma: 0.6, golpes: [T('ahogados')] }, t); docFuelle(t, 6); humo(boquilla(F1), V3(-0.1, 0.3, 0.3), t, 18, 2.0, 0.3, 0.45); goteo(t, V3(-0.6, 0.95, 1.6)); },
  cam: u => ({ p: V3(lerp(2.6, 2.4, u), lerp(2.4, 1.9, ease(u)), lerp(5.6, 5.1, u)), t: V3(-0.3, 0.8, 1.2), fov: 44 }), rot: ['AHOGADOS', T('ahogados'), T('real')] });
plano(T('en', 1), T('reanimar'), { set: 'fach', pone: () => { G.corona.visible = false; G.letreroDib(false); },
  cam: u => ({ p: V3(60 + lerp(-1.2, -0.4, u), lerp(2.0, 8.4, ease(u)), lerp(15.0, 7.6, ease(u))), t: V3(60, lerp(5.5, 9.4, ease(u)), 0), fov: 46 }) });
// cae una corona sobre el letrero: «REAL»
plano(T('real'), T('y', 1), { set: 'fach', pone: (t, u, tb) => { const t0 = T('real'); const k = cl((tb - t0) / 0.35); G.corona.visible = true;
  const y = k < 1 ? lerp(14, 10.3, k * k) : 10.3 + Math.abs(Math.sin((tb - t0 - 0.35) * 18)) * 0.25 * Math.max(0, 1 - (tb - t0 - 0.35) * 2.5); G.corona.position.set(0, y, 0.4); G.corona.rotation.y = t * 0.6; G.letreroDib(tb > t0 + 0.4); },
  cam: u => ({ p: V3(60 + 0.4, 9.2, lerp(6.2, 5.4, u)), t: V3(60, 9.6, 0), fov: 44 }), rot: ['«REAL»', T('real') + 0.4, T('y', 1), 'am'] });
// travelling por la orilla: casetas, cada una con su maletín
plano(T('y', 1), T('que', 2), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); cam.updateMatrixWorld();
  const pts = [V3(-12, 1.95, 3.84), V3(4, 1.95, 3.84), V3(20, 1.95, 3.84)].map(proyecta);
  $('svg').innerHTML = pts.filter(p => p[0] > 120 && p[0] < 1800).map((p, i) => flecha(p[0] - 240, p[1] - 330, p[0], p[1] - 70, eo(cl((u - 0.1 - i * 0.12) * 3)), '#ffd21a')).join(''); },
  cam: u => ({ p: V3(lerp(-18, 14, ease(u)), 2.2, 10.8), t: V3(lerp(-14, 18, ease(u)), 1.5, 3.5), fov: 44 }), rot: ['KITS DE EMERGENCIA', T('kits'), T('que', 2)] });
// el maletín se abre: fuelle, tubo, tabaco
plano(T('que', 2), T('tabaco') + 0.45, { set: 'tam', pone: (t, u, tb) => { animaTam(tb); KIT.visible = true; KIT.position.set(-3.2, 0.93, 2.2); KIT.rotation.y = 0.2; KIT.userData.bis.rotation.x = -eo(cl((tb - T('que', 2) - 0.2) / 0.5)) * 1.9;
  cam.updateMatrixWorld(); const et = [[V3(-3.36, 1.1, 2.25), 'FUELLE', T('fuelle')], [V3(-2.98, 1.1, 2.11), 'TUBO', T('fuelle') + 0.35], [V3(-2.9, 1.1, 2.4), 'TABACO', T('tabaco')]];
  $('svg').innerHTML = et.map(([v, s, a]) => { const k = cl((tb - a) * 4); if (k <= 0) return ''; const [x, y] = proyecta(v); return circulo(x, y, 70 * eo(k) + 1, eo(k), '#ffd21a') + `<text x="${x}" y="${y - 100}" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="54" fill="#ffd21a" stroke="#0b0b0d" stroke-width="10" paint-order="stroke">${s}</text>`; }).join(''); },
  cam: u => ({ p: V3(-3.2 + lerp(0.35, 0.2, u), lerp(2.25, 2.05, u), lerp(3.4, 3.15, u)), t: V3(-3.15, 1.0, 2.2), fov: 38 }) });
// Jager, chorreando, mira el kit con pánico
plano(T('tabaco') + 0.45, T('la', 2) + 0.5, { set: 'tam', pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; J.root.position.set(-2.2, 0, 3.4); J.root.rotation.y = -2.4; J.aplica({ ...POSES.miedo, mirar: -0.3, golpes: [T('tabaco') + 0.6] }, t); goteo(t, V3(-2.2, 1.6, 3.4), 22);
  KIT.visible = true; KIT.position.set(-3.2, 0.93, 2.2); KIT.rotation.y = 0.2; KIT.userData.bis.rotation.x = -1.9; },
  cam: u => ({ p: V3(-2.95, 1.5, 2.05), t: V3(-2.2, 1.36, 3.4), fov: lerp(34, 28, eo(cl((u - 0.3) * 4))) }) });
// el médico enciende la pipa y bombea: «estimular»
plano(T('la', 2) + 0.5, T('metiendole'), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); DOC.root.visible = true; DOC.root.position.set(-3.6, 0, 3.0); DOC.root.rotation.y = -0.8;
  DOC.aplica({ ...tr(u, 0.42, 0.12, { brazoD: [0.4, 1.9], frenteD: 1.3, brazoI: [0.4, 1.5], frenteI: 1.0, expr: 'feliz', mirar: -0.3, cabezaX: -0.1 }, { brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz', inclina: 0.1 }), golpes: [T('estimularlo')] }, t);
  DOC.root.updateMatrixWorld(true); pipa.visible = u < 0.5; pipa.position.copy(DOC.bD.mano.getWorldPosition(V3())).add(V3(0, 0.05, 0)); pipa.userData.brasa.material.color.setHSL(0.06, 1, 0.45 + 0.15 * Math.sin(t * 9));
  if (u < 0.5) humo(pipa.position.clone().add(V3(0, 0.05, 0)), V3(0.05, 0.6, 0), t, 12, 2.2, 0.12, 0.5);
  F1.visible = u >= 0.45; if (F1.visible) { F1.position.copy(DOC.root.position).add(V3(-0.45, 1.0, 0.45)); F1.rotation.set(0, -0.8, 0); bombea(F1, t, 8); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.4, 0.15, 0.4), t, 20, 1.4, 0.22, 0.55, 5); } },
  cam: u => ({ p: V3(-5.5, 1.55, 5.0), t: V3(-3.6, 1.35, 3.0), fov: lerp(36, 31, u) }), rot: ['«ESTIMULAR»', T('estimularlo'), T('metiendole')] });
// plano general lejano: nube de humo tras el barril; las gaviotas huyen
plano(T('metiendole'), T('unico'), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); const o = V3(-2.4, 0.9, 3.0);
  nube(V3(-2.4, 1.0, 2.9), 1.7 * eo(cl(u * 2.2)) + (u > 0.08 && u < 0.2 ? Math.sin((u - 0.08) / 0.12 * Math.PI) * 0.25 : 0), t); humo(o, V3(0.2, 1.0, 0.1), t, 30, 2.4, 1.2, 0.5 * cl(u * 3), 11);
  GAV.forEach((g, i) => { const f = cl((u - 0.2 - i * 0.04) * 1.6); g.visible = f > 0 && f < 1; g.position.set(-2.4 + i * 0.4 + f * (3 + i), 1.8 + f * (2.5 + i * 0.3), 2.8 - f * 2); g.userData[-1].rotation.y = Math.sin(t * 20 + i) * 0.7; g.userData[1].rotation.y = -Math.sin(t * 20 + i) * 0.7; }); },
  cam: u => ({ p: V3(2.2, 2.0, 10.0), t: V3(-2.2, 1.6, 2.6), fov: lerp(34, 30, u) }), rot: ['POR AHÍ', T('humo'), T('unico')] });
// Jager asoma tras el barril con los ojos como platos (silencio)
plano(T('unico'), T('algunos'), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; J.root.position.set(-1.9, -0.2, 3.65); J.root.rotation.y = 0.6; J.aplica({ ...POSES.miedo, expr: 'sorpresa', mirar: -0.8, inclina: 0.2, golpes: [Tf('imaginas') + 0.1] }, t);
  nube(V3(-3.6, 1.0, 1.8), 1.1, t); humo(V3(-3.0, 0.9, 2.9), V3(0.2, 1, 0), t, 16, 1.8, 0.8, 0.4, 11); },
  cam: (u, tb) => ({ p: V3(-0.9, 1.25, 5.3), t: V3(-1.9, 1.2, 3.7), fov: 27 + Math.sin(tb * 40) * 0.25 }), rot: ['EL ÚNICO SITIO', T('unico'), Tf('imaginas'), 'am'] });
// panfleto de 1795 con sello «EFICACÍSIMO»
plano(T('algunos'), T('hoy'), { set: 'mesa', pone: (t, u, tb) => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = false;
  PANF.m.visible = true; PANF.m.position.set(-120, 0.975, 0.15); PANF.m.rotation.set(-Math.PI / 2, 0, 0.08); panfDib(eo(cl((tb - T('eficaz')) / 0.3)), 0); G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 + 0.05, lerp(2.35, 2.0, ease(u)), 0.55), t: V3(-120, 0.97, 0.12), fov: 40 }) });
// tachón rojo: «0 PRUEBAS»
plano(T('hoy'), T('se', 1), { set: 'mesa', pone: (t, u, tb) => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = false;
  PANF.m.visible = true; PANF.m.position.set(-120, 0.975, 0.15); PANF.m.rotation.set(-Math.PI / 2, 0, 0.08); panfDib(1, eo(cl((tb - T('ninguna')) / 0.7))); G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 - 0.2, 1.95, 0.7), t: V3(-120, 0.97, 0.12), fov: lerp(42, 38, u) }), rot: ['0 PRUEBAS', T('prueba'), T('se', 1), 'am'] });
// oficina de hoy: Jager «sopla humo» al jefe con un fuelle; el jefe sonríe
plano(T('se', 1), T('que', 6), { set: 'ofi', pone: (t, u, tb) => { JEFE.root.visible = true; JEFE.root.position.set(120 + 0.4, 0, -1.9); JEFE.root.rotation.y = 0;
  JEFE.aplica({ ...POSES.sentado, alturaCadera: -0.4, brazoI: [0.3, 1.6], brazoD: [0.3, 1.6], frenteI: 0.9, frenteD: 0.9, expr: tb > T('pelota') ? 'feliz' : 'normal', mirar: 0.3, sinRodillas: true }, t);
  J.root.visible = true; J.root.position.set(120 + 1.5, 0, -0.3); J.root.rotation.y = -2.53; J.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz', inclina: 0.15, golpes: [T('culo'), T('pelota')] }, t);
  F1.visible = true; F1.position.copy(J.root.position).add(V3(-0.3, 0.98, -0.45)); F1.rotation.set(0, -2.53, 0); bombea(F1, t, 5); F1.updateMatrixWorld(); humo(boquilla(F1), V3(-0.5, 0.2, -0.6), t, 16, 1.8, 0.2, 0.35, 3); },
  cam: u => ({ p: V3(120 + lerp(-1.6, -1.3, u), 1.55, lerp(2.4, 2.1, u)), t: V3(120 + 0.9, 1.0, -1.0), fov: 40 }), rot: ['«BLOWING SMOKE UP YOUR ASS»', T('soplar'), T('que', 6)] });
plano(T('que', 6), T('no', 3), { set: 'ofi', pone: (t, u, tb) => { JEFE.root.visible = true; JEFE.root.position.set(120 + 0.4, 0, -1.9); JEFE.root.rotation.y = 0.3;
  JEFE.aplica({ ...POSES.sentado, alturaCadera: -0.4, brazoI: [0.3, 1.6], brazoD: [0.3, 1.6], frenteI: 0.9, frenteD: 0.9, expr: 'feliz', mirar: 0.4, ladeo: 0.1, sinRodillas: true }, t);
  humo(V3(120 + 0.9, 1.3, -1.4), V3(-0.4, 0.15, -0.3), t, 12, 1.8, 0.2, 0.3, 3); },
  cam: u => ({ p: V3(120 + 0.6, 1.5, lerp(-0.2, -0.4, u)), t: V3(120 + 0.4, 1.25, -1.9), fov: 40 }), rot: ['= HACER LA PELOTA', T('pelota'), T('no', 3), 'am'] });
// cierre: «No está demostrado… pero cuadra demasiado bien»
plano(T('no', 3), V.fin + 0.8, { set: 'tam', pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; J.root.position.set(0.6, 0, 3.4); J.root.rotation.y = 0.2;
  J.aplica({ ...tr(cl((tb - T('pero')) / 0.4), 0, 1, { ...POSES.piensa, expr: 'duda', mirar: 0 }, { ...POSES.explica, brazoD: [0.6, 0.9], frenteD: 1.3, expr: 'feliz', cabezaZ: -0.1, mirar: 0 }), golpes: [T('pero')] }, t, 0.6); },
  cam: u => ({ p: V3(1.1, 1.45, 6.2), t: V3(0.6, 1.3, 3.4), fov: lerp(32, 28, eo(u)) }), rot: ['NO DEMOSTRADO… PERO CUADRA', T('pero'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['principio', '1774', 'ahogados', 'real', 'tamesis', 'emergencia', 'fuelle', 'tabaco', 'estimularlo', 'humo', 'imaginas', 'eficaz', 'prueba', 'humo', 'culo', 'pelota', 'demostrado'],
  placas: [[T('en', 1) + 0.2, T('real') - 0.1, 'LONDRES · 1774'], [T('algunos') + 0.1, T('hoy') - 0.1, 'INFORME · 1795'], [T('se', 1) + 0.1, T('no', 3) - 0.1, 'HOY']] });
