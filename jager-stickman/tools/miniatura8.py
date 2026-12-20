"""Miniaturas del vídeo 8 (1280x720) · Puerta de calidad 20-12: máx. 3 palabras,
A y B con escena distinta, el texto completa al título (no lo repite)."""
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

# A: SIN CALEFACCIÓN (va con el título A de amenaza)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.tundra(ctx, 1.0, snow=1.0, dusk=0.4)
glow(ctx, 1450, 700, 520, (0.6, 0.8, 1.0), 0.3)
V.mammoth(ctx, 1560, 1100, 1.0, 1.0, -1, angry=1.0)
jp = pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asustado")
draw_jager(ctx, jp); V.fur_cape(ctx, jp)
V4.life_bar(ctx, 120, 300, 560, 0.08)
big_text(ctx, "SIN", 1300, 150, 150, YEL, -4)
big_text(ctx, "CALEFACCIÓN", 1320, 310, 135, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v8_miniatura_A.png")

# B: ¿ENTONCES DÓNDE? (va con el título B)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.refugio(ctx, 1.0, fire_x=1650, huts=False)
glow(ctx, 330, 700, 420, (1, 0.3, 0.2), 0.25)
v3.ban_sign(ctx, 260, 640, 300, 1.0)
V.mammoth(ctx, 1500, 1100, 0.9, 1.0, -1)
jp = pose("stop", Pose(x=860, ground=1420, scale=3.0), expr="chulo")
draw_jager(ctx, jp); V.fur_cape(ctx, jp)
big_text(ctx, "¿ENTONCES", 1300, 150, 150, YEL, -4)
big_text(ctx, "DÓNDE?", 1320, 310, 135, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v8_miniatura_B.png")
