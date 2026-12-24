"""Miniaturas del vídeo 8 «Prehistoria» según ESTILO.md (D-044), sin Jager.
A · CARA: mamut furioso enorme, cargando de frente en la ventisca, con «FRÍO BRUTAL» (literal del vídeo; Muse 24-12: fuera «-20 °C», el vídeo no da cifra).
C · CÁMARA: interior de cueva a oscuras con la luz de una lámpara de piedra, bisontes y una mano pintada
    rodeada con círculo rojo, grano, marco amarillo y «¿QUIÉN FUE?».
Uso: python3 tools/miniatura8_3.py -> salida/v8_miniatura_A2.png, salida/v8_miniatura_C.png
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import v8 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080


def grano(ctx, n=60000, a=0.06):
    random.seed(8)
    for _ in range(n):
        v = random.random(); ctx.rectangle(random.random() * W, random.random() * H, 2, 2)
        ctx.set_source_rgba(v, v, v, a); ctx.fill()


# ---------------- A · mamut furioso
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.tundra(ctx, 0.0, snow=1.0)
ctx.set_source_rgba(0.75, 0.85, 1.0, 0.25); ctx.paint()
V.mammoth(ctx, 1080, 1180, 1.75, 0.3, 1, 0.0, 1.0)
V._snowfall(ctx, 1.3, n=220, alpha=0.95)
big_text(ctx, "FRÍO BRUTAL", 660, 220, 165, (1, 1, 1), -5)
vignette(ctx, W, H, 0.5)
save(s, "v8_miniatura_A2.png")

# ---------------- C · cueva «captada por cámara»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.cueva_interior(ctx, 0.0, light=1.0, lamp_x=1150, lamp_y=760, paintings=1.0, hands=0.0)
V.stone_lamp(ctx, 1150, 800, 1.2, 0.0, True)
glow(ctx, 1200, 650, 420, (1, 0.7, 0.3), 0.35)
for _ in range(2):
    V.hand_stencil(ctx, 1380, 560, 1.6, 1.0, 0.15, (0.80, 0.12, 0.06))
g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.95)
g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.75); ctx.set_source(g); ctx.paint()
grano(ctx)
ctx.save(); ctx.translate(1380, 545); ctx.rotate(-0.1)
for k, (rx, ry) in enumerate(((175, 190), (183, 183))):
    ctx.save(); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0.15 + k * 0.4, 2 * math.pi + 0.35 + k * 0.4); ctx.restore()
    ctx.set_source_rgb(0.95, 0.05, 0.05); ctx.set_line_width(14 - k * 4); ctx.stroke()
ctx.restore()
big_text(ctx, "¿QUIÉN FUE?", 640, 160, 150, YEL, -4)
ctx.rectangle(14, 14, W - 28, H - 28); ctx.set_source_rgb(*YEL); ctx.set_line_width(28); ctx.stroke()
save(s, "v8_miniatura_C.png")
