"""Miniaturas del vídeo 10 (1280x720) · Puerta de calidad 20-12: máx. 3 palabras,
A y B con escena distinta, el texto completa al título (no lo repite)."""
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

# A: POZO NEGRO (va con el título A de amenaza)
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
big_text(ctx, "POZO NEGRO", 1300, 170, 160, YEL, -4)
vignette(ctx, W, H, 0.5)
save(s, "v10_miniatura_A.png")

# B: CON PIS (va con el título B)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fullonica(ctx, 1.0)
jp = pose("celebrar", Pose(x=600, ground=1060, scale=2.6), expr="asco")
draw_jager(ctx, jp)
V.tub_pee(ctx, 600, 1200, 2.0, 0.6, 1.0)
V.asco_meter(ctx, 1150, 960, 560, 0.42, 1.0)
big_text(ctx, "CON PIS", 1300, 170, 160, YEL, -4)
vignette(ctx, W, H, 0.5)
save(s, "v10_miniatura_B.png")
