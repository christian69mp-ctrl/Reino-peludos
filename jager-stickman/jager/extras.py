"""Personajes secundarios (puritano, marineros, Papá Noel…).

Usan el mismo esqueleto y las mismas poses que Jager (jager.rig.skeleton),
pero con un dibujo más sencillo y su propio vestuario, para que Jager sea
siempre el protagonista reconocible."""
from __future__ import annotations

import math

import cairo

from .rig import HEAD_R, LINE, SOLE_H, Pose, _origin, skeleton

INK = (0.10, 0.10, 0.11)


def _stroke(ctx, color=INK, w=LINE):
    ctx.set_source_rgb(*color)
    ctx.set_line_width(w)
    ctx.stroke()


def draw_extra(ctx: cairo.Context, p: Pose, kind: str = "basico", body=INK, ghost=False,
               fat: float = 1.0):
    """Dibuja un personaje secundario. kind: basico, puritano, marinero,
    marinero2, santa, esqueleto."""
    j = skeleton(p)
    ctx.save()
    ctx.translate(p.x, _origin(p, j))
    ctx.scale(p.scale, p.scale)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    col = (0.92, 0.92, 0.95) if kind == "esqueleto" else body

    # piernas y pies
    for s, sgn in (("l", -1), ("r", 1)):
        ctx.move_to(*j[f"hip_{s}"]); ctx.line_to(*j[f"knee_{s}"]); ctx.line_to(*j[f"ankle_{s}"])
        _stroke(ctx, col)
        ax, ay = j[f"ankle_{s}"]
        fd = p.facing if p.facing in (1, -1) else sgn
        ctx.move_to(ax, ay + SOLE_H * 0.6); ctx.line_to(ax + fd * 16, ay + SOLE_H * 0.6)
        _stroke(ctx, (0.15, 0.1, 0.07) if kind in ("puritano", "santa") else col, LINE * 1.2)

    # cuerpo / ropa
    ctx.save()
    ctx.rotate(math.radians(p.torso))
    if kind == "puritano":
        _coat(ctx, (0.12, 0.12, 0.14))
        ctx.move_to(-16, -95); ctx.line_to(0, -82); ctx.line_to(16, -95); ctx.close_path()
        ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill()
    elif kind in ("marinero", "marinero2"):
        _coat(ctx, (0.96, 0.96, 0.96), short=True)
        for k in range(5):
            y = -88 + k * 15
            ctx.move_to(-24, y); ctx.line_to(24, y)
            _stroke(ctx, (0.15, 0.25, 0.55) if kind == "marinero" else (0.6, 0.12, 0.12), 5)
    elif kind == "santa":
        ctx.save(); ctx.scale(fat, 1)
        _coat(ctx, (0.80, 0.10, 0.12), fat=True)
        ctx.restore()
        ctx.rectangle(-34, -36, 68, 10); ctx.set_source_rgb(0.12, 0.08, 0.05); ctx.fill()
        ctx.rectangle(-7, -38, 14, 14); ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.fill()
        ctx.rectangle(-4, -95, 8, 58); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif kind == "abuela":
        _coat(ctx, (0.55, 0.30, 0.40))
        ctx.move_to(-28, -92); ctx.line_to(28, -92); ctx.line_to(0, -55); ctx.close_path()
        ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill()
    elif kind in ("herrero", "inventor"):
        _coat(ctx, (0.96, 0.96, 0.94) if kind == "inventor" else (0.45, 0.30, 0.18))
    elif kind == "empleado":
        _coat(ctx, (0.30, 0.34, 0.45))
        ctx.move_to(0, -92); ctx.line_to(-6, -70); ctx.line_to(0, -50); ctx.line_to(6, -70); ctx.close_path()
        ctx.set_source_rgb(0.80, 0.15, 0.15); ctx.fill()
    elif kind in ("pintor", "nast"):
        _coat(ctx, (0.92, 0.88, 0.80) if kind == "pintor" else (0.18, 0.16, 0.15))
        if kind == "nast":
            ctx.move_to(-12, -92); ctx.line_to(12, -84); ctx.line_to(12, -92); ctx.line_to(-12, -84)
            ctx.close_path(); ctx.set_source_rgb(0.75, 0.12, 0.12); ctx.fill()
    elif kind == "esqueleto":
        for k in range(4):
            y = -80 + k * 13
            ctx.move_to(-20, y); ctx.curve_to(-8, y + 6, 8, y + 6, 20, y)
            _stroke(ctx, col, 5)
        ctx.move_to(0, -95); ctx.line_to(0, 0); _stroke(ctx, col, 7)
    else:
        ctx.move_to(0, 0); ctx.line_to(0, -95); _stroke(ctx, col)
    ctx.restore()

    # brazos
    for s in ("l", "r"):
        ctx.move_to(*j[f"shoulder_{s}"]); ctx.line_to(*j[f"elbow_{s}"]); ctx.line_to(*j[f"hand_{s}"])
        _stroke(ctx, col)
        hx, hy = j[f"hand_{s}"]
        ctx.arc(hx, hy, 7, 0, 2 * math.pi)
        ctx.set_source_rgb(*((1, 1, 1) if kind == "santa" else col))
        ctx.fill()

    # cabeza
    hx, hy = j["head"]
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(math.radians(p.torso + p.head))
    _head(ctx, p, kind)
    ctx.restore()
    ctx.restore()
    return j


def _coat(ctx, color, short=False, fat=False):
    w = 34 if fat else 26
    ctx.move_to(-12, -97)
    ctx.curve_to(-22, -95, -28, -90, -30, -84)
    ctx.line_to(-w, -40 if fat else -60)
    ctx.line_to(-w + 2, -2 if not short else -8)
    ctx.curve_to(-10, 4, 10, 4, w - 2, -2 if not short else -8)
    ctx.line_to(w, -40 if fat else -60)
    ctx.line_to(30, -84)
    ctx.curve_to(28, -90, 22, -95, 12, -97)
    ctx.close_path()
    ctx.set_source_rgb(*color)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(2.6)
    ctx.stroke()


def _head(ctx, p: Pose, kind):
    R = HEAD_R
    skin = (0.92, 0.92, 0.95) if kind == "esqueleto" else (1, 1, 1)
    ctx.arc(0, 0, R, 0, 2 * math.pi)
    ctx.set_source_rgb(*skin)
    ctx.fill_preserve()
    _stroke(ctx, INK, LINE * (0.6 if kind == "esqueleto" else 1))
    side = 0.3 * p.facing if p.facing in (1, -1) else 0.0
    fx = (side + p.look_x * 0.1) * R
    if kind == "esqueleto":
        for sx in (-0.33, 0.33):
            ctx.arc(sx * R + fx, -0.02 * R, 0.2 * R, 0, 2 * math.pi)
            ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(fx - 0.06 * R, 0.25 * R); ctx.line_to(fx, 0.15 * R); ctx.line_to(fx + 0.06 * R, 0.25 * R)
        ctx.close_path(); ctx.fill()
        for k in range(5):
            x = fx + (-0.3 + k * 0.15) * R
            ctx.move_to(x, 0.45 * R); ctx.line_to(x, 0.6 * R)
            _stroke(ctx, INK, 2.5)
        return
    # ojos y boca sencillos
    angry = p.expr in ("enfadado", "gritando", "jarras")
    for i, sx in enumerate((-0.3, 0.3)):
        ctx.arc(sx * R + fx, 0.02 * R, 0.09 * R, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK); ctx.fill()
        if angry:
            d = 1 if i == 0 else -1
            ctx.move_to(sx * R + fx - 0.14 * R, -0.28 * R - d * 0.05 * R)
            ctx.line_to(sx * R + fx + 0.14 * R, -0.28 * R + d * 0.05 * R)
            _stroke(ctx, INK, 4)
    if kind != "santa" and p.expr in ("sorprendido", "asustado", "gritando"):
        ctx.save(); ctx.translate(fx, 0.45 * R); ctx.scale(0.12 * R, 0.16 * R)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*INK); ctx.fill()
    elif kind != "santa" and p.expr in ("feliz", "picaro"):
        ctx.move_to(fx - 0.26 * R, 0.30 * R); ctx.line_to(fx + 0.26 * R, 0.30 * R)
        ctx.curve_to(fx + 0.22 * R, 0.66 * R, fx - 0.22 * R, 0.66 * R, fx - 0.26 * R, 0.30 * R)
        ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    elif kind != "santa":
        ctx.move_to(fx - 0.18 * R, 0.42 * R)
        if angry:
            ctx.curve_to(fx - 0.05 * R, 0.30 * R, fx + 0.05 * R, 0.30 * R, fx + 0.18 * R, 0.42 * R)
        else:
            ctx.curve_to(fx - 0.05 * R, 0.52 * R, fx + 0.05 * R, 0.52 * R, fx + 0.18 * R, 0.42 * R)
        _stroke(ctx, INK, 4)

    if kind == "puritano":
        # sombrero alto con hebilla
        ctx.move_to(-0.62 * R, -0.62 * R); ctx.line_to(-0.48 * R, -1.75 * R)
        ctx.line_to(0.48 * R, -1.75 * R); ctx.line_to(0.62 * R, -0.62 * R); ctx.close_path()
        ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()
        ctx.rectangle(-1.1 * R, -0.72 * R, 2.2 * R, 0.16 * R); ctx.fill()
        ctx.rectangle(-0.58 * R, -0.95 * R, 1.16 * R, 0.18 * R)
        ctx.set_source_rgb(0.35, 0.25, 0.12); ctx.fill()
        ctx.rectangle(-0.16 * R, -1.0 * R, 0.32 * R, 0.28 * R)
        ctx.set_source_rgb(0.95, 0.80, 0.30); ctx.set_line_width(4); ctx.stroke()
    elif kind in ("marinero", "marinero2"):
        ctx.arc(0, -0.25 * R, R * 1.02, math.pi * 1.05, math.pi * 1.95)
        ctx.close_path()
        ctx.set_source_rgb(*((0.75, 0.15, 0.15) if kind == "marinero" else (0.15, 0.25, 0.5)))
        ctx.fill()
        ctx.move_to(0.6 * R, -0.85 * R); ctx.line_to(1.2 * R, -0.65 * R)
        _stroke(ctx, (0.75, 0.15, 0.15) if kind == "marinero" else (0.15, 0.25, 0.5), 7)
    elif kind == "pintor":
        ctx.save(); ctx.translate(-0.1 * R, -0.78 * R); ctx.rotate(-0.25); ctx.scale(1.05 * R, 0.32 * R)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.15, 0.15, 0.35); ctx.fill()
        ctx.arc(-0.1 * R, -1.08 * R, 0.1 * R, 0, 2 * math.pi); ctx.fill()
        ctx.move_to(fx - 0.3 * R, 0.3 * R); ctx.curve_to(fx - 0.1 * R, 0.18 * R, fx + 0.1 * R, 0.18 * R, fx + 0.3 * R, 0.3 * R)
        _stroke(ctx, INK, 7)
    elif kind == "abuela":
        ctx.arc(0, -0.3 * R, R * 1.02, math.pi * 1.05, math.pi * 1.95)
        ctx.set_source_rgb(0.85, 0.85, 0.88); ctx.set_line_width(18); ctx.stroke()
        ctx.arc(0, -1.1 * R, 0.32 * R, 0, 2 * math.pi); ctx.fill()
        for sx in (-0.3, 0.3):
            ctx.arc(sx * R + fx, 0.02 * R, 0.18 * R, 0, 2 * math.pi)
            _stroke(ctx, INK, 3)
    elif kind in ("herrero", "inventor"):
        ctx.move_to(fx - 0.32 * R, 0.30 * R); ctx.curve_to(fx - 0.1 * R, 0.16 * R, fx + 0.1 * R, 0.16 * R, fx + 0.32 * R, 0.30 * R)
        _stroke(ctx, (0.35, 0.22, 0.12), 9)
        if kind == "inventor":
            ctx.arc(0, -0.3 * R, R * 1.0, math.pi * 1.1, math.pi * 1.9)
            ctx.set_source_rgb(0.25, 0.20, 0.15); ctx.set_line_width(14); ctx.stroke()
        else:
            ctx.arc(0, -0.3 * R, R * 1.0, math.pi * 1.1, math.pi * 1.9)
            ctx.set_source_rgb(0.15, 0.12, 0.1); ctx.set_line_width(10); ctx.stroke()
    elif kind == "empleado":
        for sx in (-0.3, 0.3):
            ctx.arc(sx * R + fx, 0.02 * R, 0.2 * R, 0, 2 * math.pi)
            _stroke(ctx, INK, 4)
        ctx.move_to(fx - 0.1 * R, 0.02 * R); ctx.line_to(fx + 0.1 * R, 0.02 * R); _stroke(ctx, INK, 4)
        ctx.arc(0, -0.25 * R, R * 1.0, math.pi * 1.08, math.pi * 1.92)
        ctx.set_source_rgb(0.15, 0.12, 0.1); ctx.set_line_width(16); ctx.stroke()
    elif kind == "nast":
        ctx.move_to(-0.8 * R, 0.25 * R)
        ctx.curve_to(-0.85 * R, 1.15 * R, 0.85 * R, 1.15 * R, 0.8 * R, 0.25 * R)
        ctx.curve_to(0.4 * R, 0.62 * R, -0.4 * R, 0.62 * R, -0.8 * R, 0.25 * R)
        ctx.set_source_rgb(0.30, 0.20, 0.12); ctx.fill()
        ctx.arc(0, -0.2 * R, R * 1.02, math.pi * 1.1, math.pi * 1.9)
        ctx.set_source_rgb(0.30, 0.20, 0.12); ctx.set_line_width(14); ctx.stroke()
    elif kind == "santa":
        if p.expr == "feliz":
            for sx in (-0.5, 0.5):
                ctx.arc(sx * R + fx, 0.12 * R, 0.16 * R, 0, 2 * math.pi)
                ctx.set_source_rgba(1, 0.45, 0.45, 0.75); ctx.fill()
        # barba
        ctx.move_to(-0.85 * R, 0.05 * R)
        ctx.curve_to(-0.9 * R, 1.3 * R, 0.9 * R, 1.3 * R, 0.85 * R, 0.05 * R)
        ctx.curve_to(0.5 * R, 0.35 * R, -0.5 * R, 0.35 * R, -0.85 * R, 0.05 * R)
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(0.75, 0.75, 0.78); ctx.set_line_width(2.5); ctx.stroke()
        ctx.move_to(fx - 0.25 * R, 0.25 * R)
        ctx.curve_to(fx - 0.1 * R, 0.12 * R, fx + 0.1 * R, 0.12 * R, fx + 0.25 * R, 0.25 * R)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(7); ctx.stroke()
        # gorro
        ctx.move_to(-0.95 * R, -0.45 * R)
        ctx.curve_to(-0.6 * R, -1.6 * R, 0.6 * R, -1.9 * R, 1.25 * R, -1.1 * R)
        ctx.line_to(0.95 * R, -0.45 * R); ctx.close_path()
        ctx.set_source_rgb(0.80, 0.10, 0.12); ctx.fill()
        ctx.arc(1.25 * R, -1.1 * R, 0.22 * R, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.rectangle(-1.0 * R, -0.62 * R, 2.0 * R, 0.26 * R); ctx.fill()


def carry_box(ctx, a, b, label="", color=(0.45, 0.30, 0.16)):
    """Caja/cofre sujeto entre dos manos (a, b en pantalla)."""
    x0, x1 = min(a[0], b[0]), max(a[0], b[0])
    y = (a[1] + b[1]) / 2
    w = x1 - x0 + 30
    ctx.rectangle(x0 - 15, y - 42, w, 52)
    ctx.set_source_rgb(*color); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(x0 - 15, y - 42, w, 12)
    ctx.set_source_rgb(0.3, 0.2, 0.1); ctx.fill()
    # hueso asomando
    bx, by = x0 + w * 0.3, y - 48
    ctx.move_to(bx, by); ctx.line_to(bx + 50, by - 18)
    ctx.set_source_rgb(0.95, 0.93, 0.86); ctx.set_line_width(9); ctx.stroke()
    for ex, ey in ((bx, by), (bx + 50, by - 18)):
        for d in (-1, 1):
            ctx.arc(ex + d * 2, ey + d * 5, 6, 0, 2 * math.pi)
            ctx.fill()
