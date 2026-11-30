"""Miniaturas del vídeo 4 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: Jager en la choza con la vaca y pulgas + «¿SOBREVIVIRÍAS?»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.choza(ctx, 1.0, 0.25, 0.3, fire_x=2400)
glow(ctx, 1400, 600, 600, (1, 0.6, 0.2), 0.25)
V.cow(ctx, 1450, 1060, 1.9, 1.0, -1)
V.fleas(ctx, 430, 800, 0.7, 30, 220)
draw_jager(ctx, pose("rascarse", Pose(x=430, ground=1420, scale=3.2), expr="asco"))
big_text(ctx, "¿SOBREVIVIRÍAS", 1250, 120, 120, (1, 1, 1), -4)
big_text(ctx, "1 DÍA AQUÍ?", 1300, 270, 140, YEL, -4)
V.life_bar(ctx, 1080, 960, 600, 0.12)
vignette(ctx, W, H, 0.5)
save(s, "v4_miniatura_A.png")

# B: el cerdo vestido ante el juez
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.plaza(ctx, 1.0)
V.pig(ctx, 1300, 1000, 2.6, 1.0, 1, 1.0, "triste")
draw_extra(ctx, pose("explicar_uno", Pose(x=1750, ground=1150, scale=2.6, facing=-1), expr="enfadado"), "amo")
draw_jager(ctx, pose("flipando", Pose(x=380, ground=1420, scale=3.2), expr="flipando"))
big_text(ctx, "JUZGARON", 1150, 120, 140, YEL, -5)
big_text(ctx, "A UN CERDO", 1200, 280, 130, (1, 1, 1), -5)
vignette(ctx, W, H, 0.5)
save(s, "v4_miniatura_B.png")
