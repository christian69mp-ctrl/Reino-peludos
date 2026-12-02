"""Miniatura definitiva del vídeo 5 (Antigua Roma): en la letrina, un romano le pasa a Jager la esponja: «TE TOCA»."""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, reach, world_joints  # noqa: E402
from jager import v5 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
INK = (0.1, 0.1, 0.11)
BENCH = 790


def o(ctx, w=5):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def fly(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.translate(d * 11, -12); ctx.rotate(d * 0.5); ctx.scale(13, 20); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.88, 0.95, 1.0, 0.9); ctx.fill_preserve(); o(ctx, 2.5)
    ctx.arc(0, 0, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def dirty_sponge(ctx, x, y, s, ang, stick=200):
    """Tersorium: palo con esponja usada (manchas marrones y gotas)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-8, 0, 16, stick); ctx.set_source_rgb(0.50, 0.33, 0.18); ctx.fill_preserve(); o(ctx, 3)
    ctx.move_to(-48, -10); ctx.curve_to(-62, -70, -30, -110, 0, -108); ctx.curve_to(36, -110, 64, -66, 50, -8); ctx.curve_to(30, 10, -30, 10, -48, -10)
    ctx.set_source_rgb(0.93, 0.82, 0.42); ctx.fill_preserve(); o(ctx, 5)
    rnd = random.Random(7)
    for _ in range(14):
        ctx.arc(rnd.uniform(-36, 36), rnd.uniform(-90, -10), rnd.uniform(3, 6), 0, 2 * math.pi); ctx.set_source_rgb(0.72, 0.6, 0.3); ctx.fill()
    for (px, py, r) in ((-20, -40, 22), (18, -70, 16), (24, -22, 14)):     # manchas
        ctx.arc(px, py, r, 0, 2 * math.pi); ctx.set_source_rgba(0.42, 0.27, 0.12, 0.9); ctx.fill()
    for dx in (-30, 6, 34):                                                # gotas que caen
        ctx.move_to(dx, 0); ctx.curve_to(dx - 8, 22, dx + 8, 22, dx, 36); ctx.curve_to(dx - 10, 30, dx - 6, 10, dx, 0)
        ctx.set_source_rgb(0.42, 0.27, 0.12); ctx.fill()
    ctx.restore()


s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.letrinas(ctx, 1.0)
glow(ctx, 1000, 500, 800, (1.0, 0.9, 0.6), 0.45)

# romanos sentados (se dibujan de pie y el frontal del banco les tapa las piernas)
romano_l = pose("chulo", Pose(x=130, ground=1180, scale=2.3, facing=1), expr="feliz")
draw_extra(ctx, romano_l, "romano")
jp = pose("miedo", Pose(x=620, ground=1230, scale=3.3), expr="asco")
draw_jager(ctx, jp)
rom = Pose(x=1420, ground=1210, scale=2.9, facing=-1, expr="feliz")
tgt = (1010, 640)
rom = reach(rom, "r", tgt)
draw_extra(ctx, rom, "romano")
# frontal del banco de mármol con agujeros
ctx.rectangle(0, BENCH, W, 44); ctx.set_source_rgb(0.95, 0.94, 0.90); ctx.fill_preserve(); o(ctx, 5)
ctx.rectangle(0, BENCH + 44, W, H - BENCH - 44); ctx.set_source_rgb(0.86, 0.83, 0.76); ctx.fill_preserve(); o(ctx, 5)
for hx in (330, 1050, 1720):
    ctx.rectangle(hx - 34, BENCH + 44, 68, H); ctx.set_source_rgb(0.22, 0.17, 0.12); ctx.fill_preserve(); o(ctx, 3)
    for j in range(2):                                                       # olor saliendo de los agujeros
        xx, yy = hx + 10 * j, BENCH + 30 - j * 0
        ctx.move_to(xx, yy); ctx.curve_to(xx - 30, yy - 40, xx + 30, yy - 70, xx, yy - 110)
        ctx.set_source_rgba(0.45, 0.78, 0.2, 0.8 - j * 0.3); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()

hx, hy = world_joints(rom)["hand_r"]
jh = world_joints(jp)["head"]
fxc, fyc = jh[0], jh[1] + 30
dx, dy = fxc - hx, fyc - hy
L = math.hypot(dx, dy); dx, dy = dx / L, dy / L
a = math.atan2(dx, -dy)
SS = 1.9
R = 40 * 3.3
cx, cy = fxc - dx * (R + 140), fyc - dy * (R + 140)          # centro de la esponja, justo delante de la cara
ox, oy = cx - dx * 55 * SS, cy - dy * 55 * SS
dirty_sponge(ctx, ox, oy, SS, a, math.hypot(hx - ox, hy - oy) / SS)
ctx.arc(cx, cy, 150, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.set_line_width(14); ctx.stroke()   # círculo rojo
for (fx, fy) in ((cx - 120, cy - 150), (cx + 110, cy - 140), (cx - 150, cy + 60)):
    fly(ctx, fx, fy, 1.3, 0.4)
for d in (-1, 1):                                                            # sudor de Jager
    jh = world_joints(jp)["head"]
    x, y = jh[0] + d * 175, jh[1] - 50
    ctx.move_to(x, y - 32); ctx.curve_to(x + 22, y, x + 18, y + 22, x, y + 22); ctx.curve_to(x - 18, y + 22, x - 22, y, x, y - 32)
    ctx.set_source_rgb(0.6, 0.85, 1.0); ctx.fill_preserve(); o(ctx, 4)

big_text(ctx, "TE TOCA", 1360, 170, 230, YEL, -5, 32)
vignette(ctx, W, H, 0.45)
save(s, "v5_miniatura_def.png")
