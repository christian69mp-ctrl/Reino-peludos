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
