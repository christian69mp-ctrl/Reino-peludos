# Motor 3D (D-ESTUDIO-047)
- Escena: `scene.html` (three.js 0.170, `npm i three@0.170.0` en esta carpeta). Necesita `screen.jpg` (captura real de la web), `logo-full.png` y `font.woff2` junto al html.
- Servir la carpeta: `python3 -m http.server 8765`.
- Vista previa: `TS=0,3,6 node prev.js` · Render a 60 fps: `node render.js raw60.mp4` (`HOOK=A|B|C`).
- Sonido: `DUR=16 python3 sound3.py s.wav ev.json`, y luego `loudnorm=I=-14:TP=-2.5` + `alimiter=limit=0.74`.
- Montaje final: `tmix=frames=2` (desenfoque de movimiento) → `fps=30` → `lut3d=lrc_marca.cube` → `noise=alls=5:allf=t`.

## Estilo «película 3D» (D-ESTUDIO-049, nota técnica de Código Mafia del 26/12)
- **Un plano por frase:** el plano ENSEÑA lo que dice la frase. Se corta en la palabra clave.
- **Ningún plano quieto más de 4 s:** la cámara siempre se mueve.
- **Guion visual en tabla:** tiempo · frase · qué se ve · movimiento de cámara · rótulo.
- **Una escena = un clip de duración exacta.** Después se concatenan los clips, se añaden los rótulos y se aplican LUT, grano y gamma alta para el móvil.
- **Cámaras que funcionan:** grúa que baja, picado rápido, travelling lateral, órbita lenta (tensión) y contrapicado final. FOV de 36 a 42.
- **Luz:** ambiente 0,2-0,6, puntuales cálidas, una fría de relleno y sombras suaves. La niebla, proporcional a la altura de la cámara.
- **Texto en objetos 3D:** 18 caracteres como máximo.
- **Antes de entregar:** hoja de contactos con 1 fotograma cada 2 s.
- **En La Ruleta Caliente:** SIN personas ni maniquíes (solo objetos y la web real en pantalla). SIN logo al principio: el cierre de marca va al final. Nada sexual ni de doble sentido.
