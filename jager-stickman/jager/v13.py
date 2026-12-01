"""Objetos, personajes y decorados del vídeo 13 (¿Sobrevivirías un día en el antiguo Egipto?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, smoke  # noqa: F401

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
SAND = (0.93, 0.80, 0.55)
SAND_D = (0.80, 0.64, 0.40)
CLIFF = (0.86, 0.66, 0.42)
CLIFF_D = (0.70, 0.50, 0.30)
MUD = (0.68, 0.50, 0.34)
MUD_L = (0.80, 0.63, 0.45)
MUD_D = (0.52, 0.37, 0.25)
LINEN = (0.97, 0.95, 0.88)
NILE = (0.25, 0.52, 0.62)
GOLD_E = (0.95, 0.75, 0.25)
LAPIS = (0.15, 0.30, 0.65)
TURQ = (0.20, 0.70, 0.68)
EGRED = (0.72, 0.22, 0.15)
SKY = ((0.55, 0.78, 0.95), (0.98, 0.90, 0.72))


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# Personajes
# =============================================================================
def _eyes(jj, p):
    hx, hy = jj["head"]
    R = 40 * p.scale
    side = 0.3 * p.facing if p.facing in (1, -1) else 0.0
    fx = side * R
    return [(hx + sx * R + fx, hy + 0.02 * R) for sx in (-0.3, 0.3)], R


def kohl(ctx, p, thin=False):
    """Raya negra de kohl alrededor de los ojos (sirve para Jager y para los egipcios)."""
    from .rig import world_joints
    jj = world_joints(p)
    eyes, R = _eyes(jj, p)
    for i, (ex, ey) in enumerate(eyes):
        d = -1 if i == 0 else 1
        ctx.set_source_rgb(*INK)
        if not thin:
            _ell(ctx, ex, ey, 0.17 * R, 0.12 * R); ctx.set_line_width(max(2, 0.05 * R)); ctx.stroke()
        ctx.move_to(ex + d * 0.16 * R, ey); ctx.line_to(ex + d * 0.36 * R, ey - 0.08 * R)
        ctx.set_line_width(max(2.5, 0.06 * R)); ctx.set_line_cap(1); ctx.stroke()


def _kilt(ctx, jj, s, col=LINEN, apron=True):
    hx, hy = jj["hip"]
    k = s / 1.9
    ctx.move_to(hx - 46 * k, hy - 18 * k); ctx.line_to(hx + 46 * k, hy - 18 * k)
    ctx.line_to(hx + 60 * k, hy + 62 * k); ctx.line_to(hx - 60 * k, hy + 62 * k); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    if apron:
        ctx.move_to(hx - 14 * k, hy - 14 * k); ctx.line_to(hx + 14 * k, hy - 14 * k); ctx.line_to(hx + 20 * k, hy + 58 * k)
        ctx.line_to(hx - 20 * k, hy + 58 * k); ctx.close_path(); ctx.set_source_rgb(*lerp_col(col, (0.8, 0.75, 0.6), 0.4)); ctx.fill_preserve(); _o(ctx, 2)
    ctx.rectangle(hx - 48 * k, hy - 22 * k, 96 * k, 10 * k); ctx.set_source_rgb(*GOLD_E); ctx.fill_preserve(); _o(ctx, 2)


def _collar(ctx, jj, s, cols=(TURQ, GOLD_E, LAPIS)):
    nx, ny = jj["neck"]
    k = s / 1.9
    for i, c in enumerate(cols):
        r = (42 + i * 12) * k
        ctx.arc(nx, ny + 6 * k, r, 0.15 * math.pi, 0.85 * math.pi)
        ctx.set_source_rgb(*c); ctx.set_line_width(12 * k); ctx.stroke()


def _wig(ctx, jj, p, col=(0.08, 0.07, 0.07)):
    hx, hy = jj["head"]
    r = 40 * p.scale * 1.05
    ctx.move_to(hx - r * 1.2, hy + r * 1.05)
    ctx.curve_to(hx - r * 1.5, hy - r * 1.6, hx + r * 1.5, hy - r * 1.6, hx + r * 1.2, hy + r * 1.05)
    ctx.line_to(hx + r * 0.85, hy + r * 1.05); ctx.line_to(hx + r * 0.9, hy - r * 0.35)
    ctx.line_to(hx - r * 0.9, hy - r * 0.35); ctx.line_to(hx - r * 0.85, hy + r * 1.05); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 2)
    for i in range(7):
        x = hx - r * 1.1 + i * r * 0.37
        ctx.move_to(x, hy - r * 0.2); ctx.line_to(x, hy + r * 1.0)
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(2); ctx.stroke()


def fat_cone(ctx, x, y, s=1.0, melt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-34, 0); ctx.curve_to(-30, -50, -14, -78, 0, -80); ctx.curve_to(14, -78, 30, -50, 34, 0); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.96, 0.86); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        if melt > 0:
            xx = -20 + k * 20
            ctx.move_to(xx - 4, 0); ctx.line_to(xx - 4, 30 * melt * (0.6 + 0.4 * k % 2)); ctx.line_to(xx + 4, 30 * melt * (0.6 + 0.4 * k % 2))
            ctx.line_to(xx + 4, 0); ctx.close_path(); ctx.set_source_rgb(0.98, 0.94, 0.75); ctx.fill()
    ctx.restore()


def egyptian(ctx, x, ground, lt=0.0, s=1.5, facing=1, expr="feliz", name=None, kilt=LINEN, wig=False,
             female=False, dress=LINEN, collar=False, cone=False, eyes=True, beard=False, body_kind="basico"):
    """Egipcio/a: falda de lino (o vestido), cabeza rapada o peluca, kohl y collar opcionales."""
    from .extras import draw_extra
    from .poses import pose as _pose
    from .rig import Pose, world_joints
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr)
    if name:
        p = _pose(name, p, expr=expr)
    draw_extra(ctx, p, body_kind)
    jj = world_joints(p)
    k = s / 1.9
    if female:
        nx, ny = jj["neck"]
        top = ny + 26 * k
        ctx.move_to(nx - 34 * k, top); ctx.line_to(nx + 34 * k, top)
        ctx.curve_to(nx + 46 * k, top + 140 * k, nx + 70 * k, ground - 100 * k, nx + 76 * k, ground - 18 * k)
        ctx.line_to(nx - 76 * k, ground - 18 * k)
        ctx.curve_to(nx - 70 * k, ground - 100 * k, nx - 46 * k, top + 140 * k, nx - 34 * k, top); ctx.close_path()
        ctx.set_source_rgb(*dress); ctx.fill_preserve(); _o(ctx, 3)
    else:
        _kilt(ctx, jj, s, kilt)
    if collar:
        _collar(ctx, jj, s)
    for sd in ("l", "r"):
        ctx.move_to(*jj[f"shoulder_{sd}"]); ctx.line_to(*jj[f"elbow_{sd}"]); ctx.line_to(*jj[f"hand_{sd}"])
        ctx.set_source_rgb(*INK); ctx.set_line_width(9 * s); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    if wig or female:
        _wig(ctx, jj, p)
    if beard:
        hx, hy = jj["head"]
        r = 40 * s
        ctx.rectangle(hx - r * 0.12, hy + r * 0.95, r * 0.24, r * 0.6); ctx.set_source_rgb(*INK); ctx.fill()
    if eyes:
        kohl(ctx, p)
    if cone:
        hx, hy = jj["head"]
        fat_cone(ctx, hx, hy - 40 * s * 0.85, s * 0.9)
    return p


def jager_kilt(ctx, jp, collar=True):
    """Ropa egipcia sobre Jager: falda de lino y collar (se sigue viendo la camiseta del 69)."""
    from .rig import world_joints
    jj = world_joints(jp)
    _kilt(ctx, jj, jp.scale)
    if collar:
        _collar(ctx, jj, jp.scale)


# =============================================================================
# HUD extra
# =============================================================================
def hunger_chip(ctx, x, y, days, u=1.0):
    if u <= 0:
        return
    rounded(ctx, x - 170, y - 40, 340, 80, 40); ctx.set_source_rgba(0.45, 0.08, 0.06, 0.9 * min(1, u)); ctx.fill()
    text_center(ctx, f"{days} DÍAS SIN COBRAR", x, y + 2, 30, (1, 1, 1), "Inter Display", outline=0)


# =============================================================================
# Objetos
# =============================================================================
def bread(ctx, x, y, s=1.0, sand=True, lt=0.0, bitten=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-80, 20); ctx.curve_to(-90, -50, 90, -50, 80, 20); ctx.close_path()
    ctx.set_source_rgb(0.80, 0.56, 0.30); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(3):
        ctx.move_to(-40 + k * 40, -20); ctx.line_to(-30 + k * 40, -2); ctx.set_source_rgb(0.62, 0.40, 0.20); ctx.set_line_width(4); ctx.stroke()
    if bitten:
        ctx.arc(70, -10, 26, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.88, 0.72); ctx.fill()
    if sand:
        rnd = random.Random(4)
        for _ in range(26):
            px, py = rnd.uniform(-70, 70), rnd.uniform(-30, 14)
            tw = 0.5 + 0.5 * math.sin(lt * 9 + px)
            ctx.arc(px, py, 2.5 + 2 * tw, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.90, 0.60); ctx.fill()
    ctx.restore()


def onion(ctx, x, y, s=1.0, garlic=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = (0.98, 0.95, 0.88) if garlic else (0.78, 0.45, 0.55)
    ctx.move_to(0, -60); ctx.curve_to(50, -30, 50, 30, 0, 36); ctx.curve_to(-50, 30, -50, -30, 0, -60); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for dx in (-16, 0, 16):
        ctx.move_to(0, -54); ctx.curve_to(dx * 2, -20, dx * 2, 20, 0, 32); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def tooth(ctx, x, y, s=1.0, wear=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    top = -60 + 50 * wear
    ctx.move_to(-40, top); ctx.curve_to(-46, 0, -36, 40, -24, 70); ctx.line_to(-10, 30); ctx.line_to(10, 30)
    ctx.line_to(24, 70); ctx.curve_to(36, 40, 46, 0, 40, top)
    if wear > 0.3:
        ctx.line_to(20, top + 6); ctx.line_to(0, top - 2); ctx.line_to(-20, top + 8)
    else:
        ctx.curve_to(20, top - 20, -20, top - 20, -40, top)
    ctx.close_path(); ctx.set_source_rgb(0.98, 0.96, 0.88); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def sandpaper(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -90, -60, 180, 120, 10); ctx.set_source_rgb(0.85, 0.70, 0.45); ctx.fill_preserve(); _o(ctx, 4)
    rnd = random.Random(8)
    for _ in range(80):
        ctx.arc(rnd.uniform(-80, 80), rnd.uniform(-50, 50), 2, 0, 2 * math.pi); ctx.set_source_rgba(0.4, 0.3, 0.2, 0.6); ctx.fill()
    ctx.restore()


def razor(ctx, x, y, s=1.0, ang=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-8, 0, 16, 90); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-30, 0); ctx.curve_to(-30, -60, 30, -60, 30, 0); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.55, 0.35); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def louse(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y + 3 * math.sin(lt * 20 + x)); ctx.scale(s, s)
    _ell(ctx, 0, 0, 14, 10); ctx.set_source_rgb(0.35, 0.25, 0.18); ctx.fill_preserve(); _o(ctx, 2)
    for i in range(3):
        for d in (-1, 1):
            ctx.move_to(-8 + i * 8, 0); ctx.line_to(-12 + i * 8, d * 18); _o(ctx, 2)
    ctx.restore()


def kohl_pot(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.curve_to(-46, -50, -20, -80, -14, -90); ctx.line_to(14, -90); ctx.curve_to(20, -80, 46, -50, 30, 0); ctx.close_path()
    ctx.set_source_rgb(*TURQ); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(4, -90); ctx.line_to(30, -160); ctx.set_source_rgb(0.3, 0.25, 0.2); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def oil_lamp(ctx, x, y, s=1.0, lt=0.0, smoky=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    glow(ctx, 0, -30, 160, (1.0, 0.75, 0.35), 0.45)
    ctx.move_to(-50, 0); ctx.curve_to(-50, -34, 40, -34, 60, -14); ctx.line_to(40, 0); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.45, 0.28); ctx.fill_preserve(); _o(ctx, 3)
    fl = 1 + 0.15 * math.sin(lt * 17)
    ctx.move_to(52, -16); ctx.curve_to(40, -40 * fl, 60, -60 * fl, 62, -70 * fl); ctx.curve_to(70, -50 * fl, 72, -30, 60, -14)
    ctx.close_path(); ctx.set_source_rgb(1.0, 0.75, 0.2); ctx.fill()
    if smoky > 0:
        for kk in range(4):
            u = (lt * 0.5 + kk / 4) % 1
            _ell(ctx, 62 + 20 * math.sin(u * 6), -80 - 160 * u, 18 + 20 * u, 14 + 14 * u)
            ctx.set_source_rgba(0.2, 0.2, 0.2, 0.5 * smoky * (1 - u)); ctx.fill()
    ctx.restore()


def salt_pinch(ctx, x, y, u, lt=0.0):
    if u <= 0:
        return
    rnd = random.Random(2)
    for _ in range(18):
        px = x + rnd.uniform(-20, 20)
        py = y + rnd.uniform(0, 120) * u
        ctx.rectangle(px, py, 5, 5); ctx.set_source_rgb(1, 1, 1); ctx.fill()


def chisel(ctx, x, y, s=1.0, ang=0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-7, -100, 14, 80); ctx.set_source_rgb(0.80, 0.50, 0.30); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-7, -20); ctx.line_to(7, -20); ctx.line_to(4, 10); ctx.line_to(-4, 10); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.55, 0.30); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def mallet(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-6, 0, 12, 80); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -20, 30, 36); ctx.set_source_rgb(0.62, 0.42, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def ostracon(ctx, x, y, s=1.0, lines=6, u=1.0, title=None, rows=None):
    """Trozo de cerámica usado como libreta."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-170, -120); ctx.line_to(120, -140); ctx.line_to(180, -40); ctx.line_to(160, 110)
    ctx.line_to(-60, 140); ctx.line_to(-180, 60); ctx.close_path()
    ctx.set_source_rgb(0.90, 0.72, 0.52); ctx.fill_preserve(); _o(ctx, 5)
    if rows:
        for i, r in enumerate(rows):
            if u * len(rows) > i:
                text_center(ctx, r, 0, -86 + i * 46, 26, INK, "Inter Display", outline=0)
    else:
        rnd = random.Random(5)
        n = int(lines * u)
        for i in range(n):
            xx = -140
            while xx < 120:
                w = rnd.uniform(10, 30)
                ctx.move_to(xx, -90 + i * 36); ctx.line_to(xx + w, -90 + i * 36 + rnd.uniform(-6, 6))
                xx += w + rnd.uniform(6, 14)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def papyrus(ctx, x, y, s=1.0, u=1.0, text=None, glyphs=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 420 * max(0.05, u)
    ctx.rectangle(-w / 2, -150, w, 300); ctx.set_source_rgb(0.95, 0.88, 0.66); ctx.fill_preserve(); _o(ctx, 4)
    for sx in (-1, 1):
        _ell(ctx, sx * w / 2, 0, 18, 152); ctx.set_source_rgb(0.85, 0.75, 0.52); ctx.fill_preserve(); _o(ctx, 3)
    if u > 0.8 and glyphs:
        hiero_row(ctx, -150, -100, 300, 40, seed=3)
        hiero_row(ctx, -150, -40, 300, 40, seed=7)
    if text and u > 0.8:
        text_center(ctx, text, 0, 70, 34, EGRED, "Inter Display", outline=0)
    ctx.restore()


def hiero_row(ctx, x, y, w, h, seed=0, col=INK):
    """Fila de jeroglíficos sencillos (ojo, ave, ola, ankh, junco...)."""
    rnd = random.Random(seed)
    xx = x
    while xx < x + w - h * 0.6:
        g = rnd.randrange(6)
        cx, cy = xx + h * 0.4, y + h * 0.5
        ctx.set_source_rgb(*col); ctx.set_line_width(max(2, h * 0.08)); ctx.set_line_cap(1)
        if g == 0:          # ojo
            _ell(ctx, cx, cy, h * 0.35, h * 0.18); ctx.stroke(); ctx.arc(cx, cy, h * 0.08, 0, 2 * math.pi); ctx.fill()
        elif g == 1:        # ave
            ctx.move_to(cx - h * 0.3, cy + h * 0.3); ctx.curve_to(cx - h * 0.2, cy - h * 0.2, cx + h * 0.2, cy - h * 0.3, cx + h * 0.3, cy - h * 0.1); ctx.stroke()
            ctx.arc(cx + h * 0.25, cy - h * 0.25, h * 0.08, 0, 2 * math.pi); ctx.fill()
        elif g == 2:        # agua
            ctx.move_to(cx - h * 0.35, cy)
            for k in range(4):
                ctx.line_to(cx - h * 0.35 + (k + 0.5) * h * 0.175, cy + (-1) ** k * h * 0.12)
            ctx.stroke()
        elif g == 3:        # ankh
            _ell(ctx, cx, cy - h * 0.22, h * 0.12, h * 0.16); ctx.stroke()
            ctx.move_to(cx, cy - h * 0.06); ctx.line_to(cx, cy + h * 0.42); ctx.move_to(cx - h * 0.2, cy + h * 0.06); ctx.line_to(cx + h * 0.2, cy + h * 0.06); ctx.stroke()
        elif g == 4:        # junco
            ctx.move_to(cx, cy + h * 0.4); ctx.line_to(cx, cy - h * 0.3); ctx.stroke()
            _ell(ctx, cx + h * 0.08, cy - h * 0.3, h * 0.09, h * 0.14); ctx.fill()
        else:               # sol
            ctx.arc(cx, cy, h * 0.22, 0, 2 * math.pi); ctx.stroke(); ctx.arc(cx, cy, h * 0.05, 0, 2 * math.pi); ctx.fill()
        xx += h * 0.8


def grain_sack(ctx, x, ground, s=1.0, col=(0.85, 0.75, 0.55), label=None):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-80, -80, -50, -150, -30, -160); ctx.line_to(30, -160); ctx.curve_to(50, -150, 80, -80, 60, 0); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-34, -150); ctx.line_to(34, -150); ctx.set_line_width(6); _o(ctx, 6)
    for k in range(7):
        ctx.arc(-24 + k * 8, -168 - (k % 2) * 6, 6, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.80, 0.45); ctx.fill()
    if label:
        text_center(ctx, label, 0, -70, 28, INK, "Inter Display", outline=0)
    ctx.restore()


def beer_jar(ctx, x, ground, s=1.0, straw=True, foam=True):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-20, 0); ctx.curve_to(-70, -40, -70, -140, -36, -170); ctx.line_to(36, -170); ctx.curve_to(70, -140, 70, -40, 20, 0); ctx.close_path()
    ctx.set_source_rgb(0.78, 0.50, 0.30); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-56, -110); ctx.line_to(56, -110); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    if foam:
        for k in range(5):
            ctx.arc(-28 + k * 14, -172, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill()
    if straw:
        ctx.move_to(10, -170); ctx.line_to(60, -260); ctx.set_source_rgb(0.9, 0.8, 0.45); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def fish(ctx, x, y, s=1.0, col=(0.6, 0.65, 0.7)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-20, -36, 40, -30, 60, 0); ctx.curve_to(40, 30, -20, 36, -60, 0); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-56, 0); ctx.line_to(-86, -24); ctx.line_to(-86, 24); ctx.close_path(); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(36, -6, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def scorpion(ctx, x, y, s=1.0, lt=0.0, facing=1, strike=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing, s)
    col = (0.55, 0.35, 0.15)
    for i in range(4):
        for d in (-1, 1):
            ctx.move_to(-20 + i * 14, 0); ctx.line_to(-28 + i * 14 + 6 * math.sin(lt * 14 + i), d * 30)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    _ell(ctx, 0, 0, 40, 18); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for d in (-1, 1):                                        # pinzas
        ctx.move_to(36, d * 8); ctx.line_to(70, d * 26); _o(ctx, 5)
        _ell(ctx, 80, d * 30, 14, 9); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    a = -0.4 - 1.6 * strike
    px, py = -40, 0
    for k in range(5):                                       # cola
        ang = math.pi + (k + 1) * (0.45 + 0.3 * strike)
        nx, ny = px + 22 * math.cos(ang), py + 22 * math.sin(ang) - 6
        ctx.arc(nx, ny, 11 - k, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 2)
        px, py = nx, ny
    ctx.move_to(px, py); ctx.line_to(px + 18 * math.cos(a), py + 18 * math.sin(a)); ctx.set_line_width(5); _o(ctx, 5)
    ctx.restore()


def cobra(ctx, x, ground, s=1.0, lt=0.0, facing=1):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    col = (0.45, 0.40, 0.20)
    sw = 8 * math.sin(lt * 3)
    ctx.move_to(-80, 0); ctx.curve_to(-40, 20, 40, -10, 20, -60 + sw); ctx.curve_to(10, -100, 0, -130, 6, -160)
    ctx.set_source_rgb(*col); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
    _ell(ctx, 6, -170, 36, 50); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 6, -196, 18, 14); ctx.set_source_rgb(*lerp_col(col, (0, 0, 0), 0.2)); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(14, -200, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.9, 0.2); ctx.fill()
    ctx.move_to(22, -190); ctx.line_to(40 + 4 * math.sin(lt * 20), -188); ctx.set_source_rgb(0.9, 0.2, 0.2); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def crocodile(ctx, x, y, s=1.0, lt=0.0, facing=1, jaw=0.0, col=(0.35, 0.55, 0.30)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing, s)
    ctx.move_to(-260, 0); ctx.curve_to(-180, -40, -40, -60, 60, -40); ctx.line_to(200, -30)
    ctx.line_to(200, -14); ctx.line_to(60, -6); ctx.curve_to(-40, 20, -180, 20, -260, 0); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(8):                                       # escamas
        xx = -200 + k * 30
        ctx.move_to(xx, -36); ctx.line_to(xx + 10, -54); ctx.line_to(xx + 20, -38); ctx.close_path()
        ctx.set_source_rgb(*lerp_col(col, (0, 0, 0), 0.25)); ctx.fill()
    ctx.save(); ctx.translate(60, -30); ctx.rotate(-0.5 * jaw)
    ctx.move_to(0, 0); ctx.line_to(150, -6); ctx.line_to(150, 6); ctx.line_to(0, 8); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(6):
        ctx.move_to(20 + k * 22, 8); ctx.line_to(28 + k * 22, 18); ctx.line_to(36 + k * 22, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    ctx.arc(70, -48, 9, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.9, 0.3); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(72, -48, 3, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def hippo(ctx, x, y, s=1.0, lt=0.0, facing=1, mouth=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing, s)
    col = (0.55, 0.50, 0.58)
    _ell(ctx, -40, 0, 190, 110); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.save(); ctx.translate(140, -30); ctx.rotate(-0.7 * mouth)
    rounded(ctx, -30, -70, 150, 80, 36); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    rounded(ctx, 110, -10, 150, 70, 30); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    if mouth > 0.2:
        for dx in (150, 220):
            ctx.move_to(dx, -10); ctx.line_to(dx + 8, -50 * mouth); ctx.line_to(dx + 16, -10); ctx.close_path()
            ctx.set_source_rgb(1, 1, 0.95); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(150, -90, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _ell(ctx, 120, -116, 12, 16); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def honey_pot(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-50, 0); ctx.curve_to(-80, -60, -60, -110, -40, -120); ctx.line_to(40, -120); ctx.curve_to(60, -110, 80, -60, 50, 0); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.65, 0.40); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-40, -120); ctx.curve_to(-30, -100, -20, -80, -22, -60); ctx.curve_to(-14, -90, 20, -110, 40, -120); ctx.close_path()
    ctx.set_source_rgb(1.0, 0.72, 0.15); ctx.fill_preserve(); _o(ctx, 2)
    text_center(ctx, "MIEL", 0, -46, 26, INK, "Inter Display", outline=0)
    ctx.restore()


def cat(ctx, x, ground, s=1.0, lt=0.0, facing=1, col=(0.85, 0.65, 0.35), sit=True, collar=True):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    tail = 0.3 * math.sin(lt * 3)
    ctx.move_to(-40, -10); ctx.curve_to(-110, -20, -100 + 20 * tail, -110, -70 + 30 * tail, -120)
    ctx.set_source_rgb(*col); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(-60, 0); ctx.curve_to(-70, -90, -20, -150, 10, -150); ctx.curve_to(40, -150, 50, -60, 40, 0); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(20, -175, 44, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for d in (-1, 1):
        ctx.move_to(20 + d * 14, -210); ctx.line_to(20 + d * 40, -250); ctx.line_to(20 + d * 42, -200); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    blink = 1 if (lt * 0.7) % 1 > 0.06 else 0.1
    for d in (-1, 1):
        _ell(ctx, 20 + d * 16, -180, 8, 10 * blink); ctx.set_source_rgb(0.3, 0.75, 0.3); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(14, -160); ctx.line_to(26, -160); ctx.line_to(20, -152); ctx.close_path(); ctx.set_source_rgb(0.9, 0.5, 0.55); ctx.fill()
    for d in (-1, 1):
        for k in (-1, 1):
            ctx.move_to(20 + d * 20, -158 + k * 4); ctx.line_to(20 + d * 60, -162 + k * 10); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
    if collar:
        ctx.arc(20, -175, 46, 0.25 * math.pi, 0.75 * math.pi); ctx.set_source_rgb(*GOLD_E); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def mummy(ctx, x, ground, s=1.0, lt=0.0, u=1.0, lying=False):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    if lying:
        ctx.rotate(-math.pi / 2); ctx.translate(-60, 0)
    rounded(ctx, -60, -380, 120, 380, 55); ctx.set_source_rgb(0.92, 0.88, 0.76); ctx.fill_preserve(); _o(ctx, 4)
    ctx.save(); rounded(ctx, -60, -380, 120, 380 * u, 55); ctx.clip()
    for k in range(18):
        y = -370 + k * 21
        ctx.move_to(-62, y); ctx.line_to(62, y + 12); ctx.set_source_rgba(0.6, 0.55, 0.45, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ctx.restore()


def canopic_jar(ctx, x, ground, s=1.0, head="humano"):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.curve_to(-60, -60, -50, -120, -40, -130); ctx.line_to(40, -130); ctx.curve_to(50, -120, 60, -60, 40, 0); ctx.close_path()
    ctx.set_source_rgb(0.92, 0.88, 0.78); ctx.fill_preserve(); _o(ctx, 4)
    hiero_row(ctx, -26, -90, 56, 26, seed=len(head))
    col = {"humano": (0.95, 0.85, 0.70), "babuino": (0.7, 0.6, 0.5), "chacal": (0.25, 0.22, 0.2), "halcon": (0.6, 0.45, 0.3)}[head]
    ctx.arc(0, -160, 36, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    if head == "chacal":
        for d in (-1, 1):
            ctx.move_to(d * 14, -190); ctx.line_to(d * 24, -230); ctx.line_to(d * 32, -186); ctx.close_path(); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def hook(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 120); ctx.line_to(0, -60); ctx.curve_to(0, -100, 40, -100, 40, -70)
    ctx.set_source_rgb(0.6, 0.6, 0.65); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def heart(ctx, x, y, s=1.0, col=(0.80, 0.15, 0.20)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 30); ctx.curve_to(-60, -10, -40, -60, 0, -30); ctx.curve_to(40, -60, 60, -10, 0, 30); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def feather(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 40); ctx.curve_to(-30, 0, -24, -50, 6, -70); ctx.curve_to(26, -40, 22, 10, 0, 40); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.98, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(0, 50); ctx.curve_to(2, 0, 4, -40, 6, -66); _o(ctx, 2)
    ctx.restore()


def scale_balance(ctx, x, ground, s=1.0, tilt=0.0, left=None, right=None):
    """Balanza del juicio: left/right son funciones (ctx, x, y) para dibujar lo que se pesa."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-14, -380, 28, 380); ctx.set_source_rgb(*GOLD_E); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -90, -30, 180, 30, 8); ctx.fill_preserve(); _o(ctx, 4)
    ctx.save(); ctx.translate(0, -380); ctx.rotate(tilt)
    ctx.move_to(-230, 0); ctx.line_to(230, 0); ctx.set_source_rgb(*GOLD_E); ctx.set_line_width(16); ctx.stroke()
    pans = []
    for d in (-1, 1):
        px = d * 220
        wx, wy = px * math.cos(tilt), px * math.sin(tilt)
        pans.append((d, px))
    ctx.restore()
    for d in (-1, 1):
        px = d * 220
        bx, by = px * math.cos(tilt), -380 + px * math.sin(tilt)
        for k in (-1, 1):
            ctx.move_to(bx, by); ctx.line_to(bx + k * 70, by + 160); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.move_to(bx - 90, by + 160); ctx.curve_to(bx - 60, by + 200, bx + 60, by + 200, bx + 90, by + 160); ctx.close_path()
        ctx.set_source_rgb(*GOLD_E); ctx.fill_preserve(); _o(ctx, 4)
        fn = left if d < 0 else right
        if fn:
            fn(ctx, bx, by + 140)
    ctx.restore()


def ammit(ctx, x, ground, s=1.0, lt=0.0, facing=-1, jaw=0.0):
    """Ammit, la devoradora: cabeza de cocodrilo, melena de león, patas de hipopótamo."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    _ell(ctx, -60, -150, 160, 90); ctx.set_source_rgb(0.75, 0.55, 0.40); ctx.fill_preserve(); _o(ctx, 4)
    for d in (-140, -40, 40):
        ctx.rectangle(d - 22, -110, 44, 110); ctx.set_source_rgb(0.55, 0.50, 0.58); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(10):
        a = -math.pi / 2 + (k - 4.5) * 0.3
        ctx.move_to(90, -230); ctx.line_to(90 + math.cos(a) * 110, -230 + math.sin(a) * 110 + 20)
        ctx.set_source_rgb(0.85, 0.60, 0.20); ctx.set_line_width(22); ctx.set_line_cap(1); ctx.stroke()
    # cabeza de cocodrilo saliendo de la melena
    col = (0.35, 0.55, 0.30)
    ctx.save(); ctx.translate(90, -240)
    ctx.move_to(-40, -40); ctx.line_to(230, -20); ctx.line_to(230, 0); ctx.line_to(-40, 10); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.save(); ctx.translate(-20, 6); ctx.rotate(0.45 * jaw)
    ctx.move_to(0, 0); ctx.line_to(240, 0); ctx.line_to(240, 18); ctx.line_to(0, 34); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(8):
        ctx.move_to(30 + k * 26, 0); ctx.line_to(40 + k * 26, -14); ctx.line_to(50 + k * 26, 0); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    for k in range(8):
        ctx.move_to(-10 + k * 28, 0 + k * 0.1); ctx.line_to(0 + k * 28, 14); ctx.line_to(10 + k * 28, 0); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(10, -44, 14, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.2); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(14, -44, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    ctx.restore()


def protest_bubble(ctx, x, y, u, text="¡TENEMOS HAMBRE!", size=56):
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    pts = []
    n = 16
    for i in range(n):
        a = i / n * 2 * math.pi
        r = 1.0 if i % 2 == 0 else 0.82
        pts.append((math.cos(a) * 330 * r, math.sin(a) * 110 * r))
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, text, 0, 0, size, EGRED, "Inter Display", outline=0)
    ctx.restore()


def tools_down(ctx, x, ground, s=1.0):
    chisel(ctx, x - 40 * s, ground - 10 * s, s, 1.5)
    mallet(ctx, x + 50 * s, ground - 20 * s, s, 1.3)


# =============================================================================
# Decorados
# =============================================================================
def _sun(ctx, x, y, r=70, alpha=1.0):
    glow(ctx, x, y, r * 4, (1.0, 0.85, 0.4), 0.45 * alpha)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.88, 0.45, alpha); ctx.fill()


def _cliffs(ctx, base, col, col_d, seed=0, height=420):
    rnd = random.Random(seed)
    ctx.move_to(0, base)
    x = 0
    while x < W:
        x += rnd.uniform(90, 200)
        ctx.line_to(x, base - height * rnd.uniform(0.7, 1.0))
    ctx.line_to(W, base); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
    rnd = random.Random(seed + 1)
    for _ in range(14):
        xx = rnd.uniform(0, W)
        ctx.move_to(xx, base); ctx.line_to(xx + rnd.uniform(-30, 30), base - height * rnd.uniform(0.3, 0.7))
        ctx.set_source_rgba(*col_d, 0.6); ctx.set_line_width(6); ctx.stroke()


def mud_house(ctx, x, ground, w=260, h=200, col=MUD_L, door=True, window=True, roof_items=False):
    ctx.rectangle(x - w / 2, ground - h, w, h); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(x - w / 2 - 8, ground - h - 14, w + 16, 16); ctx.set_source_rgb(*lerp_col(col, MUD_D, 0.4)); ctx.fill_preserve(); _o(ctx, 3)
    for r in range(int(h / 30)):
        for c in range(int(w / 60)):
            if (r + c) % 3 == 0:
                ctx.rectangle(x - w / 2 + c * 60 + (r % 2) * 30 + 6, ground - h + r * 30 + 6, 40, 18)
                ctx.set_source_rgba(*MUD_D, 0.25); ctx.fill()
    if door:
        ctx.rectangle(x - 30, ground - 110, 60, 110); ctx.set_source_rgb(0.25, 0.17, 0.12); ctx.fill_preserve(); _o(ctx, 3)
    if window:
        ctx.rectangle(x + w / 2 - 70, ground - h + 30, 34, 22); ctx.set_source_rgb(0.2, 0.14, 0.10); ctx.fill_preserve(); _o(ctx, 2)
    if roof_items:
        ctx.rectangle(x - w / 2 + 20, ground - h - 50, 70, 36); ctx.set_source_rgb(0.85, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 2)


def deir_el_medina(ctx, lt, sun_y=200, dusk=0.0):
    top = lerp_col(SKY[0], (0.95, 0.55, 0.35), dusk)
    _grad(ctx, top, lerp_col(SKY[1], (0.98, 0.75, 0.50), dusk), 0, 1080)
    _sun(ctx, 1600, sun_y, 70)
    _cliffs(ctx, 760, CLIFF, CLIFF_D, 3, 520)
    _cliffs(ctx, 820, lerp_col(CLIFF, SAND, 0.3), CLIFF_D, 9, 260)
    ctx.rectangle(0, 820, W, 260); ctx.set_source_rgb(*SAND); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*SAND_D); ctx.fill()
    ctx.rectangle(60, 640, 1800, 40); ctx.set_source_rgb(*MUD); ctx.fill_preserve(); _o(ctx, 3)  # muralla
    for i, (x, w, h) in enumerate(((220, 240, 210), (480, 220, 240), (720, 260, 200), (1180, 240, 230),
                                    (1440, 260, 210), (1700, 220, 240))):
        mud_house(ctx, x, 880, w, h, lerp_col(MUD_L, MUD, (i % 3) / 3), True, True, i % 2 == 0)


def house_interior(ctx, lt, night=0.0):
    _grad(ctx, lerp_col(MUD_L, (0.2, 0.15, 0.2), night), lerp_col(MUD, (0.15, 0.1, 0.12), night), 0, 860)
    for r in range(28):
        for c in range(16):
            if (r * 7 + c * 3) % 5 == 0:
                ctx.rectangle(c * 125 + (r % 2) * 60, r * 31, 100, 22); ctx.set_source_rgba(*MUD_D, 0.18); ctx.fill()
    ctx.rectangle(1420, 120, 160, 70); ctx.set_source_rgb(*lerp_col((1.0, 0.95, 0.80), (0.1, 0.1, 0.2), night)); ctx.fill_preserve(); _o(ctx, 4)
    glow(ctx, 1500, 155, 260, (1.0, 0.92, 0.70), 0.4 * (1 - night))
    rounded(ctx, 300, 260, 160, 230, 80); ctx.set_source_rgb(*MUD_D); ctx.fill_preserve(); _o(ctx, 4)   # hornacina
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(*lerp_col(SAND_D, (0.2, 0.15, 0.12), night)); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)
    for k in range(9):                                       # escalera a la azotea
        ctx.move_to(1700, 860 - k * 80); ctx.line_to(1820, 860 - k * 80); _o(ctx, 6)
    ctx.move_to(1700, 860); ctx.line_to(1700, 140); ctx.move_to(1820, 860); ctx.line_to(1820, 140); _o(ctx, 8)


def rooftop_night(ctx, lt):
    _grad(ctx, (0.05, 0.07, 0.18), (0.18, 0.15, 0.30), 0, 1080)
    rnd = random.Random(1)
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 600)
        a = 0.5 + 0.5 * math.sin(lt * 2 + x)
        ctx.arc(x, y, rnd.uniform(1, 3), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, a); ctx.fill()
    ctx.arc(300, 160, 50, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.85); ctx.fill()
    _cliffs(ctx, 760, (0.25, 0.20, 0.30), (0.15, 0.12, 0.2), 3, 400)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.32, 0.25, 0.25); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def mountain_path(ctx, lt, sun_y=300):
    _grad(ctx, SKY[0], SKY[1], 0, 1080)
    _sun(ctx, 300, sun_y, 60)
    _cliffs(ctx, 900, CLIFF, CLIFF_D, 21, 700)
    ctx.move_to(0, 1080); ctx.curve_to(500, 900, 900, 980, 1300, 760); ctx.curve_to(1500, 650, 1700, 640, 1920, 560)
    ctx.line_to(1920, 700); ctx.curve_to(1700, 760, 1500, 790, 1350, 880); ctx.curve_to(1000, 1080, 600, 1040, 300, 1080)
    ctx.close_path(); ctx.set_source_rgb(*SAND); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 1000, W, 80); ctx.set_source_rgb(*SAND_D); ctx.fill()


def valley_kings(ctx, lt):
    _grad(ctx, SKY[0], SKY[1], 0, 1080)
    _sun(ctx, 1650, 160, 60)
    _cliffs(ctx, 860, CLIFF, CLIFF_D, 31, 760)
    ctx.move_to(1000, 860); ctx.line_to(1000, 600); ctx.line_to(1200, 600); ctx.line_to(1200, 860); ctx.close_path()
    ctx.set_source_rgb(0.12, 0.08, 0.06); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(980, 580, 240, 26); ctx.set_source_rgb(*CLIFF_D); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):                                       # cabañas de piedra
        x = 280 + k * 200
        ctx.move_to(x - 80, 880); ctx.line_to(x - 70, 790); ctx.line_to(x + 70, 790); ctx.line_to(x + 80, 880); ctx.close_path()
        ctx.set_source_rgb(0.75, 0.65, 0.50); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(*SAND); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 3)


def tomb_interior(ctx, lt, light=1.0, painted=1.0):
    ctx.set_source_rgb(0.07, 0.05, 0.04); ctx.paint()
    ctx.move_to(0, 120); ctx.line_to(W, 120); ctx.line_to(W, 880); ctx.line_to(0, 880); ctx.close_path()
    ctx.set_source_rgb(*lerp_col((0.30, 0.22, 0.15), (0.92, 0.84, 0.66), light * 0.85)); ctx.fill()
    if painted > 0:
        ctx.save(); ctx.rectangle(0, 120, W * painted, 760); ctx.clip()
        for row in range(3):
            hiero_row(ctx, 120, 170 + row * 70, 1680, 52, seed=row * 5 + 1, col=lerp_col(INK, (0.3, 0.2, 0.15), 1 - light))
        ctx.rectangle(0, 400, W, 14); ctx.set_source_rgb(*LAPIS); ctx.fill()
        ctx.rectangle(0, 420, W, 10); ctx.set_source_rgb(*EGRED); ctx.fill()
        for k in range(4):                                   # figuras de dioses
            x = 260 + k * 460
            ctx.arc(x, 520, 36, 0, 2 * math.pi); ctx.set_source_rgb(*(GOLD_E, TURQ, EGRED, LAPIS)[k]); ctx.fill_preserve(); _o(ctx, 3)
            ctx.move_to(x, 556); ctx.line_to(x, 720); ctx.move_to(x - 50, 620); ctx.line_to(x + 50, 600); _o(ctx, 8)
            ctx.move_to(x - 40, 720); ctx.line_to(x, 690); ctx.line_to(x + 40, 720); ctx.close_path(); ctx.set_source_rgb(*LINEN); ctx.fill_preserve(); _o(ctx, 3)
        ctx.restore()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*lerp_col((0.18, 0.12, 0.08), (0.72, 0.58, 0.40), light)); ctx.fill()
    ctx.move_to(0, 880); ctx.line_to(W, 880); _o(ctx, 4)
    g_alpha = 0.6 * (1 - light)
    if g_alpha > 0:
        ctx.set_source_rgba(0, 0, 0, g_alpha); ctx.paint()


def nile(ctx, lt):
    _grad(ctx, SKY[0], SKY[1], 0, 1080)
    _sun(ctx, 1500, 180, 60)
    ctx.rectangle(0, 520, W, 120); ctx.set_source_rgb(0.55, 0.70, 0.35); ctx.fill()
    for k in range(10):                                      # palmeras al fondo
        x = 80 + k * 200
        ctx.move_to(x, 560); ctx.curve_to(x + 10, 480, x - 10, 430, x + 6, 380); ctx.set_source_rgb(0.5, 0.35, 0.2); ctx.set_line_width(10); ctx.stroke()
        for a in range(6):
            ang = -math.pi / 2 + (a - 2.5) * 0.5
            ctx.move_to(x + 6, 380); ctx.curve_to(x + 6 + math.cos(ang) * 40, 380 + math.sin(ang) * 40, x + 6 + math.cos(ang) * 80, 380 + math.sin(ang) * 30 + 30, x + 6 + math.cos(ang) * 100, 410)
            ctx.set_source_rgb(0.25, 0.55, 0.25); ctx.set_line_width(8); ctx.stroke()
    ctx.rectangle(0, 620, W, 300); ctx.set_source_rgb(*NILE); ctx.fill()
    for k in range(14):
        y = 650 + k * 20
        x0 = (lt * 40 + k * 137) % W
        ctx.move_to(x0, y); ctx.line_to(x0 + 80, y); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.62, 0.50, 0.32); ctx.fill()
    for k in range(16):                                      # papiros
        x = k * 125 + 20
        ctx.move_to(x, 920); ctx.line_to(x + 10, 780); ctx.set_source_rgb(0.30, 0.55, 0.25); ctx.set_line_width(6); ctx.stroke()
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.35
            ctx.move_to(x + 10, 780); ctx.line_to(x + 10 + math.cos(ang) * 40, 780 + math.sin(ang) * 40); ctx.set_line_width(3); ctx.stroke()


def temple(ctx, lt, crowd=False):
    _grad(ctx, SKY[0], SKY[1], 0, 1080)
    _sun(ctx, 300, 180, 60)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(*SAND); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 3)
    ctx.move_to(500, 860); ctx.line_to(560, 240); ctx.line_to(1360, 240); ctx.line_to(1420, 860); ctx.close_path()
    ctx.set_source_rgb(0.90, 0.78, 0.58); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(6):
        x = 640 + k * 128
        ctx.rectangle(x - 34, 330, 68, 530); ctx.set_source_rgb(0.95, 0.85, 0.65); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(x - 46, 310, 92, 30); ctx.set_source_rgb(*TURQ); ctx.fill_preserve(); _o(ctx, 3)
        hiero_row(ctx, x - 26, 400, 52, 36, seed=k)
    ctx.rectangle(540, 240, 840, 60); ctx.set_source_rgb(*LAPIS); ctx.fill_preserve(); _o(ctx, 3)
    hiero_row(ctx, 600, 250, 720, 40, seed=12, col=GOLD_E)


def storehouse(ctx, lt, empty=0.0):
    _grad(ctx, (0.75, 0.62, 0.45), (0.62, 0.48, 0.33), 0, 860)
    for k in range(5):                                       # silos con forma de cúpula
        x = 260 + k * 350
        ctx.move_to(x - 120, 860); ctx.line_to(x - 120, 520); ctx.curve_to(x - 120, 360, x + 120, 360, x + 120, 520); ctx.line_to(x + 120, 860); ctx.close_path()
        ctx.set_source_rgb(*MUD_L); ctx.fill_preserve(); _o(ctx, 4)
        lvl = (1 - empty) * (0.4 + 0.15 * (k % 3))
        if lvl > 0:
            ctx.rectangle(x - 116, 860 - 340 * lvl, 232, 340 * lvl); ctx.set_source_rgb(0.92, 0.80, 0.45); ctx.fill()
        ctx.rectangle(x - 30, 560, 60, 50); ctx.set_source_rgb(0.25, 0.17, 0.12); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(*SAND_D); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def embalming(ctx, lt):
    _grad(ctx, (0.50, 0.38, 0.28), (0.35, 0.26, 0.18), 0, 860)
    for k in range(6):
        x = 160 + k * 320
        ctx.rectangle(x - 40, 120, 80, 740); ctx.set_source_rgb(0.62, 0.48, 0.35); ctx.fill_preserve(); _o(ctx, 3)
    oil_lamp(ctx, 360, 560, 1.0, lt)
    oil_lamp(ctx, 1600, 560, 1.0, lt + 1)
    rounded(ctx, 640, 640, 640, 70, 14); ctx.set_source_rgb(0.75, 0.62, 0.45); ctx.fill_preserve(); _o(ctx, 4)
    for x in (680, 1240):
        ctx.rectangle(x - 15, 710, 30, 150); ctx.set_source_rgb(0.6, 0.48, 0.34); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.40, 0.30, 0.22); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def judgement_hall(ctx, lt):
    _grad(ctx, (0.18, 0.12, 0.25), (0.40, 0.25, 0.20), 0, 860)
    glow(ctx, 960, 400, 800, GOLD_E, 0.25)
    for k in range(8):
        x = 120 + k * 240
        ctx.rectangle(x - 40, 100, 80, 760); ctx.set_source_rgb(0.55, 0.40, 0.30); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(x - 52, 90, 104, 26); ctx.set_source_rgb(*GOLD_E); ctx.fill_preserve(); _o(ctx, 2)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.30, 0.22, 0.20); ctx.fill()
    for k in range(20):
        ctx.rectangle(k * 100, 860, 50, 220); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def strike_chip(ctx, x, y, u):
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -330, -60, 660, 120, 24); ctx.set_source_rgb(*EGRED); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, "1.ª HUELGA DE LA HISTORIA", 0, 2, 44, (1, 1, 1), "Inter Display", outline=0)
    ctx.restore()


def jager_kohl(ctx, jp):
    """Raya de kohl adaptada a la cara de Jager (ojos más grandes y separados)."""
    from .rig import world_joints
    jj = world_joints(jp)
    hx, hy = jj["head"]
    R = 40 * jp.scale
    side = 0.30 if jp.facing else 0.0
    fx = side + jp.look_x * 0.10
    fy = jp.look_y * 0.08
    sep = 0.30 if not jp.facing else 0.24
    mirror = -1 if jp.facing == -1 else 1
    ctx.set_source_rgb(*INK); ctx.set_line_cap(1)
    for sx in (-sep, sep):
        cx, cy = hx + mirror * (sx + fx) * R, hy + (0.02 + fy) * R
        d = (1 if sx > 0 else -1) * mirror
        ctx.move_to(cx - d * 0.10 * R, cy + 0.13 * R); ctx.curve_to(cx, cy + 0.17 * R, cx + d * 0.08 * R, cy + 0.15 * R, cx + d * 0.15 * R, cy + 0.05 * R)
        ctx.line_to(cx + d * 0.30 * R, cy - 0.06 * R)
        ctx.set_line_width(max(2.5, 0.055 * R)); ctx.stroke()
