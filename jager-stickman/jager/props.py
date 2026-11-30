"""Objetos que Jager (u otros) pueden sujetar o con los que interactúa.

Las funciones *_en_mano reciben las articulaciones en pantalla de quien lo
sujeta (world_joints) y colocan el objeto en la mano, orientado como el
antebrazo."""
from __future__ import annotations

import math

import cairo

INK = (0.10, 0.10, 0.11)


def hand_frame(j, side, scale=1.0):
    """(x, y, ángulo en grados del antebrazo) de la mano `side`."""
    hx, hy = j[f"hand_{side}"]
    ex, ey = j[f"elbow_{side}"]
    return hx, hy, math.degrees(math.atan2(hy - ey, hx - ex))


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(w)
    ctx.stroke()


def bone(ctx, x, y, ang, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(s, s)
    ctx.move_to(-38, -6); ctx.line_to(38, -6); ctx.line_to(38, 6); ctx.line_to(-38, 6); ctx.close_path()
    for ex in (-38, 38):
        for ey in (-9, 9):
            ctx.new_sub_path(); ctx.arc(ex, ey, 11, 0, 2 * math.pi)
    ctx.set_source_rgb(0.97, 0.95, 0.88)
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    ctx.fill_preserve()
    _o(ctx, 3)
    ctx.restore()


def bone_en_mano(ctx, j, side, s=1.0):
    x, y, a = hand_frame(j, side)
    bone(ctx, x, y, a + 90, s)


def marker(ctx, x, y, ang, s=1.0, cap=False, color=(0.86, 0.16, 0.18)):
    """Rotulador gordo; (x, y) es la mano y la punta queda a ~75*s delante."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(s, s)
    ctx.rectangle(-30, -11, 80, 22)
    ctx.set_source_rgb(0.95, 0.95, 0.95); ctx.fill_preserve(); _o(ctx)
    ctx.rectangle(-30, -11, 22, 22)
    ctx.set_source_rgb(*color); ctx.fill_preserve(); _o(ctx)
    ctx.move_to(50, -9); ctx.line_to(72, -3); ctx.line_to(72, 3); ctx.line_to(50, 9); ctx.close_path()
    ctx.set_source_rgb(*color); ctx.fill_preserve(); _o(ctx)
    ctx.restore()


MARKER_TIP = 72.0


def marker_tip(j, side, s=1.0):
    x, y, a = hand_frame(j, side)
    r = math.radians(a)
    return x + math.cos(r) * MARKER_TIP * s, y + math.sin(r) * MARKER_TIP * s


def remote(ctx, x, y, ang, s=1.0, pressed=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(s, s)
    ctx.rectangle(-10, -14, 56, 28)
    ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill_preserve(); _o(ctx)
    ctx.arc(30, 0, 7 if not pressed else 5, 0, 2 * math.pi)
    ctx.set_source_rgb(0.9, 0.15, 0.15 if not pressed else 0.1); ctx.fill()
    ctx.move_to(46, 0); ctx.line_to(60, 0); _o(ctx, 3)
    ctx.restore()


def snowman(ctx, x, ground, s=1.0, lt=0.0, hit=0.0):
    """Muñeco de nieve (sirve de escondite). hit: tambaleo 0..1."""
    ctx.save()
    ctx.translate(x, ground)
    ctx.rotate(math.radians(math.sin(lt * 18) * 6 * hit))
    ctx.scale(s, s)
    for r, cy in ((150, -140), (110, -360), (78, -520)):
        ctx.arc(0, cy, r, 0, 2 * math.pi)
        ctx.set_source_rgb(0.97, 0.98, 1.0); ctx.fill_preserve(); _o(ctx, 5)
        ctx.arc(-r * 0.35, cy - r * 0.35, r * 0.4, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    for ex in (-26, 26):
        ctx.arc(ex, -545, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(0, -520); ctx.line_to(70, -505); ctx.line_to(0, -500); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.55, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.arc(-40 + k * 20, -480 + abs(k - 2) * -6, 5, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK); ctx.fill()
    ctx.rectangle(-75, -440, 150, 30)                 # bufanda
    ctx.set_source_rgb(0.85, 0.2, 0.2); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(30, -420, 32, 90); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-85, -600); ctx.line_to(85, -600); _o(ctx, 10)   # sombrero
    ctx.rectangle(-55, -700, 110, 100); ctx.set_source_rgb(*INK); ctx.fill()
    for sx in (-1, 1):                                # brazos de rama
        ctx.move_to(sx * 100, -380); ctx.line_to(sx * 230, -470)
        ctx.move_to(sx * 190, -440); ctx.line_to(sx * 215, -500)
        ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def column(ctx, x, top, bottom, w=110):
    """Columna de piedra en primer plano (para esconderse)."""
    ctx.rectangle(x - w / 2, top, w, bottom - top)
    ctx.set_source_rgb(0.50, 0.44, 0.40); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(5):
        xx = x - w / 2 + 14 + k * (w - 28) / 4
        ctx.move_to(xx, top + 40); ctx.line_to(xx, bottom - 40)
        ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(5); ctx.stroke()
    for yy in (top, bottom - 40):
        ctx.rectangle(x - w / 2 - 18, yy, w + 36, 40)
        ctx.set_source_rgb(0.56, 0.50, 0.46); ctx.fill_preserve(); _o(ctx, 4)


def lever(ctx, x, y, ang, lt=0.0, s=1.0):
    """Palanca en una caja. ang: 0 = arriba, 90 = bajada. Devuelve el pomo."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rectangle(-80, 0, 160, 210)
    ctx.set_source_rgb(0.30, 0.30, 0.36); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(3):
        ctx.arc(-40 + k * 40, 50, 10, 0, 2 * math.pi)
        on = (k == int(lt * 6) % 3)
        ctx.set_source_rgb(*((1, 0.25, 0.25) if on else (0.4, 0.1, 0.1))); ctx.fill()
    ctx.restore()
    r = math.radians(-60 + ang * 1.2)
    kx, ky = x + math.sin(r) * 170 * s, y - math.cos(r) * 170 * s
    ctx.move_to(x, y + 10 * s); ctx.line_to(kx, ky)
    ctx.set_source_rgb(0.75, 0.75, 0.78); ctx.set_line_width(16 * s); ctx.stroke()
    ctx.arc(kx, ky, 26 * s, 0, 2 * math.pi)
    ctx.set_source_rgb(0.86, 0.16, 0.18); ctx.fill_preserve(); _o(ctx, 4)
    return kx, ky


def tap_ripple(ctx, x, y, u, color=(1, 1, 1)):
    """Onda de toque en una pantalla (u 0..1)."""
    if not 0 < u < 1:
        return
    for k in range(2):
        r = 20 + 90 * u + k * 25
        ctx.arc(x, y, r, 0, 2 * math.pi)
        ctx.set_source_rgba(*color, (1 - u) * 0.8)
        ctx.set_line_width(6)
        ctx.stroke()


def sparks(ctx, x, y, u, n=12, seed=0, color=(1, 0.85, 0.3), length=120):
    if not 0 < u < 1:
        return
    import random
    r = random.Random(seed)
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi)
        d0, d1 = length * u * 0.6, length * (0.3 + u)
        ctx.move_to(x + math.cos(a) * d0, y + math.sin(a) * d0)
        ctx.line_to(x + math.cos(a) * d1, y + math.sin(a) * d1)
        ctx.set_source_rgba(*color, 1 - u)
        ctx.set_line_width(6)
        ctx.stroke()


def paw(ctx, x, y, s=1.0):
    """Zarpa gigante del gato."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.arc(0, 0, 120, 0, 2 * math.pi)
    ctx.set_source_rgb(0.03, 0.03, 0.06); ctx.fill()
    for k in range(4):
        a = math.radians(-60 + k * 40 + 90)
        ctx.arc(math.cos(a) * 120, math.sin(a) * 120, 42, 0, 2 * math.pi)
        ctx.fill()
        cx, cy = math.cos(a) * 160, math.sin(a) * 160
        ctx.move_to(cx - 8, cy); ctx.line_to(cx + math.cos(a) * 45, cy + math.sin(a) * 45)
        ctx.line_to(cx + 8, cy); ctx.close_path()
        ctx.set_source_rgb(0.95, 0.95, 0.9); ctx.fill()
        ctx.set_source_rgb(0.03, 0.03, 0.06)
    ctx.restore()
