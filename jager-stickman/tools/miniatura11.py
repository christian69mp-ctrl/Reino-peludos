"""Miniaturas del vídeo 11 (1280x720) · Puerta de calidad 20-12: máx. 3 palabras,
A y B con escena distinta, el texto completa al título (no lo repite)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v11 as V  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import RED, YEL, big_text, save  # noqa: E402

W, H = 1920, 1080

# A: TERCERA CLASE (va con el título A de amenaza)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.oceano_noche(ctx, 1.0)
glow(ctx, 1300, 700, 520, (1, 0.8, 0.5), 0.25)
V.titanic(ctx, 1350, 760, 1.0, 1.0, 1.0, False, 0.35)
ctx.rectangle(0, 790, W, 300); ctx.set_source_rgba(0.0, 0.02, 0.06, 0.95); ctx.fill()
V.iceberg(ctx, 1800, 800, 0.6, 0.0, False)
jp = pose("miedo", Pose(x=420, ground=1420, scale=3.2), expr="asustado")
draw_jager(ctx, jp); V.flat_cap(ctx, jp)
V4.life_bar(ctx, 1150, 980, 560, 0.15)
big_text(ctx, "TERCERA", 1300, 150, 150, YEL, -4)
big_text(ctx, "CLASE", 1320, 310, 135, (1, 1, 1), -4)
vignette(ctx, W, H, 0.5)
save(s, "v11_miniatura_A.png")

# B: SIN SITIO (21-12: «sobrevivir» pasa al título A; la miniatura no lo repite)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
V.oceano_dia(ctx, 1.0)
V.titanic(ctx, 1350, 720, 1.0, 0.0)
jp = pose("flipando", Pose(x=420, ground=1420, scale=3.2), expr="flipando")
draw_jager(ctx, jp); V.flat_cap(ctx, jp)
ctx.save(); ctx.translate(1350, 900); ctx.rotate(-0.08)
from jager.fx import rounded, text_center  # noqa: E402
rounded(ctx, -300, -120, 600, 240, 16); ctx.set_source_rgb(0.97, 0.92, 0.75); ctx.fill_preserve()
ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.set_line_width(6); ctx.stroke()
text_center(ctx, "BILLETE 3.ª CLASE", 0, -20, 60, RED, "Inter Display", outline=0)
text_center(ctx, "TITANIC · 1912", 0, 60, 44, (0.1, 0.1, 0.1), "Inter Display", outline=0)
ctx.restore()
big_text(ctx, "SIN SITIO", 1300, 170, 170, YEL, -4)
vignette(ctx, W, H, 0.4)
save(s, "v11_miniatura_B.png")
