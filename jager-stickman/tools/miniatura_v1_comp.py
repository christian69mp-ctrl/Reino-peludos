"""Miniatura del vídeo 1 (Navidad) en el estilo de comparación verde/rojo que elegimos para Roma."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(__file__))
import miniatura_formatos as MF  # noqa: E402  (regenera también las de Roma; es inocuo)
import miniatura_pro as MP  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.fx import text_center  # noqa: E402
from miniatura import save  # noqa: E402

W, H = 1920, 1080
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgb(0.25, 0.70, 0.35); ctx.fill()
ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgb(0.80, 0.12, 0.12); ctx.fill()
for k in range(14):
    ctx.save(); ctx.translate(W * 0.75, H * 0.55); ctx.rotate(k * math.pi / 7)
    ctx.move_to(0, 0); ctx.arc(0, 0, 1600, -0.07, 0.07); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill(); ctx.restore()
F.calendar(ctx, 480, 500, 1.45, 1.0, 0.0, 0.0)
F.calendar(ctx, 1440, 500, 1.45, 1.0, 0.0, 0.0)
ctx.save(); ctx.translate(1440, 580); ctx.rotate(0.03); ctx.rectangle(-300, -250, 600, 500); ctx.restore(); ctx.set_source_rgb(0.99, 0.97, 0.92); ctx.fill()
text_center(ctx, "?", 1440, 560, 420, (0.85, 0.10, 0.12), "Inter Display", outline=14, outline_color=MP.INK)
MF.check_mark(ctx, 780, 230, 80, True)
MP.big_text(ctx, "TE DIJERON", 480, 970, 110, (1, 1, 1), -3)
MP.big_text(ctx, "LA VERDAD", 1440, 970, 130, MP.YEL, -3)
ctx.arc(960, 540, 110, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*MP.INK); ctx.set_line_width(12); ctx.stroke()
text_center(ctx, "VS", 960, 545, 100, MP.INK, "Inter Display")
save(s, "v1_mini_comp.png")
