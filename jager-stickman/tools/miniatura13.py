"""Miniaturas del vídeo 13 (1280x720)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v13 as V  # noqa: E402
from jager.fx import glow, rounded, text_center, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: Jager egipcio con una jarra de cerveza gigante + «ME PAGABAN EN CERVEZA»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.deir_el_medina(ctx, 1.0, sun_y=260)
glow(ctx, 600, 700, 600, (1, 0.85, 0.4), 0.3)
jp = pose("celebrar", Pose(x=520, ground=1420, scale=3.0), expr="estrella")
draw_jager(ctx, jp); V.jager_kilt(ctx, jp); V.jager_kohl(ctx, jp)
V.beer_jar(ctx, 1000, 1080, 2.2)
V.cat(ctx, 1780, 1080, 1.0, 1.0, -1)
big_text(ctx, "ME PAGABAN", 1360, 160, 120, (1, 1, 1), -4)
big_text(ctx, "EN CERVEZA", 1370, 310, 140, YEL, -5)
V4.life_bar(ctx, 1150, 980, 560, 0.85)
vignette(ctx, W, H, 0.45)
save(s, "v13_miniatura_A.png")

# B: la lista de excusas en cerámica + «NO FUI A TRABAJAR»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.valley_kings(ctx, 1.0)
jp = pose("shh", Pose(x=420, ground=1420, scale=3.0), expr="picaro")
draw_jager(ctx, jp); V.jager_kilt(ctx, jp); V.jager_kohl(ctx, jp)
V.ostracon(ctx, 1330, 660, 2.3, 0, 1.0)
for i, r in enumerate(("ME PICÓ UN ESCORPIÓN", "EMBALSAMABA A MI HERMANO", "HACÍA CERVEZA")):
    text_center(ctx, r, 1330, 540 + i * 90, 44, V.EGRED if i == 2 else V.INK, "Inter Display", outline=0)
big_text(ctx, "EXCUSAS REALES", 1300, 150, 120, YEL, -4)
big_text(ctx, "DE HACE 3.000 AÑOS", 1300, 290, 90, (1, 1, 1), -4)
vignette(ctx, W, H, 0.45)
save(s, "v13_miniatura_B.png")
