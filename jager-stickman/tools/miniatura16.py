"""Miniaturas del vídeo 16 (8 cosas raras del cuerpo).
A «DEDOS DE PASA»: mano arrugada gigante + Jager flipando.
B «¿ESA VOZ?»: Jager con cara de horror ante su propio audio.
"""
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(__file__))
import miniatura_pro as MP  # noqa: E402
from jager import v16 as V  # noqa: E402
from miniatura import save  # noqa: E402

W, H = 1920, 1080

# A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
MP.bg(ctx, (0.55, 0.85, 1.0), (0.08, 0.35, 0.65))
V.mano(ctx, 1320, 640, 1.55, 1.0, -0.12)
MP.huge_jager(ctx, 470, "flipando", "flipando", 4.6, 470)
MP.big_text(ctx, "DEDOS DE PASA", 960, 960, 150, MP.YEL, -3)
MP.big_text(ctx, "¿POR QUÉ?", 1560, 110, 100, (1, 1, 1), 4)
save(s, "v16_miniatura_A.png")

# B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
MP.bg(ctx, (1.0, 0.45, 0.35), (0.45, 0.05, 0.10))
V.movil(ctx, 1380, 470, 1.55, 0.3, 1.0, "TU VOZ 0:07")
MP.huge_jager(ctx, 520, "miedo", "asustado", 4.6, 470)
MP.sweat(ctx, 650, 330, 1.6)
MP.big_text(ctx, "¿ESA VOZ?", 960, 960, 170, MP.YEL, -3)
save(s, "v16_miniatura_B.png")
print("ok")
