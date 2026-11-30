"""Fondos animados dibujados por código, en el mismo estilo plano que Jager.
Cada función pinta un decorado de 1920x1080 para el instante local lt
(segundos desde que empieza la escena)."""
from __future__ import annotations

import math
import random

import cairo

from .fx import (GOLD, INK, RED, Dust, Snow, Stars, back, ease, ease_out, glow, heart, lerp,
                 rounded, spotlight, text_center, win)

W, H = 1920, 1080


def _grad(ctx, top, bottom, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(1, *bottom)
    ctx.set_source(g)
    ctx.rectangle(0, y0, W, y1 - y0)
    ctx.fill()


def _outline(ctx, w=4, color=INK):
    ctx.set_source_rgb(*color)
    ctx.set_line_width(w)
    ctx.stroke()


# ----------------------------------------------------------------------------
# Boston, 1659 — calle colonial nevada
# ----------------------------------------------------------------------------
_SNOW_B = Snow(160, seed=11, speed=(40, 100), size=(2, 5), wind=15)


def _house(ctx, x, w, h, ground, color, roof, t, seed):
    r = random.Random(seed)
    ctx.rectangle(x, ground - h, w, h)
    ctx.set_source_rgb(*color); ctx.fill_preserve(); _outline(ctx)
    ctx.move_to(x - 18, ground - h); ctx.line_to(x + w / 2, ground - h - w * 0.45)
    ctx.line_to(x + w + 18, ground - h); ctx.close_path()
    ctx.set_source_rgb(*roof); ctx.fill_preserve(); _outline(ctx)
    # nieve en el tejado
    ctx.move_to(x - 18, ground - h); ctx.line_to(x + w / 2, ground - h - w * 0.45)
    ctx.line_to(x + w + 18, ground - h)
    ctx.set_source_rgb(0.97, 0.98, 1); ctx.set_line_width(9); ctx.stroke()
    # chimenea con humo
    cx = x + w * 0.72
    ctx.rectangle(cx, ground - h - w * 0.42, 24, w * 0.25)
    ctx.set_source_rgb(0.45, 0.25, 0.2); ctx.fill_preserve(); _outline(ctx, 3)
    for k in range(4):
        u = ((t * 0.35 + k * 0.25 + seed * 0.1) % 1.0)
        sx = cx + 12 + math.sin(u * 6 + k) * 14 + u * 40
        sy = ground - h - w * 0.42 - u * 160
        glow(ctx, sx, sy, 16 + u * 22, (0.85, 0.85, 0.88), 0.55 * (1 - u))
    # ventanas con luz cálida
    for wx in (x + w * 0.2, x + w * 0.6):
        for wy in (ground - h * 0.8, ground - h * 0.42):
            flick = 0.85 + 0.15 * math.sin(t * 3 + wx * 0.01 + r.random())
            ctx.rectangle(wx, wy, w * 0.2, h * 0.2)
            ctx.set_source_rgb(1.0 * flick, 0.80 * flick, 0.42 * flick); ctx.fill_preserve()
            _outline(ctx, 3)
            ctx.move_to(wx + w * 0.1, wy); ctx.line_to(wx + w * 0.1, wy + h * 0.2)
            _outline(ctx, 2)
    # puerta
    ctx.rectangle(x + w * 0.42, ground - h * 0.32, w * 0.16, h * 0.32)
    ctx.set_source_rgb(0.30, 0.18, 0.10); ctx.fill_preserve(); _outline(ctx, 3)


def boston(ctx, lt):
    _grad(ctx, (0.70, 0.76, 0.84), (0.90, 0.91, 0.93))
    # campanario lejano
    ctx.move_to(1500, 560); ctx.line_to(1500, 300); ctx.line_to(1530, 220); ctx.line_to(1560, 300)
    ctx.line_to(1560, 560); ctx.close_path()
    ctx.set_source_rgba(0.55, 0.60, 0.68, 0.8); ctx.fill()
    ctx.rectangle(0, 520, W, 60)
    ctx.set_source_rgba(0.62, 0.66, 0.74, 0.7); ctx.fill()
    ground = 860
    houses = [(-40, 300, 330, (0.62, 0.32, 0.25)), (330, 260, 280, (0.50, 0.45, 0.36)),
              (1240, 280, 310, (0.40, 0.42, 0.50)), (1590, 340, 350, (0.58, 0.30, 0.24))]
    for i, (x, w, h, c) in enumerate(houses):
        _house(ctx, x, w, h, ground, c, (0.25, 0.20, 0.20), lt, i)
    # suelo nevado con adoquines
    ctx.rectangle(0, ground, W, H - ground)
    ctx.set_source_rgb(0.94, 0.95, 0.97); ctx.fill()
    for k in range(26):
        x = k * 80 + (k % 2) * 40
        ctx.move_to(x, ground + 60); ctx.line_to(x + 50, ground + 60)
        ctx.set_source_rgba(0.75, 0.78, 0.82, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(0, ground); ctx.line_to(W, ground)
    _outline(ctx, 5, (0.70, 0.73, 0.78))
    # farol
    ctx.move_to(1120, ground); ctx.line_to(1120, ground - 330); _outline(ctx, 10, INK)
    ctx.rectangle(1095, ground - 390, 50, 62); ctx.set_source_rgb(0.15, 0.15, 0.16); ctx.fill()
    glow(ctx, 1120, ground - 358, 120, (1, 0.85, 0.45), 0.5 + 0.08 * math.sin(lt * 9))
    ctx.rectangle(1102, ground - 382, 36, 46); ctx.set_source_rgb(1, 0.88, 0.5); ctx.fill()


def boston_fg(ctx, lt):
    _SNOW_B.draw(ctx, lt)


def edict(ctx, x, y, u, lt):
    """Pergamino del edicto que se desenrolla."""
    if u <= 0:
        return
    k = ease_out(u)
    w, hmax = 470, 330
    h = hmax * k
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(3 * math.sin(lt * 1.3)))
    ctx.rectangle(-w / 2, 0, w, h)
    ctx.set_source_rgb(0.95, 0.89, 0.72); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.save()
    ctx.rectangle(-w / 2, 0, w, h); ctx.clip()
    text_center(ctx, "EDICTO", 0, 55, 46, (0.35, 0.12, 0.08), "Inter Display")
    text_center(ctx, "Queda prohibido", 0, 120, 34, INK)
    text_center(ctx, "celebrar la Navidad", 0, 162, 34, INK)
    text_center(ctx, "Multa: 5 chelines", 0, 225, 38, RED)
    text_center(ctx, "Massachusetts, 1659", 0, 285, 26, (0.35, 0.3, 0.25), bold=False)
    ctx.restore()
    for yy in (0, h):
        ctx.save(); ctx.translate(0, yy); ctx.scale(1, 0.32)
        ctx.arc(-w / 2, 0, 26, 0, 2 * math.pi); ctx.arc(w / 2, 0, 26, 0, 2 * math.pi)
        ctx.restore()
        ctx.rectangle(-w / 2 - 6, yy - 9, w + 12, 18)
        ctx.set_source_rgb(0.80, 0.68, 0.45); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.restore()


# ----------------------------------------------------------------------------
# Islandia — noche, aurora boreal, montañas y el Gato de Navidad
# ----------------------------------------------------------------------------
_STARS_I = Stars(140, seed=21)
_SNOW_I = Snow(130, seed=22, speed=(30, 80), size=(1.5, 4.5), wind=35)


def _aurora(ctx, lt):
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    for k, (col, y0, amp) in enumerate((((0.15, 0.85, 0.55), 210, 60), ((0.25, 0.6, 0.95), 260, 50),
                                        ((0.55, 0.35, 0.9), 170, 40))):
        for band in range(18):
            yy = y0 + band * 5
            ctx.move_to(-50, yy)
            for x in range(-50, W + 100, 80):
                ctx.line_to(x, yy + math.sin(x * 0.004 + lt * (0.6 + k * 0.2) + k) * amp
                            + math.sin(x * 0.011 - lt * 0.9) * 18)
            ctx.set_source_rgba(*col, 0.035 * (1 - band / 18))
            ctx.set_line_width(26)
            ctx.stroke()
    ctx.restore()


def _mountains(ctx, base, peaks, color, snow=True):
    ctx.move_to(0, H)
    ctx.line_to(0, base)
    for x, y in peaks:
        ctx.line_to(x, y)
    ctx.line_to(W, base); ctx.line_to(W, H); ctx.close_path()
    ctx.set_source_rgb(*color); ctx.fill()
    if snow:
        for i in range(1, len(peaks) - 1):
            x, y = peaks[i]
            if y < base - 120:
                ctx.move_to(x - 55, y + 60); ctx.line_to(x, y); ctx.line_to(x + 55, y + 60)
                ctx.line_to(x + 25, y + 48); ctx.line_to(x, y + 66); ctx.line_to(x - 25, y + 50)
                ctx.close_path()
                ctx.set_source_rgba(0.92, 0.95, 1, 0.95); ctx.fill()


def yule_cat(ctx, x, y, s, eye_open, lt, lean=0.0, look=0.0):
    """Silueta gigante del Gato de Navidad con ojos brillantes."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(math.radians(lean))
    ctx.move_to(-260, 400)
    ctx.curve_to(-300, 120, -250, -60, -170, -120)
    ctx.line_to(-200, -300)                      # oreja izquierda
    ctx.line_to(-80, -170)
    ctx.curve_to(-30, -185, 30, -185, 80, -170)
    ctx.line_to(200, -300)                       # oreja derecha
    ctx.line_to(170, -120)
    ctx.curve_to(250, -60, 300, 120, 260, 400)
    ctx.close_path()
    ctx.set_source_rgb(0.03, 0.03, 0.06); ctx.fill()
    for sx in (-1, 1):                           # bigotes
        for k in range(3):
            ctx.move_to(sx * 60, 20 + k * 14); ctx.line_to(sx * (230 + k * 10), -10 + k * 30)
            ctx.set_source_rgba(0.6, 0.6, 0.7, 0.5); ctx.set_line_width(3); ctx.stroke()
    if eye_open > 0.02:
        for sx in (-1, 1):
            ex, ey = sx * 85, -60
            glow(ctx, ex, ey, 110, (1, 0.85, 0.1), 0.45 * eye_open)
            ctx.save(); ctx.translate(ex, ey); ctx.scale(1, eye_open)
            ctx.arc(0, 0, 46, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(1, 0.86, 0.15); ctx.fill()
            pupil = 9 + 4 * math.sin(lt * 2)
            ctx.save(); ctx.translate(ex + 22 * look, ey + 6); ctx.scale(1, eye_open)
            ctx.move_to(0, -40); ctx.curve_to(pupil, -10, pupil, 10, 0, 40)
            ctx.curve_to(-pupil, 10, -pupil, -10, 0, -40); ctx.restore()
            ctx.set_source_rgb(0.05, 0.03, 0.02); ctx.fill()
    ctx.restore()


def islandia(ctx, lt, cat_rise=0.0, cat_eyes=0.0, cat_lean=0.0, cat_scale=1.0, cat_look=0.0):
    _grad(ctx, (0.03, 0.04, 0.14), (0.16, 0.12, 0.30), 0, 760)
    _STARS_I.draw(ctx, lt)
    _aurora(ctx, lt)
    glow(ctx, 1600, 160, 90, (0.95, 0.95, 1), 0.25)
    ctx.arc(1600, 160, 42, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill()
    _mountains(ctx, 700, [(0, 640), (220, 420), (420, 560), (640, 360), (900, 560), (1150, 400),
                          (1400, 580), (1620, 380), (1920, 560)], (0.14, 0.15, 0.30))
    # el gato asoma por detrás de las montañas cercanas
    cy = lerp(1150, 560, ease_out(cat_rise))
    yule_cat(ctx, 1280, cy, 0.95 * cat_scale, cat_eyes, lt, cat_lean, cat_look)
    _mountains(ctx, 820, [(0, 760), (260, 600), (520, 720), (760, 640), (1000, 780), (1300, 690),
                          (1560, 770), (1800, 650), (1920, 700)], (0.22, 0.25, 0.42), snow=False)
    _grad(ctx, (0.80, 0.86, 0.96), (0.92, 0.95, 1.0), 860, H)
    # casa de turba con ventana encendida
    ctx.rectangle(160, 760, 190, 100); ctx.set_source_rgb(0.35, 0.28, 0.22); ctx.fill_preserve()
    _outline(ctx, 3)
    ctx.move_to(140, 765); ctx.curve_to(200, 680, 300, 680, 370, 765); ctx.close_path()
    ctx.set_source_rgb(0.25, 0.45, 0.25); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(200, 790, 40, 34)
    ctx.set_source_rgb(1, 0.8, 0.4); ctx.fill()
    glow(ctx, 220, 807, 70, (1, 0.8, 0.4), 0.4)


def islandia_fg(ctx, lt):
    _SNOW_I.draw(ctx, lt)


# ----------------------------------------------------------------------------
# Papá Noel en el escenario
# ----------------------------------------------------------------------------
def escenario_rojo(ctx, lt):
    _grad(ctx, (0.30, 0.04, 0.06), (0.12, 0.02, 0.03))
    # telón
    for k in range(16):
        x = k * 125
        g = cairo.LinearGradient(x, 0, x + 125, 0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.25)
        g.add_color_stop_rgba(0.5, 1, 1, 1, 0.05)
        g.add_color_stop_rgba(1, 0, 0, 0, 0.25)
        ctx.set_source(g)
        ctx.rectangle(x, 0, 125, 900)
        ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.28, 0.16, 0.10); ctx.fill()
    for k in range(12):
        ctx.move_to(0, 900 + k * 16); ctx.line_to(W, 900 + k * 16)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(2); ctx.stroke()
    spotlight(ctx, 1300, -50, 1300, 880, 240, 0.22)
    glow(ctx, 1300, 880, 260, (1, 0.95, 0.8), 0.25)


# ----------------------------------------------------------------------------
# Mapa del robo: Myra -> Bari (1087)
# ----------------------------------------------------------------------------
def _proj(lon, lat):
    return (lon - 9.0) * 64 + 40, (45.8 - lat) * 80 + 40


_ITALY = [(7.6, 44.1), (8.8, 44.4), (10.2, 43.9), (11.0, 42.5), (12.3, 41.7), (13.7, 41.2),
          (15.0, 40.2), (15.7, 39.8), (15.6, 38.3), (16.1, 37.9), (16.6, 38.4), (17.1, 39.0),
          (17.2, 39.4), (16.5, 39.7), (16.9, 40.4), (18.5, 40.1), (18.4, 40.4), (17.2, 40.9),
          (16.0, 41.5), (15.9, 41.9), (14.5, 42.2), (13.6, 43.5), (12.4, 44.2), (12.3, 45.2),
          (13.7, 45.7), (13.5, 46.6), (7.0, 46.6), (6.8, 45.0)]
_SICILY = [(12.4, 38.1), (13.3, 38.2), (15.6, 38.3), (15.1, 37.3), (15.0, 36.7), (14.3, 37.0),
           (12.6, 37.6)]
_BALKANS = [(13.6, 45.6), (14.5, 45.3), (15.2, 44.3), (16.4, 43.5), (17.6, 43.0), (18.5, 42.5),
            (19.4, 41.8), (19.4, 40.4), (20.2, 39.6), (20.7, 38.8), (21.1, 38.3), (21.7, 37.0),
            (22.4, 36.4), (22.8, 37.3), (23.2, 37.9), (24.0, 38.2), (22.9, 38.9), (22.6, 40.3),
            (23.6, 40.0), (24.4, 40.9), (26.0, 40.8), (26.4, 41.7), (28.0, 41.9), (28.0, 43.4),
            (28.6, 44.0), (29.7, 45.2), (29.0, 46.6), (13.5, 46.6)]
_ANATOLIA = [(26.1, 40.0), (26.7, 39.0), (26.4, 38.2), (27.2, 37.5), (27.4, 37.0), (28.2, 36.7),
             (29.7, 36.2), (30.6, 36.8), (31.9, 36.6), (33.0, 36.1), (34.7, 36.8), (36.2, 36.6),
             (36.0, 35.8), (37.6, 36.3), (37.6, 41.2), (35.0, 42.0), (33.3, 42.0), (31.2, 41.1),
             (29.1, 41.2), (27.5, 40.9), (26.6, 40.4)]
_CRETE = [(23.5, 35.3), (24.3, 35.4), (25.7, 35.3), (26.3, 35.2), (25.0, 34.9), (23.6, 35.2)]
_AFRICA = [(9.0, 33.0), (10.2, 35.5), (11.1, 36.9), (11.0, 35.4), (10.4, 34.0), (11.5, 33.2),
           (15.0, 32.3), (19.8, 30.6), (20.1, 32.2), (22.0, 32.9), (25.0, 31.8), (29.0, 31.0),
           (32.3, 31.2), (34.3, 31.3), (35.0, 33.0), (35.9, 34.6), (37.6, 35.8), (37.6, 29.0),
           (9.0, 29.0)]
ROUTE = [(29.98, 36.25), (28.6, 36.1), (26.5, 35.6), (23.9, 35.9), (22.0, 36.2), (20.6, 37.6),
         (19.5, 39.2), (18.8, 40.1), (17.6, 40.9), (16.87, 41.12)]
MYRA, BARI = _proj(29.98, 36.25), _proj(16.87, 41.12)


def _land(ctx, pts):
    for i, (lon, lat) in enumerate(pts):
        x, y = _proj(lon, lat)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.close_path()
    ctx.set_source_rgb(0.88, 0.80, 0.62); ctx.fill_preserve()
    ctx.set_source_rgb(0.45, 0.35, 0.22); ctx.set_line_width(3); ctx.stroke()


def _route_points():
    return [_proj(*p) for p in ROUTE]


def route_at(u):
    """Posición y ángulo del barco al avanzar u (0..1) por la ruta."""
    pts = _route_points()
    segs = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    d = u * sum(segs)
    for (a, b), L in zip(zip(pts, pts[1:]), segs):
        if d <= L:
            k = d / L
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k),
                    math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))
        d -= L
    a, b = pts[-2], pts[-1]
    return b[0], b[1], math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def _ship(ctx, x, y, ang, s=1.0, lt=0.0):
    ctx.save()
    ctx.translate(x, y + math.sin(lt * 5) * 3)
    flip = -1 if abs(ang) > 90 else 1
    ctx.scale(s * flip, s)
    ctx.move_to(-38, 0); ctx.line_to(38, 0); ctx.line_to(26, 18); ctx.line_to(-28, 18); ctx.close_path()
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.move_to(0, 0); ctx.line_to(0, -62); _outline(ctx, 4)
    ctx.move_to(3, -58); ctx.curve_to(34, -48, 34, -18, 3, -8); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.96, 0.9); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.restore()


def _pin(ctx, x, y, label, sub, u, color=RED):
    if u <= 0:
        return
    k = back(min(1, u / 0.5))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    ctx.move_to(0, 0)
    ctx.curve_to(-26, -30, -26, -62, 0, -62)
    ctx.curve_to(26, -62, 26, -30, 0, 0)
    ctx.set_source_rgb(*color); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.arc(0, -42, 9, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    if u > 0.3:
        a = min(1, (u - 0.3) / 0.3)
        text_center(ctx, label, x, y - 95, 40, INK, "Inter Display", alpha=a)
        text_center(ctx, sub, x, y + 30, 26, (0.35, 0.28, 0.2), bold=False, alpha=a)


def mapa(ctx, lt, route_u=0.0, pins=(1.0, 1.0)):
    ctx.set_source_rgb(0.55, 0.72, 0.80); ctx.paint()
    for k in range(40):                                   # olas
        y = k * 30 + (lt * 8) % 30
        for x0 in range(-40 + (k % 2) * 60, W, 120):
            ctx.move_to(x0, y); ctx.curve_to(x0 + 10, y - 6, x0 + 20, y - 6, x0 + 30, y)
            ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(2); ctx.stroke()
    for poly in (_AFRICA, _ITALY, _SICILY, _BALKANS, _ANATOLIA, _CRETE):
        _land(ctx, poly)
    # ruta punteada hasta donde ha llegado el barco
    pts = _route_points()
    x, y, ang = route_at(route_u)
    ctx.set_dash([14, 12])
    ctx.move_to(*pts[0])
    total = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])) * route_u
    acc = 0.0
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b)
        if acc + L >= total:
            ctx.line_to(x, y)
            break
        ctx.line_to(*b)
        acc += L
    ctx.set_source_rgb(*RED); ctx.set_line_width(6); ctx.stroke()
    ctx.set_dash([])
    _pin(ctx, *MYRA, "MYRA", "Turquía", pins[0])
    _pin(ctx, *BARI, "BARI", "Italia", pins[1])
    _ship(ctx, x, y - 10, ang, 1.1, lt)
    # marco de pergamino
    ctx.rectangle(14, 14, W - 28, H - 28)
    ctx.set_source_rgb(0.40, 0.28, 0.15); ctx.set_line_width(16); ctx.stroke()


# ----------------------------------------------------------------------------
# Cripta de San Nicolás en Bari
# ----------------------------------------------------------------------------
_DUST = Dust(70, seed=31)


def _candle(ctx, x, y, lt, seed):
    ctx.rectangle(x - 9, y - 70, 18, 70)
    ctx.set_source_rgb(0.95, 0.92, 0.82); ctx.fill_preserve(); _outline(ctx, 2)
    f = 1 + 0.15 * math.sin(lt * 13 + seed) + 0.1 * math.sin(lt * 23 + seed * 2)
    glow(ctx, x, y - 92, 90 * f, (1, 0.75, 0.3), 0.45)
    ctx.move_to(x, y - 72)
    ctx.curve_to(x - 9, y - 85, x - 4 * f, y - 98, x + 2 * math.sin(lt * 9 + seed), y - 108 * f / 1.05)
    ctx.curve_to(x + 6 * f, y - 96, x + 9, y - 85, x, y - 72)
    ctx.set_source_rgb(1, 0.78, 0.25); ctx.fill()


def cripta(ctx, lt, lid=1.0):
    _grad(ctx, (0.16, 0.13, 0.14), (0.30, 0.24, 0.22))
    # arcos y columnas
    for k in range(5):
        x = 120 + k * 420
        ctx.rectangle(x - 34, 140, 68, 740)
        ctx.set_source_rgb(0.42, 0.36, 0.33); ctx.fill_preserve(); _outline(ctx, 3)
        if k < 4:
            ctx.arc(x + 210, 360, 176, math.pi, 2 * math.pi)
            ctx.set_source_rgb(0.42, 0.36, 0.33); ctx.set_line_width(40); ctx.stroke()
            ctx.arc(x + 210, 360, 196, math.pi, 2 * math.pi)
            _outline(ctx, 3)
    for k in range(9):                                     # baldosas
        ctx.move_to(0, 880 + k * 24); ctx.line_to(W, 880 + k * 24)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(0, 870, W, 10); ctx.set_source_rgb(0.2, 0.16, 0.15); ctx.fill()
    # sarcófago
    sx, sy = 1180, 870
    ctx.rectangle(sx - 220, sy - 170, 440, 170)
    ctx.set_source_rgb(0.62, 0.58, 0.55); ctx.fill_preserve(); _outline(ctx, 4)
    for k in range(3):
        ctx.rectangle(sx - 180 + k * 130, sy - 140, 100, 110)
        ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill_preserve(); _outline(ctx, 2)
    # tapa desplazada hacia atrás (la tumba está abierta)
    ctx.save(); ctx.translate(sx - 70 * lid, sy - 215); ctx.rotate(math.radians(-9 * lid))
    ctx.rectangle(-240, -20, 480, 36)
    ctx.set_source_rgb(0.70, 0.66, 0.62); ctx.fill_preserve(); _outline(ctx, 4)
    text_center(ctx, "S · NICOLAUS", 0, -2, 22, (0.3, 0.27, 0.25))
    ctx.restore()
    for i, x in enumerate((420, 860, 1560, 1760)):
        _candle(ctx, x, 870, lt, i)
    _DUST.draw(ctx, lt)


# ----------------------------------------------------------------------------
# Móvil con «filtro» (la Navidad de Instagram) y su versión real
# ----------------------------------------------------------------------------
PHONE = (1100, 70, 520, 940)     # x, y, w, h


def _tree(ctx, x, y, s, lt, dark=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-18, 0, 36, 50)
    ctx.set_source_rgb(0.40, 0.25, 0.12); ctx.fill()
    col = (0.35, 0.28, 0.16) if dark else (0.13, 0.50, 0.25)
    for k, (wd, hh) in enumerate(((160, 130), (130, 120), (95, 110))):
        yy = -k * 85
        ctx.move_to(-wd, yy)
        ctx.line_to(0, yy - hh - (40 if dark else 0))
        ctx.line_to(wd, yy); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 3)
    if not dark:
        for k in range(14):
            bx = math.sin(k * 2.3) * 110 * (1 - (k % 3) * 0.25)
            by = -20 - (k * 19) % 230
            on = 0.5 + 0.5 * math.sin(lt * 5 + k * 1.7)
            colr = ((1, 0.3, 0.3), (1, 0.85, 0.3), (0.4, 0.8, 1))[k % 3]
            glow(ctx, bx, by, 22, colr, 0.6 * on)
            ctx.arc(bx, by, 8, 0, 2 * math.pi); ctx.set_source_rgb(*colr); ctx.fill()
        ctx.save(); ctx.translate(0, -300); ctx.rotate(lt * 0.8)
        for k in range(10):
            r = 34 if k % 2 == 0 else 14
            a = math.pi / 5 * k
            (ctx.move_to if k == 0 else ctx.line_to)(math.cos(a) * r, math.sin(a) * r)
        ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill()
        ctx.restore()
    ctx.restore()


def _gift(ctx, x, y, w, h, col):
    ctx.rectangle(x, y - h, w, h)
    ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(x + w / 2 - 6, y - h, 12, h); ctx.set_source_rgb(*GOLD); ctx.fill()


def phone(ctx, lt, dark=0.0, likes=0):
    x, y, w, h = PHONE
    ctx.save()
    rounded(ctx, x - 16, y - 16, w + 32, h + 32, 64)
    ctx.set_source_rgb(0.08, 0.08, 0.09); ctx.fill()
    rounded(ctx, x, y, w, h, 50)
    ctx.clip()
    if dark < 0.5:
        _grad(ctx, (0.98, 0.86, 0.70), (0.95, 0.62, 0.45), y, y + h)
        glow(ctx, x + w / 2, y + 520, 320, (1, 0.9, 0.6), 0.5)
        _tree(ctx, x + w / 2, y + 690, 1.25, lt)
        _gift(ctx, x + 70, y + 800, 110, 90, (0.85, 0.2, 0.25))
        _gift(ctx, x + 330, y + 800, 120, 70, (0.2, 0.45, 0.85))
        r = random.Random(4)
        for k in range(14):                                # destellos del filtro
            sx, sy = x + r.uniform(30, w - 30), y + r.uniform(120, h - 200)
            a = 0.5 + 0.5 * math.sin(lt * 4 + k)
            glow(ctx, sx, sy, 16, (1, 1, 0.9), 0.8 * a)
        for k in range(6):                                 # corazones que suben
            u = (lt * 0.5 + k / 6) % 1.0
            heart(ctx, x + w - 70 + math.sin(u * 8 + k) * 20, y + h - 160 - u * 420, 20 * (1 - u * 0.3),
                  alpha=1 - u)
    else:
        _grad(ctx, (0.15, 0.10, 0.12), (0.32, 0.05, 0.06), y, y + h)
        _tree(ctx, x + w / 2, y + 690, 1.25, lt, dark=True)
        for sx in (-1, 1):                                  # ojos en la ventana
            glow(ctx, x + w / 2 + sx * 40, y + 260, 40, (1, 0.85, 0.1), 0.5)
            ctx.arc(x + w / 2 + sx * 40, y + 260, 12, 0, 2 * math.pi)
            ctx.set_source_rgb(1, 0.85, 0.15); ctx.fill()
        ctx.move_to(x + 70, y + 200); ctx.line_to(x + 110, y + 120); ctx.line_to(x + 130, y + 210)
        ctx.move_to(x + 160, y + 210); ctx.line_to(x + 185, y + 120); ctx.line_to(x + 220, y + 200)
        ctx.set_source_rgb(0.05, 0.02, 0.02); ctx.set_line_width(14); ctx.stroke()
        text_center(ctx, "SIN FILTRO", x + w / 2, y + 420, 48, (1, 0.85, 0.85), "Inter Display")
    # interfaz genérica (sin marcas)
    ctx.rectangle(x, y, w, 110); ctx.set_source_rgba(1, 1, 1, 0.75 if dark < 0.5 else 0.15); ctx.fill()
    ctx.arc(x + 60, y + 58, 26, 0, 2 * math.pi)
    ctx.set_source_rgb(*((0.95, 0.5, 0.3) if dark < 0.5 else (0.4, 0.1, 0.1))); ctx.fill()
    text_center(ctx, "navidad.perfecta" if dark < 0.5 else "navidad.real", x + 200, y + 58, 28,
                INK if dark < 0.5 else (0.9, 0.8, 0.8))
    ctx.rectangle(x, y + h - 140, w, 140)
    ctx.set_source_rgba(1, 1, 1, 0.85 if dark < 0.5 else 0.12); ctx.fill()
    heart(ctx, x + 60, y + h - 85, 22, (0.95, 0.25, 0.35) if dark < 0.5 else (0.4, 0.4, 0.4))
    text_center(ctx, f"{likes:,}".replace(",", ".") + " me gusta", x + 210, y + h - 85, 30,
                INK if dark < 0.5 else (0.8, 0.8, 0.8))
    ctx.restore()


def salon(ctx, lt, dark=0.0):
    """Fondo detrás del móvil."""
    if dark < 0.5:
        _grad(ctx, (0.99, 0.93, 0.85), (0.96, 0.85, 0.75))
        for k in range(30):
            x = (k * 97) % W
            y = 40 + (k * 53) % 300
            on = 0.5 + 0.5 * math.sin(lt * 3 + k)
            glow(ctx, x, y, 26, ((1, 0.4, 0.4), (1, 0.85, 0.4), (0.5, 0.85, 1))[k % 3], 0.5 * on)
        ctx.move_to(0, 60)
        for x in range(0, W + 1, 60):
            ctx.line_to(x, 60 + 40 * abs(math.sin(x / 240)))
        ctx.set_source_rgb(0.2, 0.45, 0.25); ctx.set_line_width(6); ctx.stroke()
    else:
        _grad(ctx, (0.12, 0.08, 0.10), (0.25, 0.05, 0.06))
    ctx.rectangle(0, 900, W, 180)
    ctx.set_source_rgb(*((0.75, 0.55, 0.40) if dark < 0.5 else (0.18, 0.10, 0.10))); ctx.fill()


# ----------------------------------------------------------------------------
# Escenario de la cuenta atrás: focos y «turbiómetro»
# ----------------------------------------------------------------------------
def plato(ctx, lt, meter=0.0, number=10, show_meter=True):
    _grad(ctx, (0.06, 0.04, 0.10), (0.14, 0.06, 0.16))
    text_center(ctx, str(number), 1350, 470, 620, (0.35, 0.12, 0.40), "Inter Display",
                alpha=0.55)
    for k, base in enumerate((420, 960, 1500)):
        ang = math.sin(lt * 1.3 + k * 2) * 260
        spotlight(ctx, base, -40, base + ang, 900, 170, 0.14,
                  ((1, 0.4, 0.5), (1, 0.95, 0.8), (0.5, 0.6, 1))[k])
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.08, 0.05, 0.10); ctx.fill()
    glow(ctx, 760, 905, 300, (1, 0.95, 0.85), 0.15)
    if not show_meter:
        return
    # turbiómetro
    x, y, w, h = 1000, 760, 820, 70
    rounded(ctx, x, y, w, h, 35)
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    if meter > 0:
        g = cairo.LinearGradient(x, 0, x + w, 0)
        g.add_color_stop_rgb(0, 0.3, 0.85, 0.45)
        g.add_color_stop_rgb(0.5, 0.98, 0.80, 0.25)
        g.add_color_stop_rgb(1, 0.90, 0.12, 0.15)
        ctx.save()
        rounded(ctx, x, y, w, h, 35); ctx.clip()
        ctx.rectangle(x, y, w * meter, h)
        ctx.set_source(g); ctx.fill()
        ctx.restore()
    rounded(ctx, x, y, w, h, 35)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
    text_center(ctx, "TURBIÓMETRO", x + w / 2, y - 40, 38, (1, 1, 1), "Inter Display")
    text_center(ctx, "menos turbio", x + 110, y + h + 34, 28, (0.75, 0.95, 0.8), bold=False)
    text_center(ctx, "más heavy", x + w - 90, y + h + 34, 28, (1, 0.6, 0.6), bold=False)


# ----------------------------------------------------------------------------
# Calendario del 25 de diciembre
# ----------------------------------------------------------------------------
def fondo_oscuro(ctx, lt, red=0.0):
    _grad(ctx, lerp_col((0.12, 0.10, 0.14), (0.30, 0.03, 0.05), red),
          lerp_col((0.04, 0.03, 0.05), (0.10, 0.01, 0.02), red))
    for k in range(8):
        a = lt * 0.2 + k * math.pi / 4
        ctx.move_to(W / 2, H / 2)
        ctx.line_to(W / 2 + math.cos(a) * 2000, H / 2 + math.sin(a) * 2000)
        ctx.line_to(W / 2 + math.cos(a + 0.18) * 2000, H / 2 + math.sin(a + 0.18) * 2000)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.025)
        ctx.fill()
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()


def lerp_col(a, b, u):
    return tuple(lerp(x, y, u) for x, y in zip(a, b))


def calendar(ctx, x, y, s, lt, circle=0.0, crack=0.0):
    from .fx import cracks, progress_circle
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(math.radians(3 * math.sin(lt * 1.7)))
    rounded(ctx, -230, -280, 460, 560, 24)
    ctx.set_source_rgb(0.99, 0.98, 0.95); ctx.fill_preserve(); _outline(ctx, 6)
    ctx.save()
    rounded(ctx, -230, -280, 460, 560, 24); ctx.clip()
    ctx.rectangle(-230, -280, 460, 150); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.restore()
    text_center(ctx, "DICIEMBRE", 0, -205, 62, (1, 1, 1), "Inter Display")
    text_center(ctx, "25", 0, 70, 300, INK, "Inter Display")
    for k in (-120, 120):
        ctx.arc(k, -280, 18, 0, 2 * math.pi)
        ctx.set_source_rgb(0.4, 0.4, 0.42); ctx.fill()
    progress_circle(ctx, 0, 70, 190, 150, circle, RED, 14)
    cracks(ctx, 40, 40, crack, seed=7, n=10, length=420, width=6)
    ctx.restore()


# ----------------------------------------------------------------------------
# Bloque 10: estudio 1863, galería de portadas, estudio 1931, plató influencer
# ----------------------------------------------------------------------------
def estudio_1863(ctx, lt):
    """Estudio de dibujante en tonos sepia."""
    _grad(ctx, (0.80, 0.70, 0.52), (0.62, 0.50, 0.34))
    for k in range(14):                                   # papel pintado
        x = k * 150
        ctx.move_to(x, 0); ctx.line_to(x, 860)
        ctx.set_source_rgba(0.45, 0.32, 0.18, 0.15); ctx.set_line_width(26); ctx.stroke()
    ctx.rectangle(1380, 160, 360, 420)                    # ventana
    ctx.set_source_rgb(0.92, 0.88, 0.74); ctx.fill_preserve(); _outline(ctx, 6, (0.35, 0.22, 0.1))
    ctx.move_to(1560, 160); ctx.line_to(1560, 580); ctx.move_to(1380, 370); ctx.line_to(1740, 370)
    _outline(ctx, 8, (0.35, 0.22, 0.1))
    glow(ctx, 1560, 370, 380, (1, 0.95, 0.8), 0.25)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.42, 0.28, 0.15); ctx.fill()
    for k in range(16):
        ctx.move_to(k * 130, 860); ctx.line_to(k * 130 - 60, H)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()
    for i, (x, y) in enumerate(((220, 260), (520, 220))):  # cuadros
        ctx.rectangle(x, y, 180, 140)
        ctx.set_source_rgb(0.9, 0.85, 0.7); ctx.fill_preserve(); _outline(ctx, 8, (0.35, 0.22, 0.1))


def galeria(ctx, lt):
    _grad(ctx, (0.93, 0.90, 0.84), (0.85, 0.80, 0.72))
    ctx.rectangle(0, 760, W, 22); ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.50, 0.34, 0.20); ctx.fill()
    for k in range(5):
        spotlight(ctx, 300 + k * 340, -20, 300 + k * 340, 700, 140, 0.10)


def timeline(ctx, x0, x1, y, marks, u):
    """Línea temporal con hitos [(fracción, texto, color)] que se revela (u)."""
    ctx.move_to(x0, y); ctx.line_to(lerp(x0, x1, ease(u)), y)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for f, label, col in marks:
        if ease(u) >= f:
            x = lerp(x0, x1, f)
            ctx.arc(x, y, 14, 0, 2 * math.pi)
            ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 3)
            text_center(ctx, label, x, y + 44, 30, INK, "Inter Display")


def estudio_1931(ctx, lt):
    _grad(ctx, (0.98, 0.86, 0.66), (0.90, 0.68, 0.45))
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.55, 0.32, 0.18); ctx.fill()
    for k in range(12):                                   # lienzos apoyados
        x = 80 + k * 160
        if 500 < x < 1500:
            continue
        ctx.rectangle(x, 640, 120, 220)
        ctx.set_source_rgb(0.96, 0.94, 0.9); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.rectangle(x + 15, 660, 90, 60)
        ctx.set_source_rgb(*(((0.85, 0.3, 0.3), (0.3, 0.5, 0.8), (0.9, 0.7, 0.3))[k % 3])); ctx.fill()
    glow(ctx, 960, 200, 600, (1, 0.95, 0.8), 0.3)
    # taburete
    ctx.rectangle(1240, 700, 140, 22); ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.fill_preserve(); _outline(ctx, 3)


def plato_influencer(ctx, lt):
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, 0.98, 0.70, 0.80)
    g.add_color_stop_rgb(0.5, 0.80, 0.70, 0.98)
    g.add_color_stop_rgb(1, 0.65, 0.85, 0.98)
    ctx.set_source(g); ctx.paint()
    for k in range(12):
        u = (lt * 0.25 + k / 12) % 1
        heart(ctx, (k * 173) % W, H - u * 1200, 18, (1, 1, 1), 0.35 * (1 - u))
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()


def noche_renos(ctx, lt):
    _grad(ctx, (0.04, 0.05, 0.14), (0.14, 0.10, 0.25), 0, 860)
    _STARS_I.draw(ctx, lt)
    glow(ctx, 1600, 160, 90, (0.95, 0.95, 1), 0.25)
    ctx.arc(1600, 160, 42, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill()
    _mountains(ctx, 760, [(0, 700), (300, 560), (620, 690), (900, 540), (1250, 700), (1600, 560),
                          (1920, 680)], (0.16, 0.18, 0.34), snow=True)
    _grad(ctx, (0.82, 0.86, 0.96), (0.92, 0.95, 1.0), 860, H)


# ----------------------------------------------------------------------------
# Bloque 9: bosque nevado de día
# ----------------------------------------------------------------------------
def _pine(ctx, x, ground, h, snow=0.5, col=(0.12, 0.38, 0.22)):
    ctx.rectangle(x - 12, ground - 40, 24, 40); ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.fill()
    for k in range(3):
        w = h * (0.42 - k * 0.1)
        yb = ground - 30 - k * h * 0.26
        ctx.move_to(x - w, yb); ctx.line_to(x, yb - h * 0.42); ctx.line_to(x + w, yb); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _outline(ctx, 3)
        if snow > 0:
            ctx.move_to(x - w * 0.5 * snow, yb - h * 0.42 * (1 - 0.5 * snow))
            ctx.line_to(x, yb - h * 0.42); ctx.line_to(x + w * 0.5 * snow, yb - h * 0.42 * (1 - 0.5 * snow))
            ctx.close_path(); ctx.set_source_rgb(0.97, 0.98, 1); ctx.fill()


_SNOW_F = Snow(200, seed=51, speed=(40, 100), size=(2, 5), wind=10)


def bosque_nevado(ctx, lt, winter=0.0):
    _grad(ctx, lerp_col((0.95, 0.80, 0.60), (0.78, 0.86, 0.95), winter),
          lerp_col((0.98, 0.92, 0.80), (0.94, 0.96, 1.0), winter))
    for i, x in enumerate(range(-40, W + 100, 170)):
        _pine(ctx, x, 700, 300 + (i * 53) % 120, winter, (0.20, 0.42, 0.30))
    ctx.rectangle(0, 700, W, 160)
    ctx.set_source_rgb(*lerp_col((0.75, 0.55, 0.30), (0.90, 0.93, 0.98), winter)); ctx.fill()
    for i, x in enumerate((120, 420, 1560, 1840)):
        _pine(ctx, x, 880, 520 + (i * 71) % 140, winter)
    ctx.rectangle(0, 860, W, 220)
    ctx.set_source_rgb(*lerp_col((0.70, 0.50, 0.28), (0.95, 0.97, 1.0), winter)); ctx.fill()


def bosque_fg(ctx, lt, winter):
    if winter > 0.05:
        ctx.save()
        ctx.push_group()
        _SNOW_F.draw(ctx, lt)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(min(1, winter))
        ctx.restore()


# ----------------------------------------------------------------------------
# Bloque 8: casa de madera, taller de Núremberg, salón de 1882
# ----------------------------------------------------------------------------
def casa_madera(ctx, lt, dark=0.0, wallpaper=False):
    top = lerp_col((0.62, 0.42, 0.25), (0.25, 0.15, 0.10), dark)
    _grad(ctx, top, lerp_col((0.50, 0.32, 0.18), (0.16, 0.09, 0.06), dark), 0, 860)
    if wallpaper:
        for k in range(30):
            for j in range(9):
                ctx.arc(30 + k * 66 + (j % 2) * 33, 40 + j * 95, 6, 0, 2 * math.pi)
                ctx.set_source_rgba(1, 0.9, 0.7, 0.25); ctx.fill()
    else:
        for k in range(10):                                # troncos
            y = 40 + k * 86
            ctx.move_to(0, y); ctx.line_to(W, y)
            ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(5); ctx.stroke()
            for x in range((k * 137) % 300, W, 420):
                ctx.arc(x, y + 40, 10, 0, 2 * math.pi)
                ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    ctx.rectangle(0, 860, W, 220)
    ctx.set_source_rgb(*lerp_col((0.40, 0.25, 0.13), (0.15, 0.09, 0.05), dark)); ctx.fill()
    for k in range(20):
        ctx.move_to(k * 110, 860); ctx.line_to(k * 110 - 70, H)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()


def taller(ctx, lt):
    _grad(ctx, (0.35, 0.28, 0.24), (0.22, 0.17, 0.15), 0, 860)
    for k in range(6):                                    # ladrillos
        for j in range(12):
            ctx.rectangle(j * 170 + (k % 2) * 85, 60 + k * 70, 160, 60)
            ctx.set_source_rgba(0.5, 0.28, 0.2, 0.35); ctx.fill()
    glow(ctx, 1650, 650, 300, (1, 0.5, 0.15), 0.4 + 0.1 * math.sin(lt * 7))    # fragua
    ctx.rectangle(1500, 560, 300, 300); ctx.set_source_rgb(0.25, 0.22, 0.22); ctx.fill_preserve()
    _outline(ctx, 4)
    ctx.rectangle(1560, 640, 180, 120); ctx.set_source_rgb(1, 0.5, 0.15); ctx.fill()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.30, 0.24, 0.20); ctx.fill()


def scroll(ctx, x, y, u, lt, lines, title="EDICTO", w=470, hmax=330):
    """Pergamino genérico que se desenrolla. lines: [(texto, tamaño, color)]."""
    if u <= 0:
        return
    k = ease_out(u)
    h = hmax * k
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(2 * math.sin(lt * 1.3)))
    ctx.rectangle(-w / 2, 0, w, h)
    ctx.set_source_rgb(0.95, 0.89, 0.72); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.save(); ctx.rectangle(-w / 2, 0, w, h); ctx.clip()
    text_center(ctx, title, 0, 55, 46, (0.35, 0.12, 0.08), "Inter Display")
    yy = 115
    for s, size, col in lines:
        text_center(ctx, s, 0, yy, size, col)
        yy += size * 1.45
    ctx.restore()
    for yy in (0, h):
        ctx.rectangle(-w / 2 - 6, yy - 9, w + 12, 18)
        ctx.set_source_rgb(0.80, 0.68, 0.45); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.restore()


def aldea_nevada(ctx, lt):
    """Aldea islandesa de noche: casas de turba con luz."""
    islandia(ctx, lt, 0, 0)
    for i, x in enumerate((420, 900, 1450)):
        ctx.rectangle(x - 110, 760, 220, 110); ctx.set_source_rgb(0.35, 0.28, 0.22); ctx.fill_preserve()
        _outline(ctx, 3)
        ctx.move_to(x - 135, 766); ctx.curve_to(x - 70, 670, x + 70, 670, x + 135, 766); ctx.close_path()
        ctx.set_source_rgb(0.25, 0.45, 0.25); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.rectangle(x - 30, 790, 44, 36); ctx.set_source_rgb(1, 0.8, 0.4); ctx.fill()
        glow(ctx, x - 8, 808, 70, (1, 0.8, 0.4), 0.4)


def alpes(ctx, lt, red=0.0):
    _grad(ctx, lerp_col((0.06, 0.06, 0.15), (0.25, 0.03, 0.05), red), (0.02, 0.02, 0.05), 0, 900)
    _STARS_I.draw(ctx, lt)
    _mountains(ctx, 900, [(0, 820), (200, 420), (420, 640), (700, 260), (980, 600), (1250, 330),
                          (1500, 620), (1720, 380), (1920, 700)], (0.10, 0.10, 0.18))
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgb(0.85, 0.88, 0.95); ctx.fill()


# ----------------------------------------------------------------------------
# Bloque 6: pueblo alpino y calle del desfile
# ----------------------------------------------------------------------------
def _chalet(ctx, x, ground, w, h, lt, seed=0):
    ctx.rectangle(x - w / 2, ground - h, w, h)
    ctx.set_source_rgb(0.92, 0.88, 0.80); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(x - w / 2, ground - h * 0.45, w, 14); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()
    ctx.move_to(x - w / 2 - 40, ground - h); ctx.line_to(x, ground - h - w * 0.5); ctx.line_to(x + w / 2 + 40, ground - h)
    ctx.close_path(); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.move_to(x - w / 2 - 40, ground - h); ctx.line_to(x, ground - h - w * 0.5); ctx.line_to(x + w / 2 + 40, ground - h)
    ctx.set_source_rgb(0.97, 0.98, 1); ctx.set_line_width(10); ctx.stroke()
    for wx in (x - w * 0.25, x + w * 0.25):
        ctx.rectangle(wx - 22, ground - h * 0.85, 44, 44)
        ctx.set_source_rgb(1, 0.82, 0.45); ctx.fill_preserve(); _outline(ctx, 3)
        glow(ctx, wx, ground - h * 0.85 + 22, 60, (1, 0.8, 0.4), 0.3)


def pueblo_alpino(ctx, lt):
    alpes(ctx, lt, 0.0)
    for i, (x, w, h) in enumerate(((180, 260, 240), (560, 300, 280), (1380, 280, 250), (1760, 260, 230))):
        _chalet(ctx, x, 900, w, h, lt, i)


def calle_fiesta(ctx, lt, red=0.3):
    WD = W + 400                                              # más ancho: la cámara se desplaza
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgb(0, *lerp_col((0.10, 0.08, 0.14), (0.30, 0.06, 0.06), red))
    g.add_color_stop_rgb(1, 0.05, 0.03, 0.05)
    ctx.set_source(g); ctx.rectangle(0, 0, WD, 900); ctx.fill()
    for i, x in enumerate(range(-100, WD + 200, 330)):
        _chalet(ctx, x, 860, 280, 300 + (i % 2) * 60, lt, i)
    for k in range(18):                                       # banderines
        x = k * 140
        ctx.move_to(x, 120); ctx.line_to(x + 70, 120 + 30); ctx.line_to(x + 140, 120)
        ctx.set_source_rgb(0.3, 0.3, 0.3); ctx.set_line_width(2); ctx.stroke()
        ctx.move_to(x + 50, 135); ctx.line_to(x + 90, 135); ctx.line_to(x + 70, 175); ctx.close_path()
        ctx.set_source_rgb(*((0.86, 0.15, 0.18), (1, 1, 1))[k % 2]); ctx.fill()
    ctx.rectangle(0, 860, WD, 220); ctx.set_source_rgb(0.75, 0.76, 0.80); ctx.fill()
    for k in range(40):
        ctx.rectangle((k * 97) % WD, 880 + (k * 37) % 180, 60, 20)
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()


def cripta_oscura(ctx, lt):
    cripta(ctx, lt, 0.0)
    ctx.set_source_rgba(0, 0, 0, 0.78); ctx.paint()


# ----------------------------------------------------------------------------
# Bloques 5 y 4
# ----------------------------------------------------------------------------
def myra(ctx, lt):
    """Ciudad mediterránea antigua (Myra, Turquía) al atardecer."""
    _grad(ctx, (0.98, 0.72, 0.45), (0.98, 0.88, 0.70), 0, 860)
    glow(ctx, 1500, 420, 260, (1, 0.9, 0.6), 0.6)
    ctx.arc(1500, 420, 90, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.55); ctx.fill()
    ctx.rectangle(0, 700, W, 160); ctx.set_source_rgb(0.35, 0.60, 0.75); ctx.fill()     # mar
    for k in range(10):
        ctx.move_to(k * 220, 740 + (k % 2) * 30); ctx.line_to(k * 220 + 80, 740 + (k % 2) * 30)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(4); ctx.stroke()
    for i, (x, w, h) in enumerate(((140, 200, 260), (380, 160, 200), (1300, 220, 240), (1640, 180, 300))):
        ctx.rectangle(x - w / 2, 860 - h, w, h)
        ctx.set_source_rgb(0.96, 0.90, 0.78); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.rectangle(x - 20, 860 - h * 0.6, 40, 60); ctx.set_source_rgb(0.35, 0.25, 0.18); ctx.fill()
        if i == 2:                                           # cúpula
            ctx.arc(x, 860 - h, w / 2.4, math.pi, 2 * math.pi); ctx.set_source_rgb(0.85, 0.55, 0.35)
            ctx.fill_preserve(); _outline(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.85, 0.72, 0.52); ctx.fill()


def tejado_nevado(ctx, lt):
    _grad(ctx, (0.05, 0.06, 0.18), (0.18, 0.15, 0.32), 0, 1080)
    _STARS_I.draw(ctx, lt)
    glow(ctx, 300, 180, 90, (0.95, 0.95, 1), 0.3)
    ctx.arc(300, 180, 44, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill()
    ctx.move_to(0, 1080); ctx.line_to(0, 900); ctx.line_to(W, 700); ctx.line_to(W, 1080); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.22, 0.18); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.move_to(0, 900); ctx.line_to(W, 700)
    ctx.set_source_rgb(0.97, 0.98, 1); ctx.set_line_width(26); ctx.stroke()


def roma(ctx, lt, party=1.0):
    _grad(ctx, (0.98, 0.75, 0.45), (0.98, 0.90, 0.75), 0, 860)
    for x in (200, 560, 1360, 1720):
        from .props import column_classic
        column_classic(ctx, x, 180, 860, 90)
    ctx.move_to(100, 180); ctx.line_to(960, 60); ctx.line_to(1820, 180); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.80, 0.66, 0.48); ctx.fill()
    for k in range(12):
        ctx.move_to(k * 170, 860); ctx.line_to(k * 170 - 60, H)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()
    if party > 0:
        for k in range(14):                                  # guirnaldas de fiesta
            x = k * 140
            ctx.move_to(x, 230); ctx.curve_to(x + 40, 270, x + 100, 270, x + 140, 230)
            ctx.set_source_rgba(0.30, 0.60, 0.25, party); ctx.set_line_width(8); ctx.stroke()


def villa(ctx, lt):
    """Villa romana: habitación tranquila separada por un muro."""
    roma(ctx, lt, 0)


def medieval(ctx, lt):
    _grad(ctx, (0.40, 0.35, 0.38), (0.25, 0.22, 0.25), 0, 860)
    for k in range(6):
        for j in range(12):
            ctx.rectangle(j * 170 + (k % 2) * 85, 60 + k * 120, 160, 110)
            ctx.set_source_rgba(0.6, 0.55, 0.55, 0.25); ctx.fill()
    for x in (300, 1620):                                     # estandartes
        ctx.move_to(x - 70, 120); ctx.line_to(x + 70, 120); ctx.line_to(x + 70, 420); ctx.line_to(x, 380)
        ctx.line_to(x - 70, 420); ctx.close_path()
        ctx.set_source_rgb(0.70, 0.12, 0.15); ctx.fill_preserve(); _outline(ctx, 4)
        from .props import flame
        flame(ctx, x, 560, 50, lt, int(x))
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.35, 0.28, 0.22); ctx.fill()


# ----------------------------------------------------------------------------
# Bloques 3, 2, 1
# ----------------------------------------------------------------------------
def parlamento(ctx, lt):
    _grad(ctx, (0.30, 0.22, 0.18), (0.20, 0.14, 0.12), 0, 860)
    for k in range(7):                                         # arcos góticos
        x = 140 + k * 280
        ctx.move_to(x - 90, 860); ctx.line_to(x - 90, 300); ctx.curve_to(x - 90, 180, x, 120, x, 120)
        ctx.curve_to(x, 120, x + 90, 180, x + 90, 300); ctx.line_to(x + 90, 860)
        ctx.set_source_rgba(0.95, 0.85, 0.6, 0.15); ctx.fill()
    for r in range(3):                                         # bancadas verdes
        ctx.rectangle(0, 640 + r * 70, W, 50); ctx.set_source_rgb(0.15, 0.40, 0.25); ctx.fill_preserve()
        _outline(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.30, 0.20, 0.14); ctx.fill()


def canterbury(ctx, lt, red=0.2):
    calle_fiesta(ctx, lt, red)
    ctx.move_to(W / 2 - 160, 860); ctx.line_to(W / 2 - 160, 280); ctx.line_to(W / 2, 120)
    ctx.line_to(W / 2 + 160, 280); ctx.line_to(W / 2 + 160, 860); ctx.close_path()
    ctx.set_source_rgba(0.55, 0.50, 0.45, 0.6); ctx.fill()


def puerto(ctx, lt):
    _grad(ctx, (0.75, 0.82, 0.92), (0.92, 0.94, 0.97), 0, 700)
    ctx.rectangle(0, 620, W, 300); ctx.set_source_rgb(0.30, 0.45, 0.62); ctx.fill()
    for k in range(12):
        ctx.move_to(k * 170 + (lt * 20) % 170, 680 + (k % 3) * 40); ctx.line_to(k * 170 + 60 + (lt * 20) % 170, 680 + (k % 3) * 40)
        ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.55, 0.42, 0.30); ctx.fill()
    for k in range(20):
        ctx.move_to(k * 100, 860); ctx.line_to(k * 100, H)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()


def trincheras(ctx, lt, dark=1.0, snow=True):
    _grad(ctx, lerp_col((0.55, 0.58, 0.62), (0.06, 0.08, 0.15), dark),
          lerp_col((0.70, 0.72, 0.74), (0.15, 0.15, 0.22), dark), 0, 760)
    if dark > 0.5:
        _STARS_I.draw(ctx, lt)
    ctx.rectangle(0, 700, W, 380)
    ctx.set_source_rgb(*lerp_col((0.45, 0.38, 0.30), (0.30, 0.28, 0.30), dark)); ctx.fill()
    if snow:
        ctx.rectangle(0, 700, W, 30); ctx.set_source_rgba(0.95, 0.96, 1, 0.8); ctx.fill()
    for x0 in (0, W - 520):                                   # sacos terreros
        for r in range(3):
            for c in range(7):
                ctx.save(); ctx.translate(x0 + 40 + c * 70 + (r % 2) * 35, 700 - r * 40); ctx.scale(36, 22)
                ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
                ctx.set_source_rgb(0.62, 0.55, 0.42); ctx.fill_preserve(); _outline(ctx, 2)
    for k in range(3):                                        # alambradas en tierra de nadie
        x = 700 + k * 180
        ctx.move_to(x - 50, 720); ctx.line_to(x + 50, 680); ctx.move_to(x - 50, 680); ctx.line_to(x + 50, 720)
        _outline(ctx, 3, (0.3, 0.3, 0.32))
        for j in range(8):
            ctx.arc(x - 60 + j * 15, 700 + math.sin(j) * 8, 6, 0, 2 * math.pi)
        _outline(ctx, 2, (0.3, 0.3, 0.32))


def templo_sol(ctx, lt):
    roma(ctx, lt, 0)
    ctx.set_source_rgba(1, 0.75, 0.3, 0.18); ctx.paint()
