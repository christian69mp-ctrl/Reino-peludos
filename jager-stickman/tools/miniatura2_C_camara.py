"""Miniatura C del vídeo 2, estilo «captado por cámara» (patrón BÚHO SABIO, Muse 23-12).

Placa 3D (tools/miniatura2_C_escena.html, three.js): cabaña en la nieve de noche, de lejos y con la puerta abierta.
Encima: la Mari Lwyd PEQUEÑA y a contraluz en la puerta, con el ojo rojo. Luego se trata como foto de cámara
(oscura, fría, con grano), con un CÍRCULO ROJO alrededor de la figura y un marco amarillo.
Uso: python3 tools/miniatura2_C_camara.py <plate3.png> [texto]   -> salida/v2_miniatura_C.png
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import v2 as V  # noqa: E402
from jager.fx import glow  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
plate = cairo.ImageSurface.create_from_png(sys.argv[1])
texto = sys.argv[2] if len(sys.argv) > 2 else ""
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
ctx.set_source_surface(plate, 0, 0); ctx.paint()
# la figura a contraluz en el hueco de la puerta (x 949-1107, y 446-731)
fig = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fc = cairo.Context(fig)
FX, FY, FS = 1030, 520, 0.42
V.horse_skull_mari(fc, FX, FY, FS, 0.9, 1.0)
fc.set_operator(cairo.OPERATOR_ATOP); fc.set_source_rgba(0.06, 0.04, 0.05, 0.82); fc.paint()
ctx.set_source_surface(fig, 0, 0); ctx.paint()
EYE = (FX + 7.6 * FS, FY - 94 * FS)
glow(ctx, EYE[0], EYE[1], 26, (1, 0.05, 0.02), 1.0)
ctx.arc(EYE[0], EYE[1], 5, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.2, 0.1); ctx.fill()
# aspecto de cámara: frío, oscuro y con grano
ctx.set_source_rgba(0.02, 0.05, 0.10, 0.35); ctx.paint()
g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.95)
g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.7); ctx.set_source(g); ctx.paint()
random.seed(7)
for _ in range(60000):
    x, y = random.random() * W, random.random() * H
    v = random.random()
    ctx.rectangle(x, y, 2, 2); ctx.set_source_rgba(v, v, v, 0.06); ctx.fill()
# círculo rojo a mano alrededor de la figura
ctx.save(); ctx.translate(1032, 585); ctx.rotate(-0.12)
for k, (rx, ry) in enumerate(((150, 205), (158, 198))):
    ctx.save(); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0.15 + k * 0.4, 2 * math.pi + 0.35 + k * 0.4); ctx.restore()
    ctx.set_source_rgb(0.95, 0.05, 0.05); ctx.set_line_width(13 - k * 4); ctx.stroke()
ctx.restore()
if texto:
    big_text(ctx, texto, 640, 160, 140, YEL, -4)
# marco amarillo
ctx.rectangle(14, 14, W - 28, H - 28); ctx.set_source_rgb(*YEL); ctx.set_line_width(28); ctx.stroke()
save(s, "v2_miniatura_C_texto.png" if texto else "v2_miniatura_C.png")
