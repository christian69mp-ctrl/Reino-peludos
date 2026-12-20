"""Miniaturas del vídeo 10 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v10 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A (fórmula amenaza, 20-12): misma escena que la B, texto «NO AGUANTARÍAS NI 1 HORA»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.calle_tudor_noche(ctx, 1.0)
glow(ctx, 600, 760, 500, (0.6, 0.8, 0.2), 0.35)
V.cesspit(ctx, 600, 640, 900, 440, 0.0, 1.0)
jp = pose("sorpresa", Pose(x=600, ground=1500, scale=3.0), expr="asco")
draw_jager(ctx, jp)
ctx.rectangle(150, 780, 900, 300); ctx.set_source_rgb(*V.POO); ctx.fill()
V.stink(ctx, 600, 760, 0.3, 5, h=200)
V.flies(ctx, 600, 300, 1.0, 8, 260)
V.rank_badge(ctx, 1500, 640, 1, 1.0, 1.15)
big_text(ctx, "NO AGUANTARÍAS", 1280, 150, 125, YEL, -4)
big_text(ctx, "NI 1 HORA", 1300, 300, 140, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v10_miniatura_A.png")

# B (era la A antes del 20-12): Jager metido hasta el cuello en un pozo negro + medalla Nº 1
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.calle_tudor_noche(ctx, 1.0)
glow(ctx, 600, 760, 500, (0.6, 0.8, 0.2), 0.35)
V.cesspit(ctx, 600, 640, 900, 440, 0.0, 1.0)
jp = pose("sorpresa", Pose(x=600, ground=1500, scale=3.0), expr="asco")
draw_jager(ctx, jp)
ctx.rectangle(150, 780, 900, 300); ctx.set_source_rgb(*V.POO); ctx.fill()
V.stink(ctx, 600, 760, 0.3, 5, h=200)
V.flies(ctx, 600, 300, 1.0, 8, 260)
V.rank_badge(ctx, 1500, 640, 1, 1.0, 1.15)
big_text(ctx, "EL PEOR TRABAJO", 1330, 150, 110, YEL, -4)
big_text(ctx, "DE LA HISTORIA", 1340, 290, 100, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v10_miniatura_B.png")
