// Vista previa del set D3 (sin voz): plano por encima del hombro al espejo y reflejo que palidece.
import { POSES, carga, V3, J, plano, arranca } from '../largo_m/comun.js';
import { TOC_HDRIS, TOC_MODELOS, TOC_X, montaTocador } from './set_tocador.js';
await carga({ hdris: TOC_HDRIS, modelos: TOC_MODELOS });
const { REF, palideceReflejo } = montaTocador(); const X = TOC_X, ZE = -1.375, ZJ = -0.3;
const pose = { brazoD: [1.4, 1.9], frenteD: 1.2, brazoI: [0.2, 0.3], expr: 'feliz', cabezaX: 0.1 };
const gente = (t, k) => { J.root.visible = true; J.root.position.set(X, 0, ZJ); J.root.rotation.y = Math.PI; J.aplica(pose, t);
  REF.root.position.set(0, 0, 2 * ZE - ZJ); REF.root.rotation.y = 0; REF.aplica({ ...pose, expr: k > 0.5 ? 'miedo' : 'feliz' }, t); palideceReflejo(k); };
plano(0, 2, { set: 'tocador', pone: t => gente(t, 0), cam: u => ({ p: V3(X + 0.75, 1.65, 1.7), t: V3(X, 1.3, -1.3), fov: 36 }) });
plano(2, 4, { set: 'tocador', pone: (t, u) => gente(t, 1), cam: u => ({ p: V3(X - 0.55, 1.5, 0.15), t: V3(X + 0.05, 1.45, -1.4), fov: 30 }) });
arranca({ V: { W: [], fin: 4 }, duracion: 4 });
