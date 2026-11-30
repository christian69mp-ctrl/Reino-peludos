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


# ----------------------------------------------------------------------------
# Bloque 10
# ----------------------------------------------------------------------------
def can(ctx, x, y, ang=0.0, s=1.0, label="REFRESCO"):
    """Lata roja genérica (sin marca)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(s, s)
    ctx.rectangle(-18, -32, 36, 64)
    ctx.set_source_rgb(0.82, 0.10, 0.12); ctx.fill_preserve(); _o(ctx)
    for yy in (-32, 32):
        ctx.save(); ctx.translate(0, yy); ctx.scale(18, 5)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.78, 0.78, 0.80); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(-18, 2); ctx.curve_to(-6, -8, 6, 12, 18, 2)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def can_en_mano(ctx, j, side, s=1.0):
    x, y, a = hand_frame(j, side)
    can(ctx, x, y - 8 * s, 0, s)


def candy_cane(ctx, x, y, ang, s=1.0, broken=0.0):
    """Bastón de caramelo; broken 0..1 lo parte por la mitad."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(s, s)
    def stick(path):
        path()
        ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.stroke()
        path()
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(12); ctx.stroke()
        ctx.set_dash([8, 8])
        path()
        ctx.set_source_rgb(0.88, 0.12, 0.15); ctx.set_line_width(12); ctx.stroke()
        ctx.set_dash([])
    if broken <= 0:
        stick(lambda: (ctx.move_to(0, 40), ctx.line_to(0, -60),
                       ctx.arc_negative(-22, -60, 22, 0, math.pi)))
    else:
        d = broken * 30
        stick(lambda: (ctx.move_to(0, 40), ctx.line_to(0, -10)))
        ctx.save(); ctx.translate(d, -d); ctx.rotate(broken * 0.8)
        stick(lambda: (ctx.move_to(0, -14), ctx.line_to(0, -60),
                       ctx.arc_negative(-22, -60, 22, 0, math.pi)))
        ctx.restore()
    ctx.restore()


def small_phone(ctx, x, y, ang, s=1.0, rec=True, lt=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(s, s)
    ctx.rectangle(-22, -40, 44, 80)
    ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.fill_preserve(); _o(ctx)
    ctx.rectangle(-17, -33, 34, 64)
    ctx.set_source_rgb(0.35, 0.55, 0.85); ctx.fill()
    if rec and int(lt * 3) % 2 == 0:
        ctx.arc(10, -26, 5, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 0.2, 0.2); ctx.fill()
    ctx.restore()


def ring_light(ctx, x, ground, h=560, lt=0.0):
    ctx.move_to(x, ground); ctx.line_to(x, ground - h + 120)
    ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.set_line_width(10); ctx.stroke()
    for dx in (-60, 60):
        ctx.move_to(x, ground - 40); ctx.line_to(x + dx, ground)
        ctx.stroke()
    cy = ground - h
    from .fx import glow
    glow(ctx, x, cy, 260, (1, 0.97, 0.9), 0.35)
    ctx.arc(x, cy, 110, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 1, 0.97); ctx.set_line_width(26); ctx.stroke()
    ctx.arc(x, cy, 110, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()


def santa_icon(ctx, x, y, s=1.0, style="rojo", fat=1.0):
    """Mini Papá Noel dibujado (para portadas, lienzos y bocetos)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    red = {"rojo": (0.82, 0.12, 0.14), "boceto": (0.25, 0.22, 0.2),
           "verde": (0.15, 0.45, 0.25)}[style]
    lw = 3 if style == "boceto" else 2
    ctx.save(); ctx.scale(fat, 1)
    ctx.arc(0, 40, 48, 0, 2 * math.pi); ctx.restore()
    if style == "boceto":
        ctx.set_source_rgb(*red); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.set_source_rgb(*red); ctx.fill_preserve(); _o(ctx, lw)
        ctx.rectangle(-48 * fat, 34, 96 * fat, 12); ctx.set_source_rgb(0.15, 0.1, 0.05); ctx.fill()
    ctx.arc(0, -22, 26, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 0.92, 0.86) if style != "boceto" else ctx.set_source_rgba(0, 0, 0, 0)
    ctx.fill_preserve(); ctx.set_source_rgb(*INK if style != "boceto" else red)
    ctx.set_line_width(lw); ctx.stroke()
    ctx.move_to(-26, -14); ctx.curve_to(-28, 30, 28, 30, 26, -14)
    if style == "boceto":
        ctx.set_source_rgb(*red); ctx.stroke()
    else:
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, lw)
    ctx.move_to(-26, -34); ctx.curve_to(-14, -70, 20, -74, 40, -50); ctx.line_to(26, -36)
    ctx.close_path()
    if style == "boceto":
        ctx.set_source_rgb(*red); ctx.stroke()
    else:
        ctx.set_source_rgb(*red); ctx.fill_preserve(); _o(ctx, lw)
        ctx.arc(40, -50, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    for ex in (-9, 9):
        ctx.arc(ex, -24, 3, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def magazine(ctx, x, y, u, title, year, style="rojo", rot=0.0):
    """Portada de revista antigua que aparece (u 0..1)."""
    if u <= 0:
        return
    from .fx import back, text_center
    k = back(min(1, u / 0.5))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(rot))
    ctx.scale(k, k)
    ctx.rectangle(-120, -160, 240, 320)
    ctx.set_source_rgb(0.96, 0.92, 0.80); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(-120, -160, 240, 56)
    ctx.set_source_rgb(0.25, 0.2, 0.18); ctx.fill()
    text_center(ctx, title, 0, -132, 26, (0.96, 0.92, 0.8), "Inter Display")
    santa_icon(ctx, 0, 20, 1.15, style)
    text_center(ctx, year, 0, 135, 30, (0.3, 0.22, 0.15), "Inter Display")
    ctx.restore()


def easel(ctx, x, ground, progress, fat=1.0, blush=0.0):
    """Caballete con lienzo; progress 0..1 pinta el retrato de Papá Noel."""
    ctx.set_source_rgb(0.45, 0.30, 0.16); ctx.set_line_width(14)
    for a, b in (((x - 120, ground), (x - 30, ground - 560)), ((x + 120, ground), (x + 30, ground - 560)),
                 ((x, ground - 80), (x, ground - 540))):
        ctx.move_to(*a); ctx.line_to(*b); ctx.stroke()
    cx, cy = x, ground - 420
    ctx.rectangle(cx - 170, cy - 200, 340, 380)
    ctx.set_source_rgb(0.99, 0.98, 0.95); ctx.fill_preserve(); _o(ctx, 6)
    ctx.save()
    ctx.rectangle(cx - 170, cy + 180 - 380 * progress, 340, 380 * progress)
    ctx.clip()
    santa_icon(ctx, cx, cy + 10, 2.3, "rojo", fat)
    if blush > 0:
        for ex in (-36, 36):
            ctx.arc(cx + ex, cy - 30, 14, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 0.45, 0.45, 0.7 * blush); ctx.fill()
    ctx.restore()
    ctx.rectangle(cx - 190, cy + 175, 380, 20)
    ctx.set_source_rgb(0.45, 0.30, 0.16); ctx.fill_preserve(); _o(ctx, 3)


def reindeer(ctx, x, ground, s=1.0, eyes=1.0, lt=0.0, seed=0):
    """Silueta de reno con ojos brillantes."""
    ctx.save()
    ctx.translate(x, ground)
    ctx.scale(s, s)
    bob = math.sin(lt * 2 + seed) * 4
    ctx.save(); ctx.translate(0, -260 + bob); ctx.scale(170, 80)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    for lx in (-120, -70, 70, 120):
        ctx.rectangle(lx - 10, -200 + bob, 20, 200 - bob)
    ctx.move_to(130, -300 + bob); ctx.line_to(200, -420 + bob); ctx.line_to(250, -400 + bob)
    ctx.line_to(190, -280 + bob); ctx.close_path()
    ctx.set_source_rgb(0.05, 0.04, 0.08); ctx.fill()
    ctx.save(); ctx.translate(230, -420 + bob); ctx.scale(55, 38)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    for d in (-1, 1):                                    # cornamenta
        ctx.move_to(220 + d * 10, -450 + bob); ctx.line_to(200 + d * 40, -560 + bob)
        ctx.move_to(205 + d * 25, -500 + bob); ctx.line_to(170 + d * 50, -530 + bob)
        ctx.move_to(200 + d * 40, -560 + bob); ctx.line_to(230 + d * 60, -600 + bob)
        ctx.set_source_rgb(0.05, 0.04, 0.08); ctx.set_line_width(12); ctx.stroke()
    if eyes > 0:
        from .fx import glow
        for ex in (215, 245):
            glow(ctx, ex, -428 + bob, 30, (1, 0.9, 0.3), 0.6 * eyes)
            ctx.arc(ex, -428 + bob, 6, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 0.9, 0.3, eyes); ctx.fill()
    ctx.restore()


def desk(ctx, x, ground, paper_u, lt=0.0):
    """Mesa de dibujante con un boceto de Papá Noel que se va dibujando."""
    ctx.rectangle(x - 230, ground - 300, 460, 26)
    ctx.set_source_rgb(0.42, 0.27, 0.14); ctx.fill_preserve(); _o(ctx, 4)
    for lx in (x - 200, x + 200):
        ctx.rectangle(lx - 10, ground - 275, 20, 275)
        ctx.fill_preserve(); _o(ctx, 3)
        ctx.set_source_rgb(0.42, 0.27, 0.14)
    ctx.save()
    ctx.translate(x, ground - 300)
    ctx.rotate(math.radians(-14))
    ctx.rectangle(-150, -230, 300, 230)
    ctx.set_source_rgb(0.97, 0.94, 0.85); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-150, -230 + 230 * (1 - paper_u), 300, 230 * paper_u)
    ctx.clip()
    santa_icon(ctx, 0, -110, 1.25, "boceto")
    ctx.restore()
