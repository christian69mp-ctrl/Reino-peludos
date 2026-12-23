# Motor 3D (D-ESTUDIO-047)
- Escena: `scene.html` (three.js 0.170, `npm i three@0.170.0` en esta carpeta). Necesita `screen.jpg` (captura real de la web), `logo-full.png` y `font.woff2` junto al html.
- Servir la carpeta: `python3 -m http.server 8765`.
- Vista previa: `TS=0,3,6 node prev.js` · Render a 60 fps: `node render.js raw60.mp4` (`HOOK=A|B|C`).
- Sonido: `DUR=16 python3 sound3.py s.wav ev.json`, y luego `loudnorm=I=-14:TP=-2.5` + `alimiter=limit=0.74`.
- Montaje final: `tmix=frames=2` (desenfoque de movimiento) → `fps=30` → `lut3d=lrc_marca.cube` → `noise=alls=5:allf=t`.
