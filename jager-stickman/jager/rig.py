"""Rig de Jager: el stickman del canal.

Todo el personaje se dibuja con cairo a partir de una Pose (ángulos de
articulaciones + expresión). Nada de imágenes: así Jager es idéntico en
todos los vídeos y cualquier pose se puede interpolar.

Convenciones de ángulos (grados, eje y hacia abajo):
  - Extremidades: 0 = apunta hacia abajo, +90 = hacia la derecha de la
    pantalla, -90 = hacia la izquierda, 180 = hacia arriba.
  - El segmento inferior (antebrazo, espinilla) es RELATIVO al superior.
  - torso: 0 = recto; positivo inclina hacia la derecha de la pantalla.
  - head: inclinación de la cabeza relativa al torso.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, fields, replace

import cairo

# ----------------------------------------------------------------------------
# Identidad visual (NO cambiar entre vídeos)
# ----------------------------------------------------------------------------
INK = (0.10, 0.10, 0.11)          # trazo negro
SKIN = (1.0, 1.0, 1.0)            # cabeza blanca
HAT = (0.18, 0.42, 0.24)          # sombrero verde cazador
HAT_DARK = (0.12, 0.30, 0.17)
BAND = (0.36, 0.23, 0.12)         # cinta marrón
FEATHER = (0.85, 0.21, 0.17)      # pluma roja
FEATHER_DARK = (0.62, 0.12, 0.10)
BLUSH = (0.96, 0.55, 0.55)
TONGUE = (0.90, 0.38, 0.38)
SWEAT = (0.45, 0.72, 0.95)

# Proporciones (unidades a escala 1; Jager mide ~340 de pies a sombrero)
LINE = 9.0
TORSO = 95.0
NECK = 4.0
HEAD_R = 40.0
UPPER_ARM = 52.0
LOWER_ARM = 48.0
THIGH = 62.0
SHIN = 60.0
FOOT = 16.0
HAND_R = 7.0
SHOULDER_DROP = 14.0              # hombros un poco por debajo del cuello


# ----------------------------------------------------------------------------
# Expresiones
# ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Expr:
    brow_l: float = 0.0     # subir(+)/bajar(-) ceja izquierda
    brow_r: float = 0.0
    brow_tilt: float = 0.0  # + = enfadado (interior abajo), - = triste/preocupado
    eye_open: float = 1.0   # 0 cerrado .. 1 normal .. 1.3 muy abierto
    pupil: float = 1.0      # tamaño de pupila
    mouth: str = "smile"    # smile, big, open, o, flat, frown, smirk, wavy, talk
    blush: bool = False
    sweat: bool = False
    squint: bool = False    # ojos felices en arco ^ ^


EXPRESSIONS: dict[str, Expr] = {
    "neutral":     Expr(mouth="smile"),
    "feliz":       Expr(brow_l=0.08, brow_r=0.08, mouth="big", blush=True, squint=True),
    "sorprendido": Expr(brow_l=0.22, brow_r=0.22, eye_open=1.3, pupil=0.7, mouth="o"),
    "enfadado":    Expr(brow_l=-0.05, brow_r=-0.05, brow_tilt=0.35, mouth="frown"),
    "triste":      Expr(brow_l=0.05, brow_r=0.05, brow_tilt=-0.35, eye_open=0.85, mouth="frown"),
    "pensativo":   Expr(brow_l=0.18, brow_r=-0.06, eye_open=0.9, mouth="flat"),
    "asustado":    Expr(brow_l=0.20, brow_r=0.20, brow_tilt=-0.30, eye_open=1.3, pupil=0.55,
                        mouth="wavy", sweat=True),
    "picaro":      Expr(brow_l=0.16, brow_r=-0.04, brow_tilt=0.15, eye_open=0.75, mouth="smirk"),
    "hablando":    Expr(mouth="talk"),
}


# ----------------------------------------------------------------------------
# Pose
# ----------------------------------------------------------------------------
@dataclass
class Pose:
    # colocación
    x: float = 960.0
    ground: float = 900.0
    scale: float = 1.0
    facing: int = 0          # 0 de frente, 1 mira a la derecha, -1 a la izquierda
    # cuerpo
    torso: float = 0.0
    head: float = 0.0
    arm_l_up: float = -14.0  # brazo que queda a la izquierda de la pantalla
    arm_l_lo: float = 10.0
    arm_r_up: float = 14.0
    arm_r_lo: float = -10.0
    leg_l_up: float = -9.0
    leg_l_lo: float = 2.0
    leg_r_up: float = 9.0
    leg_r_lo: float = -2.0
    hip_lift: float = 0.0    # desplazamiento vertical extra (saltos, rebote)
    # cara
    expr: str = "neutral"
    look_x: float = 0.0      # -1..1 hacia dónde mira
    look_y: float = 0.0
    blink: float = 1.0       # 1 abierto, 0 cerrado
    mouth_open: float = 0.0  # para hablar (0..1)
    hat: bool = True

    def copy(self, **kw) -> "Pose":
        return replace(self, **kw)


NUMERIC = [f.name for f in fields(Pose) if f.name not in ("facing", "expr", "hat")]


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def mix_pose(a: Pose, b: Pose, t: float) -> Pose:
    """Interpola dos poses. Los campos discretos cambian a mitad."""
    kw = {n: lerp(getattr(a, n), getattr(b, n), t) for n in NUMERIC}
    src = a if t < 0.5 else b
    return Pose(**kw, facing=src.facing, expr=src.expr, hat=src.hat)


# ----------------------------------------------------------------------------
# Geometría
# ----------------------------------------------------------------------------
def _dir(a: float) -> tuple[float, float]:
    r = math.radians(a)
    return math.sin(r), math.cos(r)


def skeleton(p: Pose) -> dict[str, tuple[float, float]]:
    """Calcula las posiciones de las articulaciones (unidades de escala 1,
    con la cadera en (0, 0)). Luego se apoya el pie más bajo en el suelo."""
    j: dict[str, tuple[float, float]] = {"hip": (0.0, 0.0)}
    ux, uy = _dir(180 - p.torso)           # vector hacia arriba del torso
    j["neck"] = (ux * TORSO, uy * TORSO)
    j["shoulder"] = (ux * (TORSO - SHOULDER_DROP), uy * (TORSO - SHOULDER_DROP))
    ha = 180 - (p.torso + p.head)
    hx, hy = _dir(ha)
    j["head"] = (j["neck"][0] + hx * (NECK + HEAD_R), j["neck"][1] + hy * (NECK + HEAD_R))

    def chain(base, a1, a2, l1, l2, n1, n2):
        d1 = _dir(a1)
        p1 = (base[0] + d1[0] * l1, base[1] + d1[1] * l1)
        d2 = _dir(a1 + a2)
        p2 = (p1[0] + d2[0] * l2, p1[1] + d2[1] * l2)
        j[n1], j[n2] = p1, p2

    chain(j["shoulder"], p.arm_l_up + p.torso, p.arm_l_lo, UPPER_ARM, LOWER_ARM, "elbow_l", "hand_l")
    chain(j["shoulder"], p.arm_r_up + p.torso, p.arm_r_lo, UPPER_ARM, LOWER_ARM, "elbow_r", "hand_r")
    chain(j["hip"], p.leg_l_up, p.leg_l_lo, THIGH, SHIN, "knee_l", "ankle_l")
    chain(j["hip"], p.leg_r_up, p.leg_r_lo, THIGH, SHIN, "knee_r", "ankle_r")
    return j


def world_joints(p: Pose) -> dict[str, tuple[float, float]]:
    """Articulaciones en coordenadas de pantalla (útil para colocar objetos
    en la mano de Jager, bocadillos, etc.)."""
    j = skeleton(p)
    lowest = max(j["ankle_l"][1], j["ankle_r"][1])
    oy = p.ground - lowest * p.scale - p.hip_lift * p.scale
    return {k: (p.x + v[0] * p.scale, oy + v[1] * p.scale) for k, v in j.items()}


# ----------------------------------------------------------------------------
# Dibujo
# ----------------------------------------------------------------------------
def _stroke(ctx, color=INK, width=LINE):
    ctx.set_source_rgb(*color)
    ctx.set_line_width(width)
    ctx.stroke()


def _seg(ctx, a, b):
    ctx.move_to(*a)
    ctx.line_to(*b)


def draw_jager(ctx: cairo.Context, p: Pose) -> dict[str, tuple[float, float]]:
    """Dibuja a Jager y devuelve sus articulaciones en pantalla."""
    j = skeleton(p)
    lowest = max(j["ankle_l"][1], j["ankle_r"][1])

    ctx.save()
    ctx.translate(p.x, p.ground - p.hip_lift * p.scale)
    ctx.scale(p.scale, p.scale)
    ctx.translate(0, -lowest)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    # Pies: de frente apuntan hacia fuera; de perfil, hacia donde mira.
    for side, sgn in (("l", -1), ("r", 1)):
        ax, ay = j[f"ankle_{side}"]
        fdir = p.facing if p.facing else sgn
        _seg(ctx, (ax, ay), (ax + fdir * FOOT, ay))
        _stroke(ctx)

    # Piernas
    for side in ("l", "r"):
        ctx.move_to(*j["hip"])
        ctx.line_to(*j[f"knee_{side}"])
        ctx.line_to(*j[f"ankle_{side}"])
        _stroke(ctx)

    # Brazo trasero (cuando mira de perfil, el del lado contrario va detrás)
    arms = ["l", "r"]
    if p.facing == 1:
        arms = ["l", "r"]
    elif p.facing == -1:
        arms = ["r", "l"]

    def draw_arm(side):
        ctx.move_to(*j["shoulder"])
        ctx.line_to(*j[f"elbow_{side}"])
        ctx.line_to(*j[f"hand_{side}"])
        _stroke(ctx)
        hx, hy = j[f"hand_{side}"]
        ctx.arc(hx, hy, HAND_R, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.fill()

    draw_arm(arms[0])

    # Torso
    _seg(ctx, j["hip"], j["neck"])
    _stroke(ctx)

    draw_arm(arms[1])

    # Cabeza
    hx, hy = j["head"]
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(math.radians(p.torso + p.head))
    _draw_head(ctx, p)
    ctx.restore()

    ctx.restore()
    return world_joints(p)


def _draw_head(ctx: cairo.Context, p: Pose):
    R = HEAD_R
    ctx.arc(0, 0, R, 0, 2 * math.pi)
    ctx.set_source_rgb(*SKIN)
    ctx.fill_preserve()
    _stroke(ctx)

    ex = EXPRESSIONS.get(p.expr, EXPRESSIONS["neutral"])
    mirror = -1 if p.facing == -1 else 1
    ctx.save()
    ctx.scale(R * mirror, R)       # a partir de aquí: unidades de radio
    _draw_face(ctx, p, ex)
    ctx.restore()

    if p.hat:
        ctx.save()
        ctx.scale(R * mirror, R)
        _draw_hat(ctx)
        ctx.restore()


def _draw_face(ctx, p: Pose, ex: Expr):
    lw = LINE / HEAD_R
    side = 0.30 if p.facing else 0.0          # la cara se desplaza al girar
    fx = side + p.look_x * 0.10
    fy = p.look_y * 0.08
    sep = 0.30 if not p.facing else 0.24

    openness = max(0.0, min(1.4, ex.eye_open * p.blink))
    for i, sx in enumerate((-sep, sep)):
        cx, cy = sx + fx, 0.02 + fy
        if ex.squint and p.blink > 0.3:
            # ojos felices ^ ^
            ctx.move_to(cx - 0.12, cy + 0.04)
            ctx.curve_to(cx - 0.06, cy - 0.12, cx + 0.06, cy - 0.12, cx + 0.12, cy + 0.04)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(lw * 0.85)
            ctx.stroke()
        elif openness < 0.12:
            ctx.move_to(cx - 0.11, cy)
            ctx.line_to(cx + 0.11, cy)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(lw * 0.8)
            ctx.stroke()
        else:
            rx, ry = 0.12 * min(1.15, 0.85 + 0.15 * openness), 0.20 * openness
            ctx.save()
            ctx.translate(cx, cy)
            ctx.scale(rx, ry)
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            ctx.set_source_rgb(*INK)
            ctx.fill()
            # brillo
            hr = 0.05 * ex.pupil
            ctx.arc(cx + 0.035 + p.look_x * 0.02, cy - ry * 0.4, hr, 0, 2 * math.pi)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()

        # ceja
        raise_ = ex.brow_l if i == 0 else ex.brow_r
        by = -0.30 - raise_ * 0.6 + fy
        # tilt > 0: extremo interior abajo (enfado); < 0: arriba (tristeza)
        x0, x1 = cx - 0.13, cx + 0.13
        if i == 0:
            y0, y1 = by - ex.brow_tilt * 0.25, by + ex.brow_tilt * 0.25
        else:
            y0, y1 = by + ex.brow_tilt * 0.25, by - ex.brow_tilt * 0.25
        ctx.move_to(x0, y0)
        ctx.line_to(x1, y1)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(lw * 0.75)
        ctx.stroke()

    # mejillas
    if ex.blush:
        for sx in (-0.52, 0.52):
            ctx.arc(sx + fx * 0.8, 0.22 + fy, 0.11, 0, 2 * math.pi)
            ctx.set_source_rgba(*BLUSH, 0.55)
            ctx.fill()

    # boca
    mx, my = fx * 0.9, 0.42 + fy
    _draw_mouth(ctx, ex.mouth, mx, my, p.mouth_open, lw)

    if ex.sweat:
        ctx.save()
        ctx.translate(0.78, -0.35)
        ctx.move_to(0, -0.16)
        ctx.curve_to(0.10, 0.0, 0.10, 0.10, 0, 0.10)
        ctx.curve_to(-0.10, 0.10, -0.10, 0.0, 0, -0.16)
        ctx.set_source_rgb(*SWEAT)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(lw * 0.35)
        ctx.stroke()
        ctx.restore()


def _filled_mouth(ctx, lw):
    ctx.set_source_rgb(*INK)
    ctx.fill_preserve()
    ctx.set_line_width(lw * 0.6)
    ctx.stroke()


def _draw_mouth(ctx, kind, mx, my, open_amt, lw):
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.8)
    if kind == "talk":
        o = max(0.0, min(1.0, open_amt))
        if o < 0.08:
            kind = "smile"
        else:
            w, h = 0.13 + 0.05 * o, 0.03 + 0.16 * o
            ctx.save()
            ctx.translate(mx, my + h * 0.3)
            ctx.scale(w, h)
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            _filled_mouth(ctx, lw)
            if o > 0.45:
                ctx.save()
                ctx.translate(mx, my + h * 0.85)
                ctx.scale(w * 0.6, h * 0.35)
                ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
                ctx.restore()
                ctx.set_source_rgb(*TONGUE)
                ctx.fill()
            return
    if kind == "smile":
        ctx.move_to(mx - 0.22, my - 0.02)
        ctx.curve_to(mx - 0.10, my + 0.14, mx + 0.10, my + 0.14, mx + 0.22, my - 0.02)
        ctx.stroke()
    elif kind == "big":
        ctx.move_to(mx - 0.26, my - 0.06)
        ctx.line_to(mx + 0.26, my - 0.06)
        ctx.curve_to(mx + 0.24, my + 0.30, mx - 0.24, my + 0.30, mx - 0.26, my - 0.06)
        ctx.close_path()
        _filled_mouth(ctx, lw)
        ctx.save()
        ctx.translate(mx, my + 0.17)
        ctx.scale(0.13, 0.06)
        ctx.arc(0, 0, 1, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgb(*TONGUE)
        ctx.fill()
    elif kind == "open":
        ctx.save(); ctx.translate(mx, my + 0.05); ctx.scale(0.17, 0.17)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        _filled_mouth(ctx, lw)
    elif kind == "o":
        ctx.save(); ctx.translate(mx, my + 0.05); ctx.scale(0.09, 0.12)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        _filled_mouth(ctx, lw)
    elif kind == "flat":
        ctx.move_to(mx - 0.16, my + 0.04)
        ctx.line_to(mx + 0.16, my + 0.04)
        ctx.stroke()
    elif kind == "frown":
        ctx.move_to(mx - 0.20, my + 0.10)
        ctx.curve_to(mx - 0.08, my - 0.04, mx + 0.08, my - 0.04, mx + 0.20, my + 0.10)
        ctx.stroke()
    elif kind == "smirk":
        ctx.move_to(mx - 0.18, my + 0.06)
        ctx.curve_to(mx - 0.02, my + 0.08, mx + 0.12, my + 0.06, mx + 0.22, my - 0.06)
        ctx.stroke()
    elif kind == "wavy":
        xs = [mx - 0.22 + i * 0.055 for i in range(9)]
        ctx.move_to(xs[0], my + 0.05)
        for k, x in enumerate(xs[1:], 1):
            ctx.line_to(x, my + (0.0 if k % 2 else 0.09))
        ctx.stroke()


def _draw_hat(ctx):
    """Sombrero tirolés de cazador (rasgo distintivo de Jager)."""
    lw = LINE / HEAD_R
    ctx.save()
    ctx.rotate(math.radians(-7))
    # copa
    ctx.move_to(-0.80, -0.70)
    ctx.curve_to(-0.78, -1.10, -0.66, -1.45, -0.50, -1.55)
    ctx.curve_to(-0.30, -1.62, -0.14, -1.48, 0.0, -1.44)    # hendidura
    ctx.curve_to(0.14, -1.48, 0.30, -1.62, 0.50, -1.55)
    ctx.curve_to(0.66, -1.45, 0.78, -1.10, 0.80, -0.70)
    ctx.close_path()
    ctx.set_source_rgb(*HAT)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.8)
    ctx.stroke()
    # pliegue central
    ctx.move_to(0.0, -1.42)
    ctx.curve_to(0.02, -1.25, -0.02, -1.10, 0.0, -0.98)
    ctx.set_source_rgb(*HAT_DARK)
    ctx.set_line_width(lw * 0.5)
    ctx.stroke()
    # cinta
    ctx.move_to(-0.80, -0.72)
    ctx.line_to(0.80, -0.72)
    ctx.line_to(0.77, -0.92)
    ctx.line_to(-0.77, -0.92)
    ctx.close_path()
    ctx.set_source_rgb(*BAND)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.6)
    ctx.stroke()
    # pluma (lado derecho)
    ctx.save()
    ctx.translate(0.62, -0.86)
    ctx.rotate(math.radians(38))
    ctx.move_to(0, 0)
    ctx.curve_to(0.16, -0.20, 0.14, -0.62, 0.02, -0.95)
    ctx.curve_to(-0.10, -0.62, -0.14, -0.22, 0, 0)
    ctx.set_source_rgb(*FEATHER)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.5)
    ctx.stroke()
    ctx.move_to(0, 0.05)
    ctx.curve_to(0.02, -0.35, 0.03, -0.6, 0.02, -0.9)
    ctx.set_source_rgb(*FEATHER_DARK)
    ctx.set_line_width(lw * 0.35)
    ctx.stroke()
    ctx.restore()
    # ala (con los extremos levantados)
    ctx.move_to(-1.22, -0.92)
    ctx.curve_to(-1.00, -0.72, 1.00, -0.72, 1.22, -0.92)
    ctx.curve_to(1.14, -0.68, 0.98, -0.60, 0.80, -0.60)
    ctx.line_to(-0.80, -0.60)
    ctx.curve_to(-0.98, -0.60, -1.14, -0.68, -1.22, -0.92)
    ctx.close_path()
    ctx.set_source_rgb(*HAT_DARK)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.8)
    ctx.stroke()
    ctx.restore()
