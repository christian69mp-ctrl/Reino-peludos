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


# ----------------------------------------------------------------------------
# Bloque 9: renos, trineo, podio, libro, almacenes, folletos, fuego
# ----------------------------------------------------------------------------
BROWN = (0.58, 0.38, 0.22)
BROWN_D = (0.40, 0.25, 0.13)
BELLY = (0.86, 0.74, 0.58)


def antler(ctx, x, y, s=1.0, side=1, color=(0.45, 0.30, 0.16)):
    """Una cuerna (para dibujarla suelta, p. ej. cayéndose)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * side, s)
    ctx.move_to(0, 0); ctx.curve_to(10, -40, 30, -70, 60, -100)
    ctx.move_to(18, -45); ctx.line_to(55, -55)
    ctx.move_to(35, -72); ctx.line_to(40, -110)
    ctx.move_to(60, -100); ctx.line_to(90, -110)
    ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.stroke_preserve()
    ctx.set_source_rgb(*color); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def reindeer_toon(ctx, x, ground, s=1.0, facing=1, antlers=True, female=False, rudolph=False,
                  phase=None, flying=False, lt=0.0, expr="neutral", nose_glow=1.0, medal=False):
    """Reno de dibujos (de perfil). phase: fase de andar (None = quieto)."""
    ctx.save()
    ctx.translate(x, ground)
    ctx.scale(s * facing, s)
    bob = 0 if phase is None else abs(math.sin(phase * 2 * math.pi)) * 6
    if flying:
        bob = math.sin(lt * 4) * 10
    ctx.translate(0, -bob)
    # patas
    for k, lx in enumerate((-70, -40, 45, 75)):
        sw = 0 if phase is None else math.sin(phase * 2 * math.pi + (k % 2) * math.pi) * 25
        if flying:
            sw = 50 if k < 2 else -50
        ang = math.radians(sw)
        x1, y1 = lx + math.sin(ang) * 95, -100 + math.cos(ang) * 95 + (-30 if flying else 0)
        ctx.move_to(lx, -110); ctx.line_to(x1, y1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke_preserve()
        ctx.set_source_rgb(*BROWN_D); ctx.set_line_width(10); ctx.stroke()
        ctx.arc(x1, y1, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    # cuerpo
    ctx.save(); ctx.translate(0, -150); ctx.scale(120, 58); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*BROWN); ctx.fill_preserve(); _o(ctx, 5)
    ctx.save(); ctx.translate(10, -125); ctx.scale(80, 26); ctx.arc(0, 0, 1, 0, math.pi); ctx.restore()
    ctx.set_source_rgb(*BELLY); ctx.fill()
    ctx.move_to(-118, -165); ctx.curve_to(-140, -175, -150, -160, -140, -150)  # cola
    ctx.set_source_rgb(*BELLY); ctx.set_line_width(14); ctx.stroke()
    # cuello y cabeza
    ctx.move_to(80, -180); ctx.line_to(120, -260); ctx.line_to(150, -250); ctx.line_to(120, -165)
    ctx.close_path(); ctx.set_source_rgb(*BROWN); ctx.fill_preserve(); _o(ctx, 5)
    if medal:
        ctx.move_to(95, -200); ctx.line_to(125, -165); ctx.line_to(150, -200)
        ctx.set_source_rgb(0.2, 0.4, 0.8); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(125, -160, 18, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.78, 0.2); ctx.fill_preserve(); _o(ctx, 3)
    if antlers:
        for d in (-12, 12):
            antler(ctx, 128 + d, -305, 0.85, 1 if d > 0 else -1)
    ctx.save(); ctx.translate(140, -280); ctx.rotate(0.2); ctx.scale(52, 40)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*BROWN); ctx.fill_preserve(); _o(ctx, 5)
    ctx.save(); ctx.translate(182, -268); ctx.scale(28, 22); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*BELLY); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(112, -310); ctx.line_to(92, -330); ctx.line_to(120, -318); ctx.close_path()
    ctx.set_source_rgb(*BROWN); ctx.fill_preserve(); _o(ctx, 3)
    # ojo
    blink = (lt * 1.7) % 3.2 < 0.12
    if blink:
        ctx.move_to(138, -292); ctx.line_to(156, -292); _o(ctx, 4)
    else:
        ctx.arc(147, -292, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(150, -292, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if female:                                         # pestañas y lazo
        for k in range(3):
            a = math.radians(-120 + k * 30)
            ctx.move_to(147 + math.cos(a) * 11, -292 + math.sin(a) * 11)
            ctx.line_to(147 + math.cos(a) * 20, -292 + math.sin(a) * 20)
            _o(ctx, 3)
        ctx.save(); ctx.translate(108, -322)
        for d in (-1, 1):
            ctx.move_to(0, 0); ctx.line_to(d * 26, -16); ctx.line_to(d * 26, 16); ctx.close_path()
            ctx.set_source_rgb(0.95, 0.35, 0.6); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(0, 0, 8, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.35, 0.6); ctx.fill_preserve(); _o(ctx, 3)
        ctx.restore()
    # boca
    ctx.move_to(178, -252)
    if expr == "feliz":
        ctx.curve_to(186, -240, 198, -240, 204, -252)
    else:
        ctx.line_to(200, -252)
    _o(ctx, 3)
    # nariz
    if rudolph:
        from .fx import glow
        glow(ctx, 210, -275, 70 * nose_glow + 10, (1, 0.15, 0.1), 0.6 * nose_glow)
        ctx.arc(210, -275, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.12, 0.1)
    else:
        ctx.arc(208, -275, 11, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.1, 0.08)
    ctx.fill()
    ctx.restore()


def sleigh(ctx, x, y, s=1.0, lt=0.0):
    """Trineo con Papá Noel (de perfil, mirando a la derecha)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 40); ctx.curve_to(-170, 60, -150, 80, -120, 80); ctx.line_to(170, 80)
    ctx.curve_to(200, 80, 210, 50, 190, 40)
    ctx.set_source_rgb(0.85, 0.7, 0.2); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-140, -60); ctx.line_to(140, -60); ctx.curve_to(170, -20, 160, 40, 120, 50)
    ctx.line_to(-130, 50); ctx.curve_to(-160, 20, -160, -30, -140, -60); ctx.close_path()
    ctx.set_source_rgb(0.80, 0.12, 0.14); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(-130, -40); ctx.curve_to(-60, -20, 60, -20, 130, -40)
    ctx.set_source_rgb(0.98, 0.8, 0.25); ctx.set_line_width(6); ctx.stroke()
    santa_icon(ctx, -20, -110, 1.0, "rojo")
    ctx.save(); ctx.translate(-110, -90)                 # saco
    ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    ctx.restore()


def podium(ctx, x, ground, labels=("2", "1", "3")):
    from .fx import text_center
    for i, (dx, h, lab) in enumerate(((-220, 160, labels[0]), (0, 240, labels[1]), (220, 120, labels[2]))):
        ctx.rectangle(x + dx - 110, ground - h, 220, h)
        ctx.set_source_rgb(*((0.80, 0.80, 0.84), (0.98, 0.80, 0.25), (0.80, 0.55, 0.35))[i])
        ctx.fill_preserve(); _o(ctx, 5)
        text_center(ctx, lab, x + dx, ground - h / 2, 70, INK, "Inter Display")


def trophy(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, -90); ctx.line_to(40, -90); ctx.curve_to(40, -20, 10, -10, 8, 0)
    ctx.line_to(-8, 0); ctx.curve_to(-10, -10, -40, -20, -40, -90); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.78, 0.2); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-25, 0, 50, 14); ctx.fill_preserve(); _o(ctx, 3)
    ctx.set_source_rgb(0.98, 0.78, 0.2)
    for d in (-1, 1):
        ctx.arc(d * 48, -65, 16, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def old_book(ctx, x, y, s=1.0, open_u=1.0, page=None):
    """Libro antiguo de leyendas. page(ctx, x0, y0) dibuja en la página derecha."""
    from .fx import text_center
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 230 * open_u
    ctx.rectangle(-w - 10, -170, w * 2 + 20, 340)
    ctx.set_source_rgb(0.45, 0.25, 0.12); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(-w, -160, w, 320); ctx.set_source_rgb(0.96, 0.92, 0.80); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, -160, w, 320); ctx.fill_preserve(); _o(ctx, 3)
    if open_u > 0.6:
        text_center(ctx, "LEYENDAS", -w / 2, -110, 30, (0.35, 0.2, 0.1), "Inter Display")
        text_center(ctx, "ANTIGUAS", -w / 2, -72, 30, (0.35, 0.2, 0.1), "Inter Display")
        for k in range(6):
            ctx.move_to(-w + 30, -20 + k * 26); ctx.line_to(-30, -20 + k * 26)
            ctx.set_source_rgba(0.3, 0.2, 0.1, 0.5); ctx.set_line_width(4); ctx.stroke()
        if page:
            page(ctx, w / 2, 0)
    ctx.restore()


def store_front(ctx, x, ground, lt=0.0):
    """Fachada de grandes almacenes de 1939 (genérica)."""
    from .fx import glow, text_center
    w, h = 1100, 640
    ctx.rectangle(x - w / 2, ground - h, w, h)
    ctx.set_source_rgb(0.72, 0.56, 0.42); ctx.fill_preserve(); _o(ctx, 6)
    ctx.rectangle(x - w / 2 - 20, ground - h - 40, w + 40, 60)
    ctx.set_source_rgb(0.30, 0.20, 0.14); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, "GRANDES ALMACENES · CHICAGO", x, ground - h - 10, 40, (0.98, 0.85, 0.5), "Inter Display")
    for k in range(4):
        wx = x - w / 2 + 60 + k * 260
        ctx.rectangle(wx, ground - 360, 200, 240)
        ctx.set_source_rgb(0.98, 0.88, 0.6); ctx.fill_preserve(); _o(ctx, 5)
        glow(ctx, wx + 100, ground - 240, 160, (1, 0.9, 0.6), 0.25)
        if k % 2 == 0:
            santa_icon(ctx, wx + 100, ground - 230, 0.8, "rojo")
    for k in range(5):
        ctx.rectangle(x - w / 2 + 40 + k * 215, ground - h + 50, 140, 140)
        ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill_preserve(); _o(ctx, 4)


def booklet(ctx, x, y, ang, s=1.0):
    from .fx import text_center
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.rectangle(-45, -60, 90, 120)
    ctx.set_source_rgb(0.85, 0.15, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -5, 22, 0, 2 * math.pi); ctx.set_source_rgb(0.58, 0.38, 0.22); ctx.fill()
    ctx.arc(14, 0, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.2, 0.15); ctx.fill()
    text_center(ctx, "RUDOLPH", 0, 42, 16, (1, 1, 1), "Inter Display")
    ctx.restore()


def flame(ctx, x, y, size, lt, seed=0):
    """Llama animada (base en x, y)."""
    from .fx import glow
    glow(ctx, x, y - size * 0.5, size * 1.4, (1, 0.55, 0.15), 0.45)
    for k, (col, f) in enumerate((((0.95, 0.25, 0.08), 1.0), ((1.0, 0.6, 0.1), 0.72), ((1.0, 0.92, 0.45), 0.42))):
        sz = size * f
        w = math.sin(lt * 9 + seed + k) * sz * 0.12
        ctx.move_to(x - sz * 0.45, y)
        ctx.curve_to(x - sz * 0.6, y - sz * 0.5, x - sz * 0.1 + w, y - sz * 0.8, x + w * 2, y - sz * 1.25)
        ctx.curve_to(x + sz * 0.15 + w, y - sz * 0.75, x + sz * 0.6, y - sz * 0.5, x + sz * 0.45, y)
        ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill()


def fire(ctx, x, y, width, height, lt, intensity=1.0, seed=0):
    """Fuego: varias llamas a lo ancho."""
    if intensity <= 0:
        return
    n = max(2, int(width / 45))
    for i in range(n):
        fx = x - width / 2 + (i + 0.5) * width / n
        h = height * intensity * (0.6 + 0.4 * abs(math.sin(i * 1.7 + seed)))
        flame(ctx, fx, y, h, lt, seed + i)


def smoke(ctx, x, y, lt, amount=1.0, seed=0):
    from .fx import glow
    for k in range(8):
        u = (lt * 0.5 + k / 8 + seed * 0.13) % 1
        glow(ctx, x + math.sin(u * 5 + k) * 40 + u * 60, y - u * 420, 40 + u * 80, (0.35, 0.33, 0.33),
             0.5 * (1 - u) * amount)


def candle_tree(ctx, x, ground, lt, burning=0.0, lit=7, tinsel=None, bulbs=None):
    """Árbol de Navidad antiguo con velas encendidas."""
    ctx.save(); ctx.translate(x, ground)
    ctx.rectangle(-22, -60, 44, 60); ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.fill()
    tiers = ((240, 0), (200, -150), (150, -290), (100, -410))
    for wd, yy in tiers:
        ctx.move_to(-wd, yy - 60); ctx.line_to(0, yy - 260); ctx.line_to(wd, yy - 60); ctx.close_path()
        ctx.set_source_rgb(0.12, 0.40, 0.20); ctx.fill_preserve(); _o(ctx, 4)
    for i, (cx, cy) in enumerate(((-170, -90), (160, -95), (-120, -240), (120, -235), (-70, -380), (75, -370), (0, -520))):
        if bulbs is not None:
            continue
        ctx.rectangle(cx - 7, cy - 34, 14, 34); ctx.set_source_rgb(0.98, 0.96, 0.85); ctx.fill_preserve(); _o(ctx, 2)
        if i < lit:
            flame(ctx, cx, cy - 34, 26 * (1 + (2.5 if (burning > 0 and i == 1) else 0) * burning), lt, i)
    if tinsel is not None:                       # espumillón: color (r, g, b)
        for k, (yy, wd) in enumerate(((-120, 200), (-270, 150), (-400, 100))):
            ctx.move_to(-wd, yy)
            ctx.curve_to(-wd / 2, yy + 40, wd / 2, yy + 40, wd, yy)
            ctx.set_source_rgb(*tinsel); ctx.set_line_width(12); ctx.set_dash([6, 4]); ctx.stroke()
            ctx.set_dash([])
    if bulbs is not None:                        # luces eléctricas: bulbs 0..1 encendidas
        from .fx import glow
        for k in range(16):
            yy = -60 - (k * 31) % 460
            wd = 220 * (1 - (-yy) / 560)
            bx = (k % 4 - 1.5) / 1.5 * wd * 0.8
            col = ((1, 0.3, 0.3), (1, 0.85, 0.3), (0.4, 0.8, 1), (0.5, 1, 0.5))[k % 4]
            on = bulbs * (0.6 + 0.4 * math.sin(lt * 5 + k))
            if on > 0.05:
                glow(ctx, bx, yy, 30, col, 0.6 * on)
            ctx.arc(bx, yy, 9, 0, 2 * math.pi)
            ctx.set_source_rgb(*(col if bulbs > 0.05 else (0.6, 0.6, 0.6))); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


# ----------------------------------------------------------------------------
# Bloque 8
# ----------------------------------------------------------------------------
CANDLES = ((-170, -90), (160, -95), (-120, -240), (120, -235), (-70, -380), (75, -370), (0, -520))


def candle_tip(tree_x, ground, i, s=1.0):
    cx, cy = CANDLES[i]
    return tree_x + cx * s, ground + (cy - 40) * s


def match(ctx, x, y, ang, s=1.0, lit=True, lt=0.0):
    """Cerilla larga; (x, y) es la mano. Devuelve la punta."""
    r = math.radians(ang)
    tx, ty = x + math.cos(r) * 110 * s, y + math.sin(r) * 110 * s
    ctx.move_to(x, y); ctx.line_to(tx, ty)
    ctx.set_source_rgb(*INK); ctx.set_line_width(9 * s); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(tx, ty)
    ctx.set_source_rgb(0.92, 0.80, 0.55); ctx.set_line_width(5 * s); ctx.stroke()
    ctx.arc(tx, ty, 7 * s, 0, 2 * math.pi); ctx.set_source_rgb(0.7, 0.1, 0.1); ctx.fill()
    if lit:
        flame(ctx, tx, ty, 26 * s, lt, 3)
    return tx, ty


def bucket(ctx, x, y, s=1.0, ang=0.0, water=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-40, -50); ctx.line_to(40, -50); ctx.line_to(30, 30); ctx.line_to(-30, 30); ctx.close_path()
    ctx.set_source_rgb(0.6, 0.62, 0.66); ctx.fill_preserve(); _o(ctx, 4)
    if water:
        ctx.save(); ctx.translate(0, -50); ctx.scale(40, 9); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.4, 0.7, 0.95); ctx.fill()
    ctx.arc(0, -50, 44, math.pi, 2 * math.pi); _o(ctx, 3)
    ctx.restore()


def splash(ctx, x0, y0, x1, y1, u, n=26, seed=2):
    """Chorro de agua de (x0, y0) a (x1, y1)."""
    if not 0 < u < 1.2:
        return
    import random
    r = random.Random(seed)
    for _ in range(n):
        k = min(1.0, u * r.uniform(0.8, 1.3))
        x = x0 + (x1 - x0) * k + r.uniform(-30, 30) * k
        y = y0 + (y1 - y0) * k - math.sin(math.pi * k) * 120 + r.uniform(-20, 20)
        ctx.arc(x, y, r.uniform(5, 12), 0, 2 * math.pi)
        ctx.set_source_rgba(0.4, 0.7, 0.98, 0.85 * (1.2 - u)); ctx.fill()


def notes(ctx, x, y, lt, n=3, seed=0):
    """Notas musicales que suben."""
    for k in range(n):
        u = (lt * 0.6 + k / n + seed * 0.1) % 1
        nx, ny = x + math.sin(u * 6 + k) * 30, y - u * 160
        ctx.arc(nx, ny, 10, 0, 2 * math.pi)
        ctx.set_source_rgba(*INK, 1 - u); ctx.fill()
        ctx.move_to(nx + 9, ny); ctx.line_to(nx + 9, ny - 36); ctx.line_to(nx + 22, ny - 28)
        ctx.set_source_rgba(*INK, 1 - u); ctx.set_line_width(4); ctx.stroke()


def exit_sign(ctx, x, y, u, s=1.0):
    """Cartel verde de evacuación (genérico)."""
    if u <= 0:
        return
    from .fx import back, text_center
    k = back(min(1, u / 0.5)) * s
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-150, -70, 300, 140)
    ctx.set_source_rgb(0.1, 0.62, 0.3); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(-80, -25, 12, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.move_to(-82, -12); ctx.line_to(-95, 20); ctx.line_to(-110, 40)
    ctx.move_to(-95, 20); ctx.line_to(-75, 40)
    ctx.move_to(-88, 0); ctx.line_to(-110, 5); ctx.move_to(-88, 0); ctx.line_to(-65, -10)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-40, 0); ctx.line_to(20, 0); ctx.line_to(5, -15); ctx.move_to(20, 0); ctx.line_to(5, 15)
    ctx.stroke()
    text_center(ctx, "SALIDA", 85, 0, 34, (1, 1, 1), "Inter Display")
    ctx.restore()


def anvil(ctx, x, ground):
    ctx.move_to(x - 120, ground - 160); ctx.line_to(x + 90, ground - 160); ctx.curve_to(x + 150, ground - 160,
                x + 170, ground - 140, x + 120, ground - 130)
    ctx.line_to(x + 60, ground - 110); ctx.line_to(x + 50, ground - 40); ctx.line_to(x + 90, ground)
    ctx.line_to(x - 90, ground); ctx.line_to(x - 50, ground - 40); ctx.line_to(x - 60, ground - 110)
    ctx.line_to(x - 120, ground - 130); ctx.close_path()
    ctx.set_source_rgb(0.28, 0.28, 0.32); ctx.fill_preserve(); _o(ctx, 4)


def hammer(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(80, 0)
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.set_line_width(10); ctx.stroke()
    ctx.rectangle(70, -22, 30, 44); ctx.set_source_rgb(0.35, 0.35, 0.4); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def garland(ctx, pts, color, lt, sparkle=1.0):
    """Tira de espumillón por los puntos dados."""
    from .fx import glow
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgb(*color); ctx.set_line_width(14); ctx.set_dash([5, 3]); ctx.stroke(); ctx.set_dash([])
    if sparkle > 0:
        for k, (px, py) in enumerate(pts):
            a = 0.5 + 0.5 * math.sin(lt * 6 + k)
            glow(ctx, px, py, 18, (1, 1, 1), 0.7 * a * sparkle)


def glitter(ctx, x, y, lt, n=40, spread=300, seed=4):
    import random
    r = random.Random(seed)
    for _ in range(n):
        u = (lt * r.uniform(0.3, 0.7) + r.random()) % 1
        gx = x + r.uniform(-spread, spread) * u
        gy = y + u * 500 + r.uniform(-30, 30)
        ctx.rectangle(gx, gy, 6, 6)
        ctx.set_source_rgba(*(((1, 0.3, 0.8), (0.3, 1, 0.9), (1, 0.9, 0.2), (0.6, 0.6, 1))[int(gx) % 4]), 1 - u)
        ctx.fill()


def switch(ctx, x, y, on, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-30, -50, 60, 100); ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-10, -30 if on else 0, 20, 30)
    ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.fill()
    ctx.restore()
    return x, y - 15 * s if on else y + 15 * s


def price_tag(ctx, x, y, u, text="CARÍSIMAS", sub="1882"):
    if u <= 0:
        return
    from .fx import back, text_center
    k = back(min(1, u / 0.5))
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(-10 + 6 * math.sin(u * 8))); ctx.scale(k, k)
    ctx.move_to(-170, -80); ctx.line_to(150, -80); ctx.line_to(210, 0); ctx.line_to(150, 80)
    ctx.line_to(-170, 80); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.85, 0.3); ctx.fill_preserve(); _o(ctx, 5)
    ctx.arc(150, 0, 14, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "$$$", -10, -25, 60, (0.2, 0.5, 0.25), "Inter Display")
    text_center(ctx, text, -10, 38, 40, INK, "Inter Display")
    ctx.restore()


def suitcase(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-70, 0, 140, 100); ctx.set_source_rgb(0.75, 0.35, 0.2); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, 0, 22, math.pi, 2 * math.pi); _o(ctx, 6)
    for dx in (-40, 40):
        ctx.rectangle(dx - 6, 0, 12, 100); ctx.set_source_rgb(0.5, 0.22, 0.12); ctx.fill()
    ctx.restore()


def cat_jaws(ctx, u, w=1920, h=1080):
    """Fauces gigantes que se cierran sobre la pantalla (u 0..1)."""
    if u <= 0:
        return
    from .fx import ease_in
    k = ease_in(u)
    top = -h * 0.55 + k * h * 0.55 + 20
    bot = h * 1.05 - k * h * 0.55 - 20
    for y, d in ((top, 1), (bot, -1)):
        ctx.rectangle(0, y - h if d > 0 else y, w, h)
        ctx.set_source_rgb(0.04, 0.03, 0.05); ctx.fill()
        for i in range(12):
            tx = i * w / 12 + (w / 24 if d < 0 else 0)
            ctx.move_to(tx, y); ctx.line_to(tx + w / 24, y + d * 90); ctx.line_to(tx + w / 12, y)
            ctx.close_path(); ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(0, y - 4 if d > 0 else y, w, 4)


# ----------------------------------------------------------------------------
# Bloque 7
# ----------------------------------------------------------------------------
def cat_body(ctx, x, ground, s=1.0, phase=0.0, facing=1, eyes=1.0, lt=0.0, belly_xray=0.0):
    """Gato de Navidad gigante, de cuerpo entero, caminando (silueta)."""
    from .fx import glow
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    dark = (0.04, 0.03, 0.07)
    for k, lx in enumerate((-200, -130, 130, 200)):          # patas
        sw = math.sin(phase * 2 * math.pi + (k % 2) * math.pi) * 18
        ctx.save(); ctx.translate(lx, -260); ctx.rotate(math.radians(sw))
        ctx.rectangle(-30, 0, 60, 260); ctx.restore()
    ctx.save(); ctx.translate(0, -380); ctx.scale(300, 150); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.move_to(-280, -420)                                   # cola
    ctx.curve_to(-450, -500 + math.sin(lt * 2) * 40, -480, -700, -380, -760 + math.sin(lt * 2) * 30)
    ctx.set_source_rgb(*dark); ctx.set_line_width(50); ctx.stroke()
    ctx.set_source_rgb(*dark); ctx.fill()
    ctx.save(); ctx.translate(320, -560); ctx.scale(170, 150); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.fill()
    for d in (-1, 1):                                         # orejas
        ctx.move_to(320 + d * 70, -680); ctx.line_to(320 + d * 150, -830); ctx.line_to(320 + d * 150, -640)
        ctx.close_path(); ctx.fill()
    ctx.move_to(200, -500); ctx.line_to(150, -380); ctx.line_to(330, -400); ctx.close_path(); ctx.fill()
    if eyes > 0:
        for ex in (270, 390):
            glow(ctx, ex, -580, 70, (1, 0.85, 0.1), 0.5 * eyes)
            ctx.save(); ctx.translate(ex, -580); ctx.scale(1, eyes)
            ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(1, 0.86, 0.15); ctx.fill()
            ctx.save(); ctx.translate(ex + 6, -580); ctx.scale(1, eyes)
            ctx.move_to(0, -26); ctx.curve_to(8, -8, 8, 8, 0, 26); ctx.curve_to(-8, 8, -8, -8, 0, -26)
            ctx.restore(); ctx.set_source_rgb(0.05, 0.03, 0.02); ctx.fill()
    if belly_xray > 0:                                        # tripa con rayos X: gente dentro
        ctx.save(); ctx.translate(0, -380); ctx.scale(220, 110)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.2, 0.9, 0.6, 0.35 * belly_xray); ctx.fill()
        for k, px in enumerate((-110, 0, 110)):
            yy = -380 + math.sin(lt * 4 + k) * 10
            ctx.arc(px, yy - 50, 18, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, belly_xray); ctx.set_line_width(5); ctx.stroke()
            ctx.move_to(px, yy - 32); ctx.line_to(px, yy + 20)
            ctx.move_to(px - 30, yy - 40 - 20 * math.sin(lt * 6 + k)); ctx.line_to(px, yy - 20)
            ctx.line_to(px + 30, yy - 40 + 20 * math.sin(lt * 6 + k))
            ctx.stroke()
    ctx.restore()


def sheep(ctx, x, ground, s=1.0, lt=0.0, sheared=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for lx in (-50, -20, 25, 55):
        ctx.rectangle(lx - 7, -60, 14, 60); ctx.set_source_rgb(*INK); ctx.fill()
    puff = 1 - 0.6 * sheared
    for k in range(9):
        a = k / 9 * 2 * math.pi
        ctx.arc(math.cos(a) * 70 * puff, -110 + math.sin(a) * 45 * puff, 38 * puff + 8, 0, 2 * math.pi)
    ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.fill_preserve(); _o(ctx, 3)
    ctx.save(); ctx.translate(95, -130 + math.sin(lt * 3) * 3); ctx.scale(30, 24)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill()
    ctx.arc(103, -136, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def spinning_wheel(ctx, x, ground, lt, speed=1.0):
    ctx.save(); ctx.translate(x, ground)
    ctx.move_to(-90, 0); ctx.line_to(-20, -200); ctx.move_to(90, 0); ctx.line_to(20, -200)
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.set_line_width(12); ctx.stroke()
    ctx.translate(0, -220)
    ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.set_line_width(12); ctx.stroke()
    for k in range(8):
        a = lt * 4 * speed + k * math.pi / 4
        ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 110, math.sin(a) * 110)
        ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def progress_bar(ctx, x, y, w, u, label="", col=(0.3, 0.85, 0.45)):
    from .fx import rounded, text_center
    rounded(ctx, x - w / 2, y - 20, w, 40, 20); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    if u > 0:
        rounded(ctx, x - w / 2, y - 20, max(40, w * u), 40, 20); ctx.set_source_rgb(*col); ctx.fill()
    rounded(ctx, x - w / 2, y - 20, w, 40, 20); _o(ctx, 4)
    text_center(ctx, label or f"{int(u * 100)} %", x, y, 26, INK, "Inter Display")


def chart(ctx, x, y, u, lt):
    """Gráfica de «productividad» con un gato al final."""
    from .fx import text_center
    ctx.rectangle(x - 300, y - 220, 600, 400); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(x - 260, y + 140); ctx.line_to(x + 270, y + 140); ctx.move_to(x - 260, y + 140)
    ctx.line_to(x - 260, y - 190); _o(ctx, 4)
    pts = [(x - 240 + k * 100, y + 120 - (k ** 2) * 14) for k in range(6)]
    n = 1 + int(u * 5.99)
    ctx.move_to(*pts[0])
    for p in pts[1:n]:
        ctx.line_to(*p)
    ctx.set_source_rgb(0.86, 0.16, 0.18); ctx.set_line_width(9); ctx.stroke()
    text_center(ctx, "PRODUCTIVIDAD", x, y - 190, 36, INK, "Inter Display")
    if u > 0.95:
        cx, cy = pts[-1]
        for ex in (-14, 14):
            ctx.arc(cx + ex, cy - 20, 9, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.15); ctx.fill()
        for d in (-1, 1):
            ctx.move_to(cx + d * 10, cy - 50); ctx.line_to(cx + d * 30, cy - 80); ctx.line_to(cx + d * 34, cy - 40)
            ctx.close_path(); ctx.set_source_rgb(0.05, 0.04, 0.08); ctx.fill()


def cauldron(ctx, x, ground, lt, s=1.0):
    from .fx import glow
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    fire(ctx, 0, 0, 260, 120, lt, 1.0, 11)
    ctx.save(); ctx.translate(0, -170); ctx.scale(190, 140); ctx.arc(0, 0, 1, 0, math.pi * 1.05); ctx.restore()
    ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill_preserve(); _o(ctx, 5)
    ctx.save(); ctx.translate(0, -250); ctx.scale(190, 34); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.35, 0.75, 0.3); ctx.fill_preserve(); _o(ctx, 5)
    glow(ctx, 0, -260, 200, (0.4, 1, 0.4), 0.3)
    for k in range(6):                                         # burbujas
        u = (lt * 0.9 + k / 6) % 1
        bx = -140 + (k * 61) % 280
        ctx.arc(bx, -260 - u * 140, 12 + 10 * u, 0, 2 * math.pi)
        ctx.set_source_rgba(0.5, 1, 0.5, 0.8 * (1 - u)); ctx.fill()
    ctx.restore()


def sausages(ctx, pts):
    for k, (sx, sy) in enumerate(pts):
        ctx.save(); ctx.translate(sx, sy); ctx.scale(28, 15)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.72, 0.30, 0.22); ctx.fill_preserve(); _o(ctx, 3)
        if k:
            ctx.move_to(*pts[k - 1]); ctx.line_to(sx, sy); _o(ctx, 3)


def spoon(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(70, 0)
    ctx.set_source_rgb(0.75, 0.75, 0.8); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(90, 0); ctx.scale(24, 16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.8, 0.8, 0.85); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def door(ctx, x, ground, open_u=0.0):
    ctx.rectangle(x - 110, ground - 420, 220, 420)
    ctx.set_source_rgb(0.15, 0.12, 0.12); ctx.fill()
    w = 220 * (1 - 0.7 * open_u)
    ctx.rectangle(x - 110, ground - 420, w, 420)
    ctx.set_source_rgb(0.55, 0.32, 0.16); ctx.fill_preserve(); _o(ctx, 5)
    ctx.arc(x - 110 + w - 30, ground - 210, 10, 0, 2 * math.pi)
    ctx.set_source_rgb(0.95, 0.8, 0.3); ctx.fill()


def rubber_stamp(ctx, x, y, s=1.0):
    """Sello de goma; (x, y) es la mano."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-14, -10, 28, 50); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-45, 40, 90, 26); ctx.set_source_rgb(0.86, 0.16, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def gauge(ctx, x, y, u, label="TRAUMÓMETRO"):
    from .fx import text_center
    ctx.save(); ctx.translate(x, y)
    for k in range(20):
        a0 = math.pi + k / 20 * math.pi
        ctx.arc(0, 0, 180, a0, a0 + math.pi / 20 + 0.01)
        f = k / 19
        ctx.set_source_rgb(0.3 + 0.6 * f, 0.85 - 0.7 * f, 0.4 - 0.25 * f); ctx.set_line_width(46); ctx.stroke()
    a = math.pi + u * math.pi
    ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 160, math.sin(a) * 160)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.fill()
    text_center(ctx, label, 0, 60, 40, (1, 1, 1), "Inter Display", outline=8)
    ctx.restore()


def horns(ctx, x, y, s=1.0, lt=0.0):
    """Cuernos y ojos rojos de Krampus asomando."""
    from .fx import glow
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.move_to(d * 60, 0); ctx.curve_to(d * 120, -80, d * 200, -120, d * 230, -260)
        ctx.curve_to(d * 160, -150, d * 110, -100, d * 30, -30); ctx.close_path()
        ctx.set_source_rgb(0.08, 0.05, 0.06); ctx.fill()
    ctx.arc(0, 60, 120, math.pi, 2 * math.pi); ctx.fill()
    for d in (-1, 1):
        glow(ctx, d * 45, 20, 40, (1, 0.1, 0.05), 0.7)
        ctx.arc(d * 45, 20, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.2, 0.1); ctx.fill()
    ctx.restore()


def chains(ctx, x0, y0, x1, y1, lt, n=10):
    for k in range(n):
        u = k / (n - 1)
        cx = x0 + (x1 - x0) * u
        cy = y0 + (y1 - y0) * u + math.sin(math.pi * u) * 60 + math.sin(lt * 5 + k) * 5
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(k % 2 * 1.4)
        ctx.scale(16, 10); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.55, 0.55, 0.6); ctx.set_line_width(5); ctx.stroke()


# ----------------------------------------------------------------------------
# Bloque 6
# ----------------------------------------------------------------------------
def crozier(ctx, x, y, s=1.0):
    """Báculo de obispo; (x, y) es la mano."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 150); ctx.line_to(0, -180)
    ctx.arc(30, -180, 30, math.pi, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
    ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def birch(ctx, x, y, ang, s=1.0):
    """Manojo de varas; (x, y) es la mano."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    for k in range(6):
        a = math.radians(-12 + k * 5)
        ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 150, math.sin(a) * 150)
        ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-6, -10, 30, 20); ctx.set_source_rgb(0.75, 0.15, 0.15); ctx.fill()
    ctx.restore()


def cowbell(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(lt * 14) * 0.4); ctx.scale(s, s)
    ctx.move_to(-20, 0); ctx.line_to(20, 0); ctx.line_to(28, 45); ctx.line_to(-28, 45); ctx.close_path()
    ctx.set_source_rgb(0.75, 0.6, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def torch(ctx, x, y, lt, s=1.0, seed=0):
    ctx.move_to(x, y); ctx.line_to(x + 10 * s, y + 120 * s)
    ctx.set_source_rgb(0.40, 0.25, 0.12); ctx.set_line_width(10 * s); ctx.stroke()
    flame(ctx, x, y, 50 * s, lt, seed)


def gift(ctx, x, y, s=1.0, col=(0.2, 0.5, 0.85)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-30, -30, 60, 60); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-6, -30, 12, 60); ctx.set_source_rgb(0.98, 0.82, 0.3); ctx.fill()
    ctx.rectangle(-30, -6, 60, 12); ctx.fill()
    ctx.restore()


def back_sack(ctx, x, y, s=1.0, kids=0, lt=0.0):
    """Saco (o cesta) a la espalda con niños asomando."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 80, 0, 2 * math.pi)
    ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(kids):
        hx = -40 + k * 40
        ctx.arc(hx, -75 + math.sin(lt * 7 + k) * 5, 18, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(hx, -70 + math.sin(lt * 7 + k) * 5, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def castle(ctx, x, ground, s=1.0, crossed=0.0):
    """Castillo de cuento genérico."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for tx, h, w in ((-200, 380, 90), (200, 380, 90), (-90, 480, 80), (90, 480, 80), (0, 560, 110)):
        ctx.rectangle(tx - w / 2, -h, w, h)
        ctx.set_source_rgb(0.88, 0.88, 0.95); ctx.fill_preserve(); _o(ctx, 4)
        ctx.move_to(tx - w / 2 - 10, -h); ctx.line_to(tx, -h - 120); ctx.line_to(tx + w / 2 + 10, -h)
        ctx.close_path(); ctx.set_source_rgb(0.35, 0.45, 0.85); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-240, -260, 480, 260); ctx.set_source_rgb(0.92, 0.92, 0.98); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(0, -90, 60, math.pi, 2 * math.pi); ctx.line_to(60, 0); ctx.line_to(-60, 0); ctx.close_path()
    ctx.set_source_rgb(0.45, 0.30, 0.2); ctx.fill_preserve(); _o(ctx, 4)
    if crossed > 0:
        k1 = min(1.0, crossed * 2)
        ctx.move_to(-300, -650); ctx.line_to(-300 + 600 * k1, -650 + 680 * k1)
        ctx.set_source_rgb(0.86, 0.16, 0.18); ctx.set_line_width(36); ctx.stroke()
        if crossed > 0.5:
            k = (crossed - 0.5) * 2
            ctx.move_to(300, -650); ctx.line_to(300 - 600 * k, -650 + 680 * k)
            ctx.stroke()
    ctx.restore()


def signpost(ctx, x, ground, lt, labels=("?", "¿?", "??")):
    from .fx import text_center
    ctx.rectangle(x - 10, ground - 420, 20, 420); ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.fill()
    for k, lab in enumerate(labels):
        y = ground - 400 + k * 90
        d = 1 if k % 2 == 0 else -1
        wob = math.sin(lt * 3 + k) * 4
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(wob + (k - 1) * 8))
        ctx.move_to(0, -30); ctx.line_to(d * 200, -30); ctx.line_to(d * 240, 0); ctx.line_to(d * 200, 30)
        ctx.line_to(0, 30); ctx.close_path()
        ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve(); _o(ctx, 4)
        text_center(ctx, lab, d * 110, 0, 40, INK, "Inter Display")
        ctx.restore()


def neckerchief(ctx, j):
    """Pañuelo rojo al cuello."""
    nx, ny = j["neck"]
    ctx.move_to(nx - 30, ny + 6); ctx.line_to(nx + 30, ny + 6); ctx.line_to(nx + 4, ny + 60)
    ctx.close_path(); ctx.set_source_rgb(0.86, 0.12, 0.15); ctx.fill_preserve(); _o(ctx, 3)


def flashlight_beam(ctx, x, y, tx, ty, w=160):
    from .fx import spotlight
    spotlight(ctx, x, y, tx, ty, w, 0.35, (1, 1, 0.85))


# ----------------------------------------------------------------------------
# Bloque 5
# ----------------------------------------------------------------------------
def gold_bag(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-10, -28); ctx.curve_to(-40, -10, -40, 30, 0, 32); ctx.curve_to(40, 30, 40, -10, 10, -28)
    ctx.close_path(); ctx.set_source_rgb(0.62, 0.45, 0.25); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-12, -26); ctx.line_to(12, -26); ctx.set_source_rgb(0.95, 0.75, 0.2); ctx.set_line_width(6); ctx.stroke()
    from .fx import text_center
    text_center(ctx, "$", 0, 6, 26, (0.95, 0.78, 0.25), "Inter Display")
    ctx.restore()


def stocking(ctx, x, y, s=1.0, col=(0.86, 0.16, 0.18), sway=0.0):
    """Media colgada (cuelga desde x, y)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(sway)); ctx.scale(s, s)
    ctx.move_to(-22, 0); ctx.line_to(22, 0); ctx.line_to(22, 80); ctx.curve_to(22, 110, 60, 100, 60, 125)
    ctx.curve_to(60, 145, 20, 145, -5, 135); ctx.curve_to(-22, 125, -22, 110, -22, 80); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-26, -6, 52, 22); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def fireplace(ctx, x, ground, lt, w=520):
    ctx.rectangle(x - w / 2, ground - 420, w, 420)
    ctx.set_source_rgb(0.62, 0.35, 0.25); ctx.fill_preserve(); _o(ctx, 5)
    for k in range(7):
        for j in range(4):
            ctx.rectangle(x - w / 2 + 6 + j * (w / 4) + (k % 2) * 30, ground - 410 + k * 56, w / 4 - 12, 48)
            ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
    ctx.rectangle(x - w / 2 - 30, ground - 440, w + 60, 36)
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(x - 150, ground - 260, 300, 260); ctx.set_source_rgb(0.12, 0.08, 0.06); ctx.fill()
    fire(ctx, x, ground - 20, 240, 150, lt, 1.0, 7)


def window(ctx, x, y, w=300, h=300, night=True):
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    ctx.set_source_rgb(*((0.08, 0.10, 0.25) if night else (0.7, 0.85, 1))); ctx.fill_preserve(); _o(ctx, 8)
    ctx.move_to(x, y - h / 2); ctx.line_to(x, y + h / 2); ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y)
    _o(ctx, 8)


def barrel(ctx, x, ground, s=1.0, lid=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.curve_to(-120, -110, -120, -170, -90, -260); ctx.line_to(90, -260)
    ctx.curve_to(120, -170, 120, -110, 90, 0); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.35, 0.18); ctx.fill_preserve(); _o(ctx, 4)
    for yy in (-40, -220):
        ctx.move_to(-100, yy); ctx.line_to(100, yy)
        ctx.set_source_rgb(0.35, 0.35, 0.38); ctx.set_line_width(12); ctx.stroke()
    from .fx import text_center
    text_center(ctx, "SAL", 0, -130, 40, (0.95, 0.92, 0.85), "Inter Display")
    ctx.save(); ctx.translate(lid * 120, -260 - lid * 80); ctx.rotate(lid * 0.8)
    ctx.save(); ctx.scale(95, 18); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    ctx.restore()


def halo(ctx, x, y, r, lt, alpha=1.0):
    from .fx import glow
    glow(ctx, x, y, r * 1.8, (1, 0.95, 0.6), 0.35 * alpha)
    ctx.save(); ctx.translate(x, y); ctx.scale(r, r * 0.3)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 0.85, 0.3, alpha); ctx.set_line_width(8); ctx.stroke()


def cv(ctx, x, y, u, lines):
    """Currículum que se despliega."""
    if u <= 0:
        return
    from .fx import back, text_center
    k = back(min(1, u / 0.5))
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(4)); ctx.scale(k, k)
    ctx.rectangle(-210, -260, 420, 520); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, "CURRÍCULUM", 0, -210, 40, INK, "Inter Display")
    ctx.arc(-130, -120, 46, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.9, 0.92); ctx.fill_preserve(); _o(ctx, 3)
    santa_icon(ctx, -130, -115, 0.55, "rojo")
    for i, (s, col) in enumerate(lines):
        if u > 0.3 + i * 0.12:
            ctx.move_to(-180, -20 + i * 62); ctx.set_source_rgb(*col)
            text_center(ctx, s, 0, -20 + i * 62, 28, col, "Inter Display")
    ctx.restore()


def chimney_top(ctx, x, y, w=220):
    ctx.rectangle(x - w / 2, y, w, 400)
    ctx.set_source_rgb(0.62, 0.30, 0.22); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(x - w / 2 - 20, y - 30, w + 40, 40)
    ctx.set_source_rgb(0.5, 0.25, 0.18); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(x - w / 2 - 20, y - 30); ctx.line_to(x + w / 2 + 20, y - 30)
    ctx.set_source_rgb(0.97, 0.98, 1); ctx.set_line_width(14); ctx.stroke()


def vial(ctx, x, y, s=1.0, fill=1.0, lt=0.0):
    from .fx import glow, text_center
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-30, -90, 60, 140)
    ctx.set_source_rgba(0.85, 0.92, 1, 0.5); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(-26, 46 - 130 * fill, 52, 130 * fill)
    ctx.set_source_rgba(0.5, 0.85, 1, 0.85); ctx.fill()
    glow(ctx, 0, -10, 90, (0.6, 0.9, 1), 0.3)
    ctx.rectangle(-20, -112, 40, 24); ctx.set_source_rgb(0.5, 0.32, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-26, -30, 52, 34); ctx.set_source_rgb(1, 1, 0.95); ctx.fill()
    text_center(ctx, "MANÁ", 0, -13, 18, INK, "Inter Display")
    ctx.restore()


# ----------------------------------------------------------------------------
# Bloque 4
# ----------------------------------------------------------------------------
def dice(ctx, x, y, s=1.0, ang=0.0, n=5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-24, -24, 48, 48); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    pts = {1: [(0, 0)], 3: [(-12, -12), (0, 0), (12, 12)], 5: [(-12, -12), (12, -12), (0, 0), (-12, 12), (12, 12)],
           6: [(-12, -12), (12, -12), (-12, 0), (12, 0), (-12, 12), (12, 12)]}[n]
    for px, py in pts:
        ctx.arc(px, py, 4.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def goblet(ctx, x, y, s=1.0, ang=0.0, wine=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(-28, -60); ctx.line_to(28, -60); ctx.curve_to(28, -20, 10, -10, 6, 0); ctx.line_to(6, 30)
    ctx.line_to(22, 38); ctx.line_to(-22, 38); ctx.line_to(-6, 30); ctx.line_to(-6, 0)
    ctx.curve_to(-10, -10, -28, -20, -28, -60); ctx.close_path()
    ctx.set_source_rgb(0.90, 0.75, 0.30); ctx.fill_preserve(); _o(ctx, 3)
    if wine:
        ctx.save(); ctx.translate(0, -56); ctx.scale(26, 6); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.55, 0.05, 0.15); ctx.fill()
    ctx.restore()


def laurel(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        for k in range(5):
            a = math.radians(200 + d * 0 + k * 18) if d < 0 else math.radians(-20 - k * 18)
            lx, ly = math.cos(a) * 42 * (d * -1 if d < 0 else 1), math.sin(a) * 30
            lx = d * abs(math.cos(math.radians(k * 22))) * 44
            ly = -math.sin(math.radians(k * 22)) * 30 - 5
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(d * (0.6 + k * 0.3))
            ctx.scale(14, 7); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.30, 0.60, 0.25); ctx.fill()
    ctx.restore()


def tray(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(90, 16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.80, 0.80, 0.84); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(0, -10, 40, math.pi, 2 * math.pi); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.85, 0.90); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def column_classic(ctx, x, top, bottom, w=90):
    ctx.rectangle(x - w / 2, top, w, bottom - top)
    ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(4):
        xx = x - w / 2 + 14 + k * (w - 28) / 3
        ctx.move_to(xx, top + 30); ctx.line_to(xx, bottom - 30)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(4); ctx.stroke()
    for yy, hh in ((top - 20, 30), (bottom - 10, 30)):
        ctx.rectangle(x - w / 2 - 16, yy, w + 32, hh)
        ctx.set_source_rgb(0.92, 0.90, 0.84); ctx.fill_preserve(); _o(ctx, 4)


def jester_hat(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (dx, col) in enumerate(((-1, (0.86, 0.15, 0.18)), (0, (0.98, 0.80, 0.25)), (1, (0.2, 0.5, 0.85)))):
        tip = (dx * 70 + math.sin(lt * 4 + k) * 8, -70 - (20 if dx == 0 else 0))
        ctx.move_to(-40, 0); ctx.curve_to(dx * 20, -40, tip[0], tip[1] + 20, tip[0], tip[1])
        ctx.curve_to(tip[0] - 10, tip[1] + 30, dx * 20 + 10, -10, 40, 0); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(tip[0], tip[1], 10, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.85, 0.3); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def poem_book(ctx, x, y, u, title, year, col=(0.25, 0.45, 0.30)):
    if u <= 0:
        return
    from .fx import back, text_center
    k = back(min(1, u / 0.5))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-150, -200, 300, 400); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 5)
    ctx.rectangle(-130, -180, 260, 360); _o(ctx, 3)
    lines = title.split("\\n")
    for i, s in enumerate(lines):
        text_center(ctx, s, 0, -100 + i * 44, 34, (0.98, 0.9, 0.7), "Inter Display")
    text_center(ctx, year, 0, 140, 36, (0.98, 0.85, 0.4), "Inter Display")
    ctx.restore()


# ----------------------------------------------------------------------------
# Bloques 3, 2, 1 y cierre
# ----------------------------------------------------------------------------
def gavel(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(70, 0)
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.set_line_width(9); ctx.stroke()
    ctx.rectangle(60, -24, 44, 48); ctx.set_source_rgb(0.40, 0.24, 0.12); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def holly(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.rotate(d * 0.5); ctx.scale(36, 16); ctx.arc(d * 0.9, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.15, 0.50, 0.25); ctx.fill_preserve(); _o(ctx, 2)
    for k in range(3):
        ctx.arc(-8 + k * 8, -6 + (k % 2) * 6, 8, 0, 2 * math.pi)
        ctx.set_source_rgb(0.86, 0.12, 0.15); ctx.fill_preserve(); _o(ctx, 2)
    ctx.restore()


def ship_big(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y + math.sin(lt * 2) * 6); ctx.scale(s, s)
    ctx.move_to(-200, 0); ctx.line_to(200, 0); ctx.line_to(150, 80); ctx.line_to(-160, 80); ctx.close_path()
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _o(ctx, 4)
    for mx, h in ((-60, 260), (70, 300)):
        ctx.move_to(mx, 0); ctx.line_to(mx, -h); _o(ctx, 6)
        ctx.move_to(mx + 5, -h + 20); ctx.curve_to(mx + 110, -h + 70, mx + 110, -60, mx + 5, -30); ctx.close_path()
        ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()


def helmet(ctx, x, y, s=1.0, kind="brit"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if kind == "brit":                       # plato
        ctx.save(); ctx.scale(70, 14); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.42, 0.45, 0.30); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(0, 0, 38, math.pi, 2 * math.pi); ctx.fill_preserve(); _o(ctx, 3)
    else:                                    # gorra de visera
        ctx.arc(0, 0, 40, math.pi, 2 * math.pi); ctx.set_source_rgb(0.40, 0.42, 0.45); ctx.fill_preserve(); _o(ctx, 3)
        ctx.rectangle(-44, -4, 88, 10); ctx.set_source_rgb(0.75, 0.15, 0.15); ctx.fill()
    ctx.restore()


def football(ctx, x, y, s=1.0, spin=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(spin); ctx.scale(s, s)
    ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.88, 0.78); ctx.fill_preserve(); _o(ctx, 3)
    ctx.move_to(-22, 0); ctx.line_to(22, 0); ctx.move_to(0, -22); ctx.line_to(0, 22); _o(ctx, 2)
    ctx.restore()


def small_tree(ctx, x, ground, lt, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-8, -30, 16, 30); ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.fill()
    ctx.move_to(-60, -30); ctx.line_to(0, -170); ctx.line_to(60, -30); ctx.close_path()
    ctx.set_source_rgb(0.15, 0.42, 0.22); ctx.fill_preserve(); _o(ctx, 3)
    for cx, cy in ((-30, -50), (30, -55), (0, -110)):
        flame(ctx, cx, cy, 14, lt, cx)
    ctx.restore()


def bible(ctx, x, y, s=1.0, open_u=1.0, lt=0.0):
    from .fx import text_center
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 200 * open_u
    ctx.rectangle(-w - 10, -140, w * 2 + 20, 280); ctx.set_source_rgb(0.25, 0.12, 0.08); ctx.fill_preserve(); _o(ctx, 5)
    for sx in (-w, 0):
        ctx.rectangle(sx, -130, w, 260); ctx.set_source_rgb(0.98, 0.95, 0.86); ctx.fill_preserve(); _o(ctx, 3)
    if open_u > 0.6:
        for k in range(7):
            for sx in (-w + 20, 20):
                ctx.move_to(sx, -100 + k * 30); ctx.line_to(sx + w - 40, -100 + k * 30)
                ctx.set_source_rgba(0.3, 0.2, 0.1, 0.45); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def magnifier(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(60, -60)
    ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(95, -95, 50, 0, 2 * math.pi)
    ctx.set_source_rgba(0.75, 0.9, 1, 0.35); ctx.fill_preserve(); _o(ctx, 8)
    ctx.restore()


def sun(ctx, x, y, r, lt, face=True):
    from .fx import glow
    glow(ctx, x, y, r * 2.2, (1, 0.85, 0.3), 0.5)
    for k in range(12):
        a = lt * 0.5 + k * math.pi / 6
        ctx.move_to(x + math.cos(a) * r * 1.15, y + math.sin(a) * r * 1.15)
        ctx.line_to(x + math.cos(a) * r * 1.55, y + math.sin(a) * r * 1.55)
        ctx.set_source_rgb(1, 0.75, 0.2); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.82, 0.25); ctx.fill_preserve(); _o(ctx, 5)
    if face:
        for ex in (-0.3, 0.3):
            ctx.arc(x + ex * r, y - 0.1 * r, 0.09 * r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(x, y + 0.1 * r, 0.35 * r, 0.2, math.pi - 0.2); _o(ctx, 5)


def birthday_cake(ctx, x, ground, lt, s=1.0, candles=3):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for k, (w, h, col) in enumerate(((240, 90, (0.95, 0.75, 0.80)), (180, 80, (1, 0.95, 0.9)))):
        y = -90 * (k + 1) + (10 if k else 0)
        ctx.rectangle(-w / 2, y, w, h if k == 0 else 80); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(candles):
        cx = -60 + k * 60
        ctx.rectangle(cx - 6, -230, 12, 50); ctx.set_source_rgb(0.4, 0.7, 1); ctx.fill_preserve(); _o(ctx, 2)
        flame(ctx, cx, -230, 20, lt, k)
    ctx.restore()


def caganer(ctx, x, ground, s=1.0, censored=1.0):
    """Muñequito en cuclillas (con bandita de censura)."""
    from .fx import text_center
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.line_to(-10, -40); ctx.line_to(-35, -60)
    ctx.move_to(30, 0); ctx.line_to(10, -40); ctx.line_to(35, -60)
    ctx.move_to(0, -50); ctx.line_to(0, -120); _o(ctx, 8)
    ctx.arc(0, -150, 30, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(-30, -165); ctx.line_to(0, -200); ctx.line_to(30, -165); ctx.close_path()   # barretina
    ctx.set_source_rgb(0.86, 0.15, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    if censored > 0:
        ctx.rectangle(-70, -70, 140, 40); ctx.set_source_rgba(0.1, 0.1, 0.11, censored); ctx.fill()
        text_center(ctx, "CENSURADO", 0, -50, 20, (1, 1, 1), "Inter Display", alpha=censored)
    ctx.restore()


def tio(ctx, x, ground, s=1.0, blanket=1.0, squash=1.0):
    """Tronco con cara, patitas, barretina y manta."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s * squash)
    for lx in (-80, 80):
        ctx.move_to(lx, -60); ctx.line_to(lx, 0); _o(ctx, 12)
    ctx.save(); ctx.translate(0, -110); ctx.scale(170, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.55, 0.36, 0.20); ctx.fill_preserve(); _o(ctx, 5)
    ctx.save(); ctx.translate(170, -110); ctx.scale(30, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.85, 0.70, 0.50); ctx.fill_preserve(); _o(ctx, 4)
    for r in (15, 32, 50):
        ctx.save(); ctx.translate(170, -110); ctx.scale(r * 0.6, r * 1.3 if r < 60 else r)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); _o(ctx, 2)
    for ex in (125, 150):
        ctx.arc(ex, -125, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(140, -95, 14, 0.2, math.pi - 0.2); _o(ctx, 4)
    ctx.move_to(100, -170); ctx.line_to(140, -230); ctx.line_to(175, -165); ctx.close_path()
    ctx.set_source_rgb(0.86, 0.15, 0.18); ctx.fill_preserve(); _o(ctx, 3)
    if blanket > 0:
        ctx.move_to(-150, -150); ctx.curve_to(-60, -200, 60, -200, 110, -150)
        ctx.line_to(120 * blanket, -40); ctx.line_to(-160, -40); ctx.close_path()
        ctx.set_source_rgb(0.85, 0.20, 0.25); ctx.fill_preserve(); _o(ctx, 4)
        for k in range(4):
            ctx.move_to(-140 + k * 60, -170); ctx.line_to(-150 + k * 60, -45)
            ctx.set_source_rgb(0.98, 0.85, 0.35); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def turron(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-45, -18, 90, 36); ctx.set_source_rgb(0.95, 0.90, 0.75); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(5):
        ctx.arc(-30 + k * 15, (k % 2) * 8 - 4, 5, 0, 2 * math.pi)
        ctx.set_source_rgb(0.75, 0.55, 0.30); ctx.fill()
    ctx.restore()


def stick(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(140, 0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.stroke_preserve()
    ctx.set_source_rgb(0.55, 0.38, 0.20); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def like_button(ctx, x, y, u, pressed=0.0):
    from .fx import back, rounded, text_center
    if u <= 0:
        return
    k = back(min(1, u / 0.5)) * (1 - 0.12 * pressed)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -150, -60, 300, 120, 60)
    ctx.set_source_rgb(*((0.86, 0.16, 0.18) if pressed > 0.5 else (0.95, 0.95, 0.96))); ctx.fill_preserve(); _o(ctx, 5)
    col = (1, 1, 1) if pressed > 0.5 else INK
    ctx.move_to(-95, 20); ctx.line_to(-95, -15); ctx.line_to(-75, -15); ctx.line_to(-60, -45); ctx.line_to(-50, -40)
    ctx.line_to(-55, -15); ctx.line_to(-30, -15); ctx.line_to(-35, 20); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill()
    text_center(ctx, "LIKE", 50, 0, 50, col, "Inter Display")
    ctx.restore()


def sub_button(ctx, x, y, u, pressed=0.0):
    from .fx import back, rounded, text_center
    if u <= 0:
        return
    k = back(min(1, u / 0.5)) * (1 - 0.12 * pressed)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -230, -60, 460, 120, 20)
    ctx.set_source_rgb(*((0.55, 0.55, 0.58) if pressed > 0.5 else (0.86, 0.16, 0.18))); ctx.fill_preserve(); _o(ctx, 5)
    text_center(ctx, "SUSCRITO" if pressed > 0.5 else "SUSCRÍBETE", 0, 0, 50, (1, 1, 1), "Inter Display")
    ctx.restore()


def comment_bubble(ctx, x, y, u, txt):
    from .fx import back, rounded, text_center
    if u <= 0:
        return
    k = back(min(1, u / 0.5))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -200, -55, 400, 110, 30); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(-120, 55); ctx.line_to(-150, 95); ctx.line_to(-80, 55); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 4)
    text_center(ctx, txt, 0, 0, 34, INK, "Inter Display")
    ctx.restore()
