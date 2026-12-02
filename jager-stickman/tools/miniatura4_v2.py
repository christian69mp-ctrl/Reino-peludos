"""Miniatura definitiva del vídeo 4 (Edad Media): Jager con sanguijuelas + barbero + «¿Y TÚ?»."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.barberia(ctx, 1.0)
ctx.set_source_rgba(0.35, 0.02, 0.02, 0.55); ctx.paint()                 # ambiente rojo de peligro
glow(ctx, 640, 560, 760, (1.0, 0.85, 0.55), 0.55)

# barbero-cirujano que se acerca con la navaja y el cuenco de sangre
bp = pose("explicar_uno", Pose(x=1560, ground=1250, scale=2.7, facing=-1), expr="feliz")
draw_extra(ctx, bp, "carnicero")
hx, hy = world_joints(bp)["hand_r"]
V.razor(ctx, hx - 10, hy, 2.6, 200)
ctx.rectangle(1230, 860, 200, 26); ctx.set_source_rgb(*V.WOOD); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
for lx in (1250, 1395):
    ctx.rectangle(lx, 886, 18, 200); ctx.set_source_rgb(*V.WOOD); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.stroke()
ctx.save(); ctx.translate(1330, 790)
ctx.move_to(-110, 0); ctx.curve_to(-100, 90, 100, 90, 110, 0); ctx.close_path()
ctx.set_source_rgb(0.75, 0.75, 0.78); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(6); ctx.stroke()
ctx.move_to(-96, 8); ctx.curve_to(-60, 30, 60, 30, 96, 8); ctx.set_source_rgb(0.65, 0.05, 0.08); ctx.set_line_width(14); ctx.stroke()
ctx.restore()

# Jager enorme y aterrorizado, con sanguijuelas en la cara y el brazo
jp = pose("miedo", Pose(x=600, ground=1560, scale=3.9), expr="flipando")
draw_jager(ctx, jp)
jj = world_joints(jp)
fx, fy = jj["head"]
V.leech(ctx, fx - 95, fy + 70, 2.4, 0.0, -25)
V.leech(ctx, fx + 85, fy - 75, 2.0, 1.0, 35)
ex, ey = jj["elbow_r"]
V.leech(ctx, ex + 10, ey - 20, 2.2, 2.0, 70)
for k in range(4):                                                      # gotas de sudor
    a = -0.6 + k * 0.4
    dx, dy = fx + math.cos(a) * 230, fy - 120 + math.sin(a) * 60
    ctx.move_to(dx, dy - 26); ctx.curve_to(dx + 18, dy, dx + 14, dy + 18, dx, dy + 18); ctx.curve_to(dx - 14, dy + 18, dx - 18, dy, dx, dy - 26)
    ctx.set_source_rgb(0.6, 0.85, 1.0); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()

big_text(ctx, "¿Y TÚ?", 1340, 230, 270, YEL, -6, 30)
V.life_bar(ctx, 1020, 985, 640, 0.04, col=RED)
vignette(ctx, W, H, 0.55)
save(s, "v4_miniatura_def.png")
