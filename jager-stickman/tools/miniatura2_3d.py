"""Miniatura B en 3D del vídeo 2 (D-ESTUDIO-043): escena 3D real (three.js en Chromium, WebGL) + trazo stickman.

1) tools/miniatura2_3d_escena.html se renderiza con three.js (casa de madera, puerta abierta con luz cálida que sale a
   la nieve, sombras, niebla, copos y el rótulo «NO ABRAS» extruido en 3D) -> placa 1920x1080 (plate.png).
2) Encima, con cairo: la Mari Lwyd, grande, asomando por la puerta a contraluz, con el ojo rojo.
   Sin Jager (Christian 23-12: el público aún no lo conoce; la miniatura vende con algo reconocible).
Placa: en una carpeta aparte, npm i three@0.160.0; copiar ahí el html, three.module.min.js (como three.module.js),
   examples/jsm/{loaders,geometries} (a addons/) y helvetiker_bold.typeface.json; abrirlo con Playwright (WebGL
   swiftshader) y hacer captura 1920x1080.
Uso: python3 tools/miniatura2_3d.py <plate.png>   -> salida/v2_miniatura_B3D.png
"""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import v2 as V  # noqa: E402
from jager.fx import glow, stamp, vignette  # noqa: E402
from miniatura import RED, save  # noqa: E402

EYE = (940 + 7.6 * 0.95, 600 - 94 * 0.95)
plate = cairo.ImageSurface.create_from_png(sys.argv[1])
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); ctx = cairo.Context(s)
ctx.set_source_surface(plate, 0, 0); ctx.paint()
# Mari Lwyd en la puerta (hueco: x 803-1076, y 545-1008), a contraluz
glow(ctx, 940, 760, 420, (1, 0.55, 0.15), 0.5)
fig = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); fc = cairo.Context(fig)
V.horse_skull_mari(fc, 940, 600, 0.95, 0.9, 1.0)
fc.set_operator(cairo.OPERATOR_ATOP)                       # contraluz: la figura se oscurece, la luz viene de dentro
fc.set_source_rgba(0.10, 0.05, 0.03, 0.35); fc.paint()
ctx.set_source_surface(fig, 0, 0); ctx.paint()
glow(ctx, EYE[0], EYE[1], 70, (1, 0.05, 0.02), 0.95)        # ojo rojo
ctx.arc(EYE[0], EYE[1], 13, 0, 6.2832); ctx.set_source_rgb(1, 0.15, 0.08); ctx.fill()
stamp(ctx, "GALES", 1600, 960, 1.0, 84, RED, -8)
vignette(ctx, 1920, 1080, 0.45)
save(s, "v2_miniatura_B3D.png")
