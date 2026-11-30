"""Genera la hoja de personaje de Jager (salida/jager_hoja_personaje.png)."""
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import EXPRESSIONS, Pose, world_joints, draw_jager, paper_background, pose, shadow, text  # noqa: E402
from jager import rig  # noqa: E402

W, H = 3840, 2160   # 4K para revisar detalles
OUT = os.path.join(os.path.dirname(__file__), "..", "salida", "jager_hoja_personaje.png")

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surf)
paper_background(ctx, W, H)

text(ctx, "JAGER", 120, 200, 150, align="left", family="Inter Display")
text(ctx, "Hoja de personaje · narrador del canal", 125, 280, 56,
     color=(0.35, 0.33, 0.30), weight=cairo.FONT_WEIGHT_NORMAL, align="left")

# --- Figura principal -----------------------------------------------------
gy = 1250
shadow(ctx, 520, gy + 8, 150)
draw_jager(ctx, Pose(x=520, ground=gy, scale=2.6))
text(ctx, "De frente · escala de referencia", 520, gy + 110, 40,
     color=(0.35, 0.33, 0.30), weight=cairo.FONT_WEIGHT_NORMAL)

# Perfiles
for i, f in enumerate((1, -1)):
    x = 1100 + i * 380
    shadow(ctx, x, gy + 6, 100)
    draw_jager(ctx, Pose(x=x, ground=gy, scale=1.9, facing=f, look_x=f))
text(ctx, "Perfil derecho / izquierdo", 1290, gy + 110, 40,
     color=(0.35, 0.33, 0.30), weight=cairo.FONT_WEIGHT_NORMAL)

# --- Paleta ---------------------------------------------------------------
pal = [("Trazo", rig.INK), ("Cabeza", rig.SKIN), ("Sombrero", rig.HAT),
       ("Cinta", rig.BAND), ("Pluma", rig.FEATHER)]
text(ctx, "Paleta fija", 125, 1520, 48, align="left")
for i, (name, col) in enumerate(pal):
    x = 125 + i * 270
    ctx.rectangle(x, 1560, 220, 120)
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*rig.INK)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, name, x + 110, 1730, 36, weight=cairo.FONT_WEIGHT_NORMAL)

text(ctx, "Rasgo distintivo: sombrero tirolés verde con pluma roja (jäger = cazador).",
     125, 1860, 40, color=(0.35, 0.33, 0.30), weight=cairo.FONT_WEIGHT_NORMAL, align="left")
text(ctx, "Trazo redondeado de 9 px a escala 1 · cabeza blanca con contorno · manos en bola.",
     125, 1920, 40, color=(0.35, 0.33, 0.30), weight=cairo.FONT_WEIGHT_NORMAL, align="left")

# --- Expresiones ----------------------------------------------------------
text(ctx, "Expresiones", 2020, 400, 56, align="left")
names = [n for n in EXPRESSIONS if n != "hablando"]
for i, n in enumerate(names):
    col, row = i % 4, i // 4
    cx, cy = 2150 + col * 430, 640 + row * 390
    ctx.save()
    # Solo la cabeza: dibujamos a Jager grande y recortamos
    p = Pose(x=cx, ground=0, scale=2.5, expr=n)
    head_y = world_joints(p)["head"][1]
    p = p.copy(ground=cy - 10 - head_y)          # centra la cabeza en cy-10
    ctx.rectangle(cx - 190, cy - 230, 380, 330)
    ctx.clip()
    draw_jager(ctx, p)
    ctx.restore()
    label = {"picaro": "pícaro"}.get(n, n)
    text(ctx, label, cx, cy + 150, 40, weight=cairo.FONT_WEIGHT_NORMAL)

# --- Poses ----------------------------------------------------------------
text(ctx, "Poses", 2020, 1430, 56, align="left")
pnames = ["saludo", "senalar", "pensando", "sorpresa", "encogerse", "jarras", "miedo", "celebrar"]
for i, n in enumerate(pnames):
    cx = 2120 + i * 215
    gy2 = 1920
    shadow(ctx, cx, gy2 + 4, 55)
    draw_jager(ctx, pose(n, Pose(x=cx, ground=gy2, scale=1.05)))
    label = {"senalar": "señalar"}.get(n, n)
    text(ctx, label, cx, gy2 + 70, 32, weight=cairo.FONT_WEIGHT_NORMAL)

surf.write_to_png(OUT)
print("ok", os.path.abspath(OUT))
