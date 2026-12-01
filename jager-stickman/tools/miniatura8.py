"""Miniaturas del vídeo 8 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v3, v4 as V4  # noqa: E402
from jager import v8 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: la cueva tachada + «NO VIVÍAN EN CUEVAS»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.refugio(ctx, 1.0, fire_x=1650, huts=False)
glow(ctx, 330, 700, 420, (1, 0.3, 0.2), 0.25)
v3.ban_sign(ctx, 260, 640, 300, 1.0)
V.mammoth(ctx, 1500, 1100, 0.9, 1.0, -1)
jp = pose("stop", Pose(x=860, ground=1420, scale=3.0), expr="chulo")
draw_jager(ctx, jp); V.fur_cape(ctx, jp)
big_text(ctx, "NO VIVÍAN", 1330, 150, 140, YEL, -5)
big_text(ctx, "EN CUEVAS", 1340, 310, 130, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v8_miniatura_A.png")

# B: cerebro grande vs pequeño + barra de vida
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.tundra(ctx, 1.0, 0.6)
glow(ctx, 1350, 560, 500, (1, 0.6, 0.7), 0.35)
V.brain(ctx, 1250, 600, 2.2)
V.brain(ctx, 1700, 690, 1.3)
jp = pose("flipando", Pose(x=420, ground=1420, scale=3.2), expr="flipando")
draw_jager(ctx, jp); V.fur_cape(ctx, jp)
big_text(ctx, "TU CEREBRO", 1300, 140, 130, YEL, -4)
big_text(ctx, "ERA MÁS GRANDE", 1320, 290, 110, (1, 1, 1), -4)
V4.life_bar(ctx, 1080, 960, 560, 0.6)
vignette(ctx, W, H, 0.5)
save(s, "v8_miniatura_B.png")
