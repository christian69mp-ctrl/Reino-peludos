"""Miniaturas del vídeo 9 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v9 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402
from v9_escenas import big_battery  # noqa: E402

W, H = 1920, 1080

# A: Jager destrozado + batería al 1 % + «7 DÍAS SIN DORMIR»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.dormitorio(ctx, 1.0, night=True, bed=False, wobble=0.8)
glow(ctx, 1350, 700, 450, (1, 0.2, 0.2), 0.35)
big_battery(ctx, 1350, 760, 0.01, 0.0, 0.9)
jp = pose("mareado", Pose(x=480, ground=1420, scale=3.2), expr="mareado")
draw_jager(ctx, jp); V.ojeras(ctx, jp, 1.0)
big_text(ctx, "7 DÍAS", 1330, 170, 170, YEL, -5)
big_text(ctx, "SIN DORMIR", 1330, 360, 130, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v9_miniatura_A.png")

# B: alucinaciones (gatitos y arañas) + «VEÍA COSAS»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.dormitorio(ctx, 1.0, night=True, bed=False, wobble=1.0)
for x, y, sc in ((1150, 650, 2.0), (1650, 800, 1.6)):
    V.kitten(ctx, x, y, sc, 0.0, 0.8)
V.spider(ctx, 1500, 420, 2.2, 0.0, 0.85)
jp = pose("miedo", Pose(x=460, ground=1420, scale=3.2), expr="asustado")
draw_jager(ctx, jp); V.ojeras(ctx, jp, 1.0)
big_text(ctx, "72 HORAS", 1320, 150, 140, YEL, -4)
big_text(ctx, "SIN DORMIR", 1330, 300, 110, (1, 1, 1), -4)
V.battery(ctx, 1150, 980, 560, 0.35)
vignette(ctx, W, H, 0.5)
save(s, "v9_miniatura_B.png")
