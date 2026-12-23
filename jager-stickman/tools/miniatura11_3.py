"""Miniaturas del vídeo 11 «Titanic» según ESTILO.md (D-044), sin Jager.
A · CARA: el Titanic hundiéndose de noche, con las luces encendidas y la popa en el aire, y «1 DE 6»
    (hombres de tercera que sobrevivieron: uno de cada seis, dato del vídeo).
C · CÁMARA: mar negro y plano sin luna, con un iceberg casi invisible y las luces del barco al fondo;
    círculo rojo, grano, marco amarillo y «¿LO VES?».
Uso: python3 tools/miniatura11_3.py -> salida/v11_miniatura_A2.png, salida/v11_miniatura_C.png
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import v11 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080


def grano(ctx, n=60000, a=0.06):
    random.seed(11)
    for _ in range(n):
        v = random.random(); ctx.rectangle(random.random() * W, random.random() * H, 2, 2)
        ctx.set_source_rgba(v, v, v, a); ctx.fill()


def mar(ctx, y0, col=(0.02, 0.04, 0.09)):
    ctx.rectangle(0, y0, W, H - y0); ctx.set_source_rgba(*col, 1); ctx.fill()
    ctx.move_to(0, y0); ctx.line_to(W, y0); ctx.set_source_rgba(0.5, 0.6, 0.8, 0.3); ctx.set_line_width(2); ctx.stroke()


# ---------------- A · el Titanic se hunde
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.oceano_noche(ctx, 0.0)
V.titanic(ctx, 1150, 760, 1.35, 0.0, lights=1.0, smoke=False, tilt=0.38)
mar(ctx, 760)
for k in range(6):                                           # reflejos de las luces en el agua
    ctx.rectangle(820 + k * 70, 770 + k * 6, 40, 4); ctx.set_source_rgba(1, 0.85, 0.5, 0.35); ctx.fill()
big_text(ctx, "1 DE 6", 470, 300, 230, YEL, -4)
vignette(ctx, W, H, 0.5)
save(s, "v11_miniatura_A2.png")

# ---------------- C · el iceberg que nadie vio
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.set_source_rgb(0.01, 0.015, 0.035); ctx.paint()
random.seed(3)
for _ in range(400):                                          # estrellas, sin luna
    ctx.arc(random.random() * W, random.random() * 600, random.random() * 1.6, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, random.random() * 0.8); ctx.fill()
mar(ctx, 640)
V.small_ship(ctx, 380, 650, 0.35, lights=True)                # luces del barco a lo lejos
glow(ctx, 380, 630, 90, (1, 0.85, 0.5), 0.5)
ctx.push_group()
V.iceberg(ctx, 1250, 650, 1.25, 0.0, under=False)
ctx.pop_group_to_source(); ctx.paint_with_alpha(0.22)         # casi invisible en la oscuridad
ctx.set_source_rgba(0, 0, 0, 0.15); ctx.paint()
g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.95)
g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.7); ctx.set_source(g); ctx.paint()
grano(ctx)
ctx.save(); ctx.translate(1250, 520); ctx.rotate(-0.08)
for k, (rx, ry) in enumerate(((300, 210), (310, 202))):
    ctx.save(); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0.15 + k * 0.4, 2 * math.pi + 0.35 + k * 0.4); ctx.restore()
    ctx.set_source_rgb(0.95, 0.05, 0.05); ctx.set_line_width(14 - k * 4); ctx.stroke()
ctx.restore()
big_text(ctx, "¿LO VES?", 560, 200, 170, YEL, -4)
ctx.rectangle(14, 14, W - 28, H - 28); ctx.set_source_rgb(*YEL); ctx.set_line_width(28); ctx.stroke()
save(s, "v11_miniatura_C.png")
