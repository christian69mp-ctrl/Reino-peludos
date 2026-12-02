"""Miniaturas del vídeo 14 (1280x720). Idea: una escena concreta e impactante, texto corto que no repite el título."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v14 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
INK = (0.1, 0.1, 0.11)


def sweat(ctx, x, y, s=1.0):
    ctx.move_to(x, y - 32 * s); ctx.curve_to(x + 22 * s, y, x + 18 * s, y + 22 * s, x, y + 22 * s); ctx.curve_to(x - 18 * s, y + 22 * s, x - 22 * s, y, x, y - 32 * s)
    ctx.set_source_rgb(0.6, 0.85, 1.0); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


# A: bebé en jaula colgando a varios pisos + Jager asomado a la ventana de al lado, horrorizado + «¿AIRE FRESCO?»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
_grad = None
ctx.save(); ctx.translate(-380, 0); V.london_building(ctx, 1.0, cage=False); ctx.restore()
ctx.save(); ctx.translate(-380, 0)
ctx.restore()
# calle muy abajo (vértigo): asfalto, coches y gente diminutos
ctx.rectangle(800, 980, 1120, 100); ctx.set_source_rgb(0.42, 0.42, 0.45); ctx.fill()
for k, (x, c) in enumerate(((900, (0.85, 0.2, 0.2)), (1250, (0.2, 0.4, 0.8)), (1600, (0.95, 0.8, 0.2)))):
    ctx.rectangle(x, 1000, 90, 34); ctx.set_source_rgb(*c); ctx.fill()
    for dx in (14, 72):
        ctx.arc(x + dx, 1036, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
for k in range(6):
    x = 1050 + k * 140
    ctx.arc(x, 970, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(x, 976); ctx.line_to(x, 996); ctx.set_line_width(4); ctx.stroke()
glow(ctx, 1130, 560, 520, (1, 0.95, 0.75), 0.35)
ctx.save(); ctx.translate(800, 720); ctx.scale(2.1, 2.1)
V.baby_cage(ctx, 0, 0, 1.0, 1.3, True, -1)
ctx.restore()
# Jager asomado a la ventana de abajo a la izquierda
ctx.save(); ctx.rectangle(0, 0, 800, H); ctx.clip()
jp = pose("sorpresa", Pose(x=400, ground=1520, scale=3.1, facing=0), expr="flipando")
draw_jager(ctx, jp)
hx, hy = world_joints(jp)["head"]
sweat(ctx, hx - 170, hy - 60, 1.3); sweat(ctx, hx + 175, hy - 80, 1.1)
ctx.restore()
big_text(ctx, "¿AIRE FRESCO?", 1360, 150, 150, YEL, -5, 32)
vignette(ctx, W, H, 0.45)
save(s, "v14_miniatura_A.png")

# B: Jager con el casco aislador y el tubo de oxígeno + «PARA CONCENTRARSE»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.oficina_1925(ctx, 1.0)
glow(ctx, 640, 600, 600, (1, 0.9, 0.6), 0.35)
jp = pose("pulgar_arriba", Pose(x=640, ground=1480, scale=3.2), expr="feliz")
draw_jager(ctx, jp)
V.isolator(ctx, jp, 1.0, (1400, 1080))
V.oxygen_tank(ctx, 1400, 1100, 1.6)
big_text(ctx, "PARA", 1380, 150, 120, (1, 1, 1), -4)
big_text(ctx, "CONCENTRARSE", 1360, 300, 130, YEL, -5)
vignette(ctx, W, H, 0.45)
save(s, "v14_miniatura_B.png")
