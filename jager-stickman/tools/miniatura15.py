"""Miniaturas del vídeo 15 (Lejano Oeste), estilo comparación verde/rojo."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(__file__))
import miniatura_formatos as MF  # noqa: E402
import miniatura_pro as MP  # noqa: E402
from jager import v15 as V  # noqa: E402
from jager.fx import rounded, text_center  # noqa: E402
from miniatura import save  # noqa: E402

W, H = 1920, 1080


def split(ctx):
    ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgb(0.25, 0.70, 0.35); ctx.fill()
    ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgb(0.80, 0.12, 0.12); ctx.fill()
    for k in range(14):
        ctx.save(); ctx.translate(W * 0.75, H * 0.55); ctx.rotate(k * math.pi / 7)
        ctx.move_to(0, 0); ctx.arc(0, 0, 1600, -0.07, 0.07); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill(); ctx.restore()


def vs(ctx):
    ctx.arc(960, 540, 110, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*MP.INK); ctx.set_line_width(12); ctx.stroke()
    text_center(ctx, "VS", 960, 545, 100, MP.INK, "Inter Display")


def tooth(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, -110); ctx.curve_to(-110, 0, -80, 80, -55, 160); ctx.line_to(-20, 60); ctx.line_to(20, 60); ctx.line_to(55, 160)
    ctx.curve_to(80, 80, 110, 0, 90, -110); ctx.curve_to(40, -150, -40, -150, -90, -110); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*MP.INK); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()


# A: dentista de hoy (sillón limpio y diente brillante) vs Doc Holliday (alicates + revólver)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
split(ctx)
tooth(ctx, 480, 520, 1.8)
for k in range(4):
    a = k * math.pi / 2 + 0.6
    ctx.move_to(480 + math.cos(a) * 260, 500 + math.sin(a) * 260); ctx.line_to(480 + math.cos(a) * 320, 500 + math.sin(a) * 320)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
def big_pliers(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.move_to(0, 0); ctx.curve_to(d * 40, 120, d * 70, 220, d * 60, 330)
        ctx.set_source_rgb(*MP.INK); ctx.set_line_width(46); ctx.set_line_cap(1); ctx.stroke_preserve()
        ctx.set_source_rgb(0.62, 0.40, 0.20); ctx.set_line_width(30); ctx.stroke()
        ctx.move_to(0, 0); ctx.curve_to(-d * 30, -40, -d * 40, -90, -d * 18, -140)
        ctx.set_source_rgb(*MP.INK); ctx.set_line_width(40); ctx.stroke_preserve()
        ctx.set_source_rgb(0.70, 0.72, 0.76); ctx.set_line_width(26); ctx.stroke()
    ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.set_source_rgb(*MP.INK); ctx.fill()
    ctx.restore()
tooth(ctx, 1330, 300, 0.7)
big_pliers(ctx, 1330, 520, 1.3)
V.revolver(ctx, 1620, 640, 2.0, -0.4)
MF.check_mark(ctx, 780, 230, 80, True); MF.check_mark(ctx, 1760, 230, 80, False)
MP.big_text(ctx, "DENTISTA HOY", 480, 970, 100, (1, 1, 1), -3)
MP.big_text(ctx, "EN EL OESTE", 1440, 970, 115, MP.YEL, -3)
vs(ctx)
save(s, "v15_miniatura_A.png")

# B: película vs realidad: duelo (✓ en el cine) vs vaca (la realidad)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
split(ctx)
V.revolver(ctx, 420, 520, 3.0, -0.2)
V.longhorn(ctx, 1350, 900, 2.3, 1.0, 1, 0, (0.78, 0.50, 0.30))
MP.big_text(ctx, "PELÍCULAS", 480, 970, 110, (1, 1, 1), -3)
MP.big_text(ctx, "REALIDAD", 1440, 970, 130, MP.YEL, -3)
vs(ctx)
save(s, "v15_miniatura_B.png")
