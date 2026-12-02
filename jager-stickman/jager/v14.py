"""Inventos y decorados del vídeo 14 (Los 10 inventos más absurdos de la historia)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, lerp_col
from .fx import GOLD, glow, rounded, text_center

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
ABSURD = (0.62, 0.25, 0.95)
BLUEPRINT = (0.12, 0.30, 0.62)
METAL = (0.70, 0.72, 0.76)
METAL_D = (0.45, 0.47, 0.52)
WOOD = (0.55, 0.37, 0.22)
CREAM = (0.97, 0.94, 0.86)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# Patente (sello de la serie: cada invento aparece primero como patente)
# =============================================================================
def patent(ctx, x, y, s, u, title, year, draw=None):
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k); ctx.rotate(-0.04)
    rounded(ctx, -230, -300, 460, 600, 8); ctx.set_source_rgb(*BLUEPRINT); ctx.fill_preserve(); _o(ctx, 5)
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(1.5)
    for i in range(-220, 230, 40):
        ctx.move_to(i, -290); ctx.line_to(i, 290)
    for j in range(-290, 300, 40):
        ctx.move_to(-220, j); ctx.line_to(220, j)
    ctx.stroke()
    text_center(ctx, "PATENTE", 0, -250, 34, (1, 1, 1), "Inter Display", outline=0)
    text_center(ctx, title, 0, -205, 26, (0.85, 0.92, 1.0), "Inter Display", outline=0)
    if draw:
        ctx.save(); ctx.translate(0, 20); draw(ctx); ctx.restore()
    text_center(ctx, str(year), 0, 255, 40, (1, 1, 1), "Inter Display", outline=0)
    ctx.restore()


def blueprint_stroke(ctx, w=4):
    ctx.set_source_rgb(0.92, 0.96, 1.0); ctx.set_line_width(w); ctx.stroke()


# =============================================================================
# Nº 10 · sombrero que saluda solo
# =============================================================================
def tipping_hat(ctx, x, y, s=1.0, tip=0.0, col=(0.15, 0.15, 0.18), gears=False, lt=0.0):
    """Sombrero de copa; tip 0..1 lo levanta, lo gira y lo devuelve."""
    up = math.sin(min(1, max(0, tip)) * math.pi)
    ctx.save(); ctx.translate(x, y - 130 * s * up); ctx.rotate(-0.45 * up); ctx.scale(s, s)
    _ell(ctx, 0, 0, 110, 22); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -70, -170, 140, 170, 10); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-70, -40, 140, 22); ctx.set_source_rgb(0.6, 0.15, 0.15); ctx.fill()
    if gears:
        for (gx, gy, r, sp) in ((-28, -100, 26, 1), (20, -80, 18, -1.4)):
            ctx.save(); ctx.translate(gx, gy); ctx.rotate(lt * 3 * sp)
            for k in range(8):
                a = k * math.pi / 4
                ctx.rectangle(math.cos(a) * r - 4, math.sin(a) * r - 4, 8, 8)
            ctx.arc(0, 0, r * 0.8, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
            ctx.arc(0, 0, r * 0.3, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.restore()
    ctx.restore()


def hat_patent(c):
    c.move_to(-120, 60); c.curve_to(-120, 80, 120, 80, 120, 60); blueprint_stroke(c)
    c.rectangle(-70, -120, 140, 180); blueprint_stroke(c)
    for (gx, gy, r) in ((-25, -40, 30), (30, 10, 22)):
        c.arc(gx, gy, r, 0, 2 * math.pi); blueprint_stroke(c, 3)
    c.move_to(-25, -40); c.line_to(30, 10); c.line_to(60, 70); blueprint_stroke(c, 3)


# =============================================================================
# Nº 9 · gafas para gallinas
# =============================================================================
def chicken(ctx, x, ground, s=1.0, lt=0.0, facing=1, glasses=0.0, peck=0.0, col=(0.98, 0.96, 0.92)):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    for dx in (-20, 20):                                       # patas
        ctx.move_to(dx, -70); ctx.line_to(dx, 0); ctx.line_to(dx + 22, 4)
        ctx.set_source_rgb(0.95, 0.65, 0.15); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
    _ell(ctx, -10, -130, 95, 70); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-95, -150); ctx.curve_to(-150, -210, -140, -120, -100, -110); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)                     # cola
    ctx.move_to(-40, -130); ctx.curve_to(-10, -100, 30, -110, 40, -140); _o(ctx, 3)   # ala
    ctx.save(); ctx.translate(55, -190); ctx.rotate(0.6 * peck)
    _ell(ctx, 0, 0, 48, 46); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(3):                                         # cresta
        ctx.arc(-18 + k * 16, -44, 13, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.15, 0.15); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(44, -6); ctx.line_to(80, 6); ctx.line_to(44, 16); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.70, 0.15); ctx.fill_preserve(); _o(ctx, 3)       # pico
    _ell(ctx, 32, 30, 9, 16); ctx.set_source_rgb(0.9, 0.15, 0.15); ctx.fill()    # barbilla
    ctx.arc(18, -8, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()     # ojo
    if glasses > 0:
        ctx.save(); ctx.translate(0, -60 * (1 - glasses))
        for gx in (8, 34):
            _ell(ctx, gx, -8, 15, 15); ctx.set_source_rgba(0.95, 0.25, 0.35, 0.75); ctx.fill_preserve(); _o(ctx, 3)
        ctx.move_to(23, -8); ctx.line_to(58, 4); _o(ctx, 4)                        # pasador por el pico
        ctx.restore()
    ctx.restore()
    ctx.restore()


def chicken_glasses_patent(c):
    for gx in (-50, 50):
        c.arc(gx, -20, 45, 0, 2 * math.pi); blueprint_stroke(c)
    c.move_to(-5, -20); c.line_to(5, -20); c.move_to(-40, 40); c.line_to(40, 40); c.line_to(0, 110); c.close_path(); blueprint_stroke(c)


# =============================================================================
# Nº 8 · piedra mascota
# =============================================================================
def pet_rock(ctx, x, y, s=1.0, face=False, lt=0.0, col=(0.62, 0.60, 0.58)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 20); ctx.curve_to(-80, -40, -20, -60, 10, -52); ctx.curve_to(60, -50, 85, -10, 70, 24)
    ctx.curve_to(50, 44, -50, 44, -70, 20); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    rnd = random.Random(2)
    for _ in range(8):
        ctx.arc(rnd.uniform(-50, 50), rnd.uniform(-35, 25), rnd.uniform(2, 5), 0, 2 * math.pi)
        ctx.set_source_rgba(0.35, 0.33, 0.30, 0.6); ctx.fill()
    if face:
        blink = 0.15 if (lt * 0.5) % 1 < 0.06 else 1
        for ex in (-20, 20):
            _ell(ctx, ex, -12, 7, 9 * blink); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(-14, 10); ctx.curve_to(-5, 18, 5, 18, 14, 10); _o(ctx, 3)
    ctx.restore()


def rock_box(ctx, x, ground, s=1.0, open_=1.0, rock=True, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-140, -130, 280, 130); ctx.set_source_rgb(0.86, 0.72, 0.50); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(3):                                         # agujeros para «respirar»
        ctx.arc(-80 + k * 80, -40, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill()
    text_center(ctx, "PET ROCK", 0, -95, 36, INK, "Inter Display", outline=0)
    for k in range(14):                                        # paja
        ctx.move_to(-130 + k * 19, -130); ctx.line_to(-120 + k * 19 + (k % 3) * 6, -150 - (k % 4) * 6)
        ctx.set_source_rgb(0.92, 0.78, 0.35); ctx.set_line_width(5); ctx.stroke()
    if rock:
        pet_rock(ctx, 0, -175, 1.1, True, lt)
    ctx.save(); ctx.translate(140, -130); ctx.rotate(-1.9 * open_)
    ctx.rectangle(-280, -10, 280, 12); ctx.set_source_rgb(0.80, 0.66, 0.44); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    ctx.restore()


def manual(ctx, x, y, s=1.0, lines=("SIÉNTATE", "QUIETA", "HAZTE EL MUERTO")):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.06)
    rounded(ctx, -150, -190, 300, 380, 10); ctx.set_source_rgb(*CREAM); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "MANUAL", 0, -140, 34, INK, "Inter Display", outline=0)
    for i, l in enumerate(lines):
        text_center(ctx, "✓ " + l if False else l, 0, -60 + i * 70, 28, INK, "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Nº 7 · máquina de hoyuelos
# =============================================================================
def dimple_machine(ctx, jp, press=1.0):
    """Armazón con muelle y dos bolitas apretando las mejillas (sobre una cabeza)."""
    from .rig import world_joints
    hx, hy = world_joints(jp)["head"]
    R = 40 * jp.scale
    ctx.save(); ctx.translate(hx, hy)
    ctx.move_to(-R * 1.05, -R * 0.1); ctx.curve_to(-R * 1.1, -R * 1.25, R * 1.1, -R * 1.25, R * 1.05, -R * 0.1)
    ctx.set_source_rgb(*INK); ctx.set_line_width(R * 0.16); ctx.stroke_preserve(); ctx.set_source_rgb(*METAL); ctx.set_line_width(R * 0.1); ctx.stroke()
    for d in (-1, 1):
        x0 = d * R * 1.05
        ctx.move_to(x0, -R * 0.1); ctx.line_to(x0, R * 0.32); ctx.set_source_rgb(*INK); ctx.set_line_width(R * 0.14); ctx.stroke_preserve(); ctx.set_source_rgb(*METAL); ctx.set_line_width(R * 0.08); ctx.stroke()
        bx = x0 - d * R * (0.18 + 0.12 * press)
        n = 6                                                  # muelle
        ctx.move_to(x0, R * 0.32)
        for k in range(1, n + 1):
            xx = x0 + (bx - x0) * k / n
            ctx.line_to(xx, R * 0.32 + (R * 0.08 if k % 2 else -R * 0.08))
        ctx.set_source_rgb(*INK); ctx.set_line_width(R * 0.05); ctx.stroke()
        ctx.arc(bx, R * 0.32, R * 0.15, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.25, 0.25); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.restore()


def dimple_patent(c):
    c.arc(0, -10, 90, 0, 2 * math.pi); blueprint_stroke(c)
    c.move_to(-110, -20); c.curve_to(-120, -140, 120, -140, 110, -20); blueprint_stroke(c, 5)
    for d in (-1, 1):
        c.move_to(d * 110, -20); c.line_to(d * 110, 30); c.line_to(d * 70, 30); blueprint_stroke(c, 3)
        c.arc(d * 60, 30, 12, 0, 2 * math.pi); blueprint_stroke(c, 3)


# =============================================================================
# Nº 6 · Dynasphere
# =============================================================================
def dynasphere(ctx, x, ground, r, rot=0.0, inner=None):
    """Rueda gigante; inner(ctx, cx, cy) dibuja al conductor dentro."""
    cy = ground - r
    ctx.save(); ctx.translate(x, cy)
    ctx.save(); ctx.rotate(rot)
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(math.cos(a) * r * 0.25, math.sin(a) * r * 0.25); ctx.line_to(math.cos(a) * r * 0.95, math.sin(a) * r * 0.95)
    ctx.set_source_rgba(0.35, 0.36, 0.40, 0.55); ctx.set_line_width(r * 0.025); ctx.stroke()
    ctx.restore()
    ctx.arc(0, 0, r * 0.25, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.62, 0.66, 0.35); ctx.fill()
    ctx.restore()
    if inner:
        inner(ctx, x, cy)
    ctx.save(); ctx.translate(x, cy)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(0.22, 0.22, 0.25); ctx.set_line_width(r * 0.09); ctx.stroke()
    ctx.save(); ctx.rotate(rot)
    for k in range(24):                                        # tacos del neumático
        a = k * math.pi / 12
        ctx.move_to(math.cos(a) * r * 0.955, math.sin(a) * r * 0.955); ctx.line_to(math.cos(a) * r * 1.05, math.sin(a) * r * 1.05)
    ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.025); ctx.stroke()
    ctx.restore()
    ctx.arc(0, 0, r * 1.045, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def dyna_patent(c):
    c.arc(0, 0, 150, 0, 2 * math.pi); blueprint_stroke(c, 5)
    c.arc(0, 0, 40, 0, 2 * math.pi); blueprint_stroke(c, 3)
    c.rectangle(-30, 0, 60, 60); blueprint_stroke(c, 3)
    for k in range(8):
        a = k * math.pi / 4
        c.move_to(math.cos(a) * 40, math.sin(a) * 40); c.line_to(math.cos(a) * 150, math.sin(a) * 150)
    blueprint_stroke(c, 2)


# =============================================================================
# Nº 5 · Smell-O-Vision
# =============================================================================
SCENTS = {"PERFUME": (0.95, 0.55, 0.85), "CAFÉ": (0.55, 0.35, 0.20), "PAN": (0.95, 0.80, 0.45)}


def scent_cloud(ctx, x, y, u, col, seed=0, s=1.0):
    if u <= 0:
        return
    rnd = random.Random(seed)
    for k in range(7):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, 60) * u * s
        _ell(ctx, x + math.cos(a) * d, y + math.sin(a) * d - 80 * u * s, (30 + 30 * u) * s, (24 + 20 * u) * s)
        ctx.set_source_rgba(*col, 0.45 * (1 - 0.5 * u)); ctx.fill()


def cinema(ctx, lt, scene_col=(0.25, 0.45, 0.70), tubes=True):
    _grad(ctx, (0.10, 0.04, 0.06), (0.22, 0.08, 0.10), 0, H)
    for x in (0, W - 180):                                     # cortinas
        ctx.rectangle(x, 0, 180, 900); ctx.set_source_rgb(0.62, 0.08, 0.10); ctx.fill()
        for k in range(5):
            ctx.rectangle(x + 18 + k * 34, 0, 8, 900); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rounded(ctx, 300, 70, 1320, 560, 10); ctx.set_source_rgb(0.95, 0.95, 0.92); ctx.fill()
    rounded(ctx, 320, 90, 1280, 520, 6); ctx.set_source_rgb(*scene_col); ctx.fill()
    glow(ctx, 960, 350, 700, (1, 1, 1), 0.08)
    for row in range(2):                                       # butacas
        y = 860 + row * 110
        for k in range(12):
            x = 60 + k * 160 + row * 40
            rounded(ctx, x, y - 120, 120, 120, 26); ctx.set_source_rgb(0.55, 0.08, 0.10); ctx.fill_preserve(); _o(ctx, 3)
            if tubes and row == 0:
                ctx.move_to(x + 60, y); ctx.line_to(x + 60, y + 40); ctx.set_source_rgb(*METAL); ctx.set_line_width(10); ctx.stroke()


# =============================================================================
# Nº 4 · Juicero
# =============================================================================
def juicero(ctx, x, ground, s=1.0, press=0.0, lt=0.0, wifi=True):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -150, -420, 300, 420, 30); ctx.set_source_rgb(0.96, 0.96, 0.97); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -120, -380, 240, 200, 16); ctx.set_source_rgb(0.85, 0.86, 0.88); ctx.fill_preserve(); _o(ctx, 3)
    py = -380 + 120 * press                                    # placa que aprieta
    ctx.rectangle(-110, py, 220, 24); ctx.set_source_rgb(*METAL_D); ctx.fill_preserve(); _o(ctx, 3)
    juice_bag(ctx, 0, -190, 0.8, press, inside=True)
    ctx.rectangle(-40, -150, 80, 40); ctx.set_source_rgb(0.85, 0.86, 0.88); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -60, -60, 120, 60, 10); ctx.set_source_rgb(0.92, 0.92, 0.94); ctx.fill_preserve(); _o(ctx, 3)
    if press > 0.2:                                            # chorrito
        ctx.rectangle(-5, -110, 10, 60 * min(1, press * 2)); ctx.set_source_rgb(0.45, 0.80, 0.25); ctx.fill()
    if wifi:
        for k in range(3):
            ctx.arc(110, -380, 14 + k * 14, -2.4, -0.75); ctx.set_source_rgb(0.25, 0.55, 0.95); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def juice_bag(ctx, x, y, s=1.0, squeeze=0.0, inside=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 + 0.25 * squeeze), s * (1 - 0.45 * squeeze))
    rounded(ctx, -100, -150, 200, 160, 22); ctx.set_source_rgb(0.95, 0.97, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -84, -110, 168, 108, 16); ctx.set_source_rgb(0.40, 0.78, 0.25); ctx.fill()
    rnd = random.Random(1)
    for _ in range(12):
        ctx.rectangle(rnd.uniform(-75, 60), rnd.uniform(-100, -20), 14, 12); ctx.set_source_rgba(0.85, 0.35, 0.25, 0.8); ctx.fill()
    if not inside:
        text_center(ctx, "PACK", 0, -130, 22, INK, "Inter Display", outline=0)
    ctx.restore()


def price_tag(ctx, x, y, s, text, col=(0.92, 0.15, 0.15)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12); ctx.scale(s, s)
    ctx.move_to(-130, -50); ctx.line_to(110, -50); ctx.line_to(150, 0); ctx.line_to(110, 50); ctx.line_to(-130, 50); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(110, 0, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    text_center(ctx, text, -10, 2, 54, (1, 1, 1), "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Nº 3 · ataúd de seguridad
# =============================================================================
def safety_grave(ctx, x, ground, s=1.0, pull=0.0, lt=0.0, person=None):
    """Corte del terreno: ataúd bajo tierra, cordel por un tubo hasta la campana."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-360, 0, 720, 520); ctx.set_source_rgb(0.36, 0.25, 0.17); ctx.fill()
    rnd = random.Random(6)
    for _ in range(30):
        ctx.arc(rnd.uniform(-350, 350), rnd.uniform(20, 500), rnd.uniform(4, 10), 0, 2 * math.pi)
        ctx.set_source_rgba(0.25, 0.17, 0.11, 0.8); ctx.fill()
    ctx.rectangle(-360, -8, 720, 16); ctx.set_source_rgb(0.30, 0.55, 0.25); ctx.fill()
    rounded(ctx, -240, 300, 480, 150, 20); ctx.set_source_rgb(0.42, 0.28, 0.16); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -220, 318, 440, 114, 14); ctx.set_source_rgb(0.18, 0.12, 0.08); ctx.fill()
    if person:
        ctx.save(); rounded(ctx, -220, 318, 440, 114, 14); ctx.clip(); person(ctx); ctx.restore()
    ctx.rectangle(-14, -10, 28, 330); ctx.set_source_rgb(*METAL); ctx.fill_preserve(); _o(ctx, 3)     # tubo
    ctx.move_to(-140, 370); ctx.line_to(0, 330 - 40 * pull); ctx.line_to(0, -300 + 20 * pull)
    ctx.set_source_rgb(0.95, 0.90, 0.75); ctx.set_line_width(4); ctx.stroke()                        # cordel
    ctx.move_to(-80, 0); ctx.line_to(-80, -330); ctx.line_to(80, -330); ctx.line_to(80, 0)
    ctx.set_source_rgb(*WOOD); ctx.set_line_width(14); ctx.stroke()                                  # soporte
    sw = 0.4 * math.sin(lt * 14) * pull
    ctx.save(); ctx.translate(0, -320); ctx.rotate(sw)
    ctx.move_to(-46, 70); ctx.curve_to(-46, -10, 46, -10, 46, 70); ctx.close_path()
    ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, 78, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    if pull > 0.3:
        for k in range(3):
            a = -0.9 + k * 0.4
            ctx.arc(0, -290, 80 + k * 24, a - 0.2, a + 0.2); ctx.set_source_rgba(1, 0.9, 0.4, 0.9); ctx.set_line_width(5); ctx.stroke()
            ctx.arc(0, -290, 80 + k * 24, math.pi - a - 0.2, math.pi - a + 0.2); ctx.stroke()
    ctx.restore()


# =============================================================================
# Nº 2 · el aislador
# =============================================================================
def isolator(ctx, jp, lt=0.0, tube_to=None):
    """Casco de madera y corcho sobre la cabeza, con rendijas y tubo de oxígeno."""
    from .rig import world_joints
    hx, hy = world_joints(jp)["head"]
    R = 40 * jp.scale
    ctx.save(); ctx.translate(hx, hy)
    rounded(ctx, -R * 1.25, -R * 1.35, R * 2.5, R * 2.5, R * 0.5); ctx.set_source_rgb(0.62, 0.44, 0.26); ctx.fill_preserve(); _o(ctx, 5)
    rnd = random.Random(3)
    for _ in range(40):
        ctx.arc(rnd.uniform(-R, R), rnd.uniform(-R * 1.2, R), R * 0.03, 0, 2 * math.pi); ctx.set_source_rgba(0.40, 0.27, 0.15, 0.6); ctx.fill()
    for ex in (-0.35, 0.35):                                   # rendijas
        rounded(ctx, (ex - 0.18) * R, -0.1 * R, 0.36 * R, 0.1 * R, 0.04 * R); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
    ctx.rectangle(-R * 1.3, R * 0.9, R * 2.6, R * 0.3); ctx.set_source_rgb(0.45, 0.30, 0.18); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    if tube_to:
        tx, ty = tube_to
        ctx.move_to(hx, hy + R * 0.7); ctx.curve_to(hx + R * 0.5, hy + R * 2.5, tx - 200, ty - 300, tx, ty)
        ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.set_line_width(R * 0.14); ctx.stroke()


def oxygen_tank(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -55, -380, 110, 380, 50); ctx.set_source_rgb(0.25, 0.55, 0.35); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(-20, -420, 40, 44); ctx.set_source_rgb(*METAL); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "O₂", 0, -200, 60, (1, 1, 1), "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Nº 1 · jaula para bebés
# =============================================================================
def baby(ctx, x, y, s=1.0, lt=0.0, happy=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 40, 46, 40); ctx.set_source_rgb(0.85, 0.92, 1.0); ctx.fill_preserve(); _o(ctx, 3)    # pelele
    ctx.arc(0, -20, 40, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-6, -60); ctx.curve_to(0, -72, 10, -66, 6, -58); _o(ctx, 3)                            # rizo
    for ex in (-13, 13):
        ctx.arc(ex, -24, 4.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if happy:
        ctx.move_to(-12, -6); ctx.curve_to(-6, 4, 6, 4, 12, -6); _o(ctx, 3)
    else:
        ctx.arc(0, -2, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for d in (-1, 1):
        ctx.arc(d * 24, -12, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.55, 0.6, 0.6); ctx.fill()
    a = math.sin(lt * 5) * 0.4
    for d in (-1, 1):
        ctx.move_to(d * 30, 20); ctx.line_to(d * (54 + 6 * math.sin(lt * 5 + d)), 2 + 10 * a * d); _o(ctx, 8)
    ctx.restore()


def baby_cage(ctx, x, y, s=1.0, lt=0.0, baby_in=True, wall_side=-1):
    """Jaula colgada por fuera de una ventana (x, y = base junto a la pared)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (-wall_side), s)
    w, h = 300, 260
    if baby_in:
        baby(ctx, w * 0.5, -90, 1.0, lt)
    ctx.rectangle(0, -10, w, 14); ctx.set_source_rgb(*METAL_D); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(0, -h); ctx.line_to(w, -h); _o(ctx, 6)
    ctx.set_source_rgb(*METAL_D); ctx.set_line_width(6)
    for k in range(9):
        xx = k * w / 8
        ctx.move_to(xx, -h); ctx.line_to(xx, 0)
    ctx.stroke()
    for k in range(9):
        xx = k * w / 8
        ctx.move_to(xx, -h); ctx.line_to(xx, 0)
    ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(-60, 120); ctx.move_to(0, -h); ctx.line_to(-30, -h - 40)
    ctx.set_source_rgb(*METAL_D); ctx.set_line_width(8); ctx.stroke()     # tirantes a la pared
    ctx.restore()


def london_building(ctx, lt, cage_floor=2, cage=True, baby_in=True, night=False):
    """Fachada de ladrillo de Londres con ventanas y la jaula colgando."""
    _grad(ctx, (0.62, 0.70, 0.78) if not night else (0.1, 0.12, 0.2), (0.86, 0.86, 0.84) if not night else (0.25, 0.25, 0.35), 0, H)
    for k in range(3):                                         # edificios del fondo
        ctx.rectangle(1300 + k * 220, 260 - k * 40, 200, 900); ctx.set_source_rgb(0.62, 0.62, 0.66); ctx.fill()
    ctx.rectangle(0, 0, 1180, H); ctx.set_source_rgb(0.62, 0.30, 0.22); ctx.fill()
    for r in range(36):
        for c in range(20):
            if (r + c * 3) % 7 == 0:
                ctx.rectangle(c * 60 + (r % 2) * 30, r * 30, 52, 22); ctx.set_source_rgba(0.45, 0.20, 0.14, 0.5); ctx.fill()
    for fl in range(4):
        y = 120 + fl * 260
        for c in range(3):
            x = 120 + c * 360
            ctx.rectangle(x, y, 200, 200); ctx.set_source_rgb(0.18, 0.22, 0.30); ctx.fill_preserve(); _o(ctx, 6)
            ctx.move_to(x + 100, y); ctx.line_to(x + 100, y + 200); ctx.move_to(x, y + 100); ctx.line_to(x + 200, y + 100)
            ctx.set_source_rgb(0.95, 0.94, 0.90); ctx.set_line_width(8); ctx.stroke()
            ctx.rectangle(x - 16, y + 200, 232, 20); ctx.set_source_rgb(0.88, 0.86, 0.80); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(1180, 0); ctx.line_to(1180, H); _o(ctx, 6)
    if cage:
        y = 120 + cage_floor * 260 + 215
        baby_cage(ctx, 1180, y, 1.0, lt, baby_in, -1)


# =============================================================================
# Decorados
# =============================================================================
def calle_1896(ctx, lt):
    _grad(ctx, (0.75, 0.82, 0.88), (0.92, 0.88, 0.80), 0, 760)
    for k in range(6):
        x = k * 340
        h = 420 + (k % 3) * 70
        ctx.rectangle(x, 760 - h, 320, h); ctx.set_source_rgb(*((0.72, 0.55, 0.42), (0.62, 0.48, 0.40), (0.80, 0.70, 0.55))[k % 3]); ctx.fill_preserve(); _o(ctx, 3)
        for r in range(2):
            for c in range(2):
                ctx.rectangle(x + 50 + c * 140, 760 - h + 60 + r * 150, 80, 100); ctx.set_source_rgb(0.30, 0.35, 0.45); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(0.62, 0.60, 0.56); ctx.fill()
    for k in range(30):
        ctx.rectangle((k * 97) % W, 780 + (k * 53) % 280, 60, 24); ctx.set_source_rgba(0.5, 0.48, 0.45, 0.6); ctx.fill()
    ctx.move_to(0, 760); ctx.line_to(W, 760); _o(ctx, 4)
    ctx.rectangle(1650, 380, 16, 380); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill()       # farola
    rounded(ctx, 1622, 320, 72, 70, 10); ctx.set_source_rgb(0.95, 0.85, 0.5); ctx.fill_preserve(); _o(ctx, 3)


def granja(ctx, lt):
    _grad(ctx, (0.55, 0.78, 0.95), (0.85, 0.92, 0.95), 0, 700)
    ctx.arc(1650, 160, 60, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.9, 0.5); ctx.fill()
    ctx.move_to(0, 700); ctx.curve_to(600, 620, 1300, 680, W, 620); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.75, 0.35); ctx.fill()
    ctx.move_to(1150, 700); ctx.line_to(1150, 380); ctx.line_to(1400, 250); ctx.line_to(1650, 380); ctx.line_to(1650, 700); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.18, 0.15); ctx.fill_preserve(); _o(ctx, 5)                     # granero
    ctx.rectangle(1330, 520, 140, 180); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(1330, 520); ctx.line_to(1470, 700); ctx.move_to(1470, 520); ctx.line_to(1330, 700); _o(ctx, 4)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.72, 0.58, 0.38); ctx.fill()
    for k in range(10):                                        # valla
        x = 40 + k * 110
        ctx.rectangle(x, 720, 18, 150); ctx.set_source_rgb(0.92, 0.88, 0.80); ctx.fill_preserve(); _o(ctx, 2)
    ctx.rectangle(0, 760, 1120, 16); ctx.set_source_rgb(0.92, 0.88, 0.80); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def salon_70s(ctx, lt):
    _grad(ctx, (0.95, 0.62, 0.25), (0.85, 0.45, 0.18), 0, 860)
    for k in range(12):                                        # papel pintado de círculos
        for j in range(6):
            ctx.arc(80 + k * 160, 80 + j * 140, 50, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.85, 0.45, 0.35); ctx.set_line_width(14); ctx.stroke()
    rounded(ctx, 1300, 520, 520, 220, 50); ctx.set_source_rgb(0.45, 0.55, 0.20); ctx.fill_preserve(); _o(ctx, 5)   # sofá
    rounded(ctx, 1260, 600, 600, 200, 40); ctx.set_source_rgb(0.50, 0.62, 0.22); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.55, 0.32, 0.15); ctx.fill()
    for k in range(40):
        ctx.move_to((k * 53) % W, 870 + (k * 31) % 200); ctx.line_to((k * 53) % W + 20, 870 + (k * 31) % 200 + 10)
        ctx.set_source_rgba(0.75, 0.50, 0.25, 0.7); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def camerino(ctx, lt):
    _grad(ctx, (0.92, 0.80, 0.86), (0.80, 0.62, 0.72), 0, 860)
    rounded(ctx, 1180, 140, 560, 520, 20); ctx.set_source_rgb(0.95, 0.92, 0.80); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, 1220, 180, 480, 440, 14); ctx.set_source_rgb(0.78, 0.86, 0.92); ctx.fill()
    for k in range(10):                                        # bombillas
        a = k / 9
        bx = 1190 + a * 540 if k < 5 else 1730
        by = 150 if k < 5 else 200 + (k - 5) * 100
        ctx.arc(bx, by, 18, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.95, 0.7); ctx.fill_preserve(); _o(ctx, 2)
        glow(ctx, bx, by, 60, (1, 0.9, 0.6), 0.4)
    for k in range(5):
        ctx.arc(160 + k * 220, 120, 60, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    ctx.rectangle(1120, 660, 680, 40); ctx.set_source_rgb(0.75, 0.55, 0.40); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "★", 1460, 400, 120, (1, 0.85, 0.3), "Inter Display", outline=6, alpha=0.6)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.55, 0.35, 0.30); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def carretera_1932(ctx, lt, scroll=0.0):
    _grad(ctx, (0.72, 0.80, 0.88), (0.92, 0.90, 0.82), 0, 700)
    for k in range(8):                                         # colinas y setos
        x = (k * 320 - scroll * 0.3) % (W + 320) - 160
        _ell(ctx, x, 700, 260, 120); ctx.set_source_rgb(0.50, 0.68, 0.38); ctx.fill()
    ctx.rectangle(0, 680, W, 400); ctx.set_source_rgb(0.55, 0.72, 0.40); ctx.fill()
    ctx.rectangle(0, 820, W, 200); ctx.set_source_rgb(0.40, 0.40, 0.42); ctx.fill()
    for k in range(10):
        x = (k * 260 - scroll) % (W + 260) - 130
        ctx.rectangle(x, 912, 130, 14); ctx.set_source_rgb(0.95, 0.95, 0.9); ctx.fill()
    ctx.move_to(0, 820); ctx.line_to(W, 820); _o(ctx, 4)


def cocina_startup(ctx, lt):
    _grad(ctx, (0.96, 0.97, 0.98), (0.88, 0.90, 0.93), 0, 860)
    for k in range(6):
        ctx.rectangle(80 + k * 300, 120, 260, 220); ctx.set_source_rgb(0.92, 0.94, 0.96); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 620, W, 60); ctx.set_source_rgb(0.30, 0.32, 0.36); ctx.fill_preserve(); _o(ctx, 4)   # encimera
    ctx.rectangle(0, 680, W, 180); ctx.set_source_rgb(0.95, 0.95, 0.96); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        ctx.arc(300 + k * 440, 90, 30, 0, math.pi); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill()
        ctx.move_to(300 + k * 440, 0); ctx.line_to(300 + k * 440, 90); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.78, 0.70, 0.60); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def cementerio_noche(ctx, lt):
    _grad(ctx, (0.05, 0.06, 0.14), (0.16, 0.16, 0.28), 0, 700)
    ctx.arc(1650, 160, 60, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.85); ctx.fill()
    glow(ctx, 1650, 160, 260, (0.8, 0.85, 1.0), 0.3)
    rnd = random.Random(4)
    for _ in range(40):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1, 2.5), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, 0.8); ctx.fill()
    for k in range(7):                                         # lápidas al fondo
        x = 80 + k * 280
        ctx.move_to(x - 50, 700); ctx.line_to(x - 50, 600); ctx.curve_to(x - 50, 550, x + 50, 550, x + 50, 600); ctx.line_to(x + 50, 700); ctx.close_path()
        ctx.set_source_rgb(0.45, 0.46, 0.52); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(0.18, 0.28, 0.18); ctx.fill()


def oficina_1925(ctx, lt):
    _grad(ctx, (0.80, 0.74, 0.62), (0.68, 0.60, 0.48), 0, 860)
    ctx.rectangle(0, 500, W, 360); ctx.set_source_rgb(0.50, 0.36, 0.24); ctx.fill()             # zócalo de madera
    for k in range(10):
        ctx.move_to(k * 200, 500); ctx.line_to(k * 200, 860); _o(ctx, 2)
    ctx.rectangle(1300, 120, 360, 280); ctx.set_source_rgb(0.85, 0.90, 0.95); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(1480, 120); ctx.line_to(1480, 400); _o(ctx, 4)
    ctx.arc(400, 220, 70, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve(); _o(ctx, 5)   # reloj
    ctx.move_to(400, 220); ctx.line_to(400 + 40 * math.cos(lt), 220 + 40 * math.sin(lt)); _o(ctx, 4)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.45, 0.30, 0.20); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def desk(ctx, x, ground, w=700):
    ctx.rectangle(x - w / 2, ground - 300, w, 40); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for dx in (-w / 2 + 20, w / 2 - 60):
        ctx.rectangle(x + dx, ground - 260, 40, 260); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, x - 120, ground - 330, 240, 30, 4); ctx.set_source_rgb(*CREAM); ctx.fill_preserve(); _o(ctx, 2)


def taller_inventos(ctx, lt):
    """Plató de la serie de inventos: taller con planos, engranajes y bombilla."""
    _grad(ctx, (0.20, 0.16, 0.28), (0.10, 0.08, 0.15), 0, H)
    for k in range(5):
        x = 120 + k * 380
        ctx.save(); ctx.translate(x, 260); ctx.rotate(lt * (0.3 if k % 2 else -0.3))
        for j in range(10):
            a = j * math.pi / 5
            ctx.rectangle(math.cos(a) * 90 - 14, math.sin(a) * 90 - 14, 28, 28)
        ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.set_source_rgba(0.62, 0.25, 0.95, 0.18); ctx.fill()
        ctx.restore()
    glow(ctx, 1790, 160, 400, (1.0, 0.85, 0.4), 0.18)
    ctx.arc(1790, 130, 50, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.92, 0.55); ctx.fill_preserve(); _o(ctx, 4)   # bombilla
    ctx.rectangle(1770, 176, 40, 30); ctx.set_source_rgb(*METAL); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.18, 0.14, 0.22); ctx.fill()
    for k in range(20):
        ctx.rectangle(k * 100, 860, 50, 220); ctx.set_source_rgba(1, 1, 1, 0.04); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); ctx.set_source_rgb(*ABSURD); ctx.set_line_width(6); ctx.stroke()
