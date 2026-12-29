"""Dibujos 2D (todo código, sin imágenes) para los reels T4 en el formato publicado (2D mejorado de la tanda 3).
Mundo 1920×1080, suelo en y=900. Cada animal acepta `sil` (0 = color, 1 = silueta negra): el protagonista sale en
silueta hasta la revelación y entonces se «enciende» (sil 1→0), como en el iceberg de n24."""
import math

from jager.fx import glow, lerp
from jager.fondos import _grad, W, H

INK = (0.06, 0.06, 0.07)
SIL = (0.03, 0.03, 0.05)


def mix(c, sil):
    return tuple(lerp(a, b, sil) for a, b in zip(c, SIL))


def rell(ctx, col, sil=0.0, lw=5):
    ctx.set_source_rgb(*mix(col, sil)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()


def trazo(ctx, col, w, sil=0.0):
    ctx.set_source_rgb(*mix(col, sil)); ctx.set_line_width(w); ctx.stroke()


# ───────────────────────── fondos ─────────────────────────
def outback(ctx, lt, tarde=0.0):
    """Campos de trigo de Australia (1932), cielo de atardecer, colinas rojas, valla. tarde 0..1 = más rojo."""
    _grad(ctx, lerp_c((0.45, 0.70, 0.95), (0.35, 0.30, 0.60), tarde), lerp_c((1.0, 0.82, 0.55), (1.0, 0.55, 0.35), tarde), 0, 720)
    glow(ctx, 1450, 560, 260, (1.0, 0.85, 0.5), 0.55)
    ctx.arc(1450, 560, 95, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.9, 0.6); ctx.fill()
    for k in range(5):                                            # nubes alargadas
        x = (k * 430 + lt * 12) % 2300 - 200; y = 140 + (k * 97) % 260
        ctx.save(); ctx.translate(x, y); ctx.scale(170, 26); ctx.arc(0, 0, 1, 0, 7); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    _colinas(ctx, 720, [(0, 640), (350, 600), (700, 650), (1100, 590), (1500, 640), (1920, 600)], (0.72, 0.38, 0.25))
    _colinas(ctx, 740, [(0, 700), (500, 670), (900, 700), (1400, 665), (1920, 690)], (0.62, 0.42, 0.22))
    ctx.rectangle(0, 720, W, H - 720)
    g = _lin(0, 720, 0, H, (0.93, 0.72, 0.30), (0.78, 0.52, 0.18)); ctx.set_source(g); ctx.fill()
    for fila in range(9):                                         # espigas en filas (perspectiva)
        y = 735 + fila * fila * 5.5; s = 0.35 + fila * 0.16
        for i in range(int(70 - fila * 5)):
            x = (i * (1960 / (70 - fila * 5)) + fila * 37) % 1960 - 20
            esp(ctx, x, y, s, lt, i + fila * 11)
    for i in range(7):                                            # valla
        x = 120 + i * 300
        ctx.rectangle(x, 760, 14, 70); ctx.set_source_rgb(0.42, 0.28, 0.16); ctx.fill()
    ctx.move_to(0, 780); ctx.line_to(W, 780); ctx.move_to(0, 805); ctx.line_to(W, 805)
    ctx.set_source_rgba(0.25, 0.2, 0.15, 0.7); ctx.set_line_width(2.5); ctx.stroke()


def esp(ctx, x, y, s, lt, semilla):
    bal = math.sin(lt * 1.6 + semilla * 0.7) * 6 * s
    ctx.move_to(x, y); ctx.curve_to(x + bal * 0.3, y - 40 * s, x + bal * 0.7, y - 80 * s, x + bal, y - 110 * s)
    ctx.set_source_rgb(0.80, 0.58, 0.22); ctx.set_line_width(3 * s + 1); ctx.stroke()
    ctx.save(); ctx.translate(x + bal, y - 125 * s); ctx.rotate(bal * 0.01); ctx.scale(7 * s + 1, 22 * s + 2)
    ctx.arc(0, 0, 1, 0, 7); ctx.restore(); ctx.set_source_rgb(0.95, 0.75, 0.32); ctx.fill()


def trigo_cerca(ctx, lt):
    """Capa cercana (parallax 1.5): espigas grandes y algo transparentes en primer plano."""
    for i in range(9):
        x = i * 260 + 40; esp_g = 3.2 + (i % 3) * 0.6
        ctx.save(); ctx.push_group(); esp(ctx, x, 1180, esp_g, lt, i * 5); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.85); ctx.restore()


def _colinas(ctx, base, pts, col):
    ctx.move_to(0, H); ctx.line_to(0, base)
    for i, (x, y) in enumerate(pts):
        if i == 0:
            ctx.line_to(x, y)
        else:
            px, py = pts[i - 1]; ctx.curve_to((px + x) / 2, py, (px + x) / 2, y, x, y)
    ctx.line_to(W, base); ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()


def _lin(x0, y0, x1, y1, a, b):
    import cairo
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); return g


def lerp_c(a, b, t):
    return tuple(lerp(x, y, t) for x, y in zip(a, b))


def polvo(ctx, x, y, lt, n=6, s=1.0):
    for k in range(n):
        f = (lt * 1.5 + k / n) % 1
        ctx.arc(x - f * 160 * s, y - f * 50 * s, (20 + 50 * f) * s, 0, 7); ctx.set_source_rgba(0.85, 0.7, 0.5, 0.5 * (1 - f)); ctx.fill()


# ───────────────────────── emú ─────────────────────────
def emu(ctx, x, ground, s=1.0, lt=0.0, facing=1, corre=0.0, sil=0.0, picotea=0.0, mira=0.0):
    """Emú cartoon: cuerpo de plumas desgreñadas, cuello azulado, patas largas. corre 0..1 = zancada animada."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    ph = lt * 14 * corre
    bob = -abs(math.sin(ph)) * 18 * corre
    # patas (rodilla hacia atrás)
    for k, d in ((0, 0), (1, math.pi)):
        a = math.sin(ph + d) * 0.7 * corre
        hx, hy = 10 + k * 14, -200 + bob
        kx, ky = hx - 30 + math.sin(a) * 60, -105 + bob * 0.5
        fx, fy = hx + math.sin(a) * 110, -max(0, math.cos(ph + d)) * 30 * corre
        ctx.move_to(hx, hy); ctx.line_to(kx, ky); ctx.line_to(fx, fy); trazo(ctx, (0.30, 0.26, 0.22), 13, sil)
        for dd in (-0.5, 0, 0.5):
            ctx.move_to(fx, fy); ctx.line_to(fx + 26 * math.cos(dd), fy + 4 * math.sin(dd)); trazo(ctx, (0.30, 0.26, 0.22), 7, sil)
    ctx.translate(0, bob)
    # cuello y cabeza (detrás del cuerpo arranca, se dibuja primero)
    pk = picotea
    hx, hy = lerp(120, 190, pk), lerp(-455, -250, pk)
    ctx.move_to(70, -280); ctx.curve_to(115, -320, lerp(95, 175, pk), lerp(-390, -300, pk), hx, hy)
    trazo(ctx, (0.40, 0.50, 0.58), 30, sil)
    ctx.move_to(70, -280); ctx.curve_to(115, -320, lerp(95, 175, pk), lerp(-390, -300, pk), hx, hy)
    trazo(ctx, (0.52, 0.62, 0.70), 18, sil)
    # cuerpo desgreñado
    ctx.save(); ctx.translate(0, -255); ctx.rotate(-0.12)
    ctx.save(); ctx.scale(135, 92); ctx.arc(0, 0, 1, 0, 7); ctx.restore()
    rell(ctx, (0.38, 0.31, 0.25), sil, 6)
    for i in range(22):                                          # flecos de plumas colgando
        a = math.pi * (0.05 + 0.9 * i / 21); bx, by = 135 * math.cos(a), 92 * math.sin(a)
        sw = math.sin(lt * 3 + i) * 6
        ctx.move_to(bx * 0.9, by * 0.9); ctx.curve_to(bx, by + 25, bx + sw, by + 45, bx + sw * 1.5, by + 62)
        trazo(ctx, (0.30, 0.24, 0.19), 9, sil)
    if sil < 0.9:
        for i in range(14):                                      # textura
            px = -100 + (i * 37) % 200; py = -55 + (i * 23) % 100
            ctx.move_to(px, py); ctx.curve_to(px + 10, py + 12, px + 6, py + 24, px + 14, py + 34)
            ctx.set_source_rgba(0.2, 0.15, 0.12, 0.5 * (1 - sil)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # cabeza
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(lerp(0, 0.9, pk) + mira * 0.2)
    ctx.save(); ctx.scale(34, 27); ctx.arc(0, 0, 1, 0, 7); ctx.restore(); rell(ctx, (0.45, 0.55, 0.62), sil, 4)
    ctx.move_to(24, -6); ctx.curve_to(58, -4, 66, 4, 62, 8); ctx.curve_to(48, 12, 30, 10, 24, 8); ctx.close_path(); rell(ctx, (0.25, 0.22, 0.2), sil, 3)
    if sil > 0.5:                                                # silueta: solo un ojo brillante
        ctx.arc(8, -6, 7, 0, 7); ctx.set_source_rgba(1, 0.85, 0.2, sil); ctx.fill()
    else:
        ctx.arc(8, -6, 9, 0, 7); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(11, -6, 4.5, 0, 7); ctx.set_source_rgb(0.45, 0.12, 0.05); ctx.fill()
        for k in range(4):                                       # plumitas de la coronilla
            ctx.move_to(-10 + k * 7, -24); ctx.line_to(-14 + k * 7, -38); trazo(ctx, (0.25, 0.22, 0.2), 4)
    ctx.restore()
    ctx.restore()


# ───────────────────────── objetos ─────────────────────────
def ametralladora(ctx, x, y, s=1.0, rot=0.0, fuego=0.0, lt=0.0):
    """Ametralladora Lewis sobre trípode; fuego 0..1 = fogonazos."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for a in (-0.5, 0.0, 0.5):
        ctx.move_to(0, 0); ctx.line_to(math.sin(a) * 110, 120); trazo(ctx, (0.2, 0.2, 0.22), 10)
    ctx.rotate(rot)
    ctx.rectangle(-120, -22, 240, 44); rell(ctx, (0.22, 0.24, 0.22))
    ctx.rectangle(120, -8, 120, 16); rell(ctx, (0.15, 0.15, 0.16), 0, 4)
    ctx.arc(-20, -40, 40, 0, 7); rell(ctx, (0.3, 0.3, 0.28))                 # cargador de plato
    ctx.move_to(-120, -10); ctx.line_to(-200, 10); ctx.line_to(-200, 40); ctx.line_to(-120, 22); ctx.close_path(); rell(ctx, (0.45, 0.3, 0.16))
    if fuego > 0 and math.sin(lt * 60) > 0:
        ctx.save(); ctx.translate(250, 0)
        for i in range(8):
            a = i * math.pi / 4; r = 55 if i % 2 else 25
            (ctx.move_to if i == 0 else ctx.line_to)(r * math.cos(a) * 1.4, r * math.sin(a))
        ctx.close_path(); ctx.set_source_rgba(1, 0.85, 0.2, fuego); ctx.fill(); ctx.restore()
    ctx.restore()


def camion(ctx, x, ground, s=1.0, lt=0.0, facing=1, bote=1.0):
    """Camión de 1932 con plataforma (lleva la ametralladora). bote = traqueteo."""
    by = -abs(math.sin(lt * 18)) * 8 * bote
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    for wx in (-170, 170):                                       # ruedas
        ctx.arc(wx, -48, 48, 0, 7); rell(ctx, (0.12, 0.12, 0.13), 0, 5)
        ctx.arc(wx, -48, 20, 0, 7); rell(ctx, (0.6, 0.58, 0.55), 0, 3)
        a = lt * 12; ctx.move_to(wx + 20 * math.cos(a), -48 + 20 * math.sin(a)); ctx.line_to(wx - 20 * math.cos(a), -48 - 20 * math.sin(a)); trazo(ctx, INK, 4)
    ctx.translate(0, by)
    ctx.rectangle(-260, -120, 330, 30); rell(ctx, (0.35, 0.28, 0.18))                 # plataforma
    for i in range(4):
        ctx.rectangle(-255 + i * 80, -170, 12, 50); rell(ctx, (0.35, 0.28, 0.18), 0, 3)
    ctx.move_to(80, -95); ctx.line_to(80, -240); ctx.line_to(200, -240); ctx.line_to(235, -170); ctx.line_to(290, -160); ctx.line_to(290, -95); ctx.close_path()
    rell(ctx, (0.30, 0.38, 0.26))                                                      # cabina verde militar
    ctx.rectangle(105, -225, 80, 55); rell(ctx, (0.7, 0.82, 0.9), 0, 4)
    ctx.arc(282, -135, 12, 0, 7); ctx.set_source_rgb(1, 0.95, 0.7); ctx.fill()
    ctx.restore()


def bandera_blanca(ctx, x, y, s, lt, k=1.0):
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.rectangle(-4, -220, 8, 230); rell(ctx, (0.55, 0.38, 0.2), 0, 3)
    ctx.move_to(4, -218)
    for i in range(6):
        ctx.line_to(4 + i * 24, -218 + 8 * math.sin(lt * 8 + i))
    for i in range(5, -1, -1):
        ctx.line_to(4 + i * 24, -138 + 8 * math.sin(lt * 8 + i + 1))
    ctx.close_path(); rell(ctx, (1, 1, 1), 0, 4)
    ctx.restore()


def casco(ctx, x, y, s, k=1.0, rot=-0.2):
    """Casco de soldado australiano (sombrero de ala) que cae (k 0→1 con rebote)."""
    ctx.save(); ctx.translate(x, y - 300 * s * (1 - k)); ctx.scale(s, s); ctx.rotate(rot)
    ctx.move_to(-80, 0); ctx.curve_to(-40, -14, 40, -14, 80, 0); ctx.curve_to(40, 8, -40, 8, -80, 0); ctx.close_path(); rell(ctx, (0.45, 0.38, 0.22), 0, 4)
    ctx.move_to(-40, -6); ctx.curve_to(-38, -60, 38, -60, 40, -6); ctx.close_path(); rell(ctx, (0.55, 0.47, 0.28), 0, 4)
    ctx.rectangle(-40, -20, 80, 10); ctx.set_source_rgb(0.3, 0.22, 0.12); ctx.fill()
    ctx.restore()


def bala_trazadora(ctx, lt, y, n=6, desvio=1.0):
    for k in range(n):
        f = (lt * 2.2 + k / n) % 1
        x = lerp(500, 1900, f); yy = y + math.sin(k * 3.1) * 120 * desvio * f
        ctx.move_to(x, yy); ctx.line_to(x - 60, yy); ctx.set_source_rgba(1, 0.9, 0.4, 0.9); ctx.set_line_width(5); ctx.stroke()
