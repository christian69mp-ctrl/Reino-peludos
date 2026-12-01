"""Objetos y decorados del vídeo 7 (¿Sobrevivirías un día como pirata?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, smoke

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
WOOD = (0.55, 0.36, 0.20)
WOOD_D = (0.36, 0.22, 0.12)
SAILC = (0.95, 0.92, 0.82)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: campana de a bordo + hora
# =============================================================================
def bell_chip(ctx, x, y, hour, night=False):
    rounded(ctx, x - 170, y - 46, 340, 92, 46); ctx.set_source_rgba(0.06, 0.10, 0.16, 0.88); ctx.fill()
    ctx.move_to(x - 140, y + 18); ctx.curve_to(x - 140, y - 20, x - 96, y - 20, x - 96, y + 18); ctx.close_path()
    ctx.set_source_rgb(*((0.6, 0.65, 0.9) if night else GOLD)); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(x - 118, y + 24, 6, 0, 2 * math.pi); ctx.fill()
    text_center(ctx, hour, x + 30, y + 16, 46, (1, 1, 1), "Inter Display", outline=0)


# =============================================================================
# Personajes y objetos
# =============================================================================
def pirate(ctx, x, ground, lt=0.0, s=1.5, facing=1, expr="feliz", name=None, kind="harapos", hat=True, patch=False,
           bandana=None, beard=None, peg=False, braids=False):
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
    if beard:
        ctx.move_to(hx - r * 0.85, hy + r * 0.3)
        ctx.curve_to(hx - r * 0.8, hy + r * 1.8, hx + r * 0.8, hy + r * 1.8, hx + r * 0.85, hy + r * 0.3)
        ctx.curve_to(hx + r * 0.3, hy + r * 0.85, hx - r * 0.3, hy + r * 0.85, hx - r * 0.85, hy + r * 0.3)
        ctx.set_source_rgb(*beard); ctx.fill_preserve(); _o(ctx, 2.5)
        if braids:
            for sgn in (-1, 1):
                ctx.move_to(hx + sgn * r * 0.35, hy + r * 1.4); ctx.line_to(hx + sgn * r * 0.4, hy + r * 2.2)
                ctx.set_source_rgb(*beard); ctx.set_line_width(r * 0.2); ctx.stroke()
                ctx.arc(hx + sgn * r * 0.4, hy + r * 2.2, r * 0.12, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    if patch:
        ex = hx + (r * 0.32 if facing >= 0 else -r * 0.32)
        _ell(ctx, ex, hy - r * 0.15, r * 0.28, r * 0.24); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(hx - r * 0.95, hy - r * 0.55); ctx.line_to(hx + r * 0.95, hy + r * 0.05); _o(ctx, 3)
    if bandana:
        ctx.arc(hx, hy, r * 1.02, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); ctx.set_source_rgb(*bandana); ctx.fill_preserve()
        _o(ctx, 2.5)
        ctx.move_to(hx - facing * r * 0.9, hy - r * 0.3); ctx.line_to(hx - facing * r * 1.5, hy + r * 0.1)
        ctx.set_source_rgb(*bandana); ctx.set_line_width(r * 0.25); ctx.stroke()
    elif hat:
        tricorn(ctx, hx, hy - r * 0.75, r / 50)
    if peg:
        ax, ay = jj["ankle_r"]
        kx, ky = jj["knee_r"]
        ctx.move_to(kx, ky); ctx.line_to(ax, ay + 12); ctx.set_source_rgb(*WOOD); ctx.set_line_width(14 * s / 1.5); ctx.stroke()
    return p


def tricorn(ctx, x, y, s=1.0, col=(0.12, 0.12, 0.14)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-80, 10); ctx.curve_to(-60, -50, 60, -50, 80, 10); ctx.curve_to(40, -5, -40, -5, -80, 10); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.move_to(-78, 8); ctx.curve_to(-40, -6, 40, -6, 78, 8); ctx.set_source_rgb(*GOLD); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def jolly_roger(ctx, x, y, w=240, h=160, lt=0.0, kind="clasica", u=1.0):
    """Bandera ondeando desde (x, y) (esquina superior izquierda en el mástil)."""
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, 0)
    seg = 12
    pts_top = [(w * i / seg * u, 8 * math.sin(lt * 5 + i * 0.7) * i / seg) for i in range(seg + 1)]
    pts_bot = [(w * i / seg * u, h + 8 * math.sin(lt * 5 + i * 0.7) * i / seg) for i in range(seg, -1, -1)]
    for p in pts_top + pts_bot:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgb(0.08, 0.08, 0.09); ctx.fill_preserve(); _o(ctx, 3)
    cx, cy = w * 0.5 * u, h * 0.45
    W_ = (1, 1, 1)
    if kind == "clasica":
        ctx.arc(cx, cy - 10, 28, 0, 2 * math.pi); ctx.set_source_rgb(*W_); ctx.fill()
        for sgn in (-1, 1):
            ctx.arc(cx + sgn * 11, cy - 14, 7, 0, 2 * math.pi); ctx.set_source_rgb(0.08, 0.08, 0.09); ctx.fill()
        for a in (0.6, -0.6):
            ctx.save(); ctx.translate(cx, cy + 40); ctx.rotate(a)
            ctx.rectangle(-60, -6, 120, 12); ctx.set_source_rgb(*W_); ctx.fill(); ctx.restore()
    elif kind == "reloj":
        ctx.move_to(cx - 30, cy - 40); ctx.line_to(cx + 30, cy - 40); ctx.line_to(cx - 30, cy + 40); ctx.line_to(cx + 30, cy + 40)
        ctx.close_path(); ctx.set_source_rgb(*W_); ctx.fill()
    elif kind == "corazon":
        ctx.save(); ctx.translate(cx, cy)
        ctx.move_to(0, 30); ctx.curve_to(-50, -5, -30, -45, 0, -20); ctx.curve_to(30, -45, 50, -5, 0, 30)
        ctx.set_source_rgb(0.85, 0.1, 0.1); ctx.fill(); ctx.restore()
        for k in range(3):
            ctx.arc(cx + 10 - k * 6, cy + 40 + k * 14, 4, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.1, 0.1); ctx.fill()
    else:                                                  # espada
        ctx.move_to(cx - 50, cy + 40); ctx.line_to(cx + 50, cy - 40); ctx.set_source_rgb(*W_); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(cx - 40, cy + 20); ctx.line_to(cx - 20, cy + 50); ctx.stroke()
    ctx.restore()


def barrel(ctx, x, ground, s=1.0, label=None):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-50, 0); ctx.curve_to(-70, -60, -70, -100, -50, -160); ctx.line_to(50, -160); ctx.curve_to(70, -100, 70, -60, 50, 0)
    ctx.close_path(); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    for yy in (-30, -130):
        ctx.move_to(-58, yy); ctx.line_to(58, yy); ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.set_line_width(8); ctx.stroke()
    if label:
        text_center(ctx, label, 0, -70, 30, (1, 1, 1), "Inter Display", outline=4)
    ctx.restore()


def hardtack(ctx, x, y, s=1.0, weevils=0.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -60, -40, 120, 80, 14); ctx.set_source_rgb(0.88, 0.75, 0.50); ctx.fill_preserve(); _o(ctx, 3)
    for i in range(3):
        for j in range(2):
            ctx.arc(-30 + i * 30, -14 + j * 28, 4, 0, 2 * math.pi); ctx.set_source_rgb(0.6, 0.45, 0.25); ctx.fill()
    rnd = random.Random(3)
    for k in range(int(8 * weevils)):
        px = rnd.uniform(-45, 45) + 6 * math.sin(lt * 3 + k)
        py = rnd.uniform(-28, 28) + 4 * math.cos(lt * 4 + k)
        _ell(ctx, px, py, 8, 4); ctx.set_source_rgb(0.25, 0.15, 0.08); ctx.fill()
    ctx.restore()


def tankard_grog(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-30, -40, 60, 80); ctx.set_source_rgb(0.55, 0.57, 0.60); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(34, 0, 18, -math.pi / 2, math.pi / 2); _o(ctx, 7)
    _ell(ctx, 0, -40, 30, 7); ctx.set_source_rgb(0.65, 0.40, 0.15); ctx.fill()
    ctx.restore()


def lemon(ctx, x, y, s=1.0):
    _ell(ctx, x, y, 40 * s, 28 * s); ctx.set_source_rgb(0.98, 0.88, 0.2); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(x + 38 * s, y); ctx.line_to(x + 50 * s, y - 4 * s); _o(ctx, 3)


def cannon(ctx, x, ground, s=1.0, facing=1, fire_u=0.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    for wx in (-40, 40):
        ctx.arc(wx, -30, 30, 0, 2 * math.pi); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -70, -80, 140, 40, 10); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-60, -110); ctx.line_to(140, -95); ctx.line_to(140, -65); ctx.line_to(-60, -55); ctx.close_path()
    ctx.set_source_rgb(0.20, 0.20, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    if fire_u > 0:
        smoke(ctx, x + facing * 170 * s, ground - 80 * s, lt, fire_u, 2)
        glow(ctx, x + facing * 160 * s, ground - 80 * s, 80 * s, (1, 0.7, 0.2), 0.8 * (1 - fire_u))


def parrot(ctx, x, y, s=1.0, lt=0.0, talk=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-10, 20); ctx.line_to(-30, 80); ctx.line_to(0, 70); ctx.close_path(); ctx.set_source_rgb(0.15, 0.45, 0.85); ctx.fill_preserve()
    _o(ctx, 2)
    _ell(ctx, 0, 0, 26, 38); ctx.set_source_rgb(0.90, 0.15, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 6, 8, 14, 24); ctx.set_source_rgb(0.98, 0.80, 0.15); ctx.fill()
    ctx.arc(6, -38, 20, 0, 2 * math.pi); ctx.set_source_rgb(0.90, 0.15, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(22, -40); ctx.curve_to(40, -36, 38, -20, 24, -24 + 6 * talk); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill_preserve()
    _o(ctx, 2)
    ctx.arc(12, -44, 5, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.arc(13, -44, 2.5, 0, 6.3); ctx.set_source_rgb(*INK)
    ctx.fill()
    ctx.restore()


def treasure_chest(ctx, x, ground, s=1.0, open_=0.0, lt=0.0, empty=False):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-110, -100, 220, 100); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    if open_ > 0 and not empty:
        for k in range(14):
            ctx.arc(-80 + (k % 7) * 27, -100 - (k // 7) * 18, 14, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 1.5)
        glow(ctx, 0, -110, 160, GOLD, 0.5 * open_)
    ctx.save(); ctx.translate(-110, -100); ctx.rotate(-1.9 * open_)
    ctx.move_to(0, 0); ctx.curve_to(0, -70, 220, -70, 220, 0); ctx.close_path(); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    for sx in (-80, 80):
        ctx.rectangle(sx - 8, -100, 16, 100); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.restore()


def treasure_map(ctx, x, y, s=1.0, u=1.0, lt=0.0):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.05)
    ctx.move_to(-220, -150); ctx.line_to(220, -160); ctx.line_to(210, 150); ctx.line_to(-215, 160); ctx.close_path()
    ctx.set_source_rgb(0.92, 0.82, 0.58); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-120, -60); ctx.curve_to(-160, 40, -40, 120, 60, 60); ctx.curve_to(150, 20, 140, -100, 20, -90); ctx.close_path()
    ctx.set_source_rgb(0.80, 0.72, 0.45); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-180, 120); ctx.curve_to(-100, 60, -40, 80, 20, 10)
    ctx.set_source_rgb(*RED); ctx.set_line_width(4); ctx.set_dash([12, 8]); ctx.stroke(); ctx.set_dash([])
    for a in (0.8, -0.8):
        ctx.save(); ctx.translate(30, 0); ctx.rotate(a); ctx.rectangle(-26, -6, 52, 12); ctx.set_source_rgb(*RED); ctx.fill(); ctx.restore()
    ctx.restore()


def plank(ctx, x, y, w=320, h=26):
    ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)


def noose(ctx, x, y, s=1.0, sway=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 160); ctx.set_source_rgb(0.75, 0.62, 0.40); ctx.set_line_width(8); ctx.stroke()
    _ell(ctx, 0, 200, 34, 44); ctx.set_source_rgb(0.75, 0.62, 0.40); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def gallows(ctx, x, ground, lt=0.0):
    ctx.rectangle(x - 10, ground - 520, 24, 520); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(x - 10, ground - 520, 260, 22); ctx.fill_preserve(); _o(ctx, 3)
    noose(ctx, x + 220, ground - 500, 1.0, 0.05 * math.sin(lt * 1.5))


def peg_leg(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-12, -120); ctx.line_to(12, -120); ctx.line_to(6, 0); ctx.line_to(-6, 0); ctx.close_path()
    ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -24, -150, 48, 36, 10); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def saw(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -50, -20, 50, 40, 12); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(0, -14); ctx.line_to(160, -6); ctx.line_to(160, 14); ctx.line_to(0, 14); ctx.close_path()
    ctx.set_source_rgb(0.78, 0.80, 0.84); ctx.fill_preserve(); _o(ctx, 2)
    for k in range(12):
        ctx.move_to(6 + k * 13, 14); ctx.line_to(12 + k * 13, 22); ctx.line_to(18 + k * 13, 14)
    _o(ctx, 1.5)
    ctx.restore()


def compensation_table(ctx, x, y, s=1.0, u=1.0):
    if u <= 0:
        return
    rows = (("BRAZO DERECHO", "600-800"), ("BRAZO IZQUIERDO", "500"), ("PIERNA", "400-500"), ("OJO / DEDO", "100"))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-300, -230, 600, 460); ctx.set_source_rgb(0.92, 0.84, 0.62); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, "SEGURO PIRATA", 0, -170, 50, (0.4, 0.15, 0.05), "Inter Display", outline=0)
    for i, (a, b) in enumerate(rows):
        if i / len(rows) > u:
            break
        y0 = -80 + i * 80
        text_center(ctx, a, -90, y0, 34, INK, "Inter Display", outline=0)
        text_center(ctx, b + " $", 180, y0, 34, (0.1, 0.45, 0.15), "Inter Display", outline=0)
        ctx.move_to(-260, y0 + 20); ctx.line_to(260, y0 + 20); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def ballot(ctx, x, y, s=1.0, n=0):
    """Urna con votos."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-80, -100, 160, 100); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-40, -108, 80, 10); ctx.set_source_rgb(*INK); ctx.fill()
    text_center(ctx, f"{n}", 0, -38, 48, GOLD, "Inter Display", outline=5)
    ctx.restore()


def hammock(ctx, x, y, w=300, lt=0.0, sleeper=False):
    sw = 12 * math.sin(lt * 1.2)
    ctx.move_to(x - w / 2, y); ctx.curve_to(x - w / 4, y + 90 + sw, x + w / 4, y + 90 + sw, x + w / 2, y)
    ctx.set_source_rgb(0.85, 0.80, 0.65); ctx.set_line_width(26); ctx.stroke()
    ctx.move_to(x - w / 2, y); ctx.curve_to(x - w / 4, y + 90 + sw, x + w / 4, y + 90 + sw, x + w / 2, y); _o(ctx, 2)
    for sgn in (-1, 1):
        ctx.move_to(x + sgn * w / 2, y); ctx.line_to(x + sgn * (w / 2 + 40), y - 60); _o(ctx, 3)
    if sleeper:
        ctx.arc(x - w / 4, y + 50 + sw * 0.8, 22, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)


def rat(ctx, x, y, s=1.0, lt=0.0, facing=1):
    from .v5 import rat as _rat
    _rat(ctx, x, y, s, lt, facing)


def tooth_drop(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-14, -20); ctx.line_to(14, -20); ctx.line_to(10, 10); ctx.line_to(4, 22); ctx.line_to(-4, 22); ctx.line_to(-10, 10)
    ctx.close_path(); ctx.set_source_rgb(0.98, 0.96, 0.9); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


# =============================================================================
# Barcos
# =============================================================================
def ship_side(ctx, x, y, s=1.0, lt=0.0, flag="clasica", flag_u=1.0, sail_col=SAILC, facing=1, merchant=False):
    """Barco de tres palos de perfil."""
    ctx.save(); ctx.translate(x, y + 8 * math.sin(lt * 1.4)); ctx.rotate(0.02 * math.sin(lt * 1.1)); ctx.scale(s * facing, s)
    for mx, mh in ((-180, 420), (20, 500), (200, 380)):
        ctx.move_to(mx, -60); ctx.line_to(mx, -60 - mh); ctx.set_source_rgb(*WOOD_D); ctx.set_line_width(12); ctx.stroke()
        for k in range(2):
            top = -60 - mh + 40 + k * mh * 0.45
            hh = mh * 0.38
            ctx.move_to(mx - 110 + k * 10, top); ctx.curve_to(mx - 90, top + hh / 2, mx + 90, top + hh / 2, mx + 110 - k * 10, top)
            ctx.line_to(mx + 100 - k * 10, top + hh); ctx.line_to(mx - 100 + k * 10, top + hh); ctx.close_path()
            ctx.set_source_rgb(*sail_col); ctx.fill_preserve(); _o(ctx, 2.5)
    if not merchant:
        ctx.save(); ctx.scale(facing, 1)
        jolly_roger(ctx, 20 * facing, -580, 150, 100, lt, flag, flag_u)
        ctx.restore()
    else:
        ctx.rectangle(20, -580, 110, 70); ctx.set_source_rgb(0.95, 0.95, 0.95); ctx.fill_preserve(); _o(ctx, 2)
        ctx.rectangle(20, -580, 110, 25); ctx.set_source_rgb(0.2, 0.35, 0.7); ctx.fill()
    ctx.move_to(-360, -80); ctx.line_to(380, -80); ctx.line_to(300, 50); ctx.line_to(-300, 50); ctx.close_path()
    ctx.set_source_rgb(*((0.35, 0.22, 0.12) if not merchant else (0.55, 0.40, 0.25))); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-330, -50, 640, 26); ctx.set_source_rgb(*((0.85, 0.70, 0.30) if not merchant else (0.9, 0.9, 0.85))); ctx.fill()
    for k in range(6):
        ctx.rectangle(-260 + k * 100, -18, 34, 26); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.fill()
    ctx.move_to(380, -80); ctx.line_to(520, -140); _o(ctx, 8)
    ctx.restore()


# =============================================================================
# Fondos
# =============================================================================
def caribe(ctx, lt, night=False, storm=0.0):
    if night:
        _grad(ctx, (0.04, 0.06, 0.15), (0.10, 0.12, 0.28), 0, 640)
        rnd = random.Random(4)
        for _ in range(70):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1, 2.6), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, 0.8); ctx.fill()
        ctx.arc(1650, 160, 55, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.95, 0.85); ctx.fill()
    else:
        _grad(ctx, lerp_col((0.45, 0.75, 0.98), (0.3, 0.32, 0.4), storm), lerp_col((0.85, 0.95, 1.0), (0.5, 0.5, 0.55), storm), 0, 640)
        ctx.arc(1700, 150, 70, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.92, 0.5, 1 - storm); ctx.fill()
    for k in range(6):
        yy = 620 + k * 80
        ctx.move_to(0, yy)
        for xx in range(0, W + 1, 40):
            ctx.line_to(xx, yy + 14 * math.sin(xx / 130 + lt * (1.4 + k * 0.2) + k))
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
        base = (0.10, 0.55, 0.70) if not night else (0.08, 0.15, 0.30)
        ctx.set_source_rgb(*lerp_col(base, (0.05, 0.25, 0.45) if not night else (0.04, 0.08, 0.18), k / 6)); ctx.fill()


def cubierta(ctx, lt, night=False, smoke_u=0.0):
    """Cubierta de un barco pirata (vista lateral desde dentro)."""
    caribe(ctx, lt, night)
    ctx.rectangle(0, 560, W, 70); ctx.set_source_rgb(*(WOOD_D if not night else (0.15, 0.1, 0.06))); ctx.fill_preserve(); _outline(ctx, 4)
    for x in range(40, W, 120):
        ctx.rectangle(x, 470, 18, 90); ctx.set_source_rgb(*(WOOD if not night else (0.2, 0.14, 0.08))); ctx.fill_preserve(); _outline(ctx, 2)
    ctx.rectangle(0, 460, W, 22); ctx.set_source_rgb(*(WOOD if not night else (0.2, 0.14, 0.08))); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(940, -20, 40, 900); ctx.set_source_rgb(*(WOOD_D if not night else (0.12, 0.08, 0.05))); ctx.fill_preserve(); _outline(ctx, 3)
    for k in range(6):                                       # jarcias
        ctx.move_to(960, 40); ctx.line_to(200 + k * 300, 480); ctx.set_source_rgba(0.2, 0.15, 0.1, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*((0.62, 0.45, 0.28) if not night else (0.18, 0.12, 0.08))); ctx.fill()
    for x in range(0, W, 110):
        ctx.move_to(x, 880); ctx.line_to(x, 1080); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    if smoke_u > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.35 * smoke_u); ctx.fill()


def bodega(ctx, lt, dark=0.3, lantern=True):
    _grad(ctx, lerp_col((0.45, 0.30, 0.18), (0.08, 0.05, 0.03), dark), lerp_col((0.35, 0.22, 0.12), (0.06, 0.04, 0.02), dark), 0, 880)
    for k in range(0, W, 140):
        ctx.move_to(k, 0); ctx.curve_to(k + 30, 300, k + 30, 600, k, 880)
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(14); ctx.stroke()
    for y in range(80, 880, 100):
        ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*lerp_col((0.40, 0.26, 0.14), (0.08, 0.05, 0.03), dark)); ctx.fill()
    if lantern:
        x, y = 960, 140 + 10 * math.sin(lt * 1.2)
        ctx.move_to(960, 0); ctx.line_to(x, y - 40); _o(ctx, 3)
        rounded(ctx, x - 30, y - 40, 60, 80, 10); ctx.set_source_rgb(1, 0.85, 0.4); ctx.fill_preserve(); _o(ctx, 3)
        glow(ctx, x, y, 500, (1, 0.8, 0.4), 0.35)


def puerto(ctx, lt, night=False):
    caribe(ctx, lt, night)
    for k in range(6):                                      # casas de Nassau
        x = 100 + k * 300
        h = 220 + (k % 3) * 60
        ctx.rectangle(x, 640 - h, 240, h); ctx.set_source_rgb(*((0.95, 0.85, 0.65), (0.85, 0.55, 0.45), (0.70, 0.85, 0.75))[k % 3])
        ctx.fill_preserve(); _outline(ctx, 3)
        ctx.move_to(x - 20, 640 - h); ctx.line_to(x + 120, 640 - h - 80); ctx.line_to(x + 260, 640 - h); ctx.close_path()
        ctx.set_source_rgb(0.55, 0.30, 0.22); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.rectangle(x + 90, 640 - 110, 60, 110); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _outline(ctx, 2)
    for k in range(3):                                      # palmeras
        px = 260 + k * 700
        ctx.move_to(px, 680); ctx.curve_to(px + 20, 560, px - 10, 480, px + 30, 400); ctx.set_source_rgb(0.5, 0.35, 0.2); ctx.set_line_width(16)
        ctx.stroke()
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.6
            ctx.move_to(px + 30, 400); ctx.curve_to(px + 30 + math.cos(ang) * 80, 400 + math.sin(ang) * 40 - 20,
                                                    px + 30 + math.cos(ang) * 140, 420, px + 30 + math.cos(ang) * 160, 450)
            ctx.set_source_rgb(0.2, 0.6, 0.3); ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(0, 680, W, 200); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)        # muelle
    for x in range(0, W, 80):
        ctx.move_to(x, 680); ctx.line_to(x, 880); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.10, 0.45, 0.60); ctx.fill()


def isla(ctx, lt, x_mark=True):
    caribe(ctx, lt)
    _ell(ctx, 960, 900, 900, 220); ctx.set_source_rgb(0.95, 0.85, 0.60); ctx.fill_preserve(); _outline(ctx, 4)
    for k in range(2):
        px = 500 + k * 900
        ctx.move_to(px, 820); ctx.curve_to(px + 20, 700, px - 10, 620, px + 30, 540); ctx.set_source_rgb(0.5, 0.35, 0.2); ctx.set_line_width(18)
        ctx.stroke()
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.6
            ctx.move_to(px + 30, 540); ctx.curve_to(px + 30 + math.cos(ang) * 80, 520, px + 30 + math.cos(ang) * 140, 560,
                                                    px + 30 + math.cos(ang) * 170, 590)
            ctx.set_source_rgb(0.2, 0.6, 0.3); ctx.set_line_width(16); ctx.stroke()
    if x_mark:
        for a in (0.7, -0.7):
            ctx.save(); ctx.translate(1200, 880); ctx.rotate(a); ctx.rectangle(-50, -10, 100, 20); ctx.set_source_rgb(*RED); ctx.fill(); ctx.restore()


def biblioteca(ctx, lt):
    """Despacho victoriano (para «La isla del tesoro»)."""
    _grad(ctx, (0.35, 0.20, 0.15), (0.25, 0.14, 0.10), 0, 880)
    for sx in (100, 1420):
        ctx.rectangle(sx, 120, 400, 760); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _outline(ctx, 4)
        for r in range(5):
            for b in range(9):
                ctx.rectangle(sx + 20 + b * 41, 150 + r * 145, 34, 110)
                ctx.set_source_rgb(*((0.6, 0.15, 0.15), (0.15, 0.35, 0.55), (0.25, 0.45, 0.25), (0.75, 0.6, 0.25))[(b + r) % 4]); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.35, 0.15, 0.12); ctx.fill()
