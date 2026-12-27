// Bloque 00 · GANCHO: Támesis 1780 (fuelle), «por ahí», paciente: tú, 10 reales con fuente, adelanto del n.º 1 (1924), «empezamos suave» + sello del canal.
// Reutiliza los planos de la escena de prueba (medico.js), retemporizados a la voz b00_gancho.
import { THREE, POSES, mezclaPose, andar, S, cam, carga, alReiniciar, V3, lerp, eo, ease, cl, spring, tr, J, plano, voz, arranca, $, flecha, circulo, humo } from './comun.js';
import { MED_HDRIS, MED_MODELOS, montaMed } from './set_med.js';

await carga({ hdris: MED_HDRIS, modelos: MED_MODELOS });
alReiniciar(() => cam.up.set(0, 1, 0));
const M = montaMed(); const { G, DOC, F1, SIERRA, tumbado, DOCPOS, DOCROT, FUEPOS, goteo, bombea, boquilla, animaTam } = M;

const V = await voz('b00_gancho', { off: 0.2, huecos: [['vida', 1, 0.3], ['historia', 1, 0.3], ['comias', 1, 0.3]] });
const T = V.T, Tf = V.Tf; const FIN = V.fin + 0.5, DUR = FIN + 1.6;
const docFuelle = (t, vel = 6) => { DOC.root.visible = true; DOC.root.position.copy(DOCPOS); DOC.root.rotation.y = DOCROT; DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, expr: 'feliz' }, t);
  F1.visible = true; F1.position.copy(FUEPOS); F1.rotation.set(0.35, DOCROT, 0); bombea(F1, t, vel); F1.updateMatrixWorld(); };
const ocultaMesa = () => { G.libros.forEach(L => L.visible = false); G.tarro.visible = G.cuchara.visible = G.manoM.visible = false; G.cartas.forEach(c => c.visible = false); G.hojas.forEach(h => h.visible = false); };
const jSentado = (t, o) => { J.root.visible = true; J.root.position.set(-60, 0.36, 0.25); J.root.rotation.y = 0; J.aplica({ ...POSES.sentado, alturaCadera: -0.4, sinRodillas: true, ...o }, t); };

// P1 · primerísimo plano: la boquilla del fuelle humeante entra hacia la cámara
plano(0, T('esto'), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); ocultaMesa(); DOC.root.visible = true; DOC.root.position.set(0.5, 0, 1.75); DOC.root.rotation.y = 0;
  F1.visible = true; F1.position.set(0.5, 1.0, lerp(2.1, 2.35, eo(u))); F1.rotation.set(-0.05, 0, 0); bombea(F1, t, 7);
  DOC.aplica({ brazoD: [0.5, 1.2], frenteD: 1.1, brazoI: [0.5, 1.1], frenteI: 1.0, inclina: 0.1, expr: 'feliz' }, t); F1.updateMatrixWorld(); humo(boquilla(F1), V3(0.05, 0.12, 0.4), t, 22, 1.6, 0.22, 0.55); },
  cam: u => ({ p: V3(1.75, 1.08, lerp(2.95, 2.85, u)), t: V3(0.5, 1.02, 2.55), fov: lerp(30, 27, u) }) });
// P2 · gran angular: Jager empapado boca abajo en la camilla, médico con fuelle, Támesis de noche
plano(T('esto'), T('si', 2), { set: 'tam', pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; tumbado(t);
  J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.1, expr: 'miedo', mirar: -0.4, calma: 0.6, golpes: [T('vida')] }, t);
  docFuelle(t, 6); humo(boquilla(F1), V3(-0.1, 0.3, 0.3), t, 18, 2.0, 0.3, 0.45); goteo(t, V3(-0.6, 0.95, 1.6)); },
  cam: u => ({ p: V3(lerp(2.6, 2.4, u), lerp(2.4, 1.9, ease(u)), lerp(5.6, 5.1, u)), t: V3(-0.3, 0.8, 1.2), fov: 44 }) });
// P3 · punch-in a la cara de Jager: gira los ojos hacia atrás; congelado + flecha
plano(T('si', 2), T('hoy'), { set: 'tam', congela: [T('por') + 0.05, T('por') + 0.55], pone: (t, u, tb) => { animaTam(tb); J.root.visible = true; tumbado(t);
  J.aplica({ brazoI: [0.2, 0.1], brazoD: [0.2, 0.1], cabezaY: 1.2, expr: u < 0.25 ? 'sorpresa' : 'miedo', mirar: u < 0.15 ? 0 : -1.0, calma: 0.7, golpes: [T('si', 2) + 0.1] }, t);
  docFuelle(t, 6); humo(boquilla(F1), V3(-0.1, 0.3, 0.3), t, 14, 2.0, 0.3, 0.45); goteo(t, V3(-0.6, 0.95, 1.6), 8);
  const k = cl((tb - T('por')) / 0.4); $('svg').innerHTML = flecha(1400, 160, 930, 500, eo(k)); },
  cam: u => ({ p: V3(1.5, 1.45, 3.7), t: V3(-0.45, 0.9, 1.45), fov: lerp(34, 24, eo(cl(u * 3))) }), rot: ['POR AHÍ', T('por'), T('hoy'), 'am'] });
// P4 · plató blanco: Jager paciente; cartas de la cuenta atrás en cascada
const P4 = (t, u, tb) => { ocultaMesa(); jSentado(t, { brazoI: [0.25, 0.6], brazoD: [0.25, 0.6], frenteI: 0.5, frenteD: 0.5, expr: tb > T('asquerosos') ? 'asco' : 'normal', mirar: Math.sin(t * 1.5) * 0.5, golpes: [T('hoy') + 0.15, T('asquerosos')] });
  G.cartas.forEach((c, i) => { const k = spring(cl((tb - T('diez') + 0.2 - i * 0.18) * 3)); c.scale.setScalar(Math.max(0.001, k)); c.visible = true; }); };
plano(T('hoy'), T('diez'), { set: 'blanco', pone: P4, cam: u => ({ p: V3(-60 + 0.1, 1.55, lerp(3.4, 3.0, u)), t: V3(-60, 1.25, 0.1), fov: 38 }), rot: ['PACIENTE: TÚ', T('paciente'), T('diez')] });
plano(T('diez'), T('todos', 1), { set: 'blanco', pone: P4, cam: u => ({ p: V3(-60 + lerp(-0.4, 0.3, u), 1.5, lerp(6.4, 5.6, u)), t: V3(-60, 1.45, -0.6), fov: 40 }), rot: ['LOS 10 MÁS ASQUEROSOS', T('diez'), T('todos', 1), 'am'] });
// P5 · libros que se abren uno a uno (reales · con fuente)
plano(T('todos', 1), T('y', 1), { set: 'mesa', pone: (t, u, tb) => { ocultaMesa(); G.libros.forEach((L, i) => { L.userData.bis.rotation.z = -Math.PI * 0.92 * eo(cl((u - 0.05 - i * 0.18) * 4)); L.visible = true; });
  G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 + lerp(-1.2, -0.6, u), lerp(1.75, 1.6, u), lerp(1.3, 1.05, u)), t: V3(-120 - 0.3, 1.05, 0.1), fov: 40 }), rot: ['10 · REALES · CON FUENTE', T('todos', 1) + 0.1, T('y', 1)] });
// P6 · adelanto del n.º 1: la cuchara entra en el tarro MUMIA y asoma la mano de la momia
plano(T('y', 1), T('y', 2), { set: 'mesa', flashIn: true, pone: (t, u, tb) => { ocultaMesa(); G.tarro.visible = G.cuchara.visible = G.manoM.visible = true;
  const tz = 0.15, a = eo(cl((u - 0.05) / 0.15)); G.tapaT.position.y = 0.41 + a * 0.12; G.tapaT.position.x = a * -0.25; G.tapaT.rotation.z = a * 0.6;
  const k = eo(cl((u - 0.15) / 0.3)); G.cuchara.position.set(0.35 + lerp(-0.25, 0, k), 0.96 + lerp(0.9, 0.34, k), tz + lerp(0.15, 0, k)); G.cuchara.rotation.z = lerp(-0.6, 0.1, k);
  const m = spring(cl((tb - T('comias')) * 2.4)); G.manoM.position.set(0.6, 0.96 - 0.5 + m * 0.5, -0.12); G.manoM.rotation.z = 0.25 - m * 0.4 + Math.sin(t * 6) * 0.05 * m;
  G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; if (tb > T('comias')) $('svg').innerHTML = circulo(960, 590, 210, eo(cl((tb - T('comias')) * 3))); },
  cam: u => ({ p: V3(-120 + 0.45, lerp(1.55, 1.45, eo(u)), lerp(1.75, 1.45, eo(u))), t: V3(-120 + 0.45, 1.2, 0.1), fov: 34 }), rot: ['N.º 1: TE LO COMÍAS', T('comias'), T('y', 2), 'am'] });
// P7 · el calendario pasa hojas de 1600 a 1924
plano(T('y', 2), T('agarrate'), { set: 'mesa', pone: (t, u, tb) => { ocultaMesa(); const k = eo(cl((tb - T('y', 2)) / (T('1924') + 0.2 - T('y', 2)))); G.calDib(Math.round(lerp(1600, 1924, k)));
  G.hojas.forEach((h, i) => { const f = cl(u * 1.4 - i * 0.06); h.visible = f > 0 && f < 1; h.position.set(2.2 + f * 1.6 + Math.sin(i) * 0.4 * f, 2.3 - f * 2.2 + Math.sin(f * 6 + i) * 0.2, -2.1 + f * 1.8); h.rotation.set(f * 3 + i, f * 4, f * 2); });
  G.vela.intensity = 6 + Math.sin(t * 19) * 0.8; },
  cam: u => ({ p: V3(-120 + 1.4, 1.9, lerp(1.4, 1.0, u)), t: V3(-120 + 2.2, 2.05, -2.1), fov: lerp(42, 36, eo(u)) }), rot: ['1924', T('1924'), T('agarrate'), 'am'] });
// P8 · «Agárrate, que empezamos suave»: el médico saca una sierra… y se la guarda
plano(T('agarrate'), T('bueno'), { set: 'blanco', pone: (t, u, tb) => { ocultaMesa();
  jSentado(t, { ...tr(u, 0.38, 0.14, { brazoI: [0.6, 0.3], brazoD: [0.6, 0.3], frenteI: 0.2, frenteD: 0.2, expr: 'normal' }, { brazoI: [1.0, 2.1], brazoD: [1.0, 2.1], frenteI: 1.0, frenteD: 1.0, expr: 'miedo' }), golpes: [T('empezamos')] });
  DOC.root.visible = true; DOC.root.position.set(-60 + lerp(-3.4, -1.0, eo(cl(u / 0.4))), 0, 0.5); DOC.root.rotation.y = 1.3;
  DOC.aplica(u < 0.4 ? mezclaPose(andar(t), { expr: 'feliz' }, 0.4) : u < 0.75 ? { ...tr(u, 0.4, 0.12, { expr: 'feliz' }, { brazoD: [1.6, 0.2], frenteD: 0.8, inclina: -0.08, expr: 'feliz' }), golpes: [T('empezamos')] } : tr(u, 0.75, 0.12, { brazoD: [1.6, 0.2], frenteD: 0.8, expr: 'feliz' }, { expr: 'feliz', mirar: 0.5 }), t);
  SIERRA.visible = u > 0.38 && u < 0.78; },
  cam: u => ({ p: V3(-60 + 0.6, 1.4, lerp(4.4, 4.0, u)), t: V3(-60 - 0.4, 1.2, 0.2), fov: 40 }), rot: ['EMPEZAMOS SUAVE', T('empezamos'), T('bueno')] });
// P9 · primer plano, mirada a cámara: «…suave»
plano(T('bueno'), FIN, { set: 'blanco', pone: (t, u, tb) => { ocultaMesa(); jSentado(t, { brazoI: [0.6, 0.2], brazoD: [0.6, 0.2], expr: 'miedo', mirar: 0, cabezaZ: 0.12, calma: 0.6, golpes: [T('suave', 2)] }); },
  cam: u => ({ p: V3(-60, 1.75, 2.3), t: V3(-60, 1.68, 0.1), fov: lerp(26, 23, eo(u * 2)) }), rot: ['…SUAVE', T('suave', 2), FIN] });
// sello del canal: Jager guiña sobre el pergamino
plano(FIN, DUR, { set: 'blanco', sinSub: true, pone: (t, u, tb) => { ocultaMesa(); J.root.visible = true; J.root.position.set(-60, 0, 0.6); J.root.rotation.y = 0;
  J.aplica({ ...POSES.saluda, expr: 'feliz', mirar: 0, golpes: [FIN + 0.05] }, t);
  const k = spring(cl((tb - FIN) * 2.5)); $('svg').innerHTML = `<g transform="translate(960 900) scale(${k})"><rect x="-470" y="-95" width="940" height="170" rx="26" fill="#0b0b0d"/><text x="0" y="28" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="104" fill="#ffffff">JAGER <tspan fill="#ffd21a">STICKMAN</tspan></text></g>`; },
  cam: u => ({ p: V3(-60, 1.45, lerp(3.4, 3.1, eo(u))), t: V3(-60, 1.25, 0.6), fov: 38 }) });

await arranca({ V, clave: ['1780', 'tamesis', 'vida', 'ahi', 'paciente', 'diez', 'asquerosos', 'reales', 'fuente', 'uno', 'comias', '1924', 'suave'], duracion: DUR });
