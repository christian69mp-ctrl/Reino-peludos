"""Tres formatos nuevos de miniatura para «Probar y comparar» (vídeo 5, Roma).

F1 «Escena de peligro»: momento congelado justo antes del desastre, sin texto o casi.
F2 «HOY vs ROMA»: comparación en pantalla partida (verde ✓ / rojo ✗).
F3 «Primerísimo plano»: cara de Jager cortada por el borde, objeto en primer plano, fondo oscuro, flecha roja.
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(__file__))
import miniatura_pro as MP  # noqa: E402
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v5 as V5  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import glow, rounded, text_center, vignette  # noqa: E402
from miniatura import save  # noqa: E402

W, H = 1920, 1080
INK = MP.INK
RED, YEL, GREEN = (0.93, 0.10, 0.12), MP.YEL, (0.20, 0.75, 0.30)


def check_mark(ctx, x, y, r, ok):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*(GREEN if ok else RED)); ctx.fill_preserve()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(r * 0.14); ctx.stroke()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(r * 0.22); ctx.set_line_cap(1); ctx.set_line_join(1)
    if ok:
        ctx.move_to(x - r * 0.45, y); ctx.line_to(x - r * 0.1, y + r * 0.38); ctx.line_to(x + r * 0.5, y - r * 0.38)
    else:
        ctx.move_to(x - r * 0.4, y - r * 0.4); ctx.line_to(x + r * 0.4, y + r * 0.4)
        ctx.move_to(x + r * 0.4, y - r * 0.4); ctx.line_to(x - r * 0.4, y + r * 0.4)
    ctx.stroke()


def toilet_roll(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-120, -150, 240, 300); ctx.set_source_rgb(0.98, 0.98, 0.98); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    MP_ell = lambda cx, cy, rx, ry: (ctx.save(), ctx.translate(cx, cy), ctx.scale(rx, ry), ctx.arc(0, 0, 1, 0, 2 * math.pi), ctx.restore())
    MP_ell(0, -150, 120, 38); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    MP_ell(0, -150, 40, 13); ctx.set_source_rgb(0.75, 0.62, 0.45); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(120, 40); ctx.curve_to(150, 120, 140, 200, 170, 260); ctx.line_to(60, 280); ctx.curve_to(70, 200, 80, 120, 100, 60)
    ctx.set_source_rgb(0.98, 0.98, 0.98); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def red_arrow(ctx, x0, y0, x1, y1, w=34):
    a = math.atan2(y1 - y0, x1 - x0)
    for col, ww in ((INK, w + 20), (RED, w)):
        ctx.move_to(x0, y0); ctx.line_to(x1 - math.cos(a) * 60, y1 - math.sin(a) * 60)
        ctx.set_source_rgb(*col); ctx.set_line_width(ww); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(x1, y1)
        for d in (-1, 1):
            ctx.line_to(x1 - math.cos(a + d * 0.5) * (110 + (ww - w)), y1 - math.sin(a + d * 0.5) * (110 + (ww - w)))
        ctx.close_path(); ctx.fill()


# ------------------------------------------------------------------ F1 · escena de peligro
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.save(); ctx.translate(960, 540); ctx.scale(1.45, 1.45); ctx.translate(-960, -560)
V5.letrinas(ctx, 1.0)
for k, x in enumerate((420, 1500)):
    draw_extra(ctx, pose("feliz" if False else "chulo", Pose(x=x, ground=900, scale=1.6, facing=1 if k == 0 else -1), expr="feliz"), "romano")
jp = pose("sorpresa", Pose(x=960, ground=800, scale=1.7), expr="flipando")
draw_jager(ctx, jp)
V5.latrine_bench(ctx, 0, 1920, 760, 6)
ctx.restore()
glow(ctx, 960, 900, 420, (1, 0.5, 0.1), 0.7)
P.fire(ctx, 960, 1000, 220, 360, 1.3, 1.0)
for k, (x, y, f) in enumerate(((640, 1010, 1), (1560, 1030, -1))):
    V5.rat(ctx, x, y, 3.0, 1.0, f)
ctx.arc(960, 870, 210, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()
ctx.arc(960, 870, 210, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.set_line_width(16); ctx.stroke()
vignette(ctx, W, H, 0.55)
rounded(ctx, 60, 50, 420, 110, 20); ctx.set_source_rgb(*RED); ctx.fill()
text_center(ctx, "AÑO 100", 270, 105, 64, (1, 1, 1), "Inter Display")
save(s, "v5_F1_peligro.png")

# ------------------------------------------------------------------ F2 · HOY vs ROMA
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgb(0.25, 0.70, 0.35); ctx.fill()
ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgb(0.80, 0.12, 0.12); ctx.fill()
for k in range(14):
    ctx.save(); ctx.translate(W * 0.75, H * 0.55); ctx.rotate(k * math.pi / 7)
    ctx.move_to(0, 0); ctx.arc(0, 0, 1600, -0.07, 0.07); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill(); ctx.restore()
toilet_roll(ctx, 480, 600, 1.5)
MP.sponge(ctx, 1500, 470, 1.8, 0.25, 600)
MP.flies(ctx, [(1300, 230), (1700, 300)], 1.3)
MP.stink_lines(ctx, 1480, 270, 3, 1.0)
check_mark(ctx, 790, 330, 85, True); check_mark(ctx, 1780, 830, 85, False)
MP.big_text(ctx, "HOY", 480, 140, 150, (1, 1, 1), -3)
MP.big_text(ctx, "ROMA", 1440, 950, 170, YEL, -3)
ctx.arc(960, 540, 110, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
text_center(ctx, "VS", 960, 545, 100, INK, "Inter Display")
save(s, "v5_F2_comparacion.png")

# ------------------------------------------------------------------ F3 · primerísimo plano
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
g = cairo.RadialGradient(700, 540, 100, 900, 540, 1300); g.add_color_stop_rgb(0, 0.30, 0.22, 0.18); g.add_color_stop_rgb(1, 0.05, 0.04, 0.04)
ctx.set_source(g); ctx.paint()
glow(ctx, 600, 520, 700, (1.0, 0.75, 0.40), 0.35)
p = pose("miedo", Pose(x=560, ground=0, scale=9.0), expr="flipando")
p = p.copy(ground=560 - world_joints(p)["head"][1])
draw_jager(ctx, p)
MP.sponge(ctx, 1420, 480, 2.4, -0.25, 700)
MP.flies(ctx, [(1220, 180), (1640, 220), (1550, 760)], 1.6)
MP.stink_lines(ctx, 1420, 230, 3, 1.2)
red_arrow(ctx, 1150, 980, 1330, 720)
MP.big_text(ctx, "ERA DE TODOS", 1450, 980, 110, YEL, -3)
vignette(ctx, W, H, 0.5)
save(s, "v5_F3_primerplano.png")

a, b, c = (cairo.ImageSurface.create_from_png(f"salida/{n}.png") for n in ("v5_F1_peligro", "v5_F2_comparacion", "v5_F3_primerplano"))
o = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1180, 520); cc = cairo.Context(o); cc.set_source_rgb(0.1, 0.1, 0.1); cc.paint()
for i, im in enumerate((a, b, c)):
    for j, w in enumerate((360, 168)):
        cc.save(); cc.translate(10 + i * 390, 10 + j * 230); cc.scale(w / im.get_width(), w / im.get_width()); cc.set_source_surface(im, 0, 0); cc.paint(); cc.restore()
o.write_to_png("/tmp/claude-0/-home-user-Reino-peludos/39750015-3eb1-5ac5-abab-174f6a3b2238/scratchpad/formatos.png")
