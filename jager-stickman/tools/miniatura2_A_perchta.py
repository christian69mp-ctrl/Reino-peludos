"""Miniatura A del vídeo 2 SIN Jager (Muse, 23-12): Perchta sola, a cara completa, «TE ABRE LA TRIPA».
Uso: python3 tools/miniatura2_A_perchta.py  -> salida/v2_miniatura_A2.png
"""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import fondos as F  # noqa: E402
from jager import v2 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
F.alpes(ctx, 1.0, 0.9)
ctx.set_source_rgba(0.35, 0.0, 0.0, 0.55); ctx.paint()          # noche roja
g = cairo.LinearGradient(0, 700, 0, 1080); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.05, 0, 0, 0.9)
ctx.set_source(g); ctx.paint()                                    # suelo oscuro
glow(ctx, 1300, 600, 800, (1, 0.15, 0.05), 0.6)
SC, CX, CY = 3.1, 1330, 760
ctx.set_line_cap(cairo.LINE_CAP_ROUND)
for d in (-1, 1):                                                 # melena larga y sucia
    for k in range(5):
        x0 = CX + d * (150 + k * 34) * SC / 2.4
        ctx.move_to(x0, CY - 260 * SC / 2.4)
        ctx.curve_to(x0 + d * 60, CY, x0 + d * 20, CY + 250, x0 + d * (70 + k * 10), CY + 520)
        ctx.set_source_rgb(0.20 + 0.03 * k, 0.12, 0.07); ctx.set_line_width(46); ctx.stroke()
V.perchta_mask(ctx, CX, CY, SC, True, 1.0)
sh = cairo.RadialGradient(CX - 120, CY - 160, 40, CX, CY, 420)       # volumen: luz arriba a la izquierda
sh.add_color_stop_rgba(0, 1, 0.8, 0.6, 0.18); sh.add_color_stop_rgba(0.6, 0, 0, 0, 0); sh.add_color_stop_rgba(1, 0, 0, 0, 0.45)
ctx.save(); ctx.arc(CX, CY + 60, 1, 0, 6.2832); ctx.restore()
ctx.save(); ctx.translate(CX, CY + 95); ctx.scale(1.0, 1.35); ctx.arc(0, 0, 280, 0, 6.2832); ctx.restore()
ctx.set_source(sh); ctx.fill()
for ex in (1222, 1440):                                           # ojos que brillan
    glow(ctx, ex, 697, 120, (1, 0.85, 0.1), 0.8)
big_text(ctx, "TE ABRE", 440, 300, 190, YEL, -5)
big_text(ctx, "LA TRIPA", 460, 760, 190, (1, 1, 1), -5)
vignette(ctx, W, H, 0.55)
save(s, "v2_miniatura_A2.png")
