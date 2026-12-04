"""Miniaturas v2 pensadas para «Sugeridos» (se ven diminutas): cara de Jager ENORME con emoción extrema,
UN objeto grande, fondo de color vivo y ≤3 palabras. Genera A/B para «Probar y comparar».

Uso: python3 tools/miniatura_pro.py
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v4 as V4, v5 as V5  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import rounded, text_center  # noqa: E402
from miniatura import save  # noqa: E402

W, H = 1920, 1080
INK = (0.06, 0.06, 0.07)
YEL = (1.0, 0.88, 0.10)
RED = (0.93, 0.10, 0.12)


def bg(ctx, c0, c1, rays=True):
    g = cairo.RadialGradient(W * 0.32, H * 0.55, 80, W * 0.5, H * 0.5, W * 0.75)
    g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.set_source(g); ctx.paint()
    if rays:
        ctx.save(); ctx.translate(W * 0.32, H * 0.55)
        for k in range(18):
            ctx.rotate(math.pi / 9)
            ctx.move_to(0, 0); ctx.arc(0, 0, 2200, -0.06, 0.06); ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
        ctx.restore()


def big_text(ctx, s, x, y, size, col, rot=-4):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot))
    text_center(ctx, s, 8, 10, size, (0, 0, 0), "Inter Display", outline=size * 0.28, alpha=0.45)
    text_center(ctx, s, 0, 0, size, col, "Inter Display", outline=size * 0.22, outline_color=INK)
    ctx.restore()


def huge_jager(ctx, x, name, expr, scale=5.2, head_y=430, **kw):
    """Jager enorme: se coloca para que la cabeza quede en (x, head_y); el cuerpo sale por abajo."""
    p = pose(name, Pose(x=x, ground=0, scale=scale, **kw), expr=expr)
    hy = world_joints(p)["head"][1]
    p = p.copy(ground=head_y - hy)
    draw_jager(ctx, p)
    return p


def sweat(ctx, x, y, s=1.0):
    ctx.move_to(x, y - 40 * s); ctx.curve_to(x + 28 * s, y, x + 22 * s, y + 28 * s, x, y + 28 * s)
    ctx.curve_to(x - 22 * s, y + 28 * s, x - 28 * s, y, x, y - 40 * s)
    ctx.set_source_rgb(0.55, 0.85, 1.0); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def stink_lines(ctx, x, y, n=3, s=1.0, col=(0.35, 0.85, 0.15)):
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * 70 * s
        ctx.move_to(xx, y); ctx.curve_to(xx - 40 * s, y - 40 * s, xx + 40 * s, y - 80 * s, xx, y - 130 * s)
        ctx.set_source_rgb(*INK); ctx.set_line_width(30 * s); ctx.set_line_cap(1); ctx.stroke_preserve()
        ctx.set_source_rgb(*col); ctx.set_line_width(18 * s); ctx.stroke()


def flies(ctx, pts, s=1.0):
    for (x, y) in pts:
        for d in (-1, 1):
            ctx.save(); ctx.translate(x + d * 14 * s, y - 16 * s); ctx.rotate(d * 0.5); ctx.scale(17 * s, 26 * s)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.9, 0.96, 1, 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(x, y, 15 * s, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()


def sponge(ctx, x, y, s, ang, stick=430):
    """Tersorium: palo largo con esponja (cuadrada, con poros) arriba. (x, y) = centro de la esponja."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-14, 60, 28, stick); ctx.set_source_rgb(0.55, 0.36, 0.20); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    rounded(ctx, -110, -90, 220, 170, 40); ctx.set_source_rgb(0.98, 0.86, 0.32); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    rnd = random.Random(3)
    for _ in range(22):
        ctx.save(); ctx.translate(rnd.uniform(-90, 90), rnd.uniform(-70, 60)); ctx.scale(1, 0.7)
        ctx.arc(0, 0, rnd.uniform(5, 11), 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(0.82, 0.66, 0.22); ctx.fill()
    for (px, py, r) in ((-45, -20, 30), (40, -45, 24), (30, 35, 20)):
        ctx.arc(px, py, r, 0, 2 * math.pi); ctx.set_source_rgb(0.45, 0.28, 0.10); ctx.fill()
    for dx in (-60, 10, 70):
        ctx.move_to(dx, 78); ctx.curve_to(dx - 14, 110, dx + 14, 110, dx, 136); ctx.curve_to(dx - 18, 122, dx - 12, 95, dx, 78)
        ctx.set_source_rgb(0.45, 0.28, 0.10); ctx.fill()
    ctx.restore()


def mobile_check(path_a, path_b, out):
    """Comparativa a tamaño de «Sugeridos» (168 px de ancho) y de inicio móvil (360 px)."""
    a = cairo.ImageSurface.create_from_png(path_a); b = cairo.ImageSurface.create_from_png(path_b)
    o = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1000, 330); c = cairo.Context(o); c.set_source_rgb(0.1, 0.1, 0.1); c.paint()
    for i, im in enumerate((a, b)):
        for j, w in enumerate((360, 168)):
            c.save(); c.translate(10 + i * 500 + j * 370, 10); c.scale(w / im.get_width(), w / im.get_width())
            c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    o.write_to_png(out)


# ---------------------------------------------------------------- VÍDEO 5 · ROMA (hoy)
# A: esponja gigante pegada a la cara + «¿TE LIMPIABAS CON ESTO?»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
bg(ctx, (1.0, 0.78, 0.20), (0.90, 0.35, 0.05))
p = huge_jager(ctx, 520, "miedo", "flipando", 5.0, 480)
hx, hy = world_joints(p)["head"]
sweat(ctx, hx - 250, hy - 120, 1.6); sweat(ctx, hx + 260, hy - 150, 1.3)
sponge(ctx, 1200, 520, 2.0, 0.42, 520)
flies(ctx, [(1010, 250), (1400, 330), (1210, 160)], 1.4)
stink_lines(ctx, 1170, 330, 3, 1.0)
big_text(ctx, "¿TE LIMPIABAS", 1380, 110, 110, (1, 1, 1))
big_text(ctx, "CON ESTO?", 1480, 960, 140, YEL)
save(s, "v5_mini_A.png")

# B: «COMPARTIDA» + Jager horrorizado + esponja + 3 romanos sonriendo detrás
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
bg(ctx, (0.35, 0.75, 1.0), (0.05, 0.25, 0.65))
for k, x in enumerate((1180, 1450, 1720)):
    rp = pose("saludo", Pose(x=x, ground=1150, scale=2.4, facing=-1), expr="feliz")
    draw_extra(ctx, rp, "romano")
p = huge_jager(ctx, 520, "flipando", "flipando", 5.0, 480)
sponge(ctx, 1000, 700, 1.7, 0.35, 500)
big_text(ctx, "COMPARTIDA", 1330, 150, 150, YEL, -5)
save(s, "v5_mini_B.png")
mobile_check("salida/v5_mini_A.png", "salida/v5_mini_B.png", "/tmp/claude-0/-home-user-Reino-peludos/39750015-3eb1-5ac5-abab-174f6a3b2238/scratchpad/mini_v5_movil.png")

# ---------------------------------------------------------------- VÍDEO 4 · EDAD MEDIA
# A: cabeza de vaca gigante pegada a Jager en la cama + «TU COMPAÑERA DE CAMA»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
bg(ctx, (0.55, 0.95, 0.35), (0.10, 0.50, 0.15))
V4.cow(ctx, 1660, 1350, 4.6, 1.0, -1)
p = huge_jager(ctx, 560, "miedo", "flipando", 5.0, 470)
hx, hy = world_joints(p)["head"]
sweat(ctx, hx - 250, hy - 120, 1.6)
stink_lines(ctx, 1150, 420, 3, 1.0)
big_text(ctx, "DORMÍAS", 1350, 120, 140, (1, 1, 1))
big_text(ctx, "CON ELLA", 1420, 960, 150, YEL)
save(s, "v4_mini_A.png")

# B: cerdo juzgado: cerdo enorme con chaqueta + «LO JUZGARON»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
bg(ctx, (1.0, 0.55, 0.70), (0.70, 0.10, 0.30))
V4.pig(ctx, 1420, 1080, 4.2, 1.0, -1, 1.0, "triste")
p = huge_jager(ctx, 470, "flipando", "flipando", 4.8, 480)
big_text(ctx, "LO JUZGARON", 1300, 140, 140, YEL, -5)
save(s, "v4_mini_B.png")
mobile_check("salida/v4_mini_A.png", "salida/v4_mini_B.png", "/tmp/claude-0/-home-user-Reino-peludos/39750015-3eb1-5ac5-abab-174f6a3b2238/scratchpad/mini_v4_movil.png")
