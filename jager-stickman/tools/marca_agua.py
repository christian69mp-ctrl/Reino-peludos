"""Marca de agua del canal (botón «suscribirse» de YouTube): cara de Jager + «SUSCRÍBETE», 300x300 PNG transparente."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager.fx import rounded, text_center  # noqa: E402

N = 1200
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N); c = cairo.Context(s)
# círculo rojo con borde blanco
c.arc(N / 2, N * 0.42, N * 0.40, 0, 6.2832); c.set_source_rgb(1, 1, 1); c.fill()
c.arc(N / 2, N * 0.42, N * 0.37, 0, 6.2832); c.set_source_rgb(0.92, 0.12, 0.15); c.fill()
# cabeza y hombros de Jager saludando, recortados dentro del círculo
p = pose("saludo", Pose(x=N / 2, ground=N * 1.78, scale=6.2), expr="feliz")
c.save(); c.arc(N / 2, N * 0.42, N * 0.37, 0, 6.2832); c.clip()
draw_jager(c, p)
c.restore()
# etiqueta «SUSCRÍBETE»
rounded(c, N * 0.06, N * 0.76, N * 0.88, N * 0.2, N * 0.1); c.set_source_rgb(1, 1, 1); c.fill()
rounded(c, N * 0.08, N * 0.775, N * 0.84, N * 0.17, N * 0.085); c.set_source_rgb(0.92, 0.12, 0.15); c.fill()
text_center(c, "SUSCRÍBETE", N / 2, N * 0.86, N * 0.105, (1, 1, 1), "Inter Display")
out = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 300); o = cairo.Context(out)
o.scale(300 / N, 300 / N); o.set_source_surface(s, 0, 0); o.get_source().set_filter(cairo.FILTER_BEST); o.paint()
out.write_to_png("canal/marca_agua_jager.png")
print(os.path.getsize("canal/marca_agua_jager.png"))
