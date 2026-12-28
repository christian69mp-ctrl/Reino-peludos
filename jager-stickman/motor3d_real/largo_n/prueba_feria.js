// Vista previa del set D2 (sin voz).
import { POSES, carga, V3, J, plano, arranca, estira, rebote, lerp, ease } from '../largo_m/comun.js';
import { FER_HDRIS, FER_MODELOS, FER_X, montaFeria } from './set_feria.js';
await carga({ hdris: FER_HDRIS, modelos: FER_MODELOS });
const { VEN, SERP } = montaFeria(); const X = FER_X;
const gente = t => { VEN.root.visible = true; VEN.root.position.set(X - 0.6, 0.45, -0.3); VEN.root.rotation.y = 0.2; VEN.aplica({ brazoD: [1.2, 0.4], frenteD: 0.6, brazoI: [0.4, 1.2], frenteI: 0.9, expr: 'feliz' }, t);
  SERP.position.set(-0.9, 2.05, 0.1); SERP.rotation.z = -1.3;
  J.root.visible = true; J.root.position.set(X + 0.9, 0, 1.5); J.root.rotation.y = -2.6; J.aplica({ ...POSES.brazosArriba }, t); };
plano(0, 2, { set: 'feria', pone: gente, cam: u => ({ p: V3(X + 0.5, 1.6, 5.2), t: V3(X, 1.3, -0.6), fov: 42 }) });
// prueba de la biblia: punch-in en 2.5, latigazo de cámara con desenfoque en 3.2-3.5, estirar/encoger de Jager en el remate
plano(2, 4, { set: 'feria', golpes: [2.5], mb: [[3.2, 3.5]], pone: (t, u) => { gente(t); estira(J, t < 3.5 ? -0.12 * ease((t - 3.3) / 0.2) : rebote(t - 3.5, 0.15)); },
  cam: (u, tb) => { const k = ease((tb - 3.2) / 0.3); return { p: V3(X + lerp(-0.2, 1.2, k), 1.8, 1.8), t: V3(X + lerp(-0.6, 0.9, k), lerp(1.7, 1.0, k), lerp(-0.3, 1.5, k)), fov: 32 }; } });
arranca({ V: { W: [], fin: 4 }, duracion: 4 });
