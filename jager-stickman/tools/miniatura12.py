"""Miniaturas del vídeo 12 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v10 as V10, v12 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A (fórmula amenaza, 20-12): misma escena que la B, texto «TE HABRÍA MATADO»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.set_source_rgb(0.02, 0.04, 0.02); ctx.paint()
glow(ctx, 640, 560, 700, V.RADIUM, 0.55)
jp = pose("sorpresa", Pose(x=560, ground=1380, scale=2.9), expr="flipando")
draw_jager(ctx, jp)
V.radium_jar(ctx, 980, 760, 2.4, "CREMA", 1.0)
V.skull(ctx, 1700, 860, 1.6, (0.6, 1.0, 0.6))
V10.rank_badge(ctx, 1360, 800, 1, 1.0, 1.0)
big_text(ctx, "TE HABRÍA", 1280, 150, 125, YEL, -4)
big_text(ctx, "MATADO", 1300, 300, 140, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v12_miniatura_A.png")

# B (era la A antes del 20-12): Jager en la oscuridad con un bote de crema de radio que brilla + medalla Nº 1
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.set_source_rgb(0.02, 0.04, 0.02); ctx.paint()
glow(ctx, 640, 560, 700, V.RADIUM, 0.55)
jp = pose("sorpresa", Pose(x=560, ground=1380, scale=2.9), expr="flipando")
draw_jager(ctx, jp)
V.radium_jar(ctx, 980, 760, 2.4, "CREMA", 1.0)
V.skull(ctx, 1700, 860, 1.6, (0.6, 1.0, 0.6))
V10.rank_badge(ctx, 1360, 800, 1, 1.0, 1.0)
big_text(ctx, "LA MODA MÁS", 1380, 150, 110, (1, 1, 1), -4)
big_text(ctx, "PELIGROSA", 1380, 300, 150, YEL, -5)
big_text(ctx, "¡BRILLABA!", 1400, 470, 110, V.RADIUM, -4)
vignette(ctx, W, H, 0.5)
save(s, "v12_miniatura_B.png")
