// Vuelca los metadatos de cada bloque del piloto M (planos, rótulos, palabras, huecos de voz) a salida/largo_M/meta.json
// Uso (con el servidor en :8765, desde motor3d_real/): node ../tools/meta_largo_m.js
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const out = {};
  for (let i = 0; i <= 11; i++) { const nn = String(i).padStart(2, '0'); const p = await b.newPage({ viewport: { width: 640, height: 360 } });
    await p.goto(`http://localhost:8765/largo_m.html?b=${nn}`); await p.waitForFunction(() => window.renderAt && window.ready, null, { timeout: 180000 });
    out[nn] = await p.evaluate(() => ({ d: window.duracion, off: window.offVoz, cortes: window.cortesVoz, planos: window.planosInfo, palabras: window.palabras.map(w => [w.t, +w.a.toFixed(3), +w.b.toFixed(3)]) }));
    await p.close(); console.log(nn, out[nn].d); }
  fs.writeFileSync('../salida/largo_M/meta.json', JSON.stringify(out)); await b.close(); })();
