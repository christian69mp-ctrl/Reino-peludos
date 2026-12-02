"""Miniatura definitiva del vídeo 4 (Edad Media): «TU CAMA» señalando la paja junto a la vaca y sus cacas."""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, reach, world_joints  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager import v10 as V10  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
INK = (0.1, 0.1, 0.11)


def fly(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.translate(d * 10, -10); ctx.rotate(d * 0.5)
        ctx.scale(12, 18); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.85, 0.92, 1.0, 0.85); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
    ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def arrow_down(ctx, pts, tip):
    for col, w in (((1, 1, 1), 54), (RED, 32)):
        ctx.move_to(*pts[0]); ctx.curve_to(*pts[1], *pts[2], *tip)
        ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
        ctx.move_to(tip[0] - 70, tip[1] - 70); ctx.line_to(*tip); ctx.line_to(tip[0] + 60, tip[1] - 80)
        ctx.stroke()


s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.choza(ctx, 1.0, 0.1, 0.0, fire_x=2600)
glow(ctx, 1150, 850, 700, (1.0, 0.85, 0.5), 0.4)

V.cow(ctx, 1880, 1000, 2.1, 1.0, -1)
V.straw_bed(ctx, 1000, 1050, 560, 100)
for (px, py, sc) in ((1330, 1035, 1.6), (1460, 1065, 1.0), (1250, 1075, 0.8)):
    V10.poo(ctx, px, py, sc, 1.3, False)
for k, x in enumerate((1220, 1330, 1440)):                         # olor verde subiendo de las cacas
    for j in range(3):
        yy = 900 - j * 95
        xx = x + (j % 2) * 16
        ctx.move_to(xx, yy); ctx.curve_to(xx - 34, yy - 30, xx + 34, yy - 55, xx, yy - 85)
        ctx.set_source_rgba(0.40, 0.78, 0.15, 0.95 - j * 0.28); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
rnd = random.Random(4)
for _ in range(6):
    fly(ctx, rnd.uniform(1150, 1480), rnd.uniform(680, 900), 1.2, rnd.uniform(-0.6, 0.6))

# Jager con arcadas: mano tapando la boca, otra en la tripa, cara verde
base = Pose(x=470, ground=1500, scale=3.6, expr="asco")
jj0 = world_joints(base)
hx, hy = jj0["head"]
R = 40 * 3.6
jp = pose("shh", base, expr="asco").copy(hand_r="abierta")
draw_jager(ctx, jp)
ctx.save(); ctx.arc(hx, hy, R - 7, 0, 2 * math.pi); ctx.clip()
g = cairo.LinearGradient(0, hy - R, 0, hy + R)
g.add_color_stop_rgba(0.35, 0.45, 0.8, 0.2, 0.0); g.add_color_stop_rgba(1.0, 0.45, 0.8, 0.2, 0.8)
ctx.set_source(g); ctx.paint()
ctx.restore()
draw_jager(ctx, jp.copy()) if False else None
for d in (-1, 1):                                                   # mejillas hinchadas
    ctx.save(); ctx.translate(hx + d * R * 0.62, hy + R * 0.38); ctx.scale(R * 0.24, R * 0.18)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.40, 0.72, 0.18, 0.85); ctx.fill()
for d in (-1, 1):                                                   # sudor
    x, y = hx + d * (R + 34), hy - 40
    ctx.move_to(x, y - 32); ctx.curve_to(x + 22, y, x + 18, y + 22, x, y + 22); ctx.curve_to(x - 18, y + 22, x - 22, y, x, y - 32)
    ctx.set_source_rgb(0.6, 0.85, 1.0); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()

big_text(ctx, "TU CAMA", 1250, 185, 220, YEL, -5, 30)
arrow_down(ctx, [(880, 340), (800, 560), (850, 820)], (960, 930))
vignette(ctx, W, H, 0.5)
save(s, "v4_miniatura_def.png")
