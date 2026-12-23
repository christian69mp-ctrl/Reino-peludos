"""Miniaturas D-044 de v09 «7 días sin dormir», v10 «Trabajos asquerosos» y v12 «Modas peligrosas», sin Jager.
A = cara u objeto grande + ≤3 palabras; C = estilo cámara (oscuro, grano, círculo rojo, marco amarillo).
Cada texto sale del contenido del vídeo y no repite el título.
Uso: python3 tools/miniatura_9_10_12.py -> salida/v{9,10,12}_miniatura_{A3,C}.png
"""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import v9, v10, v12  # noqa: E402
from jager.fx import glow, vignette  # noqa: E402
from miniatura import YEL, big_text, save  # noqa: E402

W, H = 1920, 1080


def lienzo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)


def oscurecer(ctx, a=0.25, borde=0.7):
    ctx.set_source_rgba(0, 0, 0, a); ctx.paint()
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.95)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, borde); ctx.set_source(g); ctx.paint()


def grano(ctx, n=60000, a=0.06):
    random.seed(11)
    for _ in range(n):
        v = random.random(); ctx.rectangle(random.random() * W, random.random() * H, 2, 2)
        ctx.set_source_rgba(v, v, v, a); ctx.fill()


def circulo(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.08)
    for k in range(2):
        ctx.save(); ctx.scale(rx + k * 10, ry - k * 8); ctx.arc(0, 0, 1, 0.15 + k * 0.4, 2 * math.pi + 0.35 + k * 0.4); ctx.restore()
        ctx.set_source_rgb(0.95, 0.05, 0.05); ctx.set_line_width(14 - k * 4); ctx.stroke()
    ctx.restore()


def marco(ctx):
    ctx.rectangle(14, 14, W - 28, H - 28); ctx.set_source_rgb(*YEL); ctx.set_line_width(28); ctx.stroke()


# ================= v09 · A: ojo inyectado en sangre (día 3: alucinaciones)
s, ctx = lienzo()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.10, 0.06, 0.16); g.add_color_stop_rgb(1, 0.03, 0.02, 0.06)
ctx.set_source(g); ctx.paint()
ex, ey, es = 1180, 600, 3.3
ctx.save(); ctx.translate(ex, ey + 150); ctx.scale(680, 160); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
ctx.set_source_rgba(0.35, 0.15, 0.40, 0.75); ctx.fill()                      # ojeras
v12.big_eye(ctx, ex, ey, es, pupil=0.55)
random.seed(4)
ctx.save(); ctx.translate(ex, ey); ctx.scale(es, es)
ctx.move_to(-200, 0); ctx.curve_to(-100, -120, 100, -120, 200, 0); ctx.curve_to(100, 120, -100, 120, -200, 0); ctx.clip()
for _ in range(26):                                                          # venas rojas
    a = random.uniform(0, 2 * math.pi); r0 = 190; x, y = r0 * math.cos(a), r0 * 0.6 * math.sin(a)
    ctx.move_to(x, y)
    for _ in range(4):
        x += (-x) * 0.18 + random.uniform(-14, 14); y += (-y) * 0.18 + random.uniform(-14, 14); ctx.line_to(x, y)
    ctx.set_source_rgba(0.85, 0.08, 0.10, 0.75); ctx.set_line_width(random.uniform(1.5, 3.5)); ctx.stroke()
ctx.set_source_rgba(0.9, 0.2, 0.2, 0.12); ctx.paint()
ctx.restore()
big_text(ctx, "ALUCINAS", 640, 170, 200, YEL, -5)
vignette(ctx, W, H, 0.45)
save(s, "v9_miniatura_A3.png")

# ================= v09 · C: dormitorio a oscuras, una araña que no existe
s, ctx = lienzo()
v9.dormitorio(ctx, 0.0, night=True)
oscurecer(ctx, 0.45, 0.75)
for k in range(3):                                                           # luz de luna en la pared
    ctx.save(); ctx.translate(1000, 470); ctx.scale(330 - k * 70, 230 - k * 50); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.55, 0.65, 0.95, 0.10 + k * 0.05); ctx.fill()
v9.spider(ctx, 1000, 470, 1.9, 0.0, alpha=1.0)
v9.alarm_clock(ctx, 330, 820, 1.1, 0.0)
glow(ctx, 330, 800, 120, (1, 0.3, 0.3), 0.35)
grano(ctx)
circulo(ctx, 1000, 480, 260, 210)
big_text(ctx, "NO ESTÁ AHÍ", 760, 170, 160, YEL, -4)
marco(ctx)
save(s, "v9_miniatura_C.png")

# ================= v10 · A: la matula del médico que probaba orina
s, ctx = lienzo()
v10.consulta(ctx, 0.0)
oscurecer(ctx, 0.45, 0.6)
glow(ctx, 1260, 600, 420, (1, 0.85, 0.2), 0.45)
v10.urine_flask(ctx, 1260, 580, 3.4, 0.0, level=0.75)
v10.spoon(ctx, 820, 760, 2.2, ang=0.5)
big_text(ctx, "LA PROBABA", 700, 200, 190, YEL, -5)
vignette(ctx, W, H, 0.45)
save(s, "v10_miniatura_A3.png")

# ================= v10 · C: cloaca a la luz del farol, una moneda en el fango
s, ctx = lienzo()
v10.cloaca(ctx, 0.0, light_x=520)
v10.lantern(ctx, 420, 520, 1.6, 0.0)
glow(ctx, 420, 520, 260, (1, 0.8, 0.4), 0.45)
for x, y, f in ((900, 860, 1), (1600, 900, -1)):
    v10.rat(ctx, x, y, 1.0, 0.0, facing=f)
oscurecer(ctx, 0.2, 0.7)
v10.coin(ctx, 1320, 905, 34, "")
glow(ctx, 1320, 905, 70, (1, 0.85, 0.3), 0.7)
grano(ctx)
circulo(ctx, 1320, 900, 170, 120)
big_text(ctx, "¿UNA MONEDA?", 1000, 200, 160, YEL, -4)
marco(ctx)
save(s, "v10_miniatura_C.png")

# ================= v12 · A: bote de crema de radio que brilla
s, ctx = lienzo()
ctx.set_source_rgb(0.03, 0.05, 0.04); ctx.paint()
glow(ctx, 1250, 560, 560, v12.RADIUM, 0.55)
v12.radium_jar(ctx, 1250, 600, 3.6, label="CREMA", lt=0.0)
big_text(ctx, "EN LA CARA", 680, 200, 190, YEL, -5)
vignette(ctx, W, H, 0.45)
save(s, "v12_miniatura_A3.png")

# ================= v12 · C: el papel pintado verde (arsénico)
s, ctx = lienzo()
v12.cuarto_verde(ctx, 0.0)
v12.candle(ctx, 360, 760, 1.6, 0.0)
glow(ctx, 360, 690, 280, (1, 0.8, 0.4), 0.4)
oscurecer(ctx, 0.35, 0.75)
px, py = 1000, 560                                                            # papel que se despega y suelta polvo
ctx.move_to(px - 150, py - 110); ctx.line_to(px + 120, py - 130); ctx.curve_to(px + 60, py - 20, px + 40, py + 60, px - 60, py + 120)
ctx.curve_to(px - 110, py + 20, px - 120, py - 40, px - 150, py - 110); ctx.close_path()
ctx.set_source_rgb(0.62, 0.55, 0.42); ctx.fill()                              # yeso de detrás
ctx.move_to(px + 120, py - 130); ctx.curve_to(px + 200, py - 40, px + 150, py + 80, px - 60, py + 120)
ctx.curve_to(px + 60, py + 40, px + 70, py - 40, px + 120, py - 130); ctx.close_path()
ctx.set_source_rgb(0.20, 0.55, 0.25); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(3); ctx.stroke()
random.seed(9)
for _ in range(140):
    x = px + random.gauss(40, 70); y = py + 60 + abs(random.gauss(0, 150))
    ctx.arc(x, y, random.uniform(1.5, 4.5), 0, 2 * math.pi); ctx.set_source_rgba(0.35, 0.95, 0.45, random.uniform(0.4, 0.9)); ctx.fill()
glow(ctx, px + 40, py + 120, 160, (0.4, 1, 0.5), 0.25)
grano(ctx)
circulo(ctx, 1010, 580, 270, 230)
big_text(ctx, "ES VENENO", 700, 190, 170, YEL, -4)
marco(ctx)
save(s, "v12_miniatura_C.png")
