"""Miniaturas de L2 «objetos de cada día» según ESTILO.md (D-044) y la decisión de Muse (23-12), sin Jager.
A: vaquero en primer plano con el bolsillito en círculo rojo y «¿PARA QUÉ?».
B: capuchón de boli gigante con el agujero en círculo rojo y «NO ES DISEÑO».
Uso: python3 tools/miniatura_L2.py -> salida/L2_miniatura_A.png, salida/L2_miniatura_B.png
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager.fx import vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080
DENIM = (0.17, 0.30, 0.52)
HILO = (0.93, 0.62, 0.22)
COBRE = (0.78, 0.48, 0.25)


def denim(ctx):
    ctx.set_source_rgb(*DENIM); ctx.paint()
    random.seed(1)
    for i in range(-H, W, 6):                                  # sarga diagonal
        ctx.move_to(i, 0); ctx.line_to(i + H, H)
        ctx.set_source_rgba(1, 1, 1, 0.035 + 0.03 * random.random()); ctx.set_line_width(2); ctx.stroke()
    for _ in range(9000):
        ctx.rectangle(random.random() * W, random.random() * H, 3, 1.5)
        ctx.set_source_rgba(0.9, 0.95, 1, 0.08 * random.random()); ctx.fill()


def costura(ctx, pts, close=False, w=5):
    ctx.save(); ctx.set_dash([18, 10]); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close:
        ctx.close_path()
    ctx.set_source_rgb(*HILO); ctx.set_line_width(w); ctx.stroke(); ctx.restore()


def remache(ctx, x, y, r=22):
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, 2, x, y, r)
    g.add_color_stop_rgb(0, 1.0, 0.85, 0.6); g.add_color_stop_rgb(1, *COBRE)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(0, 0, 0, 0.5); ctx.set_line_width(2); ctx.stroke()


def circulo(ctx, cx, cy, rx, ry):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.1)
    for k, (a, b) in enumerate(((rx, ry), (rx + 8, ry - 7))):
        ctx.save(); ctx.scale(a, b); ctx.arc(0, 0, 1, 0.15 + k * 0.4, 2 * math.pi + 0.35 + k * 0.4); ctx.restore()
        ctx.set_source_rgb(0.95, 0.05, 0.05); ctx.set_line_width(16 - k * 5); ctx.stroke()
    ctx.restore()


# ---------------- A · el bolsillito
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
denim(ctx)
# boca del bolsillo grande (curva) y cintura
ctx.move_to(-50, 120); ctx.curve_to(500, 160, 900, 420, 1050, 1150)
ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(26); ctx.stroke()
costura(ctx, [(-50, 150), (300, 175), (600, 290), (850, 520), (1000, 820), (1080, 1150)])
ctx.rectangle(0, 0, W, 70); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
costura(ctx, [(0, 62), (W, 62)])
# trabilla y botón de la cintura
ctx.rectangle(560, 0, 70, 190); ctx.set_source_rgb(*DENIM); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(5); ctx.stroke()
costura(ctx, [(572, 0), (572, 180)], w=4); costura(ctx, [(618, 0), (618, 180)], w=4)
gbt = cairo.RadialGradient(1700, 70, 5, 1720, 90, 90); gbt.add_color_stop_rgb(0, 0.95, 0.95, 0.95); gbt.add_color_stop_rgb(1, 0.45, 0.45, 0.48)
ctx.arc(1720, 90, 80, 0, 2 * math.pi); ctx.set_source(gbt); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(5); ctx.stroke()
ctx.arc(1720, 90, 55, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(4); ctx.stroke()
# bolsillito (el del reloj)
px, py, pw, ph = 980, 250, 430, 330
ctx.rectangle(px, py, pw, ph); ctx.set_source_rgba(0.9, 0.95, 1, 0.06); ctx.fill()
ctx.move_to(px, py); ctx.line_to(px + pw, py); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.set_line_width(14); ctx.stroke()
costura(ctx, [(px + 12, py + 26), (px + pw - 12, py + 26)])
costura(ctx, [(px + 12, py), (px + 12, py + ph), (px + pw - 12, py + ph), (px + pw - 12, py)])
remache(ctx, px + 14, py + 10); remache(ctx, px + pw - 14, py + 10)
remache(ctx, 300, 165, 26)
circulo(ctx, px + pw / 2, py + ph / 2, 330, 260)
big_text(ctx, "¿PARA QUÉ?", 520, 880, 170, YEL, -4)
vignette(ctx, W, H, 0.45)
save(s, "L2_miniatura_A.png")

# ---------------- B · el capuchón del boli
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.95, 0.93, 0.88); g.add_color_stop_rgb(1, 0.80, 0.78, 0.72)
ctx.set_source(g); ctx.paint()
ctx.save(); ctx.translate(960, 600); ctx.rotate(-0.42)
# capuchón: cuerpo cónico azul con clip
L, R1, R2 = 1500, 150, 95
ctx.move_to(-L / 2, -R1); ctx.line_to(L / 2 - 120, -R2); ctx.curve_to(L / 2 + 10, -R2, L / 2 + 10, R2, L / 2 - 120, R2)
ctx.line_to(-L / 2, R1); ctx.close_path()
gb = cairo.LinearGradient(0, -R1, 0, R1)
gb.add_color_stop_rgb(0, 0.30, 0.45, 0.95); gb.add_color_stop_rgb(0.35, 0.55, 0.70, 1.0); gb.add_color_stop_rgb(1, 0.05, 0.15, 0.55)
ctx.set_source(gb); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.7); ctx.set_line_width(6); ctx.stroke()
# clip
ctx.move_to(-L / 2 + 120, -R1 + 40); ctx.line_to(L / 2 - 260, -R2 + 10); ctx.line_to(L / 2 - 300, -R2 - 30); ctx.line_to(-L / 2 + 120, -R1 + 5)
ctx.close_path(); ctx.set_source_rgb(0.12, 0.25, 0.75); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.7); ctx.set_line_width(5); ctx.stroke()
# agujero en la punta
hx = L / 2 - 45
ctx.save(); ctx.translate(hx, 0); ctx.scale(0.55, 1)
ctx.arc(0, 0, 46, 0, 2 * math.pi); ctx.set_source_rgb(0.02, 0.03, 0.08); ctx.fill()
ctx.restore()
ctx.restore()
# posición del agujero en pantalla
a = -0.42; hx_s = 960 + math.cos(a) * hx; hy_s = 600 + math.sin(a) * hx
circulo(ctx, hx_s, hy_s, 170, 150)
big_text(ctx, "NO ES", 430, 690, 200, (1, 1, 1), -4)
big_text(ctx, "DISEÑO", 470, 900, 200, YEL, -4)
vignette(ctx, W, H, 0.35)
save(s, "L2_miniatura_B.png")
