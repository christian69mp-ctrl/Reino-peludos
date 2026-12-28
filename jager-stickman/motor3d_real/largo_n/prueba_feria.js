// Vista previa del set D2 (sin voz).
import { POSES, carga, V3, J, plano, arranca } from '../largo_m/comun.js';
import { FER_HDRIS, FER_MODELOS, FER_X, montaFeria } from './set_feria.js';
await carga({ hdris: FER_HDRIS, modelos: FER_MODELOS });
const { VEN, SERP } = montaFeria(); const X = FER_X;
const gente = t => { VEN.root.visible = true; VEN.root.position.set(X - 0.6, 0.45, -0.3); VEN.root.rotation.y = 0.2; VEN.aplica({ brazoD: [1.2, 0.4], frenteD: 0.6, brazoI: [0.4, 1.2], frenteI: 0.9, expr: 'feliz' }, t);
  SERP.position.set(-0.9, 2.05, 0.1); SERP.rotation.z = -1.3;
  J.root.visible = true; J.root.position.set(X + 0.9, 0, 1.5); J.root.rotation.y = -2.6; J.aplica({ ...POSES.brazosArriba }, t); };
plano(0, 2, { set: 'feria', pone: gente, cam: u => ({ p: V3(X + 0.5, 1.6, 5.2), t: V3(X, 1.3, -0.6), fov: 42 }) });
plano(2, 4, { set: 'feria', pone: gente, cam: u => ({ p: V3(X - 0.2, 1.8, 1.8), t: V3(X - 0.6, 1.7, -0.3), fov: 32 }) });
arranca({ V: { W: [], fin: 4 }, duracion: 4 });
