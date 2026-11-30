"""Miniaturas del vídeo 2 (1280x720)."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import v2 as V  # noqa: E402
from jager.fx import glow, stamp, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: Perchta + «TE ABRE LA TRIPA»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
F.alpes(ctx, 1.0, 0.9)
glow(ctx, 1350, 500, 650, (1, 0.2, 0.1), 0.35)
V.draw_char(ctx, pose("senalar_izq", Pose(x=1400, ground=1250, scale=3.4, facing=-1, expr="enfadado")), "perchta_fea", 1.0)
draw_jager(ctx, pose("sorpresa", Pose(x=420, ground=1420, scale=3.2), expr="flipando"))
big_text(ctx, "TE ABRE", 1350, 120, 150, YEL, -5)
big_text(ctx, "LA TRIPA", 1450, 960, 150, (1, 1, 1), -5)
vignette(ctx, W, H, 0.5)
save(s, "v2_miniatura_A.png")

# B: Mari Lwyd en la puerta
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
F.casa_madera(ctx, 1.0, 0.9)
V.horse_skull_mari(ctx, 1350, 360, 1.25, 0.8, 1.0)
draw_jager(ctx, pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asustado"))
big_text(ctx, "NO ABRAS", 1200, 130, 160, YEL, -5)
stamp(ctx, "GALES", 1500, 950, 1.0, 90, RED, -8)
vignette(ctx, W, H, 0.5)
save(s, "v2_miniatura_B.png")
