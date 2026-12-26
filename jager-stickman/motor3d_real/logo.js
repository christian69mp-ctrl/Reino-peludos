// Logo animado del canal (D-ESTUDIO-049): el logo de Jager (saluda sobre rayos naranjas) en 3D real, ~1,4 s.
// Jager 3D entra de un salto y saluda, el rótulo «JAGER STICKMAN» en 3D cae con rebote, la cámara empuja y gira.
import * as THREE from 'three';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import { Jager, POSES, mezclaPose } from './jager.js';

const DUR = 1.4;
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setSize(1920, 1080); ren.setPixelRatio(1); ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping; ren.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(ren.domElement);
const esc = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(32, 16 / 9, 0.1, 200);

// fondo: disco de rayos naranjas (como el logo) que gira despacio
const rayos = new THREE.Group(); esc.add(rayos);
const N = 24;
for (let i = 0; i < N; i++) {
  const a0 = (i / N) * Math.PI * 2, a1 = ((i + 0.5) / N) * Math.PI * 2;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0, Math.cos(a0) * 60, Math.sin(a0) * 60, 0, Math.cos(a1) * 60, Math.sin(a1) * 60, 0], 3));
  rayos.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: 0xe0620e, toneMapped: false })));
}
const fondoC = document.createElement('canvas'); fondoC.width = fondoC.height = 512;
{ const c = fondoC.getContext('2d'); const gr = c.createRadialGradient(256, 256, 10, 256, 256, 256);
  gr.addColorStop(0, '#ffc94d'); gr.addColorStop(0.4, '#f38a1d'); gr.addColorStop(1, '#d35a0c'); c.fillStyle = gr; c.fillRect(0, 0, 512, 512); }
const fondo = new THREE.Mesh(new THREE.PlaneGeometry(140, 140), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(fondoC), toneMapped: false }));
fondo.position.z = -0.05; rayos.add(fondo);
rayos.children.slice(0, N).forEach(m => { m.material.transparent = true; m.material.opacity = 0.5; m.position.z = 0; });
rayos.position.set(0, 1.4, -6);
fondo.material.map.colorSpace = THREE.SRGBColorSpace;

// suelo invisible que recibe la sombra
const suelo = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.ShadowMaterial({ opacity: 0.28 }));
suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; esc.add(suelo);

esc.add(new THREE.HemisphereLight(0xfff1dd, 0xb86a2a, 1.6));
const sol = new THREE.DirectionalLight(0xffffff, 2.6); sol.position.set(3, 6, 5); sol.castShadow = true;
sol.shadow.mapSize.set(1024, 1024); Object.assign(sol.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4 }); esc.add(sol);
const brillo = new THREE.PointLight(0xffffff, 0, 6); esc.add(brillo);

const J = new Jager(); esc.add(J.root); J.root.position.set(-1.05, 0, 0);
J.root.traverse(o => { if (o.isMesh) o.castShadow = true; });

let rotulo = null, sub = null;
const ease = u => 1 - Math.pow(1 - Math.min(1, Math.max(0, u)), 3);
const back = u => { u = Math.min(1, Math.max(0, u)); const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };

new FontLoader().load('./node_modules/three/examples/fonts/helvetiker_bold.typeface.json', f => {
  const cara = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.35, metalness: 0.05 });
  const lado = new THREE.MeshStandardMaterial({ color: 0x141418, roughness: 0.6 });
  const mk = (txt, size, depth) => { const g = new TextGeometry(txt, { font: f, size, depth, curveSegments: 6, bevelEnabled: true, bevelThickness: depth * 0.25, bevelSize: size * 0.04, bevelSegments: 2 });
    g.computeBoundingBox(); const bb = g.boundingBox; g.translate(-(bb.max.x + bb.min.x) / 2, -(bb.max.y + bb.min.y) / 2, 0);
    const m = new THREE.Mesh(g, [cara, lado]); m.castShadow = true; return m; };
  rotulo = mk('JAGER', 0.52, 0.16); sub = mk('STICKMAN', 0.3, 0.1);
  const amarillo = new THREE.MeshStandardMaterial({ color: 0xffd23d, roughness: 0.35 });
  sub.material = [amarillo, lado];
  esc.add(rotulo); esc.add(sub);
  window.ready = true;
});

window.duracion = DUR;
window.renderAt = (t) => {
  // cámara: empuje y medio giro suave
  const k = ease(t / DUR);
  const ang = -0.32 + 0.4 * k;
  const dist = 7.4 - 2.1 * k;
  cam.position.set(Math.sin(ang) * dist + 0.35, 1.45 + 0.15 * Math.sin(t * 3), Math.cos(ang) * dist);
  cam.lookAt(0.3, 1.25, 0);
  rayos.rotation.z = -t * 0.6;
  rayos.lookAt(cam.position.x, rayos.position.y, cam.position.z + 6);
  rayos.rotation.z = -t * 0.6;

  // Jager: salta desde abajo (0–0.4 s), aterriza con rebote y saluda
  const ts = t / 0.42;
  let y;
  if (ts < 1) y = -2.2 + 2.2 * ts + 1.6 * Math.sin(Math.PI * ts) * 0.9;
  else { const u = (t - 0.42) / 0.25; y = u < 1 ? -0.12 * Math.sin(Math.PI * u) * (1 - u) : 0; }
  J.root.position.y = y;
  J.root.rotation.y = 0.35 - 0.2 * ease(t / 0.6);
  const tiempoSaludo = Math.max(0, t - 0.35);
  const sal = { ...POSES.saluda };
  sal.brazoD = [2.4 + 0.25 * Math.sin(tiempoSaludo * 16), 0.6 + 0.35 * Math.sin(tiempoSaludo * 16 + 1)];
  const enAire = ts < 1 ? POSES.brazosArriba : sal;
  const p = ts < 1 ? mezclaPose(POSES.brazosArriba, POSES.feliz, 0) : mezclaPose(POSES.brazosArriba, enAire, Math.min(1, (t - 0.42) / 0.12));
  if (ts < 1) { p.piernaI = [0.6, 1.1]; p.piernaD = [0.3, 0.7]; }
  J.aplica(p, t, 0);

  // rótulo: cae con rebote (0.3–0.75 s) a la derecha de Jager
  if (rotulo) {
    const u = (t - 0.3) / 0.38;
    const s = Math.max(0.0001, back(u));
    rotulo.scale.setScalar(s); rotulo.position.set(0.95, 1.55 + (1 - ease(u)) * 1.6, 0.2);
    rotulo.rotation.set(0, -0.12 + (1 - ease(u)) * 1.2, (1 - ease(u)) * 0.25);
    const v = (t - 0.48) / 0.34;
    sub.scale.setScalar(Math.max(0.0001, back(v))); sub.position.set(0.95, 0.98, 0.25);
    sub.rotation.set((1 - ease(v)) * -1.4, -0.12, 0);
    // destello que barre el rótulo
    const w = (t - 0.7) / 0.4;
    brillo.intensity = w > 0 && w < 1 ? 9 * Math.sin(Math.PI * w) : 0;
    brillo.position.set(-0.4 + 2.8 * Math.min(1, Math.max(0, w)), 1.5, 1.4);
  }
  ren.render(esc, cam);
};
