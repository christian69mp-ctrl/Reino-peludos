"""Objetos y decorados del vídeo 8 (¿Sobrevivirías un día en la Prehistoria?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, smoke  # noqa: F401

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
FUR = (0.58, 0.40, 0.24)
FUR_D = (0.40, 0.26, 0.15)
FUR_L = (0.78, 0.62, 0.42)
OCHRE = (0.78, 0.35, 0.16)
ROCK = (0.55, 0.50, 0.45)
ROCK_D = (0.36, 0.32, 0.29)
BONE = (0.95, 0.92, 0.82)
SNOW = (0.96, 0.97, 1.0)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: sin relojes. La hora es la posición del sol.
# =============================================================================
def sun_chip(ctx, x, y, label, night=False):
    rounded(ctx, x - 190, y - 46, 380, 92, 46); ctx.set_source_rgba(0.12, 0.08, 0.05, 0.88); ctx.fill()
    ctx.move_to(x - 160, y + 22); ctx.line_to(x - 80, y + 22); ctx.set_source_rgb(0.6, 0.5, 0.4); ctx.set_line_width(3); ctx.stroke()
    pos = {"AMANECER": 0.05, "MAÑANA": 0.3, "MEDIODÍA": 0.5, "TARDE": 0.7, "ANOCHECER": 0.95, "NOCHE": 0.5}.get(label, 0.5)
    a = math.pi * (1 - pos)
    sx, sy = x - 120 + 38 * math.cos(a), y + 22 - 38 * math.sin(a)
    if night:
        ctx.arc(x - 120, y - 2, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.88, 1.0); ctx.fill()
        ctx.arc(x - 112, y - 8, 14, 0, 2 * math.pi); ctx.set_source_rgba(0.12, 0.08, 0.05, 1); ctx.fill()
    else:
        ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    text_center(ctx, label, x + 40, y + 16, 40, (1, 1, 1), "Inter Display", outline=0)


# =============================================================================
# Personajes
# =============================================================================
def _fur_tunic(ctx, jj, s, col=FUR, hood=False):
    sx, sy = jj["neck"]
    hx, hy = jj["hip"]
    k = s / 1.9
    sy += 26 * k
    ctx.move_to(sx - 44 * k, sy); ctx.line_to(sx + 44 * k, sy)
    ctx.line_to(hx + 60 * k, hy + 70 * k)
    for i in range(6):                                       # borde de pelo en zigzag
        ctx.line_to(hx + 60 * k - (i + 0.5) * 20 * k, hy + (86 if i % 2 == 0 else 64) * k)
    ctx.line_to(hx - 60 * k, hy + 70 * k); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    rnd = random.Random(3)
    for _ in range(9):
        px = hx + rnd.uniform(-38, 38) * k
        py = sy + rnd.uniform(25, (hy - sy) / max(k, 0.01) + 40) * k
        ctx.move_to(px, py); ctx.line_to(px + 8 * k, py + 12 * k)
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()


def caveman(ctx, x, ground, lt=0.0, s=1.5, facing=1, expr="feliz", name=None, fur=FUR, hair=(0.25, 0.16, 0.10),
            beard=None, female=False, neander=False, necklace=False):
    """Humano de la Edad de Hielo: túnica de piel, pelo largo y (opcional) barba o collar."""
    from .extras import draw_extra
    from .poses import pose as _pose
    from .rig import Pose, world_joints
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr)
    if name:
        p = _pose(name, p, expr=expr)
    draw_extra(ctx, p, "basico")
    jj = world_joints(p)
    _fur_tunic(ctx, jj, s, fur)
    for sd in ("l", "r"):                                    # brazos por encima de la piel
        ctx.move_to(*jj[f"shoulder_{sd}"]); ctx.line_to(*jj[f"elbow_{sd}"]); ctx.line_to(*jj[f"hand_{sd}"])
        ctx.set_source_rgb(*INK); ctx.set_line_width(9 * s); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
        ctx.arc(*jj[f"hand_{sd}"], 8 * s, 0, 2 * math.pi); ctx.fill()
    hx, hy = jj["head"]
    r = 40 * s * 1.02
    # pelo largo (detrás no se puede: lo dibujamos como melena alrededor)
    lo = r * (1.25 if female else 0.55)
    ctx.move_to(hx - r * 1.12, hy + lo)
    ctx.curve_to(hx - r * 1.55, hy - r * 1.75, hx + r * 1.55, hy - r * 1.75, hx + r * 1.12, hy + lo)
    ctx.line_to(hx + r * 0.92, hy + lo * 0.3); ctx.line_to(hx + r * 0.95, hy - r * 0.35)
    ctx.curve_to(hx + r * 0.5, hy - r * 0.6, hx - r * 0.5, hy - r * 0.6, hx - r * 0.95, hy - r * 0.35)
    ctx.line_to(hx - r * 0.92, hy + lo * 0.3)
    ctx.close_path(); ctx.set_source_rgb(*hair); ctx.fill_preserve(); _o(ctx, 2.5)
    if neander:                                              # arco superciliar marcado
        ctx.move_to(hx - r * 0.75, hy - r * 0.42); ctx.curve_to(hx - r * 0.3, hy - r * 0.62, hx + r * 0.3, hy - r * 0.62, hx + r * 0.75, hy - r * 0.42)
        ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.16); ctx.stroke()
        _ell(ctx, hx + facing * r * 0.05, hy + r * 0.08, r * 0.2, r * 0.16); ctx.set_source_rgb(0.95, 0.85, 0.80); ctx.fill_preserve(); _o(ctx, 2)
    if beard:
        ctx.move_to(hx - r * 0.85, hy + r * 0.3)
        ctx.curve_to(hx - r * 0.8, hy + r * 1.6, hx + r * 0.8, hy + r * 1.6, hx + r * 0.85, hy + r * 0.3)
        ctx.curve_to(hx + r * 0.3, hy + r * 0.8, hx - r * 0.3, hy + r * 0.8, hx - r * 0.85, hy + r * 0.3)
        ctx.set_source_rgb(*beard); ctx.fill_preserve(); _o(ctx, 2.5)
    if necklace:
        nx, ny = jj["neck"]
        for i in range(7):
            a = math.pi * (0.15 + 0.7 * i / 6)
            px, py = nx + math.cos(a) * r * 0.75, ny - r * 0.55 + math.sin(a) * r * 0.45
            _ell(ctx, px, py, r * 0.1, r * 0.13); ctx.set_source_rgb(*(BONE if i % 2 else (0.95, 0.75, 0.70))); ctx.fill_preserve(); _o(ctx, 1.5)
    return p


def fur_cape(ctx, jp):
    """Capa de piel sobre los hombros de Jager (se sigue viendo su camiseta)."""
    from .rig import world_joints
    jj = world_joints(jp)
    sx, sy = jj["neck"]
    k = jp.scale / 1.9
    sy += 46 * k
    ctx.move_to(sx - 80 * k, sy - 6 * k); ctx.curve_to(sx - 40 * k, sy - 34 * k, sx + 40 * k, sy - 34 * k, sx + 80 * k, sy - 6 * k)
    for i in range(9):
        ctx.line_to(sx + 80 * k - (i + 0.5) * 17.8 * k, sy + (26 if i % 2 == 0 else 12) * k)
    ctx.close_path(); ctx.set_source_rgb(*FUR_L); ctx.fill_preserve(); _o(ctx, 3)


# =============================================================================
# Animales
# =============================================================================
def mammoth(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0, angry=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    sw = math.sin(lt * 4) * walk
    for k, lx in enumerate((-150, -70, 90, 160)):           # patas
        dx = sw * 18 * (1 if k % 2 else -1)
        ctx.rectangle(lx - 32 + dx, -170, 64, 170); ctx.set_source_rgb(*FUR_D); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 0, -250, 240, 150); ctx.set_source_rgb(*FUR); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(-200, -350); ctx.curve_to(-120, -440, 80, -430, 150, -360); ctx.set_source_rgb(*FUR); ctx.set_line_width(40); ctx.stroke()
    for i in range(14):                                     # pelo largo
        px = -210 + i * 32
        ctx.move_to(px, -170 + 15 * math.sin(i)); ctx.line_to(px + 6, -120 + 10 * math.sin(i * 2))
        ctx.set_source_rgb(*FUR_D); ctx.set_line_width(6); ctx.stroke()
    _ell(ctx, 230, -300, 110, 120); ctx.set_source_rgb(*FUR); ctx.fill_preserve(); _o(ctx, 5)   # cabeza
    tr = 0.3 * math.sin(lt * 2.2)
    ctx.move_to(300, -260); ctx.curve_to(360 + 40 * tr, -150, 330, -60, 380 + 60 * tr, -20)
    ctx.set_source_rgb(*FUR); ctx.set_line_width(46); ctx.stroke()
    ctx.move_to(300, -260); ctx.curve_to(360 + 40 * tr, -150, 330, -60, 380 + 60 * tr, -20); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(280, -220); ctx.curve_to(400, -150, 470, -260, 420, -340)          # colmillo
    ctx.set_source_rgb(*BONE); ctx.set_line_width(22); ctx.stroke()
    _ell(ctx, 260, -330, 14, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    _ell(ctx, 263 + 4 * angry, -328, 7, 8); ctx.set_source_rgb(*INK); ctx.fill()
    if angry > 0:
        ctx.move_to(235, -360); ctx.line_to(285, -345); _o(ctx, 6)
    _ell(ctx, 160, -320, 40, 70); ctx.set_source_rgb(*FUR_D); ctx.fill_preserve(); _o(ctx, 3)   # oreja
    ctx.restore()


def _quadruped(ctx, x, ground, s, facing, body, col, col_d, lt, walk, head_fn=None, legs=110, neck=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    bw, bh = body
    sw = math.sin(lt * 7) * walk
    for k, lx in enumerate((-bw * 0.7, -bw * 0.45, bw * 0.45, bw * 0.7)):
        a = sw * 0.4 * (1 if k % 2 else -1)
        ctx.save(); ctx.translate(lx, -legs); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.line_to(0, legs); ctx.set_source_rgb(*col_d); ctx.set_line_width(16); ctx.stroke()
        ctx.restore()
    _ell(ctx, 0, -legs - bh * 0.4, bw, bh); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    if head_fn:
        head_fn(ctx, bw, legs + bh * 0.4)
    ctx.restore()


def bison(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0):
    def head(c, bw, hy):
        _ell(c, bw * 0.55, -hy - 50, bw * 0.55, 95); c.set_source_rgb(*FUR_D); c.fill_preserve(); _o(c, 4)   # joroba
        _ell(c, bw + 30, -hy + 10, 62, 58); c.set_source_rgb(*FUR_D); c.fill_preserve(); _o(c, 4)
        c.move_to(bw + 10, -hy - 35); c.curve_to(bw - 20, -hy - 70, bw + 20, -hy - 85, bw + 30, -hy - 70); _o(c, 8)
        c.arc(bw + 55, -hy - 5, 8, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        _ell(c, bw + 40, -hy + 60, 30, 26); c.set_source_rgb(*FUR_D); c.fill()                       # barba
    _quadruped(ctx, x, ground, s, facing, (150, 80), FUR, FUR_D, lt, walk, head, 100)


def reindeer(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0, col=(0.62, 0.50, 0.38)):
    def head(c, bw, hy):
        c.move_to(bw * 0.8, -hy - 10); c.line_to(bw + 40, -hy - 110); c.set_source_rgb(*col); c.set_line_width(36); c.stroke()
        _ell(c, bw + 70, -hy - 120, 50, 28); c.set_source_rgb(*col); c.fill_preserve(); _o(c, 3)
        for sgn in (-1, 1):                                  # cornamenta
            c.move_to(bw + 40, -hy - 140); c.curve_to(bw + 10 + sgn * 20, -hy - 220, bw - 40 + sgn * 30, -hy - 240, bw - 60 + sgn * 40, -hy - 280)
            c.set_source_rgb(0.45, 0.32, 0.20); c.set_line_width(9); c.stroke()
            c.move_to(bw + 10 + sgn * 15, -hy - 200); c.line_to(bw + 40 + sgn * 20, -hy - 250); c.stroke()
        c.arc(bw + 80, -hy - 128, 6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        _ell(c, bw * 0.85, -hy + 5, 40, 30); c.set_source_rgb(0.92, 0.90, 0.85); c.fill()
    _quadruped(ctx, x, ground, s, facing, (120, 60), col, (0.45, 0.35, 0.25), lt, walk, head, 130)


def horse(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0):
    def head(c, bw, hy):
        c.move_to(bw * 0.8, -hy - 10); c.line_to(bw + 50, -hy - 120); c.set_source_rgb(0.70, 0.55, 0.35); c.set_line_width(44); c.stroke()
        _ell(c, bw + 90, -hy - 110, 60, 30); c.set_source_rgb(0.70, 0.55, 0.35); c.fill_preserve(); _o(c, 3)
        c.move_to(bw + 20, -hy - 130); c.line_to(bw - 40, -hy - 20); c.set_source_rgb(0.25, 0.18, 0.12); c.set_line_width(14); c.stroke()
        c.arc(bw + 95, -hy - 120, 6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    _quadruped(ctx, x, ground, s, facing, (130, 62), (0.70, 0.55, 0.35), (0.40, 0.30, 0.20), lt, walk, head, 140)


def wolf(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0, tail=1.0, col=(0.55, 0.55, 0.58)):
    def head(c, bw, hy):
        _ell(c, bw + 30, -hy - 30, 48, 40); c.set_source_rgb(*col); c.fill_preserve(); _o(c, 3)
        c.move_to(bw + 60, -hy - 30); c.line_to(bw + 110, -hy - 10); c.line_to(bw + 60, -hy); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); _o(c, 3)
        c.arc(bw + 110, -hy - 12, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        for dx in (0, 30):
            c.move_to(bw + 5 + dx, -hy - 60); c.line_to(bw + 15 + dx, -hy - 100); c.line_to(bw + 30 + dx, -hy - 60)
            c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); _o(c, 3)
        c.arc(bw + 45, -hy - 40, 6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        wag = 0.5 * math.sin(lt * 10) * tail
        c.move_to(-bw, -hy); c.curve_to(-bw - 60, -hy - 40 - 30 * wag, -bw - 90, -hy - 60, -bw - 100, -hy - 30 + 40 * wag)
        c.set_source_rgb(*col); c.set_line_width(20); c.stroke()
    _quadruped(ctx, x, ground, s, facing, (95, 40), col, (0.38, 0.38, 0.40), lt, walk, head, 80)


def trex(ctx, x, ground, s=1.0, lt=0.0, facing=1, col=(0.40, 0.65, 0.35)):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    for lx in (-40, 40):
        ctx.move_to(lx, -200); ctx.line_to(lx + 10, 0); ctx.set_source_rgb(*col); ctx.set_line_width(40); ctx.stroke()
    ctx.move_to(-60, -260); ctx.curve_to(-200, -260, -320, -200, -380, -160); ctx.curve_to(-300, -260, -150, -330, -40, -330)
    ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 0, -280, 110, 90); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, 40, -480, 200, 110, 30); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    jaw = 0.15 + 0.15 * math.sin(lt * 3)
    ctx.save(); ctx.translate(60, -400); ctx.rotate(jaw)
    rounded(ctx, 0, 0, 170, 45, 15); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4); ctx.restore()
    for i in range(5):
        ctx.move_to(80 + i * 30, -372); ctx.line_to(90 + i * 30, -350); ctx.line_to(100 + i * 30, -372); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(190, -445, 12, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(194, -445, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(70, -300); ctx.line_to(120, -270); ctx.set_source_rgb(*col); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def stego(ctx, x, ground, s=1.0, col=(0.55, 0.60, 0.35)):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for lx in (-100, -50, 60, 110):
        ctx.rectangle(lx - 16, -110, 32, 110); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for i in range(7):
        px = -150 + i * 50
        py = -200 - 40 * math.sin(math.pi * (i + 0.5) / 7)
        ctx.move_to(px - 25, py + 30); ctx.line_to(px, py - 40); ctx.line_to(px + 25, py + 30); ctx.close_path()
        ctx.set_source_rgb(0.85, 0.45, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -150, 200, 80); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(190, -130); ctx.line_to(280, -100); ctx.set_source_rgb(*col); ctx.set_line_width(30); ctx.stroke()
    _ell(ctx, 290, -100, 30, 20); ctx.fill()
    ctx.move_to(-190, -150); ctx.line_to(-320, -100); ctx.set_line_width(30); ctx.stroke()
    ctx.restore()


# =============================================================================
# Objetos
# =============================================================================
def marrow_bone(ctx, x, y, s=1.0, ang=0.0, split=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for half, sgn in ((0, -1), (1, 1)):
        ctx.save(); ctx.translate(sgn * split * 30, 0); ctx.rotate(sgn * split * 0.3)
        ctx.rectangle(-150 if sgn < 0 else 0, -22, 150, 44); ctx.set_source_rgb(*BONE); ctx.fill_preserve(); _o(ctx, 4)
        ex = -150 if sgn < 0 else 150
        ctx.arc(ex, -22, 28, 0, 2 * math.pi); ctx.arc(ex, 22, 28, 0, 2 * math.pi); ctx.set_source_rgb(*BONE); ctx.fill()
        ctx.arc(ex, -22, 28, 0, 2 * math.pi); _o(ctx, 4); ctx.arc(ex, 22, 28, 0, 2 * math.pi); _o(ctx, 4)
        if split > 0:
            _ell(ctx, 0, 0, 10, 16); ctx.set_source_rgb(0.95, 0.75, 0.30); ctx.fill()
        ctx.restore()
    ctx.restore()


def stone(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-40, 10); ctx.line_to(-30, -30); ctx.line_to(20, -38); ctx.line_to(45, 0); ctx.line_to(25, 32); ctx.line_to(-25, 30)
    ctx.close_path(); ctx.set_source_rgb(*ROCK); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def atlatl(ctx, x, y, ang, s=1.0, dart=True):
    """Propulsor con dardo."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(150, 0); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(150, 0); ctx.line_to(150, -18); ctx.set_line_width(10); ctx.stroke()
    if dart:
        ctx.move_to(130, -16); ctx.line_to(-150, -16); ctx.set_source_rgb(0.70, 0.55, 0.35); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(-150, -16); ctx.line_to(-185, -16); ctx.set_source_rgb(*ROCK_D); ctx.set_line_width(14); ctx.stroke()
        for dy in (-8, 8):
            ctx.move_to(120, -16); ctx.line_to(140, -16 + dy * 2); ctx.set_source_rgb(0.85, 0.2, 0.2); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def dart(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-140, 0); ctx.line_to(140, 0); ctx.set_source_rgb(0.70, 0.55, 0.35); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(140, 0); ctx.line_to(175, 0); ctx.set_source_rgb(*ROCK_D); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def club(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(60, -10, 120, -30, 170, -20); ctx.line_to(170, 30); ctx.curve_to(120, 30, 60, 15, 0, 12)
    ctx.close_path(); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def bone_needle(ctx, x, y, s=1.0, ang=-0.6, thread=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.line_to(110, -8); ctx.line_to(110, 8); ctx.close_path(); ctx.set_source_rgb(*BONE); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 90, 0, 9, 4); ctx.set_source_rgb(*INK); ctx.fill()
    if thread:
        ctx.move_to(90, 0); ctx.curve_to(140, 40, 160, -40, 220, 10); ctx.set_source_rgb(0.85, 0.75, 0.55); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def shell(ctx, x, y, s=1.0, col=(0.98, 0.85, 0.78)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 40); ctx.curve_to(-60, 0, -40, -50, 0, -50); ctx.curve_to(40, -50, 60, 0, 0, 40); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for a in (-0.5, -0.17, 0.17, 0.5):
        ctx.move_to(0, 40); ctx.line_to(60 * math.sin(a), -45 * math.cos(a)); ctx.set_source_rgba(0.6, 0.4, 0.3, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def flute(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rounded(ctx, -160, -14, 320, 28, 12); ctx.set_source_rgb(*BONE); ctx.fill_preserve(); _o(ctx, 3)
    for i in range(5):
        ctx.arc(-80 + i * 40, 0, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def stone_lamp(ctx, x, y, s=1.0, lt=0.0, lit=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -10); ctx.curve_to(-60, 40, 60, 40, 60, -10); ctx.close_path(); ctx.set_source_rgb(*ROCK); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(60, 0); ctx.line_to(110, 10); ctx.line_to(110, 22); ctx.line_to(50, 18); ctx.close_path(); ctx.set_source_rgb(*ROCK); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -10, 52, 10); ctx.set_source_rgb(0.95, 0.85, 0.55); ctx.fill()
    ctx.restore()
    if lit:
        fl = 1 + 0.12 * math.sin(lt * 17) + 0.08 * math.sin(lt * 7.3)
        glow(ctx, x, y - 30 * s, 260 * s * fl, (1, 0.75, 0.35), 0.5)
        ctx.save(); ctx.translate(x, y - 12 * s); ctx.scale(s * fl, s * fl)
        ctx.move_to(0, 0); ctx.curve_to(-18, -20, -8, -40, 0, -60); ctx.curve_to(8, -40, 18, -20, 0, 0)
        ctx.set_source_rgb(1, 0.75, 0.25); ctx.fill()
        ctx.restore()


def brain(ctx, x, y, s=1.0, col=(0.96, 0.66, 0.72)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 120, 85); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for i in range(6):
        ctx.move_to(-90 + i * 32, -60); ctx.curve_to(-70 + i * 32, -20, -100 + i * 32, 20, -75 + i * 32, 60)
        ctx.set_source_rgba(0.6, 0.3, 0.35, 0.7); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(0, -85); ctx.line_to(0, 85); ctx.set_source_rgba(0.6, 0.3, 0.35, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def tooth(ctx, x, y, s=1.0, cavity=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-50, -60); ctx.curve_to(-60, -100, 60, -100, 50, -60); ctx.curve_to(55, 0, 40, 70, 25, 70)
    ctx.curve_to(10, 70, 10, 20, 0, 20); ctx.curve_to(-10, 20, -10, 70, -25, 70); ctx.curve_to(-40, 70, -55, 0, -50, -60)
    ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    if cavity:
        _ell(ctx, 10, -55, 18, 14); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill()
    ctx.restore()


def dna(ctx, x, y, h=420, u=1.0, lt=0.0, mark=0.02):
    """Doble hélice; un pequeño tramo marcado en rojo (el ADN neandertal)."""
    n = 18
    for i in range(int(n * u)):
        yy = y - h / 2 + h * i / (n - 1)
        a = lt * 2 + i * 0.6
        x0, x1 = x + 70 * math.sin(a), x - 70 * math.sin(a)
        hit = i in (8, 9)
        ctx.move_to(x0, yy); ctx.line_to(x1, yy)
        ctx.set_source_rgb(*((0.9, 0.2, 0.2) if hit else (0.75, 0.80, 0.90))); ctx.set_line_width(8 if hit else 5); ctx.stroke()
        for px, c in ((x0, (0.3, 0.55, 0.95)), (x1, (0.95, 0.70, 0.25))):
            ctx.arc(px, yy, 11, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill_preserve(); _o(ctx, 2)


def glue_pot(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -40); ctx.line_to(60, -40); ctx.line_to(45, 40); ctx.line_to(-45, 40); ctx.close_path()
    ctx.set_source_rgb(*ROCK); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -40, 60, 12); ctx.set_source_rgb(0.12, 0.08, 0.06); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    smoke(ctx, x, y - 60 * s, lt, 0.5)


def bison_painting(ctx, x, y, s=1.0, u=1.0, lt=0.0):
    """Bisonte rupestre en ocre y negro (estilo Altamira)."""
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    _ell(ctx, 0, 0, 170, 90); ctx.set_source_rgb(*OCHRE); ctx.fill()
    _ell(ctx, 90, -50, 100, 80); ctx.set_source_rgb(0.68, 0.28, 0.12); ctx.fill()
    _ell(ctx, 190, 10, 55, 50); ctx.set_source_rgb(0.15, 0.10, 0.08); ctx.fill()
    ctx.move_to(-170, -10); ctx.curve_to(-60, -110, 60, -150, 130, -125); ctx.set_source_rgb(0.15, 0.10, 0.08); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(-170, 0); ctx.curve_to(-170, 80, -80, 100, 0, 90); ctx.stroke()
    for lx, la in ((-110, 0.2), (-70, -0.1), (90, 0.15), (130, -0.1)):
        ctx.save(); ctx.translate(lx, 70); ctx.rotate(la)
        ctx.move_to(0, 0); ctx.line_to(0, 90); ctx.set_source_rgb(0.15, 0.10, 0.08); ctx.set_line_width(16); ctx.stroke(); ctx.restore()
    ctx.move_to(205, -20); ctx.curve_to(240, -60, 220, -80, 200, -90); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-170, -10); ctx.curve_to(-210, 0, -220, 50, -200, 70); ctx.set_line_width(6); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(u * 0.92)
    ctx.restore()


def hand_stencil(ctx, x, y, s=1.0, u=1.0, ang=0.0, col=(0.72, 0.18, 0.12)):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.push_group()
    for r, a in ((95, 1.0), (75, 0.8)):
        _ell(ctx, 0, -20, r, r * 1.2); ctx.set_source_rgba(*col, 0.35 * a); ctx.fill()
    ctx.set_operator(1)  # CLEAR: la mano queda en negativo
    _ell(ctx, 0, 10, 34, 40); ctx.fill()
    for i, (fx, fy, fl) in enumerate(((-30, -20, 55), (-12, -35, 70), (6, -38, 75), (24, -32, 65), (42, 0, 45))):
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(-0.25 + i * 0.12 if i < 4 else 0.9)
        rounded(ctx, -8, -fl, 16, fl, 8); ctx.fill(); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(u)
    ctx.restore()


def mammoth_hut(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-220, 0); ctx.curve_to(-220, -260, 220, -260, 220, 0); ctx.close_path()
    ctx.set_source_rgb(*FUR); ctx.fill_preserve(); _o(ctx, 4)
    for i in range(7):                                       # huesos y colmillos
        a = math.pi * (0.1 + 0.8 * i / 6)
        bx, by = 200 * math.cos(a) * 0.95, -190 * math.sin(a)
        _ell(ctx, bx, by, 34, 18); ctx.set_source_rgb(*BONE); ctx.fill_preserve(); _o(ctx, 2.5)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 60, -200); ctx.curve_to(sgn * 120, -300, sgn * 30, -340, sgn * -20, -300)
        ctx.set_source_rgb(*BONE); ctx.set_line_width(20); ctx.stroke()
    for i in range(5):
        _ell(ctx, -180 + i * 90, -14, 40, 16); ctx.set_source_rgb(*BONE); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.move_to(-50, 0); ctx.curve_to(-50, -110, 50, -110, 50, 0); ctx.close_path(); ctx.set_source_rgb(0.12, 0.08, 0.05); ctx.fill()
    ctx.restore()


def skin_hut(ctx, x, ground, s=1.0, col=FUR_L):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-150, 0); ctx.line_to(0, -260); ctx.line_to(150, 0); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for sgn in (-1, 1):
        ctx.move_to(0, -260); ctx.line_to(sgn * 40, -310); ctx.set_source_rgb(0.45, 0.30, 0.18); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(-40, 0); ctx.line_to(0, -110); ctx.line_to(40, 0); ctx.close_path(); ctx.set_source_rgb(0.20, 0.12, 0.08); ctx.fill()
    ctx.restore()


def oats(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-80, 0); ctx.curve_to(-80, 60, 80, 60, 80, 0); ctx.close_path(); ctx.set_source_rgb(*ROCK); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, 0, 80, 16); ctx.set_source_rgb(0.97, 0.93, 0.82); ctx.fill_preserve(); _o(ctx, 3)
    for i in range(3):
        sx = -30 + i * 30
        ctx.move_to(sx, -10); ctx.curve_to(sx - 10, -60, sx + 10, -100, sx, -140); ctx.set_source_rgb(0.75, 0.65, 0.30); ctx.set_line_width(4); ctx.stroke()
        for k in range(4):
            _ell(ctx, sx + (8 if k % 2 else -8), -60 - k * 20, 7, 12); ctx.set_source_rgb(0.90, 0.80, 0.45); ctx.fill_preserve(); _o(ctx, 1.5)
    ctx.restore()


def bug(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y + 3 * math.sin(lt * 9)); ctx.scale(s, s)
    for sgn in (-1, 1):
        for k in range(3):
            ctx.move_to(0, -6 + k * 8); ctx.line_to(sgn * 22, -12 + k * 12 + 3 * math.sin(lt * 20 + k)); _o(ctx, 2)
    _ell(ctx, 0, 0, 12, 18); ctx.set_source_rgb(0.30, 0.20, 0.12); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def mushroom(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-10, -40, 20, 40); ctx.set_source_rgb(0.97, 0.94, 0.85); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.move_to(-40, -36); ctx.curve_to(-40, -80, 40, -80, 40, -36); ctx.close_path(); ctx.set_source_rgb(0.75, 0.50, 0.30); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.restore()


def fish(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 60, 26); ctx.set_source_rgb(0.55, 0.70, 0.80); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.move_to(-55, 0); ctx.line_to(-90, -24); ctx.line_to(-90, 24); ctx.close_path(); ctx.set_source_rgb(0.55, 0.70, 0.80); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.arc(35, -6, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def map_canal(ctx, x, y, u=1.0, low=1.0):
    """Mapa: Francia y Gran Bretaña unidas por tierra cuando el mar bajó (low=1)."""
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    rounded(ctx, -300, -240, 600, 480, 20); ctx.set_source_rgb(0.45, 0.70, 0.88); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(-200, -220); ctx.curve_to(-120, -230, -60, -150, -80, -60); ctx.curve_to(-100, 0, -40, 30, -60, 60)
    ctx.curve_to(-120, 70, -200, 40, -220, -20); ctx.curve_to(-260, -80, -240, -180, -200, -220); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-120, 140); ctx.curve_to(0, 90, 150, 60, 280, 40); ctx.line_to(280, 230); ctx.line_to(-160, 230); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 3)
    if low > 0:
        ctx.move_to(-100, 40); ctx.curve_to(-40, 60, 60, 60, 180, -60); ctx.line_to(280, -60); ctx.line_to(280, 50)
        ctx.curve_to(100, 80, 0, 110, -110, 150); ctx.close_path()
        ctx.set_source_rgba(0.80, 0.72, 0.45, low); ctx.fill()
    text_center(ctx, "GRAN BRETAÑA", -150, -60, 30, (1, 1, 1), "Inter Display", outline=6)
    text_center(ctx, "FRANCIA", 80, 190, 30, (1, 1, 1), "Inter Display", outline=6)
    ctx.restore()


def footprint_trail(ctx, x0, y0, x1, y1, u):
    n = 8
    for i in range(int(n * u)):
        t = i / (n - 1)
        px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + (10 if i % 2 else -10)
        _ell(ctx, px, py, 10, 15); ctx.set_source_rgb(*INK); ctx.fill()


# =============================================================================
# Fondos
# =============================================================================
def _mountains(ctx, base, col, peaks, snow=True):
    for px, ph, pw in peaks:
        ctx.move_to(px - pw, base); ctx.line_to(px, base - ph); ctx.line_to(px + pw, base); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 3)
        if snow:
            ctx.move_to(px - pw * 0.3, base - ph * 0.7); ctx.line_to(px, base - ph); ctx.line_to(px + pw * 0.3, base - ph * 0.7)
            ctx.line_to(px + pw * 0.1, base - ph * 0.62); ctx.line_to(px - pw * 0.1, base - ph * 0.72); ctx.close_path()
            ctx.set_source_rgb(*SNOW); ctx.fill()


def _snowfall(ctx, lt, n=60, alpha=0.8):
    rnd = random.Random(11)
    for _ in range(n):
        x0, sp, r = rnd.uniform(0, W), rnd.uniform(40, 90), rnd.uniform(2, 5)
        y = (rnd.uniform(0, H) + lt * sp) % H
        x = x0 + 20 * math.sin(lt + x0)
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()


def tundra(ctx, lt, snow=0.5, dusk=0.0):
    """Estepa helada de la Edad de Hielo."""
    top = lerp_col((0.62, 0.78, 0.92), (0.95, 0.55, 0.35), dusk)
    bot = lerp_col((0.88, 0.93, 0.98), (0.98, 0.80, 0.55), dusk)
    _grad(ctx, top, bot, 0, 700)
    _mountains(ctx, 640, (0.62, 0.66, 0.74), ((300, 360, 300), (800, 280, 260), (1350, 400, 320), (1800, 300, 260)))
    ctx.rectangle(0, 640, W, H - 640); ctx.set_source_rgb(*lerp_col((0.80, 0.78, 0.62), (0.70, 0.58, 0.45), dusk)); ctx.fill()
    for k in range(40):
        gx = (k * 97) % W
        ctx.move_to(gx, 700 + (k * 37) % 300); ctx.line_to(gx + 6, 680 + (k * 37) % 300)
        ctx.set_source_rgba(0.45, 0.42, 0.30, 0.7); ctx.set_line_width(3); ctx.stroke()
    for k in range(5):
        _ell(ctx, 200 + k * 400, 760 + (k % 2) * 140, 160, 30); ctx.set_source_rgba(1, 1, 1, 0.7 * snow + 0.2); ctx.fill()
    if snow > 0:
        _snowfall(ctx, lt, int(50 * snow), 0.8)


def refugio(ctx, lt, night=False, fire_x=1300, fire_on=True, huts=True):
    """Campamento bajo un abrigo rocoso, con la entrada de la cueva."""
    if night:
        _grad(ctx, (0.04, 0.05, 0.12), (0.10, 0.12, 0.25), 0, 700)
        rnd = random.Random(5)
        for _ in range(90):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 560), rnd.uniform(1, 2.5), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(lt * 2 + rnd.random() * 6)); ctx.fill()
    else:
        _grad(ctx, (0.65, 0.80, 0.93), (0.90, 0.94, 0.98), 0, 700)
    _mountains(ctx, 660, (0.30, 0.32, 0.42) if night else (0.66, 0.70, 0.78), ((1500, 330, 300), (1900, 260, 260)))
    ctx.rectangle(0, 650, W, H - 650); ctx.set_source_rgb(*((0.20, 0.18, 0.20) if night else (0.82, 0.80, 0.70))); ctx.fill()
    for k in range(6):
        _ell(ctx, 300 + k * 330, 700 + (k % 2) * 260, 140, 26); ctx.set_source_rgba(1, 1, 1, 0.25 if night else 0.6); ctx.fill()
    rc = (0.30, 0.27, 0.26) if night else ROCK
    ctx.move_to(0, 0); ctx.line_to(980, 0); ctx.curve_to(1040, 120, 900, 220, 700, 240); ctx.curve_to(520, 260, 420, 330, 380, 420)
    ctx.curve_to(340, 560, 360, 700, 320, 900); ctx.line_to(0, 900); ctx.close_path()
    ctx.set_source_rgb(*rc); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.move_to(60, 900); ctx.curve_to(40, 600, 120, 420, 230, 420); ctx.curve_to(320, 420, 320, 700, 300, 900); ctx.close_path()
    ctx.set_source_rgb(0.08, 0.06, 0.05); ctx.fill()
    for i in range(6):
        ctx.move_to(120 + i * 140, 30 + (i % 3) * 50); ctx.line_to(200 + i * 140, 60 + (i % 3) * 50)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(5); ctx.stroke()
    if huts:
        skin_hut(ctx, 1650, 880, 0.9, (0.55, 0.45, 0.35) if night else FUR_L)
    if fire_on:
        ctx.move_to(fire_x - 70, 900); ctx.line_to(fire_x + 70, 870); _outline(ctx, 10)
        ctx.move_to(fire_x - 70, 870); ctx.line_to(fire_x + 70, 900); _outline(ctx, 10)
        fire(ctx, fire_x, 880, 120, 170, lt)
        glow(ctx, fire_x, 800, 520 if night else 300, (1, 0.65, 0.3), 0.45 if night else 0.25)


def cueva_interior(ctx, lt, light=1.0, lamp_x=960, lamp_y=600, paintings=0.0, hands=0.0):
    """Interior de la cueva: oscuridad que solo rompe la lámpara."""
    ctx.set_source_rgb(0.05, 0.04, 0.03); ctx.paint()
    if light <= 0:
        return
    ctx.push_group()
    _grad(ctx, (0.50, 0.40, 0.30), (0.38, 0.30, 0.22), 0, H)
    rnd = random.Random(2)
    for _ in range(26):                                      # bultos de la roca
        _ell(ctx, rnd.uniform(0, W), rnd.uniform(0, 600), rnd.uniform(80, 220), rnd.uniform(40, 120))
        ctx.set_source_rgba(0.62, 0.50, 0.38, 0.35); ctx.fill()
    for k in range(9):
        ctx.move_to(k * 230, 0); ctx.line_to(k * 230 + 40, 70 + (k % 3) * 40); ctx.line_to(k * 230 + 80, 0)
        ctx.set_source_rgb(0.42, 0.34, 0.26); ctx.fill()
    ctx.move_to(0, 920); ctx.curve_to(600, 880, 1300, 900, W, 880); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(0.30, 0.24, 0.18); ctx.fill()
    if paintings > 0:
        bison_painting(ctx, 620, 260, 1.0, min(1, paintings * 3))
        bison_painting(ctx, 1240, 200, 0.8, min(1, max(0, paintings * 3 - 1)))
        bison_painting(ctx, 1550, 420, 0.7, min(1, max(0, paintings * 3 - 2)))
    if hands > 0:
        for i, (hx, hy, a) in enumerate(((420, 520, -0.2), (560, 470, 0.1), (1340, 520, 0.25), (1480, 600, -0.1), (980, 420, 0.0))):
            hand_stencil(ctx, hx, hy, 1.0, min(1, max(0, hands * 5 - i)), a)
    ctx.pop_group_to_source()
    fl = 1 + 0.06 * math.sin(lt * 13) + 0.04 * math.sin(lt * 5.1)
    mask = __import__("cairo").RadialGradient(lamp_x, lamp_y, 60, lamp_x, lamp_y, 1100 * light * fl)
    mask.add_color_stop_rgba(0, 0, 0, 0, 1); mask.add_color_stop_rgba(0.55, 0, 0, 0, 0.75); mask.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.mask(mask)
