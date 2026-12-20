"""Miniaturas del vídeo 6 (1280x720).
A (fórmula amenaza, 20-12): «NO DURARÍAS NI UN DÍA» con vikingo con hacha.
B: el casco con cuernos tachado + «NUNCA EXISTIÓ» (era la A antes del 20-12)."""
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

# A: amenaza en 2.ª persona — un vikingo con hacha y a Jager le queda poca vida
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fiordo(ctx, 1.0, snow=0.6, dusk=0.35, house=False)
glow(ctx, 1380, 620, 520, (1, 0.45, 0.25), 0.35)
V.viking(ctx, 1430, 1400, 0.0, s=3.3, facing=-1, expr="gritando")
V.axe(ctx, 1120, 360, 3.0, -0.6)
draw_jager(ctx, pose("miedo", Pose(x=430, ground=1420, scale=3.2), expr="asustado"))
big_text(ctx, "NO DURARÍAS", 960, 140, 150, YEL, -4)
big_text(ctx, "NI UN DÍA", 1340, 930, 150, (1, 1, 1), -4)
V4.life_bar(ctx, 120, 300, 560, 0.08)
vignette(ctx, W, H, 0.5)
save(s, "v6_miniatura_A.png")

# B: casco con cuernos tachado + «NUNCA EXISTIÓ»
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.fiordo(ctx, 1.0, snow=0.8, house=False)
glow(ctx, 1350, 600, 500, (1, 0.9, 0.5), 0.3)
V.horned_helmet(ctx, 1350, 760, 2.3, 1.0)
draw_jager(ctx, pose("stop", Pose(x=420, ground=1420, scale=3.2), expr="chulo"))
big_text(ctx, "NUNCA", 1250, 130, 150, YEL, -5)
big_text(ctx, "EXISTIÓ", 1300, 960, 140, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v6_miniatura_B.png")
