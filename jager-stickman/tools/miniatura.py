"""Miniaturas del vídeo 1 (1280x720). Genera 3 variantes A/B/C."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import glow, stamp, text_center, vignette  # noqa: E402

W, H = 1920, 1080          # se dibuja a 1080p y se guarda a 1280x720
OUT = os.path.join(os.path.dirname(__file__), "..", "salida")
RED = (0.92, 0.12, 0.15)
YEL = (1.0, 0.86, 0.15)


def big_text(ctx, s, x, y, size, color, rot=-4, outline=26):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot))
    text_center(ctx, s, 0, 0, size, (0, 0, 0), "Inter Display", outline=outline + 14, alpha=0.35)
    text_center(ctx, s, 0, 0, size, color, "Inter Display", outline=outline)
    ctx.restore()


def arrow(ctx, x0, y0, x1, y1, col=RED):
    ctx.move_to(x0, y0); ctx.curve_to(x0, y1, (x0 + x1) / 2, y1, x1, y1)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(46); ctx.stroke()
    ctx.move_to(x0, y0); ctx.curve_to(x0, y1, (x0 + x1) / 2, y1, x1, y1)
    ctx.set_source_rgb(*col); ctx.set_line_width(28); ctx.stroke()
    a = math.atan2(0, x1 - (x0 + x1) / 2)
    for d in (-1, 1):
        ctx.move_to(x1, y1); ctx.line_to(x1 - 70 * math.cos(a) + d * 50 * math.sin(a), y1 - 70 * math.sin(a) - d * 50)
    ctx.set_source_rgb(*col); ctx.set_line_width(28); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def jager_face(ctx, x, ground, scale, expr="flipando", name="flipando"):
    draw_jager(ctx, pose(name, Pose(x=x, ground=ground, scale=scale), expr=expr))


def save(surf, name):
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720)
    c = cairo.Context(small)
    c.scale(1280 / W, 720 / H)
    c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BEST)
    c.paint()
    path = os.path.join(OUT, name)
    small.write_to_png(path)
    print(path)


# --- A: «NO NACIÓ EL 25» -----------------------------------------------------
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
F.fondo_oscuro(ctx, 1.0, 1.0)
glow(ctx, 1350, 520, 700, (1, 0.25, 0.15), 0.35)
F.calendar(ctx, 1330, 560, 1.25, 0.0, 1.0, 1.0)
jager_face(ctx, 470, 1420, 3.2, "flipando", "sorpresa")
big_text(ctx, "NO NACIÓ", 1330, 130, 150, YEL, -5)
big_text(ctx, "EL 25", 1520, 960, 170, (1, 1, 1), -6)
vignette(ctx, W, H, 0.55)
save(s, "miniatura_A.png")

# --- B: «TE MINTIERON» con el gato gigante -----------------------------------
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
F.islandia(ctx, 1.0, 1.0, 1.0, 0, 1.25, -0.8)
ctx.set_source_rgba(0.04, 0.05, 0.2, 0.35); ctx.paint()
jager_face(ctx, 420, 1420, 3.2, "asustado", "miedo")
big_text(ctx, "TE MINTIERON", 960, 140, 170, YEL, -4)
stamp(ctx, "SE COME A LA GENTE", 1330, 930, 1.0, 64, RED, -6)
vignette(ctx, W, H, 0.5)
save(s, "miniatura_B.png")

# --- C: Papá Noel = esqueleto, «ROBADO» --------------------------------------
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
F.escenario_rojo(ctx, 1.0)
ctx.save()
ctx.rectangle(1300, 0, 700, H); ctx.clip()
ctx.set_source_rgba(0.1, 0.9, 0.6, 0.25); ctx.paint()
draw_extra(ctx, pose("saludo", Pose(x=1300, ground=1250, scale=3.2, expr="feliz")), "esqueleto")
ctx.restore()
ctx.save()
ctx.rectangle(0, 0, 1300, H); ctx.clip()
draw_extra(ctx, pose("saludo", Pose(x=1300, ground=1250, scale=3.2, expr="feliz")), "santa")
ctx.restore()
ctx.move_to(1300, 0); ctx.line_to(1300, H); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(14); ctx.stroke()
jager_face(ctx, 380, 1380, 3.0, "flipando", "sorpresa")
big_text(ctx, "SUS HUESOS", 1300, 140, 140, YEL, -4)
stamp(ctx, "ROBADOS", 1400, 900, 1.0, 120, RED, -8)
vignette(ctx, W, H, 0.45)
save(s, "miniatura_C.png")
