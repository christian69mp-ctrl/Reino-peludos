"""Demo: Jager dice el gancho del vídeo 1 con la voz de ElevenLabs."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import (Animador, Pose, VideoWriter, draw_jager, paper_background, pose,  # noqa: E402
                   shadow, text, world_joints)
from jager.voz import mouth_track  # noqa: E402

AUDIO = sys.argv[1] if len(sys.argv) > 1 else "salida/voz/gancho_manu_toma1.mp3"
OUT = sys.argv[2] if len(sys.argv) > 2 else "salida/jager_demo_voz.mp4"
FPS, GY = 30, 930
B = Pose(x=760, ground=GY, scale=2.1)

# (inicio s, pose, expresión, rótulo)
BEATS = [
    (0.0, "senalar", "picaro", "BOSTON, 1659 · MULTA POR CELEBRAR LA NAVIDAD"),
    (5.8, "miedo", "asustado", "ISLANDIA · EL GATO QUE TE COME"),
    (10.4, "flipando", "flipando", "PAPÁ NOEL · SUS HUESOS FUERON ROBADOS"),
    (17.0, "encogerse", "picaro", "PAPÁ NOEL · SUS HUESOS FUERON ROBADOS"),
    (18.0, "explicar", "neutral", ""),
    (21.9, "senalarse", "sonrisa", ""),
    (23.6, "contar", "picaro", "10 SECRETOS OSCUROS"),
    (27.4, "senalar_arriba", "picaro", "Nº 1: EL 25 DE DICIEMBRE"),
    (30.9, "chulo", "chulo", "Nº 1: EL 25 DE DICIEMBRE"),
]

track = mouth_track(AUDIO, FPS)
anim = Animador()
vw = VideoWriter(OUT, fps=FPS, audio=AUDIO)
for f in range(len(track) + 15):
    t = f / FPS
    _, name, ex, cap = [b for b in BEATS if b[0] <= t][-1]
    m = float(track[f]) if f < len(track) else 0.0
    p = anim.step(pose(name, B, expr=ex, mouth_open=m), 1 / FPS)
    ctx = vw.context()
    paper_background(ctx, vw.w, vw.h, ground_y=GY + 2)
    shadow(ctx, world_joints(p)["hip"][0], GY + 4, 125, 0.16)
    draw_jager(ctx, p)
    if cap:
        ctx.set_source_rgba(0.1, 0.1, 0.11, 0.92)
        ctx.rectangle(1110, 330, 740, 150)
        ctx.fill()
        words = cap.split(" · ")
        text(ctx, words[0], 1480, 400 if len(words) > 1 else 425, 46, color=(1, 1, 1))
        if len(words) > 1:
            text(ctx, words[1], 1480, 455, 36, color=(0.98, 0.82, 0.38),
                 weight=cairo.FONT_WEIGHT_NORMAL)
    vw.write()
vw.close()
print("ok", OUT)
