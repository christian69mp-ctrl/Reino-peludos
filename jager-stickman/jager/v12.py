"""Objetos y decorados del vídeo 12 (Las 10 modas más peligrosas de la historia)."""
from __future__ import annotations

import math
import random

from .fondos import _grad, _outline, lerp_col
from .fx import GOLD, RED, glow, rounded, text_center

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
WOOD = (0.62, 0.44, 0.28)
WOOD_D = (0.42, 0.28, 0.16)
ARSENIC = (0.35, 0.78, 0.35)
RADIUM = (0.55, 1.0, 0.45)


def _o(ctx, w=3.0):
    ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# Personajes y prendas
# =============================================================================
def poulaines(ctx, jp, length=1.0, chain=True, col=(0.55, 0.15, 0.15)):
    """Zapatos de punta larguísima sobre los pies de Jager (punta hacia la derecha)."""
    from .rig import world_joints
    jj = world_joints(jp)
    k = jp.scale / 1.9
    for sd in ("l", "r"):
        ax, ay = jj[f"ankle_{sd}"]
        tip = ax + (90 + 260 * length) * k
        ctx.move_to(ax - 22 * k, ay + 18 * k); ctx.curve_to(ax + 40 * k, ay - 10 * k, tip - 60 * k, ay + 6 * k, tip, ay - 30 * k * length)
        ctx.curve_to(tip - 40 * k, ay + 26 * k, ax + 30 * k, ay + 34 * k, ax - 22 * k, ay + 30 * k); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
        if chain:
            kx, ky = jj[f"knee_{sd}"]
            ctx.move_to(tip, ay - 30 * k * length); ctx.curve_to(tip - 20 * k, ky + 40 * k, kx + 60 * k, ky + 20 * k, kx + 8 * k, ky)
            ctx.set_source_rgb(*GOLD); ctx.set_line_width(4); ctx.set_dash([6, 5]); ctx.stroke(); ctx.set_dash([])


def pouf(ctx, x, y, s=1.0, lt=0.0, ship=True, bugs=0.0):
    """Peinado gigante del s. XVIII (y,x = coronilla)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 0); ctx.curve_to(-110, -150, -90, -330, 0, -380); ctx.curve_to(90, -330, 110, -150, 70, 0); ctx.close_path()
    ctx.set_source_rgb(0.96, 0.95, 0.92); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(7):
        ctx.arc(-50 + (k % 3) * 50, -60 - k * 42, 26, math.pi, 2 * math.pi); ctx.set_source_rgba(0.8, 0.8, 0.82, 0.8); ctx.set_line_width(3); ctx.stroke()
    for k, (fx, fy, c) in enumerate(((-60, -180, (0.95, 0.5, 0.6)), (50, -120, (0.6, 0.75, 0.95)), (-30, -280, (0.95, 0.85, 0.4)))):
        ctx.arc(fx, fy, 18, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill_preserve(); _o(ctx, 2)
    ctx.move_to(40, -260); ctx.curve_to(120, -330, 100, -420, 70, -440); ctx.set_source_rgb(0.95, 0.4, 0.5); ctx.set_line_width(8); ctx.stroke()
    if ship:
        ctx.save(); ctx.translate(0, -390 + 4 * math.sin(lt * 2))
        ctx.move_to(-60, 0); ctx.line_to(60, 0); ctx.line_to(45, 22); ctx.line_to(-45, 22); ctx.close_path()
        ctx.set_source_rgb(*WOOD_D); ctx.fill_preserve(); _o(ctx, 2)
        ctx.move_to(0, 0); ctx.line_to(0, -80); _o(ctx, 3)
        ctx.move_to(4, -74); ctx.line_to(44, -40); ctx.line_to(4, -14); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 2)
        ctx.restore()
    if bugs > 0:
        rnd = random.Random(3)
        for _ in range(int(14 * bugs)):
            bx, by = rnd.uniform(-70, 70), rnd.uniform(-330, -20)
            ctx.arc(bx + 3 * math.sin(lt * 9 + bx), by, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def lady(ctx, x, ground, lt=0.0, s=1.5, facing=0, expr="feliz", name=None, dress=(0.75, 0.25, 0.35), width=1.0,
         hoop=False, pouf_hair=False, white_face=False, ruff=False, hair=(0.6, 0.35, 0.18)):
    """Dama con vestido (ancho variable: crinolina)."""
    from .extras import draw_extra
    from .poses import pose as _pose
    from .rig import Pose, world_joints
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr)
    if name:
        p = _pose(name, p, expr=expr)
    draw_extra(ctx, p, "basico")
    jj = world_joints(p)
    nx, ny = jj["neck"]
    k = s / 1.9
    hw = (120 + 260 * (width - 1)) * k
    top = ny + 30 * k
    ctx.move_to(nx - 40 * k, top); ctx.line_to(nx + 40 * k, top)
    ctx.curve_to(nx + 50 * k, top + 120 * k, nx + hw * 0.7, ground - 120 * k, nx + hw, ground - 10 * k)
    ctx.line_to(nx - hw, ground - 10 * k)
    ctx.curve_to(nx - hw * 0.7, ground - 120 * k, nx - 50 * k, top + 120 * k, nx - 40 * k, top); ctx.close_path()
    ctx.set_source_rgb(*dress); ctx.fill_preserve(); _o(ctx, 3)
    if hoop:
        for i in range(4):
            yy = top + 140 * k + i * (ground - top - 150 * k) / 3
            ww = lerp_col((50 * k, 0, 0), (hw, 0, 0), i / 3)[0]
            ctx.move_to(nx - ww, yy); ctx.curve_to(nx - ww * 0.5, yy + 16 * k, nx + ww * 0.5, yy + 16 * k, nx + ww, yy)
            ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    for sd in ("l", "r"):
        ctx.move_to(*jj[f"shoulder_{sd}"]); ctx.line_to(*jj[f"elbow_{sd}"]); ctx.line_to(*jj[f"hand_{sd}"])
        ctx.set_source_rgb(*INK); ctx.set_line_width(9 * s); ctx.set_line_cap(1); ctx.stroke()
    hx, hy = jj["head"]
    r = 40 * s
    if white_face:
        ctx.arc(hx, hy, r * 0.92, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        for sgn in (-1, 1):
            ctx.arc(hx + sgn * r * 0.45, hy + r * 0.25, r * 0.14, 0, 2 * math.pi); ctx.set_source_rgba(0.95, 0.4, 0.45, 0.8); ctx.fill()
    if ruff:
        for i in range(14):
            a = i * math.pi / 7
            ctx.arc(hx + math.cos(a) * r * 0.55, hy + r * 1.05 + math.sin(a) * r * 0.25, r * 0.28, 0, 2 * math.pi)
            ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 1.5)
    if pouf_hair:
        pouf(ctx, hx, hy - r * 0.6, s * 0.55, lt)
    else:
        ctx.arc(hx, hy - r * 0.25, r * 0.95, math.pi * 1.05, math.pi * 1.95); ctx.set_source_rgb(*hair); ctx.fill_preserve(); _o(ctx, 2.5)
        ctx.arc(hx, hy - r * 1.05, r * 0.35, 0, 2 * math.pi); ctx.set_source_rgb(*hair); ctx.fill_preserve(); _o(ctx, 2.5)
    return p


def corset(ctx, x, y, s=1.0, tight=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 120 - 40 * tight
    ctx.move_to(-110, -180); ctx.curve_to(-w, -60, -w, 40, -110, 160); ctx.line_to(110, 160); ctx.curve_to(w, 40, w, -60, 110, -180)
    ctx.close_path(); ctx.set_source_rgb(0.96, 0.92, 0.85); ctx.fill_preserve(); _o(ctx, 4)
    for xx in (-60, -20, 20, 60):
        ctx.move_to(xx, -175); ctx.line_to(xx * (w / 120), 0); ctx.line_to(xx, 155); ctx.set_source_rgba(0.6, 0.5, 0.4, 0.8); ctx.set_line_width(3); ctx.stroke()
    for k in range(7):
        yy = -150 + k * 45
        ctx.move_to(-8, yy); ctx.line_to(8, yy + 22); ctx.move_to(8, yy); ctx.line_to(-8, yy + 22)
        ctx.set_source_rgb(0.85, 0.2, 0.3); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def ribcage(ctx, x, y, s=1.0, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -160); ctx.line_to(0, 140); ctx.set_source_rgb(0.95, 0.93, 0.86); ctx.set_line_width(14); ctx.stroke()
    for i in range(8):
        yy = -140 + i * 34
        w = 130 - i * 4 - squeeze * max(0, i - 3) * 18
        for sgn in (-1, 1):
            ctx.move_to(0, yy); ctx.curve_to(sgn * w * 0.8, yy - 20, sgn * w, yy + 20, sgn * w * 0.7, yy + 50)
            ctx.set_source_rgb(0.95, 0.93, 0.86); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def belladonna(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -220); ctx.set_source_rgb(0.25, 0.5, 0.25); ctx.set_line_width(10); ctx.stroke()
    for k in range(5):
        a = -0.9 + k * 0.45
        ctx.save(); ctx.translate(0, -60 - k * 35); ctx.rotate(a)
        _ell(ctx, 60, 0, 60, 22); ctx.set_source_rgb(0.30, 0.6, 0.30); ctx.fill_preserve(); _o(ctx, 2); ctx.restore()
    for k, (bx, by) in enumerate(((-40, -230), (30, -250), (50, -200))):
        ctx.arc(bx, by, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.12, 0.08, 0.12); ctx.fill_preserve(); _o(ctx, 2)
        ctx.arc(bx - 5, by - 5, 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    ctx.restore()


def big_eye(ctx, x, y, s=1.0, pupil=0.3, blur=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, 0); ctx.curve_to(-100, -120, 100, -120, 200, 0); ctx.curve_to(100, 120, -100, 120, -200, 0); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.set_source_rgb(0.35, 0.55, 0.35); ctx.fill()
    ctx.arc(0, 0, 80 * pupil, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(-25, -25, 14, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.restore()
    if blur > 0:
        for k in range(3):
            ctx.arc(x + (k - 1) * 10 * blur, y, 200 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.08 * blur); ctx.fill()


def ceruse_jar(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -70, -50, 140, 110, 20); ctx.set_source_rgb(0.85, 0.82, 0.75); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -50, 70, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "Pb", 0, 20, 44, (0.35, 0.35, 0.40), "Inter Display", outline=0)
    ctx.restore()


def crinoline_cage(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    for i in range(6):
        yy = -40 - i * 60
        w = 240 - i * 36
        _ell(ctx, 0, yy, w, 24); ctx.set_source_rgb(0.55, 0.55, 0.60); ctx.set_line_width(6); ctx.stroke()
    for a in (-1, -0.4, 0.4, 1):
        ctx.move_to(a * 240, -40); ctx.line_to(a * 60, -340); ctx.set_source_rgb(0.65, 0.6, 0.5); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def candle(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -14, -80, 28, 80, 4); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve(); _o(ctx, 2)
    f = 1 + 0.1 * math.sin(lt * 15)
    ctx.move_to(0, -80); ctx.curve_to(-14 * f, -100, -4, -125 * f, 0, -135 * f); ctx.curve_to(4, -125 * f, 14 * f, -100, 0, -80)
    ctx.set_source_rgb(1, 0.75, 0.2); ctx.fill()
    ctx.restore()
    glow(ctx, x, y - 110 * s, 160 * s, (1, 0.8, 0.4), 0.4)


def top_hat(ctx, x, y, s=1.0, col=(0.15, 0.15, 0.18)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 110, 22); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    rounded(ctx, -70, -170, 140, 170, 10); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(-70, -40, 140, 22); ctx.set_source_rgb(0.6, 0.15, 0.15); ctx.fill()
    ctx.restore()


def mercury_drops(ctx, x, y, lt=0.0, n=6):
    for k in range(n):
        u = (lt * 0.6 + k / n) % 1
        bx = x + (k - n / 2) * 40
        _ell(ctx, bx, y + 120 * u, 12, 9); ctx.set_source_rgba(0.80, 0.82, 0.88, 1 - u); ctx.fill_preserve()
        ctx.set_source_rgba(0.3, 0.3, 0.35, 1 - u); ctx.set_line_width(2); ctx.stroke()


def fluoroscope(ctx, x, ground, s=1.0, on=0.0, lt=0.0):
    """Máquina de rayos X de zapatería (años 20-50)."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    rounded(ctx, -130, -520, 260, 520, 14); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _o(ctx, 4)
    rounded(ctx, -110, -500, 220, 60, 10); ctx.set_source_rgb(*WOOD_D); ctx.fill()
    for sx in (-50, 50):
        ctx.arc(sx, -470, 22, 0, 2 * math.pi); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.fill()
    rounded(ctx, -90, -360, 180, 120, 10); ctx.set_source_rgb(0.15, 0.2, 0.15); ctx.fill_preserve(); _o(ctx, 3)
    if on > 0:
        ctx.save(); ctx.translate(0, -300)
        for i in range(5):
            ctx.move_to(-50 + i * 22, 40); ctx.line_to(-46 + i * 22, -30 + abs(i - 2) * 10)
            ctx.set_source_rgba(0.6, 1.0, 0.6, on); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
        glow(ctx, 0, -300, 160, (0.5, 1, 0.5), 0.4 * on)
    rounded(ctx, -100, -150, 200, 110, 10); ctx.set_source_rgb(0.08, 0.08, 0.08); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, "X-RAY", 0, -190, 30, GOLD, "Inter Display", outline=0)
    ctx.restore()
    if on > 0:
        for k in range(4):
            u = (lt * 0.8 + k / 4) % 1
            ctx.arc(x, ground - 90 * s, 60 * s + 300 * u * s, 0, 2 * math.pi)
            ctx.set_source_rgba(0.5, 1.0, 0.5, 0.35 * (1 - u) * on); ctx.set_line_width(4); ctx.stroke()


def radiation_icon(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.1); ctx.fill_preserve(); _o(ctx, 5)
    for k in range(3):
        a = k * 2 * math.pi / 3 - math.pi / 2
        ctx.move_to(0, 0); ctx.arc(0, 0, 80, a - 0.5, a + 0.5); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.1); ctx.fill()
    ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def skull(ctx, x, y, s=1.0, col=(1, 1, 1)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -10, 60, math.pi, 2 * math.pi); ctx.line_to(50, 30); ctx.line_to(30, 50); ctx.line_to(-30, 50); ctx.line_to(-50, 30)
    ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    for sgn in (-1, 1):
        ctx.arc(sgn * 24, 0, 15, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(0, 16); ctx.line_to(-8, 30); ctx.line_to(8, 30); ctx.close_path(); ctx.fill()
    ctx.restore()


def wallpaper(ctx, x0, y0, x1, y1, col=ARSENIC, lt=0.0):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*col); ctx.fill()
    for yy in range(int(y0) + 40, int(y1), 120):
        for xx in range(int(x0) + 40 + (60 if (yy // 120) % 2 else 0), int(x1), 120):
            for k in range(4):
                a = k * math.pi / 2
                _ell(ctx, xx + math.cos(a) * 16, yy + math.sin(a) * 16, 12, 6)
                ctx.set_source_rgba(*lerp_col(col, (1, 1, 1), 0.35), 0.9); ctx.fill()


def watch_dial(ctx, x, y, s=1.0, glow_u=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill_preserve(); _o(ctx, 6)
    for k in range(12):
        a = k * math.pi / 6 - math.pi / 2
        text_center(ctx, str(k if k else 12), math.cos(a) * 110, math.sin(a) * 110 + 14, 34,
                    lerp_col((0.8, 0.8, 0.8), RADIUM, glow_u), "Inter Display", outline=0)
    ctx.move_to(0, 0); ctx.line_to(0, -80); ctx.move_to(0, 0); ctx.line_to(55, 20); ctx.set_source_rgb(*lerp_col((0.8, 0.8, 0.8), RADIUM, glow_u))
    ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    if glow_u > 0:
        glow(ctx, x, y, 260 * s, RADIUM, 0.35 * glow_u)


def radium_jar(ctx, x, y, s=1.0, label="CREMA", lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -70, -60, 140, 120, 20); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill_preserve(); _o(ctx, 3)
    _ell(ctx, 0, -60, 70, 16); ctx.set_source_rgb(*RADIUM); ctx.fill_preserve(); _o(ctx, 3)
    text_center(ctx, label, 0, 0, 24, INK, "Inter Display", outline=0)
    text_center(ctx, "RADIO", 0, 36, 28, (0.2, 0.6, 0.2), "Inter Display", outline=0)
    ctx.restore()
    glow(ctx, x, y - 60 * s, 140 * s * (1 + 0.1 * math.sin(lt * 4)), RADIUM, 0.5)


# =============================================================================
# Fondos
# =============================================================================
def salon_medieval(ctx, lt):
    _grad(ctx, (0.62, 0.55, 0.48), (0.50, 0.44, 0.38), 0, 880)
    for yy in range(0, 880, 70):
        for xx in range(0, W, 140):
            ctx.rectangle(xx + (70 if (yy // 70) % 2 else 0), yy, 136, 66); ctx.set_source_rgba(0, 0, 0, 0.06); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.45, 0.32, 0.22); ctx.fill()
    for x in (420, 1500):
        rounded(ctx, x - 100, 120, 200, 380, 10); ctx.set_source_rgb(0.55, 0.12, 0.15); ctx.fill_preserve(); _outline(ctx, 4)
        ctx.arc(x, 260, 50, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()


def versalles(ctx, lt):
    _grad(ctx, (0.96, 0.90, 0.80), (0.88, 0.80, 0.68), 0, 880)
    for x in range(80, W, 320):
        rounded(ctx, x, 120, 200, 600, 100); ctx.set_source_rgba(0.75, 0.85, 0.95, 0.6); ctx.fill_preserve()
        ctx.set_source_rgb(*GOLD); ctx.set_line_width(10); ctx.stroke()
    for x in (480, 1440):
        ctx.arc(x, 60, 60, 0, math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
        glow(ctx, x, 90, 260, (1, 0.95, 0.7), 0.35)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.60, 0.42, 0.28); ctx.fill()
    for x in range(0, W, 100):
        ctx.move_to(x, 880); ctx.line_to(x + 60, H); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(4); ctx.stroke()


def palazzo(ctx, lt):
    """Italia renacentista."""
    _grad(ctx, (0.75, 0.85, 0.95), (0.95, 0.90, 0.80), 0, 700)
    ctx.rectangle(0, 620, W, 260); ctx.set_source_rgb(0.90, 0.80, 0.66); ctx.fill()
    ctx.move_to(0, 620); ctx.line_to(W, 620); _outline(ctx, 3)
    for x in (100, 1500):
        ctx.rectangle(x, 160, 320, 720); ctx.set_source_rgb(0.92, 0.78, 0.60); ctx.fill_preserve(); _outline(ctx, 3)
        for yy in (240, 480):
            ctx.move_to(x + 60, yy + 140); ctx.line_to(x + 60, yy + 40); ctx.arc(x + 160, yy + 40, 100, math.pi, 2 * math.pi)
            ctx.line_to(x + 260, yy + 140); ctx.close_path(); ctx.set_source_rgb(0.4, 0.55, 0.7); ctx.fill_preserve(); _outline(ctx, 3)
    for x in range(480, 1440, 160):
        ctx.rectangle(x, 640, 40, 240); ctx.set_source_rgb(0.96, 0.93, 0.86); ctx.fill_preserve(); _outline(ctx, 2)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.85, 0.72, 0.55); ctx.fill()


def salon_victoriano(ctx, lt, fire_on=True):
    _grad(ctx, (0.55, 0.25, 0.28), (0.42, 0.18, 0.22), 0, 880)
    for x in range(0, W, 60):
        ctx.move_to(x, 0); ctx.line_to(x, 880); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(20); ctx.stroke()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.40, 0.25, 0.18); ctx.fill()
    rounded(ctx, 1450, 520, 360, 360, 10); ctx.set_source_rgb(0.30, 0.28, 0.30); ctx.fill_preserve(); _outline(ctx, 4)
    rounded(ctx, 1400, 490, 460, 40, 6); ctx.set_source_rgb(0.85, 0.82, 0.75); ctx.fill_preserve(); _outline(ctx, 3)
    rounded(ctx, 1520, 620, 220, 260, 80); ctx.set_source_rgb(0.08, 0.06, 0.05); ctx.fill()
    if fire_on:
        from .props import fire
        fire(ctx, 1630, 860, 140, 160, lt)
        glow(ctx, 1630, 800, 420, (1, 0.6, 0.3), 0.3)


def zapateria(ctx, lt):
    """Zapatería de los años 50."""
    _grad(ctx, (0.95, 0.88, 0.75), (0.88, 0.80, 0.66), 0, 880)
    for k in range(4):
        ctx.rectangle(1100, 160 + k * 160, 740, 16); ctx.set_source_rgb(*WOOD); ctx.fill()
        for j in range(5):
            x = 1150 + j * 140
            ctx.move_to(x, 156 + k * 160); ctx.curve_to(x + 10, 110 + k * 160, x + 80, 120 + k * 160, x + 100, 156 + k * 160)
            ctx.close_path(); ctx.set_source_rgb(*((0.6, 0.2, 0.2), (0.2, 0.3, 0.6), (0.3, 0.2, 0.1))[(j + k) % 3]); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.55, 0.25, 0.25); ctx.fill()
    for x in range(0, W, 80):
        for y in range(880, H, 80):
            if (x // 80 + y // 80) % 2:
                ctx.rectangle(x, y, 80, 80); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()


def sombrereria(ctx, lt):
    _grad(ctx, (0.55, 0.50, 0.45), (0.42, 0.38, 0.34), 0, 880)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.35, 0.28, 0.22); ctx.fill()
    for k in range(6):
        top_hat(ctx, 200 + k * 300, 300, 0.7, ((0.15, 0.15, 0.18), (0.45, 0.30, 0.18), (0.25, 0.25, 0.3))[k % 3])
    rounded(ctx, 700, 640, 900, 40, 8); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)
    for k in range(5):
        u = (lt * 0.3 + k / 5) % 1
        _ell(ctx, 900 + k * 120, 600 - 300 * u, 60 + 60 * u, 30 + 20 * u); ctx.set_source_rgba(0.85, 0.85, 0.9, 0.35 * (1 - u)); ctx.fill()


def cuarto_verde(ctx, lt):
    wallpaper(ctx, 0, 0, W, 880, ARSENIC, lt)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.40, 0.28, 0.18); ctx.fill()
    rounded(ctx, 1400, 200, 300, 380, 10); ctx.set_source_rgb(0.75, 0.88, 0.98); ctx.fill_preserve()
    ctx.set_source_rgb(*WOOD_D); ctx.set_line_width(16); ctx.stroke()


def fabrica_relojes(ctx, lt, dark=0.0):
    _grad(ctx, (0.85, 0.82, 0.75), (0.72, 0.68, 0.60), 0, 880)
    for x in range(100, W, 400):
        rounded(ctx, x, 100, 260, 340, 8); ctx.set_source_rgb(0.75, 0.85, 0.92); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.rectangle(0, 880, W, 200); ctx.set_source_rgb(0.45, 0.40, 0.35); ctx.fill()
    for x in (300, 1100):
        rounded(ctx, x, 680, 700, 30, 6); ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); _outline(ctx, 3)
        for lx in (x + 20, x + 660):
            ctx.rectangle(lx, 710, 20, 170); ctx.set_source_rgb(*WOOD_D); ctx.fill()
    if dark > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.06, 0.85 * dark); ctx.paint()
