"""Efectos visuales: cámara, partículas, rótulos animados y transiciones.
Todo es determinista (depende solo del tiempo) para que un fotograma se
pueda volver a renderizar idéntico."""
from __future__ import annotations

import math
import random

import cairo
import re as _re

# Control (Muse 25-12): para el render si un texto en pantalla trae alfabeto fonético (p. ej. «/ˈKWɒNTəS/»).
_IPA = _re.compile(r"[ˈˌɒəʃʒɪʊæɔɑθðŋɛʌɜɐɹɾʔ]|/[^/\s]+/")


def check_texto(s):
    if isinstance(s, str) and _IPA.search(s):
        raise ValueError(f"Texto en pantalla con alfabeto fonético: {s!r}")
    return s

FONT = "Inter"
FONT_D = "Inter Display"
WHITE = (1, 1, 1)
INK = (0.10, 0.10, 0.11)
RED = (0.86, 0.16, 0.18)
GOLD = (0.98, 0.82, 0.38)


# ----------------------------------------------------------------------------
# Curvas
# ----------------------------------------------------------------------------
def clamp01(u: float) -> float:
    return max(0.0, min(1.0, u))


def ease(u: float) -> float:
    u = clamp01(u)
    return u * u * (3 - 2 * u)


def ease_out(u: float) -> float:
    u = clamp01(u)
    return 1 - (1 - u) ** 3


def ease_in(u: float) -> float:
    u = clamp01(u)
    return u ** 3


def back(u: float, s: float = 1.7) -> float:
    u = clamp01(u) - 1
    return u * u * ((s + 1) * u + s) + 1


def elastic(u: float) -> float:
    u = clamp01(u)
    if u in (0.0, 1.0):
        return u
    return 2 ** (-10 * u) * math.sin((u * 10 - 0.75) * (2 * math.pi / 3)) + 1


def win(t: float, a: float, b: float) -> float:
    """Progreso 0..1 de t dentro de [a, b]."""
    return clamp01((t - a) / max(1e-6, b - a))


def lerp(a, b, u):
    return a + (b - a) * u


# ----------------------------------------------------------------------------
# Cámara
# ----------------------------------------------------------------------------
def shake_offset(t: float, amp: float, seed: int = 0) -> tuple[float, float]:
    if amp <= 0:
        return 0.0, 0.0
    return (amp * (math.sin(t * 61 + seed) * 0.6 + math.sin(t * 37 + seed * 2.1) * 0.4),
            amp * (math.sin(t * 53 + seed * 1.3) * 0.6 + math.sin(t * 29 + seed * 0.7) * 0.4))


def camera(ctx, w, h, cx, cy, zoom=1.0, rot=0.0, shake=(0.0, 0.0)):
    """Encuadra el punto (cx, cy) del mundo en el centro de la pantalla."""
    ctx.translate(w / 2 + shake[0], h / 2 + shake[1])
    ctx.rotate(math.radians(rot))
    ctx.scale(zoom, zoom)
    ctx.translate(-cx, -cy)


# ----------------------------------------------------------------------------
# Partículas
# ----------------------------------------------------------------------------
class Snow:
    def __init__(self, n=140, w=1920, h=1080, seed=1, speed=(50, 130), size=(2.0, 6.0),
                 color=(1, 1, 1), alpha=(0.5, 0.95), wind=25.0):
        r = random.Random(seed)
        self.w, self.h, self.color, self.wind = w, h, color, wind
        self.p = [(r.uniform(-50, w + 50), r.uniform(0, h), r.uniform(*speed), r.uniform(*size),
                   r.uniform(0.4, 1.6), r.uniform(0, 6.28), r.uniform(*alpha)) for _ in range(n)]

    def draw(self, ctx, t):
        for x0, y0, v, s, f, ph, a in self.p:
            y = (y0 + v * t) % (self.h + 40) - 20
            x = (x0 + self.wind * t + math.sin(t * f + ph) * 18) % (self.w + 100) - 50
            ctx.arc(x, y, s, 0, 2 * math.pi)
            ctx.set_source_rgba(*self.color, a)
            ctx.fill()


class Stars:
    def __init__(self, n=120, w=1920, h=600, seed=3):
        r = random.Random(seed)
        self.p = [(r.uniform(0, w), r.uniform(0, h), r.uniform(0.8, 2.4), r.uniform(1, 4),
                   r.uniform(0, 6.28)) for _ in range(n)]

    def draw(self, ctx, t):
        for x, y, s, f, ph in self.p:
            a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * f + ph))
            ctx.arc(x, y, s, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 0.95, a)
            ctx.fill()


class Dust:
    """Motas flotando (interiores, iglesia)."""
    def __init__(self, n=60, w=1920, h=1080, seed=5, color=(1, 0.9, 0.6)):
        r = random.Random(seed)
        self.color = color
        self.p = [(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 3), r.uniform(0.1, 0.4),
                   r.uniform(0, 6.28)) for _ in range(n)]

    def draw(self, ctx, t):
        for x, y, s, f, ph in self.p:
            xx = x + math.sin(t * f + ph) * 30
            yy = y + math.cos(t * f * 0.8 + ph) * 20 - t * 6
            ctx.arc(xx, yy % 1080, s, 0, 2 * math.pi)
            ctx.set_source_rgba(*self.color, 0.25 + 0.2 * math.sin(t * 2 + ph))
            ctx.fill()


# ----------------------------------------------------------------------------
# Dibujo
# ----------------------------------------------------------------------------
def glow(ctx, x, y, r, color, alpha=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *color, alpha)
    g.add_color_stop_rgba(1, *color, 0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


def vignette(ctx, w, h, alpha=0.35, color=(0, 0, 0)):
    g = cairo.RadialGradient(w / 2, h / 2, min(w, h) * 0.3, w / 2, h / 2, max(w, h) * 0.75)
    g.add_color_stop_rgba(0, *color, 0)
    g.add_color_stop_rgba(1, *color, alpha)
    ctx.set_source(g)
    ctx.paint()


def rounded(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def text_center(ctx, s, x, y, size, color=WHITE, font=FONT, bold=True, alpha=1.0,
                outline=0.0, outline_color=INK):
    check_texto(s)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(s)
    ctx.move_to(x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing)
    ctx.text_path(s)
    if outline > 0:
        ctx.set_source_rgba(*outline_color, alpha)
        ctx.set_line_width(outline)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    ctx.set_source_rgba(*color, alpha)
    ctx.fill()
    return e.width, e.height


def stamp(ctx, s, x, y, u, size=90, color=RED, rot=-7, sub=None):
    check_texto(s)
    """Sello que cae sobre la pantalla (u: 0..1 de su entrada)."""
    if u <= 0:
        return
    k = ease_out(u / 0.35) if u < 0.35 else 1.0
    sc = lerp(2.4, 1.0, k)
    a = clamp01(u / 0.15)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(rot))
    ctx.scale(sc, sc)
    ctx.select_font_face(FONT_D, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    e = ctx.text_extents(s)
    pw, ph = e.width + size * 0.6, size * 1.25 + (size * 0.5 if sub else 0)
    rounded(ctx, -pw / 2, -ph / 2, pw, ph, size * 0.12)
    ctx.set_source_rgba(*color, a)
    ctx.set_line_width(size * 0.08)
    ctx.stroke()
    text_center(ctx, s, 0, -(size * 0.25 if sub else 0), size, color, FONT_D, alpha=a)
    if sub:
        text_center(ctx, sub, 0, size * 0.48, size * 0.36, color, FONT, alpha=a)
    ctx.restore()


def chip(ctx, title, sub, x, y, u, w=620):
    """Etiqueta negra con subtítulo amarillo que entra deslizando."""
    if u <= 0:
        return
    k = back(u / 0.45) if u < 0.45 else 1.0
    a = clamp01(u / 0.2)
    ctx.save()
    ctx.translate(x + (1 - k) * -120, y)
    h = 130 if sub else 90
    rounded(ctx, 0, 0, w, h, 14)
    ctx.set_source_rgba(0.08, 0.08, 0.09, 0.9 * a)
    ctx.fill()
    ctx.rectangle(0, 0, 10, h)
    ctx.set_source_rgba(*RED, a)
    ctx.fill()
    text_center(ctx, title, w / 2 + 5, 48 if sub else h / 2, 50, WHITE, FONT_D, alpha=a)
    if sub:
        text_center(ctx, sub, w / 2 + 5, 98, 32, GOLD, FONT, bold=False, alpha=a)
    ctx.restore()


def pop_text(ctx, s, x, y, u, size=80, color=WHITE, outline=10.0, rot=0.0):
    check_texto(s)
    """Texto que aparece con rebote."""
    if u <= 0:
        return
    k = back(u / 0.4) if u < 0.4 else 1.0
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(rot))
    ctx.scale(k, k)
    text_center(ctx, s, 0, 0, size, color, FONT_D, outline=outline, alpha=clamp01(u / 0.1))
    ctx.restore()


def coin(ctx, x, y, r, spin):
    sx = max(0.15, abs(math.cos(spin)))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sx, 1)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.set_source_rgb(0.95, 0.74, 0.20)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.55, 0.38, 0.05)
    ctx.set_line_width(r * 0.18)
    ctx.stroke()
    ctx.arc(0, 0, r * 0.62, 0, 2 * math.pi)
    ctx.set_line_width(r * 0.1)
    ctx.stroke()
    ctx.restore()


def coins_arc(ctx, t, t0, src, dst, n=7, dur=0.9, height=220, r=16):
    """Monedas volando en parábola de src a dst."""
    for i in range(n):
        u = (t - t0 - i * 0.07) / dur
        if u <= 0 or u >= 1.15:
            continue
        u = min(1.0, u)
        x = lerp(src[0], dst[0], u) + (i - n / 2) * 6
        y = lerp(src[1], dst[1], u) - math.sin(math.pi * u) * height
        coin(ctx, x, y, r, t * 14 + i)


def heart(ctx, x, y, s, color=(0.95, 0.25, 0.35), alpha=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(0, 0.9)
    ctx.curve_to(-1.3, -0.1, -0.7, -1.1, 0, -0.45)
    ctx.curve_to(0.7, -1.1, 1.3, -0.1, 0, 0.9)
    ctx.close_path()
    ctx.restore()
    ctx.set_source_rgba(*color, alpha)
    ctx.fill()


def spotlight(ctx, x0, y0, x1, y1, width, alpha=0.25, color=(1, 0.97, 0.85)):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *color, alpha)
    g.add_color_stop_rgba(1, *color, alpha * 0.25)
    ctx.move_to(x0 + nx * 10, y0 + ny * 10)
    ctx.line_to(x1 + nx * width, y1 + ny * width)
    ctx.line_to(x1 - nx * width, y1 - ny * width)
    ctx.line_to(x0 - nx * 10, y0 - ny * 10)
    ctx.close_path()
    ctx.set_source(g)
    ctx.fill()


def cracks(ctx, cx, cy, u, seed=2, n=9, length=520, color=INK, width=5):
    """Grietas que se extienden desde (cx, cy)."""
    if u <= 0:
        return
    r = random.Random(seed)
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi)
        x, y = cx, cy
        ctx.move_to(x, y)
        L = length * r.uniform(0.5, 1.0) * ease_out(u)
        steps = 6
        for s in range(steps):
            a += r.uniform(-0.5, 0.5)
            x += math.cos(a) * L / steps
            y += math.sin(a) * L / steps
            ctx.line_to(x, y)
        ctx.set_source_rgb(*color)
        ctx.set_line_width(width)
        ctx.stroke()


def progress_circle(ctx, x, y, rx, ry, u, color=RED, width=10):
    """Círculo de rotulador que se dibuja (u 0..1)."""
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, -2.2, -2.2 + 2 * math.pi * 1.08 * ease(u))
    ctx.restore()
    ctx.set_source_rgb(*color)
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


# ----------------------------------------------------------------------------
# Transiciones (componen dos fotogramas ya renderizados)
# ----------------------------------------------------------------------------
def whip(ctx, a: cairo.ImageSurface, b: cairo.ImageSurface, u, w, direction=1):
    """Barrido rápido con desenfoque de movimiento."""
    k = ease(u)
    for surf, off in ((a, -k * w * direction), (b, (1 - k) * w * direction)):
        blur = math.sin(math.pi * k) * 90
        for i, f in enumerate((-1, -0.5, 0, 0.5, 1)):
            ctx.set_source_surface(surf, off + f * blur, 0)
            ctx.paint_with_alpha(0.2 if i != 2 else 0.45)


def zoom_through(ctx, a, b, u, w, h):
    """El plano A se acerca hasta desaparecer y aparece B desde lejos."""
    k = ease(u)
    surf, z = (a, 1 + k * 1.6) if k < 0.5 else (b, 1 + (1 - k) * 1.2)
    ctx.save()
    ctx.translate(w / 2, h / 2)
    ctx.scale(z, z)
    ctx.translate(-w / 2, -h / 2)
    ctx.set_source_surface(surf, 0, 0)
    ctx.paint()
    ctx.restore()
    flash(ctx, w, h, 0.85 * (1 - abs(k - 0.5) * 2) ** 2)


def flash(ctx, w, h, alpha, color=(1, 1, 1)):
    if alpha > 0:
        ctx.set_source_rgba(*color, alpha)
        ctx.rectangle(0, 0, w, h)
        ctx.fill()


def glitch(ctx, surf, t, strength, w, h, seed=0):
    """Franjas desplazadas + separación de color."""
    r = random.Random(int(t * 30) * 7 + seed)
    ctx.set_source_surface(surf, 0, 0)
    ctx.paint()
    if strength <= 0:
        return
    for _ in range(int(14 * strength) + 2):
        y = r.uniform(0, h)
        hh = r.uniform(6, 70) * strength
        dx = r.uniform(-120, 120) * strength
        ctx.save()
        ctx.rectangle(0, y, w, hh)
        ctx.clip()
        ctx.set_source_surface(surf, dx, 0)
        ctx.paint()
        ctx.restore()
    # separación de color: bandas rojas y cian desplazadas
    for col, dx in (((1, 0, 0.2), 12 * strength), ((0, 0.9, 1), -12 * strength)):
        ctx.save()
        ctx.set_operator(cairo.OPERATOR_SCREEN)
        ctx.set_source_surface(surf, dx, 0)
        ctx.paint_with_alpha(0.18 * strength)
        ctx.restore()
        ctx.set_source_rgba(*col, 0.08 * strength)
        ctx.rectangle(0, 0, w, h)
        ctx.fill()
