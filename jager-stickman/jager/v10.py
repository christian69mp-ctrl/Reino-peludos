"""Objetos y decorados del vídeo 10 (Los 10 trabajos más asquerosos de la historia)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
BRICK = (0.58, 0.30, 0.22)
POO = (0.42, 0.28, 0.14)
PEE = (0.95, 0.85, 0.30)
SLIME = (0.45, 0.55, 0.25)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: puesto del ranking + asquerómetro
# =============================================================================
def rank_chip(ctx, x, y, n):
    rounded(ctx, x - 150, y - 46, 300, 92, 46); ctx.set_source_rgba(0.10, 0.08, 0.05, 0.9); ctx.fill()
    ctx.arc(x - 100, y, 30, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "Nº", x - 100, y + 10, 26, INK, "Inter Display", outline=0)
    text_center(ctx, f"{n} / 10" if n else "TOP 10", x + 30, y + 16, 44, (1, 1, 1), "Inter Display", outline=0)


def asco_meter(ctx, x, y, w, u, lt=0.0, label="ASQUERÓMETRO", col_hi=None):
    """Asquerómetro: verde → marrón; carita que cambia."""
    u = max(0.0, min(1.0, u))
    rounded(ctx, x, y, w, 56, 28); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
    if u > 0:
        col = lerp_col((0.55, 0.85, 0.35), col_hi or POO, u)
        rounded(ctx, x + 6, y + 6, max(44, (w - 12) * u), 44, 22); ctx.set_source_rgb(*col); ctx.fill()
        for k in range(int(6 * u)):                           # burbujas
            bx = x + 30 + ((k * 53 + lt * 40) % max(1, (w - 60) * u))
            ctx.arc(bx, y + 28 + 6 * math.sin(lt * 3 + k), 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    text_center(ctx, f"{label} {int(round(u * 100))} %", x + w / 2, y + 38, 26, (1, 1, 1), "Inter Display", outline=4)
    fx, fy = x - 36, y + 28
    ctx.arc(fx, fy, 30, 0, 2 * math.pi); ctx.set_source_rgb(*lerp_col((1.0, 0.85, 0.3), (0.55, 0.75, 0.30), u)); ctx.fill_preserve(); _o(ctx, 3)
    for sgn in (-1, 1):
        ctx.arc(fx + sgn * 10, fy - 6, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if u < 0.4:
        ctx.arc(fx, fy + 2, 13, 0.15 * math.pi, 0.85 * math.pi); _o(ctx, 3)
    else:
        ctx.move_to(fx - 12, fy + 14); ctx.curve_to(fx - 4, fy + 4, fx + 4, fy + 20, fx + 12, fy + 10); _o(ctx, 3)
        if u > 0.75:
            ctx.move_to(fx + 2, fy + 12); ctx.line_to(fx + 8, fy + 26); ctx.set_source_rgb(0.95, 0.4, 0.5); ctx.set_line_width(6); ctx.stroke()


def rank_badge(ctx, x, y, n, u, s=1.0):
    """Gran medalla con el número del ranking."""
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u)) * s
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    for i in range(16):
        a = i * math.pi / 8
        ctx.move_to(0, 0); ctx.arc(0, 0, 210, a - 0.12, a + 0.12); ctx.close_path()
        ctx.set_source_rgba(1, 0.85, 0.3, 0.35); ctx.fill()
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 8)
    ctx.arc(0, 0, 122, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.70, 0.15); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "Nº", 0, -50, 50, INK, "Inter Display", outline=0)
    text_center(ctx, str(n), 0, 70, 150, INK, "Inter Display", outline=0)
    ctx.restore()


def stink(ctx, x, y, lt, n=3, col=(0.45, 0.65, 0.25), h=120):
    for k in range(n):
        u = (lt * 0.7 + k / n) % 1
        sx = x + (k - (n - 1) / 2) * 40
        ctx.move_to(sx, y - h * u)
        ctx.curve_to(sx - 20, y - 20 - h * u, sx + 20, y - 40 - h * u, sx, y - 60 - h * u)
        ctx.set_source_rgba(*col, 0.8 * (1 - u)); ctx.set_line_width(6); ctx.stroke()


def flies(ctx, x, y, lt, n=5, r=60):
    for k in range(n):
        a = lt * (3 + k) + k * 1.3
        px, py = x + math.cos(a) * r * (0.6 + 0.4 * math.sin(k)), y + math.sin(a * 1.3) * r * 0.5
        ctx.arc(px, py, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(px - 4, py - 5, 4, 0, 2 * math.pi); ctx.arc(px + 4, py - 5, 4, 0, 2 * math.pi)
        ctx.set_source_rgba(0.8, 0.9, 1, 0.7); ctx.fill()


# =============================================================================
# Objetos
# =============================================================================
def leech(ctx, x, y, s=1.0, lt=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang + 0.2 * math.sin(lt * 3 + x)); ctx.scale(s, s)
    ctx.move_to(-40, 0)
    for k in range(9):
        xx = -40 + k * 10
        ctx.line_to(xx, 4 * math.sin(lt * 6 + k))
    ctx.set_source_rgb(0.20, 0.18, 0.12); ctx.set_line_width(22); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(-38, -4); ctx.line_to(38, -4); ctx.set_source_rgba(0.7, 0.55, 0.2, 0.6); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def jar(ctx, x, y, s=1.0, content=None, label=None, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -60, -90, 120, 180, 26); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.55); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -50, -110, 100, 28, 8); ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    if content == "leeches":
        rounded(ctx, -54, -20, 108, 105, 20); ctx.set_source_rgba(0.45, 0.6, 0.45, 0.6); ctx.fill()
        for k in range(4):
            leech(ctx, -10 + (k % 2) * 20, 10 + k * 18, 0.45, lt + k, 0.4 * (k % 2))
    elif content == "pee":
        rounded(ctx, -54, -30, 108, 115, 20); ctx.set_source_rgba(*PEE, 0.85); ctx.fill()
    if label:
        rounded(ctx, -50, -10, 100, 40, 6); ctx.set_source_rgb(1, 0.97, 0.85); ctx.fill_preserve(); _o(ctx, 2)
        text_center(ctx, label, 0, 18, 22, INK, "Inter Display", outline=0)
    ctx.restore()


def poo(ctx, x, y, s=1.0, lt=0.0, stinky=True, col=POO):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for r, yy in ((40, 0), (30, -32), (18, -58)):
        _ell(ctx, 0, yy, r, r * 0.55); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(0, -66); ctx.curve_to(6, -80, 14, -78, 10, -88); _o(ctx, 4)
    ctx.restore()
    if stinky:
        stink(ctx, x, y - 70 * s, lt, 3, (0.45, 0.65, 0.25), 80 * s)


def bucket(ctx, x, y, s=1.0, fill=POO):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -70); ctx.line_to(60, -70); ctx.line_to(48, 60); ctx.line_to(-48, 60); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve(); _o(ctx, 4)
    for yy in (-30, 20):
        ctx.move_to(-58, yy); ctx.line_to(58, yy); _o(ctx, 3)
    _ell(ctx, 0, -70, 60, 12); ctx.set_source_rgb(*fill); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -70, 70, math.pi * 1.05, math.pi * 1.95); _o(ctx, 4)
    ctx.restore()


def leather(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-120, -60); ctx.curve_to(-60, -90, 60, -90, 120, -60); ctx.line_to(140, 0); ctx.line_to(110, 70)
    ctx.curve_to(40, 50, -40, 50, -110, 70); ctx.line_to(-140, 0); ctx.close_path()
    ctx.set_source_rgb(0.72, 0.50, 0.30); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def old_book(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.08)
    rounded(ctx, -90, -120, 180, 240, 10); ctx.set_source_rgb(0.50, 0.30, 0.18); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-70, -100, 140, 30); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.restore()


def rat(ctx, x, y, s=1.0, lt=0.0, facing=1, col=(0.45, 0.42, 0.40)):
    ctx.save(); ctx.translate(x, y + 3 * math.sin(lt * 12 + x)); ctx.scale(s * facing, s)
    _ell(ctx, 0, 0, 55, 30); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-50, -10); ctx.line_to(-90, 4); ctx.line_to(-48, 18); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(-42, -24, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.65, 0.65); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(-64, -2, 4, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.1, 0.1); ctx.fill()
    ctx.move_to(52, 4); ctx.curve_to(100, -10, 110, 40, 150, 20 + 10 * math.sin(lt * 5)); ctx.set_source_rgb(0.85, 0.6, 0.6)
    ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def rat_belt(ctx, jp):
    """Cinturón con ratas de hierro (Jack Black)."""
    from .rig import world_joints
    jj = world_joints(jp)
    hx, hy = jj["hip"]
    k = jp.scale / 1.9
    ctx.move_to(hx - 60 * k, hy - 8 * k); ctx.line_to(hx + 60 * k, hy - 8 * k)
    ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.set_line_width(18 * k); ctx.stroke()
    for i in (-1, 0, 1):
        _ell(ctx, hx + i * 36 * k, hy - 8 * k, 14 * k, 8 * k); ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill()


def ferret(ctx, x, y, s=1.0, lt=0.0, facing=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing, s)
    ctx.move_to(-80, 0); ctx.curve_to(-40, -30 + 8 * math.sin(lt * 6), 40, -30, 80, 0); ctx.set_source_rgb(0.95, 0.90, 0.80)
    ctx.set_line_width(36); ctx.set_line_cap(1); ctx.stroke()
    _ell(ctx, 90, -6, 24, 18); ctx.set_source_rgb(0.95, 0.90, 0.80); ctx.fill_preserve(); _o(ctx, 2)
    _ell(ctx, 96, -10, 12, 6); ctx.set_source_rgb(0.3, 0.25, 0.2); ctx.fill()
    ctx.restore()


def tub_pee(ctx, x, ground, s=1.0, lt=0.0, splash=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-200, -200); ctx.line_to(200, -200); ctx.line_to(170, 0); ctx.line_to(-170, 0); ctx.close_path()
    ctx.set_source_rgb(0.60, 0.42, 0.26); ctx.fill_preserve(); _o(ctx, 5)
    for yy in (-150, -60):
        ctx.move_to(-195, yy); ctx.line_to(195, yy); ctx.set_source_rgb(0.35, 0.35, 0.38); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-196, -190)
    for k in range(9):
        ctx.line_to(-196 + k * 49, -190 + 6 * math.sin(lt * 4 + k))
    ctx.line_to(196, -170); ctx.line_to(-196, -170); ctx.close_path(); ctx.set_source_rgb(*PEE); ctx.fill()
    ctx.restore()
    if splash > 0:
        rnd = random.Random(int(lt * 6))
        for _ in range(10):
            a = rnd.uniform(-2.6, -0.5)
            r = rnd.uniform(60, 180) * splash
            ctx.arc(x + math.cos(a) * r, ground - 200 * s + math.sin(a) * r, rnd.uniform(5, 10), 0, 2 * math.pi)
            ctx.set_source_rgba(*PEE, 0.9); ctx.fill()


def amphora(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-20, -120); ctx.curve_to(-90, -80, -90, 60, 0, 110); ctx.curve_to(90, 60, 90, -80, 20, -120); ctx.close_path()
    ctx.set_source_rgb(0.80, 0.50, 0.30); ctx.fill_preserve(); _o(ctx, 4)
    for sgn in (-1, 1):
        ctx.arc(sgn * 40, -90, 22, 0, 2 * math.pi); _o(ctx, 6)
    ctx.restore()


def coin(ctx, x, y, r=40, text="$"):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(x, y, r * 0.75, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()
    text_center(ctx, text, x, y + r * 0.35, r, (0.6, 0.45, 0.1), "Inter Display", outline=0)


def king(ctx, x, ground, lt=0.0, s=1.6, facing=1, expr="feliz", name=None):
    """Rey Tudor: muy ancho, barba pelirroja, corona y capa."""
    from .extras import draw_extra
    from .poses import pose as _pose
    from .rig import Pose, world_joints
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr)
    if name:
        p = _pose(name, p, expr=expr)
    jj = world_joints(p)
    nx, ny = jj["neck"]
    hx, hy = jj["hip"]
    k = s / 1.9
    ctx.move_to(nx - 130 * k, ny + 20 * k); ctx.line_to(nx + 130 * k, ny + 20 * k); ctx.line_to(hx + 150 * k, hy + 160 * k)
    ctx.line_to(hx - 150 * k, hy + 160 * k); ctx.close_path(); ctx.set_source_rgb(0.65, 0.10, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    draw_extra(ctx, p, "amo", fat=1.8)
    r = 40 * s
    ctx.move_to(hx - 90 * k, hy - 20 * k); ctx.line_to(hx + 90 * k, hy - 20 * k); ctx.set_source_rgb(*GOLD); ctx.set_line_width(12 * k); ctx.stroke()
    ctx.move_to(jj["head"][0] - r * 0.8, jj["head"][1] + r * 0.3)
    ctx.curve_to(jj["head"][0] - r * 0.7, jj["head"][1] + r * 1.3, jj["head"][0] + r * 0.7, jj["head"][1] + r * 1.3,
                 jj["head"][0] + r * 0.8, jj["head"][1] + r * 0.3)
    ctx.curve_to(jj["head"][0] + r * 0.3, jj["head"][1] + r * 0.75, jj["head"][0] - r * 0.3, jj["head"][1] + r * 0.75,
                 jj["head"][0] - r * 0.8, jj["head"][1] + r * 0.3)
    ctx.set_source_rgb(0.80, 0.40, 0.15); ctx.fill_preserve(); _o(ctx, 2.5)
    cx, cy = jj["head"][0], jj["head"][1] - r * 0.95
    ctx.move_to(cx - r * 0.6, cy + r * 0.2); ctx.line_to(cx - r * 0.6, cy - r * 0.3); ctx.line_to(cx - r * 0.3, cy - r * 0.05)
    ctx.line_to(cx, cy - r * 0.4); ctx.line_to(cx + r * 0.3, cy - r * 0.05); ctx.line_to(cx + r * 0.6, cy - r * 0.3)
    ctx.line_to(cx + r * 0.6, cy + r * 0.2); ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 3)
    return p


def close_stool(ctx, x, ground, s=1.0):
    """El retrete del rey: caja forrada de terciopelo."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -140, -220, 280, 220, 16); ctx.set_source_rgb(0.25, 0.10, 0.40); ctx.fill_preserve(); _o(ctx, 5)
    for xx in range(-120, 140, 40):
        ctx.arc(xx, -200, 6, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    rounded(ctx, -150, -250, 300, 40, 12); ctx.set_source_rgb(0.65, 0.10, 0.15); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 0, -230, 70, 12); ctx.set_source_rgb(0.15, 0.05, 0.10); ctx.fill()
    ctx.restore()


def lantern(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -26, -40, 52, 70, 8); ctx.set_source_rgba(1, 0.85, 0.4, 0.9); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-20, -50); ctx.curve_to(-20, -80, 20, -80, 20, -50); _o(ctx, 4)
    ctx.restore()
    glow(ctx, x, y, 260 * s * (1 + 0.06 * math.sin(lt * 11)), (1, 0.8, 0.4), 0.45)


def spoon(ctx, x, y, s=1.0, ang=0.4):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(40, 0); ctx.set_source_rgb(0.85, 0.85, 0.90); ctx.set_line_width(10); ctx.stroke()
    _ell(ctx, 60, 0, 26, 16); ctx.set_source_rgb(0.85, 0.85, 0.90); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def urine_flask(ctx, x, y, s=1.0, lt=0.0, level=0.7):
    """Matula: el frasco redondo de los médicos para mirar la orina."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 30, 80, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.5); ctx.fill()
    ctx.save(); ctx.arc(0, 30, 78, 0, 2 * math.pi); ctx.clip()
    ctx.rectangle(-90, 110 - 160 * level + 4 * math.sin(lt * 3), 180, 200); ctx.set_source_rgba(*PEE, 0.9); ctx.fill()
    ctx.restore()
    ctx.arc(0, 30, 80, 0, 2 * math.pi); _o(ctx, 4)
    ctx.rectangle(-18, -90, 36, 50); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.6); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def glucometer(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -60, -100, 120, 200, 24); ctx.set_source_rgb(0.30, 0.55, 0.85); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -42, -78, 84, 60, 8); ctx.set_source_rgb(0.85, 0.95, 0.85); ctx.fill()
    text_center(ctx, "98", 0, -36, 36, INK, "Inter Display", outline=0)
    ctx.restore()


def shovel(ctx, x, y, s=1.0, ang=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, -160); ctx.line_to(0, 60); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-40, 60); ctx.line_to(40, 60); ctx.line_to(30, 150); ctx.line_to(0, 170); ctx.line_to(-30, 150); ctx.close_path()
    ctx.set_source_rgb(0.6, 0.62, 0.65); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def tombstone(ctx, x, ground, s=1.0, text="RIP", tilt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.move_to(-70, 0); ctx.line_to(-70, -150); ctx.curve_to(-70, -220, 70, -220, 70, -150); ctx.line_to(70, 0); ctx.close_path()
    ctx.set_source_rgb(0.62, 0.62, 0.66); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, text, 0, -110, 40, (0.3, 0.3, 0.33), "Inter Display", outline=0)
    ctx.restore()


def mortsafe(ctx, x, ground, s=1.0):
    """Jaula de hierro sobre una tumba."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for k in range(9):
        xx = -160 + k * 40
        ctx.move_to(xx, 0); ctx.line_to(xx, -190); ctx.set_source_rgb(0.22, 0.22, 0.25); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(xx - 8, -190); ctx.line_to(xx, -215); ctx.line_to(xx + 8, -190); ctx.close_path(); ctx.fill()
    for yy in (-30, -170):
        ctx.move_to(-170, yy); ctx.line_to(170, yy); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def coffin(ctx, x, y, s=1.0, open_=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -150); ctx.line_to(60, -150); ctx.line_to(90, -60); ctx.line_to(60, 150); ctx.line_to(-60, 150); ctx.line_to(-90, -60)
    ctx.close_path(); ctx.set_source_rgb(0.40, 0.25, 0.15); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(0, -110); ctx.line_to(0, 0); ctx.move_to(-35, -70); ctx.line_to(35, -70); ctx.set_source_rgb(0.85, 0.75, 0.5); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def hook(ctx, x, y, s=1.0, ang=-0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-140, 0); ctx.line_to(80, 0); ctx.set_source_rgb(0.75, 0.62, 0.35); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(95, -12, 16, math.pi * 0.5, math.pi * 1.9); ctx.stroke()
    rounded(ctx, -170, -10, 40, 20, 6); ctx.set_source_rgb(0.45, 0.30, 0.18); ctx.fill()
    ctx.restore()


def canopic(ctx, x, ground, s=1.0, head="humano", col=(0.85, 0.75, 0.55)):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.curve_to(-60, -60, -50, -120, -40, -130); ctx.line_to(40, -130); ctx.curve_to(50, -120, 60, -60, 40, 0)
    ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for yy in (-90, -60, -30):
        ctx.move_to(-45, yy); ctx.line_to(45, yy); ctx.set_source_rgba(0.3, 0.5, 0.7, 0.8); ctx.set_line_width(3); ctx.stroke()
    _ell(ctx, 0, -158, 34, 30); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    if head == "chacal":
        for sgn in (-1, 1):
            ctx.move_to(sgn * 12, -180); ctx.line_to(sgn * 26, -215); ctx.line_to(sgn * 30, -175); ctx.close_path()
            ctx.set_source_rgb(0.15, 0.15, 0.15); ctx.fill()
    ctx.arc(10, -162, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def mummy_body(ctx, x, y, s=1.0, wrap=1.0):
    """Cuerpo tumbado en la mesa (de lado), vendado según wrap."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -260, -40, 480, 80, 40); ctx.set_source_rgb(0.85, 0.72, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(250, 0, 48, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.72, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(int(14 * wrap)):
        xx = -250 + k * 36
        ctx.move_to(xx, -40); ctx.line_to(xx + 22, 40); ctx.set_source_rgb(0.95, 0.92, 0.82); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def natron_pile(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-160, 0); ctx.curve_to(-120, -110, 120, -110, 160, 0); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.93, 0.86); ctx.fill_preserve(); _o(ctx, 3)
    rnd = random.Random(3)
    for _ in range(30):
        ctx.arc(rnd.uniform(-120, 120), rnd.uniform(-70, -5), 3, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.6, 0.55, 0.6); ctx.fill()
    ctx.restore()


def cesspit(ctx, x, ground, w=520, depth=260, level=0.6, lt=0.0):
    """Pozo negro visto en corte."""
    ctx.rectangle(x - w / 2 - 30, ground, w + 60, depth + 30); ctx.set_source_rgb(0.30, 0.22, 0.15); ctx.fill()
    ctx.rectangle(x - w / 2, ground, w, depth); ctx.set_source_rgb(0.12, 0.09, 0.06); ctx.fill()
    for yy in range(int(ground), int(ground + depth), 40):
        for xx in range(int(x - w / 2), int(x + w / 2), 80):
            ctx.rectangle(xx + (40 if (yy // 40) % 2 else 0), yy, 76, 36); ctx.set_source_rgba(0.5, 0.35, 0.25, 0.3); ctx.fill()
    top = ground + depth * (1 - level)
    ctx.move_to(x - w / 2, top)
    for k in range(13):
        ctx.line_to(x - w / 2 + k * w / 12, top + 6 * math.sin(lt * 2 + k))
    ctx.line_to(x + w / 2, ground + depth); ctx.line_to(x - w / 2, ground + depth); ctx.close_path()
    ctx.set_source_rgb(*POO); ctx.fill()
    for k in range(5):
        u = (lt * 0.5 + k / 5) % 1
        ctx.arc(x - w / 2 + 60 + k * (w - 120) / 4, top - 4, 8 * (1 - u) + 2, 0, 2 * math.pi)
        ctx.set_source_rgba(0.55, 0.45, 0.25, 1 - u); ctx.set_line_width(3); ctx.stroke()


def gas_cloud(ctx, x, y, lt, u=1.0):
    if u <= 0.01:
        return
    for k in range(6):
        a = k * 1.1 + lt * 0.4
        _ell(ctx, x + math.cos(a) * 80, y + math.sin(a) * 40, 90 * u, 60 * u)
        ctx.set_source_rgba(0.55, 0.75, 0.25, 0.18 * u); ctx.fill()


# =============================================================================
# Fondos
# =============================================================================
def charca(ctx, lt):
    _grad(ctx, (0.70, 0.82, 0.90), (0.88, 0.92, 0.88), 0, 520)
    ctx.rectangle(0, 480, W, 600); ctx.set_source_rgb(0.40, 0.55, 0.30); ctx.fill()
    for k in range(7):
        x = 100 + k * 300
        ctx.move_to(x, 520); ctx.line_to(x - 20, 380); ctx.move_to(x + 20, 520); ctx.line_to(x + 30, 360)
        ctx.set_source_rgb(0.30, 0.45, 0.20); ctx.set_line_width(8); ctx.stroke()
        _ell(ctx, x + 30, 370, 8, 30); ctx.set_source_rgb(0.45, 0.30, 0.15); ctx.fill()
    _ell(ctx, 1150, 840, 900, 220); ctx.set_source_rgb(0.30, 0.42, 0.30); ctx.fill_preserve(); _outline(ctx, 4)
    for k in range(6):
        _ell(ctx, 700 + k * 180, 820 + (k % 2) * 60, 70, 10); ctx.set_source_rgba(1, 1, 1, 0.15 + 0.1 * math.sin(lt + k)); ctx.fill()
    for k in range(4):
        _ell(ctx, 500 + k * 350, 780 + (k % 2) * 80, 50, 20); ctx.set_source_rgb(0.40, 0.60, 0.30); ctx.fill_preserve(); _outline(ctx, 2)


def calle_victoriana(ctx, lt, night=False, fog=0.4):
    sky = (0.20, 0.20, 0.28) if night else (0.68, 0.70, 0.72)
    _grad(ctx, sky, lerp_col(sky, (0.9, 0.9, 0.9), 0.3), 0, 700)
    for k in range(6):                                       # casas de ladrillo
        x = k * 340 - 40
        h = 520 + (k % 3) * 60
        ctx.rectangle(x, 880 - h, 320, h); ctx.set_source_rgb(*lerp_col(BRICK, (0.15, 0.1, 0.1), 0.5 if night else 0)); ctx.fill_preserve()
        _outline(ctx, 3)
        for wy in range(int(880 - h + 60), 760, 150):
            for wx in (x + 50, x + 190):
                ctx.rectangle(wx, wy, 80, 100)
                ctx.set_source_rgb(*((1.0, 0.85, 0.45) if night and (wx + wy) % 3 == 0 else (0.25, 0.28, 0.35))); ctx.fill_preserve(); _outline(ctx, 3)
        for cx in (x + 60, x + 240):
            ctx.rectangle(cx, 880 - h - 50, 30, 50); ctx.set_source_rgb(0.35, 0.20, 0.15); ctx.fill_preserve(); _outline(ctx, 2)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.40, 0.38, 0.36); ctx.fill()
    for k in range(0, W, 80):
        ctx.move_to(k, 880); ctx.line_to(k - 40, H); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()
    for lx in (320, 1500):                                   # farolas de gas
        ctx.move_to(lx, 880); ctx.line_to(lx, 560); _outline(ctx, 10)
        rounded(ctx, lx - 30, 500, 60, 70, 8); ctx.set_source_rgb(1, 0.9, 0.55) if night else ctx.set_source_rgb(0.85, 0.85, 0.75)
        ctx.fill_preserve(); _outline(ctx, 3)
        if night:
            glow(ctx, lx, 535, 300, (1, 0.85, 0.5), 0.4)
    if fog > 0:
        for k in range(5):
            _ell(ctx, (k * 500 + lt * 20) % (W + 600) - 300, 820 + (k % 2) * 60, 400, 70)
            ctx.set_source_rgba(0.9, 0.9, 0.85, 0.22 * fog); ctx.fill()


def curtiduria(ctx, lt):
    _grad(ctx, (0.55, 0.45, 0.35), (0.40, 0.32, 0.25), 0, 880)
    for k in range(0, W, 160):
        ctx.move_to(k, 0); ctx.line_to(k, 880); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(8); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.30, 0.24, 0.18); ctx.fill()
    for k, x in enumerate((1100, 1500)):
        _ell(ctx, x, 860, 170, 40); ctx.set_source_rgb(0.45, 0.32, 0.20); ctx.fill_preserve(); _outline(ctx, 4)
        _ell(ctx, x, 850, 150, 28); ctx.set_source_rgb(0.40, 0.30, 0.15); ctx.fill()
    ctx.move_to(900, 200); ctx.line_to(1800, 200); _outline(ctx, 6)
    for k in range(3):
        leather(ctx, 1000 + k * 300, 300, 0.8)


def fullonica(ctx, lt):
    """Taller de bataneros en Roma."""
    _grad(ctx, (0.95, 0.85, 0.68), (0.88, 0.75, 0.55), 0, 880)
    for x in (200, 700, 1200, 1700):
        ctx.rectangle(x - 40, 120, 80, 760); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.rectangle(x - 60, 100, 120, 30); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(0, 60, W, 50); ctx.set_source_rgb(0.75, 0.30, 0.20); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.70, 0.60, 0.48); ctx.fill()
    for k in range(4):
        ctx.move_to(900 + k * 220, 300); ctx.line_to(1000 + k * 220, 310); _outline(ctx, 3)
        rounded(ctx, 900 + k * 220, 310, 120, 180, 6); ctx.set_source_rgb(*((0.9, 0.9, 0.95), (0.75, 0.30, 0.25), (0.35, 0.45, 0.75), (0.9, 0.8, 0.5))[k])
        ctx.fill_preserve(); _outline(ctx, 3)


def palacio_tudor(ctx, lt):
    _grad(ctx, (0.45, 0.28, 0.20), (0.32, 0.20, 0.14), 0, 880)
    for k in range(0, W, 120):                               # paneles de madera
        rounded(ctx, k + 10, 120, 100, 680, 6); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.15, 0.18); ctx.fill()
    for k in range(0, W, 120):
        ctx.rectangle(k, 880, 60, 200); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    for x in (300, 1620):
        rounded(ctx, x - 110, 160, 220, 360, 10); ctx.set_source_rgb(0.65, 0.10, 0.15); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.move_to(x, 220); ctx.line_to(x - 40, 320); ctx.line_to(x, 420); ctx.line_to(x + 40, 320); ctx.close_path()
        ctx.set_source_rgb(*GOLD); ctx.fill()


def cloaca(ctx, lt, light_x=960):
    ctx.set_source_rgb(0.08, 0.07, 0.06); ctx.paint()
    ctx.save()
    ctx.move_to(0, 1080); ctx.line_to(0, 400); ctx.curve_to(0, -80, W, -80, W, 400); ctx.line_to(W, 1080); ctx.close_path(); ctx.clip()
    _grad(ctx, (0.40, 0.25, 0.18), (0.25, 0.16, 0.12), 0, H)
    for yy in range(0, 900, 50):
        for xx in range(0, W, 100):
            ctx.rectangle(xx + (50 if (yy // 50) % 2 else 0), yy, 96, 46); ctx.set_source_rgba(0.6, 0.35, 0.25, 0.25); ctx.fill()
    ctx.restore()
    ctx.move_to(0, 820)
    for k in range(25):
        ctx.line_to(k * 80, 820 + 8 * math.sin(lt * 2 + k * 0.7))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgb(0.25, 0.25, 0.12); ctx.fill()
    for k in range(6):
        x = (k * 340 + lt * 60) % (W + 100) - 50
        _ell(ctx, x, 860 + (k % 3) * 50, 30, 8); ctx.set_source_rgba(0.5, 0.45, 0.25, 0.7); ctx.fill()
    g = __import__("cairo").RadialGradient(light_x, 600, 100, light_x, 600, 1100)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
    ctx.set_source(g); ctx.paint()


def consulta(ctx, lt):
    """Gabinete de un médico antiguo."""
    _grad(ctx, (0.80, 0.72, 0.58), (0.68, 0.58, 0.45), 0, 880)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.45, 0.32, 0.22); ctx.fill()
    for k in range(4):                                       # estantería con frascos
        ctx.rectangle(1050, 220 + k * 140, 760, 16); ctx.set_source_rgb(0.45, 0.30, 0.18); ctx.fill()
        for j in range(6):
            col = ((0.95, 0.85, 0.3), (0.6, 0.85, 0.5), (0.85, 0.5, 0.3), (0.6, 0.7, 0.95))[(j + k) % 4]
            rounded(ctx, 1080 + j * 120, 150 + k * 140, 60, 70, 12); ctx.set_source_rgba(*col, 0.85); ctx.fill_preserve(); _outline(ctx, 2)
    rounded(ctx, 820, 700, 600, 30, 8); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); _outline(ctx, 3)
    for lx in (850, 1370):
        ctx.rectangle(lx, 730, 20, 150); ctx.set_source_rgb(0.40, 0.26, 0.16); ctx.fill()


def cementerio(ctx, lt):
    _grad(ctx, (0.06, 0.07, 0.15), (0.16, 0.16, 0.28), 0, 760)
    ctx.arc(1600, 180, 70, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.85); ctx.fill()
    glow(ctx, 1600, 180, 300, (0.8, 0.85, 1.0), 0.3)
    ctx.move_to(0, 760); ctx.curve_to(500, 700, 1400, 740, W, 700); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(0.14, 0.20, 0.14); ctx.fill()
    ctx.move_to(200, 760); ctx.line_to(200, 400); ctx.move_to(200, 520); ctx.line_to(120, 440); ctx.move_to(200, 480); ctx.line_to(290, 400)
    ctx.set_source_rgb(0.08, 0.08, 0.10); ctx.set_line_width(18); ctx.stroke()
    for k, x in enumerate((520, 1500, 1800)):
        tombstone(ctx, x, 780 + (k % 2) * 30, 0.8, "RIP", (-0.08, 0.05, 0.1)[k])
    for k in range(4):
        _ell(ctx, (k * 600 + lt * 30) % (W + 400) - 200, 820, 380, 50); ctx.set_source_rgba(0.8, 0.85, 0.95, 0.12); ctx.fill()


def taller_egipcio(ctx, lt):
    _grad(ctx, (0.85, 0.70, 0.45), (0.75, 0.58, 0.35), 0, 880)
    for x in (150, 1770):
        ctx.rectangle(x - 60, 100, 120, 780); ctx.set_source_rgb(0.90, 0.78, 0.55); ctx.fill_preserve(); _outline(ctx, 3)
        for yy in range(160, 820, 120):
            ctx.move_to(x - 60, yy); ctx.line_to(x + 60, yy); ctx.set_source_rgba(0.3, 0.5, 0.7, 0.7); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(0, 60, W, 50); ctx.set_source_rgb(0.25, 0.45, 0.65); ctx.fill_preserve(); _outline(ctx, 3)
    for k in range(10):                                      # jeroglíficos
        x = 350 + k * 130
        ctx.arc(x, 200, 20, 0, 2 * math.pi) if k % 3 == 0 else ctx.rectangle(x - 18, 182, 36, 36)
        ctx.set_source_rgba(0.45, 0.30, 0.15, 0.5); ctx.fill()
        ctx.move_to(x - 20, 270); ctx.line_to(x + 20, 270); ctx.line_to(x, 240); ctx.close_path(); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.70, 0.55, 0.35); ctx.fill()
    rounded(ctx, 760, 700, 900, 40, 6); ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve(); _outline(ctx, 4)
    for lx in (800, 1580):
        ctx.rectangle(lx, 740, 30, 140); ctx.set_source_rgb(0.40, 0.28, 0.18); ctx.fill()


def calle_tudor_noche(ctx, lt):
    _grad(ctx, (0.05, 0.06, 0.14), (0.14, 0.14, 0.26), 0, 700)
    rnd = random.Random(9)
    for _ in range(60):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 400), rnd.uniform(1, 2.2), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.arc(300, 150, 50, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.85); ctx.fill()
    for k in range(5):                                       # casas con entramado de madera
        x = k * 420 - 60
        h = 420 + (k % 2) * 80
        ctx.rectangle(x, 700 - h, 380, h); ctx.set_source_rgb(0.80, 0.76, 0.66); ctx.fill_preserve(); _outline(ctx, 3)
        for bx in range(int(x), int(x + 380), 95):
            ctx.move_to(bx, 700 - h); ctx.line_to(bx, 700); ctx.set_source_rgb(0.25, 0.16, 0.10); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(x, 700 - h / 2); ctx.line_to(x + 380, 700 - h / 2); ctx.stroke()
        ctx.move_to(x - 20, 700 - h); ctx.line_to(x + 190, 700 - h - 140); ctx.line_to(x + 400, 700 - h); ctx.close_path()
        ctx.set_source_rgb(0.30, 0.20, 0.15); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.set_source_rgba(0.03, 0.03, 0.10, 0.35); ctx.paint()
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(0.22, 0.18, 0.14); ctx.fill()
