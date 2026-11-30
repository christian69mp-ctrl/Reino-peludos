"""Personajes, objetos y decorados del vídeo 2 (tradiciones terroríficas)."""
from __future__ import annotations

import math
import random

import cairo

from .fondos import _STARS_I, _grad, _mountains, _outline, lerp_col
from .fx import GOLD, glow, rounded, text_center
from .props import fire, flame
from .rig import Pose, skeleton, _origin

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


# =============================================================================
# Objetos
# =============================================================================
def chicken_bucket(ctx, x, y, s=1.0, ang=0.0):
    """Cubo de pollo frito genérico (rayas rojas, sin marca)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    for k in range(4):                                       # muslitos asomando
        cx = -36 + k * 24
        ctx.save(); ctx.translate(cx, -70); ctx.rotate(-0.3 + k * 0.2); ctx.scale(20, 26)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.80, 0.52, 0.18); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.move_to(-55, -55); ctx.line_to(55, -55); ctx.line_to(42, 50); ctx.line_to(-42, 50); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.save(); ctx.move_to(-55, -55); ctx.line_to(55, -55); ctx.line_to(42, 50); ctx.line_to(-42, 50)
    ctx.close_path(); ctx.clip()
    for k in range(-3, 4):
        ctx.rectangle(k * 22 - 6, -60, 12, 120); ctx.set_source_rgb(0.86, 0.14, 0.16); ctx.fill()
    ctx.restore()
    ctx.move_to(-55, -55); ctx.line_to(55, -55); ctx.line_to(42, 50); ctx.line_to(-42, 50); ctx.close_path(); _o(ctx, 3)
    ctx.restore()


def drumstick(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 40); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); ctx.translate(0, -18); ctx.scale(24, 30); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.80, 0.52, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def skates(ctx, j, facing=1):
    """Patines en los pies (se dibujan encima de las zapatillas)."""
    for s in ("l", "r"):
        ax, ay = j[f"ankle_{s}"]
        sc = (j["hip"][1] - j["neck"][1]) / 95.0
        for k in (-14, 8, 30):
            ctx.arc(ax + k * sc * facing, ay + 14 * sc, 6 * sc, 0, 2 * math.pi)
            ctx.set_source_rgb(0.95, 0.75, 0.15); ctx.fill_preserve(); _o(ctx, 2)
        ctx.rectangle(ax - 22 * sc if facing > 0 else ax - 36 * sc, ay + 4 * sc, 58 * sc, 5 * sc)
        ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.fill()


def spider(ctx, x, y, s=1.0, lt=0.0, seed=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for side in (-1, 1):
        for k in range(4):
            a = math.radians(-50 + k * 30)
            wig = math.sin(lt * 10 + k + seed) * 6
            ctx.move_to(0, 0)
            ctx.line_to(side * math.cos(a) * 26, math.sin(a) * 26 - 8 + wig)
            ctx.line_to(side * math.cos(a) * 42, math.sin(a) * 26 + 14 + wig)
    _o(ctx, 3)
    ctx.arc(0, 0, 13, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, -14, 8, 0, 2 * math.pi); ctx.fill()
    for ex in (-3, 3):
        ctx.arc(ex, -16, 2.5, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def web(ctx, x, y, r, u=1.0, col=(0.85, 0.85, 0.9), alpha=0.9, lw=2.0):
    """Telaraña radial que se teje (u 0..1)."""
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y)
    n = 8
    for k in range(n):
        a = k * 2 * math.pi / n
        ctx.move_to(0, 0); ctx.line_to(math.cos(a) * r * min(1, u * 2), math.sin(a) * r * min(1, u * 2))
    ctx.set_source_rgba(*col, alpha); ctx.set_line_width(lw); ctx.stroke()
    rings = int(6 * max(0, u * 2 - 1))
    for i in range(1, rings + 1):
        rr = r * i / 6
        for k in range(n + 1):
            a = k * 2 * math.pi / n
            (ctx.move_to if k == 0 else ctx.line_to)(math.cos(a) * rr, math.sin(a) * rr)
        ctx.set_source_rgba(*col, alpha); ctx.set_line_width(lw); ctx.stroke()
    ctx.restore()


def broom(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.line_to(110, 0)
    ctx.set_source_rgb(0.5, 0.32, 0.16); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(100, -6); ctx.line_to(170, -26); ctx.line_to(175, 26); ctx.line_to(100, 6); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.70, 0.35); ctx.fill_preserve(); _o(ctx, 2.5)
    for k in range(5):
        ctx.move_to(110, -4 + k * 2); ctx.line_to(172, -22 + k * 11)
        ctx.set_source_rgb(0.65, 0.5, 0.22); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def coal(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-20, 8); ctx.line_to(-12, -14); ctx.line_to(8, -18); ctx.line_to(22, -2); ctx.line_to(12, 14)
    ctx.line_to(-10, 16); ctx.close_path()
    ctx.set_source_rgb(0.12, 0.12, 0.13); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def devil_figure(ctx, x, ground, s=1.0, burn=0.0, lt=0.0):
    """Figura/piñata del diablo para la quema."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    k = 1 - 0.6 * burn
    ctx.save(); ctx.scale(1, k)
    ctx.move_to(-40, 0); ctx.line_to(-30, -160); ctx.line_to(30, -160); ctx.line_to(40, 0); ctx.close_path()
    ctx.set_source_rgb(0.82, 0.12, 0.12); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -200, 45, 0, 2 * math.pi); ctx.fill_preserve(); _o(ctx, 3)
    for d in (-1, 1):
        ctx.move_to(d * 25, -235); ctx.line_to(d * 50, -290); ctx.line_to(d * 40, -230); ctx.close_path()
        ctx.set_source_rgb(0.15, 0.1, 0.1); ctx.fill()
        ctx.arc(d * 16, -208, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.9, 0.2); ctx.fill()
    ctx.move_to(-18, -180); ctx.line_to(18, -180); _o(ctx, 3)
    ctx.move_to(35, -40); ctx.curve_to(90, -60, 70, -120, 100, -130); _o(ctx, 5)
    ctx.restore()
    if burn > 0:
        fire(ctx, 0, 0, 160, 260 * min(1, burn * 1.5), lt, 1.0, 3)
    ctx.restore()


def horse_skull_mari(ctx, x, y, s=1.0, jaw=0.0, lt=0.0):
    """Mari Lwyd: calavera de caballo en un palo con sábana, cintas y cascabeles."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-120, 40); ctx.curve_to(-160, 250, -120, 420, -90, 520); ctx.line_to(90, 520)
    ctx.curve_to(120, 420, 160, 250, 120, 40); ctx.close_path()
    ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(4):
        ctx.move_to(-80 + k * 55, 120); ctx.curve_to(-90 + k * 55, 300, -70 + k * 55, 400, -85 + k * 55, 510)
        ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(5); ctx.stroke()
    for k, col in enumerate(((0.85, 0.15, 0.2), (0.2, 0.5, 0.85), (0.2, 0.65, 0.3), GOLD)):
        sw = math.sin(lt * 3 + k) * 10
        ctx.move_to(-60 + k * 40, 30); ctx.curve_to(-70 + k * 40 + sw, 120, -50 + k * 40 - sw, 180, -60 + k * 40 + sw, 260)
        ctx.set_source_rgb(*col); ctx.set_line_width(10); ctx.stroke()
    # cráneo alargado
    ctx.move_to(-70, -40); ctx.curve_to(-80, -140, -10, -170, 40, -150)
    ctx.curve_to(110, -125, 170, -60, 180, -20); ctx.curve_to(185, 0, 170, 10, 150, 8)
    ctx.line_to(-50, 30); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.93, 0.86); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(10, -90, 26, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    glow(ctx, 10, -90, 30, (1, 0.3, 0.2), 0.35)
    ctx.save(); ctx.translate(0, jaw * 40); ctx.rotate(jaw * 0.25)      # mandíbula
    ctx.move_to(-30, 30); ctx.line_to(160, 14); ctx.curve_to(170, 40, 150, 60, 120, 55); ctx.line_to(-20, 60)
    ctx.close_path(); ctx.set_source_rgb(0.92, 0.90, 0.82); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(7):
        ctx.rectangle(20 + k * 18, 10, 12, 14); ctx.set_source_rgb(1, 1, 0.95); ctx.fill_preserve(); _o(ctx, 1.5)
    ctx.restore()
    for k in range(7):
        ctx.rectangle(20 + k * 18, -2, 12, 14); ctx.set_source_rgb(1, 1, 0.95); ctx.fill_preserve(); _o(ctx, 1.5)
    for k, (bx, by) in enumerate(((-90, 0), (-60, 40), (100, 40))):       # cascabeles
        ctx.arc(bx, by + math.sin(lt * 12 + k) * 4, 12, 0, 2 * math.pi)
        ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def kallikantzaros(ctx, x, ground, s=1.0, lt=0.0, seed=0, mode="walk"):
    """Duende griego: cuerpo encorvado, piel verde-gris, orejas puntiagudas, cola."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ph = lt * 6 + seed
    bob = abs(math.sin(ph)) * 6 if mode == "walk" else 0
    ctx.translate(0, -bob)
    col = (0.42, 0.50, 0.36)
    for d, k in ((-1, 0), (1, 1)):
        sw = math.sin(ph + k * math.pi) * 15 if mode == "walk" else 0
        ctx.move_to(d * 15, -60); ctx.line_to(d * 20 + sw, -25); ctx.line_to(d * 12 + sw, 0)
        ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-20, -60); ctx.curve_to(-90, -80, -100, -40, -120, -70 + math.sin(lt * 4 + seed) * 10)
    ctx.set_source_rgb(*col); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.translate(0, -95); ctx.rotate(0.3); ctx.scale(38, 45); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    hx, hy = 30, -150
    for d in (-1, 1):
        ctx.move_to(hx + d * 18, hy - 10); ctx.line_to(hx + d * 55, hy - 40); ctx.line_to(hx + d * 22, hy + 6); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.arc(hx, hy, 30, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for ex in (-10, 10):
        ctx.arc(hx + ex, hy - 6, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.9, 0.2); ctx.fill()
        ctx.arc(hx + ex + 1, hy - 6, 3, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(hx - 14, hy + 12); ctx.line_to(hx + 14, hy + 12); _o(ctx, 3)
    for k in range(3):
        ctx.move_to(hx - 10 + k * 10, hy + 12); ctx.line_to(hx - 6 + k * 10, hy + 20); ctx.line_to(hx - 2 + k * 10, hy + 12)
        ctx.close_path(); ctx.set_source_rgb(1, 1, 0.9); ctx.fill()
    if mode == "saw":                                     # brazos con sierra
        a = math.sin(lt * 9 + seed) * 25
        ctx.move_to(10, -105); ctx.line_to(60 + a, -100)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def saw(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, -12); ctx.line_to(140, -6); ctx.line_to(140, 10); ctx.line_to(0, 12); ctx.close_path()
    ctx.set_source_rgb(0.8, 0.82, 0.86); ctx.fill_preserve(); _o(ctx, 2)
    for k in range(14):
        ctx.move_to(k * 10, 12); ctx.line_to(k * 10 + 5, 20); ctx.line_to(k * 10 + 10, 11)
    ctx.set_source_rgb(0.7, 0.72, 0.76); ctx.fill()
    ctx.rectangle(-36, -16, 36, 32); ctx.set_source_rgb(0.5, 0.3, 0.15); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def colander(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 60, 0, math.pi); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.77, 0.82); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(12):
        a = math.pi * (0.1 + 0.8 * (k % 6) / 5)
        r = 20 + (k // 6) * 22
        ctx.arc(math.cos(a) * r, math.sin(a) * r * 0.8, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.rectangle(-90, -6, 30, 12); ctx.rectangle(60, -6, 30, 12); ctx.set_source_rgb(0.6, 0.62, 0.66); ctx.fill()
    ctx.restore()


def world_tree(ctx, x, ground, cut=0.0, lt=0.0):
    """Árbol gigante que sostiene el mundo; cut 0..1 = cuánto lo han serrado."""
    ctx.rectangle(x - 70, ground - 600, 140, 600)
    ctx.set_source_rgb(0.45, 0.30, 0.16); ctx.fill_preserve(); _o(ctx, 5)
    for k in range(8):
        ctx.move_to(x - 50 + k * 14, ground - 580); ctx.line_to(x - 55 + k * 14, ground - 20)
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(4); ctx.stroke()
    if cut > 0:
        y = ground - 300
        ctx.move_to(x - 70, y - 10); ctx.line_to(x - 70 + 140 * cut, y); ctx.line_to(x - 70, y + 10); ctx.close_path()
        ctx.set_source_rgb(0.15, 0.1, 0.06); ctx.fill()
    ctx.arc(x, ground - 700, 260, 0, 2 * math.pi)          # el «mundo» encima
    ctx.set_source_rgb(0.30, 0.55, 0.80); ctx.fill_preserve(); _o(ctx, 5)
    for cx, cy, r in ((-90, -40, 80), (80, 30, 100), (30, -140, 60)):
        ctx.arc(x + cx, ground - 700 + cy, r, 0, 2 * math.pi); ctx.set_source_rgb(0.35, 0.65, 0.35); ctx.fill()


def birch_switch(ctx, x, y, ang, s=1.0):
    from .props import birch
    birch(ctx, x, y, ang, s)


def perchta_mask(ctx, x, y, s=1.0, ugly=True, lt=0.0):
    """Máscara de Perchta (bonita o horrible)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if ugly:
        for d in (-1, 1):
            ctx.move_to(d * 40, -60); ctx.curve_to(d * 110, -120, d * 140, -200, d * 120, -260)
            ctx.curve_to(d * 100, -180, d * 70, -120, d * 20, -80); ctx.close_path()
            ctx.set_source_rgb(0.85, 0.78, 0.62); ctx.fill_preserve(); _o(ctx, 3)
        ctx.save(); ctx.scale(90, 110); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.50, 0.30, 0.18); ctx.fill_preserve(); _o(ctx, 4)
        for d in (-1, 1):
            ctx.arc(d * 35, -20, 16, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.2); ctx.fill()
        ctx.move_to(-50, 45); ctx.line_to(50, 45); ctx.line_to(30, 75); ctx.line_to(-30, 75); ctx.close_path()
        ctx.set_source_rgb(*INK); ctx.fill()
        for k in range(5):
            ctx.move_to(-40 + k * 20, 45); ctx.line_to(-34 + k * 20, 62); ctx.line_to(-28 + k * 20, 45)
            ctx.set_source_rgb(1, 1, 0.9); ctx.fill()
        ctx.move_to(0, -10); ctx.curve_to(30, 10, 20, 30, 0, 30); _o(ctx, 3)
    else:
        ctx.save(); ctx.scale(80, 100); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 0.92, 0.88); ctx.fill_preserve(); _o(ctx, 3)
        for k in range(9):                                   # corona de flores
            a = math.pi * (1.1 + k * 0.1)
            ctx.arc(math.cos(a) * 90, math.sin(a) * 105, 14, 0, 2 * math.pi)
            ctx.set_source_rgb(*((0.95, 0.4, 0.5), GOLD, (0.5, 0.75, 1))[k % 3]); ctx.fill()
        for d in (-1, 1):
            ctx.arc(d * 30, -10, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.arc(d * 45, 25, 14, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.5, 0.5); ctx.fill()
        ctx.arc(0, 35, 22, 0.2, math.pi - 0.2); _o(ctx, 4)
    ctx.restore()


def pickle_ornament(ctx, x, y, s=1.0, shine=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.rotate(0.4); ctx.scale(18, 42); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.35, 0.62, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.arc(-6 + (k % 2) * 10, -25 + k * 12, 3, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.45, 0.18); ctx.fill()
    ctx.rectangle(-6, -52, 12, 10); ctx.set_source_rgb(0.8, 0.7, 0.3); ctx.fill()
    if shine > 0:
        glow(ctx, 0, 0, 80, (0.6, 1, 0.4), 0.5 * shine)
    ctx.restore()


# =============================================================================
# Personajes (dibujados sobre el esqueleto común)
# =============================================================================
def _limbs(ctx, j, col=INK, w=9.0):
    for s in ("l", "r"):
        ctx.move_to(*j[f"hip_{s}"]); ctx.line_to(*j[f"knee_{s}"]); ctx.line_to(*j[f"ankle_{s}"])
        ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()


def _arms(ctx, j, col=INK, w=9.0, hand=INK):
    for s in ("l", "r"):
        ctx.move_to(*j[f"shoulder_{s}"]); ctx.line_to(*j[f"elbow_{s}"]); ctx.line_to(*j[f"hand_{s}"])
        ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()
        ctx.arc(*j[f"hand_{s}"], 7, 0, 2 * math.pi); ctx.set_source_rgb(*hand); ctx.fill()


def draw_char(ctx, p: Pose, kind: str, lt=0.0):
    """befana, belsnickel, perchta, perchta_fea, japones, monja, cura."""
    j = skeleton(p)
    ctx.save()
    ctx.translate(p.x, _origin(p, j)); ctx.scale(p.scale, p.scale)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    _limbs(ctx, j)
    for s, sg in (("l", -1), ("r", 1)):
        ax, ay = j[f"ankle_{s}"]
        fd = p.facing if p.facing in (1, -1) else sg
        ctx.move_to(ax, ay + 4); ctx.line_to(ax + fd * 16, ay + 4)
        ctx.set_source_rgb(0.15, 0.1, 0.07); ctx.set_line_width(11); ctx.stroke()
    ctx.save(); ctx.rotate(math.radians(p.torso))
    dress = {"befana": (0.30, 0.22, 0.30), "belsnickel": (0.42, 0.32, 0.22), "perchta": (0.95, 0.95, 0.92),
             "perchta_fea": (0.30, 0.24, 0.18), "japones": (0.25, 0.35, 0.60), "cura": (0.10, 0.10, 0.12),
             "monja": (0.10, 0.10, 0.12)}.get(kind, (0.5, 0.5, 0.5))
    ctx.move_to(-14, -97); ctx.line_to(-38, 4); ctx.line_to(38, 4); ctx.line_to(14, -97); ctx.close_path()
    ctx.set_source_rgb(*dress); ctx.fill_preserve(); _o(ctx, 2.6)
    if kind == "befana":
        for px, py, c in ((-20, -50, (0.6, 0.3, 0.25)), (8, -25, (0.3, 0.45, 0.6)), (-5, -75, (0.6, 0.55, 0.2))):
            ctx.rectangle(px, py, 16, 16); ctx.set_source_rgb(*c); ctx.fill()
    elif kind == "belsnickel":
        for k in range(10):
            ctx.move_to(-36 + k * 8, 4); ctx.line_to(-32 + k * 8, 16); _o(ctx, 3)
    elif kind == "cura":
        ctx.rectangle(-5, -97, 10, 12); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    _arms(ctx, j)
    hx, hy = j["head"]
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(p.torso + p.head))
    R = 40
    skin = (0.88, 0.80, 0.70) if kind in ("befana",) else (1, 1, 1)
    if kind == "belsnickel":
        skin = (0.75, 0.72, 0.70)
    ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source_rgb(*skin); ctx.fill_preserve(); _o(ctx, 9)
    fx = (0.3 * p.facing if p.facing in (1, -1) else 0) * R
    angry = p.expr in ("enfadado", "gritando")
    for i, sx in enumerate((-0.3, 0.3)):
        ctx.arc(sx * R + fx, 0, 0.09 * R, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        if angry:
            d = 1 if i == 0 else -1
            ctx.move_to(sx * R + fx - 0.14 * R, -0.28 * R - d * 0.06 * R); ctx.line_to(sx * R + fx + 0.14 * R, -0.28 * R + d * 0.06 * R)
            _o(ctx, 4)
    if p.expr in ("feliz", "picaro"):
        ctx.arc(fx, 0.25 * R, 0.25 * R, 0.2, math.pi - 0.2); _o(ctx, 4)
    elif angry:
        ctx.arc(fx, 0.6 * R, 0.25 * R, math.pi + 0.3, 2 * math.pi - 0.3); _o(ctx, 4)
    else:
        ctx.move_to(fx - 0.18 * R, 0.42 * R); ctx.line_to(fx + 0.18 * R, 0.42 * R); _o(ctx, 4)
    if kind == "befana":
        ctx.move_to(fx, -0.05 * R); ctx.curve_to(fx + 0.6 * R, 0.1 * R, fx + 0.4 * R, 0.35 * R, fx + 0.05 * R, 0.25 * R)
        ctx.set_source_rgb(0.80, 0.68, 0.58); ctx.fill_preserve(); _o(ctx, 3)
        ctx.move_to(-1.0 * R, 0.1 * R); ctx.curve_to(-1.1 * R, -1.2 * R, 1.1 * R, -1.2 * R, 1.0 * R, 0.1 * R)
        ctx.line_to(0.9 * R, 0.6 * R); ctx.curve_to(0.5 * R, -0.6 * R, -0.5 * R, -0.6 * R, -0.9 * R, 0.6 * R)
        ctx.close_path(); ctx.set_source_rgb(0.25, 0.15, 0.25); ctx.fill_preserve(); _o(ctx, 3)
        for k in range(3):
            ctx.arc(-0.6 * R + k * 0.4 * R, -0.5 * R, 0.06 * R, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.7, 0.2); ctx.fill()
    elif kind == "belsnickel":
        ctx.move_to(-0.85 * R, 0.1 * R); ctx.curve_to(-1.0 * R, 1.4 * R, 1.0 * R, 1.4 * R, 0.85 * R, 0.1 * R)
        ctx.curve_to(0.4 * R, 0.4 * R, -0.4 * R, 0.4 * R, -0.85 * R, 0.1 * R)
        ctx.set_source_rgb(0.35, 0.30, 0.26); ctx.fill()
        for k in range(10):
            a = math.pi * (1.05 + k * 0.09)
            ctx.move_to(math.cos(a) * R * 0.95, math.sin(a) * R * 0.95)
            ctx.line_to(math.cos(a) * R * 1.45, math.sin(a) * R * 1.45 + math.sin(k) * 6)
            ctx.set_source_rgb(0.40, 0.32, 0.24); ctx.set_line_width(11); ctx.stroke()
        for k in range(5):
            ctx.arc(-0.5 * R + k * 0.25 * R, 0.0, 0.05 * R, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    elif kind in ("perchta", "perchta_fea"):
        ctx.restore()
        ctx.save(); ctx.translate(hx, hy)
        perchta_mask(ctx, 0, 0, 0.55, kind == "perchta_fea", lt)
        ctx.move_to(-0.9 * R, -0.6 * R); ctx.curve_to(-1.4 * R, 0.6 * R, -1.3 * R, 2.0 * R, -1.0 * R, 2.6 * R)
        ctx.move_to(0.9 * R, -0.6 * R); ctx.curve_to(1.4 * R, 0.6 * R, 1.3 * R, 2.0 * R, 1.0 * R, 2.6 * R)
        if kind == "perchta":
            ctx.set_source_rgb(0.85, 0.85, 0.88)
        else:
            ctx.set_source_rgb(0.25, 0.2, 0.15)
        ctx.set_line_width(14); ctx.stroke()
    elif kind == "japones":
        ctx.arc(0, -0.25 * R, R * 1.0, math.pi * 1.05, math.pi * 1.95)
        ctx.set_source_rgb(0.12, 0.10, 0.10); ctx.set_line_width(16); ctx.stroke()
    elif kind == "cura":
        ctx.arc(0, -0.25 * R, R * 1.0, math.pi * 1.25, math.pi * 1.75)
        ctx.set_source_rgb(0.5, 0.5, 0.55); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()
    ctx.restore()
    return j


# =============================================================================
# Decorados
# =============================================================================
def tokio(ctx, lt, night=1.0):
    _grad(ctx, lerp_col((0.55, 0.70, 0.90), (0.08, 0.06, 0.20), night),
          lerp_col((0.85, 0.88, 0.95), (0.30, 0.15, 0.35), night), 0, 860)
    r = random.Random(3)
    for k in range(14):                                     # rascacielos con neones
        x = k * 150 - 40
        h = 300 + r.random() * 380
        ctx.rectangle(x, 860 - h, 130, h); ctx.set_source_rgb(0.14, 0.13, 0.22); ctx.fill()
        for wy in range(int(860 - h + 20), 840, 34):
            for wx in range(x + 12, x + 120, 28):
                on = r.random() > 0.45
                ctx.rectangle(wx, wy, 14, 16)
                ctx.set_source_rgba(1, 0.85, 0.5, 0.8 if on else 0.1); ctx.fill()
        if k % 3 == 0:
            ny = 860 - h + 60
            col = ((1, 0.3, 0.6), (0.3, 0.9, 1), (1, 0.8, 0.2))[(k // 3) % 3]
            glow(ctx, x + 65, ny, 70, col, 0.5 + 0.2 * math.sin(lt * 5 + k))
            ctx.rectangle(x + 30, ny - 50, 70, 100); ctx.set_source_rgb(*col); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.30, 0.30, 0.34); ctx.fill()
    for k in range(10):                                     # paso de cebra
        ctx.rectangle(200 + k * 160, 940, 90, 30); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()


def chicken_shop(ctx, x, ground, lt):
    """Local de pollo frito genérico (rojo y blanco)."""
    ctx.rectangle(x - 300, ground - 480, 600, 480); ctx.set_source_rgb(0.96, 0.95, 0.92); ctx.fill_preserve(); _o(ctx, 5)
    ctx.save(); ctx.rectangle(x - 320, ground - 560, 640, 90); ctx.clip()
    for k in range(-8, 9):
        ctx.rectangle(x + k * 40, ground - 560, 20, 90); ctx.set_source_rgb(0.86, 0.14, 0.16); ctx.fill()
    ctx.restore()
    ctx.rectangle(x - 320, ground - 560, 640, 90); _o(ctx, 5)
    rounded(ctx, x - 230, ground - 440, 460, 90, 20); ctx.set_source_rgb(0.86, 0.14, 0.16); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "POLLO FRITO", x, ground - 395, 54, (1, 1, 1), "Inter Display")
    chicken_bucket(ctx, x + 250, ground - 600, 1.3)
    ctx.rectangle(x - 100, ground - 300, 200, 300); ctx.set_source_rgb(0.6, 0.85, 1); ctx.fill_preserve(); _o(ctx, 4)
    glow(ctx, x, ground - 150, 200, (1, 0.9, 0.6), 0.35)
    for k in range(8):                                      # lucecitas
        on = 0.5 + 0.5 * math.sin(lt * 6 + k)
        glow(ctx, x - 280 + k * 80, ground - 470, 20, ((1, 0.3, 0.3), (0.3, 1, 0.4))[k % 2], 0.7 * on)


def caracas(ctx, lt, dawn=0.6):
    _grad(ctx, lerp_col((0.08, 0.10, 0.25), (0.98, 0.70, 0.55), dawn),
          lerp_col((0.30, 0.25, 0.45), (1.0, 0.90, 0.70), dawn), 0, 860)
    _mountains(ctx, 700, [(0, 640), (300, 380), (600, 520), (900, 340), (1300, 500), (1650, 360), (1920, 560)],
               (0.25, 0.42, 0.35), snow=False)
    cols = ((0.95, 0.55, 0.45), (0.98, 0.85, 0.40), (0.45, 0.75, 0.85), (0.70, 0.85, 0.55), (0.95, 0.65, 0.75))
    for k in range(9):                                      # casitas de colores
        x = k * 230 - 60
        h = 230 + (k % 3) * 50
        ctx.rectangle(x, 860 - h, 210, h); ctx.set_source_rgb(*cols[k % 5]); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.rectangle(x + 30, 860 - h + 40, 50, 60); ctx.rectangle(x + 130, 860 - h + 40, 50, 60)
        ctx.set_source_rgb(0.35, 0.5, 0.7); ctx.fill_preserve(); _outline(ctx, 2)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.45, 0.45, 0.48); ctx.fill()
    ctx.move_to(0, 970); ctx.line_to(W, 970); ctx.set_source_rgb(1, 0.9, 0.3); ctx.set_dash([60, 40])
    ctx.set_line_width(8); ctx.stroke(); ctx.set_dash([])


def iglesia(ctx, lt, inside=True):
    if inside:
        _grad(ctx, (0.92, 0.88, 0.80), (0.80, 0.72, 0.60), 0, 860)
        for k in range(5):
            x = 200 + k * 380
            ctx.move_to(x - 70, 700); ctx.line_to(x - 70, 300); ctx.curve_to(x - 70, 200, x, 160, x, 160)
            ctx.curve_to(x, 160, x + 70, 200, x + 70, 300); ctx.line_to(x + 70, 700); ctx.close_path()
            g = cairo.LinearGradient(x, 160, x, 700)
            g.add_color_stop_rgb(0, 0.4, 0.6, 0.95); g.add_color_stop_rgb(0.5, 0.95, 0.4, 0.4); g.add_color_stop_rgb(1, 0.95, 0.85, 0.3)
            ctx.set_source(g); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.62, 0.20, 0.20); ctx.fill()   # alfombra
        ctx.rectangle(0, 860, W, 14); ctx.set_source_rgb(0.95, 0.80, 0.30); ctx.fill()
        for k in range(4):                                  # bancos
            ctx.rectangle(80 + k * 120, 760, 90, 100); ctx.rectangle(1480 + k * 120, 760, 90, 100)
        ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()


def casa_ucrania(ctx, lt, morning=0.0):
    _grad(ctx, lerp_col((0.20, 0.16, 0.22), (0.95, 0.88, 0.70), morning),
          lerp_col((0.14, 0.10, 0.14), (0.85, 0.75, 0.55), morning), 0, 860)
    ctx.rectangle(1450, 160, 300, 300)                     # ventana
    ctx.set_source_rgb(*lerp_col((0.06, 0.08, 0.22), (0.98, 0.90, 0.60), morning)); ctx.fill_preserve()
    _outline(ctx, 8, (0.35, 0.22, 0.1))
    ctx.move_to(1600, 160); ctx.line_to(1600, 460); ctx.move_to(1450, 310); ctx.line_to(1750, 310)
    _outline(ctx, 8, (0.35, 0.22, 0.1))
    if morning > 0:
        g = cairo.LinearGradient(1600, 300, 1100, 860)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.45 * morning); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.move_to(1460, 460); ctx.line_to(1740, 460); ctx.line_to(1300, 900); ctx.line_to(800, 900); ctx.close_path()
        ctx.set_source(g); ctx.fill()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(*lerp_col((0.22, 0.14, 0.08), (0.50, 0.34, 0.20), morning)); ctx.fill()


def bare_tree(ctx, x, ground, s=1.0):
    """Abeto sin decorar."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-18, -50, 36, 50); ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.fill()
    for k, (wd, hh) in enumerate(((210, 170), (170, 160), (125, 150))):
        yy = -50 - k * 120
        ctx.move_to(-wd, yy); ctx.line_to(0, yy - hh - 60); ctx.line_to(wd, yy); ctx.close_path()
        ctx.set_source_rgb(0.13, 0.42, 0.22); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
