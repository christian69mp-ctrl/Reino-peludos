// Bloque 05 · N.º 6 · MERCURIO (la sífilis llega a Europa, s. XVI). Planos anclados a la voz b05_n06.
import { THREE, POSES, mezclaPose, andar, S, cam, ENV, carga, pbr, pon, caja, cil, mat, lienzo, V3, lerp, eo, ease, cl, spring, backOut, hash, tr, FONT,
  J, nuevo, recolor, bigote, set, plano, tarjeta, voz, arranca, $, humo, alReiniciar } from './comun.js';

await carga({ hdris: ['fireplace', 'misty_pines'], modelos: ['wine_barrel_01', 'painted_wooden_table', 'wooden_stool_01', 'wooden_candlestick', 'wooden_lantern_01', 'wooden_bucket_01', 'wooden_bookshelf_worn'] });

const PELO_J = J.cabeza.children.find(c => c.isGroup);
const PLATA = mat(0xdfe3e8, 0.04, 1.0), VIDRIO = new THREE.MeshPhysicalMaterial({ color: 0xf0f6f8, roughness: 0.05, transmission: 0.9, thickness: 0.02, transparent: true, opacity: 0.35 });
const MARMOL = { chaqueta: 0xf2efe8, calzon: 0xf2efe8, medias: 0xf2efe8, zapato: 0xe8e4dc, pelo: 0xeeeae2 };

// ===== TABERNA de noche (x = 0)
const TAB = new THREE.Group(); const VELAS = [];
{ const g = TAB; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), pbr('old_wood_floor', [6, 6])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  for (const [x, z, ry, w] of [[0, -5, 0, 14], [-5, 0, Math.PI / 2, 14], [5, 0, -Math.PI / 2, 14]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, 5), pbr('stone_wall_04', [4, 1.5])); p.position.set(x, 2.5, z); p.rotation.y = ry; p.receiveShadow = true; g.add(p); }
  for (let i = 0; i < 6; i++) caja(g, 0.25, 0.3, 10, mat(0x3a2414, 0.8), -4 + i * 1.6, 4.0, 0);
  pon(g, 'painted_wooden_table', 0, 0, 0.2, 1.0); for (const [x, z] of [[-0.9, 0.4], [0.9, 0.5], [0.1, 1.2]]) pon(g, 'wooden_stool_01', x, 0, z, 1.0);
  for (const [x, z] of [[-3.8, -4.2], [-2.9, -4.3], [-3.4, -3.4], [3.6, -4.0]]) pon(g, 'wine_barrel_01', x, 0, z, 1.0, hash(x) * 3);
  for (const [x, z] of [[-0.3, 0.2], [0.45, 0.1]]) { pon(g, 'wooden_candlestick', x, 0.78, z, 1.0); const ll = new THREE.Mesh(new THREE.SphereGeometry(0.02, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffc060 })); ll.scale.y = 2; ll.position.set(x, 0.98, z); g.add(ll);
    const pl = new THREE.PointLight(0xffa850, 3.5, 6, 1.6); pl.position.set(x, 1.05, z); g.add(pl); VELAS.push([ll, pl]); }
  const lin = pon(g, 'wooden_lantern_01', 2.5, 1.6, -4.7, 1.2); const pl2 = new THREE.PointLight(0xff9a40, 6, 9, 1.5); pl2.position.set(2.5, 1.9, -4.3); g.add(pl2);
  g.add(new THREE.HemisphereLight(0xffd8b0, 0x2a1a10, 0.45)); }
const JARRA = new THREE.Group(); { cil(JARRA, 0.06, 0.055, 0.15, mat(0x8a6a4a, 0.6), 0, 0, 0, 16); const es = new THREE.Mesh(new THREE.CircleGeometry(0.055, 16), mat(0xfff8e0, 0.9)); es.rotation.x = -Math.PI / 2; es.position.y = 0.076; JARRA.add(es);
  const asa = new THREE.Mesh(new THREE.TorusGeometry(0.04, 0.012, 6, 12, Math.PI), mat(0x8a6a4a, 0.6)); asa.rotation.z = -Math.PI / 2; asa.position.x = 0.06; JARRA.add(asa); } S.add(JARRA);
const CLIENTES = [0x6a2a1a, 0x2a4a6a].map((c, i) => recolor(nuevo(null, 0.76, 20 + i), { chaqueta: c, calzon: 0x3a2a1a, medias: 0x5a4a3a, zapato: 0x2a1a10, pelo: i ? 0x8a5a2a : 0x1a1a1a }));
set('taberna', TAB, { env: 'fireplace', envI: 0.35, fondo: 0x0a0604, niebla: [0x140c06, 8, 18], exp: 1.05, bloom: 0.4 });

// ===== ALCOBA por la mañana (x = 100): cama, espejo, ventana con luz, estantería con frascos
const ALC = new THREE.Group(); ALC.position.set(100, 0, 0); const FRASCOS = new THREE.Group(); ALC.add(FRASCOS);
{ const g = ALC; const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), pbr('old_wood_floor', [4, 4])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  for (const [x, z, ry] of [[0, -3.5, 0], [-3.5, 0, Math.PI / 2], [3.5, 0, -Math.PI / 2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(9, 4), pbr('white_plaster_02', [3, 1.3], { color: 0xe8dcc4 })); p.position.set(x, 2, z); p.rotation.y = ry; p.receiveShadow = true; g.add(p); }
  // cama
  caja(g, 1.3, 0.35, 2.1, mat(0x5a3a22, 0.7), -1.8, 0.3, -2.2); caja(g, 1.2, 0.16, 2.0, mat(0xf2ece0, 0.9), -1.8, 0.55, -2.2); caja(g, 1.25, 0.12, 1.3, mat(0x8a2a2a, 0.9), -1.8, 0.63, -1.85); caja(g, 0.8, 0.14, 0.35, mat(0xffffff, 0.9), -1.8, 0.7, -3.0); caja(g, 1.4, 1.1, 0.1, mat(0x5a3a22, 0.7), -1.8, 0.8, -3.3);
  // ventana con luz de mañana
  const v = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.4), new THREE.MeshBasicMaterial({ color: 0xfff4d8 })); v.position.set(1.4, 2.0, -3.48); g.add(v); caja(g, 1.3, 0.08, 0.1, mat(0x5a3a22, 0.7), 1.4, 2.0, -3.44); caja(g, 0.08, 1.5, 0.1, mat(0x5a3a22, 0.7), 1.4, 2.0, -3.44);
  const sol = new THREE.DirectionalLight(0xfff0d8, 2.4); sol.position.set(100 + 3, 5, 4); sol.target.position.set(100, 0, -1); g.add(sol); g.add(sol.target); sol.position.set(3, 5, 4); sol.target.position.set(0, 0, -1); sol.castShadow = true;
  g.add(new THREE.HemisphereLight(0xfff8ee, 0x8a7a6a, 0.9));
  // espejo de pared (marco dorado)
  const ma = mat(0xc8a040, 0.3, 1); caja(g, 0.9, 1.3, 0.06, ma, 2.2, 1.6, -3.44); const es = new THREE.Mesh(new THREE.PlaneGeometry(0.75, 1.15), mat(0xc8d4dc, 0.02, 1)); es.position.set(2.2, 1.6, -3.4); g.add(es);
  // estantería con frascos (para el plano final)
  pon(g, 'wooden_bookshelf_worn', -3.3, 0, 0.8, 1.0, Math.PI / 2);
  for (let i = 0; i < 26; i++) { const f = new THREE.Group(); const h = 0.12 + hash(i) * 0.1; const b = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.05, h, 12), VIDRIO); f.add(b); const l = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.045, h * 0.6, 12), PLATA); l.position.y = -h * 0.2; f.add(l);
    const a = i / 26 * Math.PI * 2; f.position.set(Math.cos(a) * (0.9 + hash(i + 3) * 0.4), h / 2 + (i % 3 === 0 ? 0.6 : 0), Math.sin(a) * (0.9 + hash(i + 3) * 0.4) + 0.8); FRASCOS.add(f); }
  caja(FRASCOS, 0.5, 0.6, 0.5, mat(0x5a3a22, 0.7), 1.0, 0.3, 0.8); caja(FRASCOS, 0.5, 0.6, 0.5, mat(0x5a3a22, 0.7), -1.0, 0.3, 1.2); caja(FRASCOS, 0.5, 0.6, 0.5, mat(0x5a3a22, 0.7), 0.4, 0.3, -0.3);
}
set('alcoba', ALC, { env: 'misty_pines', envI: 0.5, fondo: 0xe8dcc4, exp: 1.0, bloom: 0.2 });

// ===== MESA de primeros planos (x = -100): frasco de mercurio, termómetro, pomada, píldora, diente y plato de estaño, placa de Petri
const MESA = new THREE.Group(); MESA.position.set(-100, 0, 0); const O = {};
{ const g = MESA; const tab = caja(g, 3, 0.08, 1.6, pbr('worn_planks', [2, 1]), 0, 0.9, 0); g.add(new THREE.HemisphereLight(0xfff0e0, 0x3a2a1a, 0.5));
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), pbr('stone_wall_04', [3, 1.5], { color: 0x8a7a6a })); fondo.position.set(0, 2, -1.2); g.add(fondo);
  const sp = new THREE.SpotLight(0xfff0d8, 11, 6, 0.6, 0.5, 1.4); sp.position.set(0.8, 2.8, 1.2); sp.target.position.set(0, 0.95, 0); sp.castShadow = true; g.add(sp, sp.target); O.sp = sp;
  // frasco de mercurio con reflejo
  O.frasco = new THREE.Group(); O.frasco.position.set(-0.9, 0.94, 0); g.add(O.frasco); const fb = new THREE.Mesh(new THREE.SphereGeometry(0.16, 32, 24), VIDRIO); fb.position.y = 0.16; O.frasco.add(fb);
  const cu = cil(O.frasco, 0.05, 0.06, 0.16, VIDRIO, 0, 0.36, 0, 16); const ta = cil(O.frasco, 0.055, 0.055, 0.05, mat(0x6a4a2a, 0.8), 0, 0.45, 0, 16);
  const hg = new THREE.Mesh(new THREE.SphereGeometry(0.145, 32, 24, 0, Math.PI * 2, Math.PI * 0.42, Math.PI * 0.58), PLATA); hg.position.y = 0.16; O.frasco.add(hg);
  const et = lienzo(0.16, 0.09, 256); et.x.fillStyle = '#efe2c0'; et.x.fillRect(0, 0, 256, 144); et.x.fillStyle = '#2a1a0a'; et.x.font = `900 100px serif`; et.x.textAlign = 'center'; et.x.fillText('Hg', 128, 108); et.t.needsUpdate = true; et.m.position.set(0, 0.17, 0.162); O.frasco.add(et.m);
  O.gotas = []; for (let i = 0; i < 7; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.012 + hash(i) * 0.02, 16, 12), PLATA); d.scale.y = 0.6; g.add(d); O.gotas.push(d); }
  // termómetro
  O.termo = new THREE.Group(); O.termo.position.set(0, 0.96, 0.1); O.termo.rotation.z = Math.PI / 2; g.add(O.termo); cil(O.termo, 0.02, 0.02, 0.7, VIDRIO, 0, 0, 0, 12);
  const bu = new THREE.Mesh(new THREE.SphereGeometry(0.03, 16, 12), PLATA); bu.position.y = -0.36; O.termo.add(bu); const co = cil(O.termo, 0.007, 0.007, 0.4, PLATA, 0, -0.16, 0, 8); O.columna = co;
  for (let i = 0; i < 12; i++) caja(O.termo, 0.03, 0.003, 0.003, mat(0x222222, 0.5), 0.02, -0.3 + i * 0.05, 0.015);
  // tarro de pomada y píldora
  O.tarro = new THREE.Group(); O.tarro.position.set(0.9, 0.94, -0.1); g.add(O.tarro); cil(O.tarro, 0.12, 0.12, 0.12, mat(0x8a8070, 0.4, 0.2), 0, 0.06, 0, 24); const po = new THREE.Mesh(new THREE.SphereGeometry(0.11, 24, 12, 0, Math.PI * 2, 0, 1.1), mat(0xc8ccd0, 0.2, 0.9)); po.position.y = 0.08; O.tarro.add(po);
  O.pild = new THREE.Mesh(new THREE.SphereGeometry(0.03, 20, 14), PLATA); O.pild.position.set(0.5, 0.97, 0.3); g.add(O.pild);
  // plato de estaño para el diente
  O.plato = new THREE.Group(); O.plato.position.set(0.3, 0.94, 0.25); g.add(O.plato); const pl = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.17, 0.03, 40), mat(0xa8aaa8, 0.35, 0.9)); pl.position.y = 0.015; O.plato.add(pl);
  O.diente = new THREE.Group(); const d1 = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.06, 0.04), mat(0xfaf8f0, 0.3)); d1.position.y = 0.03; O.diente.add(d1);
  for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.ConeGeometry(0.014, 0.05, 6), mat(0xfaf8f0, 0.3)); r.rotation.x = Math.PI; r.position.set(s * 0.013, -0.02, 0); O.diente.add(r); } g.add(O.diente);
  // placa de Petri con moho que brilla y microbios que huyen
  O.petri = new THREE.Group(); O.petri.position.set(-0.2, 0.94, -0.2); g.add(O.petri); const pd = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.03, 40, 1, true), VIDRIO); pd.position.y = 0.015; O.petri.add(pd);
  const ag = new THREE.Mesh(new THREE.CircleGeometry(0.195, 40), mat(0xe8d8a0, 0.6)); ag.rotation.x = -Math.PI / 2; ag.position.y = 0.01; O.petri.add(ag);
  O.moho = new THREE.Mesh(new THREE.CircleGeometry(0.1, 40), new THREE.MeshStandardMaterial({ color: 0x5ab84a, emissive: 0x3ac03a, emissiveIntensity: 0.8, roughness: 0.8 })); O.moho.rotation.x = -Math.PI / 2; O.moho.position.y = 0.014; O.petri.add(O.moho);
  O.microbios = []; for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.008, 0.018, 4, 8), mat(0x9a3aa8, 0.5)); m.rotation.z = Math.PI / 2; O.petri.add(m); O.microbios.push([m, i / 9 * Math.PI * 2]); }
  for (const k of ['frasco', 'termo', 'tarro', 'pild', 'plato', 'diente', 'petri']) O[k].visible = false;
}
const solo = (...ks) => { for (const k of ['frasco', 'termo', 'tarro', 'pild', 'plato', 'diente', 'petri']) O[k].visible = ks.includes(k); O.gotas.forEach(d => d.visible = ks.includes('gotas')); };
set('mesa', MESA, { env: 'fireplace', envI: 0.6, fondo: 0x1a120a, exp: 1.0, bloom: 0.3 });

// ===== CAJA DE VAPOR (x = -200)
const VAP = new THREE.Group(); VAP.position.set(-200, 0, 0);
{ const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), pbr('old_wood_floor', [3, 3])); suelo.rotation.x = -Math.PI / 2; VAP.add(suelo); const madera = mat(0x7a5232, 0.75);
  caja(VAP, 0.75, 1.2, 0.75, madera, 0, 0.6, 0); for (const y of [0.25, 0.6, 0.95]) caja(VAP, 0.77, 0.04, 0.77, mat(0x3a2414, 0.6, 0.4), 0, y, 0);
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), pbr('white_plaster_02', [3, 1.5], { color: 0xc8b8a0 })); fondo.position.set(0, 2, -2); VAP.add(fondo);
  const l = new THREE.DirectionalLight(0xfff0e0, 2.2); l.position.set(2, 4, 3); VAP.add(l, l.target); VAP.add(new THREE.HemisphereLight(0xfff4ea, 0x6a5a4a, 0.8)); }
set('vapor', VAP, { env: 'fireplace', envI: 0.4, fondo: 0x2a2018, exp: 1.0, bloom: 0.2 });

// ===== GALERÍA de estatuas (x = -300): Venus y Mercurio de mármol
const GAL = new THREE.Group(); GAL.position.set(-300, 0, 0);
{ const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), pbr('marble_01', [4, 4], { color: 0x9a948a })); suelo.rotation.x = -Math.PI / 2; GAL.add(suelo);
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), mat(0x3a1a2a, 0.9)); fondo.position.set(0, 3, -3); GAL.add(fondo);
  for (const x of [-1.2, 1.2]) cil(GAL, 0.42, 0.48, 0.9, pbr('marble_01', [1, 1]), x, 0.45, -1.0, 24);
  GAL.add(new THREE.HemisphereLight(0xfff0f4, 0x2a1a20, 0.4)); for (const x of [-1.2, 1.2]) { const sp = new THREE.SpotLight(0xfff4ea, 8, 7, 0.45, 0.5, 1.2); sp.position.set(x, 4.2, 0.6); sp.target.position.set(x, 1.4, -1.0); sp.castShadow = true; GAL.add(sp, sp.target); }
  GAL.userData.rosa = new THREE.PointLight(0xff6aa8, 0, 4, 1.5); GAL.userData.rosa.position.set(-1.2, 1.9, -0.3); GAL.add(GAL.userData.rosa); }
set('galeria', GAL, { env: 'fireplace', envI: 0.2, fondo: 0x1a0a12, exp: 0.9, bloom: 0.2 });
const VENUS = recolor(nuevo(null, 0.74, 31), MARMOL), MERC = recolor(nuevo(null, 0.76, 32), MARMOL);
{ const m = mat(0xf2efe8, 0.5); const moño = new THREE.Mesh(new THREE.SphereGeometry(0.12, 16, 12), m); moño.position.set(0, 0.18, -0.24); VENUS.cabeza.add(moño);
  const casco = new THREE.Mesh(new THREE.SphereGeometry(0.33, 24, 12, 0, Math.PI * 2, 0, 1.2), m); MERC.cabeza.add(casco);
  const ala = () => { const s = new THREE.Shape(); s.moveTo(0, 0); s.quadraticCurveTo(0.12, 0.18, 0.3, 0.2); s.quadraticCurveTo(0.18, 0.06, 0.24, 0.02); s.quadraticCurveTo(0.1, 0.0, 0, 0); return new THREE.Mesh(new THREE.ShapeGeometry(s), new THREE.MeshStandardMaterial({ color: 0xf2efe8, roughness: 0.5, side: THREE.DoubleSide })); };
  for (const s of [-1, 1]) { const a = ala(); a.position.set(s * 0.3, 0.08, -0.02); a.rotation.y = s > 0 ? 0 : Math.PI; a.scale.setScalar(0.8); MERC.cabeza.add(a);
    const p = s > 0 ? MERC.pD : MERC.pI; const pie = (p.pie || p.tobillo || p.rodilla || p.cadera); if (pie) { const b = ala(); b.scale.setScalar(0.35); b.position.set(s * 0.06, -0.3, 0); b.rotation.y = s > 0 ? 0 : Math.PI; pie.add(b); } } }
const ESPOSAS = new THREE.Group(); for (const x of [0, 0.32]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.045, 0.01, 8, 20), mat(0xb8bcc0, 0.2, 1)); r.position.x = x; r.rotation.y = Math.PI / 2; ESPOSAS.add(r); }
for (let i = 0; i < 5; i++) { const e = new THREE.Mesh(new THREE.TorusGeometry(0.016, 0.005, 6, 10), mat(0xb8bcc0, 0.2, 1)); e.position.x = 0.06 + i * 0.05; e.rotation.x = i % 2 ? Math.PI / 2 : 0; ESPOSAS.add(e); } S.add(ESPOSAS);

// ---------- extras de Jager: manchas rojas, bata y lupa del médico, cubo con babas
const MANCHAS = new THREE.Group(); J.cabeza.add(MANCHAS);
for (let i = 0; i < 9; i++) { const a = -1.1 + hash(i * 3) * 2.2, b = 0.5 + hash(i * 5) * 1.1; const d = V3(Math.sin(b) * Math.sin(a), Math.cos(b), Math.sin(b) * Math.cos(a));
  if (Math.abs(d.x) < 0.25 && d.y > 0.05 && d.y < 0.45) continue; const m = new THREE.Mesh(new THREE.CircleGeometry(0.022 + hash(i) * 0.014, 12), new THREE.MeshBasicMaterial({ color: 0xc8302a, transparent: true, opacity: 0.85 }));
  m.position.copy(d.clone().multiply(V3(0.305, 0.32, 0.29))); m.lookAt(m.position.clone().multiplyScalar(2)); MANCHAS.add(m); }
const MED = bigote(recolor(nuevo(null, 0.8, 41), { chaqueta: 0x1c1c24, calzon: 0x1c1c24, medias: 0x1a1a1a, zapato: 0x111111, pelo: 0x5a5a5a }));
const LUPA = new THREE.Group(); { const ar = new THREE.Mesh(new THREE.TorusGeometry(0.08, 0.012, 8, 28), mat(0xc8a040, 0.3, 1)); LUPA.add(ar); const cr = new THREE.Mesh(new THREE.CircleGeometry(0.075, 28), VIDRIO); LUPA.add(cr);
  cil(LUPA, 0.012, 0.014, 0.16, mat(0x3a2414, 0.6), 0, -0.16, 0, 8); } S.add(LUPA);
const CUBO = pon(S, 'wooden_bucket_01', 0, 0, 0, 1.0); const NIVEL = new THREE.Mesh(new THREE.CircleGeometry(0.13, 24), mat(0xd8e8e8, 0.05, 0.2, { transparent: true, opacity: 0.85 })); NIVEL.rotation.x = -Math.PI / 2; CUBO.add(NIVEL);
alReiniciar(() => { MANCHAS.visible = false; JARRA.visible = false; LUPA.visible = false; CUBO.visible = false; ESPOSAS.visible = false; FRASCOS.visible = false; GAL.userData.rosa.intensity = 0;
  PELO_J.position.set(0, 0, 0); PELO_J.rotation.set(0, 0, 0); J.cabeza.position.y = 0.36; J.cabeza.rotation.z = 0; });

// ---- voz y tiempos
const V = await voz('b05_n06', { off: 2.6, huecos: [['sifilis', 1, 1.0], ['litros', 1, 0.5], ['casi', 1, 0.4], ['mercurio', 3, 0.6]] });
const T = V.T, Tf = V.Tf;
const velas = t => VELAS.forEach(([ll, pl], i) => { const f = 0.85 + Math.sin(t * 15 + i * 3) * 0.1 + Math.sin(t * 31 + i) * 0.05; ll.scale.y = 2 * f; pl.intensity = 3.5 * f; });
const enMano = (P, o, d = V3(0, -0.06, 0.06), lado = 'bD') => { P.root.updateMatrixWorld(true); o.position.copy(P[lado].mano.localToWorld(d)); };

plano(0, 2.6, tarjeta('6', 'MERCURIO'));
// taberna festiva de noche: Jager brinda
plano(2.6, T('la', 1), { set: 'taberna', pone: (t, u) => { velas(t); J.root.visible = true; J.root.position.set(0, 0, 0.9); J.root.rotation.y = 0.15;
  J.aplica({ ...POSES.feliz, brazoD: [1.0, 2.0 + Math.sin(t * 6) * 0.2], frenteD: 0.6, expr: 'feliz', ladeo: Math.sin(t * 4) * 0.1 }, t, 0.5); JARRA.visible = true; enMano(J, JARRA, V3(0, -0.04, 0.07)); JARRA.rotation.set(0, 0, 0);
  CLIENTES.forEach((C, i) => { C.root.visible = true; C.root.position.set(i ? 1.0 : -1.0, 0, 0.2 + i * 0.2); C.root.rotation.y = i ? -0.5 : 0.5; C.aplica({ ...POSES.feliz, brazosArriba: i, expr: 'feliz', ladeo: Math.sin(t * 5 + i) * 0.12 }, t + i); }); },
  cam: u => ({ p: V3(lerp(0.6, -0.3, u) + Math.sin(u * 9) * 0.04, 1.45 + Math.sin(u * 13) * 0.03, 3.4), t: V3(0, 1.1, 0.5), fov: 44 }) });
// a la mañana siguiente: manchas rojas ante el espejo
plano(T('la', 1), T('y', 2), { set: 'alcoba', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(100 + 2.2, 0, -2.4); J.root.rotation.y = Math.PI; MANCHAS.visible = true;
  const k = cl((tb - T('sifilis')) / 0.3); J.aplica(k > 0 ? { ...POSES.manosCabeza, expr: 'miedo', golpes: [T('sifilis') + 0.1] } : { ...POSES.normal, expr: 'duda' }, t, 0.5); },
  cam: u => ({ p: V3(100 + 1.9, 1.65, lerp(-3.3, -3.25, u)), t: V3(100 + 2.2, 1.5, -2.4), fov: 58 }), rot: ['SÍFILIS', T('sifilis'), T('y', 2), 'rojo'] });
// «¿Y la cura? Mercurio.» el frasco refleja la cara
plano(T('y', 2), T('si'), { set: 'mesa', pone: (t, u) => { solo('frasco'); O.frasco.rotation.y = Math.sin(t) * 0.2; },
  cam: u => ({ p: V3(-100 - 0.9 + lerp(0.25, 0.1, u), 1.15, lerp(0.75, 0.6, eo(u))), t: V3(-100 - 0.9, 1.12, 0), fov: 40 }), rot: ['Hg', T('mercurio', 1), T('si'), 'am'] });
// metal líquido de los termómetros: gotas que ruedan junto al termómetro
plano(T('si'), T('te', 1), { set: 'mesa', pone: (t, u) => { solo('termo', 'gotas'); O.columna.scale.y = 0.6 + u * 0.4; O.columna.position.y = -0.36 + 0.2 * O.columna.scale.y;
  O.gotas.forEach((d, i) => d.position.set(-0.35 + i * 0.09 + Math.sin(t * 2 + i) * 0.02 + u * 0.12, 0.952, 0.3 + Math.cos(i * 2) * 0.06)); },
  cam: u => ({ p: V3(-100 + lerp(-0.1, 0.1, u), 1.3, 0.9), t: V3(-100, 0.97, 0.2), fov: 38 }) });
// UNTA · TRAGA · RESPIRA
plano(T('te', 1), T('te', 2), { set: 'mesa', pone: (t, u) => { solo('tarro'); J.root.visible = true; J.root.position.set(-100 + 0.4, 0, 0.75); J.root.rotation.y = -0.4;
  J.aplica({ brazoD: [0.9, 1.2 + Math.sin(t * 10) * 0.15], frenteD: 1.4, brazoI: [0.6, 1.0], frenteI: 0.3, expr: 'asco' }, t); },
  cam: u => ({ p: V3(-100 + 0.9, 1.65, 2.8), t: V3(-100 + 0.5, 1.25, 0.4), fov: 42 }), rot: ['UNTA', T('te', 1), T('te', 2)] });
plano(T('te', 2), T('o'), { set: 'mesa', pone: (t, u) => { solo('pild'); J.root.visible = true; J.root.position.set(-100 + 0.4, 0, 0.75); J.root.rotation.y = -0.2;
  const k = eo(cl(u / 0.6)); J.aplica({ brazoD: [lerp(0.5, 0.9, k), lerp(0.8, 2.3, k)], frenteD: 1.3, expr: k > 0.9 ? 'asco' : 'duda' }, t); O.pild.visible = true; enMano(J, O.pild, V3(0, -0.06, 0.06)); },
  cam: u => ({ p: V3(-100 + 0.5, 1.6, lerp(2.6, 2.4, eo(u))), t: V3(-100 + 0.4, 1.45, 0.75), fov: 36 }), rot: ['TRAGA', T('te', 2), T('o')] });
plano(T('o'), T('como'), { set: 'vapor', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(-200, -0.08, 0); J.root.rotation.y = 0; J.aplica({ ...POSES.normal, expr: 'agotado', ladeo: Math.sin(t * 2) * 0.06 }, t);
  for (const s of [-1, 1]) humo(V3(-200 + s * 0.3, 1.15, 0.2), V3(s * 0.1, 0.5, 0.1), tb, 14, 1.2, 0.18, 0.55, s + 4, 0xf4f4f4); },
  cam: u => ({ p: V3(-200 + 0.3, 1.5, lerp(2.4, 2.1, u)), t: V3(-200, 1.15, 0), fov: 40 }), rot: ['RESPIRA', T('vapor'), T('como')] });
// médico con lupa examina la boca de Jager
plano(T('como'), T('cuando'), { set: 'alcoba', pone: (t, u) => { J.root.visible = true; J.root.position.set(100 + 0.2, 0, 0); J.root.rotation.y = 1.08; MANCHAS.visible = true; J.aplica({ ...POSES.normal, expr: 'sorpresa', cabezaX: -0.2 }, t, 0.9);
  MED.root.visible = true; MED.root.position.set(100 + 1.05, 0, 0.45); MED.root.rotation.y = -2.08; MED.aplica({ brazoD: [1.1, 0.8], frenteD: 1.0, brazoI: [0.3, 0.6], inclina: 0.25, expr: 'duda' }, t);
  LUPA.visible = true; enMano(MED, LUPA, V3(0, -0.1, 0.06)); LUPA.lookAt(J.cabeza.getWorldPosition(V3())); },
  cam: u => ({ p: V3(100 + 0.65, 1.55, lerp(2.5, 2.2, eo(u))), t: V3(100 + 0.6, 1.4, 0.2), fov: 40 }), rot: ['¿FUNCIONA?', T('funcionaba'), T('cuando')] });
// babas: un cubo bajo la barbilla que se llena; contador de litros
plano(T('cuando'), T('luego'), { set: 'alcoba', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(100, 0, 0); J.root.rotation.y = 0; MANCHAS.visible = true; J.aplica({ ...POSES.agotado, expr: 'agotado', inclina: 0.25 }, t, 0.4);
  CUBO.visible = true; CUBO.position.set(100, 0, 0.35); const k = cl((tb - T('babear')) / (T('luego') - T('babear'))); NIVEL.position.y = 0.05 + k * 0.28; NIVEL.scale.setScalar(1 + k * 0.15);
  const n = Math.round(k * 9); $('cont').textContent = `${n} L`; $('cont').style.opacity = tb > T('babear') ? 1 : 0;
  if (tb > T('babear')) humo(V3(100, 1.15, 0.3), V3(0, -1.2, 0), tb, 10, 0.4, 0.02, 0.6, 6, 0xe8f4f4); },
  cam: u => ({ p: V3(100 + 0.6, 1.35, 2.7), t: V3(100, 0.95, 0.2), fov: 44 }), rot: ['LITROS', T('litros'), T('luego'), 'am'] });
// cae un diente en el plato de estaño
plano(T('luego'), T('pelo') - 0.3, { set: 'mesa', pone: (t, u, tb) => { solo('plato', 'diente'); const k = cl((tb - T('dientes')) / 0.3); const r = tb > T('dientes') + 0.3 ? Math.abs(Math.sin((tb - T('dientes') - 0.3) * 16)) * 0.03 * Math.max(0, 1 - (tb - T('dientes') - 0.3) * 2.5) : 0;
  O.diente.position.set(0.3, lerp(1.6, 0.975, k * k) + r, 0.25); O.diente.rotation.z = k * 2 + r * 6; },
  cam: u => ({ p: V3(-100 + 0.75, 1.45, 1.2), t: V3(-100 + 0.3, 1.1, 0.25), fov: 22 }) });
// el flequillo cae en bloque
plano(T('pelo') - 0.3, T('y', 3), { set: 'alcoba', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(100, 0, 0); J.root.rotation.y = 0; MANCHAS.visible = true; const k = cl((tb - T('pelo')) / 0.45);
  J.aplica({ ...POSES.normal, expr: k > 0.8 ? 'triste' : 'agotado', mirar: 0 }, t, 0.5); PELO_J.position.set(0, -k * k * 1.3, k * 0.25); PELO_J.rotation.x = k * 0.8; },
  cam: u => ({ p: V3(100, 1.45, 1.9), t: V3(100, 1.15, 0), fov: 40 }), rot: ['− PELO', T('pelo') + 0.2, T('y', 3)] });
// «…y, a veces, la cabeza»: la cabeza se tambalea
plano(T('y', 3), T('no', 1), { set: 'alcoba', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(100, 0, 0); J.root.rotation.y = 0; MANCHAS.visible = true; PELO_J.visible = false;
  const k = cl((tb - T('cabeza')) / 0.25); J.aplica({ ...POSES.miedo, expr: 'miedo' }, t, 0.4); J.cabeza.position.y = 0.36 + k * 0.12 + Math.abs(Math.sin(tb * 12)) * 0.03 * k; J.cabeza.rotation.z = Math.sin(tb * 10) * 0.35 * k; },
  cam: u => ({ p: V3(100, 1.6, lerp(2.5, 2.2, eo(u))), t: V3(100, 1.45, 0), fov: 40 }), rot: ['¿LA CABEZA?', T('cabeza'), T('no', 1), 'rojo'] });
// «No literalmente. Bueno, a veces casi.» Jager se recoloca la cabeza
plano(T('no', 1), T('habia'), { set: 'alcoba', pone: (t, u, tb) => { J.root.visible = true; J.root.position.set(100, 0, 0); J.root.rotation.y = 0; MANCHAS.visible = true; PELO_J.visible = false;
  const k = cl((tb - T('casi')) / 0.3); J.aplica({ brazoI: [1.2, 1.9], brazoD: [1.2, 1.9], frenteI: 1.5, frenteD: 1.5, expr: k > 0 ? 'duda' : 'normal', mirar: 0 }, t, 0.6); J.cabeza.rotation.z = Math.sin(tb * 7) * 0.08 * k; J.cabeza.position.y = 0.36 + k * 0.05; },
  cam: u => ({ p: V3(100, 1.6, lerp(2.2, 2.0, eo(u))), t: V3(100, 1.5, 0), fov: 38 }), rot: ['CASI', T('casi'), T('habia'), 'am'] });
alReiniciar(() => { PELO_J.visible = true; });
// «Una noche con Venus…» la estatua guiña un ojo
plano(T('habia'), T('y', 4), { set: 'galeria', pone: (t, u, tb) => { VENUS.root.visible = true; VENUS.root.position.set(-300 - 1.2, 0.9, -1.0); VENUS.root.rotation.y = 0.3; const g = tb > T('venus') && tb < T('venus') + 0.35;
  VENUS.aplica({ brazoD: [0.4, 2.0], frenteD: 1.6, brazoI: [0.3, 0.2], ladeo: 0.15, expr: g ? 'dormido' : 'feliz', mirar: 0 }, t, 0); GAL.userData.rosa.intensity = tb > T('venus') ? 0.35 : 0; },
  cam: u => ({ p: V3(-300 - 1.0, 2.0, lerp(1.8, 1.5, eo(u))), t: V3(-300 - 1.2, 1.95, -1.0), fov: 38 }), rot: ['1 NOCHE: VENUS', T('noche'), T('y', 4)] });
// «…y toda la vida con Mercurio»: Mercurio esposa a Jager (clic)
plano(T('y', 4), T('y', 5), { set: 'galeria', pone: (t, u, tb) => { MERC.root.visible = true; MERC.root.position.set(-300 + 1.2, 0.9, -1.0); MERC.root.rotation.y = -0.4; MERC.aplica({ brazoI: [0.9, 0.5], frenteI: 0.4, brazoD: [0.3, 0.2], expr: 'enfado', mirar: 0 }, t, 0);
  J.root.visible = true; J.root.position.set(-300 + 0.45, 0, -0.5); J.root.rotation.y = 0.5; J.aplica({ ...POSES.normal, brazoD: [0.7, 0.8], frenteD: 0.3, expr: tb > Tf('mercurio', 3) ? 'miedo' : 'duda', golpes: [Tf('mercurio', 3)] }, t);
  ESPOSAS.visible = tb > Tf('mercurio', 3) - 0.1; J.root.updateMatrixWorld(true); MERC.root.updateMatrixWorld(true); const a = J.bD.mano.getWorldPosition(V3()), b = MERC.bI.mano.getWorldPosition(V3());
  ESPOSAS.position.copy(a); ESPOSAS.lookAt(b); ESPOSAS.rotateY(-Math.PI / 2); ESPOSAS.scale.set(a.distanceTo(b) / 0.32, 1, 1); },
  cam: u => ({ p: V3(-300 + 0.8, 1.5, lerp(3.2, 2.9, eo(u))), t: V3(-300 + 0.85, 1.55, -0.7), fov: 48 }), rot: ['TODA LA VIDA: MERCURIO', T('vida'), T('y', 5), 'am'] });
// ⟂ «Y no es una cosa medieval…»: zoom hacia atrás, Jager desdentado entre frascos
plano(T('y', 5), T('llego'), { set: 'alcoba', pone: (t, u) => { J.root.visible = true; J.root.position.set(100, 0, 0.8); J.root.rotation.y = 0; MANCHAS.visible = true; PELO_J.visible = false; FRASCOS.visible = true;
  J.aplica({ ...POSES.cansado, expr: 'agotado', mirar: 0 }, t, 0.6); },
  cam: u => ({ p: V3(100, 1.45, lerp(2.0, 3.6, ease(u))), t: V3(100, 1.1, 0.8), fov: 42 }), rot: ['HASTA LOS AÑOS 40', T('hasta'), T('llego'), 'am'] });
// penicilina: el moho crece y brilla; los microbios huyen
plano(T('llego'), V.fin + 0.8, { set: 'mesa', pone: (t, u, tb) => { solo('petri'); const k = eo(cl((tb - T('penicilina')) / 1.2)); O.moho.scale.setScalar(0.4 + k * 1.5); O.moho.material.emissiveIntensity = 0.2 + k * 0.4;
  O.microbios.forEach(([m, a]) => { const r = 0.1 + k * 0.08 + 0.02 * Math.sin(t * 3 + a); m.position.set(Math.cos(a + t * 0.3) * Math.min(r, 0.19), 0.02, Math.sin(a + t * 0.3) * Math.min(r, 0.19)); m.visible = r < 0.185; }); },
  cam: u => ({ p: V3(-100 - 0.2, lerp(1.65, 1.5, u), lerp(0.55, 0.45, u)), t: V3(-100 - 0.2, 0.95, -0.2), fov: 36 }), rot: ['PENICILINA ✔', T('penicilina'), V.fin + 0.8, 'am'] });

await arranca({ V, clave: ['sifilis', 'mercurio', 'termometros', 'vapor', 'babear', 'litros', 'dientes', 'pelo', 'cabeza', 'venus', 'penicilina', 'cuarenta'],
  placas: [[2.8, T('la', 1) - 0.1, 'EUROPA · S. XVI']] });
