"""Miniatura definitiva del vídeo 4 (Edad Media), versión optimizada para el clic:
«TU CAMA» → colchón de paja pegado a las cacas de la vaca; Jager verde, con arcadas."""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager import v10 as V10  # noqa: E402
from jager.fx import glow, rounded, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
INK = (0.1, 0.1, 0.11)


def o(ctx, w=5):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def fly(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.translate(d * 11, -12); ctx.rotate(d * 0.5); ctx.scale(13, 20); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.88, 0.95, 1.0, 0.9); ctx.fill_preserve(); o(ctx, 2.5)
    ctx.arc(0, 0, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def bed(ctx, x, ground, w, h):
    """Colchón de paja con manta remendada y almohada de paja: que se lea «cama» al instante."""
    rnd = random.Random(5)
    rounded(ctx, x - w / 2, ground - h, w, h, 30); ctx.set_source_rgb(*V.STRAW); ctx.fill_preserve(); o(ctx, 6)
    for _ in range(60):
        sx, sy = x + rnd.uniform(-w / 2 + 12, w / 2 - 12), ground - rnd.uniform(8, h - 8)
        a = rnd.uniform(-0.7, 0.7)
        ctx.move_to(sx, sy); ctx.line_to(sx + 30 * math.cos(a), sy + 30 * math.sin(a))
        ctx.set_source_rgb(0.72, 0.55, 0.20); ctx.set_line_width(3); ctx.stroke()
    for k in range(9):                                       # pajas sueltas por fuera
        a = rnd.uniform(0, math.pi)
        px = x + rnd.choice((-1, 1)) * (w / 2 + rnd.uniform(-10, 30))
        ctx.move_to(px, ground - rnd.uniform(10, h)); ctx.line_to(px + 34 * math.cos(a), ground - rnd.uniform(10, h) - 20 * math.sin(a))
        ctx.set_source_rgb(0.85, 0.68, 0.28); ctx.set_line_width(4); ctx.stroke()
    # manta marrón remendada sobre la mitad derecha
    ctx.move_to(x - w * 0.12, ground - h - 6); ctx.curve_to(x + w * 0.1, ground - h - 26, x + w * 0.35, ground - h - 10, x + w / 2 + 6, ground - h + 4)
    ctx.line_to(x + w / 2 + 14, ground - 10); ctx.line_to(x - w * 0.12 - 10, ground - 14); ctx.close_path()
    ctx.set_source_rgb(0.52, 0.36, 0.24); ctx.fill_preserve(); o(ctx, 6)
    for (px, py, c) in ((x + w * 0.05, ground - h * 0.55, (0.38, 0.45, 0.30)), (x + w * 0.3, ground - h * 0.35, (0.62, 0.30, 0.22))):
        ctx.rectangle(px, py, 70, 48); ctx.set_source_rgb(*c); ctx.fill_preserve(); o(ctx, 3)
        for i in range(5):
            ctx.move_to(px + 6 + i * 14, py - 4); ctx.line_to(px + 6 + i * 14, py + 4); o(ctx, 2)
    # almohada (un saco de paja)
    rounded(ctx, x - w / 2 + 24, ground - h - 50, 190, 80, 36); ctx.set_source_rgb(0.86, 0.80, 0.62); ctx.fill_preserve(); o(ctx, 6)
    for k in range(4):
        sx = x - w / 2 + 50 + k * 40
        ctx.move_to(sx, ground - h - 52); ctx.line_to(sx + 8, ground - h - 74); ctx.set_source_rgb(0.85, 0.68, 0.28); ctx.set_line_width(4); ctx.stroke()


s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.choza(ctx, 1.0, 0.55, 0.0, fire_x=2600)
glow(ctx, 1150, 900, 620, (1.0, 0.80, 0.45), 0.55)                  # foco cálido sobre la «cama»
glow(ctx, 470, 520, 520, (0.75, 1.0, 0.55), 0.25)                   # halo verdoso detrás de Jager

# vaca grande metida en la escena, con la cabeza encima de la cama
V.cow(ctx, 2010, 1010, 2.7, 1.0, -1)
bed(ctx, 1060, 1045, 640, 120)
# caca enorme pegada al borde de la cama + otra pequeña
V10.poo(ctx, 1450, 1050, 2.3, 1.3, False)
V10.poo(ctx, 1600, 1072, 1.1, 1.3, False)
for k, x in enumerate((1330, 1420, 1510)):                          # olor: ondas gruesas que van hacia Jager
    for j in range(3):
        yy = 900 - j * 95
        xx = x - j * 70
        ctx.move_to(xx, yy); ctx.curve_to(xx - 40, yy - 30, xx + 30, yy - 60, xx - 10, yy - 92)
        ctx.set_source_rgba(0.45, 0.85, 0.15, 0.95 - j * 0.25); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
rnd = random.Random(9)
for (fx, fy) in ((1330, 940), (1560, 900), (1470, 800), (1250, 820)):
    fly(ctx, fx, fy, 1.4, rnd.uniform(-0.7, 0.7))

# Jager: ojos como platos, mano tapando la boca, mitad inferior de la cara verde
base = Pose(x=470, ground=1520, scale=3.9, expr="flipando")
jp = pose("shh", base, expr="flipando").copy(hand_r="abierta")
draw_jager(ctx, jp)
hx, hy = world_joints(jp)["head"]
R = 40 * 3.9
ctx.save(); ctx.arc(hx, hy, R - 8, 0, 2 * math.pi); ctx.clip()
g = cairo.LinearGradient(0, hy + R * 0.18, 0, hy + R)
g.add_color_stop_rgba(0.0, 0.55, 0.90, 0.25, 0.0); g.add_color_stop_rgba(1.0, 0.50, 0.88, 0.22, 0.85)
ctx.set_source(g); ctx.paint()
ctx.restore()
for d in (-1, 1):                                                   # mejillas hinchadas
    ctx.save(); ctx.translate(hx + d * R * 0.6, hy + R * 0.42); ctx.scale(R * 0.22, R * 0.17); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.42, 0.80, 0.18, 0.9); ctx.fill()

big_text(ctx, "TU CAMA", 1270, 175, 240, YEL, -5, 32)
for col, w in (((1, 1, 1), 60), (RED, 36)):                         # flecha corta y gorda hacia la almohada
    ctx.move_to(1000, 330); ctx.curve_to(960, 520, 900, 640, 860, 800)
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    ctx.move_to(790, 730); ctx.line_to(860, 820); ctx.line_to(935, 745); ctx.stroke()
vignette(ctx, W, H, 0.45)
save(s, "v4_miniatura_def.png")
