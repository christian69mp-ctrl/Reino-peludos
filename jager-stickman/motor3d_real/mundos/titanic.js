// Mundo «¿Sobrevivirías un día en el Titanic?» (vídeo 11). Un decorado por lugar; solo se ve el activo.
// Día/noche según la hora del HUD (["DOM 14 ABR", "23:40", vida, ...]). Modelos animados por escena: barco (se hunde y se parte), iceberg, bote.
import { usa, emoji, textoGrande, canvasTex, rnd } from './prehistoria.js';
import { persona, usaS } from './sindormir.js';

let THREE;
const LUGARES = { camarote: [0, 0], cubierta: [100, 0], lujo: [-100, 0], radio: [0, 100], cofa: [100, 100], mar: [-100, 100],
  pecio: [0, -100], plato: [100, -100], comedor: [-100, -100] };
const horaNum = (h) => { if (!h || typeof h !== 'string') return null; const m = h.match(/(\d+):(\d+)/); return m ? +m[1] + m[2] / 60 : null; };

export function crea(S, R, T) {
  THREE = T; usa(T); usaS(T);
  const W = { S, apertura: 1, relleno: 3 };
  S.fog = new THREE.Fog(0x9ab8d8, 20, 120); S.background = new THREE.Color(0x9ab8d8);
  const hemi = new THREE.HemisphereLight(0xdfe8ff, 0x2a3040, 0.7); S.add(hemi);
  const sol = new THREE.DirectionalLight(0xfff2dc, 2.4); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10, near: 0.5, far: 70 }); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02;
  S.add(sol); S.add(sol.target);
  const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
  const matT = (tex, r = 0.85) => new THREE.MeshStandardMaterial({ map: tex, roughness: r });
  const brillo = (c) => new THREE.MeshBasicMaterial({ color: c });
  const caja = (w, h, d, m, x, y, z, padre) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; padre.add(o); return o; };
  const cil = (rt, rb, h, m, x, y, z, padre, seg = 20) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; padre.add(o); return o; };
  const suelo = (tx, w, d, padre, rep = 4) => { tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(rep, rep * d / w); const o = new THREE.Mesh(new THREE.PlaneGeometry(w, d), matT(tx)); o.rotation.x = -Math.PI / 2; o.receiveShadow = true; o.userData.suelo = true; padre.add(o); return o; };
  const tex = {
    tablas: canvasTex(512, 512, (x, w, h) => { const r = rnd(3); for (let i = 0; i < 16; i++) { const g = 150 + r() * 30; x.fillStyle = `rgb(${g},${g - 30},${g - 70})`; x.fillRect(0, i * 32, w, 32); x.fillStyle = '#4a3420'; x.fillRect(0, i * 32, w, 2); for (let k = 0; k < 3; k++) x.fillRect(r() * w, i * 32, 2, 32); } }),
    chapa: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#e8e4d8'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(0,0,0,0.12)'; for (let j = 0; j < 4; j++) { x.fillRect(0, j * 128, w, 3); for (let i = 0; i < 16; i++) { x.beginPath(); x.arc(i * 32 + 16, j * 128 + 10, 3, 0, 7); x.fill(); } } }),
    alfombra: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#6a1418'; x.fillRect(0, 0, w, h); x.strokeStyle = '#c8a040'; x.lineWidth = 4; for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { x.beginPath(); x.arc(i * 128 + 64, j * 128 + 64, 40, 0, 7); x.stroke(); x.beginPath(); x.moveTo(i * 128 + 64, j * 128 + 14); x.lineTo(i * 128 + 114, j * 128 + 64); x.lineTo(i * 128 + 64, j * 128 + 114); x.lineTo(i * 128 + 14, j * 128 + 64); x.closePath(); x.stroke(); } }),
    roble: canvasTex(512, 512, (x, w, h) => { const r = rnd(7); x.fillStyle = '#6a4424'; x.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { x.strokeStyle = `rgba(40,20,8,${0.2 + r() * 0.3})`; x.lineWidth = 1 + r() * 2; x.beginPath(); const y = r() * h; x.moveTo(0, y); x.bezierCurveTo(w / 3, y + r() * 20 - 10, w * 2 / 3, y + r() * 20 - 10, w, y); x.stroke(); } }),
    linoleo: canvasTex(512, 512, (x, w, h) => { for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { x.fillStyle = (i + j) % 2 ? '#b8a888' : '#7a2a22'; x.fillRect(i * 64, j * 64, 64, 64); } }),
    arena: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#3a4a50'; x.fillRect(0, 0, w, h); const r = rnd(9); for (let i = 0; i < 2500; i++) { x.fillStyle = `rgba(200,220,220,${r() * 0.12})`; x.fillRect(r() * w, r() * h, 3, 3); } }),
    olas: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#1a3a5a'; x.fillRect(0, 0, w, h); const r = rnd(11); for (let i = 0; i < 260; i++) { x.strokeStyle = `rgba(${150 + r() * 80},${190 + r() * 50},255,${0.08 + r() * 0.18})`; x.lineWidth = 2; const px = r() * w, py = r() * h, l = 10 + r() * 30; x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px + l / 2, py - 4, px + l, py); x.stroke(); } }),
  };
  tex.olas.wrapS = tex.olas.wrapT = THREE.RepeatWrapping; tex.olas.repeat.set(40, 40);
  const sets = {};
  const nuevo = (nombre) => { const g = new THREE.Group(); const [x, z] = LUGARES[nombre]; g.position.set(x, 0, z); S.add(g); sets[nombre] = g; return g; };
  const luz = (g, col, int, dist, x, y, z, sombra) => { const l = new THREE.PointLight(col, int, dist, 1.5); l.position.set(x, y, z); if (sombra) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); } g.add(l); return l; };
  const mares = [];
  const mar = (g, y, col = 0x1a3a5a) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(700, 700), new THREE.MeshStandardMaterial({ color: col, map: tex.olas, roughness: 0.18, metalness: 0.35 })); m.rotation.x = -Math.PI / 2; m.position.y = y; m.userData.suelo = true; g.add(m); mares.push(m); return m; };
  const estrellas = (g) => { const n = 900, p = new Float32Array(n * 3), r = rnd(31); for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, e = 0.05 + r() * 1.3, d = 180; p[i * 3] = Math.cos(a) * Math.cos(e) * d; p[i * 3 + 1] = Math.sin(e) * d; p[i * 3 + 2] = Math.sin(a) * Math.cos(e) * d; }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); const s = new THREE.Points(geo, new THREE.PointsMaterial({ color: 0xffffff, size: 0.9, fog: false })); s.userData.noSolido = true; g.add(s); return s; };
  const remaches = (g, w, h, x, y, z, ry = 0) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), matT(tex.chapa, 0.6)); p.position.set(x, y, z); p.rotation.y = ry; p.receiveShadow = true; g.add(p); return p; };
  const salvavidas = (g, x, y, z, ry = 0) => { const s = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.09, 10, 24), mat(0xf4f0e8, 0.6)); s.position.set(x, y, z); s.rotation.y = ry; s.castShadow = true; g.add(s);
    for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.095, 10, 4, 0.35), mat(0xc81a1a, 0.6)); b.rotation.copy(s.rotation); b.rotateZ(k * Math.PI / 2 - 0.17); b.position.copy(s.position); g.add(b); } return s; };

  // ---------- CAMAROTE DE 3.ª: literas con sábanas, lavabo, ojo de buey, bombilla
  { const g = nuevo('camarote');
    suelo(tex.linoleo, 9, 9, g, 3);
    remaches(g, 9, 3.4, 0, 1.7, -4.5); remaches(g, 9, 3.4, -4.5, 1.7, 0, Math.PI / 2); remaches(g, 9, 3.4, 4.5, 1.7, 0, -Math.PI / 2);
    const techo = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), mat(0xe8e4d8)); techo.rotation.x = Math.PI / 2; techo.position.y = 3.4; g.add(techo);
    cil(0.06, 0.06, 9, mat(0x8a8a80, 0.4, 0.6), 0, 3.2, -4.2, g, 8).rotation.z = Math.PI / 2;
    for (const x of [-3.2, 3.2]) { const lb = new THREE.Group(); lb.position.set(x, 0, -3.3); g.add(lb);
      for (const y of [0.45, 1.75]) { caja(1.0, 0.12, 2.1, mat(0xf0f0f0, 0.9), 0, y, 0, lb); caja(1.04, 0.2, 2.14, mat(0x6a4a2a), 0, y - 0.14, 0, lb); caja(0.7, 0.14, 0.4, mat(0xffffff), 0, y + 0.12, -0.8, lb); caja(1.02, 0.06, 1.2, mat(0x3a5a8a, 0.9), 0, y + 0.08, 0.35, lb); }
      for (const dz of [-1.05, 1.05]) caja(0.08, 2.4, 0.08, mat(0x3a2a1a), 0.5 * Math.sign(-x), 1.2, dz, lb); }
    caja(0.8, 0.1, 0.5, mat(0xf4f4f4, 0.2), 0.2, 1.0, -4.2, g); cil(0.03, 0.03, 0.3, mat(0xaaaaaa, 0.3, 0.8), 0.2, 1.2, -4.38, g, 8); caja(0.5, 0.7, 0.04, mat(0xb8d0e0, 0.05, 0.9), 0.2, 1.75, -4.46, g);
    const ojo = new THREE.Mesh(new THREE.CircleGeometry(0.38, 32), new THREE.MeshBasicMaterial({ color: 0x8ac4f0 })); ojo.position.set(-1.6, 1.9, -4.48); g.add(ojo); W.ojoBuey = ojo;
    const aro = new THREE.Mesh(new THREE.TorusGeometry(0.4, 0.06, 10, 32), mat(0xb08a3a, 0.3, 0.9)); aro.position.copy(ojo.position); g.add(aro);
    const bomb = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 10), brillo(0xfff0c0)); bomb.position.set(0, 3.05, -1); g.add(bomb); W.luzCamarote = luz(g, 0xffe2b0, 10, 12, 0, 2.9, -1, true);
    caja(0.9, 0.5, 0.5, mat(0x6a3a1a), 2.2, 0.25, 0.4, g); caja(0.92, 0.06, 0.52, mat(0x3a2010), 2.2, 0.5, 0.4, g); }

  // ---------- CUBIERTA: tablas, barandilla, botes en pescantes, chimeneas; el mar 12 m abajo
  { const g = nuevo('cubierta');
    suelo(tex.tablas, 60, 18, g, 10).position.z = 4;
    mar(g, -12);
    for (let i = -30; i <= 30; i += 1.2) { cil(0.025, 0.025, 1.05, mat(0xf0f0f0, 0.5, 0.2), i, 0.52, -4.9, g, 6); }
    caja(60, 0.08, 0.1, mat(0x6a4424, 0.5), 0, 1.06, -4.9, g); caja(60, 0.04, 0.04, mat(0xf0f0f0), 0, 0.55, -4.9, g);
    W.botes = []; for (const x of [-12, -4.5, 4.5, 12]) { const b = bote(); b.position.set(x, 1.7, -5.3); b.scale.setScalar(0.9); g.add(b); W.botes.push(b);
      for (const dx of [-2.6, 2.6]) { const p = cil(0.06, 0.06, 2.6, mat(0xf0f0f0, 0.5), x + dx, 1.3, -4.6, g, 8); p.rotation.x = -0.25; } }
    const sup = caja(60, 3.6, 3, matT(tex.chapa, 0.6), 0, 1.8, 14, g); tex.chapa.wrapS = THREE.RepeatWrapping; tex.chapa.repeat.set(1, 1);
    for (let k = 0; k < 30; k++) { const v = new THREE.Mesh(new THREE.CircleGeometry(0.22, 18), brillo(0x30384a)); v.position.set(-29 + k * 2, 2.2, 12.49); v.rotation.y = Math.PI; g.add(v); v.userData.ventana = true; }
    for (let k = 0; k < 4; k++) { const ch = cil(1.5, 1.5, 9, mat(0xd8a040, 0.6), -15 + k * 10, 8, 20, g, 28); ch.scale.z = 0.7; const tp = cil(1.52, 1.52, 2, mat(0x141414, 0.6), -15 + k * 10, 11.6, 20, g, 28); tp.scale.z = 0.7; }
    for (const x of [-8, 8]) { cil(0.04, 0.05, 2.8, mat(0x1a1a1a, 0.4, 0.6), x, 1.4, 10.8, g, 8); const f = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10), brillo(0xffe0a0)); f.position.set(x, 2.9, 10.8); g.add(f); }
    W.lucesCub = [luz(g, 0xffd8a0, 0, 14, -8, 2.9, 10.4), luz(g, 0xffd8a0, 0, 14, 8, 2.9, 10.4), luz(g, 0xffd8a0, 0, 12, 0, 3.4, 2)];
    for (let k = 0; k < 3; k++) { caja(1.8, 0.08, 0.5, mat(0x6a4424), -6 + k * 6, 0.45, 11.5, g); caja(1.8, 0.5, 0.08, mat(0x6a4424), -6 + k * 6, 0.75, 11.75, g); }
    salvavidas(g, 2, 2.4, 12.45, Math.PI); salvavidas(g, -10, 2.4, 12.45, Math.PI);
    W.estrCub = estrellas(g); }

  // ---------- 1.ª CLASE: gran escalera, cúpula de cristal, lámpara de araña, alfombra
  { const g = nuevo('lujo');
    suelo(tex.alfombra, 24, 24, g, 4);
    const rob = matT(tex.roble, 0.5);
    for (const [x, z, ry, w] of [[0, -8, 0, 24], [-12, 0, Math.PI / 2, 24], [12, 0, -Math.PI / 2, 24]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, 7), rob); p.position.set(x, 3.5, z); p.rotation.y = ry; p.receiveShadow = true; g.add(p); }
    for (let k = 0; k < 10; k++) { caja(5, 0.22, 0.5, rob, 0, 0.11 + k * 0.22, -3.2 - k * 0.5, g); }
    for (const x of [-2.6, 2.6]) { for (let k = 0; k < 10; k++) cil(0.04, 0.05, 0.9, mat(0xc8a040, 0.3, 0.8), x, 0.55 + k * 0.22, -3.2 - k * 0.5, g, 6); const pa = caja(0.12, 0.1, 5.2, rob, x, 1.1 + 1.1, -5.4, g); pa.rotation.x = Math.atan2(2.2, 5); }
    caja(10, 0.1, 3, rob, 0, 2.2, -7, g);
    const reloj = new THREE.Mesh(new THREE.CircleGeometry(0.6, 32), mat(0xf4ecd8, 0.3)); reloj.position.set(0, 4.2, -7.98); g.add(reloj); caja(1.8, 1.8, 0.1, mat(0xc8a040, 0.3, 0.8), 0, 4.2, -7.99, g);
    const cup = new THREE.Mesh(new THREE.SphereGeometry(6, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0xd8ecff, emissive: 0x8ab0d0, emissiveIntensity: 0.6, roughness: 0.1, side: THREE.BackSide })); cup.position.y = 7; cup.scale.y = 0.35; g.add(cup);
    const ara = new THREE.Group(); ara.position.set(0, 5.6, -1); g.add(ara);
    for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2; const c = new THREE.Mesh(new THREE.SphereGeometry(0.09, 10, 8), brillo(0xfff2c8)); c.position.set(Math.cos(a) * 0.9, 0, Math.sin(a) * 0.9); ara.add(c); }
    const anillo = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.04, 8, 40), mat(0xd8b050, 0.2, 0.9)); anillo.rotation.x = Math.PI / 2; ara.add(anillo);
    luz(g, 0xfff0d0, 22, 18, 0, 5.2, -1, true);
    for (const x of [-7, 7]) { cil(0.3, 0.34, 7, mat(0xf0e8d8, 0.4), x, 3.5, -2, g, 16); cil(0.45, 0.45, 0.3, mat(0xc8a040, 0.3, 0.8), x, 6.9, -2, g, 16); }
    for (const x of [-9, 9]) { const pal = new THREE.Group(); pal.position.set(x, 0, 2); g.add(pal); cil(0.3, 0.22, 0.6, mat(0x8a5a3a), 0, 0.3, 0, pal, 12); for (let k = 0; k < 6; k++) { const h = new THREE.Mesh(new THREE.ConeGeometry(0.12, 1.4, 6), mat(0x2a6a2a)); h.position.set(Math.cos(k) * 0.3, 1.2, Math.sin(k) * 0.3); h.rotation.z = Math.cos(k) * 0.7; h.rotation.x = Math.sin(k) * 0.7; pal.add(h); } } }

  // ---------- SALA DE RADIO (Marconi): mesa, manipulador, cascos, mensajes pinchados
  { const g = nuevo('radio');
    suelo(tex.linoleo, 10, 10, g, 3);
    remaches(g, 10, 3.4, 0, 1.7, -4); remaches(g, 10, 3.4, -4.5, 1.7, 0, Math.PI / 2); remaches(g, 10, 3.4, 4.5, 1.7, 0, -Math.PI / 2);
    caja(3.4, 0.08, 1.1, mat(0x5a3a1e, 0.6), 1.0, 1.0, -3.3, g); for (const x of [-0.6, 2.6]) caja(0.08, 1.0, 1.0, mat(0x3a2410), x, 0.5, -3.3, g);
    caja(1.4, 0.9, 0.5, mat(0x1a1a1a, 0.4, 0.4), 0.3, 1.5, -3.6, g); for (let k = 0; k < 5; k++) { const d = cil(0.08, 0.08, 0.05, mat(0xd8c8a0, 0.3, 0.6), -0.2 + k * 0.25, 1.6, -3.33, g, 14); d.rotation.x = Math.PI / 2; }
    caja(0.3, 0.05, 0.16, mat(0x2a2a2a, 0.3, 0.8), 1.6, 1.07, -3.1, g); const tecla = caja(0.2, 0.03, 0.04, mat(0xc8a040, 0.3, 0.9), 1.6, 1.13, -3.1, g); W.tecla = tecla;
    const casco = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.025, 8, 24, Math.PI), mat(0x1a1a1a, 0.4)); casco.position.set(2.2, 1.18, -3.1); g.add(casco);
    const r = rnd(41); for (let i = 0; i < 26; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(0.32, 0.22), mat(i % 7 === 0 ? 0xf0c8c0 : 0xf4f0e0, 0.9)); p.position.set(-3.6 + r() * 3.4, 1.4 + r() * 1.5, -3.97); p.rotation.z = (r() - 0.5) * 0.3; g.add(p); }
    const lamp = new THREE.Mesh(new THREE.ConeGeometry(0.25, 0.3, 16, 1, true), mat(0x2a5a2a, 0.5)); lamp.position.set(1.0, 2.6, -2.8); g.add(lamp);
    luz(g, 0xffe8b0, 6, 10, 1.0, 2.4, -2.6, true);
    W.chispa = luz(g, 0x9ad0ff, 0, 5, 0.3, 2.1, -3.2);
    caja(0.6, 0.06, 0.6, mat(0x5a3a1e), 1.0, 0.55, -1.8, g); cil(0.03, 0.03, 0.55, mat(0x3a2410), 1.0, 0.27, -1.8, g, 6); }

  // ---------- COFA: canasta en el mástil, la cubierta 14 m abajo y el mar más abajo aún; campana
  { const g = nuevo('cofa');
    const piso = new THREE.Mesh(new THREE.CircleGeometry(1.35, 32), mat(0x5a3a1e, 0.7)); piso.rotation.x = -Math.PI / 2; piso.position.y = 0.01; piso.receiveShadow = true; piso.userData.suelo = true; g.add(piso);
    const pared = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 1.05, 32, 1, true), new THREE.MeshStandardMaterial({ color: 0xe8e4d8, roughness: 0.6, side: THREE.DoubleSide })); pared.position.y = 0.52; pared.castShadow = true; g.add(pared);
    const borde = new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.05, 8, 40), mat(0x6a4424)); borde.rotation.x = Math.PI / 2; borde.position.y = 1.05; g.add(borde);
    cil(0.22, 0.32, 30, mat(0x6a4a2a, 0.7), 0, -14, -1.7, g, 14); cil(0.16, 0.2, 8, mat(0x6a4a2a, 0.7), 0, 4, -1.7, g, 12);
    const camp = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.22, 0.32, 18, 1, true), mat(0xd8a840, 0.25, 0.9)); camp.position.set(-0.9, 1.5, -1.0); g.add(camp); W.campana = camp;
    const cub = new THREE.Mesh(new THREE.PlaneGeometry(30, 200), matT(tex.tablas)); cub.rotation.x = -Math.PI / 2; cub.position.set(0, -14, 30); g.add(cub); cub.userData.noSolido = true;
    for (let k = 0; k < 2; k++) { const ch = cil(1.5, 1.5, 9, mat(0xd8a040, 0.6), 0, -9.5, 18 + k * 10, g, 24); ch.userData.noSolido = true; }
    mar(g, -26, 0x0a1a2a); estrellas(g);
    luz(g, 0x8aa0d0, 3, 8, 0.8, 2.2, 1.2); }

  // ---------- MAR DE NOCHE: bote salvavidas, icebergs, agua negra
  { const g = nuevo('mar');
    mar(g, -0.12, 0x0a1828);
    const b = bote(false); b.position.set(-0.6, 0.4, 0.6); b.rotation.y = 0; g.add(b); W.boteMar = b;
    estrellas(g);
    const r = rnd(51); for (let i = 0; i < 7; i++) { const ic = iceberg(3 + r() * 6); const a = -0.3 - r() * 2.6, d = 40 + r() * 50; ic.position.set(Math.cos(a) * d, -0.5, Math.sin(a) * d); g.add(ic); }
    luz(g, 0xa0b8ff, 2.5, 12, 1.5, 2.5, 2.5); }

  // ---------- EL PECIO (≈3.800 m): fondo azul oscuro, proa oxidada, burbujas
  { const g = nuevo('pecio');
    suelo(tex.arena, 80, 80, g, 8);
    const proa = new THREE.Group(); proa.position.set(3, 0, -6.5); proa.rotation.y = -0.5; g.add(proa);
    const forma = new THREE.Shape(); forma.moveTo(0, 0); forma.lineTo(14, 0); forma.lineTo(14, 5.5); forma.lineTo(-1.5, 6.5); forma.lineTo(0, 0);
    const casco = new THREE.Mesh(new THREE.ExtrudeGeometry(forma, { depth: 3.6, bevelEnabled: false }), mat(0x9a5a34, 0.95)); casco.position.set(-7, -0.6, -1.8); casco.castShadow = true; proa.add(casco);
    caja(15, 0.1, 3.2, mat(0x5a3a22, 1), 0, 5.3, 0, proa);
    for (let k = 0; k < 6; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.15, 1.2 + k * 0.2, 6), mat(0x8a4a1a, 1)); c.position.set(-5 + k * 2.2, 4.4 + (k % 2) * 0.5, 1.85); c.rotation.x = Math.PI; proa.add(c); }
    for (let k = 0; k < 8; k++) { const v = new THREE.Mesh(new THREE.CircleGeometry(0.2, 14), mat(0x0a0a0a)); v.position.set(-5 + k * 1.6, 3.6, 1.81); proa.add(v); }
    const burb = []; for (let i = 0; i < 40; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.04 + (i % 4) * 0.02, 8, 6), new THREE.MeshStandardMaterial({ color: 0xc8f0ff, transparent: true, opacity: 0.5, roughness: 0.1 })); s.position.set(Math.sin(i * 7) * 4, (i * 0.37) % 6, Math.cos(i * 3) * 3 - 2); s.userData.noSolido = true; g.add(s); burb.push(s); }
    W.burbujas = burb;
    luz(g, 0x6ad0ff, 18, 22, -2, 5, 3, true); luz(g, 0x4a90c0, 10, 20, 6, 4, -6); }

  // ---------- PLATÓ (cifras y veredicto): suelo de cubierta pulida, aro y salvavidas gigante al fondo
  { const g = nuevo('plato');
    const ps = new THREE.Mesh(new THREE.CircleGeometry(30, 64), new THREE.MeshStandardMaterial({ color: 0x0a1424, roughness: 0.25, metalness: 0.6 })); ps.rotation.x = -Math.PI / 2; ps.receiveShadow = true; ps.userData.suelo = true; g.add(ps);
    const an = new THREE.Mesh(new THREE.TorusGeometry(3.2, 0.05, 8, 96), brillo(0x6ac8ff)); an.rotation.x = Math.PI / 2; an.position.y = 0.03; g.add(an);
    const ft = canvasTex(2048, 512, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#02040a'); gr.addColorStop(1, '#0a2440'); x.fillStyle = gr; x.fillRect(0, 0, w, h); x.font = '900 110px "Inter Display"'; x.textAlign = 'center'; x.fillStyle = 'rgba(106,200,255,0.16)'; ['1912', '2.200', '20 BOTES', '23:40', '02:20', '≈700'].forEach((s, i) => x.fillText(s, 170 + i * 340, 280 + (i % 2) * 110)); });
    ft.wrapS = THREE.RepeatWrapping; ft.repeat.set(2, 1);
    const fondo = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 14, 64, 1, true), new THREE.MeshBasicMaterial({ map: ft, side: THREE.BackSide, fog: false })); fondo.position.y = 6; fondo.userData.noSolido = true; g.add(fondo);
    const sv = salvavidas(g, 0, 4.2, -12); sv.scale.setScalar(5);
    const f = new THREE.SpotLight(0xfff0d8, 55, 30, 0.45, 0.5, 1.4); f.position.set(0, 9, 3); f.target.position.set(0, 0, 0); f.castShadow = true; g.add(f); g.add(f.target); }

  // ---------- COMEDOR DE 3.ª: mesas largas con manteles, sillas giratorias, menú en la pared
  { const g = nuevo('comedor');
    suelo(tex.linoleo, 16, 14, g, 4);
    remaches(g, 16, 3.4, 0, 1.7, -6); remaches(g, 14, 3.4, -8, 1.7, 1, Math.PI / 2); remaches(g, 14, 3.4, 8, 1.7, 1, -Math.PI / 2);
    for (const z of [-3.8, -1.6]) for (const x of [-4.5, 4.5]) { caja(6, 0.08, 1.1, mat(0xf8f6f0, 0.9), x, 0.78, z, g); caja(5.8, 0.7, 0.9, mat(0x5a3a1e), x, 0.38, z, g);
      for (let k = 0; k < 5; k++) { const p = cil(0.18, 0.16, 0.04, mat(0xffffff, 0.3), x - 2.4 + k * 1.2, 0.84, z - 0.3, g, 16); const t = cil(0.05, 0.04, 0.12, mat(0xffffff, 0.3), x - 2.4 + k * 1.2 + 0.3, 0.88, z - 0.32, g, 10); } }
    const menu = canvasTex(512, 640, (x, w, h) => { x.fillStyle = '#f4ecd8'; x.fillRect(0, 0, w, h); x.strokeStyle = '#2a3a6a'; x.lineWidth = 8; x.strokeRect(16, 16, w - 32, h - 32); x.fillStyle = '#2a3a6a'; x.textAlign = 'center'; x.font = '800 44px "Inter Display"'; x.fillText('WHITE STAR LINE', w / 2, 90); x.font = '700 34px "Inter Display"'; x.fillText('3RD CLASS · BREAKFAST', w / 2, 140); x.font = '500 34px "Inter Display"'; ['OATMEAL PORRIDGE', 'SMOKED HERRINGS', 'JACKET POTATOES', 'HAM & EGGS', 'FRESH BREAD', 'MARMALADE', 'TEA · COFFEE'].forEach((s, i) => x.fillText(s, w / 2, 230 + i * 56)); x.fillText('APRIL 14, 1912', w / 2, 610); });
    const mn = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 2.0), new THREE.MeshStandardMaterial({ map: menu, roughness: 0.8 })); mn.position.set(0, 1.9, -5.97); g.add(mn);
    for (const x of [-4, 4]) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.12, 12, 10), brillo(0xfff0c0)); b.position.set(x, 3.2, -2.6); g.add(b); luz(g, 0xffe2b0, 9, 12, x, 3.0, -2.6, x < 0); }
    for (const z of [-5.98]) for (const x of [-5, 5]) { const o = new THREE.Mesh(new THREE.CircleGeometry(0.35, 28), new THREE.MeshBasicMaterial({ color: 0x8ac4f0 })); o.position.set(x, 2.0, z); g.add(o); } }

  // ---------- sólidos para la cámara
  W.solidos = [];
  S.traverse(o => { if (o.isMesh && !o.userData.suelo && !o.userData.noSolido && !(o.material && (o.material.transparent || o.material.side === THREE.BackSide || o.material.side === THREE.DoubleSide))) W.solidos.push(o); });

  W.lugar = (nombre, hud, tb, d) => {
    const n = LUGARES[nombre] ? nombre : 'plato';
    for (const k in sets) sets[k].visible = k === n;
    const h = horaNum(hud && hud[1]) ?? W.ultimaH ?? 9; if (hud && hud[1]) W.ultimaH = h;
    const noche = d.noche ?? (['mar', 'cofa'].includes(n) || h >= 19.5 || h < 5.5);
    const [cx, cz] = LUGARES[n];
    const interior = ['camarote', 'lujo', 'radio', 'comedor'].includes(n);
    const bg = n === 'pecio' ? 0x041828 : n === 'plato' ? 0x02040a : noche ? 0x04070f : interior ? 0x1a1a1a : 0x9ac0e0;
    S.background.setHex(bg); S.fog.color.copy(S.background);
    S.fog.near = n === 'pecio' ? 8 : interior ? 14 : noche ? 25 : 30; S.fog.far = n === 'pecio' ? 50 : interior ? 60 : noche ? 160 : 220;
    hemi.intensity = n === 'pecio' ? 0.8 : n === 'plato' ? 0.15 : noche ? 0.14 : interior ? 0.45 : 0.85;
    hemi.color.setHex(noche || n === 'pecio' ? 0x5a70b0 : 0xdfe8ff);
    sol.visible = !noche && (n === 'cubierta'); sol.intensity = 2.6; sol.position.set(cx + 12, 16, cz + 10); sol.target.position.set(cx, 0, cz);
    if (W.lucesCub) W.lucesCub.forEach(l => l.intensity = noche ? 14 : 0);
    if (W.estrCub) W.estrCub.visible = noche;
    sets.cubierta.traverse(o => { if (o.userData.ventana) o.material.color.setHex(noche ? 0xffd890 : 0x30384a); });
    if (W.ojoBuey) W.ojoBuey.material.color.setHex(noche ? 0x0a1428 : 0x8ac4f0);
    mares.forEach(m => { m.material.map.offset.set(tb * 0.004, tb * 0.011); m.material.color.setHex(noche ? 0x0a1828 : 0x1a4a6a); });
    if (W.tecla) W.tecla.position.y = 1.13 - (Math.sin(tb * 23) > 0.3 ? 0.015 : 0);
    if (W.chispa) W.chispa.intensity = Math.sin(tb * 23) > 0.3 ? 6 : 0;
    if (W.campana) W.campana.rotation.z = d.campana ? Math.sin(tb * 9) * 0.5 : 0;
    if (W.burbujas) W.burbujas.forEach((b, i) => { b.position.y = (i * 0.37 + tb * (0.4 + (i % 3) * 0.15)) % 6; });
    if (W.boteMar) { W.boteMar.rotation.z = Math.sin(tb * 0.9) * 0.04; W.boteMar.position.y = 0.4 + Math.sin(tb * 1.3) * 0.03; }
    W.relleno = n === 'pecio' ? 3.5 : noche ? 4.5 : 3; W.apertura = n === 'plato' ? 1.2 : 1;
  };
  W.limita = (v, lugar) => {
    const [cx, cz] = LUGARES[lugar] || [0, 0]; const dx = v.x - cx, dz = v.z - cz;
    if (lugar === 'camarote') { v.x = cx + Math.min(4.1, Math.max(-4.1, dx)); v.z = cz + Math.min(4.2, Math.max(-4.1, dz)); v.y = Math.min(3.1, v.y); }
    if (lugar === 'radio') { v.x = cx + Math.min(4.1, Math.max(-4.1, dx)); v.z = cz + Math.min(4.5, Math.max(-3.6, dz)); v.y = Math.min(3.1, v.y); }
    if (lugar === 'comedor') { v.x = cx + Math.min(7.6, Math.max(-7.6, dx)); v.z = cz + Math.min(7.5, Math.max(-5.6, dz)); v.y = Math.min(3.1, v.y); }
    if (lugar === 'lujo') { v.x = cx + Math.min(11.5, Math.max(-11.5, dx)); v.z = cz + Math.max(-2.6, dz); v.y = Math.min(6.4, v.y); }
    if (lugar === 'cubierta') { v.z = cz + Math.min(11.6, dz); v.y = Math.max(0.4, v.y); }
    if (lugar === 'cofa') v.y = Math.max(0.35, v.y);
    if (lugar === 'mar') v.y = Math.max(1.5, v.y);
    if (lugar === 'plato') { const r = Math.hypot(dx, dz); if (r > 14) { v.x = cx + dx * 14 / r; v.z = cz + dz * 14 / r; } }
  };
  W.atrezo = (a) => {
    let o;
    if (a.e) o = emoji(a.e, a.tam || 1.2);
    else if (a.m === 'texto') o = textoGrande(a.txt, a.col);
    else if (a.m === 'persona') o = persona(a);
    else if (a.m === 'barco') o = barco(a);
    else if (a.m === 'iceberg') { o = iceberg(a.tam || 4); }
    else if (a.m === 'bote') { o = bote(a.lleno); o.scale.setScalar(a.tam || 1); }
    else o = new THREE.Group();
    const [cx, cz] = LUGARES[a.lugar || 'plato'] || [0, 0];
    o.position.set((a.x || 0) + (a.lugar ? cx : 0), a.y || 0, (a.z || 0) + (a.lugar ? cz : 0));
    o.rotation.y = a.ry || 0;
    if (a.gira) { const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.rotation.y = (a.ry || 0) + lt * a.gira; prev && prev(lt, tb); }; }
    if (a.flota) { const y0 = o.position.y; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.y = y0 + Math.sin(tb * 2) * 0.08; prev && prev(lt, tb); }; }
    if (a.avanza) { const x0 = o.position.x, z0 = o.position.z; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.x = x0 + a.avanza[0] * lt; o.position.z = z0 + a.avanza[1] * lt; prev && prev(lt, tb); }; }
    return o;
  };
  W.anima = () => {};
  return W;

  // ---------- modelos
  function bote(lleno) {   // bote salvavidas de madera blanca
    const g = new THREE.Group();
    const forma = new THREE.Shape(); forma.moveTo(-3, 0.5); forma.quadraticCurveTo(-2.6, -0.5, 0, -0.55); forma.quadraticCurveTo(2.6, -0.5, 3, 0.5); forma.lineTo(-3, 0.5);
    const lado = new THREE.ExtrudeGeometry(forma, { depth: 0.06, bevelEnabled: false });
    for (const z of [-0.8, 0.74]) { const l = new THREE.Mesh(lado, mat(0xf4f2ea, 0.6)); l.position.z = z; l.castShadow = true; g.add(l); }
    const fondo = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.06, 1.5), mat(0xb08050, 0.8)); fondo.position.y = -0.4; fondo.receiveShadow = true; g.add(fondo);
    for (const x of [-1.6, 0, 1.6]) caja(0.25, 0.06, 1.5, mat(0xb08050), x, 0.05, 0, g);
    const borda = new THREE.Mesh(new THREE.TorusGeometry(1, 0.05, 6, 40), mat(0x8a5a2a)); borda.scale.set(3, 0.8, 1); borda.rotation.x = Math.PI / 2; borda.position.y = 0.5; g.add(borda);
    if (lleno) for (let k = 0; k < 3; k++) { const p = persona({ pelo: [0x3a2010, 0x8a6a3a, 0x1a1a1a][k], camiseta: [0x6a5a4a, 0x2a3a6a, 0x5a2a2a][k], expr: 'triste' }); p.position.set(-1.8 + k * 1.2, -0.4, -0.3); p.scale.setScalar(0.9); g.add(p); g.userData.gente = (g.userData.gente || []).concat(p); }
    if (lleno) g.userData.anima = (lt, tb) => g.userData.gente.forEach(p => p.userData.anima(lt, tb));
    return g;
  }
  function iceberg(tam) {
    const geo = new THREE.IcosahedronGeometry(1, 2); const p = geo.attributes.position; const r = rnd(Math.floor(tam * 100));
    for (let i = 0; i < p.count; i++) { const k = 0.7 + r() * 0.5; p.setXYZ(i, p.getX(i) * k, Math.max(-0.3, p.getY(i)) * k * 1.3, p.getZ(i) * k); }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xe8f4ff, roughness: 0.35, flatShading: true, emissive: 0x6a8098, emissiveIntensity: 0.55 }));
    m.scale.setScalar(tam); m.castShadow = true; const g = new THREE.Group(); g.add(m); return g;
  }
  function barco(a) {   // trasatlántico de cuatro chimeneas a escala (≈1:20 por defecto); hunde: [t0, t1] inclina y baja; parte: segundo en que se parte
    const g = new THREE.Group(); const s = a.esc || 1;
    const proa = new THREE.Group(), popa = new THREE.Group(); g.add(proa); g.add(popa);
    const mitad = (grp, x0, x1, punta) => {
      const L = x1 - x0, cx = (x0 + x1) / 2;
      const casco = caja(L, 1.0, 1.4, new THREE.MeshStandardMaterial({ color: 0x1a1a20, roughness: 0.5, emissive: 0x161a24 }), cx, 0.5, 0, grp); const fondo = caja(L, 0.35, 1.38, mat(0x8a1a12, 0.7), cx, -0.15, 0, grp);
      caja(L, 0.9, 1.3, new THREE.MeshStandardMaterial({ color: 0xf2f0e8, roughness: 0.6, emissive: 0x3a3c44 }), cx, 1.45, 0, grp);
      if (punta) { const pr = new THREE.Mesh(new THREE.ConeGeometry(0.7, 2.2, 4, 1), mat(0x111114, 0.5)); pr.rotation.z = punta * Math.PI / 2; pr.rotation.x = Math.PI / 4; pr.scale.set(1, 1, 1); pr.position.set(punta > 0 ? x0 - 1.0 : x1 + 1.0, 0.45, 0); grp.add(pr); }
      const vent = new THREE.Mesh(new THREE.PlaneGeometry(L * 0.94, 0.08), brillo(0xffe0a0)); vent.position.set(cx, 1.2, 0.66); grp.add(vent); const v2 = vent.clone(); v2.position.y = 1.65; grp.add(v2); const v3 = vent.clone(); v3.position.y = 0.75; grp.add(v3);
      const v4 = vent.clone(); v4.rotation.y = Math.PI; v4.position.z = -0.66; grp.add(v4); grp.userData.luces = [vent, v2, v3, v4];
    };
    mitad(proa, -8, 0.6, 1); mitad(popa, 0.6, 8, -1);
    [[-4.2, proa], [-1.6, proa], [1.6, popa], [4.2, popa]].forEach(([x, grp]) => { cil(0.38, 0.38, 2.2, mat(0xd8a040, 0.6), x, 3.0, 0, grp, 18).scale.z = 0.75; cil(0.39, 0.39, 0.5, mat(0x141414), x, 3.9, 0, grp, 18).scale.z = 0.75; });
    for (const [x, grp] of [[-7, proa], [7, popa]]) cil(0.05, 0.06, 4.5, mat(0x6a4a2a), x, 3.2, 0, grp, 6);
    g.scale.setScalar(s);
    const [h0, h1] = a.hunde || [1e9, 1e9]; const parte = a.parte ?? 1e9;
    g.userData.anima = (lt) => {
      const u = Math.min(1, Math.max(0, (lt - h0) / (h1 - h0)));
      const roto = lt >= parte; const k = roto ? Math.min(1, (lt - parte) / 2.5) : 0;
      proa.rotation.z = u * 0.35 + k * 0.5; proa.position.y = -u * 1.6 - k * 2.5;
      popa.rotation.z = roto ? 0.35 - k * 0.9 : u * 0.35; popa.position.y = -u * 1.6 - k * 1.5; popa.position.x = roto ? k * 0.6 : 0;
      const apag = roto || lt > (a.apaga ?? 1e9); [proa, popa].forEach(p => p.userData.luces.forEach(l => l.visible = !apag));
    };
    return g;
  }
}
