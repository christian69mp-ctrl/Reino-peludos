"""Miniaturas del vídeo 6 (1280x720)."""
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

# A: casco con cuernos tachado + «FALSO»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fiordo(ctx, 1.0, snow=0.8, house=False)
glow(ctx, 1350, 600, 500, (1, 0.9, 0.5), 0.3)
V.horned_helmet(ctx, 1350, 760, 2.3, 1.0)
draw_jager(ctx, pose("stop", Pose(x=420, ground=1420, scale=3.2), expr="chulo"))
big_text(ctx, "NUNCA", 1250, 130, 150, YEL, -5)
big_text(ctx, "EXISTIÓ", 1300, 960, 140, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v6_miniatura_A.png")

# B: tiburón podrido + barra de vida
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fiordo(ctx, 1.0, snow=0.3)
V.hakarl_cubes(ctx, 1350, 820, 2.4)
V.shark(ctx, 1350, 560, 1.4, 0.2)
draw_jager(ctx, pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asco"))
big_text(ctx, "¿TE LO COMES?", 1250, 130, 120, YEL, -4)
V4.life_bar(ctx, 1080, 960, 560, 0.25)
vignette(ctx, W, H, 0.5)
save(s, "v6_miniatura_B.png")
