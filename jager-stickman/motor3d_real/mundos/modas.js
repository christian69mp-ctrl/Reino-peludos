// Mundo «Las 10 modas más peligrosas de la historia» (vídeo 12): pasarela para el gancho y el cierre, y un decorado por puesto.
// Jager se prueba las modas: d.viste = 'poulaines' | 'peluca' | 'sombrero' | 'crinolina' | 'gorguera'.
import { usa, emoji, textoGrande, canvasTex, rnd } from './prehistoria.js';
import { persona, usaS } from './sindormir.js';

let THREE;
const LUGARES = { plato: [0, 0], castillo: [100, 0], versalles: [-100, 0], vestidor: [0, 100], italia: [-100, 100], tudor: [100, 100],
  salon: [0, -100], sombrereria: [-100, -100], zapateria: [100, -100], verde: [200, 0], fabrica: [-200, 0] };
// habitaciones: [semiancho, fondo (z de la pared), alto] para que la cámara no salga
const SALA = { castillo: [8, -6, 7], versalles: [8, -6, 6], vestidor: [6, -5, 4], tudor: [8, -6, 6], salon: [7, -5, 4.5], sombrereria: [6, -5, 4], zapateria: [7, -5, 4], verde: [6, -5, 4.2], fabrica: [9, -6, 4.5] };

export function crea(S, R, T) {
  THREE = T; usa(T); usaS(T);
  const W = { S, apertura: 1, relleno: 3 };
  S.fog = new THREE.Fog(0x101018, 14, 70); S.background = new THREE.Color(0x0a0a12);
  const hemi = new THREE.HemisphereLight(0xfff0e8, 0x3a3028, 0.6); S.add(hemi);
  const sol = new THREE.DirectionalLight(0xfff2dc, 2.4); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10, near: 0.5, far: 60 }); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02;
  S.add(sol); S.add(sol.target);
  const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
  const matT = (tx, r = 0.85) => new THREE.MeshStandardMaterial({ map: tx, roughness: r });
  const brillo = (c) => new THREE.MeshBasicMaterial({ color: c });
  const oro = mat(0xd8b050, 0.25, 0.9);
  const caja = (w, h, d, m, x, y, z, padre) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; padre.add(o); return o; };
  const cil = (rt, rb, h, m, x, y, z, padre, seg = 20) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; padre.add(o); return o; };
  const bola = (r, m, x, y, z, padre) => { const o = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), m); o.position.set(x, y, z); o.castShadow = true; padre.add(o); return o; };
  const rep = (tx, a, b) => { tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(a, b); return tx; };
  const tex = {
    piedra: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#6a6458'; x.fillRect(0, 0, w, h); const r = rnd(7); for (let j = 0; j < 10; j++) for (let i = 0; i < 6; i++) { const g = 100 + r() * 50; x.fillStyle = `rgb(${g},${g - 6},${g - 16})`; x.fillRect(i * 88 + (j % 2) * 44 - 40, j * 52 + 3, 84, 47); } }),
    parquet: canvasTex(512, 512, (x, w, h) => { const r = rnd(3); for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { const g = 120 + r() * 40; x.fillStyle = `rgb(${g},${g - 40},${g - 80})`; x.save(); x.translate(i * 64 + 32, j * 64 + 32); x.rotate((i + j) % 2 ? 0 : Math.PI / 2); x.fillRect(-32, -32, 64, 30); x.fillStyle = `rgb(${g - 20},${g - 56},${g - 90})`; x.fillRect(-32, 2, 64, 30); x.restore(); } }),
    tablas: canvasTex(512, 512, (x, w, h) => { const r = rnd(5); for (let i = 0; i < 12; i++) { const g = 110 + r() * 30; x.fillStyle = `rgb(${g},${g - 34},${g - 66})`; x.fillRect(0, i * 43, w, 43); x.fillStyle = '#3a2412'; x.fillRect(0, i * 43, w, 2); } }),
    damasco: (c1, c2) => canvasTex(256, 256, (x, w, h) => { x.fillStyle = c1; x.fillRect(0, 0, w, h); x.fillStyle = c2; for (let j = 0; j < 2; j++) for (let i = 0; i < 2; i++) { x.save(); x.translate(i * 128 + 64, j * 128 + 64); for (let k = 0; k < 4; k++) { x.rotate(Math.PI / 2); x.beginPath(); x.ellipse(0, 26, 12, 26, 0, 0, 7); x.fill(); } x.beginPath(); x.arc(0, 0, 10, 0, 7); x.fill(); x.restore(); } }),
    baldosa: canvasTex(512, 512, (x, w, h) => { for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { x.fillStyle = (i + j) % 2 ? '#e8e0d0' : '#2a2a30'; x.fillRect(i * 64, j * 64, 64, 64); } }),
    hormigon: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#8a8478'; x.fillRect(0, 0, w, h); const r = rnd(9); for (let i = 0; i < 2500; i++) { x.fillStyle = `rgba(40,40,30,${r() * 0.12})`; x.fillRect(r() * w, r() * h, 3, 3); } }),
    tapiz: canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#7a1420'; x.fillRect(0, 0, w, h); x.strokeStyle = '#e0b040'; x.lineWidth = 8; x.strokeRect(14, 14, w - 28, h - 28); x.fillStyle = '#e0b040'; for (let j = 0; j < 5; j++) { x.beginPath(); x.moveTo(128, 70 + j * 90); x.lineTo(160, 110 + j * 90); x.lineTo(128, 150 + j * 90); x.lineTo(96, 110 + j * 90); x.fill(); } }),
  };
  const sets = {};
  const nuevo = (nombre) => { const g = new THREE.Group(); const [x, z] = LUGARES[nombre]; g.position.set(x, 0, z); S.add(g); sets[nombre] = g; return g; };
  const luz = (g, col, int, dist, x, y, z, sombra) => { const l = new THREE.PointLight(col, int, dist, 1.5); l.position.set(x, y, z); if (sombra) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); } g.add(l); return l; };
  const llama = (g, x, y, z, s = 1) => { const m = new THREE.Mesh(new THREE.ConeGeometry(0.05 * s, 0.16 * s, 10), brillo(0xffc050)); m.position.set(x, y, z); g.add(m); m.userData.llama = (tb) => { m.scale.y = 1 + Math.sin(tb * 17 + x * 3) * 0.2; }; return m; };
  const vela = (g, x, y, z) => { cil(0.03, 0.03, 0.25, mat(0xf4ecd8), x, y + 0.125, z, g, 10); llama(g, x, y + 0.31, z); };
  const candelabro = (g, x, y, z) => { cil(0.03, 0.06, 0.4, oro, x, y + 0.2, z, g, 10); for (const dx of [-0.16, 0, 0.16]) vela(g, x + dx, y + 0.4, z); return luz(g, 0xffb050, 4, 7, x, y + 0.8, z); };
  // habitación sin pared delantera: suelo, tres paredes y techo opcional
  const sala = (g, nombre, matSuelo, matPared, techo = true) => {
    const [hw, fz, h] = SALA[nombre]; const d = 16;
    const s = new THREE.Mesh(new THREE.PlaneGeometry(hw * 2 + 2, d), matSuelo); s.rotation.x = -Math.PI / 2; s.position.z = fz + d / 2; s.receiveShadow = true; s.userData.suelo = true; g.add(s);
    const fondo = new THREE.Mesh(new THREE.PlaneGeometry(hw * 2, h), matPared); fondo.position.set(0, h / 2, fz); fondo.receiveShadow = true; g.add(fondo);
    for (const lado of [-1, 1]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(d, h), matPared); p.position.set(lado * hw, h / 2, fz + d / 2); p.rotation.y = -lado * Math.PI / 2; p.receiveShadow = true; g.add(p); }
    if (techo) { const t = new THREE.Mesh(new THREE.PlaneGeometry(hw * 2, d), mat(0xe8e0d0, 0.9)); t.rotation.x = Math.PI / 2; t.position.set(0, h, fz + d / 2); g.add(t); }
    return { hw, fz, h };
  };
  const cuadro = (g, w, h, x, y, z, fn) => { const tx = canvasTex(256, Math.round(256 * h / w), fn); const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tx, roughness: 0.7 })); p.position.set(x, y, z); g.add(p); caja(w + 0.16, h + 0.16, 0.05, oro, x, y, z - 0.03, g); return p; };
  const espejo = (g, x, y, z, w = 1.1, h = 1.8) => { caja(w + 0.2, h + 0.2, 0.06, oro, x, y, z, g); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat(0xc8d8e0, 0.05, 1)); m.position.set(x, y, z + 0.035); g.add(m); };
  const maniqui = (g, x, z, col, falda = 0.5) => { const m = new THREE.Group(); m.position.set(x, 0, z); g.add(m); cil(0.03, 0.03, 0.9, mat(0x3a2a1a), 0, 0.45, 0, m, 8); const t = cil(0.16, 0.12, 0.5, mat(col, 0.7), 0, 1.15, 0, m, 16); t.scale.z = 0.7; cil(0.06, 0.16, 0.18, mat(col, 0.7), 0, 1.48, 0, m, 16).scale.z = 0.7; const f = new THREE.Mesh(new THREE.ConeGeometry(falda, 0.9, 24, 1, true), new THREE.MeshStandardMaterial({ color: col, roughness: 0.7, side: THREE.DoubleSide })); f.position.y = 0.5; m.add(f); return m; };

  // ---------- PASARELA (gancho y cierre)
  { const g = nuevo('plato');
    const ps = new THREE.Mesh(new THREE.CircleGeometry(30, 64), new THREE.MeshStandardMaterial({ color: 0x0a0810, roughness: 0.3, metalness: 0.5 })); ps.rotation.x = -Math.PI / 2; ps.receiveShadow = true; ps.userData.suelo = true; g.add(ps);
    const pas = caja(2.4, 0.3, 22, new THREE.MeshStandardMaterial({ color: 0xf4f0f4, roughness: 0.15, metalness: 0.2 }), 0, 0.15, -6, g); pas.userData.noSolido = true; pas.userData.suelo = true;
    for (let k = 0; k < 22; k++) for (const x of [-1.25, 1.25]) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.04, 8, 6), brillo(k % 2 ? 0xff4a8a : 0xffffff)); l.position.set(x, 0.3, 4.5 - k); g.add(l); }
    const ft = canvasTex(2048, 512, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#08040a'); gr.addColorStop(1, '#3a0a24'); x.fillStyle = gr; x.fillRect(0, 0, w, h); x.font = '900 120px "Inter Display"'; x.textAlign = 'center'; x.fillStyle = 'rgba(255,74,138,0.18)'; for (let i = 0; i < 10; i++) x.fillText(String(10 - i), 100 + i * 205, 300 + (i % 2) * 90); });
    rep(ft, 2, 1);
    const fondo = new THREE.Mesh(new THREE.CylinderGeometry(18, 18, 14, 64, 1, true), new THREE.MeshBasicMaterial({ map: ft, side: THREE.BackSide, fog: false })); fondo.position.y = 6; fondo.userData.noSolido = true; g.add(fondo);
    const r = rnd(61); for (let k = 0; k < 26; k++) { const side = k % 2 ? 1 : -1; const p = persona({ pelo: [0x2a1a10, 0x8a6a3a, 0x1a1a1a, 0xb05a20][k % 4], camiseta: [0x3a3a5a, 0x5a2a3a, 0x2a4a3a][k % 3] }); p.position.set(side * (2.6 + (k % 3) * 0.9), 0, 3 - Math.floor(k / 2) * 1.5 - r() * 0.3); p.rotation.y = -side * Math.PI / 2; p.scale.setScalar(0.9); g.add(p); (W.publico = W.publico || []).push(p); }
    for (const x of [-6, 6]) { const f = new THREE.SpotLight(0xffe8f0, 70, 34, 0.32, 0.5, 1.3); f.position.set(x, 9, 4); f.target.position.set(0, 0, -1); f.castShadow = x < 0; g.add(f); g.add(f.target); }
    luz(g, 0xff4a8a, 8, 20, 0, 4, -14); }

  // ---------- CASTILLO (n10 poulaines): sala de piedra, escalera de caracol, estandartes, antorchas
  { const g = nuevo('castillo'); const p = matT(rep(tex.piedra, 4, 2), 0.95); sala(g, 'castillo', matT(rep(tex.piedra.clone(), 6, 6), 0.95), p, false);
    for (let k = 0; k < 14; k++) caja(1.6, 0.25, 0.7, p, -5.5, 0.125 + k * 0.25, -5.4 + k * 0.32, g).rotation.y = k * 0.12;
    for (const x of [-2.4, 2.4]) { const e = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 3), new THREE.MeshStandardMaterial({ map: tex.tapiz, roughness: 0.8, side: THREE.DoubleSide })); e.position.set(x, 4, -5.95); g.add(e); }
    for (const x of [-4.5, 4.5]) { cil(0.04, 0.05, 0.6, mat(0x4a2a12), x, 2.6, -5.85, g, 8); llama(g, x, 3.05, -5.85, 2.2); luz(g, 0xff9a40, 9, 10, x, 3.2, -5.4, x < 0); }
    caja(3, 0.8, 1.1, mat(0x5a3a1e), 3, 0.4, -3.6, g); vela(g, 2.4, 0.8, -3.6); vela(g, 3.6, 0.8, -3.6); }

  // ---------- VERSALLES (n09 pelucas): parquet, espejos dorados, lámpara de araña
  { const g = nuevo('versalles'); sala(g, 'versalles', matT(rep(tex.parquet, 6, 6), 0.4), matT(rep(tex.damasco('#e8dcc0', '#d8c8a0'), 6, 2), 0.7));
    for (const x of [-5, -1.7, 1.7, 5]) espejo(g, x, 2.6, -5.94, 1.3, 2.6);
    const ara = new THREE.Group(); ara.position.set(0, 4.8, -1.5); g.add(ara); for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; bola(0.07, brillo(0xfff2c8), Math.cos(a) * 0.8, 0, Math.sin(a) * 0.8, ara); } const an = new THREE.Mesh(new THREE.TorusGeometry(0.8, 0.04, 8, 40), oro); an.rotation.x = Math.PI / 2; ara.add(an);
    luz(g, 0xfff0d0, 18, 16, 0, 4.4, -1.5, true);
    const tocador = new THREE.Group(); tocador.position.set(3.4, 0, -3.8); g.add(tocador); caja(1.6, 0.08, 0.7, mat(0xf4ece0, 0.4), 0, 0.8, 0, tocador); for (const dx of [-0.7, 0.7]) caja(0.06, 0.8, 0.06, oro, dx, 0.4, 0, tocador); bola(0.12, mat(0xf0f0f0), -0.4, 0.92, 0, tocador); }

  // ---------- VESTIDOR (n08 corsé): papel pintado rosa, biombo, maniquíes con corsé, espejo
  { const g = nuevo('vestidor'); sala(g, 'vestidor', matT(rep(tex.parquet.clone(), 4, 4), 0.5), matT(rep(tex.damasco('#e8b8c0', '#d8a0ac'), 5, 2), 0.7));
    maniqui(g, 2.4, -3.6, 0xf4ece0, 0.45); maniqui(g, 3.6, -3.2, 0x9a2a4a, 0.5);
    espejo(g, -2.4, 1.9, -4.94, 1.0, 2.0);
    for (let k = 0; k < 3; k++) { const b = caja(0.9, 1.9, 0.04, mat(0xf0e0c8, 0.8), -4.6 + k * 0.85, 0.95, -3.6 + (k % 2) * 0.25, g); b.rotation.y = (k % 2 ? 0.4 : -0.4); }
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 10), brillo(0xfff0c0)); b.position.set(0, 3.7, -1.5); g.add(b); luz(g, 0xffe2c0, 10, 12, 0, 3.6, -1.5, true); }

  // ---------- ITALIA (n07 belladona): terraza renacentista con arcos, atardecer y matas de belladona
  { const g = nuevo('italia');
    const s = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), matT(rep(tex.baldosa, 10, 10), 0.6)); s.rotation.x = -Math.PI / 2; s.receiveShadow = true; s.userData.suelo = true; g.add(s);
    for (let k = -3; k <= 3; k++) { cil(0.22, 0.26, 3.6, mat(0xe8dcc4, 0.6), k * 2.4, 1.8, -5, g, 16); const arco = new THREE.Mesh(new THREE.TorusGeometry(1.2, 0.18, 8, 24, Math.PI), mat(0xe8dcc4, 0.6)); arco.position.set(k * 2.4 + 1.2, 3.6, -5); if (k < 3) g.add(arco); }
    caja(17, 0.5, 0.5, mat(0xe8dcc4, 0.6), 0, 4.95, -5, g);
    const cielo = new THREE.Mesh(new THREE.PlaneGeometry(200, 60), new THREE.MeshBasicMaterial({ map: canvasTex(64, 256, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2a3a7a'); gr.addColorStop(0.55, '#f08a4a'); gr.addColorStop(1, '#ffd08a'); x.fillStyle = gr; x.fillRect(0, 0, w, h); }), fog: false })); cielo.position.set(0, 18, -60); cielo.userData.noSolido = true; g.add(cielo);
    for (let i = 0; i < 9; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.6, 5 + (i % 3), 10), mat(0x2a4a2a, 1)); c.position.set(-24 + i * 6, 2.5, -30 - (i % 2) * 6); g.add(c); }
    const r = rnd(71); for (const [x, z] of [[-3, -3.6], [3.2, -3.4], [-4.4, -1.2]]) { const m = new THREE.Group(); m.position.set(x, 0, z); g.add(m); cil(0.35, 0.28, 0.5, mat(0xb0603a, 0.9), 0, 0.25, 0, m, 14);
      for (let k = 0; k < 14; k++) { bola(0.16 + r() * 0.08, mat(0x2a5a2a, 1), (r() - 0.5) * 0.7, 0.7 + r() * 0.5, (r() - 0.5) * 0.7, m); } for (let k = 0; k < 7; k++) bola(0.05, mat(0x14081a, 0.2, 0.3), (r() - 0.5) * 0.8, 0.75 + r() * 0.5, 0.3 + r() * 0.15, m); } }

  // ---------- CORTE TUDOR (n06 cerusa): tapices, trono, chimenea
  { const g = nuevo('tudor'); sala(g, 'tudor', matT(rep(tex.tablas, 5, 5), 0.6), matT(rep(tex.tapiz.clone(), 8, 1), 0.8));
    const tr = new THREE.Group(); tr.position.set(0, 0, -4.8); g.add(tr); caja(4, 0.3, 2, mat(0x5a1a1a), 0, 0.15, 0, tr); caja(1.2, 0.5, 0.9, mat(0x8a1a2a, 0.7), 0, 0.55, 0, tr); caja(1.2, 2.2, 0.15, oro, 0, 1.5, -0.4, tr); bola(0.14, oro, -0.5, 2.6, -0.4, tr); bola(0.14, oro, 0.5, 2.6, -0.4, tr);
    caja(2.2, 2.0, 0.6, mat(0x5a4a3a, 0.9), 5.2, 1.0, -5.6, g); caja(1.2, 1.0, 0.3, mat(0x1a0a04), 5.2, 0.6, -5.3, g); for (let k = 0; k < 3; k++) llama(g, 4.9 + k * 0.3, 0.35, -5.3, 3);
    luz(g, 0xff9040, 8, 9, 5.2, 0.9, -4.8, true); luz(g, 0xffe0b0, 7, 14, -2, 4.5, -1); candelabro(g, -3, 1.0, -4.6); caja(1.2, 1.0, 0.6, mat(0x5a3a1e), -3, 0.5, -4.6, g); }

  // ---------- SALÓN VICTORIANO (n05 crinolina): chimenea encendida, velas, sillones
  { const g = nuevo('salon'); sala(g, 'salon', matT(rep(tex.parquet.clone(), 5, 5), 0.5), matT(rep(tex.damasco('#5a2a3a', '#4a1e2c'), 6, 2), 0.7));
    caja(2.6, 2.2, 0.7, mat(0xe8e0d0, 0.5), 0, 1.1, -4.7, g); caja(1.4, 1.1, 0.3, mat(0x140804), 0, 0.6, -4.35, g); for (let k = 0; k < 4; k++) llama(g, -0.45 + k * 0.3, 0.35, -4.35, 3.4);
    W.fuegoSalon = luz(g, 0xff8a30, 12, 10, 0, 0.9, -3.9, true);
    espejo(g, 0, 3.3, -4.94, 1.4, 1.2); candelabro(g, -0.9, 2.2, -4.55); candelabro(g, 0.9, 2.2, -4.55);
    for (const x of [-3.6, 3.6]) { const s = new THREE.Group(); s.position.set(x, 0, -2.8); s.rotation.y = -Math.sign(x) * 0.5; g.add(s); caja(1.1, 0.45, 0.9, mat(0x7a2a3a, 0.7), 0, 0.35, 0, s); caja(1.1, 0.8, 0.2, mat(0x7a2a3a, 0.7), 0, 0.8, -0.4, s); }
    maniqui(g, -2.0, -4.0, 0xe8d0f0, 1.1); }

  // ---------- SOMBRERERÍA (n04 mercurio): estantes de chisteras, mesa de trabajo, cazo humeante
  { const g = nuevo('sombrereria'); sala(g, 'sombrereria', matT(rep(tex.tablas.clone(), 4, 4), 0.7), matT(rep(tex.damasco('#5a4a2a', '#4a3c20'), 5, 2), 0.8));
    for (let f = 0; f < 3; f++) { caja(8, 0.06, 0.5, mat(0x5a3a1e), 0, 1.0 + f * 0.9, -4.7, g); for (let k = 0; k < 9; k++) { const c = cil(0.18, 0.18, 0.34, mat([0x141414, 0x3a2a1a, 0x5a5a5a][(k + f) % 3], 0.6), -3.6 + k * 0.9, 1.2 + f * 0.9, -4.7, g, 16); const ala = cil(0.3, 0.3, 0.03, c.material, -3.6 + k * 0.9, 1.04 + f * 0.9, -4.7, g, 16); } }
    caja(2.4, 0.08, 1.1, mat(0x6a4a2a), 2.4, 0.9, -2.8, g); for (const [dx, dz] of [[-1.1, -0.5], [1.1, -0.5], [-1.1, 0.5], [1.1, 0.5]]) caja(0.06, 0.9, 0.06, mat(0x3a2410), 2.4 + dx, 0.45, -2.8 + dz, g);
    const cazo = cil(0.3, 0.26, 0.3, mat(0x6a6a70, 0.3, 0.8), 1.8, 1.09, -2.8, g, 18); const liq = new THREE.Mesh(new THREE.CircleGeometry(0.28, 20), new THREE.MeshStandardMaterial({ color: 0xc8ccd8, metalness: 1, roughness: 0.05 })); liq.rotation.x = -Math.PI / 2; liq.position.set(1.8, 1.22, -2.8); g.add(liq);
    W.vapor = []; for (let k = 0; k < 12; k++) { const v = new THREE.Mesh(new THREE.SphereGeometry(0.12 + (k % 3) * 0.05, 10, 8), new THREE.MeshStandardMaterial({ color: 0xb8e8a0, transparent: true, opacity: 0.3, roughness: 1 })); v.userData.noSolido = true; v.userData.k = k; v.position.set(1.8, 1.3, -2.8); g.add(v); W.vapor.push(v); }
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 10), brillo(0xfff0c0)); b.position.set(0, 3.7, -1.5); g.add(b); luz(g, 0xffe2b0, 9, 12, 0, 3.6, -1.5, true); }

  // ---------- ZAPATERÍA AÑOS 50 (n03 fluoroscopio): estantes de cajas, banqueta y la máquina de rayos X
  { const g = nuevo('zapateria'); sala(g, 'zapateria', matT(rep(tex.baldosa.clone(), 6, 6), 0.4), mat(0xd8e8d8, 0.8));
    const cajas = [0xf0e8d8, 0xd84a3a, 0x3a6ad8, 0xf0c040]; for (let f = 0; f < 5; f++) for (let k = 0; k < 16; k++) caja(0.7, 0.32, 0.4, mat(cajas[(k + f * 3) % 4], 0.7), -6 + k * 0.8, 0.3 + f * 0.4, -4.75, g);
    const fl = new THREE.Group(); fl.position.set(2.0, 0, -2.6); fl.rotation.y = -0.3; g.add(fl);
    caja(0.8, 1.3, 0.7, mat(0x7a4a24, 0.5), 0, 0.65, 0, fl); caja(0.5, 0.18, 0.06, brillo(0x7aff9a), 0, 0.2, 0.36, fl); caja(0.4, 0.7, 0.4, mat(0x7a4a24, 0.5), 0, 1.65, 0, fl);
    for (const dx of [-0.12, 0.12]) { const vis = cil(0.05, 0.06, 0.12, mat(0x1a1a1a), dx, 2.05, 0.05, fl, 10); }
    const tx = canvasTex(256, 64, (x, w, h) => { x.fillStyle = '#f4ecd8'; x.fillRect(0, 0, w, h); x.fillStyle = '#7a2a1a'; x.font = '800 34px "Inter Display"'; x.textAlign = 'center'; x.fillText('SHOE-FITTING', w / 2, 44); });
    const cart = new THREE.Mesh(new THREE.PlaneGeometry(0.7, 0.18), new THREE.MeshBasicMaterial({ map: tx })); cart.position.set(0, 1.15, 0.36); fl.add(cart);
    W.rayos = luz(fl, 0x6aff8a, 4, 3, 0, 0.3, 0.8);
    caja(1.8, 0.45, 0.5, mat(0xc83a3a, 0.5), -2.6, 0.22, -2.8, g); for (let k = 0; k < 2; k++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 10), brillo(0xfff8e8)); b.position.set(-2 + k * 4, 3.7, -1.5); g.add(b); luz(g, 0xfff4e0, 8, 12, -2 + k * 4, 3.6, -1.5, k === 0); } }

  // ---------- SALA VERDE (n02 arsénico): papel pintado verde de Scheele, vestido verde, dulces verdes
  { const g = nuevo('verde'); sala(g, 'verde', matT(rep(tex.parquet.clone(), 4, 4), 0.5), matT(rep(tex.damasco('#3a9a4a', '#2a7a3a'), 5, 2), 0.7));
    maniqui(g, 2.6, -3.6, 0x3aaa4a, 0.9);
    caja(1.2, 0.8, 0.6, mat(0x5a3a1e), -2.8, 0.4, -4.2, g); for (let k = 0; k < 6; k++) bola(0.07, mat(0x5ad86a, 0.3), -3.2 + k * 0.15, 0.86, -4.1 + (k % 2) * 0.1, g);
    const fl = new THREE.Group(); fl.position.set(-2.8, 0.8, -4.3); g.add(fl); cil(0.1, 0.08, 0.3, mat(0xf0f0f0, 0.2), 0, 0.15, 0, fl, 12); for (let k = 0; k < 5; k++) bola(0.08, mat(0x4ad85a, 0.6), Math.cos(k) * 0.12, 0.45 + (k % 2) * 0.08, Math.sin(k) * 0.12, fl);
    W.humedad = []; for (let k = 0; k < 10; k++) { const v = new THREE.Mesh(new THREE.SphereGeometry(0.1, 8, 6), new THREE.MeshStandardMaterial({ color: 0x8aff9a, transparent: true, opacity: 0.25 })); v.userData.noSolido = true; v.position.set(-4 + k * 0.9, 1.5, -4.85); g.add(v); W.humedad.push(v); }
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 10), brillo(0xfff0c0)); b.position.set(0, 3.9, -1.5); g.add(b); luz(g, 0xffeccc, 10, 12, 0, 3.8, -1.5, true); }

  // ---------- FÁBRICA DE RELOJES (n01 radio): mesas en fila, esferas que brillan verdes en la penumbra
  { const g = nuevo('fabrica'); sala(g, 'fabrica', matT(rep(tex.hormigon, 6, 6), 0.9), matT(rep(tex.hormigon.clone(), 6, 2), 0.95));
    for (let k = 0; k < 7; k++) { const v = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.6), new THREE.MeshBasicMaterial({ color: 0x3a4a6a })); v.position.set(-7.5 + k * 2.5, 2.8, -5.98); g.add(v); }
    W.esferas = [];
    for (const z of [-3.8, -1.8]) for (const x of [-5, 5]) { caja(5, 0.08, 1.0, mat(0x6a4a2a), x, 0.8, z, g); caja(4.8, 0.8, 0.9, mat(0x3a2a1a), x, 0.4, z, g);
      for (let k = 0; k < 10; k++) { const e = new THREE.Mesh(new THREE.CircleGeometry(0.09, 20), new THREE.MeshBasicMaterial({ color: 0x8aff6a })); e.rotation.x = -Math.PI / 2; e.position.set(x - 2.2 + k * 0.48, 0.85, z - 0.2); g.add(e); W.esferas.push(e); } }
    for (let k = 0; k < 6; k++) { const p = persona({ pelo: [0x6a3a1a, 0x1a1a1a, 0xb07a3a][k % 3], camiseta: 0x5a5a6a, expr: 'normal' }); p.position.set((k % 2 ? 5 : -5) - 1.6 + Math.floor(k / 2) * 1.6, 0, -4.5); p.scale.setScalar(0.9); g.add(p); (W.obreras = W.obreras || []).push(p); }
    W.luzFab = luz(g, 0x9adf7a, 5, 14, 0, 2.2, -2.8); luz(g, 0xd8e0ff, 4, 16, 0, 4, 0, true); }

  // ---------- modas que se prueba Jager (se activan con d.viste)
  W.vistete = (J) => {
    const v = W.ropa = {};
    for (const p of [J.pI.pie, J.pD.pie]) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.075, 0.8, 12), mat(0xb02a5a, 0.5)); c.rotation.x = Math.PI / 2 - 0.45; c.position.set(0, 0.1, 0.48); c.castShadow = true; p.add(c); const b = bola(0.04, oro, 0, 0.41, 0.84, p); c.userData.ropa = 'poulaines'; b.userData.ropa = 'poulaines'; }
    const peluca = new THREE.Group(); peluca.position.y = 0.2; J.cabeza.add(peluca); const pm = mat(0xf4f0f0, 0.95);
    for (let k = 0; k < 6; k++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.3 - k * 0.025, 16, 12), pm); b.position.y = 0.1 + k * 0.17; b.scale.set(1, 0.7, 0.9); b.castShadow = true; peluca.add(b); }
    const barco = new THREE.Group(); barco.position.y = 1.15; peluca.add(barco); caja(0.34, 0.08, 0.12, mat(0x6a3a1a), 0, 0, 0, barco); caja(0.02, 0.3, 0.02, mat(0x3a2410), 0, 0.17, 0, barco); const vela = new THREE.Mesh(new THREE.PlaneGeometry(0.18, 0.16), new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide })); vela.position.set(0.02, 0.2, 0); barco.add(vela);
    bola(0.05, mat(0xd83a5a), 0.22, 0.6, 0.15, peluca); bola(0.05, mat(0x5a8ad8), -0.2, 0.75, 0.12, peluca); peluca.userData.ropa = 'peluca'; v.peluca = peluca;
    const som = new THREE.Group(); som.position.y = 0.24; J.cabeza.add(som); cil(0.2, 0.21, 0.42, mat(0x141414, 0.5), 0, 0.2, 0, som, 24); cil(0.34, 0.34, 0.03, mat(0x141414, 0.5), 0, 0.0, 0, som, 24); cil(0.205, 0.205, 0.06, mat(0x6a1a1a), 0, 0.06, 0, som, 24); som.userData.ropa = 'sombrero'; v.sombrero = som;
    const cri = new THREE.Group(); J.cadera.add(cri); for (let k = 0; k < 6; k++) { const r = 0.3 + k * 0.12; const aro = new THREE.Mesh(new THREE.TorusGeometry(r, 0.012, 6, 40), mat(0x9a9aa0, 0.3, 0.8)); aro.rotation.x = Math.PI / 2; aro.position.y = -0.05 - k * 0.17; cri.add(aro); }
    const tela = new THREE.Mesh(new THREE.ConeGeometry(0.95, 1.0, 32, 1, true), new THREE.MeshStandardMaterial({ color: 0xe8b0d0, roughness: 0.8, side: THREE.DoubleSide, transparent: true, opacity: 0.55 })); tela.position.y = -0.47; cri.add(tela); cri.userData.ropa = 'crinolina'; v.crinolina = cri;
    const gor = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.08, 8, 28), mat(0xf8f8f8, 0.9)); gor.rotation.x = Math.PI / 2; gor.position.y = 0.76; gor.scale.set(1, 1, 0.5); J.tronco.add(gor); gor.userData.ropa = 'gorguera'; v.gorguera = gor;
    W.ropaJ = J;
  };
  W.jagerExtra = (J, d) => {
    const v = W.ropa; if (!v) return; const lista = [].concat(d.viste || []);
    J.root.traverse(o => { if (o.userData.ropa) o.visible = lista.includes(o.userData.ropa); });
    if (d.lugar === 'plato' && Math.abs(J.root.position.x) < 1.25 && J.root.position.z < 5 && J.root.position.z > -17) J.root.position.y = 0.3;
  };

  // ---------- sólidos para la cámara
  W.solidos = [];
  S.traverse(o => { if (o.isMesh && !o.userData.suelo && !o.userData.noSolido && !(o.material && (o.material.transparent || o.material.side === THREE.BackSide || o.material.side === THREE.DoubleSide))) W.solidos.push(o); });
  const AMB = {   // fondo, hemisferio, sol
    plato: [0x08040a, 0.12, 0], castillo: [0x14100c, 0.3, 0], versalles: [0x1a140c, 0.55, 0], vestidor: [0x1a1014, 0.5, 0], italia: [0xf0a070, 0.8, 2.2], tudor: [0x140806, 0.35, 0],
    salon: [0x100806, 0.3, 0], sombrereria: [0x14100a, 0.4, 0], zapateria: [0x101410, 0.55, 0], verde: [0x0a140a, 0.5, 0], fabrica: [0x06080a, 0.18, 0],
  };
  W.lugar = (nombre, hud, tb, d) => {
    const n = LUGARES[nombre] ? nombre : 'plato';
    for (const k in sets) sets[k].visible = k === n;
    const [bg, hi, si] = AMB[n]; const [cx, cz] = LUGARES[n];
    S.background.setHex(bg); S.fog.color.copy(S.background); S.fog.near = n === 'italia' ? 30 : 14; S.fog.far = n === 'italia' ? 120 : 70;
    hemi.intensity = hi; sol.visible = !!si; if (si) { sol.intensity = si; sol.color.setHex(0xffc890); sol.position.set(cx - 6, 8, cz - 14); sol.target.position.set(cx, 0, cz); }
    if (W.fuegoSalon) W.fuegoSalon.intensity = 12 + Math.sin(tb * 13) * 2;
    if (W.vapor) W.vapor.forEach(v => { const u = ((tb * 0.35 + v.userData.k / 12) % 1); v.position.set(LUGARES.sombrereria[0] + 1.8 + Math.sin(u * 9 + v.userData.k) * 0.15 * u * 3, 1.3 + u * 1.6, LUGARES.sombrereria[1] - 2.8); v.scale.setScalar(0.5 + u * 1.5); v.material.opacity = 0.35 * (1 - u); });
    if (W.humedad) W.humedad.forEach((v, k) => { v.position.y = 0.8 + ((tb * 0.25 + k * 0.13) % 1) * 2.6; });
    if (W.esferas) { const pul = 0.75 + Math.sin(tb * 2) * 0.25; W.esferas.forEach(e => e.material.color.setRGB(0.54 * pul, 1 * pul, 0.42 * pul)); }
    if (W.rayos) W.rayos.intensity = 4 + Math.sin(tb * 31) * 1.5;
    W.relleno = ['plato', 'fabrica'].includes(n) ? 4 : 3; W.apertura = n === 'plato' ? 1.2 : 1;
  };
  W.limita = (v, lugar) => {
    const [cx, cz] = LUGARES[lugar] || [0, 0]; const dx = v.x - cx, dz = v.z - cz; const s = SALA[lugar];
    if (s) { const [hw, fz, h] = s; v.x = cx + Math.min(hw - 0.5, Math.max(-hw + 0.5, dx)); v.z = cz + Math.max(fz + 0.5, Math.min(fz + 15, dz)); v.y = Math.min(h - 0.4, Math.max(0.4, v.y)); }
    if (lugar === 'italia') v.z = cz + Math.max(-4.4, dz);
    if (lugar === 'plato') { const r = Math.hypot(dx, dz); if (r > 15) { v.x = cx + dx * 15 / r; v.z = cz + dz * 15 / r; } }
  };
  W.atrezo = (a) => {
    let o;
    if (a.e) o = emoji(a.e, a.tam || 1.2);
    else if (a.m === 'texto') o = textoGrande(a.txt, a.col);
    else if (a.m === 'persona') { o = persona(a); if (a.viste) { /* misma moda que Jager, en pequeño */ } }
    else o = new THREE.Group();
    const [cx, cz] = LUGARES[a.lugar || 'plato'] || [0, 0];
    o.position.set((a.x || 0) + (a.lugar ? cx : 0), a.y || 0, (a.z || 0) + (a.lugar ? cz : 0));
    o.rotation.y = a.ry || 0;
    if (a.gira) { const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.rotation.y = (a.ry || 0) + lt * a.gira; prev && prev(lt, tb); }; }
    if (a.flota) { const y0 = o.position.y; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.y = y0 + Math.sin(tb * 2) * 0.08; prev && prev(lt, tb); }; }
    return o;
  };
  W.anima = (tb) => {
    S.traverse(o => { if (o.userData.llama) o.userData.llama(tb); });
    if (W.publico && sets.plato.visible) W.publico.forEach(p => p.userData.anima(0, tb));
    if (W.obreras && sets.fabrica.visible) W.obreras.forEach(p => p.userData.anima(0, tb));
  };
  return W;
}
