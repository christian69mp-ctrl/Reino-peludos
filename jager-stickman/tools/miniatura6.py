"""Miniaturas del vídeo 6 (1280x720) · Puerta de calidad 20-12: máx. 3 palabras,
A y B con escena distinta, el texto completa al título (no lo repite)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v6 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: ¿TE LO COMES? (va con el título A de amenaza)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fiordo(ctx, 1.0, snow=0.3)
V.hakarl_cubes(ctx, 1350, 820, 2.4)
V.shark(ctx, 1350, 560, 1.4, 0.2)
draw_jager(ctx, pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asco"))
V4.life_bar(ctx, 1080, 960, 560, 0.25)
big_text(ctx, "¿TE LO", 1300, 150, 150, YEL, -4)
big_text(ctx, "COMES?", 1320, 310, 135, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v6_miniatura_A.png")

# B: INVENTO DE ÓPERA (va con el título B)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fiordo(ctx, 1.0, snow=0.8, house=False)
glow(ctx, 1350, 600, 500, (1, 0.9, 0.5), 0.3)
V.horned_helmet(ctx, 1350, 760, 2.3, 1.0)
draw_jager(ctx, pose("stop", Pose(x=420, ground=1420, scale=3.2), expr="chulo"))
big_text(ctx, "INVENTO", 1300, 150, 150, YEL, -4)
big_text(ctx, "DE ÓPERA", 1320, 310, 135, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v6_miniatura_B.png")
