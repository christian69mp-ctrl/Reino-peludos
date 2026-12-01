"""Logo del canal (perfil YouTube 800x800, recorte circular): Jager entero saludando."""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, draw_jager, pose  # noqa: E402

BIG = 3000
OUT = 2048  # se exporta grande y en 800

# 1) Jager en lienzo transparente grande para medir su silueta real
fig = cairo.ImageSurface(cairo.FORMAT_ARGB32, BIG, BIG)
c = cairo.Context(fig)
draw_jager(c, pose("saludo", Pose(x=BIG / 2, ground=BIG * 0.85, scale=5.0), expr="feliz"))
a = np.ndarray((BIG, BIG, 4), np.uint8, fig.get_data())[:, :, 3]
ys, xs = np.nonzero(a)
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
w, h = x1 - x0, y1 - y0

# 2) Encajar el cuerpo entero dentro del círculo, lo más grande posible
R = OUT / 2
pts = np.stack([xs - (x0 + x1) / 2, ys - (y0 + y1) / 2], 1)[::50]
best = 0
for s in np.linspace(0.2, 2.0, 400):  # mayor escala con todo dentro del círculo (margen 3 %)
    if (np.hypot(pts[:, 0] * s, pts[:, 1] * s) <= R * 0.97).all():
        best = s
s = best

out = cairo.ImageSurface(cairo.FORMAT_ARGB32, OUT, OUT)
o = cairo.Context(out)
g = cairo.RadialGradient(R, R * 0.8, R * 0.1, R, R, R * 1.05)
g.add_color_stop_rgb(0, 1.0, 0.86, 0.35)
g.add_color_stop_rgb(1, 0.95, 0.55, 0.12)
o.rectangle(0, 0, OUT, OUT); o.set_source(g); o.fill()
for k in range(16):  # rayos suaves
    o.save(); o.translate(R, R); o.rotate(k * math.pi / 8)
    o.move_to(0, 0); o.arc(0, 0, R * 1.5, -0.09, 0.09); o.close_path()
    o.set_source_rgba(1, 1, 1, 0.13); o.fill(); o.restore()
o.save()
o.translate(R, R); o.scale(s, s); o.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
o.set_source_surface(fig, 0, 0); o.get_source().set_filter(cairo.FILTER_BEST); o.paint()
o.restore()
out.write_to_png("canal/logo_jager_2048.png")
print("escala", round(s, 3), "bbox", w, h)
