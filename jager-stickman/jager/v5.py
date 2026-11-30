"""Objetos y decorados del vídeo 5 (¿Sobrevivirías un día en la Antigua Roma?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, flame, smoke

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
STONE = (0.88, 0.84, 0.74)
TERRA = (0.80, 0.42, 0.28)
WOOD = (0.50, 0.33, 0.18)
MARBLE = (0.95, 0.94, 0.90)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: reloj de sol romano
# =============================================================================
ROMAN = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII")


def sundial_chip(ctx, x, y, hora, night=False):
    """Hora romana (1..12) o noche."""
    rounded(ctx, x - 160, y - 46, 320, 92, 46); ctx.set_source_rgba(0.12, 0.08, 0.05, 0.85); ctx.fill()
    ctx.arc(x - 110, y, 30, math.pi, 2 * math.pi); ctx.close_path()
    ctx.set_source_rgb(*((0.4, 0.45, 0.7) if night else (0.95, 0.85, 0.55))); ctx.fill_preserve(); _o(ctx, 3)
    a = math.pi + (hora / 12) * math.pi
    ctx.move_to(x - 110, y); ctx.line_to(x - 110 + math.cos(a) * 26, y + math.sin(a) * 26); _o(ctx, 4)
    txt = "NOCHE" if night else f"HORA {ROMAN[max(0, min(11, hora - 1))]}"
    text_center(ctx, txt, x + 35, y + 16, 44, (1, 1, 1), "Inter Display", outline=0)


# =============================================================================
# Objetos
# =============================================================================
def amphora(ctx, x, y, s=1.0, ang=0.0, col=TERRA, label=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-18, -110); ctx.curve_to(-60, -80, -55, 20, 0, 70); ctx.curve_to(55, 20, 60, -80, 18, -110); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-14, -130, 28, 22); ctx.fill_preserve(); _o(ctx, 3)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 14, -122); ctx.curve_to(sgn * 40, -125, sgn * 42, -95, sgn * 30, -80); _o(ctx, 5)
    if label:
        text_center(ctx, label, 0, -20, 22, (1, 1, 1), "Inter Display", outline=4)
    ctx.restore()


def coin(ctx, x, y, r=40, face=True):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.75, 0.30); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(x, y, r * 0.8, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.58, 0.20); ctx.set_line_width(2); ctx.stroke()
    if face:                                                # perfil del emperador
        ctx.arc(x + r * 0.05, y - r * 0.15, r * 0.35, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.58, 0.20); ctx.fill()
        ctx.move_to(x + r * 0.3, y - r * 0.1); ctx.line_to(x + r * 0.45, y); ctx.line_to(x + r * 0.28, y + 0.05 * r)
        ctx.fill()
        ctx.rectangle(x - r * 0.25, y + r * 0.15, r * 0.5, r * 0.35); ctx.fill()


def tooth_powder(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 60, 20); ctx.set_source_rgb(0.85, 0.75, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-60, 0); ctx.line_to(-50, 40); ctx.line_to(50, 40); ctx.line_to(60, 0); ctx.set_source_rgb(0.7, 0.6, 0.45); ctx.fill_preserve()
    _o(ctx, 3)
    rnd = random.Random(1)
    for _ in range(14):
        ctx.arc(rnd.uniform(-45, 45), rnd.uniform(-10, 6), 4, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill()
    ctx.restore()


def basket(ctx, x, y, s=1.0, full=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if full:
        for k, c in enumerate(((0.85, 0.2, 0.2), (0.95, 0.75, 0.2), (0.45, 0.25, 0.5))):
            ctx.arc(-25 + k * 25, -30, 18, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(-55, -20); ctx.line_to(55, -20); ctx.line_to(42, 30); ctx.line_to(-42, 30); ctx.close_path()
    ctx.set_source_rgb(0.78, 0.60, 0.35); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        ctx.move_to(-50 + k * 5, -5 + k * 12); ctx.line_to(50 - k * 5, -5 + k * 12); _o(ctx, 1.5)
    ctx.arc(0, -20, 50, math.pi, 2 * math.pi); _o(ctx, 4)
    ctx.restore()


def sponge_stick(ctx, x, y, s=1.0, ang=0.0):
    """Tersorium: palo con esponja."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-6, -160, 12, 160); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 2)
    _ell(ctx, 0, -175, 30, 24); ctx.set_source_rgb(0.92, 0.82, 0.45); ctx.fill_preserve(); _o(ctx, 3)
    rnd = random.Random(4)
    for _ in range(8):
        ctx.arc(rnd.uniform(-18, 18), -175 + rnd.uniform(-12, 12), 3.5, 0, 2 * math.pi); ctx.set_source_rgb(0.7, 0.6, 0.3); ctx.fill()
    ctx.restore()


def strigil(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-8, 0, 16, 60); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(0, 0); ctx.curve_to(0, -60, 50, -100, 90, -90); ctx.set_source_rgb(0.75, 0.62, 0.35); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()


def gladiator(ctx, x, ground, s=1.0, lt=0.0, facing=1, attack=0.0, kind="murmillo"):
    """Gladiador: casco con cresta, escudo y espada (dibujado sobre un muñeco base)."""
    from .extras import draw_extra
    from .rig import Pose, world_joints
    from .poses import reach
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr="enfadado")
    jj = world_joints(p)
    p = reach(p, "r", (jj["shoulder_r"][0] + facing * (60 + 90 * attack), jj["shoulder_r"][1] + 10 - 40 * attack))
    draw_extra(ctx, p, "romano")
    jj = world_joints(p)
    hx, hy = jj["head"]
    hr = 46 * s / 1.9 * 1.25
    ctx.save(); ctx.translate(hx, hy)
    ctx.arc(0, 0, hr, math.pi * 1.05, math.pi * 1.95); ctx.line_to(hr, hr * 0.3); ctx.line_to(-hr, hr * 0.3); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.72, 0.62); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        ctx.move_to(-hr * 0.6, -hr * 0.1 + k * hr * 0.12); ctx.line_to(hr * 0.6, -hr * 0.1 + k * hr * 0.12); _o(ctx, 2)
    ctx.move_to(-hr * 0.9, -hr * 0.8); ctx.curve_to(-hr * 0.2, -hr * 1.7, hr * 0.6, -hr * 1.6, hr * 0.9, -hr * 0.8)
    ctx.set_source_rgb(*RED); ctx.set_line_width(hr * 0.35); ctx.stroke()
    ctx.restore()
    sx, sy = jj["hand_l"]
    rounded(ctx, sx - 40 * s / 1.9, sy - 90 * s / 1.9, 80 * s / 1.9, 150 * s / 1.9, 14)
    ctx.set_source_rgb(0.70, 0.15, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(sx, sy - 15 * s / 1.9, 14 * s / 1.9, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    ex, ey = jj["elbow_r"]
    wx, wy = jj["hand_r"]
    a = math.atan2(wy - ey, wx - ex)
    L = 110 * s / 1.9
    ctx.move_to(wx, wy); ctx.line_to(wx + math.cos(a) * L, wy + math.sin(a) * L)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12 * s / 1.9); ctx.stroke()
    ctx.move_to(wx, wy); ctx.line_to(wx + math.cos(a) * L, wy + math.sin(a) * L)
    ctx.set_source_rgb(0.85, 0.87, 0.9); ctx.set_line_width(7 * s / 1.9); ctx.stroke()


def chariot(ctx, x, ground, s=1.0, lt=0.0, col=(0.85, 0.2, 0.2), facing=1):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    for k in range(2):                                      # caballos
        hx = 140 + k * 30
        g = abs(math.sin(lt * 10 + k)) * 10
        _ell(ctx, hx, -110 - g, 70, 32); ctx.set_source_rgb(0.45, 0.30, 0.18) if k else ctx.set_source_rgb(0.95, 0.93, 0.90)
        ctx.fill_preserve(); _o(ctx, 3)
        ctx.move_to(hx + 55, -130 - g); ctx.line_to(hx + 95, -175 - g); ctx.line_to(hx + 115, -160 - g); ctx.line_to(hx + 70, -110 - g)
        ctx.close_path(); ctx.fill_preserve(); _o(ctx, 3)
        for i, lx in enumerate((-40, -15, 25, 50)):
            sw = math.sin(lt * 12 + i * 1.7 + k) * 22
            ctx.move_to(hx + lx, -90 - g); ctx.line_to(hx + lx + sw, -10); _o(ctx, 7)
    ctx.move_to(-20, -80); ctx.line_to(100, -105); _o(ctx, 4)
    ctx.move_to(-100, -40); ctx.curve_to(-110, -130, -20, -140, -10, -40); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(-55, -35, 35, 0, 2 * math.pi); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(4):
        a = lt * 12 + k * math.pi / 4
        ctx.move_to(-55, -35); ctx.line_to(-55 + math.cos(a) * 35, -35 + math.sin(a) * 35); _o(ctx, 3)
    ctx.restore()


def cart(ctx, x, ground, s=1.0, lt=0.0, facing=1, moving=True):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    _ell(ctx, 160, -100, 60, 30); ctx.set_source_rgb(0.55, 0.50, 0.45); ctx.fill_preserve(); _o(ctx, 3)   # mula
    ctx.move_to(205, -115); ctx.line_to(245, -150); ctx.line_to(260, -135); ctx.line_to(215, -100); ctx.close_path()
    ctx.fill_preserve(); _o(ctx, 3)
    for sgn in (-1, 1):
        ctx.move_to(240 + sgn * 6, -150); ctx.line_to(236 + sgn * 10, -185); _o(ctx, 5)
    for i, lx in enumerate((125, 145, 175, 195)):
        sw = math.sin(lt * 8 + i * 1.6) * 14 * moving
        ctx.move_to(lx, -80); ctx.line_to(lx + sw, -10); _o(ctx, 6)
    ctx.rectangle(-150, -150, 220, 90); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(3):
        amphora(ctx, -110 + k * 60, -150, 0.45)
    ctx.move_to(70, -100); ctx.line_to(120, -100); _o(ctx, 4)
    for wx in (-110, 30):
        ctx.arc(wx, -40, 38, 0, 2 * math.pi); ctx.set_source_rgb(0.42, 0.26, 0.14); ctx.fill_preserve(); _o(ctx, 4)
        for k in range(4):
            a = lt * 6 * moving + k * math.pi / 4
            ctx.move_to(wx, -40); ctx.line_to(wx + math.cos(a) * 36, -40 + math.sin(a) * 36); _o(ctx, 3)
    ctx.restore()


def chamber_pot(ctx, x, y, s=1.0, ang=0.0, spill=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-40, -30); ctx.line_to(40, -30); ctx.line_to(30, 30); ctx.line_to(-30, 30); ctx.close_path()
    ctx.set_source_rgb(*TERRA); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    if spill > 0:
        for k in range(10):
            u = spill * (0.6 + k * 0.04)
            ctx.arc(x + 20 + math.sin(k) * 15, y + u * 500 + k * 12, 7, 0, 2 * math.pi)
            ctx.set_source_rgba(0.75, 0.68, 0.25, 0.9); ctx.fill()


def dormouse(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 50, 30); ctx.set_source_rgb(0.65, 0.42, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(44, -10, 9, 0, 2 * math.pi); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(-50, 0); ctx.curve_to(-90, -10, -90, -40, -70, -50); _o(ctx, 6)
    for k in range(3):
        ctx.move_to(-20 + k * 18, -24); ctx.line_to(-14 + k * 18, -12); ctx.set_source_rgb(0.95, 0.85, 0.4); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def bowl(ctx, x, y, s=1.0, col=(0.92, 0.85, 0.65)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 60, 0, math.pi); ctx.close_path(); ctx.set_source_rgb(*TERRA); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, 0, 60, 12); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def graffiti(ctx, x, y, lt, u=1.0):
    items = (("VOTA A MARCO", RED, -0.06), ("AQUÍ ESTUVO FULANITO", INK, 0.04), ("¡TE QUIERO, LIVIA!", (0.7, 0.1, 0.4), -0.03),
             ("TU VECINO ES UN BURRO", INK, 0.05))
    for i, (s, c, r) in enumerate(items):
        if i / len(items) > u:
            break
        ctx.save(); ctx.translate(x + (i % 2) * 300, y + i * 70); ctx.rotate(r)
        text_center(ctx, s, 0, 0, 34, c, "Inter Display", outline=0, alpha=0.85)
        ctx.restore()
    if u > 0.5:
        ctx.save(); ctx.translate(x + 520, y + 40)
        ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.move_to(-14, -10); ctx.arc(-14, -10, 3, 0, 6.3); ctx.move_to(14, -10); ctx.arc(14, -10, 3, 0, 6.3)
        ctx.move_to(-20, 12); ctx.curve_to(-8, 26, 8, 26, 20, 12)
        ctx.set_source_rgba(0.1, 0.1, 0.1, 0.8); ctx.set_line_width(4); ctx.stroke(); ctx.restore()


def fortuna_altar(ctx, x, ground, lt):
    ctx.rectangle(x - 50, ground - 120, 100, 120); ctx.set_source_rgb(*MARBLE); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(x - 60, ground - 135, 120, 18); ctx.fill_preserve(); _o(ctx, 3)
    flame(ctx, x, ground - 135, 30, lt, 5)
    glow(ctx, x, ground - 150, 90, (1, 0.8, 0.4), 0.4)
    text_center(ctx, "FORTVNA", x, ground - 55, 22, INK, "Inter Display", outline=0)


def rat(ctx, x, y, s=1.0, lt=0.0, facing=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing, s)
    _ell(ctx, 0, 0, 34, 18); ctx.set_source_rgb(0.45, 0.42, 0.40); ctx.fill_preserve(); _o(ctx, 2)
    _ell(ctx, 30, -6, 16, 11); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(24, -16, 7, 0, 2 * math.pi); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(36, -8, 2.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-34, 0); ctx.curve_to(-60, 6 * math.sin(lt * 8), -70, -10, -85, 0); _o(ctx, 3)
    ctx.restore()


def wet_blanket(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -40); ctx.curve_to(-20, -50, 20, -30, 60, -40); ctx.line_to(55, 40); ctx.curve_to(20, 30, -20, 50, -55, 40)
    ctx.close_path(); ctx.set_source_rgb(0.55, 0.45, 0.35); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        ctx.arc(-30 + k * 30, 55 + 6 * k, 5, 0, 2 * math.pi); ctx.set_source_rgb(0.5, 0.75, 0.95); ctx.fill()
    ctx.restore()


# =============================================================================
# Fondos
# =============================================================================
def _sky(ctx, night=False, dusk=0.0):
    if night:
        _grad(ctx, (0.05, 0.06, 0.16), (0.12, 0.12, 0.26), 0, 860)
        rnd = random.Random(7)
        for _ in range(60):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 420), rnd.uniform(1, 2.6), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 0.9, 0.8); ctx.fill()
    else:
        _grad(ctx, lerp_col((0.55, 0.78, 0.98), (0.98, 0.55, 0.35), dusk), lerp_col((0.92, 0.95, 1.0), (1.0, 0.82, 0.55), dusk), 0, 860)


def insula_ext(ctx, lt, x=960, floors=5, crack=0.0, fire_u=0.0, night=False, highlight=None):
    _sky(ctx, night)
    for k in range(6):                                       # edificios de fondo
        bx = k * 340 - 80
        ctx.rectangle(bx, 320 + (k % 3) * 40, 300, 560); ctx.set_source_rgb(*lerp_col(TERRA, (0.3, 0.2, 0.2), 0.3 + 0.4 * night))
        ctx.fill_preserve(); _outline(ctx, 3)
    w = 560
    fh = 150
    top = 880 - floors * fh
    for f in range(floors):
        y = 880 - (f + 1) * fh
        col = (0.90, 0.75, 0.55) if f == 0 else lerp_col((0.85, 0.55, 0.38), (0.70, 0.55, 0.40), f / floors)
        if night:
            col = lerp_col(col, (0.1, 0.1, 0.15), 0.6)
        ctx.rectangle(x - w / 2, y, w, fh); ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 4)
        for i in range(4):
            wx = x - w / 2 + 50 + i * 130
            if f == 0:
                ctx.rectangle(wx - 10, y + 40, 90, fh - 40); ctx.set_source_rgb(0.35, 0.22, 0.12)
            else:
                ctx.rectangle(wx, y + 35, 60, 70)
                ctx.set_source_rgb(*((1, 0.85, 0.4) if night and (i + f) % 3 == 0 else (0.25, 0.18, 0.12)))
            ctx.fill_preserve(); _outline(ctx, 3)
        if highlight == f:
            ctx.rectangle(x - w / 2, y, w, fh); ctx.set_source_rgba(1, 0.9, 0.3, 0.35 + 0.15 * math.sin(lt * 6)); ctx.fill()
    ctx.move_to(x - w / 2 - 30, top); ctx.line_to(x, top - 80); ctx.line_to(x + w / 2 + 30, top); ctx.close_path()
    ctx.set_source_rgb(0.65, 0.30, 0.20); ctx.fill_preserve(); _outline(ctx, 4)
    if crack > 0:
        from .fx import cracks
        cracks(ctx, x + 120, top + 200, crack, 3, 6, 260)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*((0.62, 0.58, 0.52) if not night else (0.2, 0.2, 0.25))); ctx.fill()
    if fire_u > 0:
        fire(ctx, x + 100, top + 150, 300, 300 * fire_u, lt, fire_u, 2)
        smoke(ctx, x + 100, top - 100, lt, fire_u, 3)


def insula_int(ctx, lt, dark=0.0):
    """Cuartito del quinto piso."""
    _grad(ctx, lerp_col((0.80, 0.62, 0.45), (0.15, 0.10, 0.08), dark), lerp_col((0.70, 0.52, 0.38), (0.10, 0.07, 0.05), dark), 0, 880)
    for y in range(80, 880, 90):
        ctx.move_to(0, y); ctx.line_to(W, y + 6); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(1300, 220, 260, 260); ctx.set_source_rgb(*lerp_col((0.6, 0.8, 0.95), (0.05, 0.05, 0.15), dark)); ctx.fill_preserve()
    _outline(ctx, 6)
    ctx.move_to(1430, 220); ctx.line_to(1430, 480); _outline(ctx, 6)
    from .fx import cracks
    cracks(ctx, 500, 260, 0.8, 5, 5, 200)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*lerp_col(WOOD, (0.1, 0.06, 0.04), dark)); ctx.fill()
    for x in range(0, W, 140):
        ctx.move_to(x, 880); ctx.line_to(x, 1080); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
    rounded(ctx, 160, 820, 420, 60, 20); ctx.set_source_rgb(0.85, 0.75, 0.50); ctx.fill_preserve(); _outline(ctx, 4)   # jergón


def calle_roma(ctx, lt, dusk=0.0, night=False, wall_text=0.0):
    _sky(ctx, night, dusk)
    x = -60
    k = 0
    while x < W:
        w = 300 + (k % 3) * 40
        h = 460 + (k % 4) * 60
        col = (TERRA, (0.92, 0.80, 0.55), (0.85, 0.60, 0.45))[k % 3]
        if night:
            col = lerp_col(col, (0.1, 0.1, 0.15), 0.6)
        ctx.rectangle(x, 880 - h, w, h); ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 4)
        for f in range(1, h // 140):
            for i in range(2):
                ctx.rectangle(x + 40 + i * 150, 880 - f * 140 - 80, 70, 70)
                ctx.set_source_rgb(*((1, 0.85, 0.4) if night and (f + i + k) % 3 == 0 else (0.25, 0.18, 0.12)))
                ctx.fill_preserve(); _outline(ctx, 3)
        rounded(ctx, x + 30, 880 - 120, w - 60, 120, 10); ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.fill_preserve(); _outline(ctx, 3)
        x += w + 10
        k += 1
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*((0.62, 0.58, 0.52) if not night else (0.18, 0.18, 0.22))); ctx.fill()
    for i in range(0, W, 90):
        for j in range(3):
            ctx.rectangle(i + (j % 2) * 45, 890 + j * 65, 80, 55); ctx.set_source_rgba(0, 0, 0, 0.07); ctx.fill()
    if wall_text > 0:
        graffiti(ctx, 380, 360, lt, wall_text)


def domus(ctx, lt):
    """Fachada de la casa del patrón."""
    _sky(ctx)
    ctx.rectangle(160, 300, 1600, 580); ctx.set_source_rgb(*MARBLE); ctx.fill_preserve(); _outline(ctx, 5)
    ctx.move_to(120, 300); ctx.line_to(960, 120); ctx.line_to(1800, 300); ctx.close_path(); ctx.set_source_rgb(0.92, 0.90, 0.84)
    ctx.fill_preserve(); _outline(ctx, 5)
    from .props import column_classic
    for cx in (360, 620, 1300, 1560):
        column_classic(ctx, cx, 320, 880, 80)
    ctx.rectangle(820, 520, 280, 360); ctx.set_source_rgb(0.45, 0.28, 0.15); ctx.fill_preserve(); _outline(ctx, 5)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.75, 0.72, 0.66); ctx.fill()


def letrinas(ctx, lt):
    _grad(ctx, (0.88, 0.82, 0.70), (0.78, 0.72, 0.60), 0, 880)
    for x in range(0, W, 240):
        ctx.rectangle(x, 120, 6, 700); ctx.set_source_rgba(0.4, 0.3, 0.2, 0.25); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.62, 0.58, 0.52); ctx.fill()
    ctx.rectangle(0, 910, W, 40); ctx.set_source_rgb(0.45, 0.65, 0.75); ctx.fill()        # canal
    for k in range(10):
        xx = (k * 230 + lt * 120) % (W + 100) - 50
        ctx.move_to(xx, 930); ctx.line_to(xx + 50, 930); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.stroke()


def latrine_bench(ctx, x0, x1, y, n):
    ctx.rectangle(x0, y, x1 - x0, 40); ctx.set_source_rgb(*MARBLE); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(x0, y + 40, x1 - x0, 880 - y - 40); ctx.set_source_rgb(0.85, 0.82, 0.75); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(n):
        hx = x0 + (k + 0.5) * (x1 - x0) / n
        _ell(ctx, hx, y + 10, 30, 9); ctx.set_source_rgb(0.15, 0.12, 0.10); ctx.fill()
        ctx.rectangle(hx - 20, y + 40, 40, 880 - y - 40); ctx.set_source_rgb(0.20, 0.16, 0.12); ctx.fill_preserve(); _o(ctx, 2)


def termas(ctx, lt, pool="caliente"):
    _grad(ctx, (0.90, 0.86, 0.78), (0.80, 0.75, 0.66), 0, 760)
    ctx.move_to(0, 300)
    for x in range(0, W + 1, 320):                           # arcos
        ctx.arc(x + 160, 300, 160, math.pi, 2 * math.pi)
    _outline(ctx, 5)
    from .props import column_classic
    for x in range(0, W + 1, 320):
        column_classic(ctx, x, 300, 760, 60)
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill()
    for i in range(0, W, 80):
        for j in range(4):
            ctx.rectangle(i + (j % 2) * 40, 770 + j * 78, 74, 72)
            ctx.set_source_rgb(*((0.80, 0.30, 0.20) if (i // 80 + j) % 5 == 0 else (0.88, 0.84, 0.76))); ctx.fill()
    col = {"caliente": (0.55, 0.80, 0.90), "fria": (0.45, 0.65, 0.90), "sucia": (0.55, 0.65, 0.45)}[pool]
    rounded(ctx, 640, 800, 1180, 180, 30); ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 5)
    for k in range(10):
        xx = 680 + (k * 113 + lt * 30) % 1100
        ctx.move_to(xx, 860 + (k % 3) * 30); ctx.line_to(xx + 50, 860 + (k % 3) * 30)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.stroke()
    if pool == "caliente":
        for k in range(6):
            u = (lt * 0.4 + k / 6) % 1
            sx = 760 + k * 180
            ctx.move_to(sx, 800 - 200 * u); ctx.curve_to(sx - 20, 780 - 200 * u, sx + 20, 760 - 200 * u, sx, 740 - 200 * u)
            ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - u)); ctx.set_line_width(8); ctx.stroke()


def termopolio(ctx, lt):
    calle_roma(ctx, lt)
    x0, x1 = 760, 1700
    ctx.rectangle(x0, 640, x1 - x0, 240); ctx.set_source_rgb(0.92, 0.85, 0.70); ctx.fill_preserve(); _outline(ctx, 5)
    for k in range(5):                                       # pinturas del mostrador
        ctx.rectangle(x0 + 40 + k * 180, 700, 140, 120); ctx.set_source_rgb(*((0.75, 0.2, 0.2), (0.2, 0.45, 0.35))[k % 2]); ctx.fill()
    ctx.rectangle(x0 - 20, 620, x1 - x0 + 40, 30); ctx.set_source_rgb(*MARBLE); ctx.fill_preserve(); _outline(ctx, 4)
    for k in range(4):
        ctx.arc(x0 + 140 + k * 220, 635, 55, math.pi, 2 * math.pi); ctx.set_source_rgb(*TERRA); ctx.fill_preserve(); _outline(ctx, 3)
    smoke(ctx, x0 + 360, 560, lt, 0.4, 2)


def triclinio(ctx, lt):
    _grad(ctx, (0.55, 0.15, 0.15), (0.40, 0.10, 0.10), 0, 880)
    for x in range(0, W, 300):
        ctx.rectangle(x + 40, 140, 220, 400); ctx.set_source_rgba(1, 0.85, 0.5, 0.15); ctx.fill()
        ctx.rectangle(x + 40, 140, 220, 400); ctx.set_source_rgb(*GOLD); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill()


def divan(ctx, x0, x1, y):
    rounded(ctx, x0, y, x1 - x0, 70, 24); ctx.set_source_rgb(0.85, 0.65, 0.20); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, x0 - 10, y - 50, 80, 120, 30); ctx.fill_preserve(); _o(ctx, 4)
    for lx in (x0 + 30, x1 - 50):
        ctx.rectangle(lx, y + 70, 20, 880 - y - 70); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)


def coliseo_ext(ctx, lt):
    _sky(ctx)
    cx, base = 960, 880
    w = 1500
    for lvl in range(4):
        y = base - (lvl + 1) * 140
        ctx.rectangle(cx - w / 2 + lvl * 20, y, w - lvl * 40, 140); ctx.set_source_rgb(*lerp_col(STONE, (0.80, 0.74, 0.62), lvl / 4))
        ctx.fill_preserve(); _outline(ctx, 4)
        if lvl < 3:
            n = 9
            for k in range(n):
                ax = cx - w / 2 + 80 + lvl * 20 + k * (w - 160 - lvl * 40) / (n - 1)
                ctx.move_to(ax - 40, y + 140); ctx.line_to(ax - 40, y + 60); ctx.arc(ax, y + 60, 40, math.pi, 2 * math.pi)
                ctx.line_to(ax + 40, y + 140); ctx.close_path(); ctx.set_source_rgb(0.35, 0.30, 0.26); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.72, 0.66, 0.55); ctx.fill()


def arena(ctx, lt, crowd=1.0, roar=0.0):
    _sky(ctx)
    for row in range(6):                                     # gradas
        y = 120 + row * 80
        ctx.rectangle(0, y, W, 80); ctx.set_source_rgb(*lerp_col(STONE, (0.70, 0.64, 0.52), row / 6)); ctx.fill()
        if crowd > 0:
            rnd = random.Random(row)
            for i in range(48):
                hx = i * 40 + rnd.uniform(-6, 6)
                hy = y + 30 - abs(math.sin(lt * 9 + i + row)) * 14 * roar
                ctx.arc(hx, hy, 14, 0, 2 * math.pi)
                ctx.set_source_rgb(*rnd.choice(((0.95, 0.85, 0.75), (0.85, 0.70, 0.55), (0.70, 0.50, 0.38))))
                ctx.fill_preserve(); _outline(ctx, 1.5)
                ctx.rectangle(hx - 13, hy + 12, 26, 30); ctx.set_source_rgb(*rnd.choice(((0.9, 0.9, 0.88), (0.75, 0.2, 0.2), (0.3, 0.4, 0.7))))
                ctx.fill()
    ctx.rectangle(0, 600, W, 40); ctx.set_source_rgb(0.65, 0.20, 0.18); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(0, 640, W, 440); ctx.set_source_rgb(0.90, 0.80, 0.58); ctx.fill()
    rnd = random.Random(3)
    for _ in range(40):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(660, 1070), rnd.uniform(2, 5), 0, 2 * math.pi)
        ctx.set_source_rgba(0.6, 0.5, 0.35, 0.5); ctx.fill()


def vomitorio(ctx, lt, crowd_u=0.0):
    """Pasillo de salida del anfiteatro con la gente saliendo en tropel."""
    _grad(ctx, (0.55, 0.50, 0.44), (0.40, 0.36, 0.32), 0, 880)
    ctx.move_to(560, 880); ctx.line_to(560, 420); ctx.arc(960, 420, 400, math.pi, 2 * math.pi); ctx.line_to(1360, 880); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve(); _outline(ctx, 6)
    for k in range(9):
        a = math.pi + k * math.pi / 8
        ctx.move_to(960 + math.cos(a) * 400, 420 + math.sin(a) * 400); ctx.line_to(960 + math.cos(a) * 460, 420 + math.sin(a) * 460)
        _outline(ctx, 4)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.62, 0.58, 0.52); ctx.fill()
    text_center(ctx, "VOMITORIVM", 960, 100, 60, (1, 1, 1), "Inter Display", outline=6)


def circo(ctx, lt):
    _sky(ctx)
    for row in range(4):
        y = 200 + row * 90
        ctx.rectangle(0, y, W, 90); ctx.set_source_rgb(*lerp_col(STONE, (0.7, 0.64, 0.52), row / 4)); ctx.fill()
        rnd = random.Random(row + 10)
        for i in range(60):
            hx = i * 32 + rnd.uniform(-4, 4)
            hy = y + 30 - abs(math.sin(lt * 8 + i * 0.7 + row)) * 10
            ctx.arc(hx, hy, 11, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.82, 0.70); ctx.fill()
            ctx.rectangle(hx - 10, hy + 10, 20, 26)
            ctx.set_source_rgb(*((0.85, 0.2, 0.2), (0.95, 0.95, 0.95), (0.2, 0.6, 0.3), (0.2, 0.35, 0.75))[(i // 15) % 4]); ctx.fill()
    ctx.rectangle(0, 560, W, 520); ctx.set_source_rgb(0.86, 0.74, 0.52); ctx.fill()
    ctx.rectangle(0, 740, W, 60); ctx.set_source_rgb(*MARBLE); ctx.fill_preserve(); _outline(ctx, 3)     # spina
    for k in range(4):
        ox = (k * 520 - lt * 200) % (W + 400) - 200
        ctx.move_to(ox, 740); ctx.line_to(ox + 20, 580); ctx.line_to(ox + 40, 740); ctx.close_path()
        ctx.set_source_rgb(0.90, 0.86, 0.75); ctx.fill_preserve(); _outline(ctx, 3)
