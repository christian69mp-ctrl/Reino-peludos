# Serie «¿Te quedas o giras?» · 9 Reels de Instagram (23-31/12/2026, 19:00)

Solo Instagram (TikTok parado tras la advertencia del 17/12). En Drive: La Ruleta Caliente · Web › 03 · Reels › R01…R09.

Generar (desde la carpeta `video-codigo`, con `lib.js`, `base.css`, `render.js`, `sound2.py`):

    cp serie-te-quedas-o-giras/{reel.html,spec.js,plan.js} .
    node plan.js            # duraciones y efectos de sonido (evrN.json)
    CRF=23 PAGE="reel.html?v=1" node render.js m1.mp4 30 19.2
    DUR=19.2 python3 sound2.py s1.wav evr1.json
    ffmpeg -i m1.mp4 -i s1.wav -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 160k -shortest ruleta_r01.mp4
