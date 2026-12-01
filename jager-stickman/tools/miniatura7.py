"""Miniaturas del vídeo 7 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v7 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402
from v7_escenas import jager_hat  # noqa: E402

W, H = 1920, 1080

# A: cofre del tesoro VACÍO + «ERA MENTIRA»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.isla(ctx, 1.0, x_mark=False)
glow(ctx, 1350, 640, 480, (1, 0.85, 0.4), 0.35)
V.treasure_chest(ctx, 1350, 900, 2.2, open_=1.0, empty=True)
jp = pose("stop", Pose(x=420, ground=1420, scale=3.2), expr="chulo")
draw_jager(ctx, jp); jager_hat(ctx, jp)
big_text(ctx, "EL TESORO", 1300, 140, 140, YEL, -5)
big_text(ctx, "ERA MENTIRA", 1320, 300, 130, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v7_miniatura_A.png")

# B: tabla de indemnizaciones + «SEGURO MÉDICO»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.cubierta(ctx, 1.0)
V.compensation_table(ctx, 1330, 600, 1.5)
jp = pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asco")
draw_jager(ctx, jp); jager_hat(ctx, jp)
big_text(ctx, "¿SEGURO MÉDICO?", 1250, 130, 115, YEL, -4)
V4.life_bar(ctx, 1080, 980, 560, 0.35)
vignette(ctx, W, H, 0.5)
save(s, "v7_miniatura_B.png")
