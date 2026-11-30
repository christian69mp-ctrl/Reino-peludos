# Vídeo animado hecho con código («Gira la ruleta», 12 s, 1080×1920)

`anim.html` es la animación (función `render(t)`) y `render.js` la graba con Playwright + ffmpeg:

    node render.js lrc-ruleta.mp4 30 12

Para otro idioma o texto, cambia los textos de `anim.html` y vuelve a grabar. Sin música: se añade un sonido
en tendencia al publicar.
