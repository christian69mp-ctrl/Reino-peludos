// Mundo «Prehistoria» (vídeo 8): estepa nevada de la Edad de Hielo, campamento con tiendas de pieles y fuego, casa de huesos de mamut,
// boca de la cueva en el acantilado, sala profunda con pinturas (Altamira, manos en negativo) y un plató oscuro para los datos.
// La luz sigue el reloj del HUD (AMANECER → NOCHE).
import { Jager } from '../jager.js';

let THREE;
const LUGARES = { campamento: [0, 0], entrada: [0, -13], llanura: [34, 6], cueva: [220, 0], plato: [-220, 0], base: [0, 0] };
const LUZ = {   // sol (dir, color, intensidad), hemisferio (cielo, suelo, int), cielo (arriba, horizonte), niebla
  'AMANECER': { sol: [-8, 3, 6], sc: 0xffb27a, si: 2.2, h: [0x9fb4d8, 0x5a4a44, 0.55], cielo: [0x4a6fa8, 0xffc49a], nie: 0xd7c3b6 },
  'MAÑANA': { sol: [-6, 8, 5], sc: 0xfff0d8, si: 2.8, h: [0xbcd2ee, 0x6a5e58, 0.6], cielo: [0x5f8fd0, 0xdfe9f5], nie: 0xdfe7ef },
  'MEDIODÍA': { sol: [2, 12, 4], sc: 0xffffff, si: 3.0, h: [0xc8dcf5, 0x70645c, 0.65], cielo: [0x4f86d6, 0xe8f0fa], nie: 0xe4ebf2 },
  'TARDE': { sol: [8, 6, 4], sc: 0xffd9a8, si: 2.5, h: [0xb5c4de, 0x6a5848, 0.55], cielo: [0x5a7cc0, 0xffd6a8], nie: 0xe6d4c2 },
  'ANOCHECER': { sol: [9, 1.6, 3], sc: 0xff8a5a, si: 1.5, h: [0x6a6aa0, 0x3a2c30, 0.45], cielo: [0x2a2c5c, 0xff8a6a], nie: 0x8a6a78 },
  'NOCHE': { sol: [-4, 9, -3], sc: 0x8fa8ff, si: 0.55, h: [0x2a3460, 0x101018, 0.35], cielo: [0x050818, 0x1a2448], nie: 0x141a30 },
};

export function canvasTex(w, h, fn) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
export function rnd(seed) { let s = seed; return () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; }

export function usa(T) { THREE = T; }
export function crea(S, R, T) {
  THREE = T;
  const W = { S, apertura: 1 };
  S.fog = new THREE.Fog(0xdfe7ef, 18, 110);
  // cielo (degradado)
  const cieloMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() } },
    vertexShader: 'varying vec3 p; void main(){ p = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'uniform vec3 a; uniform vec3 b; varying vec3 p; void main(){ float k = smoothstep(-0.05, 0.55, p.y); gl_FragColor = vec4(mix(b, a, k), 1.); }' });
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), cieloMat); S.add(cielo);
  // estrellas
  const sg = new THREE.BufferGeometry(); const sp = []; const r1 = rnd(11);
  for (let i = 0; i < 1500; i++) { const a = r1() * Math.PI * 2, b = r1() * 1.3 + 0.12; sp.push(Math.cos(a) * Math.cos(b) * 280, Math.sin(b) * 280, Math.sin(a) * Math.cos(b) * 280); }
  sg.setAttribute('position', new THREE.Float32BufferAttribute(sp, 3));
  const estrellas = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffffff, size: 1.3, sizeAttenuation: false, fog: false, transparent: true })); S.add(estrellas);
  const luna = new THREE.Mesh(new THREE.SphereGeometry(7, 24, 16), new THREE.MeshBasicMaterial({ color: 0xeef2ff, fog: false })); luna.position.set(-90, 120, -200); S.add(luna);
  // luces
  const hemi = new THREE.HemisphereLight(0xffffff, 0x444444, 0.6); S.add(hemi);
  const sol = new THREE.DirectionalLight(0xffffff, 2.5); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 0.5, far: 60 }); sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02;
  S.add(sol); S.add(sol.target);
  // suelo nevado con relieve
  const nieveTex = canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#eef2f6'; x.fillRect(0, 0, w, h); const r = rnd(5); for (let i = 0; i < 2600; i++) { x.fillStyle = `rgba(${150 + r() * 60},${165 + r() * 60},${190 + r() * 50},${0.10 + r() * 0.12})`; x.beginPath(); x.arc(r() * w, r() * h, 2 + r() * 10, 0, 7); x.fill(); } });
  nieveTex.wrapS = nieveTex.wrapT = THREE.RepeatWrapping; nieveTex.repeat.set(30, 30);
  const sueloG = new THREE.PlaneGeometry(300, 300, 160, 160); const pos = sueloG.attributes.position;
  for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), y = pos.getY(i); const dc = Math.min(1, Math.hypot(x, y + 2) / 14); pos.setZ(i, (Math.sin(x * 0.11) * Math.cos(y * 0.09) * 1.2 + Math.sin(x * 0.31 + y * 0.2) * 0.35) * dc * dc); }
  sueloG.computeVertexNormals();
  const suelo = new THREE.Mesh(sueloG, new THREE.MeshStandardMaterial({ map: nieveTex, roughness: 0.92, color: 0xffffff })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; S.add(suelo);
  // montañas
  const roca = new THREE.MeshStandardMaterial({ color: 0x6d6e78, roughness: 0.95, flatShading: true });
  const nieveM = new THREE.MeshStandardMaterial({ color: 0xf6f8fb, roughness: 0.8, flatShading: true });
  const r2 = rnd(21);
  for (let i = 0; i < 26; i++) {
    const a = (i / 26) * Math.PI * 2 + r2() * 0.2, d = 95 + r2() * 45, h = 26 + r2() * 38;
    const m = new THREE.Mesh(new THREE.ConeGeometry(18 + r2() * 14, h, 7, 3), roca); m.position.set(Math.cos(a) * d, h / 2 - 2, Math.sin(a) * d); m.rotation.y = r2() * 3; S.add(m);
    const c = new THREE.Mesh(new THREE.ConeGeometry((18 + 7) * 0.42, h * 0.36, 7), nieveM); c.position.set(m.position.x, h - 2 - h * 0.17, m.position.z); c.rotation.y = m.rotation.y; S.add(c);
  }
  // pinos
  const pinoM = new THREE.MeshStandardMaterial({ color: 0x1f4a34, roughness: 0.9, flatShading: true });
  const troncoM = new THREE.MeshStandardMaterial({ color: 0x4a3222, roughness: 0.9 });
  const r3 = rnd(33);
  const pino = (x, z, s) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s);
    const t = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.16, 1, 6), troncoM); t.position.y = 0.5; g.add(t);
    for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(1.1 - k * 0.28, 1.5, 7), pinoM); c.position.y = 1.3 + k * 0.75; c.castShadow = true; g.add(c);
      const n = new THREE.Mesh(new THREE.ConeGeometry(0.62 - k * 0.16, 0.5, 7), nieveM); n.position.y = 1.8 + k * 0.75; g.add(n); }
    S.add(g); };
  for (let i = 0; i < 140; i++) { const a = r3() * Math.PI * 2, d = 14 + r3() * 70; const x = Math.cos(a) * d, z = Math.sin(a) * d; if (Math.abs(x - 34) < 9 && Math.abs(z - 6) < 9) continue; pino(x, z, 1.4 + r3() * 1.6); }
  // acantilado con la boca de la cueva (detrás del campamento)
  const roca2 = new THREE.MeshStandardMaterial({ color: 0x7a7066, roughness: 0.95, flatShading: true });
  const r4 = rnd(44);
  for (let i = 0; i < 22; i++) { const g = new THREE.IcosahedronGeometry(3 + r4() * 3, 1); const m = new THREE.Mesh(g, roca2); m.position.set(-24 + i * 2.3, 2 + r4() * 3, -20 - r4() * 2.5); m.scale.set(1, 1.6 + r4() * 0.8, 1); m.castShadow = true; m.receiveShadow = true; if (Math.abs(m.position.x) < 2.6) m.position.z -= 4; S.add(m); }
  const boca = new THREE.Mesh(new THREE.CircleGeometry(2.6, 32, 0, Math.PI), new THREE.MeshBasicMaterial({ color: 0x07060a })); boca.position.set(0, 0.01, -17.4); S.add(boca);
  const arco = new THREE.Mesh(new THREE.TorusGeometry(2.7, 0.8, 8, 20, Math.PI), roca2); arco.position.set(0, 0, -17.2); arco.castShadow = true; S.add(arco);
  // campamento: tiendas de pieles y fuego
  const piel = new THREE.MeshStandardMaterial({ color: 0x8a6440, roughness: 0.95 });
  const piel2 = new THREE.MeshStandardMaterial({ color: 0x6e4c30, roughness: 0.95 });
  [[-4.5, -4, 0.3], [4.8, -5.5, -0.4], [7.5, -1, 1.2]].forEach(([x, z, r], i) => {
    const t = new THREE.Mesh(new THREE.ConeGeometry(1.9, 3.2, 9, 1, true), i % 2 ? piel2 : piel); t.position.set(x, 1.6, z); t.rotation.y = r; t.castShadow = true; t.receiveShadow = true; S.add(t);
    for (let k = 0; k < 4; k++) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.2, 5), troncoM); const a = k * 1.57 + r; p.position.set(x + Math.cos(a) * 0.25, 3.5, z + Math.sin(a) * 0.25); p.rotation.set(Math.sin(a) * 0.35, 0, -Math.cos(a) * 0.35); S.add(p); }
  });
  // casa de huesos de mamut (Mezhyrich, Ucrania)
  const huesoM = new THREE.MeshStandardMaterial({ color: 0xe8dcc0, roughness: 0.7 });
  const casa = new THREE.Group(); casa.position.set(-8, 0, 2.5); S.add(casa);
  const dom = new THREE.Mesh(new THREE.SphereGeometry(2.2, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), piel2); dom.castShadow = true; casa.add(dom);
  for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2; const c = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.08, 6, 12, Math.PI * 0.9), huesoM); c.position.set(Math.cos(a) * 2.1, 0.5, Math.sin(a) * 2.1); c.rotation.set(0, -a, Math.PI / 2); c.castShadow = true; casa.add(c); }
  for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2 + 0.3; const c = new THREE.Mesh(new THREE.TorusGeometry(1.6, 0.11, 6, 16, Math.PI * 0.7), huesoM); c.position.set(Math.cos(a) * 1.2, 1.2, Math.sin(a) * 1.2); c.rotation.set(Math.PI / 2, 0, a); casa.add(c); }
  // fuego del campamento
  W.fuego = fuego(0.0, 1.6); W.fuego.position.set(1.4, 0, -1.6); S.add(W.fuego);
  // nieve que cae
  const ng = new THREE.BufferGeometry(); const np = []; const r5 = rnd(55);
  for (let i = 0; i < 2500; i++) np.push(r5() * 40 - 20, r5() * 14, r5() * 40 - 20);
  ng.setAttribute('position', new THREE.Float32BufferAttribute(np, 3));
  const copo = canvasTex(32, 32, (x) => { const g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, '#fff'); g.addColorStop(1, '#fff0'); x.fillStyle = g; x.fillRect(0, 0, 32, 32); });
  const nieve = new THREE.Points(ng, new THREE.PointsMaterial({ size: 0.07, map: copo, transparent: true, depthWrite: false, color: 0xffffff })); S.add(nieve);
  W.nieve = nieve; W.nieveBase = np.slice();

  // ---------- interior de la cueva (lejos, en x=220)
  const cueva = new THREE.Group(); cueva.position.set(220, 0, 0); S.add(cueva);
  const paredTex = canvasTex(1024, 512, (x, w, h) => {
    x.fillStyle = '#8a6a50'; x.fillRect(0, 0, w, h); const r = rnd(9);
    for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(${90 + r() * 70},${60 + r() * 50},${40 + r() * 30},0.25)`; x.beginPath(); x.ellipse(r() * w, r() * h, 6 + r() * 40, 4 + r() * 20, r() * 3, 0, 7); x.fill(); }
    // bisontes de Altamira (ocre y carbón) y manos en negativo
    const bisonte = (cx, cy, s, flip) => { x.save(); x.translate(cx, cy); x.scale(flip ? -s : s, s);
      x.fillStyle = '#a8401c'; x.beginPath(); x.ellipse(0, 0, 70, 38, 0, 0, 7); x.fill(); x.beginPath(); x.ellipse(-62, -10, 30, 26, 0, 0, 7); x.fill();
      x.fillStyle = '#1c120c'; x.beginPath(); x.ellipse(20, -30, 46, 22, -0.2, 0, 7); x.fill(); x.beginPath(); x.ellipse(-70, -14, 16, 18, 0, 0, 7); x.fill();
      x.strokeStyle = '#1c120c'; x.lineWidth = 7; for (const lx of [-40, -20, 30, 50]) { x.beginPath(); x.moveTo(lx, 25); x.lineTo(lx + 4, 62); x.stroke(); }
      x.beginPath(); x.moveTo(-84, -30); x.quadraticCurveTo(-96, -52, -80, -60); x.stroke(); x.restore(); };
    bisonte(260, 210, 1.3, false); bisonte(560, 170, 1.0, true); bisonte(760, 290, 1.15, false);
    const mano = (cx, cy, s, rot) => { x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(s, s);
      const g = x.createRadialGradient(0, 0, 10, 0, 0, 70); g.addColorStop(0, 'rgba(170,40,20,0.95)'); g.addColorStop(1, 'rgba(170,40,20,0)'); x.fillStyle = g; x.fillRect(-80, -90, 160, 170);
      x.fillStyle = '#8a6a50'; x.beginPath(); x.ellipse(0, 12, 26, 30, 0, 0, 7); x.fill();
      for (const [fx, fl, fa] of [[-24, 44, -0.5], [-10, 56, -0.12], [4, 60, 0], [18, 54, 0.12], [30, 40, 0.5]]) { x.save(); x.translate(fx * 0.8, -4); x.rotate(fa); x.beginPath(); x.roundRect(-6, -fl, 12, fl, 6); x.fill(); x.restore(); }
      x.restore(); };
    mano(120, 380, 1, -0.2); mano(400, 400, 0.9, 0.3); mano(900, 130, 1, 0.1); mano(660, 420, 0.8, -0.4);
  });
  paredTex.wrapS = THREE.RepeatWrapping; paredTex.repeat.set(3, 1);
  const sala = new THREE.Mesh(new THREE.SphereGeometry(9, 40, 24), new THREE.MeshStandardMaterial({ map: paredTex, side: THREE.BackSide, roughness: 0.95 }));
  { const p = sala.geometry.attributes.position; const rr = rnd(77); for (let i = 0; i < p.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(p, i); v.multiplyScalar(1 + (Math.sin(v.x * 1.3) * Math.cos(v.z * 1.1 + v.y) * 0.06)); if (v.y < 0) v.y *= 0.05; p.setXYZ(i, v.x, v.y, v.z); } sala.geometry.computeVertexNormals(); }
  sala.scale.set(0.75, 0.42, 0.62); sala.receiveShadow = true; cueva.add(sala);
  const lamparaLuz = new THREE.PointLight(0xffa050, 22, 16, 1.3); lamparaLuz.position.set(1.4, 0.9, 1.6); lamparaLuz.castShadow = true; lamparaLuz.shadow.mapSize.set(1024, 1024); cueva.add(lamparaLuz);
  W.lamparaLuz = lamparaLuz;
  // ---------- plató de datos (lejos, en x=-220): suelo brillante, focos y polvo
  const plato = new THREE.Group(); plato.position.set(-220, 0, 0); S.add(plato);
  const ps = new THREE.Mesh(new THREE.CircleGeometry(30, 64), new THREE.MeshStandardMaterial({ color: 0x15121c, roughness: 0.3, metalness: 0.6 })); ps.rotation.x = -Math.PI / 2; ps.position.y = 0.02; ps.receiveShadow = true; plato.add(ps);
  const anillo = new THREE.Mesh(new THREE.TorusGeometry(3.2, 0.05, 8, 96), new THREE.MeshBasicMaterial({ color: 0xffb23d })); anillo.rotation.x = Math.PI / 2; anillo.position.y = 0.03; plato.add(anillo);
  const foco = new THREE.SpotLight(0xfff0d8, 55, 30, 0.45, 0.5, 1.4); foco.position.set(0, 9, 3); foco.target.position.set(0, 0, 0); foco.castShadow = true; plato.add(foco); plato.add(foco.target);
  const foco2 = new THREE.SpotLight(0x6a8aff, 60, 30, 0.6, 0.6, 1.4); foco2.position.set(-6, 5, -5); foco2.target.position.set(0, 1, 0); plato.add(foco2); plato.add(foco2.target);
  W.focos = [foco, foco2];

  // sólidos para que la cámara no se meta dentro (todo menos suelo, cielo, partículas y la sala de la cueva)
  W.solidos = [];
  S.traverse(o => { if (o.isMesh && o !== suelo && o !== cielo && o !== sala && o !== ps && o !== boca && !o.material.transparent && o.geometry.boundingSphere !== undefined) W.solidos.push(o); });
  S.traverse(o => { if (o.isMesh && o !== suelo && o !== cielo && o !== sala && o !== ps && o !== boca && !W.solidos.includes(o) && !(o.material.blending === THREE.AdditiveBlending)) W.solidos.push(o); });
  // fondo del plató: cilindro oscuro con rejilla y luces
  const fondoTex = canvasTex(2048, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#05060f'); g.addColorStop(0.7, '#1a1440'); g.addColorStop(1, '#3a2060'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    x.strokeStyle = 'rgba(120,140,255,0.18)'; x.lineWidth = 2; for (let i = 0; i < w; i += 64) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, h); x.stroke(); } for (let j = 0; j < h; j += 64) { x.beginPath(); x.moveTo(0, j); x.lineTo(w, j); x.stroke(); }
    const r = rnd(3); for (let i = 0; i < 160; i++) { x.fillStyle = `rgba(255,${180 + r() * 60},${80 + r() * 80},${0.3 + r() * 0.6})`; x.beginPath(); x.arc(r() * w, r() * h * 0.6, 1 + r() * 3, 0, 7); x.fill(); } });
  fondoTex.wrapS = THREE.RepeatWrapping; fondoTex.repeat.set(2, 1);
  const fondo = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 14, 64, 1, true), new THREE.MeshBasicMaterial({ map: fondoTex, side: THREE.BackSide, fog: false })); fondo.position.y = 6; plato.add(fondo);
  for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; const col = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 7, 8), new THREE.MeshBasicMaterial({ color: k % 2 ? 0xff6a3d : 0x6a8aff })); col.position.set(Math.cos(a) * 9, 3.5, Math.sin(a) * 9); plato.add(col); }
  // ---------- funciones del mundo
  let lugarAct = null;
  W.lugar = (nombre, hud, tb, d) => {
    const hora = Array.isArray(hud) ? hud[0] : (hud || 'MEDIODÍA');
    const [cx, cz] = LUGARES[nombre] || LUGARES.base;
    const L = LUZ[hora] || LUZ['MEDIODÍA'];
    const interior = nombre === 'cueva' || nombre === 'plato';
    cieloMat.uniforms.a.value.setHex(interior ? 0x000000 : L.cielo[0]); cieloMat.uniforms.b.value.setHex(interior ? 0x000000 : L.cielo[1]);
    S.fog.color.setHex(interior ? (nombre === 'cueva' ? 0x120a06 : 0x08070c) : L.nie);
    S.fog.near = interior ? 6 : 18; S.fog.far = interior ? 26 : 110;
    sol.color.setHex(L.sc); sol.intensity = interior ? 0 : L.si;
    sol.position.set(cx + L.sol[0] * 3, L.sol[1] * 3, cz + L.sol[2] * 3); sol.target.position.set(cx, 0, cz);
    hemi.color.setHex(nombre === 'cueva' ? 0xffb070 : L.h[0]); hemi.groundColor.setHex(nombre === 'cueva' ? 0x402010 : L.h[1]); hemi.intensity = nombre === 'cueva' ? 0.22 : nombre === 'plato' ? 0.12 : L.h[2];
    estrellas.visible = !interior && (hora === 'NOCHE' || hora === 'ANOCHECER'); estrellas.material.opacity = hora === 'NOCHE' ? 1 : 0.4;
    luna.visible = !interior && hora === 'NOCHE';
    nieve.visible = !interior; nieve.position.set(cx, 0, cz);
    W.fuego.visible = !interior; W.fuego.userData.base = (hora === 'NOCHE' || hora === 'ANOCHECER') ? 26 : 6;
    lamparaLuz.visible = nombre === 'cueva'; W.focos.forEach(f => f.visible = nombre === 'plato');
    W.offset = [cx, cz];
    W.apertura = interior ? 1.2 : 1; W.relleno = nombre === 'cueva' ? 2.5 : (hora === 'NOCHE' ? 5 : 3);
    lugarAct = nombre;
  };
  W.atrezo = (a) => {
    let o;
    if (a.e) o = emoji(a.e, a.tam || 1.4);
    else if (a.m === 'fuego') o = fuego(0, 1);
    else if (a.m === 'tribu') o = tribu(a.n || 3, a.sep || 1.2);
    else if (a.m === 'lampara') o = lampara();
    else if (a.m === 'hueso') o = hueso();
    else if (a.m === 'propulsor') o = propulsor();
    else if (a.m === 'lanza') o = lanza();
    else if (a.m === 'flauta') o = flauta();
    else if (a.m === 'collar') o = collar();
    else if (a.m === 'aguja') o = aguja();
    else if (a.m === 'texto') o = textoGrande(a.txt, a.col);
    else o = new THREE.Group();
    const [cx, cz] = LUGARES[a.lugar || 'base'] || [0, 0];
    o.position.set((a.x || 0), a.y || 0, (a.z || 0));
    if (a.abs !== false && a.lugar) o.position.add(new THREE.Vector3(cx, 0, cz));
    o.rotation.y = a.ry || 0;
    if (a.gira) { const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.rotation.y = (a.ry || 0) + lt * a.gira; prev && prev(lt, tb); }; }
    if (a.flota) { const y0 = o.position.y; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.y = y0 + Math.sin(tb * 2) * 0.08; prev && prev(lt, tb); }; }
    if (a.anda) { const [dx, dz] = a.anda; const x0 = o.position.x, z0 = o.position.z; const prev = o.userData.anima; o.userData.anima = (lt, tb) => { o.position.x = x0 + dx * lt; o.position.z = z0 + dz * lt; o.position.y = (a.y || 0) + Math.abs(Math.sin(lt * 6)) * 0.08; prev && prev(lt, tb); }; }
    return o;
  };
  W.vistete = (J) => {   // capa de pieles sobre la camiseta (como en la versión 2D)
    const capa = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.34, 0.32, 16, 1, true, 0, Math.PI * 2), new THREE.MeshStandardMaterial({ color: 0x9a7048, roughness: 1, side: THREE.DoubleSide }));
    capa.position.y = 0.64; capa.castShadow = true; J.tronco.add(capa);
    for (let k = 0; k < 10; k++) { const p = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.12, 5), capa.material); const a = k / 10 * Math.PI * 2; p.position.set(Math.cos(a) * 0.33, 0.45, Math.sin(a) * 0.33 * 0.8); p.rotation.x = Math.PI; J.tronco.add(p); }
  };
  W.anima = (tb, cam) => {
    // nieve
    const p = nieve.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) { const y0 = W.nieveBase[i * 3 + 1]; let y = (y0 - tb * 0.8) % 14; if (y < 0) y += 14; p.setY(i, y); p.setX(i, W.nieveBase[i * 3] + Math.sin(tb * 0.7 + i) * 0.3); }
    p.needsUpdate = true;
    // fuegos y lámpara
    S.traverse(o => { if (o.userData.llama) o.userData.llama(tb); });
    W.lamparaLuz.intensity = 22 + Math.sin(tb * 13) * 2.5 + Math.sin(tb * 7.3) * 2.5;
  };
  return W;
}

// ---------- atrezo
export function emoji(ch, tam) {
  const t = canvasTex(256, 256, (x) => { x.font = '210px "Noto Color Emoji"'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(ch, 128, 140); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(tam, tam), new THREE.MeshStandardMaterial({ map: t, transparent: true, alphaTest: 0.4, roughness: 0.8, side: THREE.DoubleSide }));
  m.castShadow = true; m.position.y = tam / 2; const g = new THREE.Group(); g.add(m); g.userData.billboard = true; return g;
}
export function fuego(x, s) {
  const g = new THREE.Group(); g.position.set(x, 0, 0.6); g.scale.setScalar(s);
  const lena = new THREE.MeshStandardMaterial({ color: 0x3a2516, roughness: 0.9 });
  for (let k = 0; k < 5; k++) { const l = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.07, 0.9, 6), lena); l.rotation.set(Math.PI / 2 - 0.35, k * 1.25, 0); l.position.y = 0.12; l.castShadow = true; g.add(l); }
  const piedras = new THREE.MeshStandardMaterial({ color: 0x555559, roughness: 1, flatShading: true });
  for (let k = 0; k < 9; k++) { const p = new THREE.Mesh(new THREE.DodecahedronGeometry(0.13), piedras); const a = k / 9 * Math.PI * 2; p.position.set(Math.cos(a) * 0.55, 0.06, Math.sin(a) * 0.55); g.add(p); }
  const llamas = [];
  [[0xffd25a, 0.22, 0.8], [0xff8a2a, 0.3, 0.6], [0xff4a1a, 0.36, 0.45]].forEach(([c, r, h], i) => {
    const f = new THREE.Mesh(new THREE.ConeGeometry(r, h, 10, 1, true), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.85 - i * 0.15, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    f.position.y = 0.2 + h / 2; g.add(f); llamas.push(f);
  });
  const luz = new THREE.PointLight(0xff8a3a, 8, 16, 1.6); luz.position.y = 0.8; luz.castShadow = true; luz.shadow.mapSize.set(512, 512); g.add(luz); g.userData.luz = luz;
  const base = luz.intensity;
  g.userData.llama = (tb) => { llamas.forEach((f, i) => { const k = 1 + Math.sin(tb * (11 + i * 3) + i) * 0.12 + Math.sin(tb * 23 + i) * 0.06; f.scale.set(1, k, 1); f.rotation.y = tb * (1 + i); });
    luz.intensity = (g.userData.base || base) * (1 + Math.sin(tb * 13) * 0.12 + Math.sin(tb * 29) * 0.08); };
  return g;
}
function tribu(n, sep) {
  const g = new THREE.Group(); const pelos = [0x2a1a10, 0x6a4020, 0x1a1a1a, 0xa07040]; const pieles = [0x8a6440, 0x6e4c30, 0xa88058, 0x5a3c26];
  const miembros = [];
  for (let i = 0; i < n; i++) {
    const j = new Jager(); j.root.scale.setScalar(0.74); j.root.position.x = (i - (n - 1) / 2) * sep; j.root.position.z = (i % 2) * -0.6; j.root.scale.multiplyScalar(0.92 + (i % 3) * 0.05);
    j.cabeza.children.forEach(c => { if (c.type === 'Group') c.children.forEach(h => { if (h.material && h.material.color) h.material = h.material.clone(), h.material.color.setHex(pelos[i % 4]); }); });
    const capa = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.36, 0.5, 14, 1, true), new THREE.MeshStandardMaterial({ color: pieles[i % 4], roughness: 1, side: THREE.DoubleSide })); capa.position.y = 0.52; j.tronco.add(capa);
    g.add(j.root); miembros.push(j);
  }
  const poses = ['normal', 'explica', 'brazosArriba', 'senala', 'piensa'];
  g.userData.anima = (lt, tb) => miembros.forEach((j, i) => { const P = { ...((['normal', 'explica', 'brazosArriba', 'saluda'])[(i + Math.floor(lt / 2.5)) % 4] && {}) };
    j.aplica({ brazoI: [0.3 + Math.sin(tb * 2 + i) * 0.2, 0.6], brazoD: [0.3 + Math.cos(tb * 1.7 + i) * 0.3, 0.9], expr: i % 2 ? 'feliz' : 'normal' }, tb + i * 1.3, 0); });
  return g;
}
export function lampara() {
  const g = new THREE.Group();
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.12, 0.08, 14), new THREE.MeshStandardMaterial({ color: 0x8a8070, roughness: 0.9 })); p.position.y = 0.04; g.add(p);
  const f = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffc060 })); f.position.y = 0.13; f.scale.y = 1.8; g.add(f);
  g.userData.llama = (tb) => f.scale.set(1, 1.6 + Math.sin(tb * 17) * 0.3, 1);
  return g;
}
function hueso() {
  const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: 0xeee2c8, roughness: 0.6 });
  const c = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.9, 12), m); c.rotation.z = Math.PI / 2; c.position.y = 0.6; g.add(c);
  for (const s of [-1, 1]) for (const d of [-1, 1]) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 10), m); b.position.set(s * 0.47, 0.6 + d * 0.07, 0); g.add(b); }
  const tu = new THREE.Mesh(new THREE.CircleGeometry(0.07, 14), new THREE.MeshStandardMaterial({ color: 0xc0503a, roughness: 0.5 })); tu.position.set(0.0, 0.6, 0.081); g.add(tu);
  g.children.forEach(o => o.castShadow = true); return g;
}
function lanza() {
  const g = new THREE.Group();
  const a = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.2, 8), new THREE.MeshStandardMaterial({ color: 0x8a6a40 })); a.rotation.z = Math.PI / 2 - 0.15; a.position.y = 1.1; g.add(a);
  const p = new THREE.Mesh(new THREE.ConeGeometry(0.06, 0.25, 4), new THREE.MeshStandardMaterial({ color: 0x3a3a40, flatShading: true })); p.rotation.z = -Math.PI / 2 - 0.15; p.position.set(1.18, 1.26, 0); g.add(p);
  return g;
}
function propulsor() {
  const g = lanza();
  const pr = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.05, 0.06), new THREE.MeshStandardMaterial({ color: 0xd9c9a0 })); pr.position.set(-1.1, 0.95, 0); pr.rotation.z = -0.15; g.add(pr);
  return g;
}
function flauta() {
  const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: 0xeee2c8, roughness: 0.6 });
  const c = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.04, 0.8, 12), m); c.rotation.z = Math.PI / 2; c.position.y = 1.0; g.add(c);
  for (let k = 0; k < 5; k++) { const h = new THREE.Mesh(new THREE.CircleGeometry(0.015, 8), new THREE.MeshBasicMaterial({ color: 0x222222 })); h.position.set(-0.2 + k * 0.1, 1.046, 0); h.rotation.x = -Math.PI / 2; g.add(h); }
  return g;
}
function collar() {
  const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: 0xf5ebe0, roughness: 0.4 });
  for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2; const c = new THREE.Mesh(k % 3 ? new THREE.SphereGeometry(0.05, 8, 6) : new THREE.ConeGeometry(0.035, 0.12, 6), m); c.position.set(Math.cos(a) * 0.35, 1.0 + Math.sin(a) * 0.35, 0); g.add(c); }
  return g;
}
function aguja() {
  const g = new THREE.Group();
  const c = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.002, 0.9, 8), new THREE.MeshStandardMaterial({ color: 0xeee2c8 })); c.rotation.z = Math.PI / 2 - 0.4; c.position.y = 1; g.add(c);
  const hilo = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.006, 6, 20), new THREE.MeshStandardMaterial({ color: 0x8a5a30 })); hilo.position.set(-0.45, 1.18, 0); g.add(hilo);
  return g;
}
export function textoGrande(txt, col = '#ffd23d') {    // número o palabra enorme de pie en la escena (con relieve aparente y sombra)
  const t = canvasTex(1024, 360, (x, w, h) => { x.font = '900 260px "Inter Display", Inter, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
    x.strokeStyle = '#0b0b0d'; x.lineWidth = 34; x.strokeText(txt, w / 2, h / 2); x.fillStyle = col; x.fillText(txt, w / 2, h / 2); });
  const g = new THREE.Group();
  const m = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 1.27), new THREE.MeshStandardMaterial({ map: t, transparent: true, alphaTest: 0.3, roughness: 0.4, emissive: 0x222222, side: THREE.DoubleSide }));
  m.position.y = 1.0; m.castShadow = true; g.add(m); g.userData.billboard = true; return g;
}
