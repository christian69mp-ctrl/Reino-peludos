// Mundo «Los 10 trabajos más asquerosos de la historia» (vídeo 10): un decorado por puesto del ranking.
// Solo se muestra el decorado del lugar activo (más rápido y sin luces de otros sitios).
import { usa, emoji, textoGrande, canvasTex, rnd } from './prehistoria.js';
import { persona, usaS } from './sindormir.js';

let THREE;
const LUGARES = { plato: [0, 0], charca: [100, 0], victoriana: [-100, 0], fullonica: [0, 100], tudor: [0, -100], cloaca: [100, 100],
  consulta: [-100, 100], cementerio: [100, -100], egipto: [-100, -100], pozos: [200, 0] };

export function crea(S, R, T) {
  THREE = T; usa(T); usaS(T);
  const W = { S, apertura: 1, relleno: 3 };
  S.fog = new THREE.Fog(0x101018, 14, 70); S.background = new THREE.Color(0x0a0a12);
  const hemi = new THREE.HemisphereLight(0xdfe8ff, 0x3a3028, 0.6); S.add(hemi);
  const sol = new THREE.DirectionalLight(0xfff2dc, 2.2); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 0.5, far: 60 }); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02;
  S.add(sol); S.add(sol.target);
  const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
  const matT = (tex, r = 0.85) => new THREE.MeshStandardMaterial({ map: tex, roughness: r });
  const caja = (w, h, d, m, x, y, z, padre) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; padre.add(o); return o; };
  const cil = (rt, rb, h, m, x, y, z, padre, seg = 20) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; padre.add(o); return o; };
  const suelo = (tex, w, d, padre, rep = 4) => { tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(rep, rep * d / w); const o = new THREE.Mesh(new THREE.PlaneGeometry(w, d), matT(tex)); o.rotation.x = -Math.PI / 2; o.receiveShadow = true; o.userData.suelo = true; padre.add(o); return o; };
  const tex = {
    adoquin: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#4a4440'; x.fillRect(0, 0, w, h); const r = rnd(3); for (let j = 0; j < 16; j++) for (let i = 0; i < 12; i++) { const g = 90 + r() * 50; x.fillStyle = `rgb(${g},${g - 6},${g - 12})`; x.beginPath(); x.ellipse(i * 44 + (j % 2) * 22 + 20, j * 32 + 16, 19, 13, 0, 0, 7); x.fill(); } }),
    ladrillo: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#5a3a2e'; x.fillRect(0, 0, w, h); const r = rnd(5); for (let j = 0; j < 20; j++) for (let i = 0; i < 9; i++) { x.fillStyle = `rgb(${130 + r() * 40},${60 + r() * 25},${44 + r() * 20})`; x.fillRect(i * 60 + (j % 2) * 30 - 30, j * 26 + 2, 56, 22); } }),
    piedra: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#8a8070'; x.fillRect(0, 0, w, h); const r = rnd(7); for (let i = 0; i < 70; i++) { const g = 120 + r() * 60; x.fillStyle = `rgb(${g},${g - 8},${g - 20})`; x.fillRect(r() * w, r() * h, 40 + r() * 80, 30 + r() * 50); x.strokeStyle = '#5a5246'; x.lineWidth = 3; x.strokeRect(r() * w, r() * h, 60 + r() * 70, 40 + r() * 40); } }),
    arena: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#d8b878'; x.fillRect(0, 0, w, h); const r = rnd(9); for (let i = 0; i < 3000; i++) { x.fillStyle = `rgba(120,80,30,${r() * 0.15})`; x.fillRect(r() * w, r() * h, 2, 2); } }),
    barro: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#4a3a22'; x.fillRect(0, 0, w, h); const r = rnd(11); for (let i = 0; i < 400; i++) { x.fillStyle = `rgba(${30 + r() * 40},${30 + r() * 30},10,${0.3 + r() * 0.4})`; x.beginPath(); x.arc(r() * w, r() * h, 3 + r() * 16, 0, 7); x.fill(); } }),
    madera: canvasTex(512, 512, (x, w, h) => { for (let i = 0; i < 8; i++) { x.fillStyle = ['#7a5232', '#6e4a2c', '#84603a', '#5e3e24'][i % 4]; x.fillRect(0, i * 64, w, 64); x.fillStyle = '#3a2412'; x.fillRect(0, i * 64, w, 3); } }),
    tapiz: canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#7a1420'; x.fillRect(0, 0, w, h); x.strokeStyle = '#e0b040'; x.lineWidth = 8; x.strokeRect(14, 14, w - 28, h - 28); x.fillStyle = '#e0b040'; for (let j = 0; j < 5; j++) { x.beginPath(); x.moveTo(128, 70 + j * 90); x.lineTo(160, 110 + j * 90); x.lineTo(128, 150 + j * 90); x.lineTo(96, 110 + j * 90); x.fill(); } }),
    jeroglifico: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#c8a46a'; x.fillRect(0, 0, w, h); x.font = '56px "Noto Color Emoji"'; const r = rnd(13); const s = ['𓀀', '👁️', '🐍', '🦅', '☥', '🌞', '🪲', '🐊']; x.globalAlpha = 0.55; for (let j = 0; j < 7; j++) for (let i = 0; i < 6; i++) x.fillText(s[Math.floor(r() * s.length)], 20 + i * 84, 70 + j * 70); }),
  };
  const sets = {};
  const nuevo = (nombre) => { const g = new THREE.Group(); const [x, z] = LUGARES[nombre]; g.position.set(x, 0, z); S.add(g); sets[nombre] = g; return g; };
  const luz = (g, col, int, dist, x, y, z, sombra) => { const l = new THREE.PointLight(col, int, dist, 1.5); l.position.set(x, y, z); if (sombra) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); } g.add(l); return l; };
  const llama = (g, x, y, z, s = 1) => { const m = new THREE.Mesh(new THREE.ConeGeometry(0.08 * s, 0.26 * s, 10), new THREE.MeshBasicMaterial({ color: 0xffb040 })); m.position.set(x, y, z); g.add(m); m.userData.llama = (tb) => { m.scale.y = 1 + Math.sin(tb * 17 + x * 3) * 0.18; }; return m; };
  const antorcha = (g, x, y, z) => { cil(0.04, 0.05, 0.6, mat(0x4a2a12), x, y, z, g, 8); llama(g, x, y + 0.42, z, 1.6); return luz(g, 0xff9a40, 9, 9, x, y + 0.6, z); };
  const casa = (g, x, z, w, h, d, m, ry = 0) => { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; g.add(c); caja(w, h, d, m, 0, h / 2, 0, c);
    const ven = mat(0x1a2030, 0.3); for (let k = 0; k < Math.floor(w / 1.6); k++) for (let f = 0; f < Math.floor(h / 2.2) - 0; f++) { const v = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.9), ven); v.position.set(-w / 2 + 0.9 + k * 1.6, 1.6 + f * 2.2, d / 2 + 0.01); c.add(v); }
    caja(w + 0.3, 0.3, d + 0.3, mat(0x2a2a2e, 0.7), 0, h + 0.15, 0, c); return c; };
  // ---------- PLATÓ (gancho y cierre): tablero de ranking
  { const g = nuevo('plato');
    const ps = new THREE.Mesh(new THREE.CircleGeometry(30, 64), new THREE.MeshStandardMaterial({ color: 0x18140e, roughness: 0.3, metalness: 0.6 })); ps.rotation.x = -Math.PI / 2; ps.receiveShadow = true; ps.userData.suelo = true; g.add(ps);
    const an = new THREE.Mesh(new THREE.TorusGeometry(3.2, 0.05, 8, 96), new THREE.MeshBasicMaterial({ color: 0x9adb4a })); an.rotation.x = Math.PI / 2; an.position.y = 0.03; g.add(an);
    const ft = canvasTex(2048, 512, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0a0c04'); gr.addColorStop(1, '#2a3a10'); x.fillStyle = gr; x.fillRect(0, 0, w, h); x.font = '900 120px "Inter Display"'; x.textAlign = 'center'; x.fillStyle = 'rgba(154,219,74,0.18)'; for (let i = 0; i < 10; i++) x.fillText(String(10 - i), 100 + i * 205, 300 + (i % 2) * 90); });
    ft.wrapS = THREE.RepeatWrapping; ft.repeat.set(2, 1);
    const fondo = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 14, 64, 1, true), new THREE.MeshBasicMaterial({ map: ft, side: THREE.BackSide, fog: false })); fondo.position.y = 6; fondo.userData.noSolido = true; g.add(fondo);
    for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; const c = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 7, 8), new THREE.MeshBasicMaterial({ color: k % 2 ? 0xffb030 : 0x9adb4a })); c.position.set(Math.cos(a) * 9, 3.5, Math.sin(a) * 9); g.add(c); }
    const f = new THREE.SpotLight(0xfff0d8, 55, 30, 0.45, 0.5, 1.4); f.position.set(0, 9, 3); f.target.position.set(0, 0, 0); f.castShadow = true; g.add(f); g.add(f.target); }
  // ---------- CHARCA (sanguijuelas): barro, agua verdosa, juncos, niebla gris
  { const g = nuevo('charca'); suelo(tex.barro, 60, 60, g, 6);
    const agua = new THREE.Mesh(new THREE.CircleGeometry(4.2, 48), new THREE.MeshStandardMaterial({ color: 0x3a4a22, roughness: 0.1, metalness: 0.3, transparent: true, opacity: 0.85 })); agua.rotation.x = -Math.PI / 2; agua.position.set(1.5, 0.04, -2.5); agua.userData.noSolido = true; g.add(agua);
    const r = rnd(21); for (let i = 0; i < 70; i++) { const a = r() * 7, d = 4 + r() * 2.5; const j = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.025, 1 + r() * 0.9, 5), mat(0x6a7a30)); j.position.set(1.5 + Math.cos(a) * d, 0.6, -2.5 + Math.sin(a) * d); j.rotation.z = (r() - 0.5) * 0.3; g.add(j); }
    for (let i = 0; i < 12; i++) { const a = r() * 7, d = 12 + r() * 10; const t = new THREE.Group(); t.position.set(Math.cos(a) * d, 0, Math.sin(a) * d - 6); g.add(t); cil(0.15, 0.25, 4, mat(0x3a2a1a), 0, 2, 0, t, 8); const c = new THREE.Mesh(new THREE.SphereGeometry(1.6, 10, 8), mat(0x3a4a2a, 1)); c.position.y = 4.4; c.castShadow = true; t.add(c); } }
  // ---------- CALLE VICTORIANA (caca de perro / ratas): adoquines, ladrillo, farolas de gas
  { const g = nuevo('victoriana'); suelo(tex.adoquin, 30, 40, g, 5);
    const lad = matT(tex.ladrillo); tex.ladrillo.wrapS = tex.ladrillo.wrapT = THREE.RepeatWrapping; tex.ladrillo.repeat.set(3, 3);
    for (let k = 0; k < 4; k++) { casa(g, -8 + k * 5.4, -6, 5, 7 + (k % 2) * 2, 4, lad); casa(g, -8 + k * 5.4, 9, 5, 6 + (k % 3), 4, lad, Math.PI); }
    W.farolasV = []; for (const x of [-5, 3]) { cil(0.06, 0.08, 3.6, mat(0x1a1a1a, 0.5, 0.6), x, 1.8, -3.4, g, 8); const b = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.44, 0.34), new THREE.MeshBasicMaterial({ color: 0xffd080 })); b.position.set(x, 3.8, -3.4); g.add(b); W.farolasV.push(luz(g, 0xffc070, 0, 12, x, 3.6, -3.2)); }
    cil(0.3, 0.26, 0.6, mat(0x5a4a3a, 0.8), 2.4, 0.3, -2.4, g, 14); caja(1.1, 0.8, 0.8, mat(0x6a4a2a), -3.4, 0.4, -4.4, g); }
  // ---------- FULLONICA (Roma): patio con columnas, tinas de orina, ánforas
  { const g = nuevo('fullonica'); suelo(tex.piedra, 30, 30, g, 4);
    for (let k = 0; k < 6; k++) { cil(0.32, 0.36, 4.2, mat(0xe8e0d0, 0.6), -7.5 + k * 3, 2.1, -5, g, 16); }
    caja(18, 0.5, 1.2, mat(0xe0d4c0, 0.7), 0, 4.4, -5, g); caja(18, 5, 0.3, mat(0xc87a50, 0.9), 0, 2.5, -7, g);
    const pis = new THREE.MeshStandardMaterial({ color: 0xd8c030, roughness: 0.15, metalness: 0.1 });
    for (const [x, z] of [[1.8, -1.6], [3.6, -2.6], [-2.4, -2.8]]) { cil(0.75, 0.65, 0.8, mat(0x9a7a5a, 0.8), x, 0.4, z, g); const l = new THREE.Mesh(new THREE.CircleGeometry(0.68, 24), pis); l.rotation.x = -Math.PI / 2; l.position.set(x, 0.78, z); g.add(l); }
    for (let k = 0; k < 5; k++) { const a = new THREE.Group(); a.position.set(-5 + k * 0.6, 0, -6.2); g.add(a); const c = new THREE.Mesh(new THREE.SphereGeometry(0.3, 14, 10), mat(0xb0603a, 0.7)); c.scale.set(1, 1.6, 1); c.position.y = 0.5; c.castShadow = true; a.add(c); }
    for (let k = 0; k < 3; k++) { const tela = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.0), new THREE.MeshStandardMaterial({ color: [0xf2f0e8, 0xc04040, 0x4060c0][k], side: THREE.DoubleSide, roughness: 1 })); tela.position.set(-4 + k * 1.8, 3.2, -4.2); g.add(tela); } }
  // ---------- PALACIO TUDOR: tapices rojos, suelo de madera, el «taburete» del rey, velas
  { const g = nuevo('tudor'); suelo(tex.madera, 16, 14, g, 3);
    const piedraM = matT(tex.piedra); caja(16, 6, 0.3, piedraM, 0, 3, -5, g); caja(0.3, 6, 14, piedraM, -8, 3, 2, g); caja(0.3, 6, 14, piedraM, 8, 3, 2, g);
    for (const x of [-5, -1.6, 1.6, 5]) { const t = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 3.2), matT(tex.tapiz, 1)); t.position.set(x, 3.2, -4.84); g.add(t); }
    const tab = new THREE.Group(); tab.position.set(2.2, 0, -2.6); g.add(tab); caja(0.9, 0.7, 0.7, mat(0x3a1a0a, 0.5), 0, 0.35, 0, tab); caja(0.94, 0.08, 0.74, mat(0x6a1020, 0.9), 0, 0.74, 0, tab);
    caja(0.9, 1.1, 0.1, mat(0x3a1a0a, 0.5), 0, 1.2, -0.32, tab); const cor = emoji('👑', 0.45); cor.position.set(0, 1.95, -0.3); tab.add(cor);
    W.lucesTudor = [antorcha(g, -7.6, 2.2, -2), antorcha(g, 7.6, 2.2, -2)]; for (const x of [-3, 0]) { cil(0.04, 0.04, 0.3, mat(0xf4f0e0), x, 1.15, -4.4, g, 8); llama(g, x, 1.36, -4.4); } caja(4.2, 1.0, 0.8, mat(0x4a2a14), -1.5, 0.5, -4.4, g); }
  // ---------- CLOACA de Londres: túnel de ladrillo, canal de agua sucia
  { const g = nuevo('cloaca');
    const tl = canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#2a201a'; x.fillRect(0, 0, w, h); const r = rnd(31); for (let j = 0; j < 20; j++) for (let i = 0; i < 9; i++) { x.fillStyle = `rgb(${70 + r() * 30},${46 + r() * 20},${32 + r() * 15})`; x.fillRect(i * 60 + (j % 2) * 30 - 30, j * 26 + 2, 56, 22); } });
    tl.wrapS = tl.wrapT = THREE.RepeatWrapping; tl.repeat.set(4, 10);
    const tunel = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.2, 60, 32, 1, true, Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ map: tl, roughness: 0.9, side: THREE.BackSide })); tunel.rotation.x = Math.PI / 2; tunel.receiveShadow = true; tunel.userData.noSolido = true; g.add(tunel);
    const sueloC = suelo(tl.clone(), 6.4, 60, g, 2); sueloC.position.y = 0.01;
    const agua = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 60), new THREE.MeshStandardMaterial({ color: 0x3a3a1a, roughness: 0.05, metalness: 0.4 })); agua.rotation.x = -Math.PI / 2; agua.position.set(1.6, 0.03, 0); agua.userData.noSolido = true; g.add(agua);
    W.aguaCloaca = agua; luz(g, 0xffb060, 22, 14, -1, 2.2, 1.8, true); luz(g, 0x8aaa5a, 12, 20, 1, 2.4, -6); luz(g, 0xffa050, 10, 14, 0, 2.4, 7); }
  // ---------- CONSULTA medieval: estanterías con frascos, mesa con la orina al trasluz
  { const g = nuevo('consulta'); suelo(tex.madera, 14, 12, g, 3);
    const p = matT(tex.piedra); caja(14, 5, 0.3, p, 0, 2.5, -4.5, g); caja(0.3, 5, 12, p, -7, 2.5, 1, g);
    for (let f = 0; f < 3; f++) { caja(4, 0.08, 0.5, mat(0x5a3a1e), -3.5, 1.2 + f * 0.8, -4.1, g); for (let k = 0; k < 6; k++) { const fr = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.12, 0.34, 12), new THREE.MeshStandardMaterial({ color: [0xd8c030, 0xb08a20, 0xe0d040, 0x8ab040][(k + f) % 4], roughness: 0.1, transparent: true, opacity: 0.8 })); fr.position.set(-5.2 + k * 0.66, 1.42 + f * 0.8, -4.1); g.add(fr); } }
    caja(2.2, 0.1, 1.1, mat(0x6a4422, 0.6), 1.6, 0.95, -2.2, g); for (const [x, z] of [[0.6, -2.6], [2.6, -2.6], [0.6, -1.8], [2.6, -1.8]]) caja(0.08, 0.95, 0.08, mat(0x4a2a12), x, 0.47, z, g);
    const matraz = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 12), new THREE.MeshStandardMaterial({ color: 0xe8c830, roughness: 0.05, transparent: true, opacity: 0.85, emissive: 0x403000 })); matraz.position.set(1.5, 1.18, -2.2); g.add(matraz);
    const ventana = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.8), new THREE.MeshBasicMaterial({ color: 0xfff4d0 })); ventana.position.set(2.5, 2.6, -4.34); g.add(ventana);
    const sl = new THREE.SpotLight(0xfff0c8, 30, 14, 0.5, 0.6, 1.2); sl.position.set(2.5, 2.6, -4.2); sl.target.position.set(0.5, 0, 0.5); sl.castShadow = true; g.add(sl); g.add(sl.target); antorcha(g, -6.6, 2, -1); }
  // ---------- CEMENTERIO de noche: lápidas, jaula de hierro (mortsafe), luna, niebla
  { const g = nuevo('cementerio'); suelo(tex.barro, 50, 50, g, 6);
    const r = rnd(41); const lap = mat(0x7a7a80, 0.9);
    for (let i = 0; i < 18; i++) { const x = -8 + (i % 6) * 3 + r() * 0.6, z = -9 + Math.floor(i / 6) * 3.4; if (Math.abs(x) < 2 && z > -4) continue; const l = caja(0.7, 1 + r() * 0.5, 0.18, lap, x, 0.6, z, g); l.rotation.z = (r() - 0.5) * 0.2; l.rotation.y = (r() - 0.5) * 0.3; }
    const jaula = new THREE.Group(); jaula.position.set(2.2, 0, -2.4); g.add(jaula); const hierro = mat(0x2a2a2e, 0.4, 0.8);
    for (let k = 0; k < 9; k++) { cil(0.025, 0.025, 1.3, hierro, -0.9 + k * 0.225, 0.65, -0.6, jaula, 6); cil(0.025, 0.025, 1.3, hierro, -0.9 + k * 0.225, 0.65, 0.6, jaula, 6); }
    caja(1.9, 0.05, 1.3, hierro, 0, 1.3, 0, jaula);
    const tumba = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.25, 2.0), mat(0x3a2a18)); tumba.position.set(-1.8, 0.12, -1.6); g.add(tumba);
    const luna = new THREE.Mesh(new THREE.SphereGeometry(2, 20, 14), new THREE.MeshBasicMaterial({ color: 0xf0f4ff, fog: false })); luna.position.set(-14, 16, -40); g.add(luna);
    const ll = new THREE.DirectionalLight(0x8aa0ff, 0.9); ll.position.set(-6, 10, -6); ll.target.position.set(0, 0, 0); g.add(ll); g.add(ll.target); W.farolCem = luz(g, 0xffb060, 10, 10, -0.6, 1.4, 0.6, true);
    for (let i = 0; i < 8; i++) { const t = new THREE.Group(); t.position.set(-12 + i * 3.4, 0, -14 - r() * 4); g.add(t); cil(0.12, 0.2, 5, mat(0x1a1410), 0, 2.5, 0, t, 6); } }
  // ---------- TALLER EGIPCIO: arenisca con jeroglíficos, mesa de embalsamar, vasos canopos, antorchas
  { const g = nuevo('egipto'); suelo(tex.arena, 16, 14, g, 3);
    const jt = matT(tex.jeroglifico); tex.jeroglifico.wrapS = THREE.RepeatWrapping; tex.jeroglifico.repeat.set(3, 1); caja(16, 5, 0.3, jt, 0, 2.5, -5, g); caja(0.3, 5, 14, matT(tex.arena), -8, 2.5, 2, g);
    for (const x of [-4, 4]) cil(0.45, 0.5, 5, mat(0xd8b878, 0.8), x, 2.5, -4.2, g, 16);
    caja(2.4, 0.16, 0.9, mat(0xc8a46a, 0.7), 1.8, 0.85, -2.2, g); caja(2.2, 0.8, 0.7, mat(0xb08a50, 0.8), 1.8, 0.4, -2.2, g);
    const momia = new THREE.Mesh(new THREE.CapsuleGeometry(0.22, 1.4, 6, 14), matT(canvasTex(128, 256, (x, w, h) => { x.fillStyle = '#e8dcc0'; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(140,110,70,0.6)'; x.lineWidth = 3; for (let i = 0; i < 30; i++) { x.beginPath(); x.moveTo(0, i * 9); x.lineTo(w, i * 9 + 14); x.stroke(); } }), 1));
    momia.rotation.z = Math.PI / 2; momia.position.set(1.8, 1.16, -2.2); momia.castShadow = true; g.add(momia);
    for (let k = 0; k < 4; k++) { const v = cil(0.1, 0.08, 0.34, mat(0xe0d0b0, 0.6), 3.4 + k * 0.28, 1.1, -2.6, g, 12); const tapa = new THREE.Mesh(new THREE.SphereGeometry(0.09, 10, 8), mat([0x2a6a8a, 0xc8a020, 0x8a3a2a, 0x3a3a3a][k])); tapa.position.set(3.4 + k * 0.28, 1.33, -2.6); g.add(tapa); }
    antorcha(g, -7.6, 2, -2); antorcha(g, 6, 2, -4.6); }
  // ---------- POZOS NEGROS (Tudor, de noche): calle con el pozo, carro y cubos
  { const g = nuevo('pozos'); suelo(tex.barro, 30, 30, g, 5);
    const lad = matT(tex.ladrillo); casa(g, -6, -7, 6, 6, 4, mat(0xd8c8a0, 0.9)); casa(g, 1, -7, 5, 7, 4, mat(0xc8b890, 0.9)); casa(g, 7, -7, 5, 6, 4, mat(0xd8c8a0, 0.9));
    const brocal = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.18, 10, 28), matT(tex.piedra)); brocal.rotation.x = Math.PI / 2; brocal.position.set(2, 0.18, -2.4); brocal.castShadow = true; g.add(brocal);
    const fondo = new THREE.Mesh(new THREE.CircleGeometry(0.92, 28), new THREE.MeshStandardMaterial({ color: 0x3a2a10, roughness: 0.2 })); fondo.rotation.x = -Math.PI / 2; fondo.position.set(2, 0.06, -2.4); fondo.userData.noSolido = true; g.add(fondo);
    const carro = new THREE.Group(); carro.position.set(-2.6, 0, -3.2); g.add(carro); caja(2.0, 0.6, 1.1, mat(0x5a3a1e), 0, 0.9, 0, carro);
    for (const z of [-0.62, 0.62]) { const rd = new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.06, 6, 18), mat(0x3a2410)); rd.position.set(0, 0.45, z); carro.add(rd); }
    for (let k = 0; k < 3; k++) cil(0.18, 0.14, 0.36, mat(0x6a5a40, 0.8), -1 + k * 0.5, 0.18, -1.6, g, 12);
    antorcha(g, -0.4, 1.6, -1.2); antorcha(g, 4.4, 1.6, -3.6);
    const luna = new THREE.Mesh(new THREE.SphereGeometry(1.6, 20, 14), new THREE.MeshBasicMaterial({ color: 0xf0f4ff, fog: false })); luna.position.set(10, 14, -30); g.add(luna); }
  // ---------- sólidos para la cámara
  W.solidos = [];
  S.traverse(o => { if (o.isMesh && !o.userData.suelo && !o.userData.noSolido && !(o.material && (o.material.transparent || o.material.side === THREE.BackSide))) W.solidos.push(o); });
  const AMB = {   // fondo, niebla, hemisferio, sol
    plato: [0x080a04, 14, 70, 0.15, null], charca: [0x8a9088, 8, 45, 0.9, 1.4], victoriana: [0x9aa0a8, 12, 55, 0.8, 1.8],
    fullonica: [0x9ac8f0, 20, 80, 0.9, 2.6], tudor: [0x100806, 12, 50, 0.35, null], cloaca: [0x0a0c08, 6, 30, 0.35, null],
    consulta: [0x120c08, 12, 50, 0.3, null], cementerio: [0x0a0e1c, 6, 34, 0.18, null], egipto: [0x2a1a0a, 12, 50, 0.4, null], pozos: [0x080a14, 8, 40, 0.15, null],
  };
  W.lugar = (nombre, hud, tb, d) => {
    const n = LUGARES[nombre] ? nombre : 'plato';
    for (const k in sets) sets[k].visible = k === n;
    const noche = d.noche || ['cementerio', 'pozos'].includes(n);
    const [bg, fn, ff, hi, si] = AMB[n];
    S.background.setHex(d.noche ? 0x0a0e1c : bg); S.fog.color.copy(S.background); S.fog.near = fn; S.fog.far = ff;
    hemi.intensity = d.noche ? 0.15 : hi; hemi.color.setHex(noche ? 0x6070b0 : 0xdfe8ff);
    const [cx, cz] = LUGARES[n]; sol.visible = !!si && !d.noche; if (si) sol.intensity = si; sol.position.set(cx + 10, 14, cz + 8); sol.target.position.set(cx, 0, cz);
    if (W.farolasV) W.farolasV.forEach(l => l.intensity = d.noche ? 16 : 0);
    W.relleno = n === 'cloaca' ? 4 : noche ? 4.5 : 3; W.apertura = n === 'plato' ? 1.2 : 1;
  };
  W.limita = (v, lugar) => {
    const [cx, cz] = LUGARES[lugar] || [0, 0]; const dx = v.x - cx, dz = v.z - cz;
    if (lugar === 'tudor' || lugar === 'egipto') { v.x = cx + Math.min(7.5, Math.max(-7.5, dx)); v.z = cz + Math.max(-4.6, dz); v.y = Math.min(4.6, v.y); }
    if (lugar === 'consulta') { v.x = cx + Math.max(-6.6, dx); v.z = cz + Math.max(-4.1, dz); v.y = Math.min(4.6, v.y); }
    if (lugar === 'cloaca') { v.x = cx + Math.min(2.4, Math.max(-2.4, dx)); v.y = Math.min(2.6, Math.max(0.5, v.y)); }
    if (lugar === 'fullonica') { v.z = cz + Math.max(-6.6, dz); }
    if (lugar === 'victoriana') { v.z = cz + Math.min(6.5, Math.max(-3.6, dz)); }
    if (lugar === 'plato') { const r = Math.hypot(dx, dz); if (r > 14) { v.x = cx + dx * 14 / r; v.z = cz + dz * 14 / r; } }
  };
  W.atrezo = (a) => {
    let o;
    if (a.e) o = emoji(a.e, a.tam || 1.2);
    else if (a.m === 'texto') o = textoGrande(a.txt, a.col);
    else if (a.m === 'persona') o = persona(a);
    else o = new THREE.Group();
    const [cx, cz] = LUGARES[a.lugar || 'plato'] || [0, 0];
    o.position.set((a.x || 0) + (a.lugar ? cx : 0), a.y || 0, (a.z || 0) + (a.lugar ? cz : 0));
    o.rotation.y = a.ry || 0;
    if (a.gira) { const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.rotation.y = (a.ry || 0) + lt * a.gira; prev && prev(lt, tb); }; }
    if (a.flota) { const y0 = o.position.y; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.y = y0 + Math.sin(tb * 2) * 0.08; prev && prev(lt, tb); }; }
    return o;
  };
  W.anima = (tb) => { S.traverse(o => { if (o.userData.llama) o.userData.llama(tb); }); };
  return W;
}
