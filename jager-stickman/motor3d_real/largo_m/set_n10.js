// Decorados del n.º 10 (Virginia, 1799) para el vídeo largo, sacados de decorados_n10.js (mismo diseño ya revisado).
import { THREE, Jager, POSES, S, R, ENV, MOD, pbr, pon, caja, cil, mat, hash, V3, recolor, sinPelo, J, reparto, alReiniciar } from './comun.js';
export const N10_HDRIS = ['horn-koppe_snow', 'fireplace'];
export const N10_MODELOS = ['wooden_candlestick', 'brass_pot_01', 'ceramic_pot', 'fancy_picture_frame_01', 'mantel_clock_01', 'painted_wooden_chair_01', 'painted_wooden_table', 'wooden_bucket_01', 'wooden_lantern_01', 'dead_tree_trunk'];
export async function montaN10() {
const G = { casa: new THREE.Group(), cuarto: new THREE.Group() }; 

// ===== EXTERIOR: casa colonial georgiana nevada al atardecer (genérica, no una réplica)
const LUCES_CASA = [];
{
  const g = G.casa;
  const nieve = new THREE.Mesh(new THREE.PlaneGeometry(120, 120, 60, 60), pbr('snow_02', [24, 24], { color: 0xf4f6fa }));
  { const p = nieve.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, (hash(i) - 0.5) * 0.08 + Math.sin(p.getX(i) * 0.3) * Math.cos(p.getY(i) * 0.25) * 0.25 * Math.min(1, Math.hypot(p.getX(i), p.getY(i) + 6) / 14)); nieve.geometry.computeVertexNormals(); }
  nieve.rotation.x = -Math.PI / 2; nieve.receiveShadow = true; g.add(nieve);
  const tabla = mat(0xeeeae0, 0.8), teja = mat(0x5a2a22, 0.85), marco = mat(0xf8f6f0, 0.6), verde = mat(0x1f3a2a, 0.7);
  const cuerpo = caja(g, 12, 6, 6, tabla, 0, 3, -8);
  // tablas horizontales (relieve)
  for (let y = 0.3; y < 6; y += 0.32) caja(g, 12.04, 0.04, 0.02, mat(0xd8d2c6, 0.9), 0, y, -4.99);
  // tejado a cuatro aguas y nieve encima
  const tej = new THREE.Mesh(new THREE.ConeGeometry(9, 3, 4, 1), teja); tej.scale.set(1, 1, 0.55); tej.rotation.y = Math.PI / 4; tej.position.set(0, 7.5, -8); tej.castShadow = true; g.add(tej);
  const tejN = new THREE.Mesh(new THREE.ConeGeometry(9.05, 3, 4, 1, true), mat(0xf6f8fc, 0.9)); tejN.scale.set(1, 0.55, 0.55); tejN.rotation.y = Math.PI / 4; tejN.position.set(0, 8.2, -8); g.add(tejN);
  for (const x of [-3.5, 3.5]) { caja(g, 0.9, 2.6, 0.9, mat(0x8a3a2a, 0.9), x, 9, -8); caja(g, 1.0, 0.15, 1.0, mat(0xf6f8fc, 0.9), x, 10.35, -8); }
  // cúpula pequeña
  caja(g, 1.4, 1.2, 1.4, tabla, 0, 9.4, -8); const cup = new THREE.Mesh(new THREE.ConeGeometry(1.1, 1.0, 8), verde); cup.position.set(0, 10.5, -8); g.add(cup);
  // ventanas con luz cálida + contraventanas verdes
  const vidrio = new THREE.MeshStandardMaterial({ color: 0x331a08, emissive: 0xffb060, emissiveIntensity: 1.4, roughness: 0.3 });
  for (const y of [1.8, 4.4]) for (const x of [-4.6, -2.3, 2.3, 4.6]) {
    caja(g, 1.1, 1.6, 0.08, marco, x, y, -4.95); caja(g, 0.9, 1.4, 0.05, vidrio, x, y, -4.9);
    caja(g, 0.04, 1.4, 0.06, marco, x, y, -4.86); caja(g, 0.9, 0.04, 0.06, marco, x, y, -4.86);
    for (const s of [-1, 1]) caja(g, 0.45, 1.6, 0.06, verde, x + s * 0.8, y, -4.92);
    caja(g, 1.2, 0.08, 0.25, mat(0xf6f8fc, 0.9), x, y - 0.86, -4.85);           // nieve en el alféizar
  }
  // puerta y porche con columnas
  caja(g, 1.4, 2.4, 0.1, mat(0x3a1e12, 0.6), 0, 1.2, -4.94); caja(g, 1.0, 0.4, 0.05, vidrio, 0, 2.6, -4.9);
  caja(g, 4.6, 0.25, 2.4, marco, 0, 0.12, -3.8); caja(g, 4.8, 0.25, 2.6, marco, 0, 3.4, -3.8); caja(g, 4.9, 0.12, 2.7, mat(0xf6f8fc, 0.9), 0, 3.58, -3.8);
  for (const x of [-2.1, -0.7, 0.7, 2.1]) cil(g, 0.13, 0.15, 3.1, marco, x, 1.8, -2.7, 18);
  const farol = pon(g, 'wooden_lantern_01', 1.1, 2.3, -4.75, 1.1); const lf = new THREE.PointLight(0xffa850, 6, 8, 1.6); lf.position.set(1.1, 2.4, -4.4); g.add(lf); LUCES_CASA.push(lf);
  const li = new THREE.PointLight(0xffa850, 10, 10, 1.6); li.position.set(0, 2.5, -3.0); g.add(li); LUCES_CASA.push(li);
  // valla de madera, pinos y un sendero pisado
  const valla = mat(0xe8e4da, 0.8);
  for (let x = -16; x <= 16; x += 0.6) { if (Math.abs(x) < 1.5) continue; caja(g, 0.09, 1.0 + (Math.abs(x * 10) % 2) * 0.05, 0.05, valla, x, 0.5, 4); const c = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.14, 4), mat(0xf6f8fc, 0.9)); c.position.set(x, 1.05, 4); g.add(c); }
  for (const s of [-1, 1]) for (const yy of [0.35, 0.8]) caja(g, 14.4, 0.07, 0.04, valla, s * 8.75, yy, 4.03);
  const pino = (x, z, k) => { const tr = cil(g, 0.12 * k, 0.18 * k, 1.2 * k, mat(0x3a2618, 0.9), x, 0.6 * k, z, 8); for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry((1.7 - i * 0.35) * k, 1.6 * k, 9), mat(0x1c3426, 0.9)); c.position.set(x, (1.6 + i * 0.85) * k, z); c.castShadow = true; g.add(c);
    const n = new THREE.Mesh(new THREE.ConeGeometry((1.55 - i * 0.35) * k, 0.5 * k, 9), mat(0xf4f6fa, 0.9)); n.position.set(x, (2.15 + i * 0.85) * k, z); g.add(n); } };
  for (const [x, z, k] of [[-10, -6, 1.6], [-13, -2, 1.2], [10.5, -5, 1.5], [13.5, -1, 1.1], [-20, -14, 2.2], [19, -13, 2.0], [-7, -20, 2.4], [6, -22, 2.6], [-26, -4, 1.8], [25, -6, 1.7]]) pino(x, z, k);
  const senda = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 9), mat(0xc8ccd6, 1)); senda.rotation.x = -Math.PI / 2; senda.position.set(0, 0.02, 0.5); g.add(senda);
  pon(g, 'dead_tree_trunk', 6.5, 0, 2.2, 1.1, 0.6);
}
// copos (deterministas en función de t)
const COPOS = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ color: 0xffffff, size: 0.05, transparent: true, opacity: 0.85, depthWrite: false }));
{ const n = 2500, a = new Float32Array(n * 3); COPOS.geometry.setAttribute('position', new THREE.BufferAttribute(a, 3)); COPOS.userData.n = n; } S.add(COPOS);
function nieva(t, centro) { const a = COPOS.geometry.attributes.position.array; for (let i = 0; i < COPOS.userData.n; i++) { const f = (t * (0.08 + hash(i) * 0.05) + hash(i + 1)) % 1;
  a[i * 3] = centro.x + (hash(i + 2) - 0.5) * 24 + Math.sin(t * 0.8 + i) * 0.3; a[i * 3 + 1] = 9 * (1 - f); a[i * 3 + 2] = centro.z + (hash(i + 3) - 0.5) * 20; } COPOS.geometry.attributes.position.needsUpdate = true; }

// ===== INTERIOR: dormitorio de 1799 (paredes de yeso, suelo de tablas, cama con dosel, chimenea, ventana nevada)
const OFF = 100; const LUZ_VELA = []; const PROPS = {};
const cielo = new THREE.HemisphereLight(0xb8c8e8, 0x3a2a1a, 0); S.add(cielo);
{
  const g = G.cuarto; g.position.x = OFF;
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(9, 8), pbr('old_wood_floor', [3, 3], { color: 0xb89a7a })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('white_plaster_02', [3, 1.2], { color: 0xe8e0d0 });
  const pared = (w, x, z, ry) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, 3.4), yeso); m.position.set(x, 1.7, z); m.rotation.y = ry; m.receiveShadow = true; g.add(m); return m; };
  pared(9, 0, -4, 0); pared(8, -4.5, 0, Math.PI / 2); pared(8, 4.5, 0, -Math.PI / 2);
  const zocalo = mat(0x5a3a26, 0.6); caja(g, 9, 0.22, 0.04, zocalo, 0, 0.11, -3.98); caja(g, 0.04, 0.22, 8, zocalo, -4.48, 0.11, 0);
  caja(g, 9, 0.08, 0.06, zocalo, 0, 1.0, -3.97);   // moldura media altura
  const techo = new THREE.Mesh(new THREE.PlaneGeometry(9, 8), mat(0xe2dccf, 0.95)); techo.rotation.x = Math.PI / 2; techo.position.y = 3.4; g.add(techo);
  for (let x = -4; x <= 4; x += 1.1) caja(g, 0.18, 0.2, 8, mat(0x4a3020, 0.8), x, 3.3, 0);   // vigas
  // cama con dosel: cuatro postes, colchón, sábanas, almohadas, cortinas
  const nogal = mat(0x4a2c18, 0.55), tela = mat(0xf2efe6, 0.95), cort = mat(0x7a2a2e, 0.9);
  const cama = new THREE.Group(); cama.position.set(-1.2, 0, -2.6); g.add(cama); PROPS.cama = cama;
  caja(cama, 1.9, 0.35, 2.2, nogal, 0, 0.35, 0); caja(cama, 1.8, 0.28, 2.1, tela, 0, 0.66, 0);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) cil(cama, 0.05, 0.06, 2.4, nogal, sx * 0.92, 1.2, sz * 1.07, 10);
  caja(cama, 1.95, 0.12, 2.25, nogal, 0, 2.42, 0); caja(cama, 1.9, 0.9, 0.06, nogal, 0, 1.0, -1.07);
  for (const sx of [-1, 1]) { const c = caja(cama, 0.08, 1.9, 0.5, cort, sx * 0.95, 1.45, -0.8); c.scale.z = 1; }
  caja(cama, 2.0, 0.35, 0.06, cort, 0, 2.2, 1.1);
  for (const x of [-0.45, 0.45]) { const a = new THREE.Mesh(new THREE.SphereGeometry(0.28, 16, 10), tela); a.scale.set(1.2, 0.45, 0.8); a.position.set(x, 0.86, -0.78); g.add(a); a.position.add(cama.position); }
  const manta = caja(cama, 1.86, 0.3, 1.25, mat(0xb8a27a, 0.95), 0, 0.93, 0.45); PROPS.manta = manta;
  // mesilla con vela, cuencos de latón y jarras
  const mes = pon(g, 'painted_wooden_table', 0.9, 0, -2.6, 0.55, 0); PROPS.mesilla = mes;
  const vela = pon(g, 'wooden_candlestick', 0.75, new THREE.Box3().setFromObject(mes).max.y, -2.7, 1.0); PROPS.vela = vela;
  const bb = new THREE.Box3().setFromObject(vela); const llama = new THREE.Mesh(new THREE.SphereGeometry(0.009, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffc860 })); llama.scale.y = 2.2; llama.position.set(0.75, bb.max.y + 0.006, -2.7); PROPS.mecha = bb.max.y; g.add(llama); PROPS.llama = llama;
  const lv = new THREE.PointLight(0xffa040, 2.5, 6, 1.5); lv.position.set(0.75, bb.max.y + 0.08, -2.6); lv.castShadow = true; lv.shadow.mapSize.set(1024, 1024); g.add(lv); LUZ_VELA.push(lv);
  const mb = new THREE.Box3().setFromObject(mes); PROPS.mesaY = mb.max.y;
  const perfil = [[0, 0], [0.05, 0], [0.075, 0.01], [0.095, 0.04], [0.105, 0.075], [0.098, 0.078], [0.088, 0.045], [0.07, 0.02], [0, 0.015]].map(([x, y]) => new THREE.Vector2(x, y));
  PROPS.cuencos = [0, 1, 2].map(i => { const c = new THREE.Mesh(new THREE.LatheGeometry(perfil, 32), mat(0xd8a850, 0.28, 1, { side: THREE.DoubleSide })); c.position.set(0.98 + i * 0.24, mb.max.y, -2.55 + (i % 2) * 0.05); c.castShadow = c.receiveShadow = true; g.add(c); return c; });
  // los 4 humores: jarras de barro sobre una cómoda, con etiquetas de color
  const comoda = caja(g, 1.8, 0.9, 0.6, nogal, 3.2, 0.45, -3.55);
  PROPS.jarras = [0xb01818, 0xd8d8c8, 0xd8b820, 0x1a1a1a].map((c, i) => { const j = pon(g, 'ceramic_pot', 2.6 + i * 0.4, 0.9, -3.55, 0.55); const et = caja(g, 0.16, 0.08, 0.01, mat(c, 0.6), 2.6 + i * 0.4, 1.05, -3.36); return j; });
  // chimenea con fuego
  const piedra = pbr('stone_wall_04', [1.2, 1], { color: 0xb0a898 });
  caja(g, 0.5, 1.4, 1.8, piedra, -4.25, 0.7, 0.6); caja(g, 0.55, 0.12, 2.0, nogal, -4.2, 1.45, 0.6);
  const hueco = caja(g, 0.1, 0.8, 1.0, mat(0x0a0604, 1), -4.0, 0.4, 0.6);
  const fuego = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.5, 8), new THREE.MeshBasicMaterial({ color: 0xff8a2a })); fuego.position.set(-3.95, 0.3, 0.6); g.add(fuego); PROPS.fuego = fuego;
  const lf = new THREE.PointLight(0xff7a2a, 5, 7, 1.5); lf.position.set(-3.6, 0.5, 0.6); g.add(lf); LUZ_VELA.push(lf);
  pon(g, 'mantel_clock_01', -4.2, 1.51, 0.6, 1.4, Math.PI / 2);
  // retrato al óleo (marco dorado) sobre la chimenea: se pinta el lienzo
  const cuadro = new THREE.Group(); cuadro.position.set(-4.44, 2.3, 0.6); cuadro.rotation.y = Math.PI / 2; g.add(cuadro); PROPS.cuadro = cuadro;
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 640; const cx = cv.getContext('2d');
  const gr = cx.createRadialGradient(256, 280, 40, 256, 320, 420); gr.addColorStop(0, '#5a4a30'); gr.addColorStop(1, '#1a120a'); cx.fillStyle = gr; cx.fillRect(0, 0, 512, 640);
  const ct = new THREE.CanvasTexture(cv); ct.colorSpace = THREE.SRGBColorSpace; PROPS.lienzo = { cv, cx, ct };
  const lz = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 1.0), new THREE.MeshStandardMaterial({ map: ct, roughness: 0.6 })); cuadro.add(lz);
  const oro = mat(0xc89a3a, 0.35, 1); for (const [w, h, x, y] of [[0.96, 0.08, 0, 0.54], [0.96, 0.08, 0, -0.54], [0.08, 1.16, 0.44, 0], [0.08, 1.16, -0.44, 0]]) caja(cuadro, w, h, 0.06, oro, x, y, 0.02);
  // ventana con nieve fuera y luz fría de atardecer
  const vent = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.6), new THREE.MeshBasicMaterial({ color: 0x9fb4d8 })); vent.position.set(4.48, 1.8, -1.0); vent.rotation.y = -Math.PI / 2; g.add(vent);
  for (const [w, h, z, y] of [[0.06, 1.7, -0.4, 1.8], [0.06, 1.7, -1.6, 1.8], [0.06, 1.7, -1.0, 1.8]]) caja(g, 0.05, h, w, mat(0xf2efe6, 0.6), 4.46, y, z);
  for (const y of [1.0, 1.8, 2.6]) caja(g, 0.05, 0.06, 1.26, mat(0xf2efe6, 0.6), 4.46, y, -1.0);
  const fria = new THREE.SpotLight(0xa8c0ff, 25, 12, 0.6, 0.6, 1.2); fria.position.set(6, 2.4, -1.0); fria.target.position.set(0, 0.5, -1.5); fria.castShadow = true; g.add(fria, fria.target);
  pon(g, 'painted_wooden_chair_01', 2.4, 0, -0.6, 1, -2.2);
  pon(g, 'wooden_bucket_01', -2.6, 0, -1.1, 0.8);
  const alfombra = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.6), mat(0x6a2a26, 0.95)); alfombra.rotation.x = -Math.PI / 2; alfombra.position.set(-0.6, 0.005, -0.6); g.add(alfombra);
}

// ===== personajes: Jager original, y tres médicos con peluca (colores distintos para distinguirlos)
const POLVO = mat(0xc9ccd8, 0.95);
function casquete(cab, blanco) { blanco = POLVO; const borde = new THREE.Mesh(new THREE.TorusGeometry(0.29, 0.03, 8, 40), mat(0xa8acba, 0.95)); borde.rotation.x = Math.PI / 2 - 0.25; borde.position.set(0, 0.12, -0.03); cab.add(borde);
  const m = new THREE.Mesh(new THREE.SphereGeometry(0.325, 32, 16, 0, Math.PI * 2, 0, 1.05), blanco); m.scale.set(1.04, 1.08, 1.0); m.position.set(0, 0.02, -0.015); m.castShadow = true; cab.add(m);
  for (let i = 0; i < 5; i++) { const o = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.022, 6, 12), blanco); const a = -0.6 + i * 0.3; o.position.set(Math.sin(a) * 0.3, 0.2, Math.cos(a) * 0.05 - 0.02 + 0.12); o.rotation.set(0.2, a, 0); } }
function pelucaG(P, { boton = 0xffc23a } = {}) {
  const blanco = POLVO; sinPelo(P); casquete(P.cabeza, blanco);
  for (const s of [-1, 1]) for (const k of [0, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.04, 8, 16), blanco); r.position.set(s * 0.29, -0.02 - k * 0.11, -0.02); r.rotation.y = Math.PI / 2; P.cabeza.add(r); }
  const col = new THREE.Mesh(new THREE.CapsuleGeometry(0.05, 0.22, 4, 8), blanco); col.position.set(0, -0.2, -0.3); P.cabeza.add(col);
  const b = mat(boton, 0.3, 1); for (let i = 0; i < 4; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.016, 8, 6), b); m.position.set(0.04, 0.2 + i * 0.1, 0.16); P.tronco.add(m); }
  const ch = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.16, 10), mat(0xffffff, 0.9)); ch.position.set(0, 0.6, 0.15); ch.rotation.x = Math.PI; P.tronco.add(ch);
  return P;
}
const MED = [[0x6a1a22, 0xd8c8a4], [0x1e2a4a, 0xcfc6b0], [0x2a3a22, 0xd8ccb0]].map(([c, z], i) => { const P = pelucaG(recolor(new Jager(), { chaqueta: c, calzon: z, medias: 0xf0ece0 })); P.root.scale.setScalar(0.76 + i * 0.03); P.vivo = true; P.semilla = i * 3.1 + 4; S.add(P.root); return P; });
// bufanda de Jager (el enfermo) y garganta que brilla en rojo
const BUF = new THREE.Group(); { const lana = mat(0xc8a04a, 0.95); const a = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.06, 8, 18), lana); a.rotation.x = Math.PI / 2; BUF.add(a); const c = caja(BUF, 0.1, 0.32, 0.03, lana, 0.08, -0.16, 0.16); c.rotation.z = 0.2; }
J.tronco.add(BUF); BUF.position.set(0, 0.78, 0);
const GARG = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const g = x.createRadialGradient(64, 64, 4, 64, 64, 64); g.addColorStop(0, 'rgba(255,40,30,1)'); g.addColorStop(1, 'rgba(255,40,30,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
GARG.scale.setScalar(0.35); J.tronco.add(GARG); GARG.position.set(0, 0.82, 0.12);
// peluca blanca de Jager para el retrato (se pinta al lienzo con un render a textura)
const PEL_J = new THREE.Group(); { const b = mat(0xf4f2ec, 0.9); const top = new THREE.Mesh(new THREE.SphereGeometry(0.33, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), b); top.position.y = 0.06; PEL_J.add(top); for (const s of [-1, 1]) for (const k of [0, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.04, 8, 16), b); r.position.set(s * 0.3, -0.02 - k * 0.11, -0.02); r.rotation.y = Math.PI / 2; PEL_J.add(r); } }
J.cabeza.add(PEL_J); PEL_J.visible = false;

reparto(...MED);
alReiniciar(() => { BUF.visible = GARG.visible = PEL_J.visible = false; cielo.intensity = 0; COPOS.visible = false; });
async function pintaRetrato() {
  const rt = new THREE.WebGLRenderTarget(512, 640); const c2 = new THREE.PerspectiveCamera(30, 512 / 640, 0.05, 20);
  const sc = new THREE.Scene(); sc.background = new THREE.Color(0x4a3a24); const l = new THREE.DirectionalLight(0xfff0d8, 3.2); l.position.set(-1.2, 2, 2); sc.add(l, new THREE.AmbientLight(0xa08868, 1.6));
  const P = new Jager(); P.root.scale.setScalar(0.74); sc.add(P.root); sinPelo(P); casquete(P.cabeza, mat(0xf4f2ec, 0.9));
  P.aplica({ ...POSES.normal, brazoD: [0.3, 1.4], frenteD: 1.2, expr: 'normal', giraTronco: 0.35 }, 0); P.root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(P.root); const top = box.max.y; c2.position.set(0.5, top - 0.55, 3.0); c2.lookAt(0, top - 0.7, 0);
  R.setRenderTarget(rt); R.render(sc, c2); R.setRenderTarget(null);
  const px = new Uint8Array(512 * 640 * 4); R.readRenderTargetPixels(rt, 0, 0, 512, 640, px);
  const id = new ImageData(512, 640); for (let y = 0; y < 640; y++) id.data.set(px.subarray((639 - y) * 2048, (640 - y) * 2048), y * 2048);
  const { cx, ct } = PROPS.lienzo; cx.putImageData(id, 0, 0);
  cx.globalCompositeOperation = 'multiply'; cx.fillStyle = '#f4e0b8'; cx.fillRect(0, 0, 512, 640);           // pátina de óleo
  cx.globalCompositeOperation = 'source-over'; for (let i = 0; i < 4000; i++) { cx.fillStyle = `rgba(40,25,10,${hash(i) * 0.08})`; cx.fillRect(hash(i + 1) * 512, hash(i + 2) * 640, 3, 1 + hash(i + 3) * 3); }
  const v = cx.createRadialGradient(256, 300, 150, 256, 320, 400); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.5)'); cx.fillStyle = v; cx.fillRect(0, 0, 512, 640);
  ct.needsUpdate = true;
}
await pintaRetrato();
return { G, COPOS, nieva, OFF, LUZ_VELA, PROPS, cielo, MED, BUF, GARG, PEL_J, LUCES_CASA };
}
