// PILOTO N · D3 · Tocador victoriano (n.º 9, obleas de arsénico). RECREACIÓN.
// Papel pintado de rayas, parqué en espiga, tocador con espejo ovalado, cajita «SAFE ARSENIC COMPLEXION WAFERS»,
// obleas, vela, reloj y marco. El «reflejo» es un segundo Jager espejado detrás de un cristal: se le puede
// quitar el color por pasos (palidece) sin tocar al Jager real. Humor, no gore.
import { THREE, V3, hash, pbr, pon, caja, cil, mat, lienzo, set } from '../largo_m/comun.js';
import { Jager } from '../jager.js';
export const TOC_HDRIS = ['fireplace'];
export const TOC_MODELOS = ['painted_wooden_table', 'wooden_candlestick', 'mantel_clock_01', 'fancy_picture_frame_01', 'painted_wooden_chair_01'];
export const TOC_X = 120;

function papelPintado() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512; const x = c.getContext('2d');
  x.fillStyle = '#6e2f3a'; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? '#5a2430' : '#7a3a44'; x.fillRect(i * 64, 0, 40, 512); x.fillStyle = '#c9a25a'; x.fillRect(i * 64 + 42, 0, 3, 512); }
  for (let i = 0; i < 40; i++) { x.fillStyle = 'rgba(220,180,110,0.35)'; const px = (i % 8) * 64 + 52, py = Math.floor(i / 8) * 110 + 30; x.beginPath(); x.arc(px, py, 6, 0, 7); x.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(5, 3); return t;
}
function cajita() {
  const L = lienzo(0.3, 0.2, 768); const x = L.x, c = L.c;
  x.fillStyle = '#e9dcc0'; x.fillRect(0, 0, c.width, c.height); x.strokeStyle = '#6a1f2a'; x.lineWidth = 10; x.strokeRect(12, 12, c.width - 24, c.height - 24);
  x.fillStyle = '#6a1f2a'; x.textAlign = 'center';
  x.font = 'italic 44px "Caladea"'; x.fillText("Dr. Campbell's", c.width / 2, c.height * 0.2);
  x.font = 'bold 120px "Caladea"'; x.fillText('SAFE', c.width / 2, c.height * 0.45);
  x.font = 'bold 50px "Caladea"'; x.fillText('ARSENIC COMPLEXION', c.width / 2, c.height * 0.64); x.fillText('WAFERS', c.width / 2, c.height * 0.8);
  x.font = 'italic 30px "Caladea"'; x.fillText('120 obleas · 1 $', c.width / 2, c.height * 0.93);
  L.t.needsUpdate = true; return L;
}

export function montaTocador() {
  const g = new THREE.Group(); g.position.x = TOC_X;
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 8), pbr('herringbone_parquet', [4, 3])); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);

  const zocalo = mat(0x3a2015, 0.6); caja(g, 10, 0.3, 0.05, zocalo, 0, 0.15, -1.37);
  // tocador
  pon(g, 'painted_wooden_table', 0, 0, -1.05, 1.0);
  const tapa = mat(0x4a2a18, 0.45); caja(g, 1.4, 0.04, 0.6, tapa, 0, 0.78, -1.1);
  // espejo ovalado con marco dorado: cristal semitransparente; el reflejo vive detrás (z < -1.42)
  const oro = mat(0xc9a24a, 0.3, 0.9);
  const marco = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.05, 14, 48), oro); marco.scale.set(0.82, 1.1, 1); marco.position.set(0, 1.5, -1.38); g.add(marco);
  const cristal = new THREE.Mesh(new THREE.CircleGeometry(0.5, 48), new THREE.MeshPhysicalMaterial({ color: 0xd8e4ea, roughness: 0.05, metalness: 0, transparent: true, opacity: 0.16 }));
  cristal.scale.copy(marco.scale); cristal.position.set(0, 1.5, -1.375); g.add(cristal);
  // máscara: tapa con pared todo lo que no sea el óvalo, para que el reflejo solo se vea dentro del espejo
  // la pared entera lleva el hueco del espejo (así el reflejo, que vive detrás, solo se ve dentro del óvalo)
  const forma = new THREE.Shape(); forma.moveTo(-5, -1.5); forma.lineTo(5, -1.5); forma.lineTo(5, 2.7); forma.lineTo(-5, 2.7);
  const hueco = new THREE.Path(); hueco.absellipse(0, 0, 0.41, 0.55, 0, Math.PI * 2, true); forma.holes.push(hueco);
  const pt = papelPintado(); pt.repeat.set(0.5, 0.5); const mascara = new THREE.Mesh(new THREE.ShapeGeometry(forma, 64), new THREE.MeshStandardMaterial({ map: pt, roughness: 0.85 })); mascara.position.set(0, 1.5, -1.4); mascara.receiveShadow = true; g.add(mascara);
  // «habitación reflejada» detrás del espejo: pared del fondo y luz cálida
  const fondoRef = new THREE.Mesh(new THREE.PlaneGeometry(3, 3), new THREE.MeshStandardMaterial({ map: papelPintado(), roughness: 0.85 })); fondoRef.position.set(0, 1.5, -3.2); fondoRef.rotation.y = 0; g.add(fondoRef);
  const luzRef = new THREE.PointLight(0xffc890, 2.2, 4, 1.5); luzRef.position.set(0.3, 1.8, -2.0); g.add(luzRef);
  // atrezo
  pon(g, 'wooden_candlestick', -0.5, 0.8, -1.15, 1.0); pon(g, 'mantel_clock_01', 0.52, 0.8, -1.2, 0.8, -0.3);
  pon(g, 'fancy_picture_frame_01', -1.6, 1.5, -1.36, 1.2); pon(g, 'painted_wooden_chair_01', -0.95, 0, -0.6, 1, 2.4);
  const llama = new THREE.Mesh(new THREE.SphereGeometry(0.018, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffd58a })); llama.scale.y = 2; llama.position.set(-0.5, 1.12, -1.15); g.add(llama);
  const vela = new THREE.PointLight(0xffb066, 4, 4, 1.6); vela.position.set(-0.5, 1.15, -1.05); vela.castShadow = true; g.add(vela);
  // cajita y obleas
  const L = cajita(); const CAJA = new THREE.Group();
  const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.06, 0.2), [mat(0xe9dcc0), mat(0xe9dcc0), new THREE.MeshStandardMaterial({ map: L.t, roughness: 0.8 }), mat(0xe9dcc0), mat(0xe9dcc0), mat(0xe9dcc0)]);
  cuerpo.castShadow = true; CAJA.add(cuerpo); CAJA.position.set(0.12, 0.83, -0.95); g.add(CAJA);
  const tapaCaja = new THREE.Mesh(new THREE.PlaneGeometry(0.3, 0.2), new THREE.MeshStandardMaterial({ map: L.t, roughness: 0.8 })); tapaCaja.rotation.x = -Math.PI / 2; tapaCaja.position.y = 0.031; CAJA.add(tapaCaja);
  const oblea = mat(0xf1ead8, 0.9); const OBLEAS = [];
  for (let i = 0; i < 6; i++) { const o = cil(g, 0.022, 0.022, 0.004, oblea, -0.12 + (i % 3) * 0.05, 0.802, -0.88 + Math.floor(i / 3) * 0.05, 20); OBLEAS.push(o); }
  // luces
  g.add(new THREE.HemisphereLight(0xffd8b0, 0x2a1410, 0.35));
  const clave = new THREE.SpotLight(0xffd2a0, 18, 8, 0.6, 0.6, 1.5); clave.position.set(1.4, 2.6, 1.2); clave.target.position.set(0, 1.1, -1); clave.castShadow = true; g.add(clave, clave.target);
  // reflejo: un Jager propio (materiales propios) espejado en X; palidece con palideceReflejo(k)
  const REF = new Jager(); REF.root.scale.set(-0.74, 0.74, 0.74); g.add(REF.root);
  const orig = []; REF.root.traverse(o => { if (o.isMesh && o.material && o.material.color) orig.push([o.material, o.material.color.clone()]); });
  const verde = new THREE.Color(0xd6ead0);
  const palideceReflejo = k => { for (const [m, c] of orig) m.color.copy(c).lerp(verde, k * (m.isMeshBasicMaterial ? 0.55 : 0.85)); };
  set('tocador', g, { env: 'fireplace', envI: 0.4, fondo: 0x120608, exp: 1.05, bloom: 0.3 });
  return { g, CAJA, OBLEAS, REF, palideceReflejo, llama, vela };
}
