// Jager en 3D real (three.js): stickman con articulaciones, contorno de cómic, cara dibujada que cambia de expresión
// y boca que se mueve con la voz. Pelo castaño con mechas rubias, como el personaje original (avatar del canal): camiseta de fútbol negra con cuello en V blanco, ribetes blancos, escudo y 69, pantalón corto negro con franjas blancas, calcetines blancos altos y zapatillas blancas y rojas.
import * as THREE from 'three';

const NEGRO = 0x111114;
const LINEA = 0x050506;

function hull(mesh, grosor = 0.035) {           // contorno de cómic (casco invertido)
  const m = new THREE.Mesh(mesh.geometry, new THREE.MeshBasicMaterial({ color: LINEA, side: THREE.BackSide }));
  m.scale.setScalar(1 + grosor / Math.max(0.05, mesh.geometry.boundingSphere?.radius || 0.3));
  mesh.add(m); return m;
}

function capsula(r, largo, color, rough = 0.55) {
  const g = new THREE.CapsuleGeometry(r, largo, 6, 14); g.translate(0, -largo / 2 - r * 0.2, 0); g.computeBoundingSphere();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: 0.05 }));
  m.castShadow = true; return m;
}

function texCamiseta(frente) {
  // la cápsula envuelve la textura: u=0 es el frente (+z) y u=0.5 la espalda. Se dibuja el frente en el centro y se desplaza 0.5.
  // Camiseta del personaje original: negra, cuello en V blanco, ribetes laterales blancos, escudo blanco y «69» pequeño en el pecho; 69 grande detrás.
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const x = c.getContext('2d');
  x.fillStyle = '#141418'; x.fillRect(0, 0, 1024, 512);
  x.strokeStyle = '#f2f2f2'; x.lineCap = 'round'; x.lineJoin = 'round';
  x.lineWidth = 16; x.beginPath(); x.moveTo(512 - 78, 0); x.lineTo(512, 92); x.lineTo(512 + 78, 0); x.stroke();     // cuello en V
  x.lineWidth = 10; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(512 + s * 205, 150); x.lineTo(512 + s * 205, 512); x.stroke(); }   // ribetes
  // escudo (pecho derecho del personaje = izquierda de la imagen)
  x.fillStyle = '#f2f2f2'; x.beginPath(); const bx = 512 - 105, by = 150;
  x.moveTo(bx - 24, by - 28); x.lineTo(bx + 24, by - 28); x.lineTo(bx + 24, by + 4); x.quadraticCurveTo(bx + 22, by + 26, bx, by + 36); x.quadraticCurveTo(bx - 22, by + 26, bx - 24, by + 4); x.closePath(); x.fill();
  x.fillStyle = '#141418'; x.fillRect(bx - 4, by - 18, 8, 34);
  x.textAlign = 'center'; x.fillStyle = '#f2f2f2';
  x.font = '800 70px "Inter Display", Inter, sans-serif'; x.fillText('69', 512 + 105, 178);
  x.font = '800 170px "Inter Display", Inter, sans-serif'; x.fillText('69', 0, 330); x.fillText('69', 1024, 330);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function texPantalon() {
  // pantalón corto negro con franja blanca en cada costado y ribete blanco abajo
  const c = document.createElement('canvas'); c.width = 512; c.height = 128; const x = c.getContext('2d');
  x.fillStyle = '#18181c'; x.fillRect(0, 0, 512, 128);
  x.fillStyle = '#f2f2f2'; for (const u of [128, 384]) x.fillRect(u - 7, 0, 14, 128);
  x.fillRect(0, 112, 512, 8);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

// Cara: lienzo que se redibuja (ojos, cejas, boca) y se proyecta sobre la mitad delantera de la cabeza.
class Cara {
  constructor() {
    this.c = document.createElement('canvas'); this.c.width = 512; this.c.height = 512; this.x = this.c.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.c); this.tex.colorSpace = THREE.SRGBColorSpace;
    this.k = '';
  }
  dibuja(expr, boca, parpadeo, mirarX = 0) {
    const key = expr + '|' + boca.toFixed(2) + '|' + parpadeo.toFixed(2) + '|' + mirarX.toFixed(2);
    if (key === this.k) return; this.k = key;
    const x = this.x; x.clearRect(0, 0, 512, 512);
    x.strokeStyle = '#0a0a0c'; x.fillStyle = '#0a0a0c'; x.lineCap = 'round'; x.lineWidth = 14;
    const ex = 256 + mirarX * 18, ey = 236;
    // ojos
    for (const s of [-1, 1]) {
      const ox = ex + s * 62;
      if (parpadeo > 0.5) { x.beginPath(); x.moveTo(ox - 22, ey); x.lineTo(ox + 22, ey); x.stroke(); }
      else if (expr === 'feliz') { x.beginPath(); x.arc(ox, ey + 12, 22, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); }
      else if (expr === 'sorpresa' || expr === 'miedo') { x.beginPath(); x.arc(ox, ey, 26, 0, 7); x.lineWidth = 9; x.stroke(); x.beginPath(); x.arc(ox, ey, 10, 0, 7); x.fill(); x.lineWidth = 14; }
      else { x.beginPath(); x.ellipse(ox, ey, 15, 21, 0, 0, 7); x.fill(); }
    }
    // coloretes (como el personaje original)
    x.fillStyle = 'rgba(255,140,160,0.55)'; for (const s of [-1, 1]) { x.beginPath(); x.ellipse(ex + s * 98, ey + 58, 24, 16, 0, 0, 7); x.fill(); }
    x.fillStyle = '#0a0a0c';
    // cejas
    x.lineWidth = 12;
    const cejas = { enfado: [16, -1], miedo: [-12, 1], sorpresa: [-26, 0], asco: [6, -1], triste: [-6, 1], duda: [0, 2] }[expr] || [-4, 0];
    for (const s of [-1, 1]) {
      const ox = ex + s * 62, y0 = ey - 52 + cejas[0];
      const incl = cejas[1] === 2 ? (s > 0 ? -14 : 6) : cejas[1] * s * 12;
      x.beginPath(); x.moveTo(ox - 28, y0 - incl); x.lineTo(ox + 28, y0 + incl); x.stroke();
    }
    // boca (boca = apertura 0..1 por la voz)
    x.lineWidth = 13; const my = 340;
    if (boca > 0.08) {
      const w = 34 + boca * 16, h = 10 + boca * 46;
      x.beginPath(); x.ellipse(256, my + h * 0.3, w, h, 0, 0, 7); x.fillStyle = '#2a0c10'; x.fill(); x.stroke();
      x.save(); x.clip(); x.fillStyle = '#d8485a'; x.beginPath(); x.ellipse(256, my + h * 1.05, w * 0.7, h * 0.55, 0, 0, 7); x.fill(); x.restore();
    } else if (expr === 'feliz') { x.beginPath(); x.arc(256, my - 20, 52, 0.15 * Math.PI, 0.85 * Math.PI); x.stroke(); }
    else if (expr === 'enfado' || expr === 'triste' || expr === 'asco') { x.beginPath(); x.arc(256, my + 40, 42, 1.2 * Math.PI, 1.8 * Math.PI); x.stroke(); }
    else if (expr === 'sorpresa' || expr === 'miedo') { x.beginPath(); x.ellipse(256, my, 18, 26, 0, 0, 7); x.stroke(); }
    else { x.beginPath(); x.moveTo(214, my); x.quadraticCurveTo(256, my + 18, 298, my); x.stroke(); }
    if (expr === 'asco') { x.fillStyle = '#5ab54a'; x.beginPath(); x.ellipse(256, my + 52, 16, 22, 0, 0, 7); x.fill(); }
    this.tex.needsUpdate = true;
  }
}

export class Jager {
  constructor() {
    const R = this.root = new THREE.Group();
    this.cadera = new THREE.Group(); this.cadera.position.y = 1.0; R.add(this.cadera);
    // torso (camiseta) — prisma redondeado con textura del personaje original (cuello en V, escudo, 69)
    this.tronco = new THREE.Group(); this.cadera.add(this.tronco);
    // torso: cilindro (UV limpias para el texto de la camiseta) + tapas redondeadas
    const tg = new THREE.CylinderGeometry(0.2, 0.2, 0.46, 28, 1, true); tg.translate(0, 0.36, 0); tg.computeBoundingSphere();
    const tF = texCamiseta(true);
    const camiseta = new THREE.Mesh(tg, new THREE.MeshStandardMaterial({ color: 0xffffff, map: tF, roughness: 0.8, side: THREE.DoubleSide }));
    camiseta.scale.set(1.15, 1, 0.75); camiseta.castShadow = true; this.tronco.add(camiseta); hull(camiseta, 0.02);
    const negroCam = new THREE.MeshStandardMaterial({ color: 0x141418, roughness: 0.8 });
    for (const [y, a0] of [[0.59, 0], [0.13, Math.PI / 2]]) { const tapa = new THREE.Mesh(new THREE.SphereGeometry(0.2, 28, 10, 0, Math.PI * 2, a0, Math.PI / 2), negroCam); tapa.position.y = y; tapa.scale.set(1.15, 0.55, 0.75); tapa.castShadow = true; this.tronco.add(tapa); }
    tF.wrapS = THREE.RepeatWrapping; tF.offset.set(0.5, 0);
    // pantalón corto
    const sg = new THREE.CylinderGeometry(0.2, 0.25, 0.22, 20); sg.computeBoundingSphere();
    const shorts = new THREE.Mesh(sg, new THREE.MeshStandardMaterial({ color: 0xffffff, map: texPantalon(), roughness: 0.85 }));
    shorts.scale.set(1.12, 1, 0.78); shorts.position.y = -0.02; shorts.castShadow = true; this.cadera.add(shorts); hull(shorts, 0.02);
    // cuello y cabeza
    this.cuello = new THREE.Group(); this.cuello.position.y = 0.78; this.tronco.add(this.cuello);
    const cu = capsula(0.045, 0.06, NEGRO); cu.position.y = 0.1; cu.rotation.x = Math.PI; this.cuello.add(cu);
    this.cabeza = new THREE.Group(); this.cabeza.position.y = 0.36; this.cuello.add(this.cabeza);
    const hg = new THREE.SphereGeometry(0.3, 40, 30); hg.computeBoundingSphere();
    const cab = new THREE.Mesh(hg, new THREE.MeshStandardMaterial({ color: 0xf6f3ee, roughness: 0.5 }));
    cab.scale.set(1, 1.05, 0.95); cab.castShadow = true; this.cabeza.add(cab); hull(cab, 0.03);
    this.cara = new Cara();
    const fg = new THREE.SphereGeometry(0.302, 40, 30, Math.PI * 0.5 - 1.0, 2.0, 0.55, 1.6);
    const face = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({ map: this.cara.tex, transparent: true, depthWrite: false }));
    face.scale.copy(cab.scale); this.cabeza.add(face);   // phi centrado en PI/2 ya mira a +z
    // pelo: mechones (conos) castaños con mechas rubias
    const pelo = new THREE.Group(); this.cabeza.add(pelo);
    const marron = new THREE.MeshStandardMaterial({ color: 0x5a3519, roughness: 0.7 });
    const rubio = new THREE.MeshStandardMaterial({ color: 0xe0b55a, roughness: 0.6 });
    const casquete = new THREE.Mesh(new THREE.SphereGeometry(0.315, 32, 16, 0, Math.PI * 2, 0, 1.05), marron);
    casquete.scale.set(1.02, 1.06, 0.98); casquete.rotation.x = -0.32; casquete.castShadow = true; pelo.add(casquete);
    let s = 3;
    const rnd = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    for (let i = 0; i < 26; i++) {
      const a = rnd() * Math.PI * 2, b = 0.15 + rnd() * 0.75;
      const cone = new THREE.Mesh(new THREE.ConeGeometry(0.06 + rnd() * 0.03, 0.2 + rnd() * 0.12, 8), i % 3 === 0 ? rubio : marron);
      const dir = new THREE.Vector3(Math.sin(b) * Math.cos(a), Math.cos(b), Math.sin(b) * Math.sin(a) - 0.25).normalize();
      if (dir.z > 0.55 && dir.y < 0.75) continue;                      // la frente queda despejada
      cone.position.copy(dir.clone().multiplyScalar(0.29)); cone.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.add(new THREE.Vector3(0, 0.6, -0.4)).normalize());
      cone.castShadow = true; pelo.add(cone);
    }
    // brazos y piernas
    const brazo = (lado) => {
      const hombro = new THREE.Group(); hombro.position.set(lado * 0.25, 0.62, 0); this.tronco.add(hombro);
      const manga = new THREE.Mesh(new THREE.SphereGeometry(0.085, 16, 12), new THREE.MeshStandardMaterial({ color: 0x141418, roughness: 0.8 })); hombro.add(manga);
      const puno = new THREE.Mesh(new THREE.TorusGeometry(0.066, 0.011, 8, 24), new THREE.MeshStandardMaterial({ color: 0xf2f2f2, roughness: 0.6 }));
      puno.rotation.x = Math.PI / 2; puno.position.y = -0.055; hombro.add(puno);
      const sup = capsula(0.042, 0.3, NEGRO); hombro.add(sup);
      const codo = new THREE.Group(); codo.position.y = -0.36; hombro.add(codo);
      const inf = capsula(0.04, 0.28, NEGRO); codo.add(inf);
      const mano = new THREE.Mesh(new THREE.SphereGeometry(0.06, 16, 12), new THREE.MeshStandardMaterial({ color: NEGRO, roughness: 0.5 }));
      mano.position.y = -0.36; codo.add(mano);
      return { hombro, codo, mano };
    };
    const pierna = (lado) => {
      const cad = new THREE.Group(); cad.position.set(lado * 0.11, -0.1, 0); this.cadera.add(cad);
      const sup = capsula(0.046, 0.36, NEGRO); cad.add(sup);
      const rod = new THREE.Group(); rod.position.y = -0.43; cad.add(rod);
      const inf = capsula(0.044, 0.34, NEGRO); rod.add(inf);
      const pie = new THREE.Group(); pie.position.y = -0.42; rod.add(pie);
      // zapatilla: suela blanca, puntera negra, detalle rojo
      const suela = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.05, 0.3), new THREE.MeshStandardMaterial({ color: 0xf4f4f4, roughness: 0.5 }));
      suela.position.set(0, -0.06, 0.06); suela.castShadow = true; pie.add(suela);
      const empeine = new THREE.Mesh(new THREE.SphereGeometry(0.09, 16, 12), new THREE.MeshStandardMaterial({ color: 0xf4f4f4, roughness: 0.45 }));
      empeine.scale.set(0.85, 0.7, 1.5); empeine.position.set(0, -0.005, 0.05); empeine.castShadow = true; pie.add(empeine);
      const puntera = new THREE.Mesh(new THREE.SphereGeometry(0.075, 14, 10), new THREE.MeshStandardMaterial({ color: 0xd8202a, roughness: 0.4 }));
      puntera.scale.set(0.95, 0.65, 1); puntera.position.set(0, -0.02, 0.15); pie.add(puntera);
      const tobillo = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.08, 0.07, 16), new THREE.MeshStandardMaterial({ color: 0xf4f4f4, roughness: 0.5 }));
      tobillo.position.y = 0.02; pie.add(tobillo);
      const talon = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 10), new THREE.MeshStandardMaterial({ color: 0xd8202a, roughness: 0.45 }));
      talon.scale.set(1.1, 0.8, 0.7); talon.position.set(0, -0.01, -0.07); pie.add(talon);
      // calcetín blanco alto con franja gris arriba
      const calcetin = new THREE.Mesh(new THREE.CylinderGeometry(0.052, 0.056, 0.28, 16), new THREE.MeshStandardMaterial({ color: 0xf6f6f6, roughness: 0.75 }));
      calcetin.position.y = 0.17; calcetin.castShadow = true; pie.add(calcetin); hull(calcetin, 0.012);
      const franja = new THREE.Mesh(new THREE.CylinderGeometry(0.0545, 0.0545, 0.025, 16), new THREE.MeshStandardMaterial({ color: 0x9a9aa2, roughness: 0.75 }));
      franja.position.y = 0.285; pie.add(franja);
      return { cad, rod, pie };
    };
    this.bI = brazo(1); this.bD = brazo(-1); this.pI = pierna(1); this.pD = pierna(-1);
    this.extra = new THREE.Group(); this.root.add(this.extra);
  }

  // pose: objeto con ángulos en radianes; t = tiempo; voz = apertura de boca 0..1
  aplica(p, t, voz = 0) {
    if (this.vivo) p = this.vida(p, t);
    const r = (o, x = 0, y = 0, z = 0) => o.rotation.set(x, y, z);
    const resp = Math.sin(t * 2.1) * 0.015;
    this.cadera.position.y = 1.0 + (p.alturaCadera || 0) + resp * 0.5;
    r(this.tronco, (p.inclina || 0) + resp, p.giraTronco || 0, p.ladeo || 0);
    r(this.cabeza, (p.cabezaX || 0) + voz * 0.05 * Math.sin(t * 9), (p.cabezaY || 0), (p.cabezaZ || 0));
    const [aI, cI] = p.brazoI || [0.15, 0.2], [aD, cD] = p.brazoD || [0.15, 0.2];
    const [fI, fD] = [p.frenteI || 0, p.frenteD || 0];
    r(this.bI.hombro, -fI, 0, aI); r(this.bI.codo, -cI, 0, 0);
    r(this.bD.hombro, -fD, 0, -aD); r(this.bD.codo, -cD, 0, 0);
    const [plI, rdI] = p.piernaI || [0, 0], [plD, rdD] = p.piernaD || [0, 0];
    r(this.pI.cad, -plI, 0, p.abreI || 0.04); r(this.pI.rod, rdI, 0, 0);
    r(this.pD.cad, -plD, 0, -(p.abreD || 0.04)); r(this.pD.rod, rdD, 0, 0);
    r(this.pI.pie, -rdI * 0.3 + plI * 0.2, 0, 0); r(this.pD.pie, -rdD * 0.3 + plD * 0.2, 0, 0);
    const parp = (p.expr === 'dormido' || p.expr === 'agotado' && ((t * 0.5) % 2.2) < 0.9) ? 1 : (((t * 0.9 + 0.37) % 3.4) < 0.12 ? 1 : 0);
    this.cara.dibuja(p.expr || 'normal', voz, parp, p.mirar || 0);
    if (this.vivo) this.estira(p, t);
  }

  // ---- capa de «vida» (opcional: this.vivo = true; this.semilla = n)
  // movimiento secundario sin estado (cada fotograma depende solo de t): la cabeza, los hombros y el peso nunca se quedan quietos,
  // y en p.golpes = [t1, t2…] hay anticipación (se agacha) → estirón → rebote amortiguado (squash & stretch).
  vida(p, t) {
    const s = this.semilla || 0, q = { ...p }, w = (f, a, ph = 0) => Math.sin(t * f + s * 1.7 + ph) * a, amp = p.calma ?? 1;
    q.cabezaZ = (p.cabezaZ || 0) + amp * (w(1.1, 0.05) + w(2.3, 0.02, 1));
    q.cabezaX = (p.cabezaX || 0) + amp * (w(0.83, 0.035, 2) + w(1.9, 0.015));
    q.cabezaY = (p.cabezaY || 0) + amp * w(0.47, 0.07, 3);
    q.inclina = (p.inclina || 0) + amp * w(0.9, 0.02, 4);
    q.ladeo = (p.ladeo || 0) + amp * w(0.55, 0.035, 5);
    q.giraTronco = (p.giraTronco || 0) + amp * w(0.4, 0.05, 6);
    const bI = p.brazoI || [0.15, 0.2], bD = p.brazoD || [0.15, 0.2];
    q.brazoI = [bI[0] + amp * w(1.3, 0.05, 7), bI[1] + amp * w(1.7, 0.09, 8)];
    q.brazoD = [bD[0] + amp * w(1.2, 0.05, 9), bD[1] + amp * w(1.6, 0.09, 10)];
    q.frenteI = (p.frenteI || 0) + amp * w(0.95, 0.06, 11); q.frenteD = (p.frenteD || 0) + amp * w(1.05, 0.06, 12);
    // gesticular (manos que acompañan el remate aunque no haya voz)
    if (p.gesto) { const g = p.gesto; q.frenteD += g * (0.35 + 0.35 * Math.sin(t * 7.5)); q.brazoD = [q.brazoD[0] + g * 0.25, q.brazoD[1] + g * (0.5 + 0.4 * Math.sin(t * 7.5 + 1))];
      q.cabezaX += g * 0.05 * Math.sin(t * 7.5 + 0.5); }
    const sq = this.squash(p.golpes, t); q._sq = sq;
    if (sq > 0 && !p.sinRodillas) { const [plI, rdI] = q.piernaI || [0, 0], [plD, rdD] = q.piernaD || [0, 0];
      q.piernaI = [plI + sq * 1.4, rdI + sq * 2.8]; q.piernaD = [plD + sq * 1.4, rdD + sq * 2.8]; q.alturaCadera = (q.alturaCadera || 0) - sq * 0.55; q.inclina += sq * 0.6; }
    if (sq < 0) { q.cabezaX -= sq * 0.6; q.brazoI = [q.brazoI[0] - sq * 3, q.brazoI[1]]; q.brazoD = [q.brazoD[0] - sq * 3, q.brazoD[1]]; }
    return q;
  }
  squash(golpes, t) {
    let v = 0; for (const g of golpes || []) { const d = t - g;
      if (d > -0.22 && d < 0) v += 0.11 * Math.sin((d + 0.22) / 0.22 * Math.PI / 2);          // anticipación: se encoge
      else if (d >= 0 && d < 0.9) v += -0.14 * Math.exp(-d * 6) * Math.cos(d * 19); }        // estirón y rebote
    return v;
  }
  estira(p, t) {
    const sq = p._sq || 0; this.tronco.scale.set(1 + sq * 0.6, 1 - sq, 1 + sq * 0.6);
    this.cabeza.scale.set(1 + sq * 0.4, 1 - sq * 0.7, 1 + sq * 0.4);
  }
}

// Biblioteca de poses (se mezclan con mezclaPose)
export const POSES = {
  normal: { brazoI: [0.18, 0.25], brazoD: [0.18, 0.25] },
  explica: { brazoI: [0.2, 0.3], brazoD: [0.5, 1.3], frenteD: 0.9, expr: 'normal' },
  senala: { brazoD: [1.45, 0.05], frenteD: 0.15, brazoI: [0.15, 0.3], giraTronco: -0.2, cabezaY: -0.35 },
  brazosArriba: { brazoI: [2.6, 0.3], brazoD: [2.6, 0.3], expr: 'feliz' },
  manosCabeza: { brazoI: [2.3, 2.3], brazoD: [2.3, 2.3], frenteI: 0.4, frenteD: 0.4, expr: 'sorpresa' },
  miedo: { brazoI: [0.6, 2.0], brazoD: [0.6, 2.0], frenteI: 1.0, frenteD: 1.0, inclina: 0.12, expr: 'miedo', alturaCadera: -0.06, piernaI: [0.15, 0.3], piernaD: [0.15, 0.3] },
  asco: { brazoI: [0.4, 1.9], frenteI: 1.3, brazoD: [0.2, 0.2], cabezaY: 0.4, cabezaX: 0.15, inclina: -0.1, expr: 'asco' },
  piensa: { brazoD: [0.3, 2.4], frenteD: 1.2, brazoI: [0.3, 1.6], frenteI: 0.8, cabezaZ: 0.15, expr: 'duda', mirar: 0.6 },
  cansado: { inclina: 0.35, cabezaX: 0.35, brazoI: [0.05, 0.1], brazoD: [0.05, 0.1], expr: 'triste', alturaCadera: -0.03 },
  enfado: { brazoI: [0.7, 2.0], brazoD: [0.7, 2.0], frenteI: -0.2, frenteD: -0.2, expr: 'enfado' },
  saluda: { brazoD: [2.4, 0.6], brazoI: [0.18, 0.25], expr: 'feliz' },
  dormido: { brazoI: [0.1, 0.1], brazoD: [0.1, 0.1], expr: 'dormido' },
  sentado: { piernaI: [1.45, 1.45], piernaD: [1.45, 1.45], alturaCadera: -0.42, brazoI: [0.2, 0.9], brazoD: [0.2, 0.9], frenteI: 0.6, frenteD: 0.6 },
  conduce: { piernaI: [1.45, 1.45], piernaD: [1.45, 1.45], alturaCadera: -0.42, brazoI: [0.12, 0.5], brazoD: [0.12, 0.5], frenteI: 1.25, frenteD: 1.25, expr: 'normal' },
  agotado: { inclina: 0.3, cabezaX: 0.3, cabezaZ: 0.2, brazoI: [0.05, 0.1], brazoD: [0.05, 0.1], expr: 'agotado', alturaCadera: -0.04 },
  feliz: { brazoI: [0.35, 0.5], brazoD: [0.35, 0.5], expr: 'feliz', cabezaZ: 0.08 },
};
export function mezclaPose(a, b, k) {
  const o = {}; const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
  for (const key of keys) {
    const va = a[key], vb = b[key];
    if (typeof (va ?? vb) === 'string') { o[key] = k < 0.5 ? (va ?? vb) : (vb ?? va); continue; }
    if (Array.isArray(va ?? vb)) { const A = va || [0.15, 0.2], B = vb || [0.15, 0.2]; o[key] = A.map((x, i) => x + (B[i] - x) * k); continue; }
    o[key] = (va || 0) + ((vb || 0) - (va || 0)) * k;
  }
  return o;
}
// ciclo de andar
export function andar(t, vel = 1) {
  const f = t * 5.2 * vel, s = Math.sin(f);
  return { piernaI: [s * 0.55, Math.max(0, -Math.cos(f)) * 0.8], piernaD: [-s * 0.55, Math.max(0, Math.cos(f)) * 0.8],
    brazoI: [0.12, 0.35], brazoD: [0.12, 0.35], frenteI: -s * 0.5, frenteD: s * 0.5, alturaCadera: Math.abs(Math.cos(f)) * 0.03 - 0.02, inclina: 0.06 };
}
