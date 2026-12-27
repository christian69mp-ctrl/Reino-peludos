// Decorados del n.º 9 (París, 1833) para el vídeo largo, sacados de decorados_n09.js.
import { THREE, Jager, POSES, S, R, ENV, MOD, pbr, pon, caja, cil, mat, hash, V3, recolor, sinPelo, bigote, J, reparto, alReiniciar } from './comun.js';
export const N09_HDRIS = ['misty_pines', 'fireplace'];
export const N09_MODELOS = ['wooden_stool_01', 'wooden_bucket_01', 'painted_wooden_table', 'wooden_bookshelf_worn', 'rock_07', 'rock_09', 'boulder_01', 'tree_stump_01', 'wooden_crate_01'];
export async function montaN09() {
const G = { sala: new THREE.Group(), estanque: new THREE.Group() }; 
const OFF = 100;

// ===== SALA DEL HOSPITAL (París, 1833): nave larga, ventanales en arco con luz fría, camas de hierro en fila
const PROPS = {}; const CAMAS = [];
const DIA = new THREE.HemisphereLight(0xe8f0ff, 0x8a7a68, 0); S.add(DIA);
{
  const g = G.sala;
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(10, 30), pbr('old_wood_floor', [4, 12], { color: 0xc8b8a0 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('white_plaster_02', [6, 1.5], { color: 0xe6e2d8 });
  for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(30, 6), yeso); m.position.set(s * 5, 3, 0); m.rotation.y = -s * Math.PI / 2; m.receiveShadow = true; g.add(m); }
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(10, 6), yeso); fondo.position.set(0, 3, -15); g.add(fondo);
  const techo = new THREE.Mesh(new THREE.PlaneGeometry(10, 30), mat(0xe2ddd2, 0.95)); techo.rotation.x = Math.PI / 2; techo.position.y = 6; g.add(techo);
  for (let z = -14; z <= 14; z += 1.75) caja(g, 10, 0.25, 0.22, mat(0x5a4030, 0.8), 0, 5.85, z);
  // ventanales en arco (izquierda) con luz de día fría
  const cielo = new THREE.MeshBasicMaterial({ color: 0xcfe0f4 });
  for (let z = -12.25; z <= 12.25; z += 3.5) {
    const v = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 2.6), cielo); v.position.set(-4.98, 3.3, z); v.rotation.y = Math.PI / 2; g.add(v);
    const a = new THREE.Mesh(new THREE.CircleGeometry(0.65, 20, 0, Math.PI), cielo); a.position.set(-4.98, 4.6, z); a.rotation.y = Math.PI / 2; g.add(a);
    caja(g, 0.05, 2.6, 0.05, mat(0x3a3a3a, 0.6), -4.96, 3.3, z); caja(g, 0.05, 0.05, 1.3, mat(0x3a3a3a, 0.6), -4.96, 3.6, z);
    const sp = new THREE.SpotLight(0xd8e6ff, 22, 16, 0.42, 0.7, 1.1); sp.position.set(-7, 6, z); sp.target.position.set(1.5, 0, z + 0.8); sp.castShadow = z > -6 && z < 6; if (sp.castShadow) sp.shadow.mapSize.set(1024, 1024); g.add(sp, sp.target);
  }
  // camas de hierro con sábanas blancas, dos filas
  const hierro = mat(0x2a2c30, 0.5, 0.6), sab = mat(0xf4f2ec, 0.95), manta = mat(0x9aa4b0, 0.95);
  const cama = (x, z, ry) => { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; g.add(c);
    caja(c, 0.95, 0.12, 1.95, hierro, 0, 0.5, 0); caja(c, 0.9, 0.16, 1.9, sab, 0, 0.64, 0); caja(c, 0.92, 0.1, 1.1, manta, 0, 0.75, 0.35);
    const alm = new THREE.Mesh(new THREE.SphereGeometry(0.25, 12, 8), sab); alm.scale.set(1.4, 0.4, 0.7); alm.position.set(0, 0.78, -0.75); c.add(alm);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) cil(c, 0.02, 0.02, sz < 0 ? 1.1 : 0.8, hierro, sx * 0.46, sz < 0 ? 0.55 : 0.4, sz * 0.97, 6);
    caja(c, 0.92, 0.03, 0.03, hierro, 0, 1.05, -0.97); caja(c, 0.92, 0.03, 0.03, hierro, 0, 0.78, 0.97);
    CAMAS.push(c); return c; };
  for (let i = 0; i < 8; i++) { cama(-3.6, -12.25 + i * 3.5, Math.PI / 2); cama(3.6, -12.25 + i * 3.5, -Math.PI / 2); }
  // mesa del médico con el tarro gigante de sanguijuelas
  const mesa = pon(g, 'painted_wooden_table', 0.6, 0, 3.2, 0.8, 0); const mb = new THREE.Box3().setFromObject(mesa); PROPS.mesaY = mb.max.y;
  const vidrio = new THREE.MeshPhysicalMaterial({ color: 0xd8ecec, roughness: 0.05, transmission: 0.85, thickness: 0.05, transparent: true, opacity: 0.55 });
  const tarro = new THREE.Group(); tarro.position.set(0.6, mb.max.y, 3.2); g.add(tarro); PROPS.tarro = tarro;
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.3, 0.7, 28, 1, true), vidrio); cuerpo.position.y = 0.35; tarro.add(cuerpo);
  const agua = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.29, 0.5, 24), mat(0x5a6a3a, 0.2, 0, { transparent: true, opacity: 0.7 })); agua.position.y = 0.26; tarro.add(agua);
  const tapa = new THREE.Mesh(new THREE.CylinderGeometry(0.31, 0.31, 0.06, 28), mat(0x6a4a2a, 0.6)); tapa.position.y = 0.73; tarro.add(tapa); PROPS.tapa = tapa;
  const et = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 200; const x = c.getContext('2d'); x.fillStyle = '#efe2c0'; x.fillRect(0, 0, 512, 200); x.strokeStyle = '#3a2410'; x.lineWidth = 8; x.strokeRect(10, 10, 492, 180); x.fillStyle = '#3a2410'; x.font = '800 78px "Inter Display"'; x.textAlign = 'center'; x.fillText('SANGSUES', 256, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const etq = new THREE.Mesh(new THREE.CylinderGeometry(0.302, 0.302, 0.2, 28, 1, true, -0.8, 1.6), new THREE.MeshStandardMaterial({ map: et, roughness: 0.8 })); etq.position.y = 0.4; tarro.add(etq);
  PROPS.sang = []; for (let i = 0; i < 14; i++) { const s = new THREE.Mesh(new THREE.CapsuleGeometry(0.018, 0.06, 4, 8), mat(0x1a1410, 0.35)); s.position.set((hash(i) - 0.5) * 0.4, 0.08 + hash(i + 3) * 0.4, (hash(i + 7) - 0.5) * 0.4); s.rotation.set(hash(i) * 3, hash(i + 1) * 3, 0); tarro.add(s); PROPS.sang.push(s); }
  // cartel de Broussais (retrato con megáfono)
  const cv = document.createElement('canvas'); cv.width = 700; cv.height = 1000; const cx = cv.getContext('2d');
  cx.fillStyle = '#efe0b8'; cx.fillRect(0, 0, 700, 1000); for (let i = 0; i < 1500; i++) { cx.fillStyle = `rgba(90,60,20,${hash(i) * 0.07})`; cx.fillRect(hash(i + 1) * 700, hash(i + 2) * 1000, 4, 4); }
  cx.fillStyle = '#e8d8c0'; cx.beginPath(); cx.arc(350, 420, 190, 0, 7); cx.fill(); cx.lineWidth = 12; cx.strokeStyle = '#2a1a0a'; cx.stroke(); cx.fillStyle = '#8a8a8a'; cx.beginPath(); cx.arc(350, 320, 170, Math.PI, 0); cx.fill();
  cx.fillStyle = '#2a1a0a'; cx.beginPath(); cx.arc(290, 410, 16, 0, 7); cx.arc(410, 410, 16, 0, 7); cx.fill(); cx.fillStyle = '#6a6a6a'; cx.fillRect(270, 470, 160, 26); cx.fillStyle = '#c8a040'; cx.beginPath(); cx.moveTo(380, 520); cx.lineTo(600, 440); cx.lineTo(600, 640); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = '#2a2a3a'; cx.fillRect(170, 620, 360, 240);
  cx.fillStyle = '#7a1a1a'; cx.font = '900 92px "Inter Display"'; cx.textAlign = 'center'; cx.fillText('BROUSSAIS', 350, 130); cx.font = '800 44px "Inter Display"'; cx.fillStyle = '#2a1a0a'; cx.fillText('¡SANGSUES POUR TOUS!', 350, 930);
  const ct = new THREE.CanvasTexture(cv); ct.colorSpace = THREE.SRGBColorSpace; PROPS.cartel = { cv, cx, ct };
  const cartel = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 2.0), new THREE.MeshStandardMaterial({ map: ct, roughness: 0.85 })); cartel.position.set(4.97, 2.6, -1.0); cartel.rotation.y = -Math.PI / 2; g.add(cartel); PROPS.cartelM = cartel;
  // montaña de tarros vacíos (2:26)
  PROPS.monton = new THREE.Group(); g.add(PROPS.monton); PROPS.monton.position.set(0, 0, -10);
  for (let i = 0; i < 140; i++) { const r = Math.sqrt(hash(i)) * 1.6, a = hash(i + 1) * Math.PI * 2, h = Math.max(0, 2.4 - r * 1.4) * hash(i + 2);
    const t = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.13, 0.3, 12), vidrio); t.position.set(Math.cos(a) * r, 0.15 + h, Math.sin(a) * r); t.rotation.set((hash(i + 3) - 0.5) * 1.2, 0, (hash(i + 4) - 0.5) * 1.2); PROPS.monton.add(t); }
}

// ===== ESTANQUE VACÍO con el cartel «AGOTADO» (2:31)
{
  const g = G.estanque; g.position.x = OFF;
  const sh = new THREE.Shape(); sh.moveTo(-30, -30); sh.lineTo(30, -30); sh.lineTo(30, 30); sh.lineTo(-30, 30); const hole = new THREE.Path(); hole.absarc(0, 0, 3, 0, Math.PI * 2, true); sh.holes.push(hole);
  const hg = new THREE.ShapeGeometry(sh, 48); { const uv = hg.attributes.uv, ps = hg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, ps.getX(i) / 5, ps.getY(i) / 5); }
  const hierba = new THREE.Mesh(hg, pbr('forest_ground_04', [1, 1], { color: 0xa8b088 })); hierba.rotation.x = -Math.PI / 2; hierba.receiveShadow = true; g.add(hierba);
  const fondo = new THREE.Mesh(new THREE.CylinderGeometry(3, 2.6, 0.8, 40, 1, true), pbr('forest_ground_04', [6, 1], { color: 0x6a5a40, side: THREE.DoubleSide })); fondo.position.y = -0.38; g.add(fondo);
  const barro = new THREE.Mesh(new THREE.CircleGeometry(2.6, 40), pbr('forest_ground_04', [4, 4], { color: 0x5a4a32 })); barro.rotation.x = -Math.PI / 2; barro.position.y = -0.76; g.add(barro);
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; pon(g, i % 2 ? 'rock_07' : 'rock_09', Math.cos(a) * 3.1, 0, Math.sin(a) * 3.1, 0.5 + hash(i) * 0.3, a); }
  const poste = cil(g, 0.05, 0.05, 1.6, mat(0x6a4a2a, 0.8), 1.2, 0.8, 1.0, 8);
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#e8d8b0'; x.fillRect(0, 0, 512, 256); x.strokeStyle = '#3a2410'; x.lineWidth = 10; x.strokeRect(8, 8, 496, 240); x.fillStyle = '#a01818'; x.font = '900 96px "Inter Display"'; x.textAlign = 'center'; x.fillText('AGOTADO', 256, 160);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const tabla = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.5, 0.04), [mat(0x6a4a2a), mat(0x6a4a2a), mat(0x6a4a2a), mat(0x6a4a2a), new THREE.MeshStandardMaterial({ map: t, roughness: 0.8 }), mat(0x6a4a2a)]);
  tabla.position.set(1.2, 1.55, 1.04); tabla.rotation.z = -0.08; tabla.castShadow = true; g.add(tabla);
  pon(g, 'tree_stump_01', -3.6, 0, -1.5, 1.2); pon(g, 'wooden_bucket_01', -1.8, 0, 2.6, 0.9, 0.6);
  for (let i = 0; i < 18; i++) { const j = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.5 + hash(i) * 0.4, 4), mat(0x5a7a3a, 0.9)); j.position.set(-2.8 + hash(i + 1) * 0.8, 0.3, -2.0 + hash(i + 2) * 1.2); g.add(j); }
  const sol = new THREE.DirectionalLight(0xfff0d8, 2.6); sol.position.set(OFF + 6, 10, 6); sol.target.position.set(OFF, 0, 0); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048); sol.shadow.camera.left = sol.shadow.camera.bottom = -8; sol.shadow.camera.right = sol.shadow.camera.top = 8; S.add(sol, sol.target); PROPS.sol = sol;
  // rana triste
  const rana = new THREE.Group(); rana.position.set(0.3, -0.7, 0.2); g.add(rana); PROPS.rana = rana; const verde = mat(0x5a9a3a, 0.5);
  const cu = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 12), verde); cu.scale.set(1.1, 0.7, 1); cu.position.y = 0.1; rana.add(cu);
  for (const s of [-1, 1]) { const o = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), mat(0xffffff, 0.3)); o.position.set(s * 0.07, 0.2, 0.08); rana.add(o); const p = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), mat(0x111111, 0.3)); p.position.set(s * 0.07, 0.19, 0.125); rana.add(p); }
}

// ===== personajes: Jager original; médicos de 1833 (levita, chaleco, bigote, sin peluca); pacientes con camisón
const DOC = recolor(new Jager(), { chaqueta: 0x1c1c24, calzon: 0x3a3430, medias: 0x1a1a1a, zapato: 0x111111, pelo: 0x2a1a10 }); DOC.root.scale.setScalar(0.8); DOC.vivo = true; DOC.semilla = 4; S.add(DOC.root); bigote(DOC);
{ const ch = caja(DOC.tronco, 0.2, 0.3, 0.02, mat(0x8a2a2a, 0.7), 0, 0.42, 0.16); const pz = caja(DOC.tronco, 0.06, 0.06, 0.02, mat(0xffffff, 0.7), 0, 0.62, 0.17); }
const BROU = recolor(new Jager(), { chaqueta: 0x2a2a3a, calzon: 0x2a2a3a, medias: 0x1a1a1a, pelo: 0x8a8a8a }); BROU.root.scale.setScalar(0.8); S.add(BROU.root); bigote(BROU, 0x8a8a8a);
const MEGA = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.5, 20, 1, true), mat(0xc8a040, 0.3, 1, { side: THREE.DoubleSide })); MEGA.rotation.x = -Math.PI / 2; MEGA.position.set(0.02, -0.08, 0.5); BROU.cabeza.add(MEGA);
const PAC = [0, 1, 2].map(i => { const P = recolor(new Jager(), { chaqueta: 0xf0ece0, calzon: 0xf0ece0, medias: 0xf0ece0, zapato: 0xd8d0c0, pelo: [0x3a2a1a, 0x8a6a3a, 0x1a1a1a][i] }); P.root.scale.setScalar(0.72); P.vivo = true; P.semilla = 7 + i * 2; S.add(P.root); return P; });
const SANG = []; for (let i = 0; i < 24; i++) { const s = new THREE.Mesh(new THREE.CapsuleGeometry(0.03, 0.09, 4, 8), mat(0x6a5a2a, 0.22, 0.1)); s.castShadow = true; s.visible = false; S.add(s); SANG.push(s); }
function pegaSang(P, n) { SANG.forEach(s => { s.visible = false; if (s.parent !== S) S.add(s); }); const huesos = []; P.root.traverse(o => { if (o.isMesh && o.geometry.type === 'CapsuleGeometry' && o.material.color && o.material.color.getHex() === 0x111114) huesos.push(o); });
  for (let i = 0; i < n && huesos.length; i++) { const h = huesos[i % huesos.length]; const s = SANG[i]; h.add(s); s.visible = true; const a = hash(i + 9) * Math.PI * 2; s.position.set(Math.cos(a) * 0.075, -0.06 - hash(i + 2) * 0.28, Math.sin(a) * 0.075); s.rotation.set(0.3 + hash(i), a, 0.4); s.scale.setScalar(1.25); } }

reparto(DOC, BROU, ...PAC);
alReiniciar(() => { SANG.forEach(s => s.visible = false); MEGA.visible = false; PROPS.monton.visible = false; PROPS.tapa.position.y = 0.73; PROPS.tapa.rotation.set(0, 0, 0); DIA.intensity = 0; PROPS.sol.visible = false; });
return { G, OFF, PROPS, CAMAS, DIA, DOC, BROU, MEGA, PAC, SANG, pegaSang };
}
