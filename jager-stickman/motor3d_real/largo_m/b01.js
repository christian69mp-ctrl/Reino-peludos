// Bloque 01 · N.º 10 · LA SANGRÍA (Washington, Virginia, 1799). Planos anclados a la voz b01_n10.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, caja, cil, mat, lienzo, V3, lerp, eo, ease, cl, spring, hash, tr,
  J, nuevo, peluca, set, plano, tarjeta, voz, arranca, $, flecha, circulo, proyecta, humo, alReiniciar, reparto } from './comun.js';
import { N10_HDRIS, N10_MODELOS, montaN10 } from './set_n10.js';

await carga({ hdris: [...N10_HDRIS], modelos: [...N10_MODELOS] });
const N = await montaN10(); const { G, OFF, PROPS, MED, BUF, GARG, PEL_J } = N;
set('casa', G.casa, { env: 'horn-koppe_snow', envI: 0.35, fondo: 0x3a4a6e, exp: 1.0, bloom: 0.25 });
set('cuarto', G.cuarto, { env: 'fireplace', envI: 0.45, fondo: 0x0a0806, exp: 1.05, bloom: 0.3, relleno: 3.5 });
S.fog = null;

// ---- extras de este bloque: botellas de 1 l que se llenan, reloj, fantasma de Jager, fábrica con frasco censurado
const vidrio = new THREE.MeshPhysicalMaterial({ color: 0xe8f4f4, roughness: 0.05, transmission: 0.8, thickness: 0.04, transparent: true, opacity: 0.5 });
const BOT = [0, 1, 2].map(i => { const g = new THREE.Group(); g.position.set(-0.05 + i * 0.36, 0, -1.05); g.scale.setScalar(1.9); G.cuarto.add(g);
  const c = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.3, 20, 1, true), vidrio); c.position.y = 0.15; g.add(c);
  const cu = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.06, 0.08, 16, 1, true), vidrio); cu.position.y = 0.34; g.add(cu);
  const liq = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 0.28, 20), mat(0x9a0a0a, 0.25, 0, { emissive: 0x300000 })); liq.position.y = 0.01; g.add(liq); g.userData.liq = liq; g.visible = false; return g; });
const fillBot = (k) => BOT.forEach((b, i) => { b.visible = true; const f = cl(k * 3 - i); b.userData.liq.scale.y = Math.max(0.001, f); b.userData.liq.position.y = 0.01 + 0.14 * f; });
const RELOJ = lienzo(0.5, 0.5, 512); RELOJ.m.position.set(1.2, 2.3, -3.97); G.cuarto.add(RELOJ.m);
function relojDib(h) { const x = RELOJ.x; x.clearRect(0, 0, 512, 512); x.fillStyle = '#f2ead8'; x.beginPath(); x.arc(256, 256, 240, 0, 7); x.fill(); x.lineWidth = 18; x.strokeStyle = '#3a2410'; x.stroke();
  x.fillStyle = '#3a2410'; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; x.fillRect(256 + Math.sin(a) * 200 - 6, 256 - Math.cos(a) * 200 - 6, 12, 12); }
  const ah = h / 12 * Math.PI * 2, am = (h % 1) * Math.PI * 2; x.lineCap = 'round'; x.lineWidth = 16; x.beginPath(); x.moveTo(256, 256); x.lineTo(256 + Math.sin(ah) * 120, 256 - Math.cos(ah) * 120); x.stroke();
  x.lineWidth = 10; x.beginPath(); x.moveTo(256, 256); x.lineTo(256 + Math.sin(am) * 190, 256 - Math.cos(am) * 190); x.stroke(); RELOJ.t.needsUpdate = true; }
// fantasma: un segundo Jager con materiales translúcidos azulados
const FAN = nuevo(null, 0.74, 9);
FAN.root.traverse(o => { if (o.isMesh && o.material) { o.material = o.material.clone(); o.material.transparent = true; o.material.opacity = 0.55; o.material.depthWrite = true; o.material.side = THREE.FrontSide; if (o.material.emissive) { o.material.emissive.setHex(0x3060c0); o.material.emissiveIntensity = 0.6; } o.castShadow = false; } });
const FAB = new THREE.Group(); FAB.position.set(-100, 0, 0);
{ const ladr = pbr('red_brick_03', [4, 2], { color: 0xc8a090 }); caja(FAB, 8, 4, 4, ladr, 0, 2, -6); cil(FAB, 0.5, 0.7, 9, ladr, 2.5, 4.5, -6.5, 16);
  for (let i = 0; i < 6; i++) caja(FAB, 0.8, 1.2, 0.05, mat(0x221a10, 0.4, 0, { emissive: 0xffb050, emissiveIntensity: 0.8 }), -3 + i * 1.2, 2.2, -3.97);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), mat(0x6a6a62, 0.95)); suelo.rotation.x = -Math.PI / 2; FAB.add(suelo);
  const fr = new THREE.Group(); fr.position.set(0, 0.0, 1.2); FAB.add(fr); FAB.userData.frasco = fr;
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.35, 0.9, 24), mat(0x5a3a1a, 0.15, 0, { transparent: true, opacity: 0.85 })); cuerpo.position.y = 1.45; fr.add(cuerpo);
  const tap = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.2, 20), mat(0x222222, 0.4)); tap.position.y = 2.0; fr.add(tap);
  const etc = lienzo(0.7, 0.4, 512); etc.x.fillStyle = '#efe2c0'; etc.x.fillRect(0, 0, 512, 292); etc.x.fillStyle = '#111'; etc.x.fillRect(40, 90, 432, 110); etc.t.needsUpdate = true; etc.m.position.set(0, 1.45, 0.36); fr.add(etc.m);
  const pie = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.6, 1.0, 20), mat(0x2a2a30, 0.6)); pie.position.y = 0.5; fr.add(pie);
  const l = new THREE.SpotLight(0xffffff, 40, 10, 0.5, 0.5, 1); l.position.set(1.5, 4, 3); l.target = fr; FAB.add(l); }
set('fab', FAB, { env: 'horn-koppe_snow', envI: 0.5, fondo: 0x1a1c22, exp: 1.0, bloom: 0.2, niebla: [0x1a1c22, 8, 30] });
alReiniciar(() => { BOT.forEach(b => b.visible = false); });

// ---- voz y tiempos: tarjeta de 2,6 s; huecos de gag (cuencos, vela + fantasma)
const V = await voz('b01_n10', { off: 2.6, huecos: [['más', 1, 0.6], ['noche', 1, 2.6], ['existiendo', 1, 0.4]] });
const T = V.T, Tf = V.Tf;
const enCama = () => { J.root.visible = true; BUF.visible = true; J.root.position.set(OFF - 1.2, 0.9, -1.62); J.root.rotation.set(-Math.PI / 2 + 0.16, 0, 0); };
const luces = t => { N.LUZ_VELA.forEach((l, i) => l.intensity = (i ? 5 : 2.5) * (1 + Math.sin(t * 17 + i) * 0.06 + Math.sin(t * 31 + i * 2) * 0.04)); PROPS.fuego.scale.set(1 + Math.sin(t * 13) * 0.1, 1 + Math.sin(t * 9) * 0.18, 1); N.cielo.intensity = 0.55; };
const vidaBarra = (k, x = 80, y = 160) => `<rect x="${x}" y="${y}" width="520" height="56" rx="10" fill="#0b0b0d"/><rect x="${x + 8}" y="${y + 8}" width="${504 * k}" height="40" rx="6" fill="${k > 0.5 ? '#3ad04a' : k > 0.3 ? '#ffd21a' : '#ff3a2a'}"/><text x="${x}" y="${y - 14}" font-family="Inter Display" font-weight="900" font-size="40" fill="#fff" stroke="#0b0b0d" stroke-width="8" paint-order="stroke">VIDA</text>`;

plano(0, 2.6, tarjeta('10', 'LA\nSANGRÍA'));
// exterior nevado: «Diciembre de 1799, Virginia»
plano(2.6, T('te'), { set: 'casa', pone: t => { N.COPOS.visible = true; N.nieva(t, cam.position); N.LUCES_CASA.forEach((l, i) => l.intensity = (i ? 10 : 6) * (1 + Math.sin(t * 11 + i) * 0.05)); },
  cam: u => ({ p: V3(lerp(-3.2, -2.8, u), 1.7, lerp(11.4, 10.6, ease(u))), t: V3(0, 3.6, -6), fov: 42 }) });
// garganta roja
plano(T('te'), T('la', 2), { set: 'cuarto', pone: (t, u) => { luces(t); enCama(); GARG.visible = true; GARG.material.opacity = 0.6 + Math.sin(t * 6) * 0.35; GARG.scale.setScalar(0.35 + Math.sin(t * 6) * 0.05);
  J.aplica({ ...POSES.cansado, expr: 'triste', brazoI: [0.1, 0.2], brazoD: [0.1, 0.2], golpes: [T('garganta') + 0.4] }, t); },
  cam: u => ({ p: V3(OFF + 0.2, 1.5, lerp(-1.3, -1.5, u)), t: V3(OFF - 1.15, 1.15, -3.1), fov: lerp(36, 31, eo(u)) }), rot: ['GARGANTA', T('garganta'), T('la', 2), 'rojo'] });
// «¿La solución? Sacarte sangre»: tres médicos a la vez
plano(T('la', 2), T('sacarte', 2), { set: 'cuarto', pone: (t, u, tb) => { luces(t); enCama(); J.aplica({ ...POSES.miedo, expr: tb < T('sacarte', 1) ? 'duda' : 'miedo' }, t);
  const k = spring(cl((tb - T('la', 2) - 0.3) * 2.5));
  MED.forEach((M, i) => { M.root.visible = k > 0.02; M.root.scale.setScalar((0.76 + i * 0.03) * Math.max(0.01, k)); M.root.position.set(OFF - 0.1 + i * 0.55, 0, -1.6 + i * 0.25); M.root.rotation.y = -0.9 + i * 0.25;
    M.aplica(i === 1 ? { ...POSES.explica, expr: 'feliz' } : i === 0 ? { ...POSES.senala, expr: 'feliz' } : { ...POSES.saluda }, t); }); },
  cam: u => ({ p: V3(OFF + 1.9, 1.5, 1.6), t: V3(OFF - 0.3, 0.95, -2.0), fov: lerp(42, 38, u) }), rot: ['SOLUCIÓN:', T('solucion') + 0.2, T('sacarte', 2)] });
// cuencos 1, 2, 3 al ritmo
plano(T('sacarte', 2), T('esto'), { set: 'cuarto', pone: (t, u, tb) => { luces(t);
  PROPS.cuencos.forEach((c, i) => { const t0 = T('sacarte', 2) + 0.15 + i * 0.42; const k = cl((tb - t0) / 0.25); c.visible = tb > t0; c.position.y = PROPS.mesaY + (1 - eo(k)) * 0.35 + (k >= 1 ? Math.abs(Math.sin((tb - t0 - 0.25) * 20)) * 0.01 * Math.max(0, 1 - (tb - t0 - 0.25) * 4) : 0); });
  const n = PROPS.cuencos.filter((c, i) => tb > T('sacarte', 2) + 0.15 + i * 0.42 + 0.25).length; $('cont').textContent = n ? '+' + n : ''; $('cont').style.opacity = n ? 1 : 0; },
  cam: u => ({ p: V3(OFF + 1.25, PROPS.mesaY + 0.32, -1.85), t: V3(OFF + 1.1, PROPS.mesaY + 0.05, -2.55), fov: 32 }) });
alReiniciar(() => PROPS.cuencos.forEach(c => { c.visible = true; c.position.y = PROPS.mesaY; }));
// retrato: George Washington… con la cara de Jager
plano(T('esto'), T('le', 1), { set: 'cuarto', pone: (t, u) => { luces(t); },
  cam: u => ({ p: V3(OFF - 2.4, 2.25, lerp(0.85, 0.35, u)), t: V3(OFF - 4.4, 2.25, 0.6), fov: 34 }), rot: ['GEORGE WASHINGTON', T('george'), T('le', 1)] });
// 2,4 litros en 12 horas: botellas que se llenan y reloj que corre
plano(T('le', 1), T('segun'), { set: 'cuarto', pone: (t, u, tb) => { luces(t); enCama(); J.aplica({ ...POSES.cansado, expr: 'miedo', mirar: 0.8 }, t);
  const k = cl((tb - T('dos', 1)) / (T('segun') - T('dos', 1))); fillBot(eo(k)); relojDib(12 * eo(k) + 8);
  cam.updateMatrixWorld(); const [x, y] = proyecta(V3(OFF + 0.31, 0.45, -1.05)); $('svg').innerHTML = flecha(x - 380, y - 260, x - 40, y - 40, eo(cl((tb - T('litros')) * 3)), '#ffd21a'); },
  cam: u => ({ p: V3(OFF + 1.6, 1.35, 1.3), t: V3(OFF - 0.3, 0.75, -1.8), fov: 42 }), rot: ['2,4 L · 12 H', T('dos', 1), T('segun')] });
alReiniciar(() => relojDib(8));
// 40 %: Jager se queda gris y la barra de VIDA baja por pasos
plano(T('segun'), T('por', 1), { set: 'cuarto', pone: (t, u, tb) => { luces(t); enCama(); J.aplica({ ...POSES.agotado, expr: 'agotado' }, t);
  const k = cl((tb - T('cerca')) / 1.2); const pasos = Math.floor(eo(k) * 4) / 4; $('svg').innerHTML = vidaBarra(1 - 0.4 * pasos);
  J.root.traverse(o => { if (o.isMesh && o.material && o.material.color && !o.userData.c0) o.userData.c0 = o.material.color.clone(); if (o.userData.c0) { const gris = o.userData.c0.clone(); const l = (gris.r + gris.g + gris.b) / 3; o.material.color.copy(gris.lerp(new THREE.Color(l, l, l), 0.75 * pasos)); } }); },
  cam: u => ({ p: V3(OFF - 0.2, 1.75, -0.6), t: V3(OFF - 1.2, 1.0, -2.3), fov: 34 }), rot: ['40 %', T('cuarenta'), T('por', 1), 'am'] });
alReiniciar(() => J.root.traverse(o => { if (o.userData.c0) o.material.color.copy(o.userData.c0); }));
// los 4 humores: jarras que burbujean
plano(T('por', 1), T('y', 2), { set: 'cuarto', pone: (t, u) => { luces(t); PROPS.jarras.forEach((j, i) => { j.position.y = 0.9 + Math.abs(Math.sin(t * 9 + i * 1.7)) * 0.012; });
  for (let i = 0; i < 4; i++) humo(V3(OFF + 2.6 + i * 0.4, 1.32, -3.55), V3(0, 0.25, 0), t, 6, 1.2, 0.06, 0.4, i, [0xff6050, 0xffffff, 0xffe060, 0x606060][i]); },
  cam: u => ({ p: V3(OFF + lerp(3.6, 3.0, u), 1.45, -1.9), t: V3(OFF + 3.2, 1.0, -3.5), fov: 36 }), rot: ['LOS 4 HUMORES', T('dos', 2), T('y', 2)] });
// «Y lo más fácil de sacar…» un médico señala la jarra roja
plano(T('y', 2), T('washington', 2), { set: 'cuarto', pone: (t, u, tb) => { luces(t); const M = MED[0]; M.root.visible = true; M.root.position.set(OFF + 2.0, 0, -2.6); M.root.rotation.y = -0.6;
  M.aplica(tr(u, 0.15, 0.2, { ...POSES.piensa, expr: 'duda' }, { ...POSES.senala, brazoD: [1.3, 0.05], expr: 'feliz', golpes: [T('sangre', 2)] }), t);
  cam.updateMatrixWorld(); const [x, y] = proyecta(V3(OFF + 2.6, 1.05, -3.5)); if (tb > T('sangre', 2) - 0.1) $('svg').innerHTML = circulo(x, y, 90, eo(cl((tb - T('sangre', 2) + 0.1) * 3))); },
  cam: u => ({ p: V3(OFF + 3.0, 1.5, -0.9), t: V3(OFF + 2.4, 1.05, -3.2), fov: lerp(40, 30, eo(u)) }) });
// ⟂ «Washington murió esa misma noche»: la vela se apaga, silencio
const tVela = Tf('noche');
plano(T('washington', 2), tVela + 1.0, { set: 'cuarto', pone: (t, u, tb) => { luces(t); const k = cl((tb - tVela - 0.1) / 0.15); PROPS.llama.visible = k < 1; PROPS.llama.scale.setScalar(1 - k);
  N.LUZ_VELA[0].intensity *= 1 - k; if (k > 0) humo(V3(OFF + 0.75, PROPS.mecha + 0.02, -2.7), V3(0.02, 0.35, 0), tb, 10, 1.6, 0.04, 0.5 * (1 - cl((tb - tVela - 0.3) / 0.8)), 4, 0xb0b0b0); },
  cam: u => ({ p: V3(OFF + 0.7, PROPS.mecha + 0.02, -2.05), t: V3(OFF + 0.75, PROPS.mecha - 0.08, -2.7), fov: 30 }), fija: true });
alReiniciar(() => { PROPS.llama.visible = true; PROPS.llama.scale.setScalar(1); });
// gag: Jager-fantasma se levanta de la cama y se mira las manos
plano(tVela + 1.0, T('y', 3), { set: 'cuarto', pone: (t, u, tb) => { luces(t); N.LUZ_VELA[0].intensity = 0; PROPS.llama.visible = false; enCama(); J.aplica({ ...POSES.dormido }, t);
  FAN.root.visible = true; const k = eo(cl(u / 0.45)); FAN.root.position.set(OFF - 1.2 + k * 0.6, 0.9 + k * 0.3 + Math.sin(t * 2.4) * 0.04, -1.62 + k * 0.9); FAN.root.rotation.set((-Math.PI / 2 + 0.16) * (1 - k), k * 0.4, 0);
  FAN.aplica(u < 0.5 ? { ...POSES.dormido } : { brazoI: [0.5, 1.6], brazoD: [0.5, 1.6], frenteI: 1.2, frenteD: 1.2, cabezaX: 0.4, expr: 'sorpresa' }, t); },
  cam: u => ({ p: V3(OFF + 1.6, 1.9, 2.4), t: V3(OFF - 0.7, 1.55, -1.3), fov: 44 }), rot: ['😐', tVela + 2.2, T('y', 3)] });
// «Y aún no hemos llegado a lo asqueroso»: primer plano del fantasma a cámara
plano(T('y', 3), T('porque', 2), { set: 'cuarto', pone: (t, u, tb) => { luces(t); N.LUZ_VELA[0].intensity = 0; PROPS.llama.visible = false;
  FAN.root.visible = true; FAN.root.position.set(OFF - 0.6, 1.2 + Math.sin(t * 2.4) * 0.04, -0.72); FAN.root.rotation.set(0, 0.4, 0);
  FAN.aplica({ ...POSES.explica, brazoD: [0.5, 1.5], frenteD: 1.0, expr: 'feliz', mirar: 0 }, t, 0.8); },
  cam: u => ({ p: V3(OFF + 0.1, 2.45, 1.3), t: V3(OFF - 0.55, 2.4, -0.7), fov: lerp(32, 26, eo(u)) }), rot: ['AÚN NO', T('aun'), T('porque', 2), 'am'] });
// destello: fábrica y frasco con la etiqueta censurada
plano(T('porque', 2), V.fin + 0.8, { set: 'fab', flashIn: true, pone: (t, u, tb) => { humo(V3(-100 + 2.5, 9.2, -6.5), V3(0.3, 0.8, 0), t, 30, 3, 1.4, 0.5, 2, 0x606068);
  const fr = FAB.userData.frasco; fr.rotation.y = Math.sin(t * 0.7) * 0.15; },
  cam: u => ({ p: V3(-100 + lerp(1.6, 0.6, ease(u)), lerp(2.4, 1.7, ease(u)), lerp(6.0, 3.4, ease(u))), t: V3(-100, lerp(2.6, 1.5, ease(u)), 0), fov: 40 }), rot: ['SIGUE ABIERTA', T('sigue'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['sangre', 'washington', 'litros', 'humores', 'murio', 'asqueroso', 'farmaceutica', 'existiendo', 'mas'],
  placas: [[2.8, T('te') - 0.1, 'VIRGINIA · 1799']] });
