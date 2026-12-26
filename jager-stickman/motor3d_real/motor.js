// MOTOR 3D REAL (three.js) para los vídeos largos de Jager. Reutiliza la voz y el audio ya mezclado: aquí solo se crea la imagen.
// Entrada: guiones/v<N>_linea.json (escenas, textos con su segundo, HUD, re-ganchos), guiones/v<N>_env.json (boca por fotograma)
// y guiones/v<N>_dirige.json (qué mundo/lugar, qué atrezo y qué hace Jager en cada escena). window.renderAt(t) dibuja el segundo t del bloque.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Jager, POSES, mezclaPose, andar } from './jager.js';

const W = 1920, H = 1080, FPS = 30;
const Q = new URLSearchParams(location.search);
const VID = Q.get('v'), BLOQUE = Q.get('b');
const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(1 - x, 3);
const lerp = (a, b, k) => a + (b - a) * k;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
function hash(a, b = 0) { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; }
function spring(x) { return x <= 0 ? 0 : 1 - Math.exp(-6 * x) * Math.cos(10 * x); }

// ---------- fuentes (emoji y rótulos) antes de dibujar nada en lienzos
await Promise.all([document.fonts.load('210px "Noto Color Emoji"', '🦣'), document.fonts.load('800 100px "Inter Display"', 'Aá')]);
// ---------- carga de datos
const [linea, env, dirige] = await Promise.all([`guiones/v${VID}_linea.json`, `guiones/v${VID}_env.json`, `guiones/v${VID}_dirige.json`].map(u => fetch(u).then(r => r.json())));
const bl = linea.bloques.find(b => b.id === BLOQUE);
// HUD de batería: hora y horas despierto heredadas de escenas anteriores (también de bloques anteriores)
{ let h = '07:00', n = 0; for (const b of linea.bloques) for (const e of b.escenas) if (e.hud) { if (e.hud[1]) h = e.hud[1]; if (typeof e.hud[2] === 'number') n = e.hud[2]; e.horaHeredada = h; e.horasHeredadas = n; } }
const ENV = env[BLOQUE];
const mundoMod = await import(`./mundos/${dirige.mundo}.js`);

// ---------- render
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.0;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
document.body.prepend(R.domElement);
const S = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(36, W / H, 0.05, 400); window._cam = cam;
const mundo = mundoMod.crea(S, R, THREE);
const relleno = new THREE.PointLight(0xfff4e8, 3.5, 10, 1.4); S.add(relleno);
const J = new Jager(); J.root.scale.setScalar(0.74); S.add(J.root);
if (mundo.vistete) mundo.vistete(J);
const OV = new THREE.Scene(); const ovCam = new THREE.PerspectiveCamera(36, W / H, 0.05, 50);
const comp = new EffectComposer(R); comp.addPass(new RenderPass(S, cam));
const bokeh = new BokehPass(S, cam, { focus: 5, aperture: 0.0016, maxblur: 0.007 }); comp.addPass(bokeh);
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.22, 0.45, 0.92); comp.addPass(bloom);
comp.addPass(new OutputPass());

// ---------- carteles 3D (textos de la locución) dentro de la escena
const fuente = '"Inter Display", Inter, sans-serif';
function cartel(texto, tipo) {
  const c = document.createElement('canvas'), x = c.getContext('2d');
  const sello = tipo === 'stamp', chip = tipo === 'lista';
  const size = sello ? 120 : chip ? 84 : 104;
  x.font = `800 ${size}px ${fuente}`;
  const lineas = []; let cur = '';
  for (const w of texto.split(' ')) { const p = cur ? cur + ' ' + w : w; if (x.measureText(p).width > 1500 && cur) { lineas.push(cur); cur = w; } else cur = p; }
  lineas.push(cur);
  const tw = Math.max(...lineas.map(l => x.measureText(l).width));
  c.width = Math.ceil(tw + 120); c.height = Math.ceil(lineas.length * size * 1.12 + 90);
  x.font = `800 ${size}px ${fuente}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
  if (sello) {
    x.strokeStyle = '#e0242c'; x.lineWidth = 14; x.beginPath(); x.roundRect(14, 14, c.width - 28, c.height - 28, 18); x.stroke();
    x.fillStyle = 'rgba(255,255,255,0.10)'; x.fill();
  } else if (chip) {
    x.fillStyle = 'rgba(250,244,230,0.96)'; x.beginPath(); x.roundRect(8, 8, c.width - 16, c.height - 16, 40); x.fill();
    x.strokeStyle = '#141414'; x.lineWidth = 8; x.stroke();
  }
  lineas.forEach((l, i) => {
    const y = c.height / 2 + (i - (lineas.length - 1) / 2) * size * 1.12;
    if (chip) { x.fillStyle = '#141414'; x.fillText(l, c.width / 2, y); return; }
    x.strokeStyle = '#0b0b0d'; x.lineWidth = 22; x.strokeText(l, c.width / 2, y);
    x.fillStyle = sello ? '#ff3a40' : (texto.match(/\d/) ? '#ffd23d' : '#ffffff'); x.fillText(l, c.width / 2, y);
  });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const alto = (sello ? 0.62 : chip ? 0.42 : 0.5) * (c.height / (size * 1.12 + 90));
  const m = new THREE.Mesh(new THREE.PlaneGeometry(alto * c.width / c.height, alto), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false, fog: false }));
  m.renderOrder = 10; m.userData.sello = sello; return m;
}

// ---------- escenas del bloque: textos, tomas de cámara y poses
const escenas = bl.escenas.map((e, i) => {
  const d = Object.assign({ lugar: 'base', jager: [0, 0, 0], atrezo: [] }, dirige.escenas[bl.id + ":" + e.clase] || dirige.escenas[e.clase] || {});
  const textos = e.textos.filter(t => t[0] !== null && t[0] < e.t1 - e.t0 - 0.2)
    .filter((t, k, arr) => arr.findIndex(u => u[1] === t[1]) === k).sort((a, b) => a[0] - b[0]);
  // cartel por texto (máximo 3 a la vez; se colocan alrededor del foco, alternando lados)
  const carteles = textos.map((t, k) => {
    const m = cartel(t[1], t[2]); m.visible = false; OV.add(m);
    const lado = [1, -1, 0][k % 3];
    return { m, t: t[0], tipo: t[2], off: V3(lado * 1.25 + (lado === 0 ? 0 : 0.1 * hash(i, k)), lado === 0 ? 2.75 : 2.05 + 0.25 * hash(k, i), 0.35) };
  });
  // tomas: cortes en los textos si están a ≥2.8 s; ninguna toma >5.5 s; ninguna <1.6 s
  const dur = e.t1 - e.t0, cortes = [0];
  const candidatos = [...textos.map(t => [t[0], 2.8]), ...d.atrezo.filter(a => !a.fondo && (a.t || 0) > 0.5).map(a => [a.t, 2.0])].sort((x, y) => x[0] - y[0]);
  for (const [t, sep] of candidatos) if (t - cortes[cortes.length - 1] >= sep && dur - t >= 1.6) cortes.push(t);
  const tomas = [];
  for (let k = 0; k < cortes.length; k++) {
    const a = cortes[k], b = k + 1 < cortes.length ? cortes[k + 1] : dur;
    const n = Math.max(1, Math.ceil((b - a) / 5.2));
    for (let j = 0; j < n; j++) tomas.push([a + (b - a) * j / n, a + (b - a) * (j + 1) / n]);
  }
  // poses por texto (o las de dirige)
  let poses = d.poses;
  if (!poses) {
    poses = [[0, d.pose0 || 'explica']];
    const ciclo = ['senala', 'explica', 'normal', 'explica'];
    textos.forEach((t, k) => {
      const s = t[1];
      let p = ciclo[(k + i) % ciclo.length];
      if (t[2] === 'stamp') p = 'senala';
      if (/\?/.test(s)) p = 'piensa';
      if (/!|¡|BIEN|SÍ\b/.test(s)) p = 'brazosArriba';
      if (/MIEDO|PELIGR|LOBO|OSO|HIENA|MATAR|MUERT|FRÍO/.test(s)) p = 'miedo';
      if (/ASCO|GUSANO|PIS|CACA|ORINA/.test(s)) p = 'asco';
      poses.push([t[0], p]);
    });
  }
  return { ...e, i, d, carteles, tomas, poses };
});
const atrezo = escenas.map(e => e.d.atrezo.map(a => { const o = mundo.atrezo(a); o.visible = false; S.add(o); return o; }));

// ---------- HUD y re-ganchos (HTML encima)
const hud = document.getElementById('hud'), hudTxt = document.getElementById('hudtxt'), vida = document.getElementById('vida'), rh = document.getElementById('rehook');
const flash = document.getElementById('flash'); const extra = document.getElementById('extra'), vlab = document.getElementById('vlab');
let ultimaHora = '07:00', ultimasHoras = 0;
const rehooks = (linea.rehook[BLOQUE] || []);

// ---------- tomas de cámara
const TIPOS = ['medio', 'atrezo', 'bajo', 'orbita', 'grua', 'general', 'atrezo', 'hombro', 'primer', 'medio', 'orbita', 'cenital'];
const ray = new THREE.Raycaster();
function libre(desde, hasta) {
  const dir = hasta.clone().sub(desde); const d = dir.length(); ray.set(desde, dir.normalize()); ray.far = d + 0.3;
  return ray.intersectObjects(mundo.solidos || [], false).length === 0;
}
const cacheTomas = new Map();
function toma(e, k, foco, objetivo) {
  const clave = e.i + ':' + k + ':' + (objetivo ? objetivo.c.x.toFixed(1) : '-');
  if (cacheTomas.has(clave)) return cacheTomas.get(clave);
  let mejor = null;
  for (let intento = 0; intento < 10; intento++) {
    const sh = toma0(e, k, foco, objetivo, intento * 0.65 * (intento % 2 ? 1 : -1));
    const dy = e.d.tumbado ? -0.75 : e.d.coche ? -0.2 : 0;   // Jager tumbado en la cama o sentado al volante: la cámara baja
    if (dy && !sh.foco) for (const v of [sh.p0, sh.p1, sh.t0, sh.t1]) v.y = Math.max(0.3, v.y + dy);
    if (mundo.limita) { mundo.limita(sh.p0, e.d.lugar); mundo.limita(sh.p1, e.d.lugar); }   // la cámara no sale de la habitación
    const ob = sh.foco || sh.t0;
    if (libre(ob, sh.p0) && libre(ob, sh.p1)) { mejor = sh; break; }
    if (!mejor) mejor = sh;
  }
  cacheTomas.set(clave, mejor); return mejor;
}
function toma0(e, k, foco, objetivo, giro) {
  let tipo = e.d.tomas?.[k] || TIPOS[Math.floor(hash(e.i * 7 + 3, k) * TIPOS.length)];
  if (tipo === 'atrezo' && !objetivo) tipo = 'orbita';
  const prev = k > 0 ? e._tipos?.[k - 1] : null;
  if (tipo === prev) tipo = TIPOS[(TIPOS.indexOf(tipo) + 3) % TIPOS.length];
  if (tipo === 'atrezo' && !objetivo) tipo = tipo === prev ? 'medio' : 'orbita';
  (e._tipos = e._tipos || [])[k] = tipo;
  const a = (hash(e.i, k * 13) - 0.5) * 1.4 + (e.d.mira ?? (dirige.miraJager ? (e.d.jager?.[2] || 0) : 0)) + giro;
  const F = foco.clone();
  const P = (r, h, ang) => V3(F.x + Math.sin(ang) * r, h, F.z + Math.cos(ang) * r);
  const T = (y) => V3(F.x, y, F.z);
  switch (tipo) {
    case 'primer': return { p0: P(2.1, 1.75, a), p1: P(1.8, 1.66, a + 0.12), t0: T(1.52), t1: T(1.52), fov: 32, ap: 0.0016 };
    case 'bajo': return { p0: P(3.2, 0.35, a), p1: P(2.8, 0.45, a - 0.15), t0: T(1.5), t1: T(1.55), fov: 40, ap: 0.0018 };
    case 'orbita': return { p0: P(4.6, 1.5, a - 0.45), p1: P(4.6, 1.6, a + 0.45), t0: T(1.25), t1: T(1.25), fov: 36, ap: 0.0016 };
    case 'grua': return { p0: P(4.8, 0.7, a), p1: P(5.4, 3.3, a + 0.2), t0: T(1.1), t1: T(1.0), fov: 38, ap: 0.0014 };
    case 'general': return { p0: P(9.5, 2.6, a - 0.2), p1: P(8.6, 2.3, a + 0.15), t0: T(1.2), t1: T(1.2), fov: 40, ap: 0.0008 };
    case 'atrezo': { const O = objetivo.c.clone(); const r = Math.max(1.7, objetivo.r * 2.6); const h = O.y + r * 0.22;
      return { p0: V3(O.x + Math.sin(a) * r * 1.2, h + 0.15, O.z + Math.cos(a) * r * 1.2), p1: V3(O.x + Math.sin(a + 0.15) * r, h, O.z + Math.cos(a + 0.15) * r), t0: O.clone(), t1: O.clone(), fov: 34, ap: 0.0018, foco: O }; }
    case 'hombro': return { p0: V3(F.x - 0.6, 1.8, F.z - 1.4), p1: V3(F.x - 0.75, 1.75, F.z - 1.1), t0: V3(F.x + 1.2, 1.4, F.z + 3), t1: V3(F.x + 1.4, 1.5, F.z + 3), fov: 42, ap: 0.0012, foco: V3(F.x + 1.3, 1.4, F.z + 3) };
    case 'cenital': return { p0: P(2.5, 6.5, a), p1: P(2.1, 5.6, a + 0.35), t0: T(0.8), t1: T(0.9), fov: 40, ap: 0.001 };
    default: return { p0: P(4.2, 1.55, a), p1: P(3.6, 1.5, a + 0.1), t0: T(1.3), t1: T(1.3), fov: 36, ap: 0.0016 };
  }
}

// ---------- dibujo de un segundo del bloque
window.renderAt = function (tb) {
  const e = escenas.find(s => tb >= s.t0 && tb < s.t1) || escenas[escenas.length - 1];
  const lt = Math.min(tb - e.t0, e.t1 - e.t0 - 1e-3);
  const d = e.d;
  mundo.lugar(d.lugar, e.hud, tb, d);
  // Jager: posición (puede andar de A a B) y pose
  let jp = V3(d.jager[0], 0, d.jager[1]), ry = d.jager[2] || 0, pose;
  const voz = Math.min(1, (ENV[Math.min(ENV.length - 1, Math.floor(tb * FPS))] || 0) * 1.25);
  let k0 = 0; for (let k = 0; k < e.poses.length; k++) if (lt >= e.poses[k][0]) k0 = k;
  const pa = POSES[e.poses[Math.max(0, k0 - 1)][1]] || POSES.normal, pb = POSES[e.poses[k0][1]] || POSES.normal;
  pose = k0 === 0 ? pb : mezclaPose(pa, pb, ease((lt - e.poses[k0][0]) / 0.35));
  if (d.anda) {
    const [x0, z0, x1, z1, a0 = 0, a1 = 0.75] = d.anda; const u = (lt / (e.t1 - e.t0) - a0) / (a1 - a0);
    if (u > 0 && u < 1) { pose = mezclaPose(pose, andar(lt), 0.85); }
    const k = ease(u); jp = V3(lerp(x0, x1, k), 0, lerp(z0, z1, k)); if (u > 0 && u < 1) ry = Math.atan2(x1 - x0, z1 - z0);
  }
  J.root.position.copy(jp); J.root.rotation.y = ry; J.root.visible = d.jager !== null && !d.sinJager;
  if (d.posefija) pose = { ...pose, ...POSES[d.posefija] };
  if (d.tumbado) { J.root.rotation.set(-Math.PI / 2, 0, 0); J.root.rotation.z = ry; J.root.position.y = d.tumbado; pose = mezclaPose(pose, POSES.dormido, 0.9); }
  else J.root.rotation.x = 0;
  J.aplica(pose, tb, d.tumbado ? 0 : voz);
  if (mundo.jagerExtra) mundo.jagerExtra(J, d, lt);
  // atrezo de la escena (aparece con rebote)
  atrezo.forEach((lista, i) => lista.forEach((o, j) => {
    o.visible = i === e.i; if (!o.visible) return;
    const a = e.d.atrezo[j]; const t0 = a.t || 0; const u = spring((lt - t0) * 1.6);
    o.visible = lt >= t0 && (a.hasta === undefined || lt < a.hasta);
    o.scale.setScalar(Math.max(0.001, u) * (a.s || 1));
    if (o.userData.anima) o.userData.anima(lt, tb);
  }));
  // cámara
  let kt = 0; for (let k = 0; k < e.tomas.length; k++) if (lt >= e.tomas[k][0]) kt = k;
  const [a0, a1] = e.tomas[kt];
  let objetivo = null, tMax = -1;
  atrezo[e.i].forEach((o, j) => { const a = e.d.atrezo[j]; const ta = a.t || 0;
    if (!a.fondo && ta <= a0 + 0.3 && ta > tMax && (a.hasta === undefined || a.hasta > a0)) { tMax = ta; objetivo = o; } });
  let obj = null;
  if (objetivo) { const sc = objetivo.scale.x; objetivo.scale.setScalar(e.d.atrezo[atrezo[e.i].indexOf(objetivo)].s || 1); objetivo.updateMatrixWorld(true);
    const bx = new THREE.Box3().setFromObject(objetivo); objetivo.scale.setScalar(sc);
    if (!bx.isEmpty()) { const c = bx.getCenter(new THREE.Vector3()), sz = bx.getSize(new THREE.Vector3()); obj = { c, r: Math.max(sz.x, sz.y, sz.z) / 2 }; } }
  const foco = d.foco ? V3(d.foco[0], 0, d.foco[1]) : jp;
  const sh = toma(e, kt, foco, obj); window._sh = sh;
  const u = (lt - a0) / (a1 - a0), k = ease(u);
  cam.position.copy(sh.p0.clone().lerp(sh.p1, k));
  cam.position.x += Math.sin(tb * 1.3) * 0.025; cam.position.y += Math.sin(tb * 1.9) * 0.018;   // cámara en mano suave
  const tgt = sh.t0.clone().lerp(sh.t1, k);
  // transición de entrada de escena: barrido / zoom / flash
  const te = lt;
  if (e.trans === 'whip' && te < 0.25) { tgt.x += (1 - te / 0.25) * 2.5; }
  cam.lookAt(tgt);
  relleno.position.copy(cam.position).add(V3(0.4, 0.5, 0)); relleno.intensity = (mundo.relleno || 3.5);
  cam.fov = sh.fov * (e.trans === 'zoom' && te < 0.35 ? lerp(0.7, 1, eo(te / 0.35)) : 1); cam.updateProjectionMatrix();
  atrezo[e.i].forEach(o => { if (o.visible && o.userData.billboard) { const q = cam.position.clone(); q.y = o.position.y; o.lookAt(q); } });
  bokeh.uniforms.focus.value = cam.position.distanceTo(sh.foco || V3(foco.x, 1.5, foco.z));
  bokeh.uniforms.aperture.value = sh.ap * (mundo.apertura || 1);
  flash.style.opacity = e.trans === 'flash' && te < 0.3 ? (1 - te / 0.3) * 0.9 : e.trans === 'glitch' && te < 0.12 ? 0.35 : 0;
  // carteles: aparecen con muelle, máximo 3 visibles, miran a la cámara
  const vivos = e.carteles.filter(c => lt >= c.t);
  const ult = vivos.slice(-3);
  escenas.forEach(s => s.carteles.forEach(c => { c.m.visible = false; }));
  // huecos en pantalla (a 3 m de la cámara): arriba-derecha, arriba-izquierda, centro-alto; con giro hacia el centro (efecto 3D)
  const HUECOS = [[0.86, 0.50, -0.28], [-0.86, 0.40, 0.28], [0, 0.66, 0]];
  ult.forEach((c, n) => {
    const v = spring((lt - c.t) * 1.5); const sale = ease((lt - (e.t1 - e.t0 - 0.25)) / 0.25);
    const k = e.carteles.indexOf(c) % 3; const [hx, hy, ry] = HUECOS[(k + (d.hueco || 0)) % 3];
    c.m.visible = true;
    const ancho = c.m.geometry.parameters.width, lim = k === 2 ? 1.5 : 1.05;
    const base = Math.min(1, lim / ancho) * (n < ult.length - 1 ? 0.82 : 1);
    const esc = (c.m.userData.sello ? lerp(2.0, 1, eo((lt - c.t) / 0.18)) : Math.max(0.001, v)) * (1 - sale);
    c.m.position.set(hx - (k === 0 ? 0 : 0) , hy + (1 - Math.min(1, v)) * -0.12, -3);
    c.m.rotation.set(0, ry, c.m.userData.sello ? -0.09 : Math.sin(tb * 1.3 + k) * 0.02);
    c.m.scale.setScalar(Math.max(0.001, esc * base));
  });
  mundo.anima(tb, cam);
  comp.render();
  R.autoClear = false; R.clearDepth(); R.render(OV, ovCam); R.autoClear = true;
  // HUD: «vida» (etiqueta, vida) o «batería» (día, hora, horas despierto, batería, destino, t0, t1)
  if (e.hud) {
    hud.style.opacity = 1;
    let v = e.hud[1];
    if (dirige.hud === 'bateria') {
      const [dia, hora, hrs, b0, b1, t0 = 0, t1 = 0.6] = e.hud;
      ultimaHora = hora || e.horaHeredada; ultimasHoras = (hrs ?? e.horasHeredadas);
      v = b1 === undefined || b1 === null ? b0 : lerp(b0, b1, ease((lt - t0) / Math.max(0.01, t1 - t0)));
      hudTxt.textContent = `${dia} ${ultimaHora}`; extra.style.opacity = 1; extra.textContent = `${ultimasHoras} H DESPIERTO`;
      vlab.textContent = `BATERÍA ${Math.round(v * 100)} %`;
    } else if (dirige.hud === 'ranking') {   // (puesto, asco, asco_destino, t0, t1): chip «Nº X» + asquerómetro que sube
      const [n, a0, a1, t0 = 0, t1 = 0.8] = e.hud;
      v = a1 === undefined || a1 === null ? a0 : lerp(a0, a1, ease((lt - t0) / Math.max(0.01, t1 - t0)));
      hudTxt.textContent = n ? `Nº ${n}` : 'TOP 10'; extra.style.opacity = 0; vlab.textContent = `${dirige.medidor || 'ASQUERÓMETRO'} ${Math.round(v * 100)} %`;
    } else if (dirige.hud === 'reloj') {   // (día, hora, vida, vida_destino, t0, t1): reloj de a bordo + barra de vida
      const [dia, hora, v0, v1, t0 = 0, t1 = 0.6] = e.hud;
      ultimaHora = hora || e.horaHeredada;
      v = v1 === undefined || v1 === null ? v0 : lerp(v0, v1, ease((lt - t0) / Math.max(0.01, t1 - t0)));
      hudTxt.textContent = `${dia} · ${ultimaHora}`; extra.style.opacity = 0; vlab.textContent = 'VIDA';
    } else { hudTxt.textContent = e.hud[0]; extra.style.opacity = 0; }
    vida.style.width = (v * 100) + '%';
    vida.style.background = dirige.hud === 'ranking' ? (v < 0.35 ? '#8bc34a' : v < 0.7 ? '#c8a020' : '#8a5a2a') : v > 0.7 ? '#3ad45a' : v > 0.45 ? '#f0c030' : '#e04040';
  } else hud.style.opacity = 0;
  const r = rehooks.find(([t]) => tb >= t && tb < t + 3.2);
  if (r) { const v = spring((tb - r[0]) * 1.6); rh.style.opacity = Math.min(1, (r[0] + 3.2 - tb) / 0.3); rh.style.transform = `translateX(-50%) scale(${0.6 + 0.4 * v})`; rh.textContent = r[1]; } else rh.style.opacity = 0;
};
window.duracion = bl.dur;
window.ready = true;
