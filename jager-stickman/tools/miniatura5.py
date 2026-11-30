"""Miniaturas del vídeo 5 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v5 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: Jager con la esponja compartida en la letrina
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.letrinas(ctx, 1.0)
V.latrine_bench(ctx, 0, 1920, 860, 7)
glow(ctx, 1350, 520, 420, (1, 0.9, 0.4), 0.3)
V.sponge_stick(ctx, 1350, 1060, 3.6, 12)
draw_jager(ctx, pose("miedo", Pose(x=430, ground=1420, scale=3.2), expr="asco"))
big_text(ctx, "COMPARTIDA", 1250, 130, 140, YEL, -5)
big_text(ctx, "¿SOBREVIVIRÍAS?", 1250, 960, 100, (1, 1, 1), -3)
V4.life_bar(ctx, 1150, 240, 520, 0.3)
vignette(ctx, W, H, 0.5)
save(s, "v5_miniatura_A.png")

# B: insula ardiendo + Craso
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.insula_ext(ctx, 1.0, 1350, 5, crack=0.8, fire_u=1.0)
draw_jager(ctx, pose("miedo", Pose(x=400, ground=1420, scale=3.2), expr="gritando"))
big_text(ctx, "VIVÍAS AQUÍ", 1250, 130, 130, YEL, -5)
big_text(ctx, "(5.º PISO)", 1350, 960, 100, (1, 1, 1), -3)
vignette(ctx, W, H, 0.5)
save(s, "v5_miniatura_B.png")
