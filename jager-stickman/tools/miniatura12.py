"""Miniaturas del vídeo 12 (1280x720) · Puerta de calidad 20-12: máx. 3 palabras,
A y B con escena distinta, el texto completa al título (no lo repite)."""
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

# A: CREMA DE RADIO (va con el título A de amenaza)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.set_source_rgb(0.02, 0.04, 0.02); ctx.paint()
glow(ctx, 640, 560, 700, V.RADIUM, 0.55)
jp = pose("sorpresa", Pose(x=560, ground=1380, scale=2.9), expr="flipando")
draw_jager(ctx, jp)
V.radium_jar(ctx, 980, 760, 2.4, "CREMA", 1.0)
V.skull(ctx, 1700, 860, 1.6, (0.6, 1.0, 0.6))
V10.rank_badge(ctx, 1360, 800, 1, 1.0, 1.0)
big_text(ctx, "CREMA", 1300, 150, 150, YEL, -4)
big_text(ctx, "DE RADIO", 1320, 310, 135, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v12_miniatura_A.png")

# B: UN BARCO (va con el título B)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.versalles(ctx, 1.0)
p = V.lady(ctx, 560, 1080, 1.0, 1.7, 0, "chulo", None, (0.6, 0.75, 0.95), 1.4)
hx, hy = world_joints(p)["head"]
V.pouf(ctx, hx, hy - 40, 1.05, 1.0, True, 0.6)
jp = pose("sorpresa", Pose(x=1050, ground=1180, scale=2.3), expr="flipando")
draw_jager(ctx, jp)
V10.asco_meter(ctx, 1330, 980, 520, 0.2, 1.0, "PELIGRÓMETRO", (0.9, 0.15, 0.15))
big_text(ctx, "UN BARCO", 1300, 170, 160, YEL, -4)
vignette(ctx, W, H, 0.5)
save(s, "v12_miniatura_B.png")
