// Sets de la escena de prueba (medico.js) adaptados al motor común del vídeo largo: Támesis de noche, fachada georgiana, plató blanco, mesa de botica y oficina.
// Generado a partir de medico.js; los usan los bloques b00 (gancho) y b08 (n.º 3, enema de humo).
import { THREE, Jager, POSES, mezclaPose, andar, W, H, ease, eo, lerp, V3, cl, spring, backOut, hash, tr, FONT, S, cam, ENV, pbr, pon, caja, cil, mat, lienzo, pergamino,
  J, nuevo, recolor, set, alReiniciar, reparto } from './comun.js';
export const MED_HDRIS = ['cobblestone_street_night', 'fireplace'];
export const MED_MODELOS = ['barrel_03', 'fancy_picture_frame_01', 'mantel_clock_01', 'metal_office_desk', 'modern_arm_chair_01', 'painted_wooden_table', 'vintage_oil_lamp', 'wooden_bookshelf_worn', 'wooden_bucket_01', 'wooden_candlestick', 'wooden_crate_01', 'wooden_lantern_01'];
export function montaMed() {
// ---------- sets (cada uno en su sitio del mundo; se encienden por plano)
const G = {}; for (const k of ['tam', 'fach', 'blanco', 'mesa', 'ofi']) { G[k] = new THREE.Group(); }
const NOCHE = new THREE.Color(0x0b1424);

// ===== TÁMESIS DE NOCHE (origen)
{
  const g = G.tam;
  const adoq = new THREE.Mesh(new THREE.PlaneGeometry(70, 16), pbr('cobblestone_floor_04', [14, 3.2], { color: 0x9a9aa4 }));
  adoq.rotation.x = -Math.PI / 2; adoq.position.set(0, 0, 8); adoq.receiveShadow = true; g.add(adoq);
  const muro = new THREE.Mesh(new THREE.BoxGeometry(70, 1.6, 0.8), pbr('stone_wall_04', [24, 0.6], { color: 0x8a8a90 })); muro.position.set(0, -0.8, -0.4); muro.receiveShadow = true; g.add(muro);
  const pretil = new THREE.Mesh(new THREE.BoxGeometry(70, 0.18, 0.5), pbr('stone_wall_04', [30, 0.2], { color: 0xa0a0a6 })); pretil.position.set(0, 0.09, -0.15); g.add(pretil);
  const agua = new THREE.Mesh(new THREE.PlaneGeometry(260, 90, 1, 1), new THREE.MeshStandardMaterial({ color: 0x0a1626, metalness: 0.6, roughness: 0.28, envMapIntensity: 0.12 }));
  agua.rotation.x = -Math.PI / 2; agua.position.set(0, -1.1, -45); g.add(agua); G.agua = agua;
  // reflejos que tiemblan en el agua (bajo cada farola y ventanas de la otra orilla)
  const refTex = (() => { const c = document.createElement('canvas'); c.width = 64; c.height = 256; const x = c.getContext('2d'); const gr = x.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, 'rgba(255,200,120,0.9)'); gr.addColorStop(1, 'rgba(255,200,120,0)'); x.fillStyle = gr; x.fillRect(16, 0, 32, 256); const t = new THREE.CanvasTexture(c); return t; })();
  G.reflejos = [];
  for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 6), new THREE.MeshBasicMaterial({ map: refTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.55, fog: false }));
    m.rotation.x = -Math.PI / 2; m.position.set(-30 + i * 2.4 + hash(i) * 1.5, -1.09, -4 - hash(i + 9) * 34); m.userData.f = hash(i + 3) * 6; g.add(m); G.reflejos.push(m); }
  // otra orilla: casas con ventanas encendidas y una cúpula
  const ventTex = (w, h, seed) => { const c = document.createElement('canvas'); c.width = 256; c.height = Math.round(256 * h / w); const x = c.getContext('2d'); x.fillStyle = '#05080e'; x.fillRect(0, 0, c.width, c.height);
    for (let yy = 14; yy < c.height - 10; yy += 26) for (let xx = 10; xx < 246; xx += 24) if (hash(seed + xx * 3 + yy * 7) > 0.55) { x.fillStyle = hash(seed + xx + yy) > 0.5 ? '#ffcf7a' : '#ffb04a'; x.fillRect(xx, yy, 10, 14); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  for (let i = 0; i < 22; i++) { const w = 5 + hash(i) * 6, h = 6 + hash(i + 5) * 10; const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 4), new THREE.MeshBasicMaterial({ map: ventTex(w, h, i * 31), fog: true }));
    m.position.set(-60 + i * 5.8, -1 + h / 2, -48 - hash(i + 2) * 6); g.add(m); }
  const cup = new THREE.Mesh(new THREE.SphereGeometry(5, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x0e1622 })); cup.position.set(8, 16, -56); g.add(cup);
  const tam = new THREE.Mesh(new THREE.CylinderGeometry(5.3, 5.3, 6, 24), new THREE.MeshBasicMaterial({ color: 0x0b121c })); tam.position.set(8, 13, -56); g.add(tam);
  // luna
  const luna = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); const gr = x.createRadialGradient(128, 128, 30, 128, 128, 128); gr.addColorStop(0, 'rgba(235,240,255,1)'); gr.addColorStop(0.28, 'rgba(220,230,255,0.95)'); gr.addColorStop(0.32, 'rgba(160,180,230,0.25)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); })(), fog: false, depthWrite: false }));
  luna.scale.setScalar(14); luna.position.set(-24, 30, -70); g.add(luna);
  // farolas de gas: poste de hierro + farol + luz + halo
  const hierro = new THREE.MeshStandardMaterial({ color: 0x15161a, roughness: 0.5, metalness: 0.6 });
  const halo = new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const gr = x.createRadialGradient(64, 64, 2, 64, 64, 64); gr.addColorStop(0, 'rgba(255,214,150,1)'); gr.addColorStop(0.25, 'rgba(255,180,90,0.45)'); gr.addColorStop(1, 'rgba(255,150,60,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true });
  G.luces = [];
  for (const [i, x] of [-14, -7, 10, 17, 24].entries()) {
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.08, 2.9, 10), hierro); p.position.set(x, 1.45, 0.5); p.castShadow = true; g.add(p);
    const f = pon(g, 'wooden_lantern_01', x, 2.9, 0.5, 1.5); const h = new THREE.Sprite(halo.clone()); h.scale.setScalar(1.25); h.material.opacity = 0.35; h.position.set(x, 3.12, 0.5); g.add(h);
    const l = new THREE.PointLight(0xffb36a, 9, 13, 1.7); l.position.set(x, 3.15, 0.55); l.castShadow = i === 1 || i === 2; if (l.castShadow) l.shadow.mapSize.set(1024, 1024); g.add(l); G.luces.push(l);
  }
  // casetas de la sociedad con su maletín
  const tablas = pbr('worn_planks', [1.5, 1.5], { color: 0x9c8264 });
  const tejado = new THREE.MeshStandardMaterial({ color: 0x2a2420, roughness: 0.9 });
  for (const x of [-12, 4, 20]) {
    caja(g, 1.8, 2.3, 1.5, tablas, x, 1.15, 4.6);
    const t = new THREE.Mesh(new THREE.ConeGeometry(1.45, 0.8, 4), tejado); t.position.set(x, 2.7, 4.6); t.rotation.y = Math.PI / 4; t.castShadow = true; g.add(t);
    const c = lienzo(1.4, 0.36, 512); pergamino(c.x, 512, 132); c.x.fillStyle = '#3a2410'; c.x.font = `800 40px ${FONT}`; c.x.textAlign = 'center'; c.x.fillText('AHOGADOS', 256, 80); c.t.needsUpdate = true;
    c.m.position.set(x, 1.95, 3.84); g.add(c.m);
  }
  for (const [x, z, r] of [[-3.2, 2.2, 0.3], [-2.4, 3.0, 1.2], [6.6, 2.5, 0.6], [10, 3.2, 2], [-9, 2.6, 0.1]]) pon(g, 'barrel_03', x, 0, z, 1, r);
  for (const [x, z, r] of [[-4.6, 3.4, 0.4], [7.4, 3.6, -0.3], [13, 2.4, 1.1]]) pon(g, 'wooden_crate_01', x, 0, z, 1, r);
  pon(g, 'wooden_bucket_01', 1.6, 0, 2.9, 1, 0.5);
}
// camilla de madera (se usa en el Támesis y en el plató blanco)
function camilla() {
  const g = new THREE.Group(); const mad = new THREE.MeshStandardMaterial({ color: 0x6a4a30, roughness: 0.8 });
  const tab = new THREE.Mesh(new THREE.BoxGeometry(0.75, 0.07, 2.0), mad); tab.position.y = 0.62; tab.castShadow = tab.receiveShadow = true; g.add(tab);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.6, 0.07), mad); p.position.set(sx * 0.32, 0.3, sz * 0.92); p.castShadow = true; g.add(p); }
  const sab = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.03, 1.7), new THREE.MeshStandardMaterial({ color: 0xe8e2d4, roughness: 0.95 })); sab.position.set(0, 0.67, -0.12); g.add(sab);
  return g;
}
const cam1 = camilla(); cam1.position.set(-0.6, 0, 1.6); cam1.rotation.y = 1.25; G.tam.add(cam1);

// ===== FACHADA GEORGIANA de la sociedad (x = 60)
{
  const g = G.fach; g.position.set(60, 0, 0);
  const adoq = new THREE.Mesh(new THREE.PlaneGeometry(30, 16), pbr('cobblestone_floor_04', [6, 3.2], { color: 0x9a9aa4 })); adoq.rotation.x = -Math.PI / 2; adoq.position.z = 6; adoq.receiveShadow = true; g.add(adoq);
  const lad = pbr('red_brick_03', [5, 3.4], { color: 0xb09080 });
  const pared = new THREE.Mesh(new THREE.BoxGeometry(18, 11, 0.6), lad); pared.position.set(0, 5.5, -0.3); pared.receiveShadow = true; g.add(pared);
  const piedra = new THREE.MeshStandardMaterial({ color: 0xd8d0c0, roughness: 0.8 });
  const vidrio = new THREE.MeshStandardMaterial({ color: 0x221a10, emissive: 0xffb860, emissiveIntensity: 1.3, roughness: 0.3 });
  for (const yy of [3.1, 6.6]) for (const xx of [-6, -2.6, 2.6, 6]) { caja(g, 1.3, 2.0, 0.1, vidrio, xx, yy, 0.02); caja(g, 1.6, 0.18, 0.3, piedra, xx, yy - 1.1, 0.1); for (const d of [-0.33, 0.33]) caja(g, 0.06, 2.0, 0.14, piedra, xx + d, yy, 0.06); caja(g, 1.3, 0.06, 0.14, piedra, xx, yy, 0.06); }
  caja(g, 1.6, 2.6, 0.12, new THREE.MeshStandardMaterial({ color: 0x14261c, roughness: 0.5 }), 0, 1.3, 0.04);   // puerta verde oscura
  caja(g, 2.4, 0.3, 0.5, piedra, 0, 2.8, 0.2); caja(g, 2.6, 0.2, 1.2, piedra, 0, 0.1, 0.6);
  const c = lienzo(7.6, 1.2, 1600); G.letrero = c;
  const dib = (real) => { const x = c.x, w = 1600, h = 252; const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#1c1a16'); gr.addColorStop(1, '#0c0b09'); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    x.strokeStyle = '#d6a640'; x.lineWidth = 10; x.strokeRect(12, 12, w - 24, h - 24); x.fillStyle = '#e8bd55'; x.textAlign = 'center';
    x.font = `800 62px ${FONT}`; x.fillText((real ? 'REAL ' : '') + 'SOCIEDAD PARA LA RECUPERACIÓN', w / 2, 108); x.fillText('DE PERSONAS AHOGADAS', w / 2, 188); c.t.needsUpdate = true; };
  dib(false); G.letreroDib = dib; c.m.position.set(0, 9.3, 0.04); g.add(c.m);
  const corona = new THREE.Group(); const oro = new THREE.MeshStandardMaterial({ color: 0xffc23a, metalness: 1, roughness: 0.25, emissive: 0x3a2200 });
  const aro = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.66, 0.34, 32, 1, true), oro); aro.material.side = THREE.DoubleSide; corona.add(aro);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; const p = new THREE.Mesh(new THREE.ConeGeometry(0.11, 0.42, 8), oro); p.position.set(Math.cos(a) * 0.62, 0.36, Math.sin(a) * 0.62); corona.add(p);
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), new THREE.MeshStandardMaterial({ color: 0xd8203a, roughness: 0.2 })); b.position.set(Math.cos(a) * 0.64, 0.02, Math.sin(a) * 0.64); corona.add(b); }
  corona.rotation.x = 0.25; g.add(corona); G.corona = corona;
  const l = new THREE.PointLight(0xffb36a, 14, 16, 1.6); l.position.set(-4, 4, 3); l.castShadow = true; g.add(l);
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.08, 2.9, 10), new THREE.MeshStandardMaterial({ color: 0x15161a, metalness: 0.6, roughness: 0.5 })); p.position.set(-4, 1.45, 2.6); g.add(p); pon(g, 'wooden_lantern_01', -4, 2.9, 2.6, 1.5);
}

// ===== PLATÓ BLANCO del «paciente» (x = -60)
{
  const g = G.blanco; g.position.set(-60, 0, 0);
  const fondo = new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), new THREE.MeshStandardMaterial({ color: 0xf2f0ec, side: THREE.BackSide, roughness: 1 })); g.add(fondo);
  const suelo = new THREE.Mesh(new THREE.CircleGeometry(30, 40), new THREE.MeshStandardMaterial({ color: 0xeeeae4, roughness: 0.9 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const cb = camilla(); cb.rotation.y = Math.PI / 2; g.add(cb);
  const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(4, 8, 6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.target.position.set(0, 0, 0); g.add(key); g.add(key.target);
  // cartas de la cuenta atrás (10 → 2 y el 1 escondido)
  G.cartas = [];
  for (let i = 0; i < 10; i++) { const n = 10 - i; const c = lienzo(0.9, 1.3, 360);
    const x = c.x; x.fillStyle = n === 1 ? '#1a1206' : '#141418'; x.fillRect(0, 0, 360, 520); x.strokeStyle = n === 1 ? '#ffd21a' : '#f2f2f2'; x.lineWidth = 14; x.strokeRect(14, 14, 332, 492);
    x.fillStyle = n === 1 ? '#ffd21a' : '#f2f2f2'; x.textAlign = 'center'; x.font = `900 ${n === 1 ? 230 : 200}px ${FONT}`; x.fillText(n === 1 ? '?' : String(n), 180, 330);
    x.font = `800 44px ${FONT}`; x.fillText(n === 1 ? 'N.º 1' : 'N.º ' + n, 180, 440); c.t.needsUpdate = true;
    const a = lerp(-1.05, 1.05, i / 9); c.m.position.set(Math.sin(a) * 3.4, 1.9 + Math.cos(a * 1.6) * 0.35, -2.4 - Math.cos(a) * 0.6); c.m.rotation.y = -a * 0.7;
    c.m.material.emissive = new THREE.Color(n === 1 ? 0x553a00 : 0x000000); g.add(c.m); G.cartas.push(c.m); }
}

// ===== MESA DE BOTICA: libros, tarro «MUMIA», calendario (x = -120)
{
  const g = G.mesa; g.position.set(-120, 0, 0);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), pbr('old_wood_floor', 3, { color: 0x8a7060 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('white_plaster_02', 2, { color: 0xc8b8a0 });
  const pared = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), yeso); pared.position.set(0, 3, -2.2); pared.receiveShadow = true; g.add(pared);
  pon(g, 'painted_wooden_table', 0, 0, 0, 1); pon(g, 'wooden_bookshelf_worn', -3.4, 0, -1.9, 1);
  pon(g, 'wooden_candlestick', 0.85, 0.96, -0.25, 1.4); pon(g, 'vintage_oil_lamp', -0.95, 0.96, -0.3, 0.8);
  const vela = new THREE.PointLight(0xffa24a, 6, 8, 1.6); vela.position.set(0.85, 1.4, -0.1); vela.castShadow = true; g.add(vela); G.vela = vela;
  const llama = new THREE.Sprite(new THREE.SpriteMaterial({ color: 0xffc060, blending: THREE.AdditiveBlending, depthWrite: false })); llama.scale.set(0.05, 0.09, 1); llama.position.set(0.85, 1.29, -0.25); g.add(llama);
  const fill = new THREE.DirectionalLight(0xffe0c0, 1.2); fill.position.set(2, 5, 4); fill.castShadow = true; fill.target.position.set(0, 1, 0); g.add(fill); g.add(fill.target);
  // libros: cada uno, tapa que se abre
  G.libros = [];
  const cuero = [0x5a1e18, 0x1e3a28, 0x2a2440, 0x6a4a1e];
  for (let i = 0; i < 4; i++) { const L = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: cuero[i], roughness: 0.6 }); const pag = new THREE.MeshStandardMaterial({ color: 0xeee0c0, roughness: 0.9 });
    const base = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.06, 0.46), pag); base.castShadow = true; L.add(base);
    const tapaB = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.012, 0.47), m); tapaB.position.y = -0.035; L.add(tapaB);
    const bis = new THREE.Group(); bis.position.set(-0.175, 0.035, 0); L.add(bis); const tapa = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.012, 0.47), m); tapa.position.x = 0.175; tapa.castShadow = true; bis.add(tapa);
    L.position.set(-0.45 + i * 0.05, 1.0 + i * 0.075, 0.1 - i * 0.02); L.rotation.y = (hash(i) - 0.5) * 0.4; L.userData.bis = bis; g.add(L); G.libros.push(L); }
  // tarro de botica con etiqueta MUMIA
  const tarro = new THREE.Group(); tarro.position.set(0.35, 0.96, 0.15); g.add(tarro); G.tarro = tarro;
  const cer = new THREE.MeshStandardMaterial({ color: 0xe8e2d2, roughness: 0.35 });
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.14, 0.38, 32), cer); cuerpo.position.y = 0.19; cuerpo.castShadow = true; tarro.add(cuerpo);
  const tapaT = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.05, 32), new THREE.MeshStandardMaterial({ color: 0x1e3a6a, roughness: 0.4 })); tapaT.position.y = 0.41; tarro.add(tapaT); G.tapaT = tapaT;
  const et = lienzo(0.24, 0.12, 512); const ex = et.x; ex.fillStyle = '#f4ecd6'; ex.fillRect(0, 0, 512, 256); ex.strokeStyle = '#1e3a6a'; ex.lineWidth = 16; ex.strokeRect(10, 10, 492, 236); ex.fillStyle = '#1e3a6a'; ex.textAlign = 'center'; ex.font = `900 112px ${FONT}`; ex.fillText('MUMIA', 256, 168); et.t.needsUpdate = true;
  et.m.geometry = new THREE.CylinderGeometry(0.161, 0.151, 0.13, 32, 1, true, -0.6, 1.2); et.m.position.y = 0.2; tarro.add(et.m);
  const cuchara = new THREE.Group(); const plata = new THREE.MeshStandardMaterial({ color: 0xd8d8e0, metalness: 1, roughness: 0.2 });
  const mango = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.01, 0.3, 8), plata); mango.position.y = 0.15; cuchara.add(mango);
  const conc = new THREE.Mesh(new THREE.SphereGeometry(0.035, 12, 8, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), plata); conc.scale.set(1, 0.5, 1.4); cuchara.add(conc); g.add(cuchara); G.cuchara = cuchara;
  // mano de momia (vendas)
  const vend = (() => { const c = document.createElement('canvas'); c.width = 128; c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#d8c8a0'; x.fillRect(0, 0, 128, 128); for (let i = 0; i < 12; i++) { x.strokeStyle = `rgba(120,96,60,${0.25 + hash(i) * 0.3})`; x.lineWidth = 3; x.beginPath(); x.moveTo(0, i * 11 + hash(i) * 6); x.lineTo(128, i * 11 + 10); x.stroke(); } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 3); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const vMat = new THREE.MeshStandardMaterial({ map: vend, roughness: 0.95 }); G.vMat = vMat;
  const manoM = new THREE.Group(); const brazoM = new THREE.Mesh(new THREE.CapsuleGeometry(0.045, 0.3, 6, 12), vMat); brazoM.position.y = 0.15; manoM.add(brazoM);
  for (let i = 0; i < 4; i++) { const d = new THREE.Mesh(new THREE.CapsuleGeometry(0.013, 0.07, 4, 8), vMat); d.position.set(-0.03 + i * 0.02, 0.36, 0.01); d.rotation.z = (i - 1.5) * 0.15; manoM.add(d); }
  manoM.position.set(0.58, 0.96, -0.05); g.add(manoM); G.manoM = manoM;
  // calendario de pared
  const cal = lienzo(0.9, 1.15, 600); cal.m.position.set(2.2, 2.1, -2.18); g.add(cal.m); G.cal = cal;
  G.calDib = (anio, hoja) => { if (cal.k === anio) return; cal.k = anio; const x = cal.x; x.fillStyle = '#f4efe2'; x.fillRect(0, 0, 600, 766); x.fillStyle = '#8a1a1a'; x.fillRect(0, 0, 600, 150);
    x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `800 70px ${FONT}`; x.fillText('ENERO', 300, 104); x.fillStyle = '#1a1a1a'; x.font = `900 210px ${FONT}`; x.fillText(String(anio), 300, 430);
    x.font = `600 34px ${FONT}`; for (let r = 0; r < 4; r++) for (let d = 0; d < 7; d++) x.fillText(String(r * 7 + d + 1), 70 + d * 77, 530 + r * 60); cal.t.needsUpdate = true; };
  const hojaMat = new THREE.MeshStandardMaterial({ color: 0xf4efe2, roughness: 0.9, side: THREE.DoubleSide });
  G.hojas = []; for (let i = 0; i < 14; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.85, 0.75), hojaMat); g.add(m); G.hojas.push(m); }
  pon(g, 'mantel_clock_01', 2.6, 0.96, -0.6, 1.4);
}

// ===== OFICINA DE HOY (x = 120)
{
  const g = G.ofi; g.position.set(120, 0, 0);
  const suelo = new THREE.Mesh(new THREE.PlaneGeometry(16, 16), pbr('herringbone_parquet', 4, { color: 0xb09880 })); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; g.add(suelo);
  const yeso = pbr('grey_plaster', 3, { color: 0xd8dce2 });
  const p1 = new THREE.Mesh(new THREE.PlaneGeometry(16, 5), yeso); p1.position.set(0, 2.5, -3); g.add(p1);
  const p2 = new THREE.Mesh(new THREE.PlaneGeometry(16, 5), yeso); p2.position.set(-4, 2.5, 0); p2.rotation.y = Math.PI / 2; g.add(p2);
  const ventana = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.2), new THREE.MeshBasicMaterial({ color: 0xcfe4ff })); ventana.position.set(1.2, 2.0, -2.98); g.add(ventana);
  pon(g, 'metal_office_desk', 0.4, 0, -1.2, 1, 0); pon(g, 'modern_arm_chair_01', 0.4, 0, -2.1, 1, 0);
  pon(g, 'fancy_picture_frame_01', -2.0, 1.6, -2.97, 1.4);
  const panel = new THREE.RectAreaLight ? null : null;
  const luz = new THREE.DirectionalLight(0xffffff, 2.6); luz.position.set(3, 6, 5); luz.castShadow = true; luz.shadow.mapSize.set(2048, 2048); luz.target.position.set(0, 1, -1); g.add(luz); g.add(luz.target);
  const hem = new THREE.HemisphereLight(0xeaf2ff, 0x6a5a4a, 0.8); g.add(hem);
}

// nube de humo «de tebeo»: bolas que crecen y se mueven (se lee mucho mejor que partículas sueltas)
const NUBE = new THREE.Group(); NUBE.visible = false; S.add(NUBE);
const nubeMat = new THREE.MeshStandardMaterial({ color: 0x9c9e98, roughness: 1, emissive: 0x18191a, flatShading: false });
for (let i = 0; i < 14; i++) { const a = i * 2.39996, r = 0.25 + 0.55 * Math.sqrt(i / 14), m = new THREE.Mesh(new THREE.IcosahedronGeometry(0.42 + hash(i) * 0.25, 3), nubeMat);
  m.userData.b = V3(Math.cos(a) * r, (hash(i + 3) - 0.3) * 0.7 + i * 0.03, Math.sin(a) * r * 0.6); m.castShadow = false; NUBE.add(m); }
function nube(pos, k, t) { NUBE.visible = k > 0; if (!NUBE.visible) return; NUBE.position.copy(pos); NUBE.scale.setScalar(Math.max(0.01, k));
  NUBE.children.forEach((m, i) => { const b = m.userData.b; m.position.set(b.x + Math.sin(t * 1.3 + i) * 0.05, b.y + Math.sin(t * 1.7 + i * 2) * 0.05 + k * 0.15, b.z); m.scale.setScalar(1 + 0.06 * Math.sin(t * 2.1 + i)); }); }
// ---------- gotas (Jager empapado)
const gotaMat = new THREE.MeshBasicMaterial({ color: 0xbfd8ff, transparent: true, opacity: 0.8 });
const GOTAS = []; for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.012, 6, 4), gotaMat); m.scale.y = 2.2; m.visible = false; S.add(m); GOTAS.push(m); }
// gaviotas
const gavMat = new THREE.MeshBasicMaterial({ color: 0xe8e8ee, side: THREE.DoubleSide });
const GAV = []; for (let i = 0; i < 6; i++) { const g = new THREE.Group(); for (const s of [-1, 1]) { const a = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.08), gavMat); a.position.x = s * 0.17; g.add(a); g.userData[s] = a; } g.visible = false; S.add(g); GAV.push(g); }

// médico georgiano: casaca granate con botones dorados, peluca empolvada con rizos laterales y coleta
const DOC = recolor(nuevo(null, 0.78, 7), { chaqueta: 0x6a1a22, calzon: 0xd8c8a4, medias: 0xf0ece0 });
{ const blanco = new THREE.MeshStandardMaterial({ color: 0xf4f2ec, roughness: 0.9 });
  for (const s of [-1, 1]) for (const k of [0, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.04, 8, 16), blanco); r.position.set(s * 0.29, -0.02 - k * 0.11, -0.02); r.rotation.y = Math.PI / 2; DOC.cabeza.add(r); }
  const col = new THREE.Mesh(new THREE.CapsuleGeometry(0.05, 0.22, 4, 8), blanco); col.position.set(0, -0.2, -0.3); DOC.cabeza.add(col);
  const lazo = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.02, 6, 12), new THREE.MeshStandardMaterial({ color: 0x111111 })); lazo.position.set(0, -0.1, -0.33); DOC.cabeza.add(lazo);
  const oro = new THREE.MeshStandardMaterial({ color: 0xffc23a, metalness: 1, roughness: 0.3 });
  for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.016, 8, 6), oro); b.position.set(0.04, 0.2 + i * 0.1, 0.16); DOC.tronco.add(b); }
  const chorrera = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.16, 10), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.9 })); chorrera.position.set(0, 0.6, 0.15); chorrera.rotation.x = Math.PI; DOC.tronco.add(chorrera); }
// jefe de oficina (hoy): traje gris, corbata
const JEFE = recolor(nuevo(null, 0.78, 9), { chaqueta: 0x3a4250, calzon: 0x3a4250, medias: 0x222222, zapato: 0x1a1a1a, pelo: 0x2a1c12 });
{ const corb = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.26, 0.02), new THREE.MeshStandardMaterial({ color: 0xb02030 })); corb.position.set(0, 0.5, 0.155); JEFE.tronco.add(corb); }

// ---------- utilería
const madera = new THREE.MeshStandardMaterial({ color: 0x7a5232, roughness: 0.7 });
const laton = new THREE.MeshStandardMaterial({ color: 0xd8a850, metalness: 1, roughness: 0.3 });
function fuelle() {   // fuelle de mano: dos palas de madera, cuero en acordeón y boquilla de latón
  const g = new THREE.Group(); const sh = new THREE.Shape(); sh.moveTo(0, 0.0); sh.quadraticCurveTo(0.2, 0.02, 0.17, 0.26); sh.quadraticCurveTo(0, 0.38, -0.17, 0.26); sh.quadraticCurveTo(-0.2, 0.02, 0, 0);
  const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.02, bevelEnabled: false }); geo.rotateX(-Math.PI / 2);
  const inf = new THREE.Mesh(geo, madera); inf.castShadow = true; g.add(inf);
  const bis = new THREE.Group(); g.add(bis); const sup = new THREE.Mesh(geo, madera); sup.position.y = 0.02; sup.castShadow = true; bis.add(sup);
  const cuero = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.08, 18, 3), new THREE.MeshStandardMaterial({ color: 0x3a2214, roughness: 0.6 })); cuero.position.set(0, 0.05, -0.17); g.add(cuero);
  const boq = new THREE.Mesh(new THREE.ConeGeometry(0.025, 0.28, 10), laton); boq.rotation.x = -Math.PI / 2; boq.position.set(0, 0.02, 0.14); g.add(boq);
  for (const s of [-1, 1]) { const asa = new THREE.Mesh(new THREE.TorusGeometry(0.04, 0.012, 6, 12), madera); asa.position.set(s * 0.06, 0.02, -0.42); g.add(asa); }
  g.userData = { bis, cuero, boq }; return g;
}
const F1 = fuelle(); F1.scale.setScalar(1.4); S.add(F1);
const pipa = new THREE.Group(); { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.025, 0.06, 12), madera); pipa.add(c); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.007, 0.22, 6), madera); b.rotation.z = Math.PI / 2; b.position.set(0.11, -0.02, 0); pipa.add(b);
  const brasa = new THREE.Mesh(new THREE.CircleGeometry(0.028, 12), new THREE.MeshBasicMaterial({ color: 0xff7a20 })); brasa.rotation.x = -Math.PI / 2; brasa.position.y = 0.031; pipa.add(brasa); pipa.userData.brasa = brasa; } S.add(pipa);
// maletín del kit (se abre): fuelle, tubo, tabaco
const KIT = new THREE.Group(); S.add(KIT);
{ const caoba = new THREE.MeshStandardMaterial({ color: 0x5a2a16, roughness: 0.45 }), terc = new THREE.MeshStandardMaterial({ color: 0x5a1020, roughness: 0.9 });
  const base = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.12, 0.55), caoba); base.position.y = 0.06; base.castShadow = true; KIT.add(base);
  const fondo = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.02, 0.49), terc); fondo.position.y = 0.11; KIT.add(fondo);
  const bis = new THREE.Group(); bis.position.set(0, 0.12, -0.275); KIT.add(bis); const tapa = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.08, 0.55), caoba); tapa.position.set(0, 0.04, 0.275); tapa.castShadow = true; bis.add(tapa);
  const terc2 = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.01, 0.49), terc); terc2.position.set(0, -0.001, 0.275); bis.add(terc2);
  const f = fuelle(); f.scale.setScalar(0.9); f.position.set(-0.18, 0.12, 0.02); f.rotation.y = Math.PI / 2; KIT.add(f);
  const tubo = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.012, 8, 24, Math.PI * 1.6), laton); tubo.rotation.x = -Math.PI / 2; tubo.position.set(0.2, 0.13, -0.08); KIT.add(tubo);
  const p = pipa.clone(true); p.position.set(0.24, 0.14, 0.14); KIT.add(p);
  const tab = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.05, 16), new THREE.MeshStandardMaterial({ color: 0x6a4020, roughness: 0.9 })); tab.position.set(0.32, 0.14, -0.14); KIT.add(tab);
  KIT.userData.bis = bis; }
// panfleto de 1795
const PANF = lienzo(1.2, 1.6, 900); S.add(PANF.m);
function panfDib(sello, tacha) {
  const k = sello.toFixed(2) + tacha.toFixed(2); if (PANF.k === k) return; PANF.k = k; const x = PANF.x, w = 900, h = 1200; pergamino(x, w, h);
  x.fillStyle = '#2a1a0c'; x.textAlign = 'center'; x.font = `700 46px Georgia, serif`; x.fillText('REPORTS', w / 2, 120); x.font = `italic 34px Georgia, serif`;
  ['of the', 'HUMANE SOCIETY,', 'Instituted in the Year 1774,', 'for the Recovery of Persons', 'apparently Drowned.'].forEach((s, i) => x.fillText(s, w / 2, 190 + i * 56));
  x.font = `700 60px Georgia, serif`; x.fillText('LONDON', w / 2, 560); x.font = `700 74px Georgia, serif`; x.fillText('M.DCC.XCV', w / 2, 650);
  x.strokeStyle = '#2a1a0c'; x.lineWidth = 3; x.beginPath(); x.moveTo(140, 700); x.lineTo(760, 700); x.stroke();
  for (let i = 0; i < 6; i++) { x.fillStyle = 'rgba(42,26,12,0.55)'; x.fillRect(160, 760 + i * 52, 580 - hash(i) * 120, 14); }
  if (sello > 0) { x.save(); x.translate(w / 2, 880); x.rotate(-0.18); x.scale(lerp(2.2, 1, sello), lerp(2.2, 1, sello)); x.globalAlpha = Math.min(1, sello * 1.5);
    x.strokeStyle = '#1a6a2a'; x.lineWidth = 12; x.strokeRect(-330, -70, 660, 140); x.fillStyle = '#1a6a2a'; x.font = `900 92px ${FONT}`; x.fillText('EFICACÍSIMO', 0, 34); x.restore(); }
  if (tacha > 0) { x.strokeStyle = '#e01a1a'; x.lineWidth = 34; x.lineCap = 'round'; x.beginPath(); x.moveTo(90, 90); x.lineTo(lerp(90, 810, Math.min(1, tacha * 2)), lerp(90, 1110, Math.min(1, tacha * 2))); x.stroke();
    if (tacha > 0.5) { x.beginPath(); x.moveTo(810, 90); x.lineTo(lerp(810, 90, (tacha - 0.5) * 2), lerp(90, 1110, (tacha - 0.5) * 2)); x.stroke(); } }
  PANF.t.needsUpdate = true;
}
const JT = new THREE.Group(); JT.position.set(-0.6, 0, 1.6); JT.rotation.y = 1.25; G.tam.add(JT);
const tumbado = () => { JT.add(J.root); J.root.position.set(0, 0.78, -0.85); J.root.rotation.set(Math.PI / 2, 0, 0); };
// junto a la camilla: lado lejano (+p) para el médico; el fuelle apunta a la cadera
const DOCPOS = V3(-0.33, 0, 0.79), DOCROT = -0.32, FUEPOS = V3(-0.46, 0.95, 1.17);
function goteo(t, centro, n = 16) { for (let i = 0; i < n; i++) { const g = GOTAS[i]; const f = (t * 1.3 + hash(i)) % 1; g.visible = true; g.position.set(centro.x + (hash(i + 3) - 0.5) * 0.5, centro.y - f * 1.2 + 0.3, centro.z + (hash(i + 7) - 0.5) * 0.3); } }
function bombea(F, t, vel = 5) { const k = (Math.sin(t * vel) + 1) / 2; F.userData.bis.rotation.x = -k * 0.45; F.userData.cuero.scale.y = 1 + k * 3.5; F.userData.cuero.position.y = 0.05 + k * 0.09; return k; }
function boquilla(F) { const v = V3(0, 0.02, 0.29); return F.localToWorld(v); }
const SIERRA = new THREE.Group(); { const hoja = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.12, 0.005), new THREE.MeshStandardMaterial({ color: 0xc8ccd4, metalness: 1, roughness: 0.25 })); hoja.position.x = 0.3; SIERRA.add(hoja);
  for (let i = 0; i < 14; i++) { const d = new THREE.Mesh(new THREE.ConeGeometry(0.012, 0.03, 3), hoja.material); d.position.set(0.08 + i * 0.033, -0.07, 0); d.rotation.z = Math.PI; SIERRA.add(d); }
  const mango = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.13, 0.03), madera); SIERRA.add(mango); DOC.bD.mano.add(SIERRA); SIERRA.rotation.set(0, 0, -Math.PI / 2); SIERRA.visible = false; }
  const NOCHE_E = { env: 'cobblestone_street_night', envI: 0.22, fondo: 0x0b1424, niebla: [0x0c1626, 4, 60], exp: 1.15, bloom: 0.3, relleno: 2.2 };
  set('tam', G.tam, NOCHE_E); set('fach', G.fach, NOCHE_E);
  set('blanco', G.blanco, { env: 'fireplace', envI: 0.9, fondo: 0xf2f0ec, exp: 0.95, bloom: 0.22 });
  set('mesa', G.mesa, { env: 'fireplace', envI: 0.5, fondo: 0x0b1424, exp: 1.0, bloom: 0.22 });
  set('ofi', G.ofi, { env: 'fireplace', envI: 0.9, fondo: 0xdfe6ee, exp: 1.0, bloom: 0.22 });
  reparto(DOC, JEFE);
  alReiniciar(() => { NUBE.visible = false; GOTAS.forEach(g => g.visible = false); GAV.forEach(g => g.visible = false); F1.visible = pipa.visible = KIT.visible = PANF.m.visible = false; SIERRA.visible = false; });
  const animaTam = tb => { G.luces.forEach((l, i) => l.intensity = 7 * (1 + Math.sin(tb * 13 + i * 2) * 0.04 + Math.sin(tb * 29 + i) * 0.03));
    G.reflejos.forEach(m => { m.scale.x = 1 + Math.sin(tb * 3 + m.userData.f) * 0.35; m.material.opacity = 0.4 + Math.sin(tb * 5 + m.userData.f * 2) * 0.15; }); };
  return { G, DOC, JEFE, F1, pipa, KIT, PANF, panfDib, SIERRA, NUBE, nube, GOTAS, GAV, JT, tumbado, DOCPOS, DOCROT, FUEPOS, goteo, bombea, boquilla, animaTam, fuelle };
}
