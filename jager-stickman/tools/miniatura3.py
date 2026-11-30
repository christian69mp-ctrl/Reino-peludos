"""Miniaturas del vídeo 3 (1280x720)."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3 as V  # noqa: E402
from jager.fx import glow, stamp, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: el laboratorio con uranio + «URANIO DE REGALO»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.laboratorio_50s(ctx, 1.0)
ctx.set_source_rgba(0.05, 0.1, 0.05, 0.45); ctx.paint()
glow(ctx, 1350, 620, 700, V.GREEN_RAD, 0.45)
V.atomic_kit(ctx, 1350, 1050, 1.35, 1.0, 1.0)
V.rad_symbol(ctx, 1750, 160, 110, 0.3)
draw_jager(ctx, pose("sorpresa", Pose(x=420, ground=1420, scale=3.2), expr="flipando"))
big_text(ctx, "URANIO", 1150, 130, 170, V.GREEN_RAD, -5)
big_text(ctx, "DE REGALO", 1200, 300, 120, (1, 1, 1), -5)
vignette(ctx, W, H, 0.5)
save(s, "v3_miniatura_A.png")

# B: patinete ardiendo bajo el árbol
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.salon_90(ctx, 1.0, 0.4, 0.5)
P.candle_tree(ctx, 1600, 1000, 1.0, bulbs=1.0)
V.hoverboard(ctx, 1250, 960, 2.2, 0, 1.0, 1.0, 0.5)
draw_jager(ctx, pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="gritando"))
big_text(ctx, "NO LO", 1250, 130, 170, YEL, -5)
big_text(ctx, "REGALES", 1250, 300, 150, (1, 1, 1), -5)
vignette(ctx, W, H, 0.5)
save(s, "v3_miniatura_B.png")
