"""Objetos y decorados del vídeo 4 (¿Sobrevivirías un día en la Edad Media?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, flame, smoke

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
MUD = (0.62, 0.48, 0.32)
STRAW = (0.90, 0.76, 0.38)
WOOD = (0.50, 0.33, 0.18)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# Animales
# =============================================================================
def cow(ctx, x, ground, s=1.0, lt=0.0, facing=1, chew=True, sleep=False):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    for lx in (-70, -40, 50, 80):
        ctx.rectangle(lx - 9, -90, 18, 90 if not sleep else 20); ctx.set_source_rgb(0.95, 0.95, 0.93); ctx.fill_preserve(); _o(ctx, 3)
    by = -40 if sleep else 0
    rounded(ctx, -110, -190 - by * -1 + (60 if sleep else 0), 240, 110, 50)
    ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    for (px, py, r) in ((-60, -150, 26), (30, -120, 20), (80, -160, 16)):
        _ell(ctx, px, py + (60 if sleep else 0), r * 1.3, r); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill()
    hy = -170 + (60 if sleep else 0) + (3 * math.sin(lt * 6) if chew else 0)
    ctx.move_to(-110, -160 + (60 if sleep else 0)); ctx.curve_to(-140, -170, -150, -120, -160, -100)
    _o(ctx, 5)                                              # cola
    ctx.save(); ctx.translate(150, hy)
    _ell(ctx, 0, 0, 52, 46); ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 20, 26, 34, 24); ctx.set_source_rgb(1.0, 0.75, 0.72); ctx.fill_preserve(); _o(ctx, 3)
    for dx in (10, 30):
        ctx.arc(dx, 26, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for sgn in (-1, 1):
        ctx.move_to(-10 + sgn * 22, -36); ctx.line_to(-10 + sgn * 38, -62); _o(ctx, 6)
    if sleep:
        ctx.move_to(-10, -10); ctx.line_to(10, -10); _o(ctx, 4)
    else:
        ctx.arc(0, -10, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    ctx.restore()


def pig(ctx, x, ground, s=1.0, lt=0.0, facing=1, clothes=0.0, expr="feliz", trot=0.0):
    """Cerdo; clothes 0..1 le pone chaqueta y pantalones."""
    ctx.save(); ctx.translate(x, ground - abs(math.sin(lt * 10)) * 8 * trot); ctx.scale(s * facing, s)
    PINK = (0.98, 0.72, 0.74)
    for i, lx in enumerate((-50, -25, 35, 60)):
        sw = math.sin(lt * 10 + i * 1.6) * 10 * trot
        ctx.move_to(lx, -40); ctx.line_to(lx + sw, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(lx, -40); ctx.line_to(lx + sw, 0)
        ctx.set_source_rgb(*((0.25, 0.30, 0.55) if clothes > 0.5 and i < 2 else PINK)); ctx.set_line_width(10); ctx.stroke()
    _ell(ctx, 0, -80, 95, 58); ctx.set_source_rgb(*PINK); ctx.fill_preserve(); _o(ctx, 4)
    if clothes > 0:
        ctx.save(); _ell(ctx, 0, -80, 95, 58); ctx.clip()
        ctx.rectangle(-20, -150, 130 * clothes, 140); ctx.set_source_rgb(0.55, 0.20, 0.20); ctx.fill()
        ctx.rectangle(-110, -150, 90 * clothes, 140); ctx.set_source_rgb(0.25, 0.30, 0.55); ctx.fill()
        for k in range(3):
            ctx.arc(70, -110 + k * 25, 4, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
        ctx.restore()
        _ell(ctx, 0, -80, 95, 58); _o(ctx, 4)
    ctx.move_to(-95, -90)
    for k in range(4):
        ctx.line_to(-105 - k * 6, -95 - 10 * (k % 2))
    _o(ctx, 4)
    _ell(ctx, 95, -95, 42, 38); ctx.set_source_rgb(*PINK); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(75, -125); ctx.line_to(70, -155); ctx.line_to(95, -132); ctx.close_path()
    ctx.set_source_rgb(*PINK); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 132, -88, 16, 13); ctx.set_source_rgb(1.0, 0.60, 0.65); ctx.fill_preserve(); _o(ctx, 3)
    for dy in (-4, 4):
        ctx.arc(132, -88 + dy, 2.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if expr == "triste":
        ctx.arc(102, -105, 6, math.pi * 1.1, math.pi * 1.9); _o(ctx, 3)
    else:
        ctx.arc(104, -106, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def rooster(ctx, x, ground, s=1.0, lt=0.0, crow=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for lx in (-8, 8):
        ctx.move_to(lx, -40); ctx.line_to(lx, 0); _o(ctx, 4)
    _ell(ctx, 0, -70, 40, 32); ctx.set_source_rgb(0.85, 0.45, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        ctx.move_to(-30, -80); ctx.line_to(-70 - k * 4, -120 + k * 18); ctx.set_source_rgb(*((0.15, 0.4, 0.3), (0.2, 0.2, 0.25))[k % 2])
        ctx.set_line_width(10); ctx.stroke()
    hy = -115 - 10 * crow
    _ell(ctx, 24, hy, 20, 22); ctx.set_source_rgb(0.95, 0.85, 0.6); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        ctx.arc(16 + k * 9, hy - 22, 8, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.move_to(42, hy - 4); ctx.line_to(62, hy - 2 - 8 * crow); ctx.line_to(42, hy + 6 + 6 * crow); ctx.close_path()
    ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(28, hy - 4, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def fleas(ctx, x, y, lt, n=10, spread=80, seed=1):
    rnd = random.Random(seed)
    for _ in range(n):
        ph = rnd.uniform(0, 6)
        u = (lt * rnd.uniform(1.5, 3) + ph) % 1
        px = x + rnd.uniform(-spread, spread) + 30 * u
        py = y - 60 * math.sin(math.pi * u) + rnd.uniform(-20, 20)
        ctx.arc(px, py, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.15, 0.08); ctx.fill()


def beaver(ctx, x, ground, s=1.0, lt=0.0, fishtail=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    BR = (0.50, 0.32, 0.18)
    ctx.save(); ctx.translate(-90, -30); ctx.rotate(0.2)
    if fishtail > 0.5:                                       # cola de pez
        ctx.move_to(0, 0); ctx.line_to(-70, -40); ctx.line_to(-55, 0); ctx.line_to(-70, 40); ctx.close_path()
        ctx.set_source_rgb(0.45, 0.70, 0.85)
    else:
        _ell(ctx, -40, 0, 50, 22); ctx.set_source_rgb(0.30, 0.22, 0.18)
    ctx.fill_preserve(); _o(ctx, 3); ctx.restore()
    _ell(ctx, 0, -60, 90, 60); ctx.set_source_rgb(*BR); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 80, -90, 42, 38); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(98, -62, 22, 26); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(109, -62); ctx.line_to(109, -36); _o(ctx, 2)
    ctx.arc(116, -82, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(92, -104, 5, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def goose(ctx, x, ground, s=1.0, lt=0.0, barnacles=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for lx in (-10, 10):
        ctx.move_to(lx, -30); ctx.line_to(lx, 0); ctx.set_source_rgb(1, 0.6, 0.1); ctx.set_line_width(6); ctx.stroke()
    _ell(ctx, 0, -60, 70, 38); ctx.set_source_rgb(0.30, 0.30, 0.33); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(50, -80); ctx.curve_to(70, -130, 60, -160, 80, -170); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    _ell(ctx, 88, -170, 22, 16); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.fill()
    _ell(ctx, 82, -165, 10, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.move_to(106, -172); ctx.line_to(124, -168); ctx.line_to(106, -162); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    if barnacles > 0:
        for k in range(5):
            bx, by = -40 + k * 18, -30 + (k % 2) * 6
            ctx.save(); ctx.translate(bx, by); ctx.scale(barnacles, barnacles)
            ctx.move_to(-8, 0); ctx.line_to(0, -14); ctx.line_to(8, 0); ctx.close_path()
            ctx.set_source_rgb(0.92, 0.88, 0.80); ctx.fill_preserve(); _o(ctx, 2); ctx.restore()
    ctx.restore()


def peacock(ctx, x, ground, s=1.0, lt=0.0, cooked=0.0, feathers=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    if feathers > 0:                                         # abanico de plumas
        for k in range(13):
            a = math.pi + (k / 12) * math.pi
            L = 170 * feathers
            ex, ey = math.cos(a) * L - 20, -70 + math.sin(a) * L
            ctx.move_to(-20, -70); ctx.line_to(ex, ey); ctx.set_source_rgb(0.15, 0.50, 0.35); ctx.set_line_width(14)
            ctx.stroke()
            ctx.arc(ex, ey, 14 * feathers, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.35, 0.75); ctx.fill()
            ctx.arc(ex, ey, 6 * feathers, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    body = lerp_col((0.15, 0.35, 0.75), (0.75, 0.45, 0.20), cooked)
    _ell(ctx, 0, -60, 60, 42); ctx.set_source_rgb(*body); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(30, -80); ctx.curve_to(50, -120, 40, -150, 55, -165); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(30, -80); ctx.curve_to(50, -120, 40, -150, 55, -165); ctx.set_source_rgb(*body); ctx.set_line_width(10); ctx.stroke()
    _ell(ctx, 60, -168, 15, 13); ctx.set_source_rgb(*body); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        ctx.move_to(58, -180); ctx.line_to(50 + k * 8, -200); _o(ctx, 2)
    ctx.arc(64, -170, 3, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def swan(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    _ell(ctx, 0, -40, 70, 34); ctx.set_source_rgb(0.98, 0.98, 0.98); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(50, -50); ctx.curve_to(90, -80, 40, -130, 70, -150); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(50, -50); ctx.curve_to(90, -80, 40, -130, 70, -150); ctx.set_source_rgb(0.98, 0.98, 0.98); ctx.set_line_width(10)
    ctx.stroke()
    ctx.move_to(74, -152); ctx.line_to(96, -146); ctx.line_to(74, -140); ctx.close_path(); ctx.set_source_rgb(1, 0.55, 0.1); ctx.fill()
    ctx.restore()


# =============================================================================
# Objetos
# =============================================================================
def straw_bed(ctx, x, ground, w=420, h=60):
    rounded(ctx, x - w / 2, ground - h, w, h, 20); ctx.set_source_rgb(*STRAW); ctx.fill_preserve(); _o(ctx, 4)
    rnd = random.Random(3)
    for _ in range(26):
        sx = x + rnd.uniform(-w / 2 + 10, w / 2 - 10)
        sy = ground - rnd.uniform(5, h - 5)
        a = rnd.uniform(-0.6, 0.6)
        ctx.move_to(sx, sy); ctx.line_to(sx + 22 * math.cos(a), sy + 22 * math.sin(a))
        ctx.set_source_rgb(0.72, 0.56, 0.22); ctx.set_line_width(2.5); ctx.stroke()


def sleeper(ctx, x, ground, s=1.0, lt=0.0, col=(0.55, 0.45, 0.35)):
    """Bulto durmiendo con cabeza asomando."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -60, -40, 120, 40, 20); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(-70, -26, 24, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-80, -28); ctx.line_to(-72, -28); ctx.move_to(-66, -28); ctx.line_to(-58, -28); _o(ctx, 2.5)
    text_center(ctx, "z", -40 + 6 * math.sin(lt * 2 + x), -70 - (lt * 25 + x) % 30, 26, INK, "Inter Display", outline=0)
    ctx.restore()


def bread(ctx, x, y, s=1.0, bite=0.0, grit=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 60, 34); ctx.set_source_rgb(0.40, 0.26, 0.14); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        ctx.move_to(-30 + k * 25, -20); ctx.line_to(-18 + k * 25, -8); ctx.set_source_rgb(0.28, 0.18, 0.1); ctx.set_line_width(3)
        ctx.stroke()
    if bite > 0:
        ctx.arc(55, -5, 26 * bite, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.62, 0.45); ctx.fill_preserve(); _o(ctx, 2)
        if grit:
            rnd = random.Random(2)
            for _ in range(10):
                ctx.arc(50 + rnd.uniform(-14, 14), -5 + rnd.uniform(-14, 14), 2.5, 0, 2 * math.pi)
                ctx.set_source_rgb(0.4, 0.4, 0.42); ctx.fill()
    ctx.restore()


def tankard(ctx, x, y, s=1.0, ang=0.0, foam=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-30, -40, 60, 80); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    for yy in (-25, 25):
        ctx.rectangle(-32, yy - 4, 64, 8); ctx.set_source_rgb(0.4, 0.4, 0.42); ctx.fill()
    ctx.arc(34, 0, 18, -math.pi / 2, math.pi / 2); _o(ctx, 7)
    if foam:
        for k in range(4):
            ctx.arc(-22 + k * 15, -42, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.96, 0.88); ctx.fill()
    ctx.restore()


def tooth(ctx, x, y, s=1.0, wear=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    top = -60 + 40 * wear
    ctx.move_to(-40, top + 10); ctx.curve_to(-40, top - 10, 40, top - 10, 40, top + 10)
    ctx.line_to(35, 30); ctx.curve_to(30, 70, 15, 70, 10, 40); ctx.line_to(-10, 40); ctx.curve_to(-15, 70, -30, 70, -35, 30)
    ctx.close_path(); ctx.set_source_rgb(0.98, 0.96, 0.90); ctx.fill_preserve(); _o(ctx, 4)
    if wear > 0:
        ctx.move_to(-40, top + 10); ctx.line_to(40, top + 10); ctx.set_source_rgb(0.75, 0.70, 0.60); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def millstone(ctx, x, y, r, lt, spin=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(lt * spin)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(0.62, 0.60, 0.58); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, 0, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.fill()
    for k in range(8):
        a = k * math.pi / 4
        ctx.move_to(math.cos(a) * r * 0.25, math.sin(a) * r * 0.25); ctx.line_to(math.cos(a + 0.3) * r * 0.95, math.sin(a + 0.3) * r * 0.95)
        _o(ctx, 2)
    ctx.restore()


def sickle(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-10, -6, 50, 12); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(80, -10, 45, math.pi * 0.95, math.pi * 2.1); ctx.set_source_rgb(0.75, 0.77, 0.80); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def wheat(ctx, x, ground, h=120, lt=0.0, cut=0.0, n=1):
    for k in range(n):
        sx = x + k * 22
        sway = math.sin(lt * 1.6 + sx * 0.02) * 6
        hh = h * (1 - cut)
        ctx.move_to(sx, ground); ctx.line_to(sx + sway, ground - hh)
        ctx.set_source_rgb(0.75, 0.60, 0.20); ctx.set_line_width(3); ctx.stroke()
        if cut < 0.5:
            _ell(ctx, sx + sway, ground - hh - 14, 6, 16); ctx.set_source_rgb(0.92, 0.75, 0.30); ctx.fill()


def contract(ctx, x, y, s=1.0, u=1.0, lt=0.0):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.04)
    ctx.rectangle(-180, -240, 360, 480); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "CONTRATO", 0, -180, 40, (0.4, 0.2, 0.1), "Inter Display", outline=0)
    for k in range(7):
        ctx.move_to(-140, -120 + k * 40); ctx.line_to(140 - (k % 3) * 30, -120 + k * 40)
        ctx.set_source_rgba(0.3, 0.2, 0.1, 0.4); ctx.set_line_width(5); ctx.stroke()
    text_center(ctx, "Fin: NUNCA", 0, 190, 34, RED, "Inter Display", outline=0)
    ctx.arc(120, 140, 30, 0, 2 * math.pi); ctx.set_source_rgb(0.7, 0.1, 0.1); ctx.fill()
    ctx.restore()


def tub(ctx, x, ground, s=1.0, lt=0.0, steam=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-130, -110); ctx.line_to(130, -110); ctx.line_to(110, 0); ctx.line_to(-110, 0); ctx.close_path()
    ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for yy in (-80, -30):
        ctx.move_to(-125, yy); ctx.line_to(125, yy); ctx.set_source_rgb(0.4, 0.4, 0.42); ctx.set_line_width(7); ctx.stroke()
    _ell(ctx, 0, -110, 130, 18); ctx.set_source_rgb(0.55, 0.80, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    for k in range(4):
        u = (lt * 0.5 + k / 4) % 1
        sx = x + (k - 1.5) * 50 * s + math.sin(lt * 2 + k) * 10
        ctx.move_to(sx, ground - 130 * s - 150 * u * s)
        ctx.curve_to(sx - 20, ground - 150 * s - 150 * u * s, sx + 20, ground - 170 * s - 150 * u * s,
                     sx, ground - 190 * s - 150 * u * s)
        ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - u) * steam); ctx.set_line_width(8); ctx.stroke()


def rusty_nail(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -70); ctx.set_source_rgb(0.55, 0.30, 0.15); ctx.set_line_width(8); ctx.stroke()
    _ell(ctx, 0, -70, 16, 5); ctx.set_source_rgb(0.5, 0.28, 0.14); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def leech(ctx, x, y, s=1.0, lt=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang) + 0.1 * math.sin(lt * 4)); ctx.scale(s, s)
    k = 1 + 0.15 * math.sin(lt * 5)
    _ell(ctx, 0, 0, 34 * k, 12 / k); ctx.set_source_rgb(0.18, 0.22, 0.12); ctx.fill_preserve(); _o(ctx, 2)
    for i in range(4):
        ctx.move_to(-20 + i * 12, -10); ctx.line_to(-20 + i * 12, 10); ctx.set_source_rgba(0.4, 0.5, 0.2, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def humors(ctx, x, y, s, u, lt):
    """Rueda de los cuatro humores."""
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    names = (("SANGRE", (0.85, 0.15, 0.2)), ("FLEMA", (0.75, 0.85, 0.95)), ("BILIS AMARILLA", (0.95, 0.82, 0.2)),
             ("BILIS NEGRA", (0.2, 0.2, 0.22)))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k); ctx.rotate(lt * 0.2)
    for i, (n, c) in enumerate(names):
        a0 = i * math.pi / 2
        ctx.move_to(0, 0); ctx.arc(0, 0, 200, a0, a0 + math.pi / 2); ctx.close_path()
        ctx.set_source_rgb(*c); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    for i, (n, c) in enumerate(names):
        a = i * math.pi / 2 + math.pi / 4 + lt * 0.2
        text_center(ctx, n, x + math.cos(a) * 120 * s * k, y + math.sin(a) * 120 * s * k + 10, 26 * s * k,
                    (1, 1, 1), "Inter Display", outline=5)


def flask(ctx, x, y, s=1.0, lt=0.0, fill=(0.95, 0.80, 0.25), ang=0.0):
    """Mátula (frasco de orina)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.rectangle(-14, -90, 28, 50)
    ctx.set_source_rgba(0.85, 0.95, 1.0, 0.6); ctx.fill()
    ctx.save(); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.clip()
    ctx.rectangle(-60, -5 + 3 * math.sin(lt * 3), 120, 70); ctx.set_source_rgb(*fill); ctx.fill(); ctx.restore()
    ctx.arc(0, 0, 50, 0, 2 * math.pi); _o(ctx, 3); ctx.rectangle(-14, -90, 28, 42); _o(ctx, 3)
    ctx.move_to(-20, -20); ctx.line_to(-30, 10); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def urine_chart(ctx, x, y, s, u):
    if u <= 0:
        return
    cols = ((1.0, 0.97, 0.80), (0.98, 0.90, 0.55), (0.95, 0.80, 0.25), (0.90, 0.60, 0.15), (0.75, 0.35, 0.15),
            (0.55, 0.25, 0.20), (0.45, 0.55, 0.30), (0.25, 0.20, 0.25))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-260, -170, 520, 340); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "TABLA DE ORINAS", 0, -130, 34, (0.4, 0.2, 0.1), "Inter Display", outline=0)
    for i, c in enumerate(cols):
        if i / len(cols) > u:
            break
        cx, cy = -195 + (i % 4) * 130, -40 + (i // 4) * 130
        ctx.arc(cx, cy, 34, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(cx - 9, cy - 62, 18, 30); _o(ctx, 2)
    ctx.restore()


def razor(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -50, -8, 50, 16, 6); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(0, -10); ctx.line_to(70, -10); ctx.line_to(70, 6); ctx.line_to(0, 10); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.87, 0.9); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def pliers(ctx, x, y, s=1.0, ang=0.0, tooth_=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.move_to(-70, sgn * 14); ctx.line_to(0, sgn * 4); ctx.line_to(40, sgn * 10)
        ctx.set_source_rgb(0.4, 0.4, 0.42); ctx.set_line_width(9); ctx.stroke()
    if tooth_:
        tooth(ctx, 58, 0, 0.3)
    ctx.restore()


def hot_iron(ctx, x, y, s=1.0, heat=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = lerp_col((0.3, 0.3, 0.32), (1.0, 0.35, 0.1), heat)
    glow(ctx, 0, 0, 90, (1, 0.4, 0.1), 0.6 * heat)
    rounded(ctx, -70, -16, 140, 32, 8); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    if heat > 0.5:
        for k in range(3):
            u = (lt * 0.8 + k / 3) % 1
            ctx.move_to(x - 30 + k * 30, y - 20 - 60 * u); ctx.line_to(x - 25 + k * 30, y - 40 - 60 * u)
            ctx.set_source_rgba(0.8, 0.8, 0.8, 0.6 * (1 - u)); ctx.set_line_width(4); ctx.stroke()


def bell(ctx, x, y, s=1.0, swing=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing); ctx.scale(s, s)
    ctx.move_to(-60, 80); ctx.curve_to(-50, 20, -45, -60, 0, -70); ctx.curve_to(45, -60, 50, 20, 60, 80); ctx.close_path()
    ctx.set_source_rgb(0.80, 0.62, 0.25); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, 92, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.5, 0.38, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def candle(ctx, x, y, s=1.0, lt=0.0, lit=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-12, -70, 24, 70); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    if lit:
        flame(ctx, x, y - 70 * s, 28 * s, lt, 2)
        glow(ctx, x, y - 80 * s, 160 * s, (1, 0.85, 0.5), 0.35)


def gallows_stage(ctx, x, ground, w=520):
    """Tarima de juicio (sin horca)."""
    ctx.rectangle(x - w / 2, ground - 120, w, 120); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(6):
        ctx.move_to(x - w / 2 + k * w / 6, ground - 120); ctx.line_to(x - w / 2 + k * w / 6, ground); _o(ctx, 2)
    ctx.rectangle(x + w / 2 - 160, ground - 300, 140, 180); ctx.set_source_rgb(0.42, 0.26, 0.14); ctx.fill_preserve(); _o(ctx, 4)


def gavel_block(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -40, -14, 80, 28, 6); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def potage(ctx, x, ground, lt, s=1.0):
    from .props import cauldron
    cauldron(ctx, x, ground, lt, s)


def roast_dish(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 140, 30); ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def moon(ctx, x, y, r):
    glow(ctx, x, y, r * 3, (0.9, 0.9, 1.0), 0.25)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.95, 0.85); ctx.fill()
    ctx.arc(x + r * 0.35, y - r * 0.15, r * 0.9, 0, 2 * math.pi); ctx.set_source_rgba(0.08, 0.08, 0.2, 0.0); ctx.fill()


def life_bar(ctx, x, y, w, u, label="VIDA", col=None):
    """Barra de vida estilo videojuego."""
    col = col or lerp_col((0.9, 0.2, 0.2), (0.3, 0.85, 0.4), u)
    rounded(ctx, x, y, w, 46, 12); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
    rounded(ctx, x + 6, y + 6, max(8, (w - 12) * u), 34, 9); ctx.set_source_rgb(*col); ctx.fill()
    rounded(ctx, x, y, w, 46, 12); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x - 30, y + 23, 22, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "♥", x - 30, y + 33, 30, (1, 1, 1), "Inter", outline=0)
    text_center(ctx, f"{label} {int(u * 100)} %", x + w / 2, y + 34, 26, (1, 1, 1), "Inter Display", outline=4)


def clock_chip(ctx, x, y, hour, u):
    """Reloj de sol + hora (estilo HUD)."""
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -150, -46, 300, 92, 46); ctx.set_source_rgba(0.1, 0.08, 0.06, 0.85); ctx.fill()
    ctx.arc(-100, 0, 30, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.85, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    h = float(hour.split(":")[0]) if ":" in hour else 12
    a = (h / 12) * 2 * math.pi - math.pi / 2
    ctx.move_to(-100, 0); ctx.line_to(-100 + math.cos(a) * 24, math.sin(a) * 24); _o(ctx, 4)
    text_center(ctx, hour, 30, 18, 52, (1, 1, 1), "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Fondos
# =============================================================================
def choza(ctx, lt, dark=0.0, smoke_u=1.0, fire_x=1250):
    """Interior de choza de una sola habitación con fuego central."""
    _grad(ctx, lerp_col((0.70, 0.55, 0.38), (0.18, 0.12, 0.08), dark),
          lerp_col((0.60, 0.45, 0.30), (0.12, 0.08, 0.05), dark), 0, 880)
    rnd = random.Random(8)
    for _ in range(60):                                     # textura de barro y paja
        x, y = rnd.uniform(0, W), rnd.uniform(0, 860)
        ctx.move_to(x, y); ctx.line_to(x + rnd.uniform(-20, 20), y + rnd.uniform(-6, 6))
        ctx.set_source_rgba(0.35, 0.25, 0.15, 0.35); ctx.set_line_width(3); ctx.stroke()
    for x in (180, 1740):                                   # postes
        ctx.rectangle(x - 22, 0, 44, 880); ctx.set_source_rgb(*lerp_col(WOOD, (0.1, 0.06, 0.03), dark)); ctx.fill_preserve()
        _outline(ctx, 4)
    ctx.move_to(0, 120); ctx.line_to(W, 120); ctx.set_source_rgb(*lerp_col(WOOD, (0.1, 0.06, 0.03), dark)); ctx.set_line_width(30)
    ctx.stroke()
    ctx.rectangle(fire_x - 60, 0, 120, 60); ctx.set_source_rgb(*lerp_col((0.75, 0.85, 0.95), (0.05, 0.05, 0.15), max(dark, 0.4)))
    ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*lerp_col((0.45, 0.33, 0.22), (0.12, 0.08, 0.05), dark)); ctx.fill()
    rnd = random.Random(2)
    for _ in range(40):
        x = rnd.uniform(0, W); y = rnd.uniform(890, 1070)
        ctx.move_to(x, y); ctx.line_to(x + 20, y + rnd.uniform(-4, 4)); ctx.set_source_rgba(*STRAW, 0.6); ctx.set_line_width(2)
        ctx.stroke()
    # hogar central
    for k in range(7):
        a = k * 2 * math.pi / 7
        _ell(ctx, fire_x + math.cos(a) * 80, 900 + math.sin(a) * 18, 22, 14)
        ctx.set_source_rgb(0.5, 0.5, 0.52); ctx.fill_preserve(); _outline(ctx, 2)
    fire(ctx, fire_x, 900, 130, 150, lt, 0.9, 1)
    if smoke_u > 0:
        smoke(ctx, fire_x, 720, lt, smoke_u, 4)
        ctx.rectangle(0, 0, W, 260); ctx.set_source_rgba(0.35, 0.33, 0.30, 0.25 * smoke_u); ctx.fill()


def aldea(ctx, lt, castle=True, fields=1.0):
    _grad(ctx, (0.62, 0.82, 0.98), (0.90, 0.95, 1.0), 0, 700)
    ctx.arc(250, 160, 60, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.92, 0.5); ctx.fill()
    ctx.move_to(0, 700)
    for x in range(0, W + 1, 40):
        ctx.line_to(x, 600 - 80 * math.sin(x / 400) - 40 * math.sin(x / 170))
    ctx.line_to(W, 700); ctx.close_path(); ctx.set_source_rgb(0.45, 0.65, 0.35); ctx.fill()
    if castle:
        cx, cy = 1500, 470
        ctx.rectangle(cx - 160, cy - 120, 320, 140); ctx.set_source_rgb(0.62, 0.62, 0.66); ctx.fill_preserve(); _outline(ctx, 4)
        for tx in (cx - 180, cx + 140):
            ctx.rectangle(tx, cy - 220, 40, 240); ctx.set_source_rgb(0.58, 0.58, 0.62); ctx.fill_preserve(); _outline(ctx, 4)
            ctx.move_to(tx - 10, cy - 220); ctx.line_to(tx + 20, cy - 280); ctx.line_to(tx + 50, cy - 220); ctx.close_path()
            ctx.set_source_rgb(0.75, 0.2, 0.2); ctx.fill_preserve(); _outline(ctx, 3)
        for k in range(6):
            ctx.rectangle(cx - 160 + k * 60, cy - 140, 30, 20); ctx.set_source_rgb(0.62, 0.62, 0.66); ctx.fill_preserve()
            _outline(ctx, 3)
        ctx.move_to(cx + 20, cy - 280); ctx.line_to(cx + 20, cy - 330); _outline(ctx, 3)
        ctx.move_to(cx + 20, cy - 330); ctx.line_to(cx + 70 + 6 * math.sin(lt * 4), cy - 315); ctx.line_to(cx + 20, cy - 300)
        ctx.close_path(); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(0.55, 0.42, 0.25); ctx.fill()
    if fields > 0:
        for k in range(10):
            y = 720 + k * 36
            ctx.move_to(0, y); ctx.line_to(W, y + 10); ctx.set_source_rgba(0.38, 0.28, 0.15, 0.6); ctx.set_line_width(5); ctx.stroke()
    for k, (x, w) in enumerate(((120, 260), (520, 220))):    # chozas
        g = 700
        ctx.rectangle(x, g - 160, w, 160); ctx.set_source_rgb(*MUD); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.move_to(x - 30, g - 150); ctx.line_to(x + w / 2, g - 300); ctx.line_to(x + w + 30, g - 150); ctx.close_path()
        ctx.set_source_rgb(*STRAW); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.rectangle(x + w / 2 - 30, g - 100, 60, 100); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)
        smoke(ctx, x + w / 2, g - 320, lt, 0.4, k)


def molino(ctx, x, ground, lt, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-80, 0); ctx.line_to(-55, -260); ctx.line_to(55, -260); ctx.line_to(80, 0); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-70, -260); ctx.line_to(0, -330); ctx.line_to(70, -260); ctx.close_path(); ctx.set_source_rgb(*WOOD); ctx.fill_preserve()
    _o(ctx, 4)
    ctx.translate(0, -240)
    for k in range(4):
        ctx.save(); ctx.rotate(lt * 0.8 + k * math.pi / 2)
        ctx.rectangle(8, -16, 190, 32); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve(); _o(ctx, 3)
        ctx.restore()
    ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def ciudad(ctx, lt, river=False):
    _grad(ctx, (0.75, 0.85, 0.95), (0.92, 0.94, 0.96), 0, 760)
    rnd = random.Random(5)
    x = -40
    k = 0
    while x < W:
        w = rnd.randint(180, 260)
        h = rnd.randint(360, 520)
        col = ((0.95, 0.90, 0.80), (0.92, 0.85, 0.70), (0.90, 0.88, 0.85))[k % 3]
        ctx.rectangle(x, 860 - h, w, h); ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 4)
        for i in range(3):                                   # entramado de madera
            ctx.move_to(x, 860 - h + i * h / 3); ctx.line_to(x + w, 860 - h + i * h / 3)
        ctx.move_to(x + w / 2, 860 - h); ctx.line_to(x + w / 2, 860)
        ctx.move_to(x, 860 - h); ctx.line_to(x + w / 2, 860 - h * 2 / 3)
        ctx.set_source_rgb(*WOOD); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(x - 20, 860 - h); ctx.line_to(x + w / 2, 860 - h - 120); ctx.line_to(x + w + 20, 860 - h); ctx.close_path()
        ctx.set_source_rgb(0.60, 0.30, 0.22); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.rectangle(x + 30, 860 - h + 50, 50, 60); ctx.set_source_rgb(0.3, 0.45, 0.55); ctx.fill_preserve(); _outline(ctx, 3)
        x += w + 10
        k += 1
    if river:
        ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.35, 0.55, 0.65); ctx.fill()
        for k in range(12):
            yy = 900 + (k % 4) * 45
            xx = (k * 230 + lt * 40) % (W + 200) - 100
            ctx.move_to(xx, yy); ctx.line_to(xx + 80, yy); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(4); ctx.stroke()
    else:
        ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.50, 0.42, 0.32); ctx.fill()
        rnd = random.Random(9)
        for _ in range(18):                                  # basura y charcos
            xx, yy = rnd.uniform(0, W), rnd.uniform(900, 1060)
            _ell(ctx, xx, yy, rnd.uniform(14, 40), rnd.uniform(6, 12))
            ctx.set_source_rgb(*rnd.choice(((0.35, 0.30, 0.22), (0.45, 0.50, 0.30), (0.40, 0.38, 0.35)))); ctx.fill()


def bridge_latrine(ctx, lt, drop=0.0):
    """Puente con letrina colgante sobre el río."""
    ctx.rectangle(0, 520, W, 50); ctx.set_source_rgb(0.62, 0.60, 0.58); ctx.fill_preserve(); _outline(ctx, 4)
    for x in (300, 960, 1620):
        ctx.move_to(x - 120, 860); ctx.curve_to(x - 120, 600, x + 120, 600, x + 120, 860)
        ctx.line_to(x + 160, 860); ctx.line_to(x + 160, 570); ctx.line_to(x - 160, 570); ctx.line_to(x - 160, 860); ctx.close_path()
        ctx.set_source_rgb(0.62, 0.60, 0.58); ctx.fill_preserve(); _outline(ctx, 4)
    lx = 1150
    ctx.rectangle(lx, 380, 140, 160); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.move_to(lx - 10, 380); ctx.line_to(lx + 70, 330); ctx.line_to(lx + 150, 380); ctx.close_path()
    ctx.set_source_rgb(0.42, 0.26, 0.14); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.arc(lx + 70, 430, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()     # agujero en forma de luna
    if drop > 0:
        y = 570 + 300 * drop * drop
        _ell(ctx, lx + 70, y, 16, 12); ctx.set_source_rgb(0.42, 0.30, 0.15); ctx.fill()
        if drop > 0.95:
            for k in range(6):
                a = -math.pi * k / 5
                ctx.arc(lx + 70 + math.cos(a) * 40, 880 + math.sin(a) * 30, 6, 0, 2 * math.pi)
                ctx.set_source_rgba(0.6, 0.8, 0.9, 0.9); ctx.fill()


def banos(ctx, lt):
    _grad(ctx, (0.85, 0.78, 0.65), (0.75, 0.65, 0.52), 0, 880)
    for x in range(0, W, 160):
        ctx.rectangle(x, 0, 6, 880); ctx.set_source_rgba(0.4, 0.3, 0.2, 0.3); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.45, 0.35); ctx.fill()
    for k in range(8):
        glow(ctx, 200 + k * 240, 200, 120, (1, 1, 1), 0.12)


def barberia(ctx, lt):
    _grad(ctx, (0.88, 0.80, 0.68), (0.78, 0.68, 0.55), 0, 880)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.50, 0.36, 0.22); ctx.fill()
    ctx.rectangle(1650, 200, 50, 500); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 4)   # poste de barbero
    ctx.save(); ctx.rectangle(1650, 200, 50, 500); ctx.clip()
    for k in range(12):
        y = 160 + k * 60 + (lt * 40) % 60
        ctx.move_to(1640, y); ctx.line_to(1710, y - 40); ctx.set_source_rgb(*RED); ctx.set_line_width(18); ctx.stroke()
    ctx.restore()
    ctx.rectangle(1650, 200, 50, 500); _outline(ctx, 4)
    ctx.rectangle(200, 300, 600, 30); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)   # estante
    for k, f in enumerate((lambda c, x, y: razor(c, x, y, 1.2, 0), lambda c, x, y: pliers(c, x, y, 1.0, 0),
                           lambda c, x, y: flask(c, x, y - 30, 0.5, lt))):
        f(ctx, 300 + k * 200, 280)


def plaza(ctx, lt, crowd=True):
    _grad(ctx, (0.70, 0.80, 0.92), (0.90, 0.92, 0.95), 0, 760)
    ciudad_back = random.Random(4)
    for k in range(7):
        x = k * 290 - 40
        h = ciudad_back.randint(300, 420)
        ctx.rectangle(x, 760 - h, 270, h); ctx.set_source_rgb(0.90, 0.85, 0.75); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.move_to(x - 15, 760 - h); ctx.line_to(x + 135, 760 - h - 90); ctx.line_to(x + 285, 760 - h); ctx.close_path()
        ctx.set_source_rgb(0.60, 0.30, 0.22); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(0.62, 0.58, 0.52); ctx.fill()
    for k in range(0, W, 80):
        for j in range(4):
            ctx.rectangle(k + (j % 2) * 40, 770 + j * 70, 70, 60); ctx.set_source_rgba(0, 0, 0, 0.06); ctx.fill()


def salon_castillo(ctx, lt):
    _grad(ctx, (0.35, 0.30, 0.32), (0.22, 0.18, 0.20), 0, 880)
    for y in range(0, 880, 70):
        for x in range((y // 70 % 2) * 70, W, 140):
            ctx.rectangle(x, y, 136, 66); ctx.set_source_rgba(1, 1, 1, 0.04); ctx.fill()
    for x in (300, 960, 1620):
        ctx.rectangle(x - 60, 100, 120, 300); ctx.set_source_rgb(0.65, 0.12, 0.15); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.move_to(x - 60, 400); ctx.line_to(x, 360); ctx.line_to(x + 60, 400); ctx.set_source_rgb(0.65, 0.12, 0.15); ctx.fill()
        ctx.arc(x, 220, 34, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    from .props import torch
    for x in (630, 1290):
        torch(ctx, x, 330, lt, 1.0, int(x))
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.30, 0.22, 0.15); ctx.fill()


def table_long(ctx, x0, x1, y):
    ctx.rectangle(x0, y, x1 - x0, 30); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(x0, y + 30, x1 - x0, 20); ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill_preserve(); _o(ctx, 3)
    for lx in (x0 + 40, x1 - 60):
        ctx.rectangle(lx, y + 50, 22, 880 - y - 50); ctx.set_source_rgb(0.42, 0.26, 0.14); ctx.fill_preserve(); _o(ctx, 3)


def noche(ctx, lt, gate=0.0):
    _grad(ctx, (0.04, 0.05, 0.14), (0.10, 0.10, 0.25), 0, 860)
    rnd = random.Random(12)
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 500)
        a = 0.4 + 0.6 * abs(math.sin(lt * rnd.uniform(1, 3) + x))
        ctx.arc(x, y, rnd.uniform(1.2, 2.8), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, a); ctx.fill()
    moon(ctx, 1650, 160, 60)
    ctx.rectangle(0, 520, W, 340); ctx.set_source_rgb(0.20, 0.20, 0.28); ctx.fill_preserve(); _outline(ctx, 4)
    for k in range(0, W, 80):
        ctx.rectangle(k, 490, 50, 30); ctx.set_source_rgb(0.20, 0.20, 0.28); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.move_to(800, 860); ctx.line_to(800, 640); ctx.curve_to(800, 560, 1120, 560, 1120, 640); ctx.line_to(1120, 860); ctx.close_path()
    ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.fill_preserve(); _outline(ctx, 4)
    if gate > 0:                                             # rastrillo bajando
        ctx.save(); ctx.move_to(800, 860); ctx.line_to(800, 640); ctx.curve_to(800, 560, 1120, 560, 1120, 640)
        ctx.line_to(1120, 860); ctx.close_path(); ctx.clip()
        gy = 560 + 300 * gate
        for x in range(810, 1120, 40):
            ctx.move_to(x, 560); ctx.line_to(x, gy); ctx.set_source_rgb(0.4, 0.4, 0.45); ctx.set_line_width(8); ctx.stroke()
        for y in range(580, int(gy), 50):
            ctx.move_to(800, y); ctx.line_to(1120, y); ctx.stroke()
        ctx.restore()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.12, 0.12, 0.16); ctx.fill()
