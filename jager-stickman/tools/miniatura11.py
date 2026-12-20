"""Miniaturas del vídeo 11 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v11 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A (fórmula amenaza, 20-12): misma escena que la B, texto «NO HAY BOTE PARA TI»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.oceano_noche(ctx, 1.0)
glow(ctx, 1300, 700, 520, (1, 0.8, 0.5), 0.25)
V.titanic(ctx, 1350, 760, 1.0, 1.0, 1.0, False, 0.35)
ctx.rectangle(0, 790, W, 300); ctx.set_source_rgba(0.0, 0.02, 0.06, 0.95); ctx.fill()
V.iceberg(ctx, 1800, 800, 0.6, 0.0, False)
jp = pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asustado")
draw_jager(ctx, jp); V.flat_cap(ctx, jp)
V4.life_bar(ctx, 1150, 980, 560, 0.15)
big_text(ctx, "NO HAY BOTE", 1280, 150, 125, YEL, -4)
big_text(ctx, "PARA TI", 1300, 300, 140, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v11_miniatura_A.png")

# B (era la A antes del 20-12): Jager de tercera + Titanic hundiéndose + «BOTES PARA LA MITAD»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.oceano_noche(ctx, 1.0)
glow(ctx, 1300, 700, 520, (1, 0.8, 0.5), 0.25)
V.titanic(ctx, 1350, 760, 1.0, 1.0, 1.0, False, 0.35)
ctx.rectangle(0, 790, W, 300); ctx.set_source_rgba(0.0, 0.02, 0.06, 0.95); ctx.fill()
V.iceberg(ctx, 1800, 800, 0.6, 0.0, False)
jp = pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asustado")
draw_jager(ctx, jp); V.flat_cap(ctx, jp)
big_text(ctx, "BOTES PARA", 1250, 150, 130, (1, 1, 1), -4)
big_text(ctx, "LA MITAD", 1260, 300, 150, YEL, -5)
V4.life_bar(ctx, 1150, 980, 560, 0.15)
vignette(ctx, W, H, 0.5)
save(s, "v11_miniatura_B.png")
