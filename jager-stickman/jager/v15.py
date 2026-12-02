"""Personajes, objetos y decorados del vídeo 15 (¿Sobrevivirías un día en el Lejano Oeste?)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import fire, smoke  # noqa: F401

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
DUST = (0.86, 0.72, 0.52)
DUST_D = (0.70, 0.55, 0.36)
WOOD = (0.55, 0.36, 0.20)
WOOD_D = (0.38, 0.24, 0.13)
WOOD_L = (0.72, 0.52, 0.32)
LEATHER = (0.50, 0.30, 0.16)
BANDANA = (0.80, 0.15, 0.15)
HAT = (0.55, 0.38, 0.22)
SKY_DAY = ((0.50, 0.75, 0.95), (0.98, 0.88, 0.70))
CANVAS = (0.95, 0.92, 0.82)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# Ropa de vaquero (sobre Jager o sobre extras)
# =============================================================================
def cowboy_hat(ctx, hx, hy, R, col=HAT, tilt=0.0, lift=0.0):
    """Sombrero vaquero sobre una cabeza de centro (hx, hy) y radio R."""
    ctx.save(); ctx.translate(hx, hy - R * 0.72 - lift); ctx.rotate(tilt)
    ctx.move_to(-R * 1.55, R * 0.05); ctx.curve_to(-R * 1.4, -R * 0.25, -R * 1.1, -R * 0.05, -R * 0.75, -R * 0.08)
    ctx.line_to(R * 0.75, -R * 0.08); ctx.curve_to(R * 1.1, -R * 0.05, R * 1.4, -R * 0.25, R * 1.55, R * 0.05)
    ctx.curve_to(R * 0.8, R * 0.22, -R * 0.8, R * 0.22, -R * 1.55, R * 0.05); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, max(2.5, R * 0.06))
    ctx.move_to(-R * 0.72, -R * 0.08); ctx.curve_to(-R * 0.8, -R * 0.9, -R * 0.3, -R * 0.95, 0, -R * 0.72)
    ctx.curve_to(R * 0.3, -R * 0.95, R * 0.8, -R * 0.9, R * 0.72, -R * 0.08); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, max(2.5, R * 0.06))
    ctx.rectangle(-R * 0.72, -R * 0.28, R * 1.44, R * 0.16); ctx.set_source_rgb(*lerp_col(col, (0, 0, 0), 0.45)); ctx.fill()
    ctx.restore()


def bandana(ctx, jj, s, col=BANDANA):
    nx, ny = jj["neck"]
    k = s / 1.9
    ctx.move_to(nx - 34 * k, ny + 8 * k); ctx.line_to(nx + 34 * k, ny + 8 * k); ctx.line_to(nx, ny + 50 * k); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 2.5)
    for dx in (-14, 0, 14):
        ctx.arc(nx + dx * k, ny + 22 * k, 3 * k, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()


def jager_cowboy(ctx, jp, hat_lift=0.0, hat_col=HAT, belt=True):
    """Viste a Jager de vaquero: sombrero, pañuelo y cinturón (se sigue viendo la camiseta del 69)."""
    from .rig import world_joints
    jj = world_joints(jp)
    hx, hy = jj["head"]
    R = 40 * jp.scale
    bandana(ctx, jj, jp.scale)
    if belt:
        px, py = jj["hip"]
        k = jp.scale / 1.9
        ctx.rectangle(px - 46 * k, py - 26 * k, 92 * k, 14 * k); ctx.set_source_rgb(*LEATHER); ctx.fill_preserve(); _o(ctx, 2)
        ctx.rectangle(px - 10 * k, py - 28 * k, 20 * k, 18 * k); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 2)
    cowboy_hat(ctx, hx, hy, R, hat_col, 0.0, hat_lift)


def cowboy(ctx, x, ground, lt=0.0, s=1.5, facing=1, expr="feliz", name=None, kind="basico", hat=HAT, bandana_col=BANDANA,
           skin=None, mustache=False, chaps=False, sombrero_mex=False):
    """Vaquero de la caravana (extra): sombrero, pañuelo; opcional bigote, zahones o sombrero mexicano."""
    from .extras import draw_extra
    from .poses import pose as _pose
    from .rig import Pose, world_joints
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr)
    if name:
        p = _pose(name, p, expr=expr)
    draw_extra(ctx, p, kind)
    jj = world_joints(p)
    hx, hy = jj["head"]
    R = 40 * s
    if skin:
        ctx.save(); ctx.arc(hx, hy, R * 0.97, 0, 2 * math.pi); ctx.clip()
        ctx.set_source_rgba(*skin, 0.85); ctx.paint(); ctx.restore()
    if chaps:
        for sd in ("l", "r"):
            kx, ky = jj[f"knee_{sd}"]; px, py = jj[f"hip_{sd}"]
            ctx.move_to(px, py); ctx.line_to(kx, ky); ctx.line_to(*jj[f"ankle_{sd}"])
            ctx.set_source_rgb(*LEATHER); ctx.set_line_width(20 * s / 1.9); ctx.set_line_cap(1); ctx.stroke()
    bandana(ctx, jj, s, bandana_col)
    if mustache:
        side = 0.3 * facing if facing in (1, -1) else 0
        ctx.move_to(hx + side * R - R * 0.35, hy + R * 0.38); ctx.curve_to(hx + side * R - R * 0.1, hy + R * 0.22, hx + side * R + R * 0.1, hy + R * 0.22, hx + side * R + R * 0.35, hy + R * 0.38)
        ctx.set_source_rgb(*INK); ctx.set_line_width(R * 0.12); ctx.set_line_cap(1); ctx.stroke()
    if sombrero_mex:
        ctx.save(); ctx.translate(hx, hy - R * 0.75)
        _ell(ctx, 0, 0, R * 2.1, R * 0.38); ctx.set_source_rgb(0.85, 0.70, 0.40); ctx.fill_preserve(); _o(ctx, 3)
        ctx.move_to(-R * 0.6, 0); ctx.curve_to(-R * 0.6, -R * 1.2, R * 0.6, -R * 1.2, R * 0.6, 0); ctx.close_path()
        ctx.set_source_rgb(0.85, 0.70, 0.40); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(-R * 0.6, -R * 0.3, R * 1.2, R * 0.15); ctx.set_source_rgb(0.75, 0.15, 0.15); ctx.fill()
        ctx.restore()
    else:
        cowboy_hat(ctx, hx, hy, R, hat)
    return p


# =============================================================================
# Animales
# =============================================================================
def tostada(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0, mood="odio", saddle=True, kick=0.0):
    """Tostada, el caballo de Jager. Color tostada, cejas de enfado y orejas hacia atrás: le odia."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    col, col_d = (0.82, 0.58, 0.32), (0.55, 0.36, 0.18)
    sw = math.sin(lt * 7) * walk
    legs = 150
    for k, lx in enumerate((-115, -80, 80, 115)):
        a = sw * 0.4 * (1 if k % 2 else -1)
        if k < 2 and kick > 0:
            a = -0.9 * kick * (1 if k == 0 else 0.6)
        ctx.save(); ctx.translate(lx, -legs); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.line_to(0, legs - 14); ctx.set_source_rgb(*col_d); ctx.set_line_width(20); ctx.stroke()
        ctx.rectangle(-13, legs - 20, 26, 20); ctx.set_source_rgb(0.2, 0.16, 0.12); ctx.fill()
        ctx.restore()
    ctx.move_to(-150, -legs - 40); ctx.curve_to(-210, -legs - 20, -220, -legs + 40, -190, -legs + 70 + 10 * math.sin(lt * 3))
    ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.set_line_width(22); ctx.set_line_cap(1); ctx.stroke()        # cola
    _ell(ctx, 0, -legs - 40, 160, 72); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    if saddle:
        ctx.move_to(-60, -legs - 100); ctx.curve_to(-40, -legs - 130, 40, -legs - 130, 60, -legs - 104)
        ctx.line_to(50, -legs - 70); ctx.line_to(-50, -legs - 70); ctx.close_path()
        ctx.set_source_rgb(*LEATHER); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(-58, -legs - 78, 116, 52); ctx.set_source_rgb(0.75, 0.20, 0.18); ctx.fill_preserve(); _o(ctx, 2)
        ctx.arc(40, -legs - 128, 9, 0, 2 * math.pi); ctx.set_source_rgb(*LEATHER); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(110, -legs - 70); ctx.line_to(175, -legs - 190); ctx.set_source_rgb(*col); ctx.set_line_width(66); ctx.stroke()     # cuello
    ctx.move_to(100, -legs - 110); ctx.line_to(150, -legs - 210); ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.set_line_width(20); ctx.stroke()  # crin
    _ell(ctx, 225, -legs - 200, 82, 44); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)       # cabeza
    _ell(ctx, 280, -legs - 190, 30, 26); ctx.set_source_rgb(0.92, 0.75, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(292, -legs - 196, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ear = 0.7 if mood == "odio" else -0.2
    for dx in (0, 22):
        ctx.save(); ctx.translate(185 + dx, -legs - 238); ctx.rotate(ear)
        ctx.move_to(-10, 0); ctx.line_to(0, -38); ctx.line_to(10, 0); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
        ctx.restore()
    ctx.arc(225, -legs - 212, 12, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(229, -legs - 210, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if mood == "odio":                                          # ceja de enfado
        ctx.move_to(205, -legs - 236); ctx.line_to(248, -legs - 222); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(262, -legs - 172); ctx.line_to(296, -legs - 178); _o(ctx, 4)                      # boca torcida
    elif mood == "feliz":
        ctx.move_to(258, -legs - 176); ctx.curve_to(272, -legs - 166, 288, -legs - 166, 298, -legs - 178); _o(ctx, 4)
    ctx.restore()


def longhorn(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0, col=None, scared=0.0, mouth=0.0):
    """Vaca de cuernos largos de Texas."""
    rnd = random.Random(int(x) % 97)
    col = col or rnd.choice(((0.78, 0.50, 0.30), (0.62, 0.40, 0.25), (0.92, 0.86, 0.75), (0.45, 0.30, 0.22)))
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    sw = math.sin(lt * 7 + x) * walk
    for k, lx in enumerate((-80, -55, 55, 80)):
        a = sw * 0.4 * (1 if k % 2 else -1)
        ctx.save(); ctx.translate(lx, -100); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.line_to(0, 100); ctx.set_source_rgb(*lerp_col(col, (0, 0, 0), 0.35)); ctx.set_line_width(16); ctx.stroke()
        ctx.restore()
    _ell(ctx, 0, -125, 115, 55); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, -30, -140, 30, 18); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.move_to(-112, -130); ctx.curve_to(-140, -110, -140, -80, -130, -60); _o(ctx, 4)                    # cola
    _ell(ctx, 135, -150, 42, 34); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(118, -178); ctx.curve_to(70, -210, 40, -190, 20, -225); ctx.move_to(150, -180); ctx.curve_to(200, -210, 230, -190, 250, -225)
    ctx.set_source_rgb(0.95, 0.92, 0.82); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
    _ell(ctx, 160, -132, 22, 16); ctx.set_source_rgb(0.95, 0.70, 0.70); ctx.fill_preserve(); _o(ctx, 2)
    r = 6 + 5 * scared
    ctx.arc(140, -158, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 1.5)
    ctx.arc(142, -158, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if mouth > 0:
        _ell(ctx, 165, -118, 10, 8 * mouth); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def herd(ctx, lt, x0, x1, ground, n=10, s=0.6, walk=1.0, facing=1, seed=1, scared=0.0, dx=0.0):
    rnd = random.Random(seed)
    items = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rnd.uniform(-0.3, 0.3)) / max(1, n - 1)
        g = ground + rnd.uniform(-40, 40)
        items.append((g, x))
    for g, x in sorted(items):
        longhorn(ctx, x + dx, g, s * (0.85 + 0.3 * (g - ground + 40) / 80), lt, facing, walk, None, scared)


def camel(ctx, x, ground, s=1.0, lt=0.0, facing=1, walk=0.0, spit=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    col, col_d = (0.82, 0.66, 0.42), (0.62, 0.48, 0.28)
    sw = math.sin(lt * 5) * walk
    for k, lx in enumerate((-90, -60, 70, 100)):
        a = sw * 0.35 * (1 if k % 2 else -1)
        ctx.save(); ctx.translate(lx, -170); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.line_to(0, 170); ctx.set_source_rgb(*col_d); ctx.set_line_width(18); ctx.stroke()
        ctx.restore()
    _ell(ctx, 0, -200, 140, 60); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-90, -230); ctx.curve_to(-60, -330, 40, -330, 70, -230); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(120, -210); ctx.curve_to(200, -230, 200, -330, 220, -370); ctx.set_source_rgb(*col); ctx.set_line_width(44); ctx.set_line_cap(1); ctx.stroke()
    _ell(ctx, 250, -375, 52, 30); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(250, -385, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(240, -400); ctx.line_to(265, -395); _o(ctx, 4)                                     # ceja chula
    ctx.move_to(285, -362); ctx.curve_to(292, -356, 300, -360, 302, -368); _o(ctx, 3)
    if spit > 0:
        for k in range(6):
            ctx.arc(310 + 160 * spit + k * 14, -365 + 30 * spit * spit + (k % 2) * 6, 7, 0, 2 * math.pi)
            ctx.set_source_rgba(0.85, 0.95, 0.85, 1 - spit * 0.5); ctx.fill()
    ctx.restore()


# =============================================================================
# Objetos
# =============================================================================
def saddle_pillow(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.curve_to(-70, -60, 70, -60, 90, 0); ctx.line_to(70, 30); ctx.line_to(-70, 30); ctx.close_path()
    ctx.set_source_rgb(*LEATHER); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(55, -50, 14, 0, 2 * math.pi); ctx.set_source_rgb(*LEATHER); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def blanket(ctx, x, y, w=380, h=60, col=(0.55, 0.20, 0.18)):
    rounded(ctx, x - w / 2, y - h / 2, w, h, 14); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        ctx.rectangle(x - w / 2 + 30 + k * (w - 60) / 3, y - h / 2, 14, h); ctx.set_source_rgba(1, 0.85, 0.5, 0.6); ctx.fill()


def music_notes(ctx, x, y, lt, n=4, col=(1, 1, 1)):
    for k in range(n):
        u = (lt * 0.5 + k / n) % 1
        px, py = x + 60 * math.sin(u * 6 + k) + k * 20, y - 220 * u
        ctx.save(); ctx.translate(px, py); ctx.scale(1.4, 1.4)
        _ell(ctx, 0, 0, 12, 9); ctx.set_source_rgba(*col, 1 - u); ctx.fill()
        ctx.rectangle(9, -44, 5, 44); ctx.fill()
        if k % 2:
            ctx.rectangle(9, -44, 22, 7); ctx.fill()
        ctx.restore()


def chuckwagon(ctx, x, ground, s=1.0, open_box=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for wx in (-200, 200):
        ctx.arc(wx, -70, 70, 0, 2 * math.pi); ctx.set_source_rgb(*WOOD); ctx.set_line_width(12); ctx.stroke()
        for k in range(8):
            a = k * math.pi / 4
            ctx.move_to(wx, -70); ctx.line_to(wx + math.cos(a) * 66, -70 + math.sin(a) * 66)
        ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-280, -220, 560, 110); ctx.set_source_rgb(*WOOD_L); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(5):                                          # lona
        x0 = -260 + k * 130
        ctx.move_to(x0, -220); ctx.curve_to(x0, -340, x0 + 120, -340, x0 + 120, -220)
    ctx.move_to(-280, -220); ctx.curve_to(-280, -380, 280, -380, 280, -220); ctx.close_path()
    ctx.set_source_rgb(*CANVAS); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(4):
        xx = -200 + k * 135
        ctx.move_to(xx, -225); ctx.curve_to(xx, -330, xx, -330, xx, -350); ctx.set_source_rgba(0.6, 0.55, 0.45, 0.7); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.translate(280, -110); ctx.rotate(-1.4 * open_box)                                   # caja-cocina abatible
    ctx.rectangle(0, -10, 160, 14); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    ctx.rectangle(240, -220, 80, 110); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 3)
    for r in range(3):
        for c in range(2):
            ctx.rectangle(248 + c * 36, -212 + r * 34, 28, 26); ctx.set_source_rgb(*WOOD_L); ctx.fill_preserve(); _o(ctx, 1.5)
    ctx.restore()


def bean_plate(ctx, x, y, s=1.0, lt=0.0, steam=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 90, 26); ctx.set_source_rgb(0.75, 0.75, 0.80); ctx.fill_preserve(); _o(ctx, 3)
    rnd = random.Random(3)
    for _ in range(22):
        _ell(ctx, rnd.uniform(-60, 60), rnd.uniform(-14, 6), 9, 6); ctx.set_source_rgb(0.55, 0.25, 0.15); ctx.fill_preserve(); _o(ctx, 1)
    ctx.restore()
    if steam:
        for k in range(3):
            u = (lt * 0.6 + k / 3) % 1
            ctx.move_to(x - 30 + k * 30, y - 20 - 80 * u); ctx.curve_to(x - 45 + k * 30, y - 40 - 80 * u, x - 15 + k * 30, y - 60 - 80 * u, x - 30 + k * 30, y - 80 - 80 * u)
            ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - u)); ctx.set_line_width(5); ctx.stroke()


def coffee_pot(ctx, x, y, s=1.0, horseshoe=False, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(-45, -150); ctx.line_to(45, -150); ctx.line_to(60, 0); ctx.close_path()
    ctx.set_source_rgb(0.25, 0.42, 0.55); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-50, -170, 100, 22); ctx.set_source_rgb(0.20, 0.35, 0.46); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(60, -40); ctx.curve_to(110, -50, 100, -120, 50, -120); _o(ctx, 8)
    ctx.move_to(-48, -110); ctx.line_to(-100, -150); _o(ctx, 10)
    rnd = random.Random(2)
    for _ in range(10):
        ctx.arc(rnd.uniform(-40, 40), rnd.uniform(-130, -20), 3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    if horseshoe:
        ctx.save(); ctx.translate(0, -200 + 6 * math.sin(lt * 3)); ctx.rotate(0.2 * math.sin(lt * 2))
        ctx.arc(0, 0, 38, math.pi * 0.15, math.pi * 0.85, ) if False else None
        ctx.arc_negative(0, 10, 40, math.pi * 0.2, math.pi * 0.8)
        ctx.set_source_rgb(0.55, 0.55, 0.60); ctx.set_line_width(16); ctx.stroke()
        ctx.restore()
    ctx.restore()


def revolver(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-10, -12, 110, 20); ctx.set_source_rgb(0.55, 0.57, 0.62); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, 0, 28, 22); ctx.set_source_rgb(0.50, 0.52, 0.58); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-20, 10); ctx.curve_to(-30, 50, -60, 70, -60, 80); ctx.line_to(-24, 80); ctx.curve_to(-20, 60, -6, 40, 8, 14)
    ctx.close_path(); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def gun_sign(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.03)
    ctx.rectangle(-8, 0, 16, 260); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -260, -170, 520, 190, 8); ctx.set_source_rgb(*WOOD_L); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, "PROHIBIDO", 0, -120, 54, INK, "Inter Display", outline=0)
    text_center(ctx, "LLEVAR ARMAS", 0, -60, 48, RED, "Inter Display", outline=0)
    text_center(ctx, "DE FUEGO", 0, -12, 40, INK, "Inter Display", outline=0)
    ctx.restore()


def gun_rack(ctx, x, y, s=1.0, n=6):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-260, -20, 520, 30); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(n):
        revolver(ctx, -220 + k * 85, 60, 0.6, 1.4)
        ctx.arc(-220 + k * 85, -5, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def bathtub(ctx, x, ground, s=1.0, dirt=0.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-230, -170); ctx.curve_to(-230, -20, -200, 0, -150, 0); ctx.line_to(150, 0); ctx.curve_to(200, 0, 230, -20, 230, -170); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.76, 0.80); ctx.fill_preserve(); _o(ctx, 5)
    _ell(ctx, 0, -168, 228, 26); ctx.set_source_rgb(*lerp_col((0.70, 0.85, 0.95), (0.45, 0.35, 0.20), dirt)); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.arc(-150 + k * 75, -168, 12 + 4 * math.sin(lt * 3 + k), math.pi, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - dirt)); ctx.fill()
    if dirt > 0.4:
        for k in range(3):
            u = (lt * 0.6 + k / 3) % 1
            ctx.move_to(-60 + k * 60, -190 - 100 * u); ctx.curve_to(-80 + k * 60, -210 - 100 * u, -40 + k * 60, -230 - 100 * u, -60 + k * 60, -250 - 100 * u)
            ctx.set_source_rgba(0.45, 0.65, 0.25, (1 - u) * dirt); ctx.set_line_width(7); ctx.stroke()
    for fx in (-170, 170):
        ctx.move_to(fx, 0); ctx.line_to(fx - 10, 30); _o(ctx, 8)
    ctx.restore()


def stetson(ctx, x, y, s=1.0, water=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    cowboy_hat(ctx, 0, 70, 100, (0.85, 0.75, 0.55))
    if water > 0:
        ctx.save(); ctx.translate(0, 0); ctx.rotate(math.pi)
        ctx.restore()
    ctx.restore()


def dentist_chair(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-20, -160, 40, 160); ctx.set_source_rgb(0.30, 0.30, 0.34); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -150, -230, 300, 70, 20); ctx.set_source_rgb(0.55, 0.12, 0.14); ctx.fill_preserve(); _o(ctx, 4)
    ctx.save(); ctx.translate(-140, -220); ctx.rotate(-1.15)
    rounded(ctx, 0, -30, 300, 60, 20); ctx.set_source_rgb(0.55, 0.12, 0.14); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    ctx.move_to(150, -200); ctx.line_to(240, -140); ctx.set_source_rgb(0.55, 0.12, 0.14); ctx.set_line_width(40); ctx.stroke()
    rounded(ctx, -70, -10, 140, 20, 8); ctx.set_source_rgb(0.30, 0.30, 0.34); ctx.fill()
    ctx.restore()


def pliers(ctx, x, y, s=1.0, ang=0.0, open_=0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.rotate(d * open_ * 0.3)
        ctx.move_to(0, 0); ctx.line_to(-140, d * 14); ctx.set_source_rgb(0.65, 0.67, 0.72); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(60, -d * 8); ctx.set_line_width(18); ctx.stroke()
        ctx.restore()
    ctx.arc(0, 0, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def drill(ctx, x, y, s=1.0, lt=0.0):
    """Torno de pedal: rueda, correa y punta que vibra."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-10, 0, 20, 300); ctx.set_source_rgb(0.30, 0.30, 0.34); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, 260, 60, 0, 2 * math.pi); ctx.set_source_rgb(0.40, 0.40, 0.45); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); ctx.translate(0, 260); ctx.rotate(lt * 8)
    for k in range(4):
        ctx.move_to(0, 0); ctx.line_to(math.cos(k * math.pi / 2) * 56, math.sin(k * math.pi / 2) * 56)
    ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    ctx.move_to(0, 0); ctx.curve_to(80, -60, 160, -60, 200, -10 + 4 * math.sin(lt * 60)); ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def tonic(ctx, x, y, s=1.0, label="TÓNICO"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(-40, -110); ctx.curve_to(-40, -140, -16, -150, -16, -170); ctx.line_to(16, -170)
    ctx.curve_to(16, -150, 40, -140, 40, -110); ctx.line_to(40, 0); ctx.close_path()
    ctx.set_source_rgb(0.40, 0.22, 0.12); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-14, -196, 28, 28); ctx.set_source_rgb(0.75, 0.60, 0.40); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -34, -95, 68, 70, 6); ctx.set_source_rgb(0.96, 0.90, 0.72); ctx.fill_preserve(); _o(ctx, 2)
    text_center(ctx, label, 0, -70, 13, RED, "Inter Display", outline=0)
    text_center(ctx, "CURA", 0, -50, 12, INK, "Inter Display", outline=0)
    text_center(ctx, "TODO", 0, -35, 12, INK, "Inter Display", outline=0)
    ctx.restore()


def whisky(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-36, 0); ctx.line_to(-36, -120); ctx.curve_to(-36, -140, -14, -150, -14, -190); ctx.line_to(14, -190)
    ctx.curve_to(14, -150, 36, -140, 36, -120); ctx.line_to(36, 0); ctx.close_path()
    ctx.set_source_rgb(0.62, 0.38, 0.12); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -30, -90, 60, 50, 6); ctx.set_source_rgb(0.96, 0.90, 0.72); ctx.fill_preserve(); _o(ctx, 2)
    text_center(ctx, "XXX", 0, -66, 18, INK, "Inter Display", outline=0)
    ctx.restore()


def money(ctx, x, y, s=1.0, amount="30 $"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.08)
    rounded(ctx, -120, -55, 240, 110, 10); ctx.set_source_rgb(0.55, 0.75, 0.50); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -105, -42, 210, 84, 8); ctx.set_source_rgb(0.75, 0.88, 0.70); ctx.fill_preserve(); _o(ctx, 2)
    text_center(ctx, amount, 0, 0, 46, INK, "Inter Display", outline=0)
    ctx.restore()


def bedbug(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x + 3 * math.sin(lt * 20 + x), y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 14, 10); ctx.set_source_rgb(0.55, 0.25, 0.15); ctx.fill_preserve(); _o(ctx, 2)
    for i in range(3):
        for d in (-1, 1):
            ctx.move_to(-6 + i * 6, 0); ctx.line_to(-10 + i * 6, d * 16); _o(ctx, 2)
    ctx.restore()


def wanted_poster(ctx, x, y, s=1.0, name="TOSTADA", reward="5 $", draw=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.04)
    rounded(ctx, -170, -230, 340, 460, 6); ctx.set_source_rgb(0.94, 0.86, 0.64); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "SE BUSCA", 0, -185, 50, INK, "Inter Display", outline=0)
    ctx.rectangle(-120, -150, 240, 200); ctx.set_source_rgb(0.85, 0.76, 0.55); ctx.fill_preserve(); _o(ctx, 3)
    if draw:
        ctx.save(); ctx.rectangle(-120, -150, 240, 200); ctx.clip(); draw(ctx); ctx.restore()
    text_center(ctx, name, 0, 100, 40, INK, "Inter Display", outline=0)
    text_center(ctx, "RECOMPENSA: " + reward, 0, 160, 28, RED, "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Decorados
# =============================================================================
def _mesas(ctx, base, col, seed=1):
    rnd = random.Random(seed)
    x = -50
    while x < W:
        w = rnd.uniform(160, 320); h = rnd.uniform(120, 260)
        ctx.move_to(x, base); ctx.line_to(x + 30, base - h); ctx.line_to(x + w - 30, base - h); ctx.line_to(x + w, base); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill()
        x += w + rnd.uniform(60, 260)


def pradera(ctx, lt, t=0.5, dust=0.0):
    """t: 0 noche, 0.25 amanecer, 0.5 mediodía, 0.75 tarde, 1 anochecer."""
    if t < 0.15 or t > 0.95:
        top, bot = (0.05, 0.06, 0.15), (0.15, 0.14, 0.28)
    elif t < 0.35:
        top, bot = (0.45, 0.55, 0.80), (1.0, 0.70, 0.45)
    elif t < 0.7:
        top, bot = SKY_DAY
    else:
        top, bot = (0.55, 0.50, 0.75), (1.0, 0.60, 0.35)
    _grad(ctx, top, bot, 0, 760)
    night = t < 0.15 or t > 0.95
    if night:
        rnd = random.Random(1)
        for _ in range(110):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 600), rnd.uniform(1, 2.6), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 0.9, 0.5 + 0.5 * math.sin(lt * 2 + rnd.random() * 6)); ctx.fill()
        ctx.arc(1600, 150, 55, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.96, 0.88); ctx.fill()
        glow(ctx, 1600, 150, 240, (0.8, 0.85, 1.0), 0.3)
    else:
        sx = lerp_col((200, 700), (1700, 650), t) if False else (200 + 1500 * t, 650 - 520 * math.sin(t * math.pi))
        glow(ctx, sx[0], sx[1], 320, (1.0, 0.85, 0.45), 0.5)
        ctx.arc(sx[0], sx[1], 60, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.88, 0.45); ctx.fill()
    _mesas(ctx, 760, lerp_col((0.75, 0.45, 0.30), (0.12, 0.10, 0.18), 1.0 if night else 0.0), 3)
    ground = lerp_col(DUST, (0.18, 0.16, 0.20), 1.0 if night else 0.0)
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(*ground); ctx.fill()
    rnd = random.Random(4)
    for _ in range(26):                                         # matojos
        x, y = rnd.uniform(0, W), rnd.uniform(790, 1060)
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.35
            ctx.move_to(x, y); ctx.line_to(x + math.cos(ang) * 26, y + math.sin(ang) * 26)
        ctx.set_source_rgb(*lerp_col((0.55, 0.55, 0.30), (0.15, 0.18, 0.15), 1.0 if night else 0.0)); ctx.set_line_width(4); ctx.stroke()
    if dust > 0:
        for k in range(10):
            u = (lt * 0.3 + k / 10) % 1
            _ell(ctx, (k * 220 + lt * 80) % (W + 200) - 100, 880 - 80 * u, 140 + 80 * u, 60 + 30 * u)
            ctx.set_source_rgba(*DUST, 0.55 * dust * (1 - u)); ctx.fill()


def campamento(ctx, lt, t=0.2):
    pradera(ctx, lt, t)
    from .props import fire as _fire
    ctx.save(); ctx.translate(1450, 900)
    for k in range(6):
        a = k * math.pi / 3
        _ell(ctx, math.cos(a) * 70, math.sin(a) * 18, 24, 14); ctx.set_source_rgb(0.45, 0.43, 0.42); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()
    _fire(ctx, 1450, 900, 120, 150, lt, 0.9)
    glow(ctx, 1450, 860, 300, (1.0, 0.6, 0.2), 0.4)


def rio(ctx, lt):
    pradera(ctx, lt, 0.5)
    ctx.move_to(0, 820); ctx.curve_to(600, 780, 1300, 860, W, 800); ctx.line_to(W, 1000); ctx.curve_to(1300, 1040, 600, 960, 0, 1000); ctx.close_path()
    ctx.set_source_rgb(0.40, 0.55, 0.62); ctx.fill()
    for k in range(14):
        x0 = (lt * 120 + k * 143) % W
        ctx.move_to(x0, 860 + (k % 4) * 32); ctx.line_to(x0 + 70, 860 + (k % 4) * 32); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(4); ctx.stroke()


def _false_front(ctx, x, w, h, col, sign, base=820):
    ctx.rectangle(x, base - h, w, h); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(int(w / 26)):
        ctx.move_to(x + k * 26, base - h); ctx.line_to(x + k * 26, base); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(2); ctx.stroke()
    rounded(ctx, x + 20, base - h + 20, w - 40, 60, 6); ctx.set_source_rgb(0.96, 0.90, 0.72); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, sign, x + w / 2, base - h + 50, 30 if len(sign) < 12 else 24, INK, "Inter Display", outline=0)
    ctx.rectangle(x + w / 2 - 40, base - 180, 80, 180); ctx.set_source_rgb(0.25, 0.16, 0.10); ctx.fill_preserve(); _o(ctx, 3)
    for wx in (x + 40, x + w - 110):
        if wx + 70 < x + w and wx > x:
            ctx.rectangle(wx, base - h + 120, 70, 80); ctx.set_source_rgb(0.30, 0.40, 0.50); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(x - 10, base - 220, w + 20, 16); ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 2)   # porche


def dodge_city(ctx, lt, dusk=0.0, sign=False):
    _grad(ctx, lerp_col(SKY_DAY[0], (0.35, 0.30, 0.55), dusk), lerp_col(SKY_DAY[1], (1.0, 0.55, 0.30), dusk), 0, 820)
    _mesas(ctx, 820, lerp_col((0.80, 0.55, 0.40), (0.45, 0.30, 0.35), dusk), 9)
    shops = [(40, 330, 430, (0.72, 0.50, 0.32), "SALOON"), (400, 300, 380, (0.62, 0.42, 0.30), "BARBERÍA"),
             (730, 280, 470, (0.80, 0.62, 0.40), "HOTEL"), (1040, 320, 400, (0.55, 0.38, 0.26), "DENTISTA"),
             (1390, 260, 360, (0.70, 0.55, 0.38), "SHERIFF"), (1680, 300, 420, (0.62, 0.45, 0.30), "BANCO")]
    for x, w, h, c, s in shops:
        _false_front(ctx, x, w, h, lerp_col(c, (0.25, 0.18, 0.20), dusk * 0.6), s)
    ctx.rectangle(0, 820, W, 260); ctx.set_source_rgb(*lerp_col(DUST, (0.45, 0.35, 0.30), dusk)); ctx.fill()
    ctx.rectangle(0, 820, W, 30); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)                     # acera de tablas
    for k in range(0, W, 60):
        ctx.move_to(k, 820); ctx.line_to(k, 850); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(2); ctx.stroke()
    if sign:
        gun_sign(ctx, 1500, 860, 0.8)


def interior(ctx, lt, kind="saloon"):
    pal = {"saloon": ((0.55, 0.35, 0.22), (0.40, 0.25, 0.15)), "barberia": ((0.82, 0.78, 0.70), (0.68, 0.62, 0.55)),
           "dentista": ((0.78, 0.80, 0.74), (0.62, 0.65, 0.58)), "hotel": ((0.70, 0.55, 0.45), (0.55, 0.40, 0.30)),
           "sheriff": ((0.75, 0.62, 0.45), (0.60, 0.48, 0.32))}[kind]
    _grad(ctx, pal[0], pal[1], 0, 860)
    for k in range(0, W, 90):
        ctx.move_to(k, 0); ctx.line_to(k, 860); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(*WOOD_D); ctx.fill()
    for k in range(0, W, 140):
        ctx.move_to(k, 860); ctx.line_to(k - 60, H); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)
    if kind == "saloon":
        ctx.rectangle(1100, 600, 820, 260); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
        ctx.rectangle(1080, 580, 860, 30); ctx.set_source_rgb(*WOOD_L); ctx.fill_preserve(); _o(ctx, 3)
        for k in range(8):
            whisky(ctx, 1180 + k * 90, 300, 0.55)
        ctx.rectangle(1100, 300, 820, 12); ctx.set_source_rgb(*WOOD_D); ctx.fill()
        ctx.rectangle(200, 120, 300, 200); ctx.set_source_rgb(0.85, 0.78, 0.60); ctx.fill_preserve(); _o(ctx, 5)
        text_center(ctx, "WHISKY 25¢", 350, 220, 40, INK, "Inter Display", outline=0)
    elif kind == "barberia":
        for k in range(3):
            ctx.rectangle(240 + k * 480, 160, 300, 220); ctx.set_source_rgb(0.85, 0.90, 0.95); ctx.fill_preserve(); _o(ctx, 4)
        ctx.rectangle(1800, 120, 40, 360); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
        for k in range(6):
            ctx.move_to(1800, 140 + k * 60); ctx.line_to(1840, 110 + k * 60); ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.set_line_width(10); ctx.stroke()
        rounded(ctx, 80, 500, 360, 80, 10); ctx.set_source_rgb(0.96, 0.90, 0.72); ctx.fill_preserve(); _o(ctx, 3)
        text_center(ctx, "BAÑO 25¢", 260, 540, 40, INK, "Inter Display", outline=0)
    elif kind == "dentista":
        rounded(ctx, 120, 120, 420, 150, 10); ctx.set_source_rgb(0.96, 0.92, 0.80); ctx.fill_preserve(); _o(ctx, 4)
        text_center(ctx, "J. H. HOLLIDAY", 330, 170, 38, INK, "Inter Display", outline=0)
        text_center(ctx, "DENTISTA", 330, 225, 34, RED, "Inter Display", outline=0)
        ctx.rectangle(1500, 140, 300, 240); ctx.set_source_rgb(0.85, 0.90, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    elif kind == "hotel":
        rounded(ctx, 900, 640, 760, 160, 20); ctx.set_source_rgb(0.90, 0.88, 0.82); ctx.fill_preserve(); _o(ctx, 4)
        rounded(ctx, 900, 600, 180, 80, 20); ctx.set_source_rgb(0.95, 0.95, 0.92); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(900, 800, 760, 60); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(300, 160, 260, 300); ctx.set_source_rgb(0.15, 0.18, 0.30); ctx.fill_preserve(); _o(ctx, 5)
    elif kind == "sheriff":
        ctx.rectangle(1300, 260, 500, 600); ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill()
        for k in range(8):
            ctx.rectangle(1320 + k * 62, 260, 12, 600); ctx.set_source_rgb(0.55, 0.57, 0.62); ctx.fill_preserve(); _o(ctx, 2)


def desierto_arizona(ctx, lt):
    _grad(ctx, (0.55, 0.75, 0.95), (1.0, 0.85, 0.60), 0, 760)
    ctx.arc(1600, 180, 70, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.9, 0.5); ctx.fill()
    _mesas(ctx, 760, (0.80, 0.45, 0.30), 21)
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(0.95, 0.78, 0.52); ctx.fill()
    for k, x in enumerate((240, 1750)):                         # cactus saguaro
        ctx.save(); ctx.translate(x, 860)
        rounded(ctx, -30, -340, 60, 340, 30); ctx.set_source_rgb(0.35, 0.60, 0.30); ctx.fill_preserve(); _o(ctx, 4)
        for d in (-1, 1):
            ctx.move_to(d * 30, -150 - 40 * k); ctx.line_to(d * 90, -150 - 40 * k); ctx.line_to(d * 90, -250 - 40 * k)
            ctx.set_source_rgb(0.35, 0.60, 0.30); ctx.set_line_width(44); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
        ctx.restore()


def words_board(ctx, x, y, u, pairs):
    """Pizarra de palabras: español → inglés del Oeste."""
    if u <= 0:
        return
    rounded(ctx, x - 420, y - 60, 840, 120 + len(pairs) * 90, 20); ctx.set_source_rgba(0.12, 0.10, 0.08, 0.9); ctx.fill()
    for i, (es, en) in enumerate(pairs):
        a = max(0.0, min(1.0, u * len(pairs) - i))
        if a <= 0:
            continue
        yy = y + 20 + i * 90
        text_center(ctx, es, x - 200, yy, 46, GOLD, "Inter Display", outline=0, alpha=a)
        text_center(ctx, "→", x, yy, 46, (1, 1, 1), "Inter Display", outline=0, alpha=a)
        text_center(ctx, en, x + 210, yy, 46, (1, 1, 1), "Inter Display", outline=0, alpha=a)
