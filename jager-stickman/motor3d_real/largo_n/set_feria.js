// PILOTO N · D2 · Feria del Oeste (n.º 10, aceite de serpiente). RECREACIÓN.
// Carromato de madera con toldo y cartel pintado («LINIMENTO DE SERPIENTE»), tarima, farolillos, barriles y cajas,
// cielo de atardecer; vendedor con sombrero vaquero y una serpiente de atrezo (que no suelta nada al exprimirla).
import { THREE, V3, hash, pbr, pon, caja, cil, mat, lienzo, nuevo, bigote, set } from '../largo_m/comun.js';
export const FER_HDRIS = ['kloofendal_48d_partly_cloudy_puresky'];
export const FER_MODELOS = ['barrel_03', 'wooden_crate_01', 'wooden_lantern_01', 'wine_barrel_01', 'wooden_bucket_01'];
export const FER_X = 80;

function cartel(w, h, lineas) {
  const L = lienzo(w, h, 1024); const x = L.x, c = L.c;
  x.fillStyle = '#7a1f14'; x.fillRect(0, 0, c.width, c.height);
  x.strokeStyle = '#e8c36a'; x.lineWidth = 14; x.strokeRect(14, 14, c.width - 28, c.height - 28);
  x.fillStyle = '#f4e2b0'; x.textAlign = 'center';
  lineas.forEach(([txt, tam, y]) => { x.font = `bold ${tam}px "Caladea"`; x.fillText(txt, c.width / 2, c.height * y, c.width - 60); });
  for (let i = 0; i < 400; i++) { x.fillStyle = `rgba(40,20,10,${hash(i) * 0.15})`; x.fillRect(hash(i + 1) * c.width, hash(i + 2) * c.height, 3, 3); }
  L.t.needsUpdate = true; return L.m;
}

export function montaFeria() {
  const g = new THREE.Group(); g.position.x = FER_X;
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(30, 20), pbr('forest_ground_04', [8, 6], { color: 0xc9a77a })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const tablas = pbr('worn_planks', [2, 1], { color: 0x9c7a52 });
  // tarima
  caja(g, 4.2, 0.45, 2.2, tablas, 0, 0.225, -0.6);
  // carromato: caja, ruedas, toldo
  caja(g, 3.2, 1.6, 1.6, tablas, 0.3, 1.25, -2.2);
  const rueda = mat(0x3a2a1a, 0.8);
  for (const [x, z] of [[-1.0, -1.35], [1.6, -1.35]]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.06, 8, 24), rueda); r.position.set(x, 0.45, z); g.add(r);
    for (let k = 0; k < 6; k++) { const ry = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.8, 0.04), rueda); ry.position.set(x, 0.45, z); ry.rotation.z = k * Math.PI / 6; g.add(ry); } }
  const toldo = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 3.3, 24, 1, true, -Math.PI / 2, Math.PI), mat(0xe8dcc0, 0.9, 0, { side: THREE.DoubleSide }));
  toldo.rotation.z = Math.PI / 2; toldo.position.set(0.3, 2.05, -2.2); toldo.castShadow = true; g.add(toldo);
  const cart = cartel(3.0, 0.9, [['Dr. STANLEY', 120, 0.32], ['LINIMENTO DE SERPIENTE', 96, 0.62], ['¡CURA TODO!', 70, 0.86]]);
  cart.position.set(0.3, 2.55, -1.2); cart.rotation.x = -0.08; g.add(cart);
  // atrezo
  pon(g, 'barrel_03', -1.9, 0, -0.9, 1); pon(g, 'wine_barrel_01', 2.1, 0, -1.0, 0.9, 0.4); pon(g, 'wooden_crate_01', -1.6, 0.45, -1.2, 0.8, 0.3); pon(g, 'wooden_bucket_01', 1.6, 0.45, -0.2, 1);
  // mesa con frascos de linimento
  caja(g, 1.4, 0.06, 0.6, tablas, 0.2, 1.25, -0.6); for (const x of [-0.25, -0.05]) { caja(g, 0.06, 0.8, 0.06, tablas, x - 0.2, 0.85, -0.6); caja(g, 0.06, 0.8, 0.06, tablas, x + 0.75, 0.85, -0.6); }
  const vid = new THREE.MeshPhysicalMaterial({ color: 0x3f7a4a, roughness: 0.1, transmission: 0.6, thickness: 0.3 });
  const FR = []; for (let i = 0; i < 7; i++) { const f = cil(g, 0.05, 0.05, 0.2, vid, -0.3 + i * 0.16, 1.38, -0.6 + (i % 2) * 0.12, 16); FR.push(f); }
  // farolillos colgando en guirnalda
  const LUCES = []; for (let i = 0; i < 9; i++) { const x = -3 + i * 0.75, y = 2.9 - Math.sin(i / 8 * Math.PI) * 0.35;
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 8), new THREE.MeshBasicMaterial({ color: [0xffb04a, 0xff6a3a, 0xffe08a][i % 3] })); b.position.set(x, y, 0.2); g.add(b);
    if (i % 3 === 1) { const l = new THREE.PointLight(0xffb36a, 3, 5, 1.6); l.position.set(x, y - 0.1, 0.3); g.add(l); LUCES.push(l); } }
  // postes y cuerda
  for (const x of [-3.2, 3.2]) cil(g, 0.05, 0.06, 3.2, mat(0x5a3a22, 0.9), x, 1.6, 0.2, 8);
  // sol de atardecer
  const sol = new THREE.DirectionalLight(0xffb070, 3.2); sol.position.set(-6, 3.5, 4); sol.target.position.set(0, 1, -1); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6 }); g.add(sol, sol.target);
  g.add(new THREE.HemisphereLight(0xffd6a8, 0x4a3020, 0.5));
  // serpiente de atrezo (tubo ondulado) para el gag
  const pts = []; for (let i = 0; i < 20; i++) pts.push(V3(i * 0.05, Math.sin(i * 0.8) * 0.04, Math.cos(i * 0.6) * 0.03));
  const SERP = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.025, 8), mat(0x8a7a3a, 0.6)); SERP.castShadow = true; g.add(SERP);
  const cab = new THREE.Mesh(new THREE.SphereGeometry(0.04, 12, 8), mat(0x6a5a2a, 0.6)); cab.scale.set(1.3, 0.8, 1); cab.position.copy(pts[19]); SERP.add(cab);
  // vendedor: chaleco, sombrero vaquero, bigote
  const VEN = nuevo({ chaqueta: 0x6a3a1a, calzon: 0x2a2a3a, medias: 0x3a2a1a, pelo: 0x2a1a10 }, 0.8, 11); bigote(VEN);
  const som = new THREE.Group(); const sm = mat(0x5a3a1e, 0.85);
  const ala = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.03, 32), sm); const copa = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.28, 0.28, 24), sm); copa.position.y = 0.15;
  som.add(ala, copa); som.position.y = 0.3; som.rotation.z = 0.08; VEN.cabeza.add(som);
  set('feria', g, { env: 'kloofendal_48d_partly_cloudy_puresky', envI: 0.5, bg: 'kloofendal_48d_partly_cloudy_puresky', exp: 0.95, bloom: 0.3 });
  return { g, VEN, SERP, FR, LUCES };
}
