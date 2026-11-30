"""Genera las hojas de referencia de Jager en salida/:
  - jager_hoja_personaje.png  (diseño, vistas, paleta, manos)
  - jager_expresiones.png     (todas las expresiones)
  - jager_poses.png           (todas las poses)
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import (EXPRESSIONS, HANDS, POSES, Pose, draw_jager, paper_background,  # noqa: E402
                   pose, shadow, text, world_joints)
from jager import rig  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "salida")
W, H = 3840, 2160
GREY = (0.35, 0.33, 0.30)
LIGHT = cairo.FONT_WEIGHT_NORMAL
LABELS = {"senalar": "señalar", "senalar_izq": "señalar izq.", "senalar_arriba": "señalar arriba",
          "senalar_abajo": "señalar abajo", "senalarse": "señalarse", "picaro": "pícaro",
          "guino": "guiño", "biceps": "bíceps", "saludo_doble": "saludo doble",
          "explicar_uno": "explicar (1 mano)", "pulgar_arriba": "pulgar arriba",
          "doble_pulgar": "doble pulgar", "brazos_cruzados": "brazos cruzados",
          "mirar_lejos": "mirar lejos", "puno": "puño"}


def lab(n):
    return LABELS.get(n, n.replace("_", " "))


def new_sheet(title, subtitle):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    paper_background(ctx, W, H)
    text(ctx, title, 120, 190, 140, align="left", family="Inter Display")
    text(ctx, subtitle, 125, 270, 52, color=GREY, weight=LIGHT, align="left")
    return surf, ctx


# --- 1. Diseño ---------------------------------------------------------------
surf, ctx = new_sheet("JAGER", "Hoja de personaje · narrador del canal")
gy = 1480
views = [(0, "De frente"), (1, "Perfil"), (2, "Espalda"), (-1, "Perfil")]
for i, (f, name) in enumerate(views):
    x = 380 + i * 620
    shadow(ctx, x, gy + 8, 150)
    draw_jager(ctx, Pose(x=x, ground=gy, scale=3.0, facing=f, look_x=f if f in (1, -1) else 0))
    text(ctx, name, x, gy + 110, 46, color=GREY, weight=LIGHT)

# manos
text(ctx, "Manos", 2700, 420, 56, align="left")
for i, h in enumerate(HANDS):
    col, row = i % 3, i // 3
    cx, cy = 2800 + col * 330, 600 + row * 330
    p = Pose(x=0, ground=0, scale=4.0, arm_r_up=90, arm_r_lo=0, hand_r=h)
    hand = world_joints(p)["hand_r"]
    p = p.copy(x=cx - hand[0] + 20, ground=cy - hand[1])
    ctx.save()
    ctx.rectangle(cx - 140, cy - 120, 300, 230)
    ctx.clip()
    draw_jager(ctx, p)
    ctx.restore()
    text(ctx, lab(h), cx + 10, cy + 150, 40, weight=LIGHT)

pal = [("Trazo", rig.INK), ("Pelo", rig.HAIR), ("Mechas", rig.STREAK), ("Camiseta", rig.SHIRT),
       ("Pantalón", rig.SHORTS), ("Franja", rig.WEB_G), ("Franja", rig.WEB_R),
       ("Zapatilla", rig.SHOE_RED), ("Calcetín", rig.SOCK)]
text(ctx, "Paleta fija", 2700, 1360, 56, align="left")
for i, (name, col) in enumerate(pal):
    cx = 2700 + (i % 5) * 210
    cy = 1410 + (i // 5) * 230
    ctx.rectangle(cx, cy, 170, 110)
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*rig.INK)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, name, cx + 85, cy + 160, 34, weight=LIGHT)

notes = ["Pelo castaño peinado hacia atrás con mechas rubias · camiseta de fútbol negra con ribetes blancos",
         "Espalda: «NATOS Y WAOR» y dorsal 69 · pantalón corto beige con franja verde-roja-verde",
         "Zapatillas de bota alta blancas/rojas/negras · calcetines blancos altos · sin logotipos de marca"]
for k, n in enumerate(notes):
    text(ctx, n, 125, 1790 + k * 62, 42, color=GREY, weight=LIGHT, align="left")
surf.write_to_png(os.path.join(OUT, "jager_hoja_personaje.png"))

# --- 2. Expresiones ----------------------------------------------------------
names = [n for n in EXPRESSIONS if n != "hablando"]
surf, ctx = new_sheet("Expresiones", f"{len(names)} caras + boca sincronizada con la voz")
cols = 8
for i, n in enumerate(names):
    col, row = i % cols, i // cols
    cx, cy = 300 + col * 465, 560 + row * 540
    p = Pose(x=cx, ground=0, scale=4.0, expr=n)
    p = p.copy(ground=cy - world_joints(p)["head"][1])
    ctx.save()
    ctx.rectangle(cx - 215, cy - 245, 430, 440)
    ctx.clip()
    draw_jager(ctx, p)
    ctx.restore()
    text(ctx, lab(n), cx, cy + 250, 44, weight=LIGHT)
surf.write_to_png(os.path.join(OUT, "jager_expresiones.png"))

# --- 3. Poses ----------------------------------------------------------------
names = list(POSES)
surf, ctx = new_sheet("Poses", f"{len(names)} poses + acciones animadas (andar, correr, saltar, "
                               "aplaudir, bailar, reír, gesticular al hablar)")
cols = 11
rows = math.ceil(len(names) / cols)
for i, n in enumerate(names):
    col, row = i % cols, i // cols
    cx = 200 + col * 344
    gy = 720 + row * 430
    shadow(ctx, cx, gy + 4, 70)
    draw_jager(ctx, pose(n, Pose(x=cx, ground=gy, scale=1.05)))
    text(ctx, lab(n), cx, gy + 62, 34, weight=LIGHT)
surf.write_to_png(os.path.join(OUT, "jager_poses.png"))
print("ok")
