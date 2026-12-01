"""Objetos y decorados del vídeo 11 (¿Sobrevivirías un día en el Titanic?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
HULL = (0.10, 0.10, 0.12)
HULL_RED = (0.60, 0.15, 0.12)
FUNNEL = (0.85, 0.55, 0.20)
CREAM = (0.97, 0.95, 0.88)
WOOD = (0.62, 0.44, 0.28)
WOOD_D = (0.42, 0.28, 0.16)
ICE = (0.85, 0.94, 1.0)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# HUD: reloj de a bordo (timón) + fecha
# =============================================================================
def ship_clock(ctx, x, y, day, hour, night=False):
    rounded(ctx, x - 210, y - 46, 450, 92, 46); ctx.set_source_rgba(0.05, 0.08, 0.16, 0.9); ctx.fill()
    cx, cy = x - 160, y
    for k in range(8):
        a = k * math.pi / 4
        ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a) * 30, cy + math.sin(a) * 30)
        ctx.set_source_rgb(*GOLD); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(cx, cy, 20, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(cx, cy, 6, 0, 2 * math.pi); ctx.fill()
    text_center(ctx, f"{day} · {hour}", x + 50, y + 15, 38, (1, 1, 1), "Inter Display", outline=0)


def flat_cap(ctx, jp, col=(0.42, 0.32, 0.22)):
    """Gorra de tercera clase para Jager."""
    from .rig import world_joints
    hx, hy = world_joints(jp)["head"]
    r = 40 * jp.scale
    ctx.move_to(hx - r * 1.0, hy - r * 0.45)
    ctx.curve_to(hx - r * 0.9, hy - r * 1.25, hx + r * 0.9, hy - r * 1.25, hx + r * 1.0, hy - r * 0.45)
    ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(hx - r * 0.2, hy - r * 0.5); ctx.curve_to(hx + r * 0.6, hy - r * 0.6, hx + r * 1.3, hy - r * 0.45, hx + r * 1.35, hy - r * 0.32)
    ctx.line_to(hx - r * 0.2, hy - r * 0.38); ctx.close_path(); ctx.set_source_rgb(*lerp_col(col, (0, 0, 0), 0.25)); ctx.fill_preserve(); _o(ctx, 3)


def life_vest(ctx, jp):
    from .rig import world_joints
    jj = world_joints(jp)
    nx, ny = jj["neck"]
    hx, hy = jj["hip"]
    k = jp.scale / 1.9
    for sgn in (-1, 1):
        rounded(ctx, nx + sgn * 8 * k - (40 * k if sgn < 0 else 0), ny + 20 * k, 40 * k, (hy - ny) * 0.8, 10 * k)
        ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    for yy in (0.35, 0.6):
        ctx.move_to(nx - 50 * k, ny + (hy - ny) * yy); ctx.line_to(nx + 50 * k, ny + (hy - ny) * yy)
        ctx.set_source_rgb(0.6, 0.45, 0.3); ctx.set_line_width(5); ctx.stroke()


# =============================================================================
# El barco
# =============================================================================
def titanic(ctx, x, y, s=1.0, lt=0.0, lights=0.0, smoke=True, tilt=0.0, broken=0.0):
    """Titanic de perfil (proa a la derecha). (x, y) = línea de flotación en el centro."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    L = 900
    # casco
    ctx.move_to(-L / 2, -110); ctx.line_to(L / 2 + 20, -130); ctx.line_to(L / 2 - 30, 60); ctx.line_to(-L / 2 + 30, 60)
    ctx.close_path(); ctx.set_source_rgb(*HULL); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-L / 2 + 15, 20); ctx.line_to(L / 2 - 18, 20); ctx.line_to(L / 2 - 30, 60); ctx.line_to(-L / 2 + 30, 60)
    ctx.close_path(); ctx.set_source_rgb(*HULL_RED); ctx.fill()
    for k in range(34):                                      # ojos de buey
        px = -L / 2 + 50 + k * 24
        ctx.arc(px, -70, 4, 0, 2 * math.pi)
        ctx.set_source_rgb(*((1.0, 0.9, 0.55) if lights > 0 and (k * 7) % 5 else (0.5, 0.5, 0.55))); ctx.fill()
    # superestructura
    rounded(ctx, -L / 2 + 120, -170, L - 260, 60, 4); ctx.set_source_rgb(*CREAM); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -L / 2 + 180, -210, L - 400, 42, 4); ctx.set_source_rgb(*CREAM); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(28):
        ctx.rectangle(-L / 2 + 140 + k * 22, -152, 12, 14)
        ctx.set_source_rgb(*((1.0, 0.9, 0.55) if lights > 0 else (0.35, 0.4, 0.5))); ctx.fill()
    for k in range(8):                                       # botes
        rounded(ctx, -L / 2 + 200 + k * 60, -230, 46, 18, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    for k in range(4):                                       # chimeneas
        fx = -L / 2 + 250 + k * 130
        ctx.move_to(fx - 26, -210); ctx.line_to(fx - 18, -330); ctx.line_to(fx + 24, -330); ctx.line_to(fx + 30, -210); ctx.close_path()
        ctx.set_source_rgb(*FUNNEL); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(fx - 20, -330, 46, 24); ctx.set_source_rgb(*HULL); ctx.fill()
        if smoke and k < 3:
            for j in range(4):
                u = (lt * 0.3 + j / 4) % 1
                _ell(ctx, fx - 40 * u * 3, -350 - 90 * u, 22 + 30 * u, 16 + 20 * u)
                ctx.set_source_rgba(0.55, 0.55, 0.58, 0.5 * (1 - u)); ctx.fill()
    for mx in (-L / 2 + 60, L / 2 - 80):                    # mástiles
        ctx.move_to(mx, -130); ctx.line_to(mx, -380); _o(ctx, 4)
    ctx.move_to(-L / 2 + 60, -370); ctx.line_to(L / 2 - 80, -370); ctx.set_source_rgba(0.1, 0.1, 0.1, 0.5); ctx.set_line_width(1.5); ctx.stroke()
    if lights > 0:
        glow(ctx, 0, -120, 500, (1, 0.85, 0.5), 0.15 * lights)
    ctx.restore()


def small_ship(ctx, x, y, s=1.0, lights=True, name=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, -40); ctx.line_to(220, -50); ctx.line_to(190, 30); ctx.line_to(-180, 30); ctx.close_path()
    ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -100, -90, 200, 50, 4); ctx.set_source_rgb(*CREAM); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(0, -90); ctx.line_to(0, -170); ctx.move_to(-20, -90); ctx.line_to(-20, -150)
    ctx.rectangle(-30, -170, 40, 80); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill()
    if lights:
        for k in range(8):
            ctx.arc(-80 + k * 22, -65, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.9, 0.5); ctx.fill()
    ctx.restore()
    if name:
        text_center(ctx, name, x, y + 80 * s, 34, (1, 1, 1), "Inter Display", outline=6)


def iceberg(ctx, x, y, s=1.0, lt=0.0, under=True):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y + 4 * math.sin(lt)); ctx.scale(s, s)
    ctx.move_to(-180, 0); ctx.line_to(-120, -160); ctx.line_to(-60, -120); ctx.line_to(0, -260); ctx.line_to(70, -150)
    ctx.line_to(140, -190); ctx.line_to(200, 0); ctx.close_path(); ctx.set_source_rgb(*ICE); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(0, -260); ctx.line_to(-20, -60); ctx.line_to(-60, 0); ctx.set_source_rgba(0.6, 0.75, 0.9, 0.7); ctx.set_line_width(4); ctx.stroke()
    if under:
        ctx.move_to(-180, 0); ctx.curve_to(-320, 160, -100, 480, 60, 460); ctx.curve_to(260, 440, 360, 180, 200, 0); ctx.close_path()
        ctx.set_source_rgba(0.75, 0.88, 1.0, 0.35); ctx.fill()
    ctx.restore()


def lifeboat(ctx, x, y, s=1.0, people=0, cap=40, lt=0.0, tilt=0.0):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(lt * 1.5)); ctx.rotate(tilt); ctx.scale(s, s)
    for i in range(people):
        px = -130 + (i % 10) * 28
        py = -40 - (i // 10) * 16
        ctx.arc(px, py, 11, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(-170, -30); ctx.curve_to(-160, 40, 160, 40, 170, -30); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-165, -18); ctx.line_to(165, -18); ctx.set_source_rgb(*WOOD); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    if cap:
        text_center(ctx, f"{people}/{cap}", x, y + 70 * s, 34, (1, 1, 1), "Inter Display", outline=6)


def bunk_bed(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for xx in (-140, 140):
        ctx.rectangle(xx - 8, -360, 16, 360); ctx.set_source_rgb(*WOOD_D); ctx.fill()
    for yy in (-120, -300):
        rounded(ctx, -150, yy, 300, 40, 8); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
        rounded(ctx, -140, yy - 22, 280, 26, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
        rounded(ctx, -130, yy - 34, 70, 24, 10); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def washbasin(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-60, -200, 120, 200); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -200, 60, 14); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -50, -380, 100, 140, 10); ctx.set_source_rgb(0.80, 0.88, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def bathtub(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-170, -120); ctx.line_to(170, -120); ctx.curve_to(170, -20, 140, 0, 100, 0); ctx.line_to(-100, 0)
    ctx.curve_to(-140, 0, -170, -20, -170, -120); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    for xx in (-130, 130):
        ctx.move_to(xx, 0); ctx.line_to(xx - 10 * (1 if xx < 0 else -1), 20); _o(ctx, 6)
    ctx.move_to(150, -120); ctx.line_to(150, -170); ctx.line_to(120, -170); _o(ctx, 6)
    ctx.restore()


def menu_card(ctx, x, y, s=1.0, u=1.0, lines=()):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.03)
    rounded(ctx, -230, -300, 460, 600, 12); ctx.set_source_rgb(*CREAM); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-230, -300, 460, 80); ctx.set_source_rgb(0.75, 0.15, 0.15); ctx.fill()
    text_center(ctx, "WHITE STAR LINE", 0, -255, 34, (1, 1, 1), "Inter Display", outline=0)
    text_center(ctx, "3.ª CLASE · 14 ABRIL 1912", 0, -170, 26, INK, "Inter Display", outline=0)
    text_center(ctx, "DESAYUNO", 0, -120, 38, (0.75, 0.15, 0.15), "Inter Display", outline=0)
    for i, ln in enumerate(lines):
        text_center(ctx, ln, 0, -60 + i * 52, 30, INK, "Inter Display", outline=0)
    ctx.restore()


def pool(ctx, x, ground, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -360, -60, 720, 80, 10); ctx.set_source_rgb(0.35, 0.70, 0.88); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(6):
        ctx.move_to(-330 + k * 120, -30 + 6 * math.sin(lt * 2 + k)); ctx.line_to(-280 + k * 120, -30 + 6 * math.sin(lt * 2 + k + 1))
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(4); ctx.stroke()
    for xx in (-380, 380):
        ctx.move_to(xx, -60); ctx.line_to(xx, -180); _o(ctx, 6)
    ctx.restore()


def exercise_bike(ctx, x, ground, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-80, 0); ctx.line_to(80, 0); _o(ctx, 8)
    ctx.move_to(0, 0); ctx.line_to(-20, -140); ctx.line_to(60, -140); ctx.line_to(60, -170); _o(ctx, 6)
    ctx.arc(30, -60, 34, 0, 2 * math.pi); ctx.set_source_rgb(0.7, 0.7, 0.75); ctx.fill_preserve(); _o(ctx, 4)
    a = lt * 5
    ctx.move_to(30, -60); ctx.line_to(30 + 30 * math.cos(a), -60 + 30 * math.sin(a)); _o(ctx, 4)
    rounded(ctx, -50, -155, 60, 18, 8); ctx.set_source_rgb(0.4, 0.25, 0.15); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def mech_horse(ctx, x, ground, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground + 6 * math.sin(lt * 4)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -100); _o(ctx, 10)
    _ell(ctx, 0, -130, 110, 40); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(90, -150); ctx.line_to(140, -230); _o(ctx, 30)
    ctx.move_to(90, -150); ctx.line_to(140, -230); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.set_line_width(24); ctx.stroke()
    _ell(ctx, 160, -232, 40, 22); ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -40, -180, 80, 20, 8); ctx.set_source_rgb(0.75, 0.15, 0.15); ctx.fill()
    ctx.restore()


def telegraph(ctx, x, y, s=1.0, lt=0.0, tapping=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -200, -60, 400, 120, 10); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.arc(-150 + k * 60, -20, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.8, 0.7, 0.4); ctx.fill_preserve(); _o(ctx, 2)
    press = 6 if tapping and (lt * 8) % 1 < 0.4 else 0
    rounded(ctx, 80, 10 + press, 90, 16, 6); ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill()
    ctx.restore()
    if tapping:
        for k in range(3):
            u = (lt * 1.2 + k / 3) % 1
            text_center(ctx, "·–·" if k % 2 else "–·–", x + 140 * s + 60 * u, y - 80 * s - 120 * u, 34, (0.6, 0.9, 1.0),
                        "Inter Display", outline=4, alpha=1 - u)


def paper_pile(ctx, x, y, n=8, s=1.0):
    for k in range(n):
        ctx.save(); ctx.translate(x + (k % 3) * 10 - 10, y - k * 10); ctx.rotate(0.15 * math.sin(k * 2.3)); ctx.scale(s, s)
        rounded(ctx, -70, -45, 140, 90, 4); ctx.set_source_rgb(1, 0.98, 0.9); ctx.fill_preserve(); _o(ctx, 2)
        for j in range(3):
            ctx.move_to(-50, -20 + j * 18); ctx.line_to(50, -20 + j * 18); ctx.set_source_rgba(0.3, 0.3, 0.4, 0.5); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()


def ice_warning(ctx, x, y, s=1.0, u=1.0):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(0.04)
    rounded(ctx, -150, -90, 300, 180, 6); ctx.set_source_rgb(1, 0.98, 0.9); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "MARCONIGRAMA", 0, -50, 24, (0.2, 0.3, 0.6), "Inter Display", outline=0)
    text_center(ctx, "¡HIELO!", 0, 20, 54, RED, "Inter Display", outline=0)
    text_center(ctx, "ICEBERGS EN RUTA", 0, 66, 22, INK, "Inter Display", outline=0)
    ctx.restore()


def bell(ctx, x, y, s=1.0, lt=0.0, ring=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(lt * 25) * ring); ctx.scale(s, s)
    ctx.move_to(-40, 40); ctx.curve_to(-40, -40, 40, -40, 40, 40); ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, 48, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def violinist(ctx, x, ground, lt=0.0, s=1.4):
    """Músico de la orquesta con violín (sobre un personaje base)."""
    from .extras import draw_extra
    from .rig import Pose, world_joints
    from .poses import reach
    p = Pose(x=x, ground=ground, scale=s, expr="neutral")
    p = reach(p, "l", (x - 40 * s, ground - 330 * s / 1.4))
    p = reach(p, "r", (x + 40 * s + 20 * math.sin(lt * 6), ground - 300 * s / 1.4))
    draw_extra(ctx, p, "nast")
    jj = world_joints(p)
    hx, hy = jj["hand_l"]
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.5)
    _ell(ctx, 0, 0, 24 * s / 1.4, 12 * s / 1.4); ctx.set_source_rgb(0.55, 0.28, 0.12); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()
    rx, ry = jj["hand_r"]
    ctx.move_to(rx - 50 * s / 1.4, ry - 20); ctx.line_to(rx + 50 * s / 1.4, ry + 20); _o(ctx, 3)
    return p


def pomeranian(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(10):
        a = k * math.pi / 5
        ctx.arc(math.cos(a) * 30, math.sin(a) * 22, 18, 0, 2 * math.pi)
    ctx.set_source_rgb(0.95, 0.70, 0.35); ctx.fill()
    ctx.arc(40, -24, 22, 0, 2 * math.pi); ctx.fill()
    ctx.arc(48, -28, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(60, -20, 4, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(-40, -10); ctx.curve_to(-70, -40 + 6 * math.sin(lt * 10), -50, -60, -30, -40); ctx.set_source_rgb(0.95, 0.70, 0.35)
    ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def whisky(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -30, -60, 60, 120, 10); ctx.set_source_rgba(0.75, 0.45, 0.15, 0.85); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-12, -100, 24, 42); ctx.set_source_rgba(0.75, 0.45, 0.15, 0.85); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -26, -20, 52, 40, 4); ctx.set_source_rgb(*CREAM); ctx.fill()
    ctx.restore()


def thermometer(ctx, x, y, s=1.0, u=0.2, label="-2 °C"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -20, -200, 40, 220, 20); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, 40, 36, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.6, 1.0); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -10, 20 - 200 * u, 20, 200 * u + 10, 10); ctx.set_source_rgb(0.3, 0.6, 1.0); ctx.fill()
    ctx.restore()
    text_center(ctx, label, x, y + 120 * s, 50, (0.6, 0.85, 1.0), "Inter Display", outline=8)


# =============================================================================
# Fondos
# =============================================================================
def oceano_dia(ctx, lt):
    _grad(ctx, (0.55, 0.75, 0.92), (0.85, 0.92, 0.98), 0, 560)
    _grad(ctx, (0.20, 0.45, 0.65), (0.08, 0.22, 0.38), 560, H)
    for k in range(8):
        y = 580 + k * 60
        ctx.move_to(0, y)
        for xx in range(0, W + 100, 100):
            ctx.curve_to(xx + 25, y - 8, xx + 75, y - 8, xx + 100, y)
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(3); ctx.stroke()


def oceano_noche(ctx, lt, stars=True, flat=True):
    _grad(ctx, (0.01, 0.02, 0.06), (0.04, 0.06, 0.14), 0, 600)
    if stars:
        rnd = random.Random(14)
        for _ in range(160):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 560), rnd.uniform(0.8, 2.4), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.4 + 0.6 * abs(math.sin(lt + rnd.random() * 9))); ctx.fill()
    _grad(ctx, (0.02, 0.04, 0.10), (0.0, 0.01, 0.04), 600, H)
    if flat:
        for k in range(5):
            ctx.move_to(0, 620 + k * 90); ctx.line_to(W, 620 + k * 90); ctx.set_source_rgba(1, 1, 1, 0.04); ctx.set_line_width(2); ctx.stroke()


def camarote(ctx, lt):
    """Camarote de tercera clase."""
    _grad(ctx, (0.92, 0.90, 0.84), (0.82, 0.80, 0.74), 0, 880)
    for yy in range(0, 880, 90):
        ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.set_source_rgba(0, 0, 0, 0.05); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.42, 0.30); ctx.fill()
    ctx.arc(1550, 300, 70, 0, 2 * math.pi); ctx.set_source_rgb(0.55, 0.75, 0.92); ctx.fill_preserve()
    ctx.set_source_rgb(0.55, 0.55, 0.6); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(1000, 0); ctx.line_to(1000, 80); _outline(ctx, 3)
    ctx.arc(1000, 100, 22, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.95, 0.7); ctx.fill()
    glow(ctx, 1000, 110, 300, (1, 0.9, 0.6), 0.25)


def comedor_tercera(ctx, lt):
    _grad(ctx, (0.96, 0.95, 0.90), (0.88, 0.86, 0.80), 0, 880)
    for x in range(100, W, 300):
        ctx.rectangle(x, 0, 30, 880); ctx.set_source_rgba(0, 0, 0, 0.05); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.65, 0.55, 0.42); ctx.fill()
    for x in (1000, 1500):
        rounded(ctx, x - 200, 700, 400, 30, 6); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 3)
        for lx in (x - 180, x + 160):
            ctx.rectangle(lx, 730, 20, 150); ctx.set_source_rgb(*WOOD_D); ctx.fill()


def cubierta_primera(ctx, lt):
    """Salón de primera clase con piscina y gimnasio."""
    _grad(ctx, (0.88, 0.82, 0.70), (0.78, 0.70, 0.56), 0, 880)
    for x in range(60, W, 240):
        ctx.rectangle(x, 120, 40, 760); ctx.set_source_rgb(0.96, 0.92, 0.82); ctx.fill_preserve(); _outline(ctx, 2)
        ctx.rectangle(x - 10, 110, 60, 20); ctx.set_source_rgb(*GOLD); ctx.fill()
    for x in (400, 960, 1520):
        ctx.arc(x, 80, 40, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.95, 0.7); ctx.fill()
        glow(ctx, x, 90, 220, (1, 0.9, 0.6), 0.3)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.75, 0.62, 0.45); ctx.fill()
    for x in range(0, W, 80):
        for y in range(880, H, 80):
            if (x // 80 + y // 80) % 2:
                ctx.rectangle(x, y, 80, 80); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()


def sala_radio(ctx, lt):
    _grad(ctx, (0.75, 0.72, 0.65), (0.62, 0.58, 0.52), 0, 880)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.45, 0.35, 0.25); ctx.fill()
    rounded(ctx, 700, 640, 1000, 40, 6); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)
    for lx in (730, 1650):
        ctx.rectangle(lx, 680, 24, 200); ctx.set_source_rgb(*WOOD_D); ctx.fill()
    for k in range(3):
        rounded(ctx, 760 + k * 300, 300, 240, 300, 10); ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill_preserve(); _outline(ctx, 3)
        for j in range(4):
            ctx.arc(800 + k * 300 + j * 50, 360, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.75, 0.45); ctx.fill()
        for j in range(3):
            ctx.arc(820 + k * 300 + j * 70, 480, 26, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.9, 0.85); ctx.fill_preserve(); _outline(ctx, 2)
    for k in range(6):
        on = (lt * 3 + k) % 2 < 1
        ctx.arc(800 + k * 150, 260, 8, 0, 2 * math.pi); ctx.set_source_rgb(*((1, 0.3, 0.2) if on else (0.3, 0.1, 0.1))); ctx.fill()


def cubierta_noche(ctx, lt, tilt=0.0, ice=0.0):
    """Cubierta exterior de noche (con barandilla y botes)."""
    oceano_noche(ctx, lt)
    ctx.save(); ctx.translate(960, 540); ctx.rotate(tilt); ctx.translate(-960, -540)
    ctx.rectangle(-200, 880, W + 400, 400); ctx.set_source_rgb(0.42, 0.32, 0.22); ctx.fill()
    for k in range(0, W + 200, 90):
        ctx.move_to(k - 100, 880); ctx.line_to(k - 100, 1300); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-200, 640); ctx.line_to(W + 200, 640); ctx.set_source_rgb(0.85, 0.85, 0.80); ctx.set_line_width(10); ctx.stroke()
    for k in range(0, W + 200, 60):
        ctx.move_to(k - 100, 640); ctx.line_to(k - 100, 880); ctx.set_source_rgb(0.85, 0.85, 0.80); ctx.set_line_width(5); ctx.stroke()
    if ice > 0:
        rnd = random.Random(4)
        for _ in range(14):
            x, y = rnd.uniform(200, 1800), rnd.uniform(900, 1040)
            ctx.move_to(x - 30, y); ctx.line_to(x - 10, y - 30); ctx.line_to(x + 25, y - 20); ctx.line_to(x + 30, y + 6); ctx.close_path()
            ctx.set_source_rgba(*ICE, ice); ctx.fill_preserve(); ctx.set_source_rgba(0.1, 0.1, 0.1, ice); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def cofa(ctx, lt):
    """Vigía en la cofa, de noche."""
    oceano_noche(ctx, lt)
    ctx.move_to(960, H); ctx.line_to(960, 700); ctx.set_source_rgb(0.30, 0.22, 0.14); ctx.set_line_width(40); ctx.stroke()
    rounded(ctx, 640, 640, 640, 160, 16); ctx.set_source_rgb(0.35, 0.26, 0.16); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.move_to(640, 640); ctx.line_to(1280, 640); ctx.set_source_rgb(0.85, 0.85, 0.80); ctx.set_line_width(8); ctx.stroke()


def fondo_mar(ctx, lt):
    _grad(ctx, (0.02, 0.06, 0.12), (0.0, 0.01, 0.03), 0, H)
    for k in range(20):
        rnd = random.Random(k)
        bx = rnd.uniform(0, W); by = (H - (lt * 30 + rnd.uniform(0, 900)) % 900)
        ctx.arc(bx, by, rnd.uniform(2, 5), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    ctx.move_to(0, 900); ctx.curve_to(600, 860, 1300, 920, W, 880); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(0.12, 0.12, 0.12); ctx.fill()
