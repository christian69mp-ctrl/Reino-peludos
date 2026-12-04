"""Portadas verticales (1080x1920) para los Shorts, mismo estilo que miniatura_pro."""
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(__file__))
import miniatura_pro as MP  # noqa: E402  (genera también las horizontales; no importa)
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v4 as V4  # noqa: E402

W, H = 1080, 1920


def save_v(s, name):
    s.write_to_png(os.path.join("salida", "shorts", name)); print(name)


def head_jager(ctx, x, head_y, name, expr, scale=4.0):
    p = pose(name, Pose(x=x, ground=0, scale=scale), expr=expr)
    p = p.copy(ground=head_y - world_joints(p)["head"][1])
    draw_jager(ctx, p)
    return p


def bgv(ctx, c0, c1):
    import math
    g = cairo.RadialGradient(W / 2, H * 0.55, 80, W / 2, H / 2, H * 0.8)
    g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(W / 2, H * 0.55)
    for k in range(18):
        ctx.rotate(math.pi / 9); ctx.move_to(0, 0); ctx.arc(0, 0, 2500, -0.06, 0.06); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
    ctx.restore()


os.makedirs("salida/shorts", exist_ok=True)
# vaca
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
bgv(c, (0.55, 0.95, 0.35), (0.10, 0.50, 0.15))
V4.cow(c, 1330, 1780, 3.6, 1.0, -1)
p = head_jager(c, 300, 1080, "miedo", "flipando", 3.9)
hx, hy = world_joints(p)["head"]
MP.sweat(c, hx - 210, hy - 110, 1.4)
MP.stink_lines(c, 820, 900, 3, 0.9)
MP.big_text(c, "DORMÍAS", W / 2, 260, 150, (1, 1, 1))
MP.big_text(c, "CON LA VACA", W / 2, 440, 130, MP.YEL)
save_v(s, "portada_s04a_vaca.png")
# esponja
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
bgv(c, (1.0, 0.78, 0.20), (0.90, 0.35, 0.05))
p = head_jager(c, 360, 1100, "miedo", "flipando", 4.2)
MP.sponge(c, 790, 1060, 1.6, 0.3, 600)
MP.flies(c, [(640, 760), (930, 800)], 1.2)
MP.big_text(c, "LA ESPONJA", W / 2, 260, 140, (1, 1, 1))
MP.big_text(c, "ERA DE TODOS", W / 2, 440, 120, MP.YEL)
save_v(s, "portada_s05a_esponja.png")
