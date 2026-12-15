# Vídeo animado hecho con código («Gira la ruleta», 12 s, 1080×1920)

`anim.html` es la animación (función `render(t)`) y `render.js` la graba con Playwright + ffmpeg:

    node render.js lrc-ruleta.mp4 30 12
    PAGE=anim-en.html node render.js lrc-spin-en.mp4 30 12   (versión en inglés)

Para otro idioma o texto, cambia los textos de `anim.html` y vuelve a grabar. Sin música: se añade un sonido
en tendencia al publicar.

## Sonido
`sound.py` sintetiza la banda sonora (música electrónica 124 BPM + efectos sincronizados con la animación, sin
samples con derechos) y se une al vídeo:

    python3 sound.py banda.wav
    ffmpeg -i lrc-ruleta.mp4 -i banda.wav -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -shortest lrc-ruleta-sonido.mp4

## Vídeos 2 y 3 (comparten `lib.js` y `base.css`)
- `v2.html` · «Sin registro»: formulario que se rompe, cuenta atrás 5-4-3-2-1, Empezar → conectado, checks.
- `v3.html` · «Filtros Premium GRATIS hasta el 31/12»: calendario, filtros, amigos y llamadas.

    PAGE=v2.html node render.js v2.mp4 30 12 && python3 sound2.py b2.wav ev2.json
    ffmpeg -i v2.mp4 -i b2.wav -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -shortest lrc-sin-registro.mp4

## Vídeos 4-6
- `v4.html` · «POV: son las 2:00» (11 s) · `v5.html` · «Omegle cerró en 2023» (12 s) · `v6.html` · «¿Qué prefieres?» (13 s).
- El sonido usa la duración de la variable DUR: `DUR=13 python3 sound2.py b6.wav ev6.json`.
