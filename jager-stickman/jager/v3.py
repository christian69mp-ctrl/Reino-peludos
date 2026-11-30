"""Objetos y decorados del vídeo 3 (los regalos de Navidad más peligrosos)."""
from __future__ import annotations

import math
import random

import cairo

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center
from .props import flame, smoke

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
GREEN_RAD = (0.45, 1.0, 0.35)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def _box(ctx, x, y, w, h, col, title=None, sub=None, size=34, tcol=(1, 1, 1)):
    """Caja de juguete con tapa y texto (x, y = centro inferior)."""
    ctx.rectangle(x - w / 2, y - h, w, h); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(x - w / 2 - 6, y - h - 18, w + 12, 26)
    ctx.set_source_rgb(*lerp_col(col, (1, 1, 1), 0.25)); ctx.fill_preserve(); _o(ctx, 4)
    if title:
        text_center(ctx, title, x, y - h * 0.62, size, tcol, "Inter Display", outline=5)
    if sub:
        text_center(ctx, sub, x, y - h * 0.30, size * 0.55, tcol, "Inter", outline=4)


# =============================================================================
# Nº 10 · la muñeca que come
# =============================================================================
def carrot(ctx, x, y, s=1.0, ang=0.0, bite=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    L = 70 * (1 - bite)
    ctx.move_to(0, -12); ctx.line_to(L, -4); ctx.line_to(L, 4); ctx.line_to(0, 12); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.55, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(3):
        ctx.move_to(-2, 0); ctx.line_to(-26, -14 + k * 14); ctx.set_source_rgb(0.25, 0.65, 0.25)
        ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def doll(ctx, x, ground, s=1.0, chew=0.0, lt=0.0, eyes="feliz", hair_in=0.0, hair_col=(0.95, 0.80, 0.35)):
    """Muñeca de trapo genérica con boca mecánica. chew 0..1 abre/cierra la mandíbula.
    hair_in > 0: un mechón de pelo entra en la boca."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    # cuerpo (vestido)
    ctx.move_to(-60, 0); ctx.line_to(-42, -150); ctx.line_to(42, -150); ctx.line_to(60, 0); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.75, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(5):
        ctx.arc(-40 + k * 20, -40, 5, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    # brazos
    for sgn in (-1, 1):
        ctx.move_to(sgn * 40, -140); ctx.line_to(sgn * 78, -70)
        ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke()
        ctx.move_to(sgn * 40, -140); ctx.line_to(sgn * 78, -70)
        ctx.set_source_rgb(0.98, 0.85, 0.72); ctx.set_line_width(14); ctx.stroke()
    # cabeza
    hy = -225
    ctx.arc(0, hy, 78, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.85, 0.72); ctx.fill_preserve(); _o(ctx, 4)
    # pelo de lana
    for k in range(9):
        a = math.pi + k * math.pi / 8
        ctx.arc(math.cos(a) * 72, hy + math.sin(a) * 72, 20, 0, 2 * math.pi)
        ctx.set_source_rgb(0.85, 0.45, 0.20); ctx.fill_preserve(); _o(ctx, 2)
    # mofletes
    for sgn in (-1, 1):
        _ell(ctx, sgn * 44, hy + 18, 14, 9); ctx.set_source_rgba(1, 0.45, 0.5, 0.6); ctx.fill()
    # ojos
    for sgn in (-1, 1):
        if eyes == "loco":
            ctx.arc(sgn * 28, hy - 10, 15, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
            ctx.arc(sgn * 28 + 4 * math.sin(lt * 9), hy - 10, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        else:
            ctx.arc(sgn * 28, hy - 6, 13, math.pi * 1.1, math.pi * 1.9); _o(ctx, 5)
    # boca mecánica (rejilla)
    op = 6 + 30 * chew
    rounded(ctx, -34, hy + 22, 68, op, 6); ctx.set_source_rgb(0.25, 0.05, 0.08); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.rectangle(-30 + k * 13, hy + 22, 8, 7); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.rectangle(-30 + k * 13, hy + 22 + op - 7, 8, 7); ctx.fill()
    ctx.restore()
    if hair_in > 0:                                          # mechón absorbido
        mx, my = x, ground + (hy + 22 + op / 2) * s
        ctx.move_to(mx, my)
        ctx.curve_to(mx - 60 * s, my - 20 * s, mx - 120 * s * (1 - hair_in * 0.3), my - 80 * s,
                     mx - 220 * s * (1 - hair_in * 0.4), my - 120 * s)
        ctx.set_source_rgb(*hair_col); ctx.set_line_width(16 * s); ctx.stroke()
    return x, ground + (hy + 22) * s


def battery(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -18, -45, 36, 90, 6); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-18, -45, 36, 30); ctx.set_source_rgb(0.95, 0.70, 0.15); ctx.fill()
    ctx.rectangle(-7, -53, 14, 8); ctx.set_source_rgb(0.7, 0.7, 0.72); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


# =============================================================================
# Nº 9 · dardos de jardín
# =============================================================================
def lawn_dart(ctx, x, y, s=1.0, ang=90.0):
    """Dardo: (x, y) = punta. ang en grados (90 = apuntando hacia abajo)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang - 90)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-6, -26); ctx.line_to(6, -26); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.77, 0.80); ctx.fill_preserve(); _o(ctx, 2.5)
    rounded(ctx, -7, -110, 14, 86, 5); ctx.set_source_rgb(0.85, 0.18, 0.18); ctx.fill_preserve(); _o(ctx, 2.5)
    for sgn in (-1, 1):
        ctx.move_to(0, -95); ctx.line_to(sgn * 28, -145); ctx.line_to(sgn * 6, -150); ctx.close_path()
        ctx.set_source_rgb(0.98, 0.82, 0.25); ctx.fill_preserve(); _o(ctx, 2.5)
    ctx.restore()


def ring_target(ctx, x, y, s=1.0, col=(0.98, 0.82, 0.25)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 80, 18); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    _ell(ctx, 0, 0, 80, 18); ctx.set_source_rgb(*col); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def dog(ctx, x, ground, s=1.0, lt=0.0, scared=0.0, facing=1):
    """Perro salchicha simpático."""
    ctx.save(); ctx.translate(x, ground - 6 * abs(math.sin(lt * 8)) * scared); ctx.scale(s * facing, s)
    BR = (0.65, 0.42, 0.22)
    for lx in (-50, -30, 40, 60):
        ctx.move_to(lx, -40); ctx.line_to(lx + 4 * math.sin(lt * 14 + lx) * scared, 0)
        ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    rounded(ctx, -80, -80, 170, 52, 26); ctx.set_source_rgb(*BR); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-78, -62); ctx.line_to(-110, -90 - 20 * math.sin(lt * 10) * (1 - scared)); _o(ctx, 6)
    _ell(ctx, 100, -95, 38, 30); ctx.set_source_rgb(*BR); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 130, -88, 18, 13); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(146, -92, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _ell(ctx, 82, -88, 12, 26); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _o(ctx, 3)
    r = 8 + 5 * scared
    ctx.arc(108, -104, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    ctx.arc(110, -104, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def ban_sign(ctx, x, y, r, u=1.0):
    """Señal de prohibido (círculo rojo con barra)."""
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.set_line_width(r * 0.22); ctx.stroke()
    ctx.move_to(-r * 0.7, -r * 0.7); ctx.line_to(r * 0.7, r * 0.7); ctx.stroke()
    ctx.restore()


# =============================================================================
# Nº 8 · bolitas
# =============================================================================
BEAD_COLS = ((0.95, 0.30, 0.35), (0.98, 0.80, 0.25), (0.30, 0.65, 0.95), (0.40, 0.85, 0.45),
             (0.80, 0.45, 0.90), (1.0, 0.60, 0.20))


def beads(ctx, x, y, cols, rows, r=14, u=1.0, seed=0, pattern=None, wet=0.0, lt=0.0):
    """Rejilla de bolitas; u = fracción colocada. pattern(i, j) -> índice de color."""
    rnd = random.Random(seed)
    n = cols * rows
    for k in range(n):
        if k / n > u:
            break
        i, j = k % cols, k // cols
        c = BEAD_COLS[pattern(i, j) if pattern else rnd.randrange(len(BEAD_COLS))]
        bx, by = x + i * r * 2.1, y + j * r * 2.1
        ctx.arc(bx, by, r, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill_preserve(); _o(ctx, 2)
        ctx.arc(bx - r * 0.35, by - r * 0.35, r * 0.3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    if wet > 0:
        for k in range(10):
            yy = y - 40 + ((lt * 300 + k * 37) % 120)
            ctx.arc(x + (k * 53) % (cols * r * 2), yy, 5, 0, 2 * math.pi)
            ctx.set_source_rgba(0.4, 0.7, 1, 0.8 * wet); ctx.fill()


def spray(ctx, x, y, s=1.0, ang=0.0, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -22, -10, 44, 80, 10); ctx.set_source_rgb(0.55, 0.80, 0.98); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-14, -36, 28, 26); ctx.set_source_rgb(0.95, 0.95, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(14, -30); ctx.line_to(36, -30); ctx.line_to(36, -20); ctx.line_to(14, -20); ctx.close_path()
    ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-6, -10); ctx.line_to(-18 - 10 * squeeze, 30); _o(ctx, 5)
    if squeeze > 0.3:
        for k in range(7):
            a = -0.4 + k * 0.13
            ctx.arc(40 + math.cos(a) * 50, -25 + math.sin(a) * 50, 4, 0, 2 * math.pi)
            ctx.set_source_rgba(0.4, 0.7, 1, 0.8); ctx.fill()
    ctx.restore()


def molecule(ctx, x, y, s=1.0, lt=0.0, col=(0.75, 0.35, 0.95)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(lt * 0.6); ctx.scale(s, s)
    pts = [(0, 0), (60, -30), (120, 0), (60, 50), (-60, -30), (-60, 50)]
    for a, b in ((0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (2, 3)):
        ctx.move_to(*pts[a]); ctx.line_to(*pts[b]); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for k, (px, py) in enumerate(pts):
        ctx.arc(px, py, 22 if k % 2 == 0 else 16, 0, 2 * math.pi)
        ctx.set_source_rgb(*(col if k % 2 == 0 else (0.95, 0.95, 0.95))); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def fugitive_box(ctx, x, y, s=1.0, mustache=0.0, glasses=0.0, label="BOLITAS"):
    """Caja de juguete con bigote y gafas de disfraz (cambio de identidad)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _box(ctx, 0, 0, 220, 200, (0.95, 0.45, 0.25), label, None, 40)
    for sgn in (-1, 1):
        ctx.arc(sgn * 40, -150, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if glasses > 0:
        ctx.save(); ctx.translate(0, -150); ctx.scale(glasses, glasses)
        for sgn in (-1, 1):
            ctx.arc(sgn * 40, 0, 26, 0, 2 * math.pi); ctx.set_source_rgba(0.1, 0.1, 0.12, 0.85); ctx.fill_preserve()
            _o(ctx, 4)
        ctx.move_to(-14, 0); ctx.line_to(14, 0); _o(ctx, 4)
        ctx.restore()
    if mustache > 0:
        ctx.save(); ctx.translate(0, -100); ctx.scale(mustache, mustache)
        ctx.move_to(0, 0); ctx.curve_to(-30, -20, -70, 0, -80, 20); ctx.curve_to(-50, 10, -20, 20, 0, 6)
        ctx.curve_to(20, 20, 50, 10, 80, 20); ctx.curve_to(70, 0, 30, -20, 0, 0)
        ctx.set_source_rgb(0.25, 0.15, 0.08); ctx.fill()
        ctx.restore()
    ctx.restore()


# =============================================================================
# Nº 7 · kit de detective / amianto
# =============================================================================
def detective_kit(ctx, x, y, s=1.0, open_=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-170, -110, 340, 110); ctx.set_source_rgb(0.15, 0.20, 0.32); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "DETECTIVE", 0, -60, 40, GOLD, "Inter Display", outline=5)
    text_center(ctx, "KIT DE HUELLAS", 0, -22, 22, (1, 1, 1), "Inter", outline=3)
    # tapa (se abre hacia atrás: se ve su cara interior)
    hl = 110 * open_
    if hl > 2:
        ctx.rectangle(-170, -110 - hl, 340, hl); ctx.set_source_rgb(0.30, 0.36, 0.52); ctx.fill_preserve(); _o(ctx, 4)
        if open_ > 0.5:
            fingerprint(ctx, 0, -110 - hl / 2, 0.8, 1.0, (0.85, 0.85, 0.9))
    else:
        ctx.rectangle(-174, -122, 348, 14); ctx.set_source_rgb(0.22, 0.28, 0.42); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def fingerprint(ctx, x, y, s=1.0, u=1.0, col=INK):
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 1.3)
    for k in range(7):
        r = 8 + k * 7
        ctx.arc(0, 0, r, math.pi * (0.1 + 0.05 * k), math.pi * (0.1 + 0.05 * k) + 2 * math.pi * 0.85 * u)
        ctx.set_source_rgba(*col, 0.85); ctx.set_line_width(3.5); ctx.stroke()
    ctx.restore()


def powder_jar(ctx, x, y, s=1.0, label="POLVOS"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -34, -80, 68, 80, 10); ctx.set_source_rgb(0.92, 0.92, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-38, -96, 76, 20); ctx.set_source_rgb(0.30, 0.30, 0.34); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -28, -60, 56, 30, 4); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
    text_center(ctx, label, 0, -40, 13, INK, "Inter", outline=0)
    ctx.restore()


def dust_cloud(ctx, x, y, u, lt, col=(0.92, 0.92, 0.88), n=22, spread=220, seed=4):
    """Nube de polvo que se expande (u 0..1)."""
    if u <= 0:
        return
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(-math.pi, math.pi)
        d = rnd.uniform(0.2, 1.0) * spread * u
        px, py = x + math.cos(a) * d + math.sin(lt * 2 + a) * 10, y + math.sin(a) * d * 0.6 - 30 * u
        ctx.arc(px, py, rnd.uniform(14, 34) * (0.5 + u), 0, 2 * math.pi)
        ctx.set_source_rgba(*col, 0.55 * (1 - 0.6 * u)); ctx.fill()
    for _ in range(int(n * 1.5)):                            # fibras
        a = rnd.uniform(-math.pi, math.pi)
        d = rnd.uniform(0.1, 1.1) * spread * u
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * 0.6 - 30 * u
        b = rnd.uniform(0, math.pi)
        ctx.move_to(px, py); ctx.line_to(px + math.cos(b) * 12, py + math.sin(b) * 12)
        ctx.set_source_rgba(0.55, 0.55, 0.50, 0.8 * (1 - 0.5 * u)); ctx.set_line_width(2); ctx.stroke()


def fiber_zoom(ctx, x, y, r, lt):
    """Lupa de microscopio con fibras de amianto en forma de aguja."""
    ctx.save(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgb(0.92, 0.95, 0.90); ctx.paint()
    rnd = random.Random(7)
    for _ in range(40):
        px, py = x + rnd.uniform(-r, r), y + rnd.uniform(-r, r)
        a = rnd.uniform(0, math.pi) + 0.05 * math.sin(lt + px)
        L = rnd.uniform(40, 140)
        ctx.move_to(px, py); ctx.line_to(px + math.cos(a) * L, py + math.sin(a) * L)
        ctx.set_source_rgb(0.35, 0.40, 0.38); ctx.set_line_width(rnd.uniform(2, 4)); ctx.stroke()
    ctx.restore()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.75, 0.78); ctx.set_line_width(7); ctx.stroke()


def hazmat_head(ctx, x, y, s=1.0):
    """Capucha de traje de protección (para la broma del astronauta)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 95, 105); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -62, -40, 124, 80, 30); ctx.set_source_rgba(0.55, 0.80, 0.95, 0.75); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-40, -25); ctx.line_to(-10, -30); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(6); ctx.stroke()
    for sgn in (-1, 1):
        ctx.arc(sgn * 55, 70, 24, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.3, 0.33); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


# =============================================================================
# Nº 6 · nieve de amianto / cine
# =============================================================================
def snow_box(ctx, x, y, s=1.0, tilt=0.0, name="NIEVE MÁGICA"):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(tilt)); ctx.scale(s, s)
    ctx.rectangle(-90, -170, 180, 170); ctx.set_source_rgb(0.20, 0.45, 0.80); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(6):
        ctx.save(); ctx.translate(-60 + (k % 3) * 60, -140 + (k // 3) * 30); ctx.rotate(k)
        for a in range(3):
            ctx.move_to(-9, 0); ctx.line_to(9, 0); ctx.rotate(math.pi / 3)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(2.5); ctx.stroke(); ctx.restore()
    text_center(ctx, name.split()[0], 0, -60, 34, (1, 1, 1), "Inter Display", outline=5)
    if len(name.split()) > 1:
        text_center(ctx, " ".join(name.split()[1:]), 0, -24, 28, GOLD, "Inter Display", outline=5)
    ctx.restore()


def flakes(ctx, lt, n=80, x0=0, x1=W, y0=-20, y1=H, seed=3, alpha=0.9, size=1.0, fall=110, fibers=0.0):
    rnd = random.Random(seed)
    for _ in range(n):
        bx = rnd.uniform(x0, x1)
        sp = rnd.uniform(0.6, 1.4) * fall
        ph = rnd.uniform(0, 10)
        r = rnd.uniform(3, 7) * size
        yy = y0 + ((lt * sp + ph * 100) % (y1 - y0))
        xx = bx + math.sin(lt * 1.3 + ph) * 20
        if fibers > 0 and rnd.random() < fibers:
            a = lt + ph
            ctx.move_to(xx - math.cos(a) * r * 2, yy - math.sin(a) * r * 2)
            ctx.line_to(xx + math.cos(a) * r * 2, yy + math.sin(a) * r * 2)
            ctx.set_source_rgba(0.55, 0.55, 0.5, alpha); ctx.set_line_width(2.5); ctx.stroke()
        else:
            ctx.arc(xx, yy, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()


def film_camera(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (cx, cy) in enumerate(((-50, -150), (50, -150))):     # bobinas
        ctx.arc(cx, cy, 48, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill_preserve(); _o(ctx, 4)
        for a in range(3):
            ang = lt * 4 + a * 2.1
            ctx.arc(cx + math.cos(ang) * 24, cy + math.sin(ang) * 24, 9, 0, 2 * math.pi)
            ctx.set_source_rgb(0.6, 0.6, 0.62); ctx.fill()
    rounded(ctx, -90, -100, 180, 110, 12); ctx.set_source_rgb(0.20, 0.20, 0.22); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-90, -60); ctx.line_to(-160, -90); ctx.line_to(-160, -10); ctx.line_to(-90, -40); ctx.close_path()
    ctx.set_source_rgb(0.30, 0.30, 0.33); ctx.fill_preserve(); _o(ctx, 4)
    for lx in (-50, 0, 50):                                    # trípode
        ctx.move_to(0, 10); ctx.line_to(lx * 2, 200); _o(ctx, 8)
    ctx.restore()


def clapper(ctx, x, y, s=1.0, snap=0.0, text="ESCENA 1"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-90, -60, 180, 110); ctx.set_source_rgb(0.12, 0.12, 0.13); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, text, 0, 0, 26, (1, 1, 1), "Inter", outline=0)
    ctx.save(); ctx.translate(-90, -60); ctx.rotate(-0.5 * (1 - snap))
    ctx.rectangle(0, -26, 180, 26); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.move_to(10 + k * 36, -26); ctx.line_to(28 + k * 36, 0); ctx.line_to(42 + k * 36, 0); ctx.line_to(24 + k * 36, -26)
        ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore(); ctx.restore()


def cotton_fire(ctx, x, y, w, lt, u):
    """Bolas de algodón ardiendo."""
    for k in range(5):
        cx = x - w / 2 + k * w / 4
        _ell(ctx, cx, y, 34, 22); ctx.set_source_rgb(0.98, 0.98, 0.96); ctx.fill_preserve(); _o(ctx, 2)
        if u > k * 0.15:
            flame(ctx, cx, y - 10, 30 + 40 * min(1, (u - k * 0.15) * 3), lt, k)


# =============================================================================
# Nº 5 · espumillón de plomo
# =============================================================================
def tinsel_strands(ctx, x, y0, w, n=14, L=180, lt=0.0, sway=0.0, col=(0.80, 0.82, 0.86), droop=0.0):
    """Tiras colgantes. sway=1: plástico (se mueven); sway=0: plomo (rectas)."""
    for k in range(n):
        sx = x - w / 2 + k * w / max(1, n - 1)
        ctx.move_to(sx, y0)
        segs = 8
        for i in range(1, segs + 1):
            yy = y0 + L * i / segs
            dx = sway * 20 * math.sin(lt * 2.4 + k * 0.7 + i * 0.6) * (i / segs)
            ctx.line_to(sx + dx, yy)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke_preserve()
        g = 0.75 + 0.25 * math.sin(lt * 3 + k)
        ctx.set_source_rgb(*(c * g for c in col)); ctx.set_line_width(3); ctx.stroke()


def tinsel_box(ctx, x, y, s=1.0, lid=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-110, -80, 220, 80); ctx.set_source_rgb(0.75, 0.15, 0.15); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "ESPUMILLÓN", 0, -32, 28, GOLD, "Inter Display", outline=4)
    ctx.save(); ctx.translate(-110, -80); ctx.rotate(-1.9 * lid)
    ctx.rectangle(0, -18, 220, 18); ctx.set_source_rgb(0.85, 0.22, 0.22); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    if lid > 0.3:
        tinsel_strands(ctx, 0, -100 - 60 * lid, 160, 8, 60 * lid, 0, 0)
        glow(ctx, 0, -90, 120, (0.9, 0.9, 1), 0.4 * lid)
    ctx.restore()


def element_tile(ctx, x, y, s, sym, num, name, mass, col=(0.70, 0.72, 0.80), u=1.0):
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    rounded(ctx, -110, -130, 220, 260, 18); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 6)
    text_center(ctx, str(num), -60, -95, 36, INK, "Inter", outline=0)
    text_center(ctx, sym, 0, 20, 120, INK, "Inter Display", outline=0)
    text_center(ctx, name, 0, 82, 30, INK, "Inter", outline=0)
    text_center(ctx, mass, 0, 112, 22, INK, "Inter", outline=0)
    ctx.restore()


# =============================================================================
# Nº 4 · laboratorio atómico
# =============================================================================
def rad_symbol(ctx, x, y, r, rot=0.0, col=(0.98, 0.85, 0.15)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, max(2, r * 0.06))
    for k in range(3):
        a = k * 2 * math.pi / 3 - math.pi / 2
        ctx.move_to(0, 0); ctx.arc(0, 0, r * 0.85, a - 0.52, a + 0.52); ctx.close_path()
        ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, 0, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()
    ctx.arc(0, 0, r * 0.16, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def uranium_rock(ctx, x, y, s=1.0, lt=0.0, seed=0, g=1.0):
    rnd = random.Random(seed)
    glow(ctx, x, y, 70 * s, GREEN_RAD, 0.35 * g * (0.8 + 0.2 * math.sin(lt * 4 + seed)))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    pts = [(math.cos(a) * rnd.uniform(26, 38), math.sin(a) * rnd.uniform(20, 30)) for a in
           [i * 2 * math.pi / 8 for i in range(8)]]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgb(0.25, 0.30, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(4):
        ctx.arc(rnd.uniform(-18, 18), rnd.uniform(-12, 12), 4, 0, 2 * math.pi)
        ctx.set_source_rgb(*GREEN_RAD); ctx.fill()
    ctx.restore()


def geiger(ctx, x, y, s=1.0, lt=0.0, level=0.0):
    """Contador Geiger con aguja y lucecita. level 0..1."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -80, -70, 160, 120, 14); ctx.set_source_rgb(0.85, 0.75, 0.35); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, -10, 50, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(0.98, 0.96, 0.88); ctx.fill_preserve()
    _o(ctx, 3)
    for k in range(7):
        a = math.pi + k * math.pi / 6
        ctx.move_to(math.cos(a) * 42, -10 + math.sin(a) * 42); ctx.line_to(math.cos(a) * 50, -10 + math.sin(a) * 50)
        _o(ctx, 2)
    jit = 0.1 * math.sin(lt * 37) * level
    a = math.pi + (0.1 + 0.8 * level + jit) * math.pi
    ctx.move_to(0, -10); ctx.line_to(math.cos(a) * 44, -10 + math.sin(a) * 44)
    ctx.set_source_rgb(*RED); ctx.set_line_width(4); ctx.stroke()
    on = level > 0.05 and math.sin(lt * (8 + 40 * level)) > 0.6
    ctx.arc(55, 30, 9, 0, 2 * math.pi); ctx.set_source_rgb(*((1, 0.2, 0.2) if on else (0.4, 0.1, 0.1))); ctx.fill_preserve()
    _o(ctx, 2)
    if on:
        glow(ctx, 55, 30, 30, (1, 0.2, 0.2), 0.6)
    ctx.move_to(-80, 0); ctx.curve_to(-140, 10, -150, 60, -120, 90); _o(ctx, 6)       # cable
    rounded(ctx, -150, 85, 60, 24, 10); ctx.set_source_rgb(0.3, 0.3, 0.33); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def atomic_kit(ctx, x, y, s=1.0, open_=1.0, lt=0.0):
    """Maletín de laboratorio atómico (genérico) con compartimentos."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # tapa abierta con ilustración
    ctx.save(); ctx.translate(0, -200)
    ctx.scale(1, max(0.05, open_))
    ctx.rectangle(-260, -260, 520, 260); ctx.set_source_rgb(0.95, 0.90, 0.75); ctx.fill_preserve(); _o(ctx, 5)
    rad_symbol(ctx, -150, -140, 70, lt * 0.5)
    text_center(ctx, "LABORATORIO", 60, -175, 44, RED, "Inter Display", outline=0)
    text_center(ctx, "DE ENERGÍA", 60, -125, 40, (0.15, 0.30, 0.60), "Inter Display", outline=0)
    text_center(ctx, "ATÓMICA", 60, -75, 52, RED, "Inter Display", outline=0)
    ctx.restore()
    ctx.rectangle(-260, -200, 520, 200); ctx.set_source_rgb(0.20, 0.35, 0.60); ctx.fill_preserve(); _o(ctx, 5)
    for k in range(4):
        rounded(ctx, -240 + k * 120, -185, 100, 80, 8); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve(); _o(ctx, 3)
        uranium_rock(ctx, -190 + k * 120, -145, 0.9, lt, k, open_)
    geiger(ctx, -120, -40, 0.6, lt, 0.3 * open_)
    rounded(ctx, 20, -90, 90, 80, 8); ctx.set_source_rgb(0.75, 0.85, 0.95); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, 140, -95, 100, 85, 4); ctx.set_source_rgb(0.98, 0.85, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "CÓMIC", 190, -50, 22, INK, "Inter Display", outline=0)
    ctx.restore()


def cloud_chamber(ctx, x, y, r, lt):
    """Cámara de niebla: estelas de partículas."""
    ctx.save(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgb(0.05, 0.06, 0.10); ctx.paint()
    rnd = random.Random(11)
    for k in range(14):
        ph = rnd.uniform(0, 3)
        u = (lt * 0.8 + ph) % 3 / 3
        a = rnd.uniform(0, 2 * math.pi)
        L = rnd.uniform(60, 200) * min(1, u * 3)
        sx, sy = x + rnd.uniform(-r, r) * 0.5, y + rnd.uniform(-r, r) * 0.5
        ctx.move_to(sx, sy); ctx.line_to(sx + math.cos(a) * L, sy + math.sin(a) * L)
        ctx.set_source_rgba(0.85, 0.95, 1, 0.8 * (1 - u)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.6, 0.62, 0.66); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(x, y, r, 0, 2 * math.pi); _o(ctx, 4)


def comic_page(ctx, x, y, s=1.0, u=1.0, lt=0.0):
    """Página de cómic retro con 4 viñetas (un científico explica un átomo)."""
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(0.05 * math.sin(lt))
    ctx.rectangle(-200, -260, 400, 520); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve(); _o(ctx, 5)
    cols = ((0.98, 0.85, 0.35), (0.55, 0.80, 0.95), (0.95, 0.55, 0.50), (0.65, 0.90, 0.60))
    for k in range(4):
        px, py = -185 + (k % 2) * 190, -245 + (k // 2) * 250
        ctx.rectangle(px, py, 180, 240); ctx.set_source_rgb(*cols[k]); ctx.fill_preserve(); _o(ctx, 4)
        cx, cy = px + 90, py + 130
        for i in range(3):                                   # átomo
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(i * math.pi / 3 + lt * 0.5); ctx.scale(60, 22)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); _o(ctx, 2.5)
        ctx.arc(cx, cy, 10, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
        rounded(ctx, px + 10, py + 10, 120, 44, 18); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
        text_center(ctx, ("¡BUM!", "¡ZAS!", "¡OH!", "¡AJÁ!")[k], px + 70, py + 40, 22, INK, "Inter Display", outline=0)
    ctx.restore()


def glass_case(ctx, x, ground, w, h, lt):
    """Vitrina de museo (dibujar el objeto antes y esto encima)."""
    ctx.rectangle(x - w / 2 - 20, ground - 140, w + 40, 140); ctx.set_source_rgb(0.30, 0.22, 0.18); ctx.fill_preserve()
    _o(ctx, 5)
    ctx.rectangle(x - w / 2, ground - 140 - h, w, h); ctx.set_source_rgba(0.75, 0.90, 1, 0.18); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
    for k in range(2):
        sx = x - w / 2 + 40 + k * 60 + (lt * 40) % 40
        ctx.move_to(sx, ground - 160 - h * 0.1); ctx.line_to(sx + 80, ground - 140 - h * 0.9)
        ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(10 - k * 4); ctx.stroke()
    rounded(ctx, x - 120, ground - 100, 240, 50, 6); ctx.set_source_rgb(0.85, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 2)
    text_center(ctx, "NO TOCAR", x, ground - 66, 26, INK, "Inter Display", outline=0)


# =============================================================================
# Nº 3 · el peluche de las cosquillas
# =============================================================================
def tickle_plush(ctx, x, ground, s=1.0, lt=0.0, laugh=0.0, shake=0.0):
    """Osito de peluche rojo genérico con barriga en forma de corazón (se ríe y vibra)."""
    ox = math.sin(lt * 40) * 6 * shake
    ctx.save(); ctx.translate(x + ox, ground); ctx.scale(s, s); ctx.rotate(0.12 * math.sin(lt * 25) * shake)
    RED_F = (0.86, 0.20, 0.22)
    PINK = (1.0, 0.80, 0.78)

    def blob(cx, cy, rx, ry, col=RED_F):
        _ell(ctx, cx, cy, rx, ry); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for sgn in (-1, 1):                                       # patas
        blob(sgn * 42, -22, 38, 26)
        _ell(ctx, sgn * 42, -20, 20, 13); ctx.set_source_rgb(*PINK); ctx.fill()
    blob(0, -110, 82, 92)                                     # cuerpo
    ctx.save(); ctx.translate(0, -100); ctx.scale(1.3, 1.3)  # barriga corazón
    ctx.move_to(0, 30); ctx.curve_to(-50, -5, -30, -45, 0, -20); ctx.curve_to(30, -45, 50, -5, 0, 30)
    ctx.restore(); ctx.set_source_rgb(*PINK); ctx.fill_preserve(); _o(ctx, 3)
    for sgn in (-1, 1):                                       # brazos agitándose
        ctx.save(); ctx.translate(sgn * 72, -150); ctx.rotate(sgn * (0.5 + 0.7 * laugh * math.sin(lt * 18)))
        blob(sgn * 8, 40, 24, 46); ctx.restore()
    hy = -245 - 8 * laugh * abs(math.sin(lt * 14))
    for sgn in (-1, 1):                                       # orejas
        blob(sgn * 58, hy - 55, 30, 30)
        _ell(ctx, sgn * 58, hy - 55, 15, 15); ctx.set_source_rgb(*PINK); ctx.fill()
    blob(0, hy, 84, 74)                                       # cabeza
    _ell(ctx, 0, hy + 22, 40, 30); ctx.set_source_rgb(*PINK); ctx.fill_preserve(); _o(ctx, 3)   # hocico
    _ell(ctx, 0, hy + 8, 13, 9); ctx.set_source_rgb(*INK); ctx.fill()
    for sgn in (-1, 1):                                       # ojos de botón (cerrados si ríe)
        if laugh > 0.3:
            ctx.arc(sgn * 32, hy - 18, 12, math.pi * 1.1, math.pi * 1.9); _o(ctx, 5)
        else:
            ctx.arc(sgn * 32, hy - 18, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.arc(sgn * 32 - 3, hy - 22, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    op = 6 + 20 * laugh * abs(math.sin(lt * 14))
    ctx.move_to(-20, hy + 30); ctx.curve_to(-14, hy + 30 + op, 14, hy + 30 + op, 20, hy + 30); ctx.close_path()
    ctx.set_source_rgb(0.35, 0.05, 0.08); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def tv_set(ctx, x, y, s=1.0, on=1.0, draw_screen=None, lt=0.0):
    """Televisión de tubo años 90. draw_screen(ctx) pinta dentro (coords -150..150, -110..110)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -200, -150, 400, 300, 26); ctx.set_source_rgb(0.30, 0.28, 0.30); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -165, -120, 290, 240, 30)
    if on > 0 and draw_screen:
        ctx.save(); ctx.clip_preserve(); ctx.set_source_rgb(0.1, 0.12, 0.18); ctx.fill()
        ctx.translate(-20, 0); draw_screen(ctx); ctx.restore()
        rounded(ctx, -165, -120, 290, 240, 30)
        for k in range(0, 240, 6):
            ctx.rectangle(-165, -120 + k, 290, 2)
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
        rounded(ctx, -165, -120, 290, 240, 30); _o(ctx, 4)
    else:
        ctx.set_source_rgb(0.12, 0.14, 0.16); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(2):
        ctx.arc(160, -70 + k * 50, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.6, 0.6, 0.62); ctx.fill_preserve(); _o(ctx, 2)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 20, -150); ctx.line_to(sgn * 90, -250); _o(ctx, 4)
    ctx.restore()


def shelf(ctx, x, ground, w, n_items, lt, empty=0.0, item=None, rows=3):
    """Estantería de tienda; empty 0..1 vacía los huecos."""
    for r in range(rows):
        yy = ground - 60 - r * 200
        ctx.rectangle(x - w / 2, yy, w, 22); ctx.set_source_rgb(0.85, 0.85, 0.88); ctx.fill_preserve(); _o(ctx, 3)
        for k in range(n_items):
            if (k + r * 7) / (n_items * rows) < empty:
                continue
            ix = x - w / 2 + 50 + k * (w - 100) / max(1, n_items - 1)
            if item:
                item(ctx, ix, yy, r, k)
    for sgn in (-1, 1):
        ctx.rectangle(x + sgn * w / 2 - 10, ground - 60 - rows * 200, 20, rows * 200 + 60)
        ctx.set_source_rgb(0.65, 0.65, 0.70); ctx.fill_preserve(); _o(ctx, 3)


def sold_out(ctx, x, y, u, rot=-8):
    from .fx import stamp
    stamp(ctx, "AGOTADO", x, y, u, 80, RED, rot)


def money_stack(ctx, x, y, s=1.0, n=5):
    for k in range(n):
        rounded(ctx, x - 60 * s, y - k * 14 * s, 120 * s, 50 * s, 6)
        ctx.set_source_rgb(0.45, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 2.5)
    text_center(ctx, "$", x, y - (n - 1) * 14 * s + 26 * s, 34 * s, (0.15, 0.40, 0.15), "Inter Display", outline=0)


def sleeping_bag(ctx, x, ground, s=1.0, lt=0.0, col=(0.35, 0.55, 0.85)):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -120, -55, 240, 55, 26); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(-130, -36, 34, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-145, -40); ctx.line_to(-132, -40); ctx.move_to(-122, -40); ctx.line_to(-110, -40); _o(ctx, 3)
    text_center(ctx, "z", -80 + 10 * math.sin(lt * 2), -110 - (lt * 30) % 40, 36, INK, "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Nº 2 · patinete de dos ruedas
# =============================================================================
def hoverboard(ctx, x, y, s=1.0, tilt=0.0, lt=0.0, fire_u=0.0, glow_u=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(tilt)); ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.arc(sgn * 120, 0, 42, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill_preserve(); _o(ctx, 4)
        ctx.arc(sgn * 120, 0, 20, 0, 2 * math.pi); ctx.set_source_rgb(0.6, 0.6, 0.64); ctx.fill()
        a = lt * 8
        ctx.move_to(sgn * 120, 0); ctx.line_to(sgn * 120 + math.cos(a) * 20, math.sin(a) * 20); _o(ctx, 3)
    rounded(ctx, -150, -46, 300, 56, 26); ctx.set_source_rgb(0.92, 0.92, 0.95); ctx.fill_preserve(); _o(ctx, 4)
    for sgn in (-1, 1):
        rounded(ctx, sgn * 60 - 40, -50, 80, 14, 6); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill()
    if glow_u > 0:
        for k in range(5):
            ctx.arc(-40 + k * 20, -12, 5, 0, 2 * math.pi)
            ctx.set_source_rgba(0.3, 0.7, 1, glow_u * (0.6 + 0.4 * math.sin(lt * 6 + k))); ctx.fill()
    ctx.restore()
    if fire_u > 0:
        smoke(ctx, x, y - 60 * s, lt, min(1, fire_u * 1.5), 3)
        from .props import fire as _fire
        _fire(ctx, x, y - 20 * s, 260 * s, 220 * s * fire_u, lt, fire_u, 2)


def charger(ctx, x, y, s=1.0, heat=0.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -40, -30, 80, 60, 10)
    ctx.set_source_rgb(*lerp_col((0.15, 0.15, 0.17), (0.9, 0.3, 0.1), heat)); ctx.fill_preserve(); _o(ctx, 3)
    if heat > 0.3:
        for k in range(3):
            yy = -40 - ((lt * 60 + k * 20) % 60)
            ctx.move_to(-20 + k * 20, yy); ctx.curve_to(-30 + k * 20, yy - 10, -10 + k * 20, yy - 20, -20 + k * 20, yy - 30)
            ctx.set_source_rgba(1, 0.5, 0.2, heat); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def thermometer(ctx, x, y, s, u):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -22, -260, 44, 260, 22); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, 20, 40, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -10, -250 + 250 * (1 - u), 20, 250 * u + 10, 10); ctx.set_source_rgb(*RED); ctx.fill()
    for k in range(6):
        ctx.move_to(22, -230 + k * 40); ctx.line_to(36, -230 + k * 40); _o(ctx, 3)
    ctx.restore()


def plane(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-200, 0); ctx.curve_to(-200, -30, 160, -34, 200, 0); ctx.curve_to(160, 34, -200, 30, -200, 0)
    ctx.set_source_rgb(0.95, 0.96, 0.98); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-20, 0); ctx.line_to(-80, 110); ctx.line_to(-40, 110); ctx.line_to(50, 0); ctx.close_path()
    ctx.set_source_rgb(0.80, 0.84, 0.90); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-170, -10); ctx.line_to(-200, -80); ctx.line_to(-170, -80); ctx.line_to(-130, -10); ctx.close_path()
    ctx.fill_preserve(); _o(ctx, 3)
    for k in range(7):
        ctx.arc(-110 + k * 36, -8, 7, 0, 2 * math.pi); ctx.set_source_rgb(0.4, 0.6, 0.85); ctx.fill()
    ctx.restore()


def browser_window(ctx, x, y, w, h, u, lt, removed=0.0):
    """Ventana de tienda online con productos; removed 0..1 los tacha."""
    if u <= 0:
        return
    from .fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -w / 2, -h / 2, w, h, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(-w / 2, -h / 2, w, 50); ctx.set_source_rgb(0.85, 0.87, 0.92); ctx.fill()
    for i, c in enumerate(((1, 0.4, 0.4), (1, 0.8, 0.3), (0.4, 0.85, 0.4))):
        ctx.arc(-w / 2 + 30 + i * 30, -h / 2 + 25, 9, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill()
    for i in range(3):
        cx = -w / 2 + w / 6 + i * w / 3
        rounded(ctx, cx - 80, -h / 2 + 80, 160, 160, 10); ctx.set_source_rgb(0.95, 0.95, 0.97); ctx.fill_preserve()
        _o(ctx, 2)
        hoverboard(ctx, cx, -h / 2 + 190, 0.4, 0, lt)
        if removed > i / 3:
            ctx.move_to(cx - 80, -h / 2 + 80); ctx.line_to(cx + 80, -h / 2 + 240)
            ctx.move_to(cx + 80, -h / 2 + 80); ctx.line_to(cx - 80, -h / 2 + 240)
            ctx.set_source_rgb(*RED); ctx.set_line_width(10); ctx.stroke()
            text_center(ctx, "RETIRADO", cx, -h / 2 + 280, 26, RED, "Inter Display", outline=0)
    ctx.restore()


# =============================================================================
# Nº 1 · luces / regletas
# =============================================================================
def power_strip(ctx, x, y, s=1.0, plugs=4, lt=0.0, heat=0.0, sparks_u=0.0):
    from .props import sparks
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -170, -30, 340, 60, 14)
    ctx.set_source_rgb(*lerp_col((0.95, 0.95, 0.95), (1.0, 0.55, 0.35), heat)); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(5):
        ctx.arc(-130 + k * 64, 0, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.75, 0.78); ctx.fill_preserve(); _o(ctx, 2)
        if k < plugs:
            rounded(ctx, -130 + k * 64 - 18, -50, 36, 50, 6); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill()
            ctx.move_to(-130 + k * 64, -50)
            ctx.curve_to(-130 + k * 64 + 10 * math.sin(k), -120, -130 + k * 64 + 40 * (k - 2), -160, -130 + k * 64 + 60 * (k - 2), -260)
            ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(170, 0); ctx.curve_to(240, 10, 260, 60, 330, 60); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.set_line_width(8)
    ctx.stroke()
    ctx.restore()
    if sparks_u > 0:
        sparks(ctx, x + 60 * s, y - 20 * s, (lt * 2.2) % 1, 14, int(lt * 2.2), length=90)


def plug_stack(ctx, x, y, n, lt, wob=1.0):
    """Ladrón sobre ladrón: enchufes apilados en torre."""
    for k in range(n):
        sx = x + math.sin(lt * 3 + k) * 6 * wob * k / max(1, n)
        rounded(ctx, sx - 50, y - (k + 1) * 60, 100, 56, 10)
        ctx.set_source_rgb(*((0.95, 0.95, 0.95) if k % 2 == 0 else (0.85, 0.85, 0.88))); ctx.fill_preserve(); _o(ctx, 3)
        for sgn in (-1, 1):
            ctx.arc(sx + sgn * 20, y - (k + 1) * 60 + 28, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()


def string_lights(ctx, pts, lt, on=1.0, bad=0.0, n=12):
    """Guirnalda de bombillas a lo largo de una polilínea pts."""
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    for (a, b) in segs:
        ctx.move_to(*a); ctx.curve_to(a[0] + (b[0] - a[0]) / 3, a[1] + 40, a[0] + 2 * (b[0] - a[0]) / 3, b[1] + 40, *b)
    ctx.set_source_rgb(0.15, 0.25, 0.15); ctx.set_line_width(5); ctx.stroke()
    total = len(segs) * n
    for k in range(total):
        si, t = divmod(k, n)
        (a, b) = segs[si]
        u = t / n
        px = a[0] + (b[0] - a[0]) * u
        py = a[1] + (b[1] - a[1]) * u + 40 * 3 * u * (1 - u) * 1.0
        col = ((1, 0.3, 0.3), (1, 0.85, 0.3), (0.4, 0.8, 1), (0.5, 1, 0.5))[k % 4]
        flick = 1.0
        if bad > 0 and math.sin(lt * 31 + k * 7) > 1 - bad * 1.2:
            flick = 0.1
        lv = on * flick * (0.7 + 0.3 * math.sin(lt * 4 + k))
        if lv > 0.05:
            glow(ctx, px, py + 14, 34, col, 0.55 * lv)
        _ell(ctx, px, py + 14, 9, 13); ctx.set_source_rgb(*(col if lv > 0.05 else (0.5, 0.5, 0.5))); ctx.fill_preserve()
        _o(ctx, 2)
        ctx.rectangle(px - 6, py, 12, 8); ctx.set_source_rgb(0.2, 0.3, 0.2); ctx.fill()


def fire_ext(ctx, x, y, s=1.0, spray_u=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -30, -140, 60, 140, 20); ctx.set_source_rgb(0.85, 0.12, 0.12); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-12, -170, 24, 30); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(10, -160); ctx.curve_to(60, -170, 70, -130, 80, -110); _o(ctx, 8)
    ctx.restore()
    if spray_u > 0:
        r = math.radians(ang)
        for k in range(20):
            d = (k / 20) * 300 * spray_u
            sp = d * 0.25
            px, py = x + 80 * s + math.cos(r) * d, y - 110 * s + math.sin(r) * d
            ctx.arc(px + math.sin(k * 7) * sp * 0.3, py + math.cos(k * 5) * sp * 0.3, 10 + sp * 0.3, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()


def fire_helmet(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-80, 0); ctx.curve_to(-80, -90, 80, -90, 80, 0); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.12, 0.12); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 0, 4, 110, 18); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -22, -70, 44, 44, 8); ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


# =============================================================================
# Cierre · envoltorio de plástico duro
# =============================================================================
def clamshell(ctx, x, y, s=1.0, cut=0.0, lt=0.0, item=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -150, -210, 300, 420, 30); ctx.set_source_rgb(0.95, 0.35, 0.30); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, "SUPER", 0, -150, 44, (1, 1, 1), "Inter Display", outline=5)
    text_center(ctx, "JUGUETE", 0, -105, 44, GOLD, "Inter Display", outline=5)
    rounded(ctx, -110, -70, 220, 250, 40); ctx.set_source_rgba(0.85, 0.95, 1, 0.55); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()
    if item:
        item(ctx, 0, 60)
    ctx.move_to(-60, -50); ctx.line_to(-20, 160); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
    if cut > 0:
        ctx.move_to(-110, -60); ctx.line_to(-110 + 220 * cut, -60 + 20 * math.sin(cut * 20))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.set_dash([10, 6]); ctx.stroke(); ctx.set_dash([])
    ctx.restore()


def scissors(ctx, x, y, s=1.0, ang=0.0, open_=0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.save(); ctx.rotate(sgn * 0.25 * open_)
        ctx.move_to(0, 0); ctx.line_to(110, sgn * -6); ctx.line_to(110, sgn * 4); ctx.line_to(0, sgn * 10)
        ctx.close_path(); ctx.set_source_rgb(0.80, 0.82, 0.86); ctx.fill_preserve(); _o(ctx, 3)
        _ell(ctx, -34, sgn * 20, 24, 16); ctx.set_source_rgb(*RED); ctx.set_line_width(14); ctx.stroke_preserve()
        _o(ctx, 3)
        ctx.restore()
    ctx.arc(0, 0, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def knife(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -60, -10, 60, 20, 6); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(0, -10); ctx.line_to(120, -10); ctx.curve_to(140, -10, 140, 0, 120, 12); ctx.line_to(0, 10)
    ctx.close_path(); ctx.set_source_rgb(0.85, 0.87, 0.90); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def bandage(ctx, x, y, s=1.0, ang=-20.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    rounded(ctx, -50, -16, 100, 32, 16); ctx.set_source_rgb(0.95, 0.80, 0.62); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -18, -12, 36, 24, 6); ctx.set_source_rgb(0.98, 0.92, 0.82); ctx.fill()
    ctx.restore()


# =============================================================================
# Fondos
# =============================================================================
def jugueteria(ctx, lt, crowd=0.0, empty=0.0):
    """Tienda de juguetes noventera."""
    _grad(ctx, (0.98, 0.93, 0.80), (0.95, 0.82, 0.70), 0, 900)
    for k in range(12):                                     # banderines
        x = k * 170
        ctx.move_to(x, 40); ctx.line_to(x + 80, 40); ctx.line_to(x + 40, 110); ctx.close_path()
        ctx.set_source_rgb(*((0.95, 0.35, 0.35), (0.35, 0.65, 0.95), (0.98, 0.80, 0.30))[k % 3]); ctx.fill_preserve()
        _outline(ctx, 2)
    ctx.move_to(0, 40); ctx.line_to(W, 40); _outline(ctx, 3)

    def item(c, ix, yy, r, k):
        col = BEAD_COLS[(k + r) % len(BEAD_COLS)]
        c.rectangle(ix - 40, yy - 120, 80, 120); c.set_source_rgb(*col); c.fill_preserve(); _o(c, 3)
        c.arc(ix, yy - 80, 18, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    for sx in (220, 1700):
        shelf(ctx, sx, 900, 420, 4, lt, empty, item)
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.75, 0.72, 0.68); ctx.fill()
    for k in range(0, W, 120):
        ctx.rectangle(k, 900, 60, 180); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()


def jardin_50s(ctx, lt):
    _grad(ctx, (0.55, 0.80, 0.98), (0.85, 0.94, 1.0), 0, 760)
    ctx.arc(1700, 160, 70, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.92, 0.5); ctx.fill()
    for k, cx in enumerate((300, 900, 1400)):
        x = (cx + lt * 12) % (W + 300) - 150
        for dx, r in ((0, 50), (50, 60), (100, 45)):
            ctx.arc(x + dx, 170 + k * 30, r, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
    # casa
    ctx.rectangle(1150, 420, 620, 340); ctx.set_source_rgb(0.98, 0.90, 0.75); ctx.fill_preserve(); _outline(ctx, 5)
    ctx.move_to(1110, 430); ctx.line_to(1460, 260); ctx.line_to(1810, 430); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.30, 0.30); ctx.fill_preserve(); _outline(ctx, 5)
    for wx in (1220, 1600):
        ctx.rectangle(wx, 500, 110, 100); ctx.set_source_rgb(0.65, 0.85, 1); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(1415, 560, 90, 200); ctx.set_source_rgb(0.30, 0.55, 0.45); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(0.45, 0.75, 0.35); ctx.fill()
    for k in range(0, W, 46):                               # valla
        ctx.move_to(k, 760); ctx.line_to(k, 690); ctx.line_to(k + 14, 675); ctx.line_to(k + 28, 690); ctx.line_to(k + 28, 760)
        ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 2)
    ctx.rectangle(0, 700, W, 12); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 2)


def urgencias(ctx, lt, n_beds=4):
    _grad(ctx, (0.88, 0.95, 0.95), (0.80, 0.90, 0.92), 0, 900)
    rounded(ctx, 700, 70, 520, 100, 14); ctx.set_source_rgb(0.85, 0.12, 0.15); ctx.fill_preserve(); _outline(ctx, 4)
    text_center(ctx, "URGENCIAS", 960, 122, 64, (1, 1, 1), "Inter Display", outline=6)
    for k in range(6):
        on = 0.5 + 0.5 * math.sin(lt * 8)
        glow(ctx, 640 if k % 2 else 1280, 120, 40, (1, 0.2, 0.2), 0.5 * on)
    for k in range(n_beds):
        x = 260 + k * 460
        ctx.rectangle(x - 140, 700, 280, 50); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _outline(ctx, 4)
        _ell(ctx, x - 100, 690, 40, 18); ctx.set_source_rgb(0.95, 0.95, 1); ctx.fill_preserve(); _outline(ctx, 3)
        for lx in (-120, 120):
            ctx.move_to(x + lx, 750); ctx.line_to(x + lx, 880); _outline(ctx, 6)
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.70, 0.80, 0.82); ctx.fill()


def laboratorio_50s(ctx, lt):
    """Habitación infantil años 50 con aire de laboratorio."""
    _grad(ctx, (0.95, 0.88, 0.70), (0.90, 0.78, 0.60), 0, 900)
    for k in range(0, W, 80):
        ctx.rectangle(k, 0, 40, 900); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    px = 760
    ctx.rectangle(px - 130, 140, 260, 330); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve(); _outline(ctx, 5)
    rad_symbol(ctx, px, 250, 70, lt * 0.3)
    text_center(ctx, "¡EL FUTURO", px, 380, 34, RED, "Inter Display", outline=0)
    text_center(ctx, "ES ATÓMICO!", px, 425, 34, (0.15, 0.3, 0.6), "Inter Display", outline=0)
    ctx.rectangle(0, 760, W, 30); ctx.set_source_rgb(0.55, 0.35, 0.20); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.40, 0.55, 0.60); ctx.fill()
    for k in range(0, W, 90):
        ctx.rectangle(k, 900, 45, 180); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()


def museo(ctx, lt):
    _grad(ctx, (0.25, 0.22, 0.26), (0.15, 0.13, 0.16), 0, 900)
    for x in (300, 1620):
        ctx.rectangle(x - 50, 100, 100, 800); ctx.set_source_rgb(0.45, 0.42, 0.45); ctx.fill_preserve(); _outline(ctx, 4)
    from .fx import spotlight
    spotlight(ctx, 960, -40, 960, 900, 300, 0.22)
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.35, 0.25, 0.20); ctx.fill()
    for k in range(0, W, 140):
        ctx.move_to(k, 900); ctx.line_to(k + 70, 1080); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()


def plato_cine(ctx, lt, snow=0.0):
    """Plató de cine en blanco y negro: decorado de pueblo nevado de cartón."""
    _grad(ctx, (0.22, 0.22, 0.24), (0.10, 0.10, 0.11))
    ctx.rectangle(300, 150, 1320, 650); ctx.set_source_rgb(0.75, 0.78, 0.82); ctx.fill_preserve(); _outline(ctx, 5)
    for k, (x, h) in enumerate(((420, 300), (700, 380), (1000, 260), (1300, 340))):
        ctx.rectangle(x, 800 - h, 220, h); ctx.set_source_rgb(0.60, 0.62, 0.66); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.move_to(x - 20, 800 - h); ctx.line_to(x + 110, 800 - h - 90); ctx.line_to(x + 240, 800 - h); ctx.close_path()
        ctx.set_source_rgb(0.92, 0.92, 0.95); ctx.fill_preserve(); _outline(ctx, 3)
    for x in (300, 1620):
        ctx.move_to(x, 800); ctx.line_to(x + (100 if x < 900 else -100), 900); _outline(ctx, 6)
    from .fx import spotlight
    spotlight(ctx, 150, -40, 800, 850, 200, 0.18)
    spotlight(ctx, 1770, -40, 1100, 850, 200, 0.18)
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.20, 0.20, 0.22); ctx.fill()
    if snow > 0:
        _ell(ctx, 960, 900, 700, 30); ctx.set_source_rgba(1, 1, 1, 0.9 * snow); ctx.fill()


def salon_90(ctx, lt, dark=0.0, smoke_u=0.0):
    """Salón moderno con sofá y árbol."""
    _grad(ctx, lerp_col((0.95, 0.90, 0.82), (0.20, 0.15, 0.15), dark),
          lerp_col((0.90, 0.82, 0.72), (0.15, 0.10, 0.10), dark), 0, 900)
    ctx.rectangle(140, 220, 360, 260); ctx.set_source_rgb(*lerp_col((0.60, 0.80, 0.95), (0.08, 0.10, 0.20), dark))
    ctx.fill_preserve(); _outline(ctx, 5)
    ctx.move_to(320, 220); ctx.line_to(320, 480); ctx.move_to(140, 350); ctx.line_to(500, 350); _outline(ctx, 4)
    rounded(ctx, 1250, 640, 560, 200, 30); ctx.set_source_rgb(*lerp_col((0.45, 0.55, 0.75), (0.2, 0.2, 0.3), dark))
    ctx.fill_preserve(); _outline(ctx, 5)
    rounded(ctx, 1230, 560, 600, 110, 30); ctx.set_source_rgb(*lerp_col((0.40, 0.50, 0.70), (0.2, 0.2, 0.3), dark))
    ctx.fill_preserve(); _outline(ctx, 5)
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(*lerp_col((0.70, 0.52, 0.38), (0.2, 0.12, 0.1), dark)); ctx.fill()
    if smoke_u > 0:
        ctx.rectangle(0, 0, W, 400 * smoke_u); ctx.set_source_rgba(0.3, 0.3, 0.32, 0.5 * smoke_u); ctx.fill()


def calle_tienda(ctx, lt, open_=1.0):
    """Exterior de gran superficie de noche, con cola."""
    _grad(ctx, (0.08, 0.10, 0.22), (0.20, 0.18, 0.35), 0, 860)
    for k in range(40):
        ctx.arc((k * 137) % W, (k * 71) % 400, 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    ctx.rectangle(260, 260, 1400, 600); ctx.set_source_rgb(0.85, 0.85, 0.88); ctx.fill_preserve(); _outline(ctx, 5)
    rounded(ctx, 610, 290, 700, 110, 14); ctx.set_source_rgb(0.15, 0.35, 0.75); ctx.fill_preserve(); _outline(ctx, 4)
    text_center(ctx, "MEGA TIENDA", 960, 345, 66, (1, 1, 1), "Inter Display", outline=6)
    ctx.rectangle(760, 500, 400, 360); ctx.set_source_rgb(0.65, 0.85, 1); ctx.fill_preserve(); _outline(ctx, 4)
    glow(ctx, 960, 680, 300 * open_, (1, 0.95, 0.75), 0.4 * open_)
    ctx.move_to(960, 500); ctx.line_to(960, 860); _outline(ctx, 4)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.30, 0.30, 0.33); ctx.fill()
