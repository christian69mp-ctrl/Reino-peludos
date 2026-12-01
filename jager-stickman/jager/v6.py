"""Objetos y decorados del vídeo 6 (¿Sobrevivirías un día con los vikingos?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, smoke

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
WOOD = (0.48, 0.32, 0.18)
WOOD_D = (0.32, 0.20, 0.10)
TURF = (0.35, 0.50, 0.25)
IRON = (0.55, 0.57, 0.60)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: runa del sol + día y hora
# =============================================================================
def rune_chip(ctx, x, y, hour, night=False):
    rounded(ctx, x - 170, y - 46, 340, 92, 46); ctx.set_source_rgba(0.08, 0.10, 0.14, 0.88); ctx.fill()
    ctx.arc(x - 118, y, 30, 0, 2 * math.pi)
    ctx.set_source_rgb(*((0.35, 0.40, 0.7) if night else (0.95, 0.85, 0.55))); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(x - 126, y - 18); ctx.line_to(x - 126, y + 18); ctx.move_to(x - 126, y - 18); ctx.line_to(x - 108, y - 4)
    ctx.line_to(x - 126, y + 4); ctx.line_to(x - 108, y + 18)
    _o(ctx, 4)
    text_center(ctx, f"SÁB · {hour}", x + 30, y + 16, 44, (1, 1, 1), "Inter Display", outline=0)


# =============================================================================
# Personajes y objetos
# =============================================================================
def viking(ctx, x, ground, lt=0.0, s=1.5, facing=1, expr="feliz", name=None, beard=(0.85, 0.55, 0.20),
           helmet=False, horns=False, shield=False, kind="harapos", hair=(0.85, 0.65, 0.30)):
    """Vikingo: personaje base + barba + (casco redondo | cuernos) + escudo."""
    from .extras import draw_extra
    from .poses import pose as _pose
    from .rig import Pose, world_joints
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr)
    if name:
        p = _pose(name, p, expr=expr)
    draw_extra(ctx, p, kind)
    jj = world_joints(p)
    hx, hy = jj["head"]
    r = 46 * s / 1.9 * 1.25
    if beard:                                                # barba trenzada bajo la barbilla
        ctx.move_to(hx - r * 0.75, hy + r * 0.55)
        ctx.curve_to(hx - r * 0.6, hy + r * 1.45, hx + r * 0.6, hy + r * 1.45, hx + r * 0.75, hy + r * 0.55)
        ctx.curve_to(hx + r * 0.35, hy + r * 0.95, hx - r * 0.35, hy + r * 0.95, hx - r * 0.75, hy + r * 0.55)
        ctx.set_source_rgb(*beard); ctx.fill_preserve(); _o(ctx, 2.5)
        ctx.move_to(hx, hy + r * 1.2); ctx.line_to(hx, hy + r * 1.75); ctx.set_source_rgb(*beard); ctx.set_line_width(r * 0.22)
        ctx.stroke()
    if helmet or horns:
        ctx.save(); ctx.translate(hx, hy)
        ctx.arc(0, 0, r * 1.02, math.pi * 1.02, math.pi * 1.98); ctx.close_path()
        ctx.set_source_rgb(*IRON); ctx.fill_preserve(); _o(ctx, 3)
        ctx.move_to(0, -r); ctx.line_to(0, 0); ctx.move_to(-r, -r * 0.1); ctx.line_to(r, -r * 0.1)
        ctx.set_source_rgb(0.4, 0.42, 0.45); ctx.set_line_width(r * 0.12); ctx.stroke()
        ctx.rectangle(-r * 0.08, -r * 0.1, r * 0.16, r * 0.55); ctx.set_source_rgb(*IRON); ctx.fill_preserve(); _o(ctx, 2)
        if horns:
            for sgn in (-1, 1):
                ctx.move_to(sgn * r * 0.8, -r * 0.5)
                ctx.curve_to(sgn * r * 1.6, -r * 0.8, sgn * r * 1.7, -r * 1.6, sgn * r * 1.3, -r * 2.0)
                ctx.curve_to(sgn * r * 1.3, -r * 1.5, sgn * r * 1.1, -r * 1.0, sgn * r * 0.6, -r * 0.8)
                ctx.close_path(); ctx.set_source_rgb(0.96, 0.92, 0.80); ctx.fill_preserve(); _o(ctx, 3)
        ctx.restore()
    if shield:
        sx, sy = jj["hand_l"]
        round_shield(ctx, sx, sy - 20 * s / 1.5, 70 * s / 1.5)
    return p


def round_shield(ctx, x, y, r, col=(0.80, 0.18, 0.15), col2=(0.95, 0.85, 0.55)):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        a = k * math.pi / 2
        ctx.move_to(x, y); ctx.arc(x, y, r, a, a + math.pi / 4); ctx.close_path(); ctx.set_source_rgb(*col2); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); _o(ctx, 4)
    ctx.arc(x, y, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgb(*IRON); ctx.fill_preserve(); _o(ctx, 2)


def axe(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-6, -10, 12, 150); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(4, -6); ctx.curve_to(40, -30, 60, -10, 62, 20); ctx.curve_to(50, 36, 30, 30, 4, 22); ctx.close_path()
    ctx.set_source_rgb(*IRON); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def horned_helmet(ctx, x, y, s=1.0, crossed=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(*IRON); ctx.fill_preserve(); _o(ctx, 4)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 70, -40); ctx.curve_to(sgn * 150, -60, sgn * 160, -150, sgn * 120, -190)
        ctx.curve_to(sgn * 115, -140, sgn * 100, -90, sgn * 50, -70); ctx.close_path()
        ctx.set_source_rgb(0.96, 0.92, 0.80); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    if crossed > 0:
        from .v3 import ban_sign
        ban_sign(ctx, x, y - 60 * s, 170 * s, crossed)


def comb(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -60, -20, 120, 26, 8); ctx.set_source_rgb(0.92, 0.85, 0.70); ctx.fill_preserve(); _o(ctx, 2)
    for k in range(14):
        ctx.rectangle(-56 + k * 8, 6, 4, 26); ctx.set_source_rgb(0.92, 0.85, 0.70); ctx.fill_preserve(); _o(ctx, 1)
    for k in range(3):
        ctx.arc(-30 + k * 30, -7, 5, 0, 2 * math.pi); _o(ctx, 1.5)
    ctx.restore()


def tweezers(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -60); ctx.line_to(-14, 50); ctx.move_to(0, -60); ctx.line_to(14, 50)
    ctx.set_source_rgb(0.80, 0.62, 0.30); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(0, -64, 8, 0, 2 * math.pi); ctx.set_source_rgb(0.80, 0.62, 0.30); ctx.fill()
    ctx.restore()


def ear_spoon(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -60); ctx.line_to(0, 50); ctx.set_source_rgb(0.80, 0.62, 0.30); ctx.set_line_width(6); ctx.stroke()
    _ell(ctx, 0, 56, 8, 12); ctx.set_source_rgb(0.80, 0.62, 0.30); ctx.fill()
    ctx.restore()


def filed_teeth(ctx, x, y, s=1.0, u=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -200, -90, 400, 180, 80); ctx.set_source_rgb(0.85, 0.35, 0.40); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(6):
        tx = -150 + k * 60
        rounded(ctx, tx - 26, -70, 52, 90, 10); ctx.set_source_rgb(0.98, 0.96, 0.90); ctx.fill_preserve(); _o(ctx, 3)
        if k in (1, 2, 3, 4):
            for j in range(3):
                if j / 3 < u:
                    ctx.move_to(tx - 22, -50 + j * 22); ctx.line_to(tx + 22, -50 + j * 22); _o(ctx, 4)
    ctx.restore()


def stockfish(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, -90); ctx.curve_to(30, -60, 26, 40, 8, 80); ctx.line_to(-8, 80); ctx.curve_to(-26, 40, -30, -60, 0, -90)
    ctx.set_source_rgb(0.80, 0.72, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-8, 80); ctx.line_to(-26, 110); ctx.line_to(26, 110); ctx.line_to(8, 80); ctx.set_source_rgb(0.75, 0.66, 0.50)
    ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -60, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def drying_rack(ctx, x, ground, n=6, lt=0.0):
    ctx.move_to(x - 260, ground); ctx.line_to(x - 260, ground - 300); ctx.move_to(x + 260, ground); ctx.line_to(x + 260, ground - 300)
    ctx.move_to(x - 280, ground - 290); ctx.line_to(x + 280, ground - 290); _o(ctx, 8)
    for k in range(n):
        stockfish(ctx, x - 220 + k * 88, ground - 180, 0.8, 4 * math.sin(lt * 1.5 + k))


def shark(ctx, x, y, s=1.0, buried=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-220, 0); ctx.curve_to(-120, -70, 120, -70, 200, -10); ctx.line_to(260, -60); ctx.line_to(250, 10); ctx.line_to(270, 60)
    ctx.line_to(200, 20); ctx.curve_to(120, 60, -120, 60, -220, 0); ctx.close_path()
    ctx.set_source_rgb(0.45, 0.50, 0.55); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-20, -50); ctx.line_to(20, -110); ctx.line_to(50, -48); ctx.set_source_rgb(0.45, 0.50, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(-170, -10, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for k in range(4):
        ctx.move_to(-130 + k * 14, -20); ctx.line_to(-136 + k * 14, 20); _o(ctx, 2)
    ctx.restore()
    if buried > 0:
        rnd = random.Random(2)
        for _ in range(int(60 * buried)):
            ctx.arc(x + rnd.uniform(-280 * s, 280 * s), y + rnd.uniform(-60, 70) * s, rnd.uniform(8, 16) * s, 0, 2 * math.pi)
            ctx.set_source_rgb(*rnd.choice(((0.55, 0.52, 0.48), (0.65, 0.62, 0.58), (0.45, 0.43, 0.40)))); ctx.fill()


def hakarl_cubes(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 20, 150, 30); ctx.set_source_rgb(0.92, 0.92, 0.90); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(6):
        rounded(ctx, -100 + (k % 3) * 70, -30 + (k // 3) * 30, 50, 40, 6); ctx.set_source_rgb(0.92, 0.88, 0.72); ctx.fill_preserve()
        _o(ctx, 2)
    ctx.restore()


def drinking_horn(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, -30); ctx.curve_to(80, -30, 140, 10, 160, 60); ctx.curve_to(120, 30, 70, 20, 0, 30); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -8, -34, 16, 68, 4); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def keys_belt(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(3):
        a = 0.15 * math.sin(lt * 3 + k)
        ctx.save(); ctx.rotate(a + (k - 1) * 0.2)
        ctx.move_to(0, 0); ctx.line_to(0, 90 + k * 10); ctx.set_source_rgb(0.80, 0.62, 0.30); ctx.set_line_width(7); ctx.stroke()
        ctx.rectangle(-14, 80 + k * 10, 28, 12); ctx.fill()
        ctx.restore()
    ctx.arc(0, 0, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.80, 0.62, 0.30); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def thor_hammer(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -60); ctx.line_to(0, 10); ctx.set_source_rgb(0.70, 0.72, 0.75); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-45, 10); ctx.line_to(45, 10); ctx.line_to(35, 70); ctx.line_to(0, 50); ctx.line_to(-35, 70); ctx.close_path()
    ctx.set_source_rgb(0.70, 0.72, 0.75); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -70, 12, 0, 2 * math.pi); _o(ctx, 4)
    ctx.restore()


def hnefatafl(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    n = 9; c = 40
    rounded(ctx, -n * c / 2 - 16, -n * c / 2 - 16, n * c + 32, n * c + 32, 10); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for i in range(n):
        for j in range(n):
            ctx.rectangle(-n * c / 2 + i * c, -n * c / 2 + j * c, c, c)
            ctx.set_source_rgb(*((0.85, 0.70, 0.45) if (i + j) % 2 else (0.78, 0.62, 0.38))); ctx.fill()
    pieces = [(4, 4, "k")] + [(4, 2, "w"), (4, 3, "w"), (4, 5, "w"), (4, 6, "w"), (2, 4, "w"), (3, 4, "w"), (5, 4, "w"), (6, 4, "w")]
    pieces += [(0, k, "b") for k in (3, 4, 5)] + [(8, k, "b") for k in (3, 4, 5)] + [(k, 0, "b") for k in (3, 4, 5)] + \
        [(k, 8, "b") for k in (3, 4, 5)] + [(1, 4, "b"), (7, 4, "b"), (4, 1, "b"), (4, 7, "b")]
    for (i, j, t) in pieces:
        px, py = -n * c / 2 + i * c + c / 2, -n * c / 2 + j * c + c / 2
        if t == "k":
            py -= 4 * abs(math.sin(lt * 3))
        ctx.arc(px, py, 14 if t != "k" else 18, 0, 2 * math.pi)
        ctx.set_source_rgb(*({"k": GOLD, "w": (0.95, 0.95, 0.92), "b": (0.15, 0.15, 0.17)}[t])); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def sunstone(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-50, -20); ctx.line_to(10, -60); ctx.line_to(60, -10); ctx.line_to(0, 40); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.95, 1, 0.8); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-20, -10); ctx.line_to(20, -40); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    glow(ctx, x, y, 90 * s, (1, 0.95, 0.6), 0.35 + 0.2 * math.sin(lt * 4))


def drakkar(ctx, x, y, s=1.0, lt=0.0, sail=True, rowing=1.0, facing=1):
    """Barco largo con cabeza de dragón, escudos, vela a rayas y remos."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(lt * 1.6)); ctx.rotate(0.02 * math.sin(lt * 1.3)); ctx.scale(s * facing, s)
    if sail:
        ctx.move_to(0, -40); ctx.line_to(0, -440); _o(ctx, 10)
        ctx.save()
        ctx.move_to(-170, -400); ctx.curve_to(-190, -250, -180, -150, -170, -110); ctx.line_to(170, -110)
        ctx.curve_to(180, -150, 190, -250, 170, -400); ctx.close_path(); ctx.clip_preserve()
        ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill()
        for k in range(-4, 5, 2):
            ctx.rectangle(k * 42, -420, 42, 340); ctx.set_source_rgb(0.80, 0.15, 0.15); ctx.fill()
        ctx.restore()
        ctx.move_to(-170, -400); ctx.curve_to(-190, -250, -180, -150, -170, -110); ctx.line_to(170, -110)
        ctx.curve_to(180, -150, 190, -250, 170, -400); ctx.close_path(); _o(ctx, 4)
        ctx.move_to(-200, -405); ctx.line_to(200, -405); _o(ctx, 8)
    for k in range(9):                                           # remos
        ox = -280 + k * 70
        a = 0.35 * math.sin(lt * 3 + k * 0.3) * rowing
        ctx.move_to(ox, -50); ctx.line_to(ox - 60 + 90 * a, 70); ctx.set_source_rgb(*WOOD); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-400, -90); ctx.curve_to(-300, 20, 300, 20, 400, -90); ctx.line_to(360, -60); ctx.curve_to(250, -30, -250, -30, -360, -60)
    ctx.close_path(); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(4):
        ctx.move_to(-360 + k * 8, -70 + k * 12); ctx.curve_to(-250, -30 + k * 12, 250, -30 + k * 12, 360 - k * 8, -70 + k * 12)
        ctx.set_source_rgba(0.2, 0.12, 0.06, 0.5); ctx.set_line_width(2); ctx.stroke()
    for k in range(9):
        round_shield(ctx, -280 + k * 70, -62, 26, ((0.80, 0.18, 0.15), (0.15, 0.35, 0.65), (0.95, 0.80, 0.30))[k % 3])
    ctx.move_to(360, -60); ctx.curve_to(420, -120, 440, -200, 400, -250); ctx.set_source_rgb(*WOOD); ctx.set_line_width(26); ctx.stroke()
    ctx.move_to(360, -60); ctx.curve_to(420, -120, 440, -200, 400, -250); _o(ctx, 3)
    _ell(ctx, 410, -265, 40, 26); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)       # dragón
    ctx.move_to(445, -265); ctx.line_to(480, -250); ctx.line_to(445, -255); _o(ctx, 3)
    ctx.arc(418, -275, 6, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.move_to(-360, -60); ctx.curve_to(-420, -120, -430, -200, -390, -230); ctx.set_source_rgb(*WOOD); ctx.set_line_width(22); ctx.stroke()
    ctx.restore()


def holmgang_cloth(ctx, x, y, w=600, h=160):
    ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y); ctx.line_to(x + w / 2 + 80, y + h); ctx.line_to(x - w / 2 - 80, y + h)
    ctx.close_path(); ctx.set_source_rgb(0.85, 0.78, 0.62); ctx.fill_preserve(); _o(ctx, 4)
    for cx, cy in ((x - w / 2, y), (x + w / 2, y), (x + w / 2 + 80, y + h), (x - w / 2 - 80, y + h)):
        ctx.move_to(cx, cy); ctx.line_to(cx, cy - 50); _o(ctx, 6)


def runes(ctx, x, y, s=1.0, u=1.0, col=(0.3, 0.25, 0.2)):
    """Runas rayadas (aprox. «halftan»)."""
    glyphs = [
        [(0, 0, 0, 60), (30, 0, 30, 60), (0, 30, 30, 20)],
        [(0, 0, 0, 60), (0, 0, 25, 15), (0, 30, 25, 15)],
        [(0, 0, 0, 60), (0, 10, 25, 0), (0, 25, 25, 15)],
        [(0, 0, 0, 60), (0, 0, 25, 20), (25, 20, 0, 40)],
        [(0, 0, 0, 60), (0, 0, 25, 15), (25, 15, 0, 30), (0, 30, 25, 60)],
        [(0, 0, 0, 60), (0, 0, 25, 15), (0, 25, 25, 40)],
        [(0, 0, 0, 60), (30, 0, 30, 60), (0, 10, 30, 50)],
    ]
    n = int(len(glyphs) * u + 0.999)
    for i, g in enumerate(glyphs[:n]):
        for (x0, y0, x1, y1) in g:
            ctx.move_to(x + (i * 50 + x0) * s, y + y0 * s); ctx.line_to(x + (i * 50 + x1) * s, y + y1 * s)
        ctx.set_source_rgb(*col); ctx.set_line_width(5 * s); ctx.stroke()


def odin_eye(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.90, 0.86); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-60, -60); ctx.line_to(60, 60); ctx.move_to(-60, -20); ctx.line_to(20, 60); _o(ctx, 3)
    ctx.arc(30, -10, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    rounded(ctx, -60, -26, 50, 30, 6); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill()
    ctx.restore()


# =============================================================================
# Fondos
# =============================================================================
def casa_larga(ctx, lt, dark=0.0, smoke_u=0.6, fire_x=960):
    _grad(ctx, lerp_col((0.45, 0.32, 0.20), (0.10, 0.07, 0.05), dark), lerp_col((0.38, 0.26, 0.16), (0.08, 0.05, 0.04), dark), 0, 880)
    ctx.move_to(0, 120); ctx.line_to(960, -40); ctx.line_to(W, 120); _outline(ctx, 4)
    for x in range(120, W, 300):                                  # postes y vigas
        ctx.rectangle(x - 18, 60, 36, 820); ctx.set_source_rgb(*lerp_col(WOOD_D, (0.05, 0.03, 0.02), dark)); ctx.fill_preserve(); _outline(ctx, 3)
    for y in range(200, 880, 120):
        ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3); ctx.stroke()
    for sx in (0, W - 520):                                       # bancos
        ctx.rectangle(sx, 760, 520, 50); ctx.set_source_rgb(*lerp_col(WOOD, (0.1, 0.06, 0.04), dark)); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.rectangle(sx, 810, 520, 70); ctx.set_source_rgb(*lerp_col(WOOD_D, (0.06, 0.04, 0.02), dark)); ctx.fill_preserve(); _outline(ctx, 3)
        for k in range(3):                                         # pieles
            _ell(ctx, sx + 90 + k * 170, 755, 70, 16); ctx.set_source_rgb(*lerp_col((0.75, 0.62, 0.45), (0.15, 0.1, 0.08), dark)); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*lerp_col((0.40, 0.30, 0.20), (0.08, 0.06, 0.04), dark)); ctx.fill()
    ctx.rectangle(fire_x - 220, 880, 440, 40); ctx.set_source_rgb(0.5, 0.5, 0.52); ctx.fill_preserve(); _outline(ctx, 3)     # hogar largo
    fire(ctx, fire_x, 885, 300, 140, lt, 0.9, 1)
    if smoke_u > 0:
        smoke(ctx, fire_x, 700, lt, smoke_u, 3)
    glow(ctx, fire_x, 800, 600, (1, 0.6, 0.25), 0.22 + 0.25 * dark)


def fiordo(ctx, lt, snow=1.0, dusk=0.0, night=False, house=True, water=True):
    if night:
        _grad(ctx, (0.04, 0.06, 0.15), (0.10, 0.14, 0.28), 0, 760)
        for k in range(5):                                         # aurora
            ctx.move_to(0, 200 + k * 30)
            for x in range(0, W + 1, 60):
                ctx.line_to(x, 200 + k * 30 + 60 * math.sin(x / 300 + lt * 0.5 + k))
            ctx.set_source_rgba(0.3, 1.0, 0.6, 0.12); ctx.set_line_width(40); ctx.stroke()
    else:
        _grad(ctx, lerp_col((0.62, 0.78, 0.92), (0.95, 0.55, 0.40), dusk), lerp_col((0.90, 0.93, 0.96), (1.0, 0.80, 0.60), dusk), 0, 760)
    for (pts, col) in ((((0, 640), (200, 300), (420, 520), (640, 260), (900, 600), (900, 760), (0, 760)), (0.38, 0.42, 0.48)),
                       (((1100, 600), (1350, 280), (1600, 460), (1800, 240), (1920, 380), (1920, 760), (1100, 760)), (0.40, 0.44, 0.50))):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path(); ctx.set_source_rgb(*(lerp_col(col, (0.1, 0.1, 0.15), 0.6) if night else col)); ctx.fill_preserve(); _outline(ctx, 3)
        for i in (1, 3):
            px, py = pts[i]
            ctx.move_to(px - 70, py + 70); ctx.line_to(px, py); ctx.line_to(px + 70, py + 70); ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, 0.9 * snow); ctx.fill()
    if water:
        ctx.rectangle(0, 700, W, 100); ctx.set_source_rgb(*((0.12, 0.18, 0.30) if night else (0.30, 0.48, 0.62))); ctx.fill()
        for k in range(10):
            xx = (k * 230 + lt * 30) % (W + 100) - 50
            ctx.move_to(xx, 730 + (k % 3) * 20); ctx.line_to(xx + 60, 730 + (k % 3) * 20)
            ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 790, W, 290); ctx.set_source_rgb(*lerp_col((0.92, 0.94, 0.97), (0.50, 0.55, 0.40), 1 - snow))
    if night:
        ctx.set_source_rgb(0.25, 0.28, 0.38)
    ctx.fill()
    if house:
        hx, hy = 1450, 840
        ctx.move_to(hx - 320, hy); ctx.curve_to(hx - 320, hy - 200, hx + 320, hy - 200, hx + 320, hy); ctx.close_path()
        ctx.set_source_rgb(*(TURF if snow < 0.5 else (0.95, 0.96, 0.98))); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.rectangle(hx - 300, hy - 40, 600, 40); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.rectangle(hx - 30, hy - 90, 60, 90); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)
        smoke(ctx, hx, hy - 180, lt, 0.5, 2)
    if snow > 0.3:
        rnd = random.Random(5)
        for _ in range(60):
            sp = rnd.uniform(40, 90)
            xx = rnd.uniform(0, W) + 20 * math.sin(lt + _)
            yy = (rnd.uniform(0, 1080) + lt * sp) % 1080
            ctx.arc(xx, yy, rnd.uniform(2, 5), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * snow); ctx.fill()


def mar(ctx, lt, storm=0.0):
    _grad(ctx, lerp_col((0.60, 0.75, 0.88), (0.25, 0.28, 0.35), storm), lerp_col((0.85, 0.90, 0.95), (0.40, 0.42, 0.48), storm), 0, 640)
    for k in range(6):
        y = 620 + k * 80
        ctx.move_to(0, y)
        for x in range(0, W + 1, 40):
            ctx.line_to(x, y + (18 + 30 * storm) * math.sin(x / 120 + lt * (1.5 + k * 0.2) + k))
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
        ctx.set_source_rgb(*lerp_col((0.25, 0.45, 0.62), (0.12, 0.25, 0.40), k / 6)); ctx.fill()


def thing_field(ctx, lt):
    _grad(ctx, (0.62, 0.78, 0.92), (0.90, 0.93, 0.96), 0, 700)
    ctx.move_to(0, 700)
    for x in range(0, W + 1, 60):
        ctx.line_to(x, 520 - 120 * math.sin(x / 500) - 40 * math.sin(x / 150))
    ctx.line_to(W, 700); ctx.close_path(); ctx.set_source_rgb(0.40, 0.50, 0.38); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.move_to(1300, 700); ctx.line_to(1500, 380); ctx.line_to(1700, 700); ctx.close_path(); ctx.set_source_rgb(0.35, 0.33, 0.32)
    ctx.fill_preserve(); _outline(ctx, 3)                          # roca de la ley
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(0.50, 0.62, 0.35); ctx.fill()
    for k in range(12):                                            # círculo de piedras
        a = k * 2 * math.pi / 12
        _ell(ctx, 960 + math.cos(a) * 620, 900 + math.sin(a) * 120, 40, 24); ctx.set_source_rgb(0.55, 0.55, 0.56); ctx.fill_preserve()
        _outline(ctx, 3)


def santa_sofia(ctx, lt):
    _grad(ctx, (0.80, 0.70, 0.50), (0.60, 0.48, 0.30), 0, 880)
    ctx.arc(960, 520, 520, math.pi, 2 * math.pi); ctx.set_source_rgba(1, 0.92, 0.7, 0.35); ctx.fill()
    for k in range(9):
        ctx.arc(960 + math.cos(math.pi + k * math.pi / 8) * 480, 520 + math.sin(math.pi + k * math.pi / 8) * 480, 22, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 0.85, 0.7); ctx.fill()
    for x in (300, 1620):
        ctx.rectangle(x - 60, 300, 120, 580); ctx.set_source_rgb(0.70, 0.30, 0.30); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.45, 0.32); ctx.fill()
    ctx.rectangle(560, 640, 800, 50); ctx.set_source_rgb(0.85, 0.82, 0.76); ctx.fill_preserve(); _outline(ctx, 4)      # barandilla
    for k in range(9):
        ctx.rectangle(580 + k * 95, 690, 30, 190); ctx.set_source_rgb(0.85, 0.82, 0.76); ctx.fill_preserve(); _outline(ctx, 3)


def mapa_atlantico(ctx, lt, u=0.0):
    _grad(ctx, (0.40, 0.62, 0.80), (0.30, 0.50, 0.70))
    def land(pts, col=(0.82, 0.76, 0.55)):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 3)
    land([(1500, 300), (1620, 220), (1720, 300), (1700, 520), (1600, 640), (1520, 560), (1480, 420)])          # Escandinavia
    land([(1300, 480), (1400, 460), (1420, 620), (1340, 700), (1290, 600)])                                    # Britania
    land([(1060, 360), (1180, 330), (1220, 400), (1120, 440)])                                                 # Islandia
    land([(620, 120), (900, 100), (980, 260), (860, 420), (700, 380), (600, 240)], (0.95, 0.97, 1.0))          # Groenlandia
    land([(0, 300), (300, 260), (420, 420), (380, 640), (200, 820), (0, 860)])                                 # Norteamérica
    pts = [(1560, 420), (1160, 390), (800, 400), (520, 470), (330, 520)]
    n = len(pts) - 1
    seg = u * n
    ctx.move_to(*pts[0])
    for i in range(1, n + 1):
        if i <= seg:
            ctx.line_to(*pts[i])
        else:
            f = seg - (i - 1)
            if f > 0:
                ctx.line_to(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            break
    ctx.set_source_rgb(*RED); ctx.set_line_width(8); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    if u >= 1:
        ctx.arc(330, 520, 18, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
        text_center(ctx, "TERRANOVA", 330, 580, 36, (1, 1, 1), "Inter Display", outline=6)


def opera(ctx, lt):
    from .fondos import escenario_rojo
    escenario_rojo(ctx, lt)
