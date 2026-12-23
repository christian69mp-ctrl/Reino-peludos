"""Miniaturas del vídeo 7 «Piratas» según ESTILO.md (D-044), sin Jager.
A · CARA: Barbanegra enorme entre humo, con mechas encendidas bajo el sombrero, ojos que brillan, «PURO TEATRO».
C · CÁMARA: isla de noche, cofre ABIERTO y VACÍO, pequeño, con círculo rojo, marco amarillo, grano y «¿Y EL ORO?».
Uso: python3 tools/miniatura7_3.py [isla.png]  -> salida/v7_miniatura_A2.png, salida/v7_miniatura_C.png
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import v7 as V  # noqa: E402
from jager import props as P  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from jager.rig import world_joints  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080


def grano(ctx, n=60000, a=0.06):
    random.seed(7)
    for _ in range(n):
        v = random.random(); ctx.rectangle(random.random() * W, random.random() * H, 2, 2)
        ctx.set_source_rgba(v, v, v, a); ctx.fill()


# ---------------- A · Barbanegra
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.cubierta(ctx, 0.0, night=True)
ctx.set_source_rgba(0.25, 0.04, 0.0, 0.55); ctx.paint()
glow(ctx, 1350, 520, 800, (1, 0.45, 0.1), 0.55)
p = V.pirate(ctx, 1350, 2150, 0.0, 6.0, -1, "enfadado", None, "amo", beard=(0.06, 0.06, 0.07), braids=True)
hx, hy = world_joints(p)["head"]
for k in range(4):                                        # mechas encendidas bajo el sombrero
    fx = hx - 260 + k * 170
    P.smoke(ctx, fx, hy - 330, 1.0 + k, 1.6, k)
    glow(ctx, fx, hy - 250, 70, (1, 0.55, 0.1), 0.9)
    ctx.arc(fx, hy - 250, 14, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.75, 0.2); ctx.fill()
for ex in (hx - 143, hx):                                   # ojos que brillan
    glow(ctx, ex, hy - 3, 55, (1, 0.35, 0.05), 0.9)
big_text(ctx, "PURO", 430, 330, 200, YEL, -5)
big_text(ctx, "TEATRO", 470, 780, 200, (1, 1, 1), -5)
vignette(ctx, W, H, 0.55)
save(s, "v7_miniatura_A2.png")

# ---------------- C · cofre vacío en la isla (escena 3D three.js: tools/miniatura7_C_isla.html), «captado por cámara»
if len(sys.argv) > 1:
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    ctx.set_source_surface(cairo.ImageSurface.create_from_png(sys.argv[1]), 0, 0); ctx.paint()
    ctx.set_source_rgba(0.02, 0.05, 0.12, 0.30); ctx.paint()
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.95)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.7); ctx.set_source(g); ctx.paint()
    grano(ctx)
    ctx.save(); ctx.translate(990, 470); ctx.rotate(-0.1)
    for k, (rx, ry) in enumerate(((250, 245), (258, 238))):
        ctx.save(); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0.15 + k * 0.4, 2 * math.pi + 0.35 + k * 0.4); ctx.restore()
        ctx.set_source_rgb(0.95, 0.05, 0.05); ctx.set_line_width(14 - k * 4); ctx.stroke()
    ctx.restore()
    big_text(ctx, "¿Y EL ORO?", 600, 150, 150, YEL, -4)
    ctx.rectangle(14, 14, W - 28, H - 28); ctx.set_source_rgb(*YEL); ctx.set_line_width(28); ctx.stroke()
    save(s, "v7_miniatura_C.png")
