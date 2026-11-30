"""Utilidades compartidas por los bloques del vídeo 4 (serie «¿Sobrevivirías…?»)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import ARM_L, ARM_R, ARMS, S, Scene, hop, kid, main  # noqa: E402,F401
from jager import montaje as M  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager.fx import lerp, win  # noqa: E402

M.MUSIC = "danza_medieval"


def hud(ctx, lt, hour, life, life_to=None, t0=0.0, t1=0.6):
    """Reloj (arriba izquierda) + barra de vida (abajo izquierda). Sello de la serie."""
    V.clock_chip(ctx, 190, 80, hour, 1.0)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V.life_bar(ctx, 110, 990, 380, v)


def peasant(ctx, x, ground, lt, s=1.4, facing=1, expr="neutral", name=None, kind="harapos", **kw):
    from jager import Pose, pose
    from jager.extras import draw_extra
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr, **kw)
    if name:
        p = pose(name, p, expr=expr)
    draw_extra(ctx, p, kind)
    return p


def flies(ctx, x, y, lt, n=5, r=60):
    for k in range(n):
        a = lt * (3 + k) + k * 1.3
        px, py = x + math.cos(a) * r * (0.6 + 0.4 * math.sin(k)), y + math.sin(a * 1.3) * r * 0.5
        ctx.arc(px, py, 5, 0, 2 * math.pi); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.fill()
        ctx.arc(px - 4, py - 5, 4, 0, 2 * math.pi); ctx.arc(px + 4, py - 5, 4, 0, 2 * math.pi)
        ctx.set_source_rgba(0.8, 0.9, 1, 0.7); ctx.fill()


def stink(ctx, x, y, lt, n=3, col=(0.45, 0.65, 0.25)):
    for k in range(n):
        u = (lt * 0.7 + k / n) % 1
        sx = x + (k - 1) * 40
        ctx.move_to(sx, y - 120 * u)
        ctx.curve_to(sx - 20, y - 20 - 120 * u, sx + 20, y - 40 - 120 * u, sx, y - 60 - 120 * u)
        ctx.set_source_rgba(*col, 0.8 * (1 - u)); ctx.set_line_width(6); ctx.stroke()


def check(ctx, x, y, s, u, ok=True):
    if u <= 0:
        return
    from jager.fx import back
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.set_source_rgb(*((0.3, 0.8, 0.4) if ok else (0.85, 0.2, 0.2))); ctx.fill()
    if ok:
        ctx.move_to(-18, 0); ctx.line_to(-4, 16); ctx.line_to(20, -14)
    else:
        ctx.move_to(-15, -15); ctx.line_to(15, 15); ctx.move_to(15, -15); ctx.line_to(-15, 15)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
