// Mundo «7 días sin dormir» (vídeo 9): cuarto de Jager (cama, despertador, escritorio con café, ventana a la ciudad de día o de noche),
// carretera de noche con el coche, cabina de radio en Times Square (1959), feria de ciencias (San Diego, 1963) y plató de datos.
// La luz sigue la hora del HUD (07:00 … 23:00 … 04:00).
import { Jager } from '../jager.js';
import { usa, emoji, textoGrande, canvasTex, rnd, lampara } from './prehistoria.js';

let THREE;
const LUGARES = { cuarto: [0, 0], carretera: [80, 0], times: [-80, 0], feria: [0, 80], plato: [0, -80], base: [0, 0] };

function horaNum(h) { if (!h) return null; const [a, b] = h.split(':').map(Number); return a + b / 60; }

export function usaS(T) { THREE = T; }
export function crea(S, R, T) {
  THREE = T; usa(T);
  const W = { S, apertura: 1, relleno: 3 };
  S.fog = new THREE.Fog(0x101018, 14, 70);
  S.background = new THREE.Color(0x0a0a12);
  const hemi = new THREE.HemisphereLight(0xdfe8ff, 0x3a3028, 0.5); S.add(hemi);
  const sol = new THREE.DirectionalLight(0xfff2dc, 2.4); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 0.5, far: 50 }); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02;
  S.add(sol); S.add(sol.target);
  const mat = (c, r = 0.8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
  const caja = (w, h, d, m, x, y, z, padre) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; (padre || S).add(o); return o; };
  // ================= CUARTO =================
  const cuarto = new THREE.Group(); S.add(cuarto);
  const madera = canvasTex(512, 512, (x, w, h) => { for (let i = 0; i < 8; i++) { x.fillStyle = ['#a8784e', '#9c6e46', '#b0825a', '#946640'][i % 4]; x.fillRect(0, i * 64, w, 64); x.strokeStyle = '#5a3a22'; x.lineWidth = 3; x.strokeRect(((i * 173) % 400), i * 64, 512, 64); }
    const r = rnd(4); for (let i = 0; i < 400; i++) { x.strokeStyle = `rgba(80,50,30,${0.08 + r() * 0.1})`; x.beginPath(); const y = r() * h; x.moveTo(r() * w, y); x.lineTo(r() * w, y + r() * 4); x.stroke(); } });
  madera.wrapS = madera.wrapT = THREE.RepeatWrapping; madera.repeat.set(3, 3);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(12, 10), new THREE.MeshStandardMaterial({ map: madera, roughness: 0.55 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; cuarto.add(suelo);
  const pintura = mat(0x8fb3c9, 0.95);
  const paredF = caja(12, 4.2, 0.2, pintura, 0, 2.1, -4.0, cuarto);
  const paredI = caja(0.2, 4.2, 10, pintura, -6, 2.1, 1, cuarto);
  // pared derecha con ventana (cuatro piezas alrededor del hueco)
  const pd = new THREE.Group(); pd.position.set(6, 0, 0); cuarto.add(pd);
  caja(0.2, 1.1, 10, pintura, 0, 0.55, 1, pd); caja(0.2, 1.1, 10, pintura, 0, 3.65, 1, pd); caja(0.2, 2.0, 3.6, pintura, 0, 2.1, -2.2, pd); caja(0.2, 2.0, 3.6, pintura, 0, 2.1, 4.2, pd);
  const marco = mat(0xf4f4f4, 0.5); caja(0.25, 0.1, 2.8, marco, 0, 1.1, 1, pd); caja(0.25, 0.1, 2.8, marco, 0, 3.1, 1, pd); caja(0.25, 2.0, 0.1, marco, 0, 2.1, 1, pd);
  // ciudad tras la ventana (día / noche)
  const ciudad = (noche) => canvasTex(1024, 512, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h); if (noche) { g.addColorStop(0, '#05081a'); g.addColorStop(1, '#22265a'); } else { g.addColorStop(0, '#6fa8e6'); g.addColorStop(1, '#d8ecfa'); }
    x.fillStyle = g; x.fillRect(0, 0, w, h); const r = rnd(8);
    for (let i = 0; i < 40; i++) { const bw = 40 + r() * 70, bh = 120 + r() * 300, bx = r() * w; x.fillStyle = noche ? '#0e1024' : `rgb(${120 + r() * 40},${130 + r() * 40},${150 + r() * 40})`; x.fillRect(bx, h - bh, bw, bh);
      for (let yy = h - bh + 10; yy < h - 10; yy += 22) for (let xx = bx + 6; xx < bx + bw - 10; xx += 16) if (r() < (noche ? 0.35 : 0.15)) { x.fillStyle = noche ? '#ffd27a' : '#e8f4ff'; x.fillRect(xx, yy, 8, 12); } }
    if (noche) { x.fillStyle = '#f4f6ff'; x.beginPath(); x.arc(820, 90, 34, 0, 7); x.fill(); } });
  const texDia = ciudad(false), texNoche = ciudad(true);
  const vista = new THREE.Mesh(new THREE.PlaneGeometry(9, 4.5), new THREE.MeshBasicMaterial({ map: texDia, fog: false })); vista.position.set(9.5, 2.2, 1); vista.rotation.y = -Math.PI / 2; cuarto.add(vista);
  // cama
  const cama = new THREE.Group(); cama.position.set(2.6, 0, -2.3); cuarto.add(cama);
  caja(2.2, 0.35, 3.0, mat(0x6a4a30, 0.7), 0, 0.25, 0, cama); caja(2.0, 0.25, 2.9, mat(0xf2f2f2, 0.9), 0, 0.55, 0, cama);
  caja(2.2, 1.1, 0.12, mat(0x6a4a30, 0.7), 0, 0.8, -1.5, cama);
  const manta = caja(2.05, 0.12, 1.9, mat(0x3a6fc0, 0.95), 0, 0.72, 0.5, cama);
  const almohada = new THREE.Mesh(new THREE.SphereGeometry(0.4, 16, 10), mat(0xffffff, 0.9)); almohada.scale.set(1.6, 0.35, 0.8); almohada.position.set(0, 0.78, -1.0); almohada.castShadow = true; cama.add(almohada);
  // mesilla con despertador (esfera con la hora real del HUD)
  caja(0.7, 0.7, 0.6, mat(0x7a5a3a, 0.7), 4.2, 0.35, -3.3, cuarto);
  const relojCv = document.createElement('canvas'); relojCv.width = 256; relojCv.height = 128; const relojTex = new THREE.CanvasTexture(relojCv);
  const despertador = new THREE.Group(); despertador.position.set(4.2, 0.85, -3.25); cuarto.add(despertador);
  caja(0.42, 0.26, 0.2, mat(0xd8242c, 0.4), 0, 0, 0, despertador);
  const pantalla = new THREE.Mesh(new THREE.PlaneGeometry(0.36, 0.18), new THREE.MeshBasicMaterial({ map: relojTex, toneMapped: false })); pantalla.position.z = 0.101; despertador.add(pantalla);
  W.dibujaReloj = (h) => { const x = relojCv.getContext('2d'); x.fillStyle = '#100406'; x.fillRect(0, 0, 256, 128); x.fillStyle = '#ff3a2a'; x.font = '800 92px "Inter Display", monospace'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(h || '07:00', 128, 68); relojTex.needsUpdate = true; };
  // escritorio con portátil y café
  caja(2.2, 0.08, 1.0, mat(0xe8e2d8, 0.5), -3.8, 1.0, -3.3, cuarto); for (const [x, z] of [[-4.8, -3.7], [-2.8, -3.7], [-4.8, -2.9], [-2.8, -2.9]]) caja(0.06, 1.0, 0.06, mat(0x333333, 0.4, 0.6), x, 0.5, z, cuarto);
  caja(0.7, 0.03, 0.48, mat(0x9aa0aa, 0.3, 0.7), -3.9, 1.06, -3.25, cuarto);
  const pant = new THREE.Mesh(new THREE.PlaneGeometry(0.66, 0.42), new THREE.MeshBasicMaterial({ color: 0x8ab4ff, toneMapped: false })); pant.position.set(-3.9, 1.3, -3.5); pant.rotation.x = -0.2; cuarto.add(pant);
  const taza = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.06, 0.16, 16), mat(0xffffff, 0.4)); taza.position.set(-3.1, 1.12, -3.1); taza.castShadow = true; cuarto.add(taza);
  // póster y alfombra
  const poster = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.6), new THREE.MeshStandardMaterial({ map: canvasTex(300, 400, (x) => { x.fillStyle = '#1a1a2a'; x.fillRect(0, 0, 300, 400); x.fillStyle = '#ffd23d'; x.font = '900 70px "Inter Display"'; x.textAlign = 'center'; x.fillText('NATOS', 150, 170); x.fillText('Y WAOR', 150, 250); x.font = '900 60px "Inter Display"'; x.fillStyle = '#fff'; x.fillText('#69', 150, 330); }) }));
  poster.position.set(-1.2, 2.4, -3.89); cuarto.add(poster);
  const alfombra = new THREE.Mesh(new THREE.CircleGeometry(1.6, 40), mat(0xc0504a, 1)); alfombra.rotation.x = -Math.PI / 2; alfombra.position.set(-0.6, 0.01, 1.2); alfombra.receiveShadow = true; cuarto.add(alfombra);
  const lamparaTecho = new THREE.PointLight(0xffd8a0, 0, 14, 1.3); lamparaTecho.position.set(0, 3.7, 0); lamparaTecho.castShadow = true; lamparaTecho.shadow.mapSize.set(1024, 1024); cuarto.add(lamparaTecho);
  const bombilla = new THREE.Mesh(new THREE.SphereGeometry(0.14, 16, 10), new THREE.MeshBasicMaterial({ color: 0xfff0d0 })); bombilla.position.set(0, 3.85, 0); cuarto.add(bombilla);
  // ================= CARRETERA DE NOCHE =================
  const ca = new THREE.Group(); ca.position.set(80, 0, 0); S.add(ca);
  const asfalto = canvasTex(256, 1024, (x, w, h) => { x.fillStyle = '#2a2a2e'; x.fillRect(0, 0, w, h); const r = rnd(2); for (let i = 0; i < 3000; i++) { x.fillStyle = `rgba(255,255,255,${r() * 0.05})`; x.fillRect(r() * w, r() * h, 2, 2); }
    x.fillStyle = '#f2f2f2'; for (let y = 0; y < h; y += 128) x.fillRect(w / 2 - 5, y, 10, 64); x.fillRect(12, 0, 8, h); x.fillRect(w - 20, 0, 8, h); });
  asfalto.wrapS = asfalto.wrapT = THREE.RepeatWrapping; asfalto.repeat.set(1, 12);
  const carretera = new THREE.Mesh(new THREE.PlaneGeometry(8, 200), new THREE.MeshStandardMaterial({ map: asfalto, roughness: 0.75 })); carretera.rotation.x = -Math.PI / 2; carretera.position.y = 0.01; carretera.receiveShadow = true; ca.add(carretera);
  const campo = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), mat(0x18241a, 1)); campo.rotation.x = -Math.PI / 2; ca.add(campo);
  const farolas = [];
  for (let k = 0; k < 8; k++) { const f = new THREE.Group(); f.position.set(5, 0, -k * 14); ca.add(f);
    caja(0.12, 5, 0.12, mat(0x555560, 0.4, 0.6), 0, 2.5, 0, f); caja(1.2, 0.1, 0.12, mat(0x555560, 0.4, 0.6), -0.6, 5, 0, f);
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffc070 })); b.position.set(-1.1, 4.92, 0); f.add(b);
    if (k % 2 === 0) { const l = new THREE.PointLight(0xffb060, 14, 16, 1.6); l.position.set(-1.1, 4.8, 0); f.add(l); }
    farolas.push(f); }
  // coche
  const coche = new THREE.Group(); coche.position.set(-1.6, 0, 0); ca.add(coche);
  const pintC = new THREE.MeshStandardMaterial({ color: 0xc8202a, roughness: 0.25, metalness: 0.6 });
  const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.6, 4.2), pintC); cuerpo.position.y = 0.6; cuerpo.castShadow = true; coche.add(cuerpo);
  /* descapotable: sin techo, se ve a Jager al volante */
  const cabina = new THREE.Mesh(new THREE.BoxGeometry(1.7, 0.6, 2.0), new THREE.MeshStandardMaterial({ color: 0x223040, roughness: 0.05, metalness: 0.9, transparent: true, opacity: 0.35 })); cabina.position.set(0, 1.2, -0.2);
  const parabrisas = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 0.5), new THREE.MeshStandardMaterial({ color: 0x9fd0ff, roughness: 0.05, transparent: true, opacity: 0.25, side: THREE.DoubleSide, depthWrite: false })); parabrisas.position.set(0, 1.12, -0.9); parabrisas.rotation.x = -0.5; coche.add(parabrisas);
  const volante = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.025, 8, 24), mat(0x111111, 0.5)); volante.position.set(-0.4, 1.0, -0.45); volante.rotation.x = -0.6; coche.add(volante);
  const asiento = caja(0.6, 0.5, 0.15, mat(0x222222, 0.8), -0.4, 1.0, 0.55, coche);
  for (const [x, z] of [[-0.95, 1.3], [0.95, 1.3], [-0.95, -1.4], [0.95, -1.4]]) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.25, 20), mat(0x111111, 0.6)); r.rotation.z = Math.PI / 2; r.position.set(x, 0.34, z); coche.add(r); }
  for (const x of [-0.6, 0.6]) { const f = new THREE.Mesh(new THREE.CircleGeometry(0.13, 16), new THREE.MeshBasicMaterial({ color: 0xffffe0 })); f.position.set(x, 0.66, -2.11); f.rotation.y = Math.PI; coche.add(f); }
  const faro = new THREE.SpotLight(0xfff4d0, 60, 40, 0.5, 0.6, 1.2); faro.position.set(0, 0.7, -2.2); faro.target.position.set(0, 0, -14); coche.add(faro); coche.add(faro.target);
  W.coche = coche;
  // ================= TIMES SQUARE 1959 (cabina de radio) =================
  const ts = new THREE.Group(); ts.position.set(-80, 0, 0); S.add(ts);
  const acera = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), mat(0x3a3a40, 0.85)); acera.rotation.x = -Math.PI / 2; acera.receiveShadow = true; ts.add(acera);
  const neon = (txt, col, w, h, x, y, z, ry) => { const t = canvasTex(512, 256, (c) => { c.fillStyle = '#0a0a10'; c.fillRect(0, 0, 512, 256); c.font = '900 110px "Inter Display"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.shadowColor = col; c.shadowBlur = 30; c.fillStyle = col; c.fillText(txt, 256, 128); c.fillText(txt, 256, 128); });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false })); m.position.set(x, y, z); m.rotation.y = ry || 0; ts.add(m); };
  for (let k = 0; k < 7; k++) { const h = 10 + (k % 3) * 5; caja(5, h, 5, mat(0x1c1c24, 0.9), -15 + k * 5.2, h / 2, -12 - (k % 2) * 2, ts); }
  neon('RADIO', '#ff3a6a', 5, 2.5, -10, 7, -9.4); neon('1959', '#3ad4ff', 4, 2, 0, 9, -9.4); neon('TIMES SQ', '#ffd23d', 7, 2.4, 9, 6, -9.4); neon('CAFÉ', '#7dff8a', 3.5, 1.6, -4, 4.5, -9.4);
  const cabinaR = new THREE.Group(); cabinaR.position.set(0, 0, -2); ts.add(cabinaR);
  caja(3.2, 0.2, 2.6, mat(0xe8e0d0, 0.6), 0, 0.1, 0, cabinaR); caja(3.2, 0.2, 2.6, mat(0xe8e0d0, 0.6), 0, 3.0, 0, cabinaR);
  for (const [x, z] of [[-1.55, -1.25], [1.55, -1.25], [-1.55, 1.25], [1.55, 1.25]]) caja(0.12, 3, 0.12, mat(0xd0c8b8, 0.5), x, 1.5, z, cabinaR);
  const cristal = new THREE.Mesh(new THREE.BoxGeometry(3.1, 2.8, 2.5), new THREE.MeshStandardMaterial({ color: 0xa8d8ff, roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.18, depthWrite: false })); cristal.position.y = 1.5; cabinaR.add(cristal);
  caja(1.4, 0.08, 0.7, mat(0x6a4a30, 0.6), 0, 1.0, -0.7, cabinaR);
  const micro = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 0.12, 4, 10), mat(0x999999, 0.3, 0.8)); micro.position.set(0, 1.25, -0.6); cabinaR.add(micro);
  const luzTS = new THREE.PointLight(0xff6ab0, 20, 18, 1.4); luzTS.position.set(-4, 5, -6); ts.add(luzTS); const luzTS2 = new THREE.PointLight(0x5ad4ff, 18, 18, 1.4); luzTS2.position.set(5, 4, -5); ts.add(luzTS2);
  const luzCab = new THREE.PointLight(0xfff0d0, 8, 6, 1.4); luzCab.position.set(0, 2.6, -2); ts.add(luzCab);
  // ================= FERIA DE CIENCIAS 1963 (gimnasio) =================
  const fe = new THREE.Group(); fe.position.set(0, 0, 80); S.add(fe);
  const parquet = canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#c89a5a'; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? '#bf9050' : '#d0a464'; x.fillRect(0, i * 32, w, 32); } x.strokeStyle = '#e8e8f0'; x.lineWidth = 6; x.beginPath(); x.arc(256, 256, 120, 0, 7); x.stroke(); });
  parquet.wrapS = parquet.wrapT = THREE.RepeatWrapping; parquet.repeat.set(2, 2);
  const suelF = new THREE.Mesh(new THREE.PlaneGeometry(24, 18), new THREE.MeshStandardMaterial({ map: parquet, roughness: 0.4 })); suelF.rotation.x = -Math.PI / 2; suelF.receiveShadow = true; fe.add(suelF);
  caja(24, 7, 0.3, mat(0xd8d0bc, 0.9), 0, 3.5, -6, fe); caja(0.3, 7, 18, mat(0xd8d0bc, 0.9), -12, 3.5, 3, fe); caja(0.3, 7, 18, mat(0xd8d0bc, 0.9), 12, 3.5, 3, fe);
  const pancarta = new THREE.Mesh(new THREE.PlaneGeometry(8, 1.2), new THREE.MeshStandardMaterial({ map: canvasTex(1024, 154, (x) => { x.fillStyle = '#1a3a8a'; x.fillRect(0, 0, 1024, 154); x.fillStyle = '#fff'; x.font = '900 86px "Inter Display"'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('FERIA DE CIENCIAS · 1963', 512, 80); }) }));
  pancarta.position.set(0, 5.2, -5.8); fe.add(pancarta);
  for (const [x, z] of [[-6, -3], [6, -3], [-7, 2], [7, 2]]) { caja(2.2, 0.1, 1.0, mat(0xf2f2f2, 0.6), x, 0.95, z, fe); caja(2.0, 0.9, 0.9, mat(0x2a4a8a, 0.9), x, 0.45, z, fe);
    const tri = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.1), mat([0xffd23d, 0x7dff8a, 0xff8a6a, 0x8ad4ff][(x + z + 20) % 4], 0.8)); tri.position.set(x, 1.6, z - 0.4); fe.add(tri); }
  const solF = new THREE.DirectionalLight(0xfff4e0, 2.2); solF.position.set(5, 10, 6); fe.add(solF); fe.add(solF.target);
  // ================= PLATÓ DE DATOS =================
  const pl = new THREE.Group(); pl.position.set(0, 0, -80); S.add(pl);
  const ps = new THREE.Mesh(new THREE.CircleGeometry(30, 64), new THREE.MeshStandardMaterial({ color: 0x15121c, roughness: 0.3, metalness: 0.6 })); ps.rotation.x = -Math.PI / 2; ps.position.y = 0.02; ps.receiveShadow = true; pl.add(ps);
  const anillo = new THREE.Mesh(new THREE.TorusGeometry(3.2, 0.05, 8, 96), new THREE.MeshBasicMaterial({ color: 0x5ad4ff })); anillo.rotation.x = Math.PI / 2; anillo.position.y = 0.03; pl.add(anillo);
  const fondoTex = canvasTex(2048, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#04060f'); g.addColorStop(0.7, '#0c1a40'); g.addColorStop(1, '#1a3a6a'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    x.strokeStyle = 'rgba(90,212,255,0.16)'; x.lineWidth = 2; for (let i = 0; i < w; i += 64) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, h); x.stroke(); } for (let j = 0; j < h; j += 64) { x.beginPath(); x.moveTo(0, j); x.lineTo(w, j); x.stroke(); }
    const r = rnd(6); for (let i = 0; i < 120; i++) { x.fillStyle = `rgba(200,${220 + r() * 35},255,${0.3 + r() * 0.6})`; x.beginPath(); x.arc(r() * w, r() * h * 0.6, 1 + r() * 3, 0, 7); x.fill(); } });
  fondoTex.wrapS = THREE.RepeatWrapping; fondoTex.repeat.set(2, 1);
  const fondo = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 14, 64, 1, true), new THREE.MeshBasicMaterial({ map: fondoTex, side: THREE.BackSide, fog: false })); fondo.position.y = 6; pl.add(fondo);
  for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; const col = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 7, 8), new THREE.MeshBasicMaterial({ color: k % 2 ? 0xff6a3d : 0x5ad4ff })); col.position.set(Math.cos(a) * 9, 3.5, Math.sin(a) * 9); pl.add(col); }
  const foco = new THREE.SpotLight(0xfff0d8, 55, 30, 0.45, 0.5, 1.4); foco.position.set(0, 9, 3); foco.target.position.set(0, 0, 0); foco.castShadow = true; pl.add(foco); pl.add(foco.target);
  // ================= sólidos para la cámara =================
  W.solidos = [];
  const enCoche = (o) => { for (let p = o.parent; p; p = p.parent) if (p === coche) return true; return false; };
  S.traverse(o => { if (o.isMesh && o !== suelo && o !== carretera && o !== campo && o !== acera && o !== suelF && o !== ps && o !== fondo && o !== vista && o !== cristal && o !== cabina && !(o.material && o.material.transparent) && !enCoche(o)) W.solidos.push(o); });
  // ================= luz según lugar y hora =================
  W.lugar = (nombre, hud, tb, d) => {
    const [cx, cz] = LUGARES[nombre] || LUGARES.base;
    const h = horaNum(hud && hud[1]) ?? W.ultimaH ?? 7; W.ultimaH = h;
    const dia = h >= 7.5 && h < 19.5, madrugada = h >= 0 && h < 6.5;
    if (hud && hud[1]) W.dibujaReloj(hud[1]);
    sol.visible = nombre === 'cuarto' && dia; sol.position.set(cx + 14, 9, cz + 4); sol.target.position.set(cx, 0, cz);
    vista.material.map = dia ? texDia : texNoche; vista.material.needsUpdate = true;
    lamparaTecho.intensity = nombre === 'cuarto' ? (dia ? 4 : madrugada ? 7 : 16) : 0; bombilla.visible = true;
    hemi.intensity = { cuarto: dia ? 0.75 : 0.25, carretera: 0.12, times: 0.2, feria: 0.8, plato: 0.12 }[nombre] ?? 0.5;
    hemi.color.setHex(dia ? 0xdfe8ff : 0x6070b0);
    S.background.setHex({ carretera: 0x05060f, times: 0x06050c, plato: 0x04060f, feria: 0xd8d0bc }[nombre] ?? 0x0a0a12);
    S.fog.color.copy(S.background); S.fog.near = nombre === 'carretera' ? 10 : 14; S.fog.far = nombre === 'carretera' ? 60 : 70;
    farolas.forEach((f, k) => { f.position.z = -(((k * 14 + tb * 18) % 112)) + 40; });
    asfalto.offset.y = (tb * 18 / 200 * 12) % 1;
    W.relleno = nombre === 'cuarto' && !dia ? 4.5 : nombre === 'carretera' ? 5 : 3;
    W.apertura = nombre === 'plato' ? 1.2 : 1;
  };
  W.limita = (v, lugar) => {
    if (lugar === 'cuarto') { v.x = Math.min(5.6, Math.max(-5.6, v.x)); v.z = Math.min(6.5, Math.max(-3.6, v.z)); v.y = Math.min(3.8, v.y); }
    if (lugar === 'feria') { v.x = Math.min(11.5, Math.max(-11.5, v.x)); v.z = Math.max(80 - 5.6, v.z); v.y = Math.min(6.5, v.y); }
    if (lugar === 'plato') { const dx = v.x, dz = v.z + 80, r = Math.hypot(dx, dz); if (r > 14) { v.x = dx * 14 / r; v.z = -80 + dz * 14 / r; } }
  };
  W.atrezo = (a) => {
    let o;
    if (a.e) o = emoji(a.e, a.tam || 1.2);
    else if (a.m === 'texto') o = textoGrande(a.txt, a.col);
    else if (a.m === 'persona') o = persona(a);
    else if (a.m === 'bateria') o = bateria(a);
    else if (a.m === 'arena') o = arena(a);
    else if (a.m === 'lampara') o = lampara();
    else o = new THREE.Group();
    const [cx, cz] = LUGARES[a.lugar || 'base'] || [0, 0];
    o.position.set((a.x || 0) + (a.lugar ? cx : 0), a.y || 0, (a.z || 0) + (a.lugar ? cz : 0));
    o.rotation.y = a.ry || 0;
    if (a.gira) { const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.rotation.y = (a.ry || 0) + lt * a.gira; prev && prev(lt, tb); }; }
    if (a.flota) { const y0 = o.position.y; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.y = y0 + Math.sin(tb * 2) * 0.08; prev && prev(lt, tb); }; }
    return o;
  };
  W.jagerExtra = (J, d, lt) => {
    if (d.coche) { J.root.position.set(80 - 1.6 - 0.4, 0.3, 0.2); J.root.rotation.y = Math.PI; }
  };
  W.anima = (tb) => { S.traverse(o => { if (o.userData.llama) o.userData.llama(tb); }); };
  return W;
}

export function persona(a) {   // otra persona (estilizada, sin cara real): pelo y camiseta de otro color
  const j = new Jager(); j.root.scale.setScalar(0.74 * (a.alto || 1));
  j.cabeza.children.forEach(c => { if (c.type === 'Group') c.children.forEach(h => { if (h.material && h.material.color) { h.material = h.material.clone(); h.material.color.setHex(a.pelo || 0x2a1a10); } }); });
  if (a.camiseta) { const cm = new THREE.Mesh(new THREE.CylinderGeometry(0.235, 0.235, 0.5, 20, 1, true), new THREE.MeshStandardMaterial({ color: a.camiseta, roughness: 0.8, side: THREE.DoubleSide })); cm.scale.set(1.0, 1, 0.68); cm.position.y = 0.36; j.tronco.add(cm); }
  const g = new THREE.Group(); g.add(j.root);
  g.userData.anima = (lt, tb) => j.aplica({ brazoI: [0.25 + Math.sin(tb * 1.6) * 0.15, 0.5], brazoD: [0.3 + Math.cos(tb * 1.3) * 0.25, 0.9], expr: a.expr || 'normal', inclina: a.inclina || 0 }, tb + 2.1, a.habla ? Math.max(0, Math.sin(tb * 11)) * 0.6 : 0);
  return g;
}
function bateria(a) {   // batería gigante con su nivel
  const g = new THREE.Group();
  const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(1.0, 1.8, 0.6), new THREE.MeshStandardMaterial({ color: 0x222228, roughness: 0.3, metalness: 0.5, transparent: true, opacity: 0.55 })); cuerpo.position.y = 1.0; g.add(cuerpo);
  const polo = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.16, 0.3), new THREE.MeshStandardMaterial({ color: 0x888888, metalness: 0.7, roughness: 0.3 })); polo.position.y = 1.98; g.add(polo);
  const nivel = new THREE.Mesh(new THREE.BoxGeometry(0.86, 1.0, 0.48), new THREE.MeshStandardMaterial({ color: 0x3ad45a, emissive: 0x3ad45a, emissiveIntensity: 0.6 })); g.add(nivel);
  const n0 = a.de ?? 1, n1 = a.a ?? n0;
  g.userData.anima = (lt) => { const v = n0 + (n1 - n0) * Math.min(1, Math.max(0, lt / (a.dura || 3))); nivel.scale.y = Math.max(0.02, v * 1.64); nivel.position.y = 0.18 + v * 0.82;
    const c = v > 0.6 ? 0x3ad45a : v > 0.3 ? 0xf0c030 : 0xe04040; nivel.material.color.setHex(c); nivel.material.emissive.setHex(c); };
  return g;
}
function arena(a) {     // reloj de arena: la arena (adenosina) se acumula abajo
  const g = new THREE.Group(); const vidrio = new THREE.MeshStandardMaterial({ color: 0xbfe4ff, roughness: 0.05, transparent: true, opacity: 0.3, depthWrite: false });
  const arriba = new THREE.Mesh(new THREE.ConeGeometry(0.5, 0.8, 24, 1, true), vidrio); arriba.position.y = 1.6; arriba.rotation.x = Math.PI; g.add(arriba);
  const abajo = new THREE.Mesh(new THREE.ConeGeometry(0.5, 0.8, 24, 1, true), vidrio); abajo.position.y = 0.8; g.add(abajo);
  const madera = new THREE.MeshStandardMaterial({ color: 0x7a5232, roughness: 0.6 });
  for (const y of [0.38, 2.02]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 0.08, 24), madera); t.position.y = y; g.add(t); }
  const arenaM = new THREE.MeshStandardMaterial({ color: 0xe8c070, roughness: 0.9 });
  const sup = new THREE.Mesh(new THREE.ConeGeometry(0.45, 0.7, 24), arenaM); sup.rotation.x = Math.PI; g.add(sup);
  const inf = new THREE.Mesh(new THREE.ConeGeometry(0.45, 0.7, 24), arenaM); g.add(inf);
  g.userData.anima = (lt) => { const k = Math.min(1, lt / (a.dura || 8)); sup.scale.setScalar(Math.max(0.02, 1 - k)); sup.position.y = 1.25 + 0.35 * (1 - k) + 0.1; inf.scale.setScalar(Math.max(0.02, k)); inf.position.y = 0.42 + 0.35 * k; };
  return g;
}
