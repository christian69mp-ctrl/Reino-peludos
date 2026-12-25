# Motor 3D REAL (three.js) para los largos de Jager

Reutiliza la voz y el audio ya mezclados de cada vídeo. Solo rehace la imagen, en 3D de verdad: modelos, luces y sombras suaves, niebla, profundidad de campo (bokeh) y bloom. La cámara cambia de toma cada 2-5 s y no se mete en la geometría. Jager tiene articulaciones, cara expresiva y la boca sincronizada con la voz.

1. `npm i` en esta carpeta (three@0.170.0). Para servirla: `python3 -m http.server 8765`.
2. Línea de tiempo del vídeo existente: `python3 extrae.py <N> v<N>m3 > guiones/v<N>_linea.json`, desde la raíz del repo. Saca escenas, textos con su segundo, HUD y re-ganchos.
3. Boca: `python3 envolvente.py <N>` genera `guiones/v<N>_env.json`.
4. Dirección: `guiones/dirige_v<N>.py` genera `guiones/v<N>_dirige.json`, con el lugar, Jager, su paseo y el atrezo de cada escena. El mundo va en `mundos/<mundo>.js`.
5. Vista previa: `PAGE=escena.html Q="?v=8&b=b01" TS=3,10 node prev.js`. Render de un bloque: `node render.js 8 b01 salida.mp4`.
6. Montaje: `python3 monta.py <N>` pone a cada bloque el audio del MP4 MOTOR3D, une los bloques y aplica loudnorm −14 LUFS, pico ≤ −1,5 dBTP, LUT y grano (tools/largo3d.final).
