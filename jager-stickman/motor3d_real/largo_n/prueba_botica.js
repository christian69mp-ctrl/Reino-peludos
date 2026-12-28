// Vista previa del set D1 (sin voz): plano general, plano del frasco (cara delantera) y plano de la trasera («Bayer»).
import { POSES, cam, carga, V3, lerp, J, plano, arranca } from '../largo_m/comun.js';
import { BOT_HDRIS, BOT_MODELOS, BOT_X, montaBotica } from './set_botica.js';
await carga({ hdris: BOT_HDRIS, modelos: BOT_MODELOS });
const { F, BOT } = montaBotica();
const X = BOT_X;
const gente = t => { J.root.visible = true; J.root.position.set(X - 0.5, 0, 0.95); J.root.rotation.y = Math.PI; J.aplica({ ...POSES.normal, expr: 'feliz' }, t);
  BOT.root.visible = true; BOT.root.position.set(X + 0.3, 0, -0.75); BOT.root.rotation.y = 0; BOT.aplica({ brazoD: [0.5, 1.0], frenteD: 0.9, expr: 'normal' }, t); };
plano(0, 2, { set: 'botica', pone: (t) => { gente(t); F.rotation.y = 0; }, cam: u => ({ p: V3(X + 1.6, 1.7, 3.6), t: V3(X, 1.1, 0), fov: 40 }) });
plano(2, 4, { set: 'botica', pone: (t) => { F.rotation.y = 0; }, cam: u => ({ p: V3(X + 0.35, 1.32, 1.35), t: V3(X + 0.15, 1.24, 0.15), fov: 28 }) });
plano(4, 6, { set: 'botica', pone: (t) => { F.rotation.y = Math.PI; }, cam: u => ({ p: V3(X + 0.35, 1.32, 1.35), t: V3(X + 0.15, 1.24, 0.15), fov: 28 }) });
arranca({ V: { W: [], fin: 6 }, duracion: 6 });
