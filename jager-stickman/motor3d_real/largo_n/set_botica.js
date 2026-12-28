// PILOTO N · D1 · Botica de 1900 (gancho y n.º 1). Mostrador de madera con tapa de mármol, estanterías con tarros,
// luz de gas, boticario con bigote y manguitos, y el FRASCO HÉROE: la cara delantera dice «HEROÍNA · para la tos»
// (igual que la miniatura) y la trasera «Bayer» solo como texto, sin cruz ni logo (payoff del n.º 1).
import { THREE, S, V3, hash, pbr, pon, caja, cil, mat, lienzo, nuevo, recolor, bigote, set } from '../largo_m/comun.js';
export const BOT_HDRIS = ['fireplace'];
export const BOT_MODELOS = ['wooden_bookshelf_worn', 'vintage_oil_lamp', 'brass_pot_01', 'ceramic_pot', 'mantel_clock_01'];
export const BOT_X = 40;   // sitio del set en el mundo

// etiqueta de papel envejecido (canvas) · cara = 'frente' | 'trasera'
function etiqueta(cara) {
  const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d');
  const g = x.createRadialGradient(512, 512, 80, 512, 512, 720); g.addColorStop(0, '#efe2bf'); g.addColorStop(0.7, '#d9c393'); g.addColorStop(1, '#9c7a45');
  x.fillStyle = g; x.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 26; i++) { const px = hash(i) * 1024, py = hash(i + 50) * 1024, r = 20 + hash(i + 9) * 120; const gg = x.createRadialGradient(px, py, 0, px, py, r);
    gg.addColorStop(0, `rgba(120,80,30,${0.08 + hash(i + 3) * 0.18})`); gg.addColorStop(1, 'rgba(120,80,30,0)'); x.fillStyle = gg; x.fillRect(px - r, py - r, 2 * r, 2 * r); }
  x.strokeStyle = '#3b2612'; x.lineWidth = 7; x.strokeRect(70, 130, 884, 764); x.lineWidth = 2; x.strokeRect(92, 152, 840, 720);
  x.fillStyle = '#1d1209'; x.textAlign = 'center';
  if (cara === 'frente') {
    x.font = 'italic 46px "DejaVu Serif"'; x.fillText('Farmacia · 1900', 512, 250);
    x.font = 'bold 205px "Caladea"'; x.fillText('HEROÍNA', 512, 520, 860);
    x.lineWidth = 4; x.beginPath(); x.moveTo(250, 570); x.bezierCurveTo(400, 600, 650, 550, 780, 585); x.stroke();
    x.font = 'italic 50px "DejaVu Serif"'; x.fillText('para la tos', 512, 690); x.font = '34px "DejaVu Serif"'; x.fillText('—  uso interno  —', 512, 800);
  } else {
    x.font = 'italic 44px "DejaVu Serif"'; x.fillText('Elaborado por', 512, 300);
    x.font = 'bold 230px "Caladea"'; x.fillText('Bayer', 512, 540, 820);
    x.font = 'italic 44px "DejaVu Serif"'; x.fillText('Elberfeld · 1898', 512, 680);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
// frasco de botica (torno) con dos medias etiquetas
export function frascoHeroe() {
  const prof = [[0, 0], [0.085, 0], [0.093, 0.006], [0.095, 0.02], [0.095, 0.2], [0.093, 0.215], [0.08, 0.245], [0.055, 0.265], [0.034, 0.275],
    [0.031, 0.29], [0.031, 0.31], [0.04, 0.315], [0.041, 0.33], [0.034, 0.335]].map(([a, b]) => new THREE.Vector2(a, b));
  const vid = new THREE.MeshPhysicalMaterial({ color: 0xb2641c, roughness: 0.1, transmission: 0.8, thickness: 0.6, ior: 1.52, attenuationColor: new THREE.Color(0x6a2c05),
    attenuationDistance: 0.12, clearcoat: 1, clearcoatRoughness: 0.12, envMapIntensity: 1.4, side: THREE.DoubleSide });
  const F = new THREE.Group(); const m = new THREE.Mesh(new THREE.LatheGeometry(prof, 64), vid); m.castShadow = true; F.add(m);
  const corcho = new THREE.Mesh(new THREE.CylinderGeometry(0.036, 0.03, 0.06, 32), mat(0x8a6136, 0.95)); corcho.position.y = 0.35; F.add(corcho); F.userData.corcho = corcho;
  for (const [cara, rot] of [['frente', 0], ['trasera', Math.PI]]) {
    const e = new THREE.Mesh(new THREE.CylinderGeometry(0.0965, 0.0965, 0.15, 64, 1, true, -0.95 + rot, 1.9), new THREE.MeshStandardMaterial({ map: etiqueta(cara), roughness: 0.92, side: cara === 'trasera' ? THREE.FrontSide : THREE.DoubleSide }));
    // el centro de la etiqueta mira a +Z cuando rot = 0
    e.position.y = 0.11; F.add(e);
  }
  return F;
}

export function montaBotica() {
  const g = new THREE.Group(); g.position.x = BOT_X;
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 8), pbr('old_wood_floor', [4, 3])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const pared = pbr('plastered_stone_wall', [3, 1.2], { color: 0xb8a58a });
  caja(g, 10, 4, 0.2, pared, 0, 2, -2.6); caja(g, 0.2, 4, 8, pared, -4, 2, 1); caja(g, 0.2, 4, 8, pared, 4, 2, 1);
  // estanterías de fondo llenas de tarros de colores
  for (const [x, ry] of [[-2.2, 0], [0, 0], [2.2, 0]]) pon(g, 'wooden_bookshelf_worn', x, 0, -2.25, 1.6, ry);
  const coloresT = [0x2d6b3c, 0xb2641c, 0xe8e0c8, 0x2a3f7a, 0x6a1d1d];
  for (let i = 0; i < 54; i++) { const h = 0.16 + hash(i) * 0.14, r = 0.05 + hash(i + 7) * 0.035;
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 20), new THREE.MeshPhysicalMaterial({ color: coloresT[i % 5], roughness: 0.12, transmission: 0.55, thickness: 0.3 }));
    m.position.set(-3.0 + (i % 18) * 0.34, 0.62 + Math.floor(i / 18) * 0.52 + h / 2, -2.2); g.add(m);
    const tapa = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.8, r * 0.8, 0.03, 16), mat(0x1a1410, 0.6)); tapa.position.set(m.position.x, m.position.y + h / 2 + 0.015, -2.2); g.add(tapa); }
  // mostrador: cuerpo de madera y tapa de mármol
  const madera = pbr('worn_planks', [3, 1], { color: 0x6b4a2e });
  caja(g, 4.2, 1.0, 0.8, madera, 0, 0.5, 0); const marmol = pbr('marble_01', [2, 0.5], { color: 0x9a948a }); caja(g, 4.4, 0.06, 0.95, marmol, 0, 1.03, 0);
  pon(g, 'brass_pot_01', -1.5, 1.06, -0.1, 1.2); pon(g, 'mantel_clock_01', 1.6, 1.06, -0.15, 1.4, -0.3); pon(g, 'ceramic_pot', -3.3, 0, -1.6, 1.4);
  const lamp = pon(g, 'vintage_oil_lamp', 1.1, 1.06, -0.2, 1.1, 0.6);
  // luz de gas: cálida, dura, lateral
  const gas = new THREE.SpotLight(0xffc98a, 32, 12, 0.6, 0.35, 1.4); gas.position.set(-2.6, 3.2, 1.8); gas.target.position.set(0, 1.0, 0); gas.castShadow = true; gas.shadow.mapSize.set(2048, 2048); gas.shadow.bias = -0.0004;
  g.add(gas, gas.target);
  const llama = new THREE.PointLight(0xffa860, 4, 4, 1.6); llama.position.set(1.1, 1.5, -0.2); g.add(llama);
  const rim = new THREE.DirectionalLight(0x9ab8ff, 1.2); rim.position.set(2, 2, -2); g.add(rim);
  g.add(new THREE.AmbientLight(0xffe2c0, 0.12));
  // polvo en el aire
  const pp = []; for (let i = 0; i < 600; i++) pp.push(-3 + hash(i) * 6, hash(i + 1) * 3, -1.5 + hash(i + 2) * 3.5);
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.Float32BufferAttribute(pp, 3));
  g.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xffe2b0, size: 0.008, transparent: true, opacity: 0.5, depthWrite: false })));
  // frasco héroe sobre el mármol
  const F = frascoHeroe(); F.position.set(0.15, 1.06, 0.15); F.scale.setScalar(1.3); g.add(F);
  // boticario: bata gris, chaleco, bigote; manguitos = medias blancas en el antebrazo (recolor)
  const BOT = nuevo({ chaqueta: 0x3a3430, calzon: 0x2a2622, medias: 0xe8e2d4, pelo: 0x2a1a10 }, 0.8, 7); bigote(BOT);
  set('botica', g, { env: 'fireplace', envI: 0.35, fondo: 0x0c0805, exp: 1.05, bloom: 0.28 });
  return { g, F, BOT, llama, gas };
}
