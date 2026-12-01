"""Objetos y decorados del vídeo 9 (¿Qué pasaría si no durmieras en 7 días?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
WOOD = (0.62, 0.44, 0.28)
WOOD_D = (0.45, 0.30, 0.18)
WALL = (0.80, 0.84, 0.92)
GREEN = (0.35, 0.85, 0.45)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: día y hora + batería
# =============================================================================
def day_chip(ctx, x, y, day, hour, hours_awake=None):
    rounded(ctx, x - 190, y - 46, 380, 92, 46); ctx.set_source_rgba(0.08, 0.08, 0.14, 0.9); ctx.fill()
    ctx.arc(x - 140, y, 26, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(x - 140, y); ctx.line_to(x - 140, y - 16); ctx.move_to(x - 140, y); ctx.line_to(x - 128, y + 6); _o(ctx, 3)
    text_center(ctx, f"{day} {hour}", x + 30, y + 16, 44, (1, 1, 1), "Inter Display", outline=0)
    if hours_awake is not None:
        rounded(ctx, x - 150, y + 56, 300, 50, 25); ctx.set_source_rgba(0.85, 0.15, 0.15, 0.9); ctx.fill()
        text_center(ctx, f"{hours_awake} H DESPIERTO", x, y + 92, 30, (1, 1, 1), "Inter Display", outline=0)


def battery(ctx, x, y, w, u, label="BATERÍA"):
    u = max(0.0, min(1.0, u))
    col = lerp_col((0.9, 0.2, 0.2), (0.35, 0.85, 0.45), min(1, u * 1.6))
    rounded(ctx, x, y, w, 56, 12); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
    rounded(ctx, x, y, w, 56, 12); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(x + w, y + 16, 12, 24); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if u > 0:
        rounded(ctx, x + 6, y + 6, (w - 12) * u, 44, 8); ctx.set_source_rgb(*col); ctx.fill()
    text_center(ctx, f"{label} {int(round(u * 100))} %", x + w / 2, y + 40, 28, (1, 1, 1), "Inter Display", outline=4)


def ojeras(ctx, jp, level=1.0):
    """Ojeras moradas bajo los ojos de Jager (0..1)."""
    if level <= 0:
        return
    from .rig import world_joints
    hx, hy = world_joints(jp)["head"]
    r = 40 * jp.scale
    for sgn in (-1, 1):
        ex, ey = hx + sgn * r * 0.33, hy + r * 0.14
        ctx.save(); ctx.translate(ex, ey); ctx.scale(1, 0.55)
        ctx.arc(0, 0, r * 0.22, 0.15 * math.pi, 0.85 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(0.45, 0.25, 0.55, 0.85 * level); ctx.set_line_width(r * 0.07 * (0.6 + level)); ctx.stroke()


def zzz(ctx, x, y, lt, n=3):
    for i in range(n):
        u = (lt * 0.6 + i / n) % 1
        text_center(ctx, "Z", x + 40 * u + i * 10, y - 120 * u, 40 + 30 * u, (0.6, 0.7, 1.0), "Inter Display", outline=5,
                    alpha=1 - u)


# =============================================================================
# Objetos
# =============================================================================
def alarm_clock(ctx, x, y, s=1.0, lt=0.0, ring=0.0):
    sh = 6 * math.sin(lt * 60) * ring
    ctx.save(); ctx.translate(x + sh, y); ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.arc(sgn * 50, -70, 26, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.2, 0.2); ctx.fill_preserve(); _o(ctx, 3)
        ctx.move_to(sgn * 40, 60); ctx.line_to(sgn * 55, 85); _o(ctx, 6)
    ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.25, 0.25); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, 0, 64, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(0, 0); ctx.line_to(0, -45); ctx.move_to(0, 0); ctx.line_to(30, 10); _o(ctx, 5)
    ctx.restore()
    if ring > 0:
        for k in range(3):
            a = -0.6 + k * 0.6
            ctx.move_to(x + math.sin(a) * 120 * s, y - math.cos(a) * 120 * s)
            ctx.line_to(x + math.sin(a) * 150 * s, y - math.cos(a) * 150 * s)
            ctx.set_source_rgba(0.1, 0.1, 0.1, ring); ctx.set_line_width(6); ctx.stroke()


def coffee(ctx, x, y, s=1.0, lt=0.0, steam=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-50, -60); ctx.line_to(50, -60); ctx.line_to(40, 40); ctx.line_to(-40, 40); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(60, -10, 22, -math.pi / 2, math.pi / 2); _o(ctx, 6)
    _ell(ctx, 0, -60, 50, 10); ctx.set_source_rgb(0.40, 0.25, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    if steam:
        for k in range(3):
            u = (lt * 0.8 + k / 3) % 1
            ctx.move_to(x - 20 * s + k * 20 * s, y - 80 * s - 60 * u * s)
            ctx.curve_to(x - 30 * s + k * 20 * s, y - 100 * s - 60 * u * s, x - 10 * s + k * 20 * s, y - 120 * s - 60 * u * s,
                         x - 20 * s + k * 20 * s, y - 140 * s - 60 * u * s)
            ctx.set_source_rgba(0.6, 0.6, 0.6, 0.7 * (1 - u)); ctx.set_line_width(5); ctx.stroke()


def hourglass(ctx, x, y, s=1.0, u=0.5, lt=0.0, label="ADENOSINA"):
    """Reloj de arena: u = cuánta arena ha caído abajo (presión de sueño)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for yy in (-150, 150):
        rounded(ctx, -100, yy - 12, 200, 24, 8); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-80, -138); ctx.curve_to(-80, -40, -10, -20, -10, 0); ctx.curve_to(-10, 20, -80, 40, -80, 138)
    ctx.line_to(80, 138); ctx.curve_to(80, 40, 10, 20, 10, 0); ctx.curve_to(10, -20, 80, -40, 80, -138); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.92, 1.0, 0.6); ctx.fill_preserve(); _o(ctx, 3)
    top = (1 - u) * 110
    if top > 2:
        ctx.move_to(-70 * (top / 110) - 10, -10 - top); ctx.line_to(70 * (top / 110) + 10, -10 - top); ctx.line_to(10, -10)
        ctx.line_to(-10, -10); ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill()
        ctx.move_to(0, -5); ctx.line_to(0, 130); ctx.set_source_rgb(*GOLD); ctx.set_line_width(3); ctx.stroke()
    bh = u * 110
    ctx.move_to(-78, 136); ctx.line_to(78, 136); ctx.line_to(60 - 50 * u, 136 - bh); ctx.line_to(-60 + 50 * u, 136 - bh)
    ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.restore()
    if label:
        text_center(ctx, label, x, y + 200 * s, 34, (1, 1, 1), "Inter Display", outline=5)


def beer(ctx, x, y, s=1.0, u=1.0):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u)
    rounded(ctx, -50, -80, 100, 160, 14); ctx.set_source_rgb(0.98, 0.75, 0.20); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(4):
        ctx.arc(-35 + k * 23, -82, 20, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(62, 0, 28, -math.pi / 2, math.pi / 2); _o(ctx, 8)
    ctx.restore()


def pizza(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 70); ctx.line_to(-60, -50); ctx.curve_to(-20, -70, 20, -70, 60, -50); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.80, 0.35); ctx.fill_preserve(); _o(ctx, 4)
    for px, py in ((-20, -25), (20, -20), (0, 15)):
        ctx.arc(px, py, 11, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.2, 0.2); ctx.fill()
    ctx.restore()


def donut(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 55, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.60, 0.35); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, -4, 46, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.55, 0.75); ctx.fill()
    ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.set_source_rgb(*WALL); ctx.fill_preserve(); _o(ctx, 3)
    rnd = random.Random(1)
    for _ in range(10):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(24, 40)
        ctx.move_to(math.cos(a) * r, math.sin(a) * r - 4); ctx.line_to(math.cos(a) * r + 6, math.sin(a) * r)
        ctx.set_source_rgb(*rnd.choice(((1, 1, 1), (0.3, 0.6, 1), (1, 0.9, 0.2)))); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def fries(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for i in range(7):
        ctx.rectangle(-45 + i * 13, -90 + (i % 3) * 10, 10, 80); ctx.set_source_rgb(1.0, 0.85, 0.3); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(-55, -20); ctx.line_to(55, -20); ctx.line_to(42, 60); ctx.line_to(-42, 60); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def wifi(ctx, x, y, s=1.0, u=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for i, r in enumerate((20, 50, 80)):
        ctx.arc(0, 0, r, -math.pi * 0.75, -math.pi * 0.25)
        ctx.set_source_rgba(1, 1, 1, 1 if i < 3 * u else 0.25); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(0, 0, 8, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def germ(ctx, x, y, s=1.0, lt=0.0, col=(0.45, 0.80, 0.35)):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(lt * 4 + x)); ctx.rotate(lt * 0.5); ctx.scale(s, s)
    for k in range(8):
        a = k * math.pi / 4
        ctx.move_to(math.cos(a) * 40, math.sin(a) * 40); ctx.line_to(math.cos(a) * 62, math.sin(a) * 62); _o(ctx, 5)
        ctx.arc(math.cos(a) * 64, math.sin(a) * 64, 7, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()
    ctx.arc(0, 0, 44, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for dx in (-14, 14):
        ctx.arc(dx, -6, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
        ctx.arc(dx + 2, -6, 3, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-14, 16); ctx.curve_to(-5, 8, 5, 8, 14, 16); _o(ctx, 3)
    ctx.restore()


def brain(ctx, x, y, s=1.0, glow_amyg=0.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 140, 100); ctx.set_source_rgb(0.96, 0.66, 0.72); ctx.fill_preserve(); _o(ctx, 4)
    for i in range(7):
        ctx.move_to(-110 + i * 36, -70); ctx.curve_to(-90 + i * 36, -20, -120 + i * 36, 20, -95 + i * 36, 70)
        ctx.set_source_rgba(0.6, 0.3, 0.35, 0.7); ctx.set_line_width(4); ctx.stroke()
    if glow_amyg > 0:
        p = 1 + 0.15 * math.sin(lt * 12)
        _ell(ctx, 30, 30, 26 * p * (1 + glow_amyg * 0.6), 20 * p * (1 + glow_amyg * 0.6))
        ctx.set_source_rgba(0.95, 0.15, 0.15, 0.85); ctx.fill()
    ctx.restore()
    if glow_amyg > 0:
        glow(ctx, x + 30 * s, y + 30 * s, 120 * s * (1 + glow_amyg), (1, 0.2, 0.2), 0.5 * glow_amyg)


def kitten(ctx, x, y, s=1.0, lt=0.0, alpha=1.0, col=(0.95, 0.65, 0.30)):
    ctx.push_group()
    ctx.save(); ctx.translate(x, y + 8 * math.sin(lt * 3 + x)); ctx.scale(s, s)
    _ell(ctx, 0, 30, 50, 34); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -20, 36, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 30, -36); ctx.line_to(sgn * 34, -70); ctx.line_to(sgn * 10, -50); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(sgn * 13, -24, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(50, 40); ctx.curve_to(90, 30, 90, -10, 70, -20); _o(ctx, 6)
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)


def mouse(ctx, x, y, s=1.0, alpha=1.0):
    ctx.push_group()
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 45, 26); ctx.set_source_rgb(0.65, 0.65, 0.70); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(-30, -24, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.70, 0.75); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(-42, -4, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(44, 4); ctx.curve_to(80, 0, 90, 30, 110, 20); _o(ctx, 3)
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)


def spider(ctx, x, y, s=1.0, lt=0.0, alpha=1.0):
    ctx.push_group()
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sgn in (-1, 1):
        for k in range(4):
            a = -0.7 + k * 0.45 + 0.1 * math.sin(lt * 10 + k)
            ctx.move_to(0, 0); ctx.line_to(sgn * 40 * math.cos(a), 40 * math.sin(a) - 10)
            ctx.line_to(sgn * 60 * math.cos(a), 40 * math.sin(a) + 20); _o(ctx, 4)
    ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)


def mic(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 40); ctx.line_to(0, 160); _o(ctx, 8)
    rounded(ctx, -30, -60, 60, 100, 30); ctx.set_source_rgb(0.3, 0.3, 0.33); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        ctx.move_to(-28, -40 + k * 18); ctx.line_to(28, -40 + k * 18); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def football_helmet(ctx, x, y, s=1.0, col=(0.15, 0.35, 0.75)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 80, math.pi * 0.9, math.pi * 2.25); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-20, -78); ctx.line_to(-10, 60); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(10); ctx.stroke()
    for k in range(3):
        ctx.move_to(40, 10 + k * 18); ctx.line_to(105, 10 + k * 18); _o(ctx, 6)
    ctx.move_to(100, 5); ctx.line_to(100, 50); _o(ctx, 6)
    ctx.restore()


def guinness_book(ctx, x, y, s=1.0, u=1.0):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.06)
    rounded(ctx, -150, -200, 300, 400, 14); ctx.set_source_rgb(0.95, 0.80, 0.15); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -130, -180, 260, 120, 10); ctx.set_source_rgb(0.15, 0.25, 0.55); ctx.fill()
    text_center(ctx, "LIBRO DE", 0, -128, 34, (1, 1, 1), "Inter Display", outline=0)
    text_center(ctx, "RÉCORDS", 0, -82, 40, (1, 1, 1), "Inter Display", outline=0)
    ctx.restore()


def calendar(ctx, x, y, s=1.0, top="1963", big="28", u=1.0):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u)
    rounded(ctx, -110, -120, 220, 240, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -110, -120, 220, 70, 16); ctx.set_source_rgb(0.85, 0.2, 0.2); ctx.fill()
    text_center(ctx, top, 0, -70, 44, (1, 1, 1), "Inter Display", outline=0)
    text_center(ctx, big, 0, 70, 110, INK, "Inter Display", outline=0)
    ctx.restore()


def trash_truck(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -160, -110, 220, 110, 12); ctx.set_source_rgb(0.30, 0.65, 0.35); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, 60, -80, 90, 80, 12); ctx.set_source_rgb(0.95, 0.95, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, 80, -70, 50, 30, 6); ctx.set_source_rgb(0.6, 0.8, 1.0); ctx.fill_preserve(); _o(ctx, 2)
    for wx in (-110, 100):
        ctx.save(); ctx.translate(wx, 0); ctx.rotate(lt * 6)
        ctx.arc(0, 0, 28, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.15, 0.16); ctx.fill()
        ctx.move_to(-20, 0); ctx.line_to(20, 0); ctx.set_source_rgb(0.6, 0.6, 0.6); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    ctx.restore()


def dolphin(ctx, x, y, s=1.0, lt=0.0, sleep_half=True, facing=1):
    ctx.save(); ctx.translate(x, y + 10 * math.sin(lt * 1.5)); ctx.scale(s * facing, s)
    col = (0.45, 0.62, 0.80)
    ctx.move_to(-160, 10); ctx.curve_to(-120, -60, 80, -80, 160, -10); ctx.curve_to(180, 0, 200, 10, 210, 14)
    ctx.curve_to(180, 20, 120, 50, 0, 40); ctx.curve_to(-80, 36, -140, 30, -160, 10); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-10, -60); ctx.curve_to(10, -110, 40, -110, 50, -66); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-160, 10); ctx.line_to(-220, -30); ctx.line_to(-200, 10); ctx.line_to(-220, 50); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-30, 34); ctx.curve_to(20, 46, 100, 36, 180, 16); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
    if sleep_half:
        ctx.move_to(118, -16); ctx.curve_to(124, -10, 136, -10, 142, -16); _o(ctx, 4)
    else:
        ctx.arc(130, -14, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def rat(ctx, x, y, s=1.0, thin=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 70 * (1 - 0.35 * thin), 40 * (1 - 0.35 * thin)); ctx.set_source_rgb(0.92, 0.92, 0.94); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(-60, -20, 26, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.92, 0.94); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(-58, -44, 12, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.8, 0.85); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(-70, -22, 4, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.2, 0.3); ctx.fill()
    ctx.move_to(66, 6); ctx.curve_to(110, 0, 120, 40, 150, 30); ctx.set_source_rgb(1, 0.75, 0.80); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def cage(ctx, x, y, w=420, h=300):
    rounded(ctx, x - w / 2, y - h, w, h, 20); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
    for k in range(13):
        xx = x - w / 2 + 10 + k * (w - 20) / 12
        ctx.move_to(xx, y - h); ctx.line_to(xx, y); ctx.set_source_rgb(0.55, 0.58, 0.62); ctx.set_line_width(5); ctx.stroke()
    rounded(ctx, x - w / 2, y - h, w, h, 20); _o(ctx, 5)


def hypnogram(ctx, x, y, w, h, u=1.0, rebound=False):
    """Gráfica de fases del sueño (despierto → profundo, REM en rojo)."""
    rounded(ctx, x, y, w, h, 18); ctx.set_source_rgba(0.08, 0.08, 0.14, 0.9); ctx.fill()
    levels = ("DESPIERTO", "REM", "LIGERO", "PROFUNDO")
    for i, s in enumerate(levels):
        yy = y + 40 + i * (h - 70) / 3
        text_center(ctx, s, x + 110, yy + 10, 24, (0.8, 0.8, 0.9), "Inter Display", outline=0)
        ctx.move_to(x + 200, yy); ctx.line_to(x + w - 20, yy); ctx.set_source_rgba(1, 1, 1, 0.1); ctx.set_line_width(2); ctx.stroke()
    seq = [0, 2, 3, 3, 2, 1, 2, 3, 2, 1, 1, 2, 1, 1, 0] if not rebound else [0, 3, 3, 3, 3, 2, 1, 1, 3, 3, 1, 1, 1, 1, 0]
    n = len(seq)
    pts = []
    for i, lv in enumerate(seq):
        px = x + 200 + (w - 220) * i / (n - 1)
        py = y + 40 + lv * (h - 70) / 3
        pts.append((px, py))
    m = max(1, int(n * u))
    for i in range(m - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        ctx.move_to(x0, y0); ctx.line_to(x1, y0); ctx.line_to(x1, y1)
        rem = seq[i] == 1
        ctx.set_source_rgb(*((0.95, 0.3, 0.35) if rem else (0.45, 0.70, 1.0))); ctx.set_line_width(8); ctx.stroke()


def heart_icon(ctx, x, y, s=1.0, col=(0.9, 0.2, 0.3)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 40); ctx.curve_to(-80, -10, -40, -70, 0, -30); ctx.curve_to(40, -70, 80, -10, 0, 40)
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def scale_icon(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -60, -20, 120, 50, 10); ctx.set_source_rgb(0.9, 0.9, 0.92); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -30, -12, 60, 22, 4); ctx.set_source_rgb(0.2, 0.25, 0.3); ctx.fill()
    text_center(ctx, "+KG", 0, 6, 18, (0.4, 1, 0.5), "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Fondos
# =============================================================================
def _window(ctx, x, y, w, h, night):
    rounded(ctx, x, y, w, h, 10); ctx.set_source_rgb(*((0.08, 0.10, 0.25) if night else (0.60, 0.80, 0.98))); ctx.fill_preserve()
    _outline(ctx, 6)
    if night:
        ctx.arc(x + w * 0.7, y + h * 0.3, 30, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.85); ctx.fill()
        rnd = random.Random(int(x))
        for _ in range(12):
            ctx.arc(x + rnd.uniform(10, w - 10), y + rnd.uniform(10, h - 10), 2, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    else:
        ctx.arc(x + w * 0.7, y + h * 0.3, 36, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.88, 0.35); ctx.fill()
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2); _outline(ctx, 6)


def dormitorio(ctx, lt, night=False, bed=True, wobble=0.0):
    wall = (0.22, 0.24, 0.38) if night else WALL
    _grad(ctx, wall, lerp_col(wall, (0, 0, 0), 0.15), 0, 880)
    if wobble > 0:                                           # la pared «respira»
        for k in range(10):
            yy = 80 + k * 80
            ctx.move_to(0, yy)
            for xx in range(0, W + 60, 60):
                ctx.line_to(xx, yy + 14 * wobble * math.sin(xx * 0.01 + lt * 3 + k))
            ctx.set_source_rgba(0.5, 0.3, 0.7, 0.25 * wobble); ctx.set_line_width(6); ctx.stroke()
    _window(ctx, 1300, 140, 360, 300, night)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(*((0.30, 0.22, 0.16) if night else WOOD)); ctx.fill()
    if bed:
        rounded(ctx, 1150, 700, 640, 120, 20); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill_preserve(); _outline(ctx, 4)
        rounded(ctx, 1150, 740, 640, 140, 20); ctx.set_source_rgb(0.35, 0.50, 0.85); ctx.fill_preserve(); _outline(ctx, 4)
        rounded(ctx, 1700, 610, 120, 280, 16); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _outline(ctx, 4)
        rounded(ctx, 1180, 650, 180, 80, 30); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 3)
    if night:
        ctx.set_source_rgba(0.05, 0.05, 0.2, 0.25); ctx.paint()


def oficina(ctx, lt, night=False):
    wall = (0.25, 0.27, 0.35) if night else (0.92, 0.90, 0.84)
    _grad(ctx, wall, lerp_col(wall, (0, 0, 0), 0.1), 0, 880)
    _window(ctx, 200, 140, 420, 320, night)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.55, 0.58); ctx.fill()
    rounded(ctx, 1050, 700, 760, 40, 8); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 4)
    for lx in (1080, 1760):
        ctx.rectangle(lx, 740, 24, 140); ctx.set_source_rgb(*WOOD_D); ctx.fill()
    rounded(ctx, 1250, 450, 360, 230, 14); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill_preserve(); _outline(ctx, 4)
    rounded(ctx, 1268, 466, 324, 196, 8); ctx.set_source_rgb(0.45, 0.70, 0.95) if not night else ctx.set_source_rgb(0.85, 0.90, 1.0); ctx.fill()
    ctx.rectangle(1415, 680, 30, 22); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill()
    if night:
        glow(ctx, 1430, 560, 380, (0.7, 0.8, 1.0), 0.35)


def cocina(ctx, lt, night=True, fridge_open=1.0):
    wall = (0.30, 0.30, 0.40) if night else (0.95, 0.92, 0.85)
    _grad(ctx, wall, lerp_col(wall, (0, 0, 0), 0.1), 0, 880)
    for yy in range(300, 880, 60):
        for xx in range(0, W, 60):
            ctx.rectangle(xx + (30 if (yy // 60) % 2 else 0), yy, 58, 58); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.45, 0.42, 0.40); ctx.fill()
    fx, fw = 1250, 420
    rounded(ctx, fx, 260, fw, 620, 20); ctx.set_source_rgb(0.92, 0.93, 0.95); ctx.fill_preserve(); _outline(ctx, 5)
    if fridge_open > 0:
        ctx.rectangle(fx + 20, 280, fw - 40, 580); ctx.set_source_rgb(1.0, 0.98, 0.88); ctx.fill()
        for yy in (460, 640):
            ctx.move_to(fx + 20, yy); ctx.line_to(fx + fw - 20, yy); _outline(ctx, 4)
        glow(ctx, fx + fw / 2, 560, 500 * fridge_open, (1, 0.97, 0.80), 0.55 * fridge_open)
        ctx.move_to(fx + fw, 260); ctx.line_to(fx + fw + 160 * fridge_open, 220); ctx.line_to(fx + fw + 160 * fridge_open, 920)
        ctx.line_to(fx + fw, 880); ctx.close_path(); ctx.set_source_rgb(0.85, 0.86, 0.90); ctx.fill_preserve(); _outline(ctx, 4)
    if night:
        ctx.set_source_rgba(0.05, 0.05, 0.2, 0.2); ctx.paint()


def carretera(ctx, lt, night=True, speed=1.0, blackout=0.0):
    """Vista desde el asiento del conductor."""
    sky = (0.05, 0.06, 0.15) if night else (0.60, 0.80, 0.98)
    _grad(ctx, sky, lerp_col(sky, (0.3, 0.3, 0.4), 0.5), 0, 520)
    ctx.rectangle(0, 520, W, 560); ctx.set_source_rgb(*((0.10, 0.12, 0.10) if night else (0.45, 0.65, 0.35))); ctx.fill()
    ctx.move_to(960 - 40, 520); ctx.line_to(960 + 40, 520); ctx.line_to(1700, 1080); ctx.line_to(220, 1080); ctx.close_path()
    ctx.set_source_rgb(0.22, 0.22, 0.25); ctx.fill()
    off = (lt * 2.2 * speed) % 1
    for k in range(8):
        u0 = ((k + off) / 8) ** 2
        u1 = ((k + off + 0.45) / 8) ** 2
        y0, y1 = 520 + 560 * u0, 520 + 560 * u1
        ctx.move_to(960 - 4 - 10 * u0, y0); ctx.line_to(960 + 4 + 10 * u0, y0); ctx.line_to(960 + 4 + 10 * u1, y1); ctx.line_to(960 - 4 - 10 * u1, y1)
        ctx.close_path(); ctx.set_source_rgb(0.95, 0.95, 0.80); ctx.fill()
    if night:
        g = __import__("cairo").RadialGradient(960, 760, 40, 960, 760, 600)
        g.add_color_stop_rgba(0, 1, 1, 0.8, 0.35); g.add_color_stop_rgba(1, 1, 1, 0.8, 0)
        ctx.set_source(g); ctx.paint()
    # salpicadero y volante
    ctx.move_to(0, 860); ctx.curve_to(600, 800, 1320, 800, W, 860); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()
    ctx.arc(700, 1040, 230, math.pi * 1.05, math.pi * 1.95); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.set_line_width(40); ctx.stroke()
    text_center(ctx, "100", 1250, 960, 60, (0.4, 0.9, 1.0), "Inter Display", outline=0)
    text_center(ctx, "km/h", 1250, 1000, 28, (0.4, 0.9, 1.0), "Inter Display", outline=0)
    if blackout > 0:
        ctx.set_source_rgba(0, 0, 0, blackout); ctx.paint()


def laboratorio(ctx, lt):
    _grad(ctx, (0.88, 0.93, 0.96), (0.78, 0.85, 0.90), 0, 880)
    for xx in range(0, W, 120):
        ctx.move_to(xx, 0); ctx.line_to(xx, 880); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.stroke()
    for yy in range(0, 880, 120):
        ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.70, 0.75, 0.78); ctx.fill()
    rounded(ctx, 1000, 640, 860, 40, 8); ctx.set_source_rgb(0.95, 0.95, 0.97); ctx.fill_preserve(); _outline(ctx, 4)
    for lx in (1030, 1820):
        ctx.rectangle(lx, 680, 20, 200); ctx.set_source_rgb(0.6, 0.62, 0.65); ctx.fill()


def estudio_radio(ctx, lt):
    """Cabina de cristal en Times Square, 1959."""
    _grad(ctx, (0.06, 0.06, 0.12), (0.12, 0.10, 0.20), 0, H)
    rnd = random.Random(7)
    for _ in range(26):                                      # luces de neón de la plaza
        x, y = rnd.uniform(0, W), rnd.uniform(60, 600)
        w, h = rnd.uniform(80, 220), rnd.uniform(40, 120)
        c = rnd.choice(((1, 0.3, 0.5), (0.3, 0.9, 1), (1, 0.85, 0.2), (0.5, 1, 0.4)))
        on = 0.5 + 0.5 * math.sin(lt * rnd.uniform(1, 4) + x)
        rounded(ctx, x, y, w, h, 10); ctx.set_source_rgba(*c, 0.35 + 0.4 * on); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.18, 0.18, 0.22); ctx.fill()
    rounded(ctx, 260, 220, 1400, 700, 20); ctx.set_source_rgba(0.75, 0.90, 1.0, 0.18); ctx.fill_preserve()
    ctx.set_source_rgb(0.75, 0.80, 0.85); ctx.set_line_width(14); ctx.stroke()
    for xx in (720, 1200):
        ctx.move_to(xx, 220); ctx.line_to(xx, 920); ctx.set_source_rgb(0.75, 0.80, 0.85); ctx.set_line_width(10); ctx.stroke()
    rounded(ctx, 1260, 250, 200, 70, 14); ctx.set_source_rgb(0.85, 0.12, 0.12); ctx.fill()
    text_center(ctx, "ON AIR", 1360, 298, 40, (1, 1, 1), "Inter Display", outline=0)
    rounded(ctx, 900, 720, 700, 40, 8); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 4)


def feria_ciencias(ctx, lt, poster=True):
    """Instituto, 1963: póster de feria de ciencias."""
    _grad(ctx, (0.93, 0.88, 0.75), (0.85, 0.78, 0.62), 0, 880)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.40, 0.28); ctx.fill()
    if not poster:
        return
    rounded(ctx, 1080, 160, 720, 460, 14); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 5)
    text_center(ctx, "FERIA DE CIENCIAS", 1440, 240, 52, (0.15, 0.30, 0.65), "Inter Display", outline=0)
    text_center(ctx, "¿CUÁNTO AGUANTA UN", 1440, 330, 40, INK, "Inter Display", outline=0)
    text_center(ctx, "HUMANO SIN DORMIR?", 1440, 380, 40, INK, "Inter Display", outline=0)
    text_center(ctx, "SAN DIEGO · 1963", 1440, 560, 34, RED, "Inter Display", outline=0)


def oceano(ctx, lt):
    _grad(ctx, (0.55, 0.80, 0.95), (0.80, 0.92, 1.0), 0, 360)
    _grad(ctx, (0.15, 0.50, 0.75), (0.03, 0.15, 0.35), 360, H)
    for k in range(5):
        y = 360 + k * 6
        ctx.move_to(0, y)
        for xx in range(0, W + 80, 80):
            ctx.curve_to(xx + 20, y - 8, xx + 60, y - 8, xx + 80, y)
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(3); ctx.stroke()
    for k in range(14):
        rnd = random.Random(k)
        bx = rnd.uniform(0, W); by = (H - (lt * 60 + rnd.uniform(0, 700)) % 700)
        ctx.arc(bx, by, rnd.uniform(4, 10), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(2); ctx.stroke()
