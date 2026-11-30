"""Rig de Jager: el stickman del canal.

Todo el personaje se dibuja con cairo a partir de una Pose (ángulos de
articulaciones + expresión + forma de manos). Nada de imágenes: así Jager es
idéntico en todos los vídeos y cualquier pose se puede interpolar.

Convenciones de ángulos (grados, eje y hacia abajo):
  - Extremidades: 0 = apunta hacia abajo, +90 = hacia la derecha de la
    pantalla, -90 = hacia la izquierda, 180 = hacia arriba.
  - El segmento inferior (antebrazo, espinilla) es RELATIVO al superior.
  - torso: 0 = recto; positivo inclina hacia la derecha de la pantalla.
  - head: inclinación de la cabeza relativa al torso.
  - facing: 0 de frente, 1 perfil derecho, -1 perfil izquierdo, 2 de espaldas.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, fields, replace

import cairo

# ----------------------------------------------------------------------------
# Identidad visual (NO cambiar entre vídeos)
# ----------------------------------------------------------------------------
INK = (0.10, 0.10, 0.11)          # trazo negro
SKIN = (1.0, 1.0, 1.0)            # cabeza blanca
HAIR = (0.24, 0.16, 0.10)         # castaño oscuro
HAIR_DARK = (0.16, 0.10, 0.06)
STREAK = (0.98, 0.82, 0.38)       # mechas rubias
SHIRT = (0.07, 0.07, 0.08)        # camiseta de fútbol negra
SHIRT_TRIM = (0.96, 0.96, 0.96)   # ribetes blancos
ARM_EDGE = (0.50, 0.50, 0.54)
SLEEVE_EDGE = (0.30, 0.30, 0.33)     # borde de brazos sobre la camiseta
SHORTS = (0.07, 0.07, 0.08)       # pantalón corto negro, a juego con la camiseta
SHORTS_DARK = (0.30, 0.30, 0.33)
WEB_G = (0.12, 0.45, 0.25)        # franja verde-rojo-verde
WEB_R = (0.80, 0.14, 0.14)
SOCK = (0.98, 0.98, 0.98)
SOCK_RIB = (0.78, 0.78, 0.80)
SHOE_BASE = (0.99, 0.99, 0.99)    # zapatilla bota alta blanca/roja/negra
SHOE_RED = (0.82, 0.10, 0.13)
SHOE_BLACK = (0.10, 0.10, 0.11)
SOLE = (0.95, 0.93, 0.88)
BLUSH = (0.96, 0.55, 0.55)
TONGUE = (0.90, 0.38, 0.38)
SWEAT = (0.45, 0.72, 0.95)
HEART = (0.90, 0.16, 0.25)

JERSEY_NAME = "NATOS Y WAOR"
JERSEY_NUMBER = "69"

# Proporciones (unidades a escala 1; Jager mide ~345 de suela a moño)
LINE = 9.0
TORSO = 95.0
NECK = 4.0
HEAD_R = 40.0
UPPER_ARM = 52.0
LOWER_ARM = 48.0
THIGH = 62.0
SHIN = 60.0
HAND_R = 7.0
SHOULDER_DROP = 14.0
SHOULDER_W = 25.0                 # separación de hombros (de frente)
HIP_W = 12.0                      # separación de caderas (de frente)
SOLE_H = 6.5                      # la suela queda por debajo del tobillo
OUTLINE = 2.6                     # contorno de la ropa


# ----------------------------------------------------------------------------
# Expresiones
# ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Expr:
    brow_l: float = 0.0     # subir(+)/bajar(-) ceja izquierda
    brow_r: float = 0.0
    brow_tilt: float = 0.0  # + = enfadado (interior abajo), - = triste/preocupado
    eye_open: float = 1.0   # 0 cerrado .. 1 normal .. 1.3 muy abierto
    pupil: float = 1.0      # tamaño del brillo
    eyes: str = "normal"    # normal, happy, heart, spiral, closed, wink, half, star
    mouth: str = "smile"    # smile, big, open, o, flat, frown, smirk, wavy, talk,
                            # grin, tongue, scream, yawn
    blush: bool = False
    sweat: bool = False
    tears: bool = False
    zzz: bool = False


EXPRESSIONS: dict[str, Expr] = {
    "neutral":     Expr(mouth="smile"),
    "feliz":       Expr(brow_l=0.08, brow_r=0.08, eyes="happy", mouth="big", blush=True),
    "riendo":      Expr(brow_l=0.12, brow_r=0.12, eyes="closed", mouth="big", blush=True, tears=True),
    "sonrisa":     Expr(mouth="grin"),
    "sorprendido": Expr(brow_l=0.22, brow_r=0.22, eye_open=1.3, pupil=0.7, mouth="o"),
    "flipando":    Expr(brow_l=0.25, brow_r=0.25, eye_open=1.35, pupil=0.5, mouth="scream"),
    "enfadado":    Expr(brow_l=-0.05, brow_r=-0.05, brow_tilt=0.35, mouth="frown"),
    "gritando":    Expr(brow_l=-0.05, brow_r=-0.05, brow_tilt=0.40, mouth="scream"),
    "triste":      Expr(brow_l=0.05, brow_r=0.05, brow_tilt=-0.35, eye_open=0.85, mouth="frown"),
    "llorando":    Expr(brow_l=0.08, brow_r=0.08, brow_tilt=-0.40, eyes="closed", mouth="wavy",
                        tears=True),
    "pensativo":   Expr(brow_l=0.18, brow_r=-0.06, eye_open=0.9, mouth="flat"),
    "asustado":    Expr(brow_l=0.20, brow_r=0.20, brow_tilt=-0.30, eye_open=1.3, pupil=0.55,
                        mouth="wavy", sweat=True),
    "nervioso":    Expr(brow_l=0.12, brow_r=0.12, brow_tilt=-0.25, mouth="grin", sweat=True),
    "picaro":      Expr(brow_l=0.16, brow_r=-0.04, brow_tilt=0.15, eye_open=0.75, mouth="smirk"),
    "chulo":       Expr(brow_l=0.04, brow_r=0.04, eyes="half", mouth="smirk"),
    "guino":       Expr(brow_l=0.12, brow_r=-0.02, eyes="wink", mouth="grin"),
    "enamorado":   Expr(brow_l=0.14, brow_r=0.14, eyes="heart", mouth="big", blush=True),
    "mareado":     Expr(brow_l=0.1, brow_r=-0.05, eyes="spiral", mouth="wavy"),
    "asco":        Expr(brow_l=-0.02, brow_r=0.12, brow_tilt=0.2, eyes="half", mouth="tongue"),
    "aburrido":    Expr(eyes="half", mouth="flat"),
    "dormido":     Expr(eyes="closed", mouth="o", zzz=True),
    "bostezo":     Expr(brow_l=0.08, brow_r=0.08, eyes="closed", mouth="yawn", tears=True),
    "estrella":    Expr(brow_l=0.18, brow_r=0.18, eyes="star", mouth="big", blush=True),
    "hablando":    Expr(mouth="talk"),
}


# ----------------------------------------------------------------------------
# Pose
# ----------------------------------------------------------------------------
HANDS = ("bola", "abierta", "dedo", "pulgar", "paz", "puno")


@dataclass
class Pose:
    # colocación
    x: float = 960.0
    ground: float = 900.0
    scale: float = 1.0
    facing: int = 0
    # cuerpo
    torso: float = 0.0
    head: float = 0.0
    arm_l_up: float = -14.0  # brazo que queda a la izquierda de la pantalla
    arm_l_lo: float = 8.0
    arm_r_up: float = 14.0
    arm_r_lo: float = -8.0
    leg_l_up: float = -6.0
    leg_l_lo: float = 2.0
    leg_r_up: float = 6.0
    leg_r_lo: float = -2.0
    hip_lift: float = 0.0
    # manos
    hand_l: str = "bola"
    hand_r: str = "bola"
    # cara
    expr: str = "neutral"
    look_x: float = 0.0
    look_y: float = 0.0
    blink: float = 1.0
    mouth_open: float = 0.0
    # física secundaria (la rellena jager.fisica.Animador)
    squash: float = 1.0      # <1 aplastado, >1 estirado (sobre el suelo)
    bun_x: float = 0.0       # desplazamiento del moño (unidades de cabeza)
    bun_y: float = 0.0
    hem: float = 0.0         # balanceo del bajo de la camiseta
    plant: str = ""          # pie de apoyo ("l"/"r"); vacío = el más bajo

    def copy(self, **kw) -> "Pose":
        return replace(self, **kw)


DISCRETE = ("facing", "expr", "hand_l", "hand_r", "plant")
NUMERIC = [f.name for f in fields(Pose) if f.name not in DISCRETE]


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def mix_pose(a: Pose, b: Pose, t: float) -> Pose:
    """Interpola dos poses. Los campos discretos cambian a mitad."""
    kw = {n: lerp(getattr(a, n), getattr(b, n), t) for n in NUMERIC}
    src = a if t < 0.5 else b
    return Pose(**kw, **{n: getattr(src, n) for n in DISCRETE})


# ----------------------------------------------------------------------------
# Geometría
# ----------------------------------------------------------------------------
def _dir(a: float) -> tuple[float, float]:
    r = math.radians(a)
    return math.sin(r), math.cos(r)


def _rot(v, deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def _profile(p: Pose) -> bool:
    return p.facing in (1, -1)


def skeleton(p: Pose) -> dict[str, tuple[float, float]]:
    """Articulaciones con la pelvis en (0, 0) (unidades a escala 1)."""
    j: dict[str, tuple[float, float]] = {"hip": (0.0, 0.0)}
    t = p.torso
    sw = 0.0 if _profile(p) else SHOULDER_W
    hw = 0.0 if _profile(p) else HIP_W
    j["neck"] = _rot((0, -TORSO), t)
    j["shoulder_l"] = _rot((-sw, -(TORSO - SHOULDER_DROP)), t)
    j["shoulder_r"] = _rot((sw, -(TORSO - SHOULDER_DROP)), t)
    j["hip_l"] = (-hw, 0.0)
    j["hip_r"] = (hw, 0.0)
    hx, hy = _dir(180 - (t + p.head))
    j["head"] = (j["neck"][0] + hx * (NECK + HEAD_R), j["neck"][1] + hy * (NECK + HEAD_R))

    def chain(base, a1, a2, l1, l2, n1, n2):
        d1 = _dir(a1)
        p1 = (base[0] + d1[0] * l1, base[1] + d1[1] * l1)
        d2 = _dir(a1 + a2)
        p2 = (p1[0] + d2[0] * l2, p1[1] + d2[1] * l2)
        j[n1], j[n2] = p1, p2

    chain(j["shoulder_l"], p.arm_l_up + t, p.arm_l_lo, UPPER_ARM, LOWER_ARM, "elbow_l", "hand_l")
    chain(j["shoulder_r"], p.arm_r_up + t, p.arm_r_lo, UPPER_ARM, LOWER_ARM, "elbow_r", "hand_r")
    chain(j["hip_l"], p.leg_l_up, p.leg_l_lo, THIGH, SHIN, "knee_l", "ankle_l")
    chain(j["hip_r"], p.leg_r_up, p.leg_r_lo, THIGH, SHIN, "knee_r", "ankle_r")
    return j


def _origin(p: Pose, j) -> float:
    if p.plant in ("l", "r"):
        lowest = j[f"ankle_{p.plant}"][1] + SOLE_H
    else:
        lowest = max(j["ankle_l"][1], j["ankle_r"][1]) + SOLE_H
    return p.ground - p.hip_lift * p.scale - lowest * p.scale


def world_joints(p: Pose) -> dict[str, tuple[float, float]]:
    """Articulaciones en pantalla (para poner objetos en la mano, bocadillos…)."""
    j = skeleton(p)
    oy = _origin(p, j)
    q = max(0.5, p.squash)
    sx = 1 / math.sqrt(q)
    return {k: (p.x + v[0] * p.scale * sx, p.ground + (oy + v[1] * p.scale - p.ground) * q)
            for k, v in j.items()}


# ----------------------------------------------------------------------------
# Utilidades de dibujo
# ----------------------------------------------------------------------------
def _stroke(ctx, color=INK, width=LINE):
    ctx.set_source_rgb(*color)
    ctx.set_line_width(width)
    ctx.stroke()


def _tube(ctx, a, b, half_w):
    """Rectángulo orientado de a a b (para mangas, perneras, calcetines)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L * half_w, dx / L * half_w
    ctx.move_to(a[0] + nx, a[1] + ny)
    ctx.line_to(b[0] + nx, b[1] + ny)
    ctx.line_to(b[0] - nx, b[1] - ny)
    ctx.line_to(a[0] - nx, a[1] - ny)
    ctx.close_path()


def _along(a, b, f):
    return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)


def _outlined(ctx, build, fill, outline=OUTLINE):
    """Dibuja formas unidas con un único contorno (contorno grueso debajo,
    relleno encima)."""
    build()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(outline * 2)
    ctx.stroke()
    build()
    ctx.set_source_rgb(*fill)
    ctx.fill()


# ----------------------------------------------------------------------------
# Dibujo principal
# ----------------------------------------------------------------------------
def draw_jager(ctx: cairo.Context, p: Pose) -> dict[str, tuple[float, float]]:
    """Dibuja a Jager y devuelve sus articulaciones en pantalla."""
    j = skeleton(p)
    q = max(0.5, p.squash)
    ctx.save()
    ctx.translate(p.x, p.ground)
    ctx.scale(1 / math.sqrt(q), q)            # estirar/aplastar sobre el suelo
    ctx.translate(0, _origin(p, j) - p.ground)
    ctx.scale(p.scale, p.scale)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    back = p.facing == 2
    # Capas: lo lejano primero. En perfil el brazo/pierna del otro lado va
    # detrás; de espaldas los brazos quedan detrás del cuerpo.
    if p.facing == 1:
        far, near = ["l"], ["r"]
    elif p.facing == -1:
        far, near = ["r"], ["l"]
    elif back:
        far, near = ["l", "r"], []
    else:
        far, near = [], ["l", "r"]
    legs = far + near if _profile(p) else ["l", "r"]

    # Piernas (pierna, calcetín y zapatilla juntos para respetar la capa)
    for s in legs:
        ctx.move_to(*j[f"hip_{s}"])
        ctx.line_to(*j[f"knee_{s}"])
        ctx.line_to(*j[f"ankle_{s}"])
        _stroke(ctx)
        _draw_sock(ctx, j[f"knee_{s}"], j[f"ankle_{s}"])
        sgn = -1 if s == "l" else 1
        _draw_shoe(ctx, j[f"ankle_{s}"], p.facing if _profile(p) else sgn, back)

    for s in far:
        _draw_arm(ctx, p, j, s, edge=False)
    _draw_shorts(ctx, p, j)
    _draw_shirt(ctx, p, j)
    for s in near:
        _draw_arm(ctx, p, j, s)

    hx, hy = j["head"]
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(math.radians(p.torso + p.head))
    _draw_head(ctx, p)
    ctx.restore()

    # manos que tocan la cara (pensar, llorar, bostezar…) van delante de la cabeza
    for s in near:
        mx, my = j[f"hand_{s}"]
        if math.hypot(mx - hx, my - hy) < HEAD_R + 8:
            _draw_arm(ctx, p, j, s, sleeve=False)

    ctx.restore()
    return world_joints(p)


# ----------------------------------------------------------------------------
# Ropa
# ----------------------------------------------------------------------------
def _draw_sock(ctx, knee, ankle):
    top = _along(ankle, knee, 0.62)
    _outlined(ctx, lambda: _tube(ctx, top, ankle, 6.5), SOCK)
    for f in (0.88, 0.80):
        a = _along(ankle, knee, 0.62 * f)
        dx, dy = knee[0] - ankle[0], knee[1] - ankle[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * 5.5, dx / L * 5.5
        ctx.move_to(a[0] + nx, a[1] + ny)
        ctx.line_to(a[0] - nx, a[1] - ny)
        _stroke(ctx, SOCK_RIB, 1.6)


def _draw_shoe(ctx, ankle, fdir, back):
    """Zapatilla de bota alta estilo baloncesto (blanca, roja y negra, sin logo)."""
    ax, ay = ankle
    ctx.save()
    ctx.translate(ax, ay)
    ctx.scale(0.8, 0.8)
    if back:
        def heel():
            ctx.move_to(-9, -16); ctx.line_to(9, -16); ctx.line_to(10, 4)
            ctx.curve_to(10, 9, -10, 9, -10, 4); ctx.close_path()
        _outlined(ctx, heel, SHOE_RED)
        ctx.rectangle(-10, 3, 20, 5); ctx.set_source_rgb(*SOLE); ctx.fill()
        ctx.move_to(-10, 3); ctx.line_to(10, 3); _stroke(ctx, INK, 1.6)
        ctx.move_to(-9, -16); ctx.line_to(9, -16); _stroke(ctx, SHOE_BLACK, 4)
        ctx.restore()
        return
    ctx.scale(fdir, 1)

    def upper():
        ctx.move_to(-11, 4)
        ctx.line_to(-12, -17)
        ctx.curve_to(-6, -19, 0, -19, 4, -17)
        ctx.curve_to(6, -10, 10, -4, 20, -2)
        ctx.curve_to(28, -1, 31, 2, 31, 5)
        ctx.line_to(31, 7)
        ctx.line_to(-11, 7)
        ctx.close_path()
    _outlined(ctx, upper, SHOE_BASE)
    # paneles rojos: puntera, talón y cuello
    ctx.save()
    upper(); ctx.clip()
    ctx.move_to(14, -6); ctx.curve_to(20, -3, 26, -6, 34, -2); ctx.line_to(34, 8); ctx.line_to(14, 8)
    ctx.close_path(); ctx.set_source_rgb(*SHOE_RED); ctx.fill()
    ctx.move_to(-14, -20); ctx.line_to(6, -20); ctx.line_to(1, -11); ctx.line_to(-14, -10)
    ctx.close_path(); ctx.set_source_rgb(*SHOE_RED); ctx.fill()
    ctx.rectangle(-14, -4, 9, 12); ctx.set_source_rgb(*SHOE_RED); ctx.fill()
    # panel lateral negro (curva genérica, sin logo)
    ctx.move_to(-6, 1); ctx.curve_to(2, -2, 10, -7, 18, -5)
    _stroke(ctx, SHOE_BLACK, 3.2)
    ctx.restore()
    # cordones
    for k in range(3):
        x0 = 5 + k * 4.2
        ctx.move_to(x0 - 1.5, -13 + k * 3.4); ctx.line_to(x0 + 2.5, -11 + k * 3.4)
        _stroke(ctx, INK, 1.4)
    # suela
    ctx.move_to(-11, 4); ctx.line_to(31, 4)
    _stroke(ctx, INK, 1.6)
    ctx.rectangle(-11, 4.8, 42, 2.6); ctx.set_source_rgb(*SOLE); ctx.fill()
    upper()
    ctx.set_source_rgb(*INK); ctx.set_line_width(OUTLINE); ctx.stroke()
    ctx.restore()


def _shorts_path(ctx, p: Pose, j):
    """Pantalón corto: cintura + dos perneras separadas (entrepierna visible)."""
    prof = _profile(p)
    w = 15 if prof else 23
    ctx.save()
    ctx.rotate(math.radians(p.torso * 0.5))
    ctx.rectangle(-w, -15, 2 * w, 13)
    ctx.restore()
    for s in ("l", "r"):
        a, k = j[f"hip_{s}"], j[f"knee_{s}"]
        _tube(ctx, _along(a, k, -0.12), _along(a, k, 0.55), 13 if prof else 11.5)


def _draw_shorts(ctx, p: Pose, j):
    _outlined(ctx, lambda: _shorts_path(ctx, p, j), SHORTS)
    prof = _profile(p)
    w = 15 if prof else 23
    # cinturilla con franja verde-roja-verde
    ctx.save()
    ctx.rotate(math.radians(p.torso * 0.5))
    for y, col in ((-12.6, WEB_G), (-10.6, WEB_R), (-8.6, WEB_G)):
        ctx.move_to(-w + 1.5, y); ctx.line_to(w - 1.5, y)
        _stroke(ctx, col, 1.9)
    if not prof:   # costura central
        ctx.move_to(0, -7); ctx.line_to(0, -1)
        _stroke(ctx, SHORTS_DARK, 1.4)
    ctx.restore()
    for s, side in (("l", -1), ("r", 1)):
        a, k = j[f"hip_{s}"], j[f"knee_{s}"]
        dx, dy = k[0] - a[0], k[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        hw = 13 if prof else 11.5
        # bajo blanco
        h0 = _along(a, k, 0.50)
        ctx.move_to(h0[0] + nx * (hw - 1), h0[1] + ny * (hw - 1))
        ctx.line_to(h0[0] - nx * (hw - 1), h0[1] - ny * (hw - 1))
        _stroke(ctx, SHIRT_TRIM, 2.0)
        # franja lateral blanca (por fuera; en perfil, centrada)
        out = 0 if prof else (1 if nx * side > 0 else -1)
        o = (hw - 2.5) * out
        t0, t1 = _along(a, k, -0.05), _along(a, k, 0.46)
        ctx.move_to(t0[0] + nx * o, t0[1] + ny * o)
        ctx.line_to(t1[0] + nx * o, t1[1] + ny * o)
        _stroke(ctx, SHIRT_TRIM, 1.5)


def _body_clip(ctx, p: Pose, j):
    """Silueta de la ropa (camiseta + pantalón) para recortar bordes."""
    ctx.save()
    ctx.rotate(math.radians(p.torso))
    _shirt_path(ctx, p)
    ctx.restore()
    _shorts_path(ctx, p, j)
    ctx.clip()


def _shirt_path(ctx, p: Pose):
    k = 0.68 if _profile(p) else 1.0
    ctx.move_to(-11 * k, -97)
    if p.facing == 2:
        ctx.curve_to(-6 * k, -95, 6 * k, -95, 11 * k, -97)
    else:
        ctx.line_to(0, -88)
        ctx.line_to(11 * k, -97)
    ctx.curve_to(18 * k, -95, 25 * k, -92, 28 * k, -84)
    ctx.line_to(25 * k, -60)
    h = p.hem
    ctx.line_to(25 * k + h, -4)
    ctx.curve_to(10 * k + h, 0, -10 * k + h, 0, -25 * k + h, -4)
    ctx.line_to(-25 * k, -60)
    ctx.line_to(-28 * k, -84)
    ctx.curve_to(-25 * k, -92, -18 * k, -95, -11 * k, -97)
    ctx.close_path()


def _draw_shirt(ctx, p: Pose, j):
    ctx.save()
    ctx.rotate(math.radians(p.torso))
    _outlined(ctx, lambda: _shirt_path(ctx, p), SHIRT)
    k = 0.68 if _profile(p) else 1.0
    # cuello
    if p.facing == 2:
        ctx.move_to(-11 * k, -96); ctx.curve_to(-6 * k, -94, 6 * k, -94, 11 * k, -96)
    else:
        ctx.move_to(-11 * k, -96); ctx.line_to(0, -87); ctx.line_to(11 * k, -96)
    _stroke(ctx, SHIRT_TRIM, 2.4)
    # ribetes laterales
    for sx in (-1, 1):
        ctx.move_to(sx * 22.5 * k, -56); ctx.line_to(sx * 22.5 * k, -8)
        _stroke(ctx, SHIRT_TRIM, 1.4)
    if p.facing == 2:
        _jersey_back(ctx)
    elif p.facing == 0:
        # escudo genérico y número pequeño
        ctx.save(); ctx.translate(-13, -72)
        ctx.move_to(-4.5, -5); ctx.line_to(4.5, -5); ctx.line_to(4.5, 1)
        ctx.curve_to(4.5, 4, 0, 6, 0, 6); ctx.curve_to(0, 6, -4.5, 4, -4.5, 1); ctx.close_path()
        ctx.set_source_rgb(*SHIRT_TRIM); ctx.fill()
        ctx.restore()
        _fit_text(ctx, JERSEY_NUMBER, 12, -66, 10, 9)
    ctx.restore()


def _fit_text(ctx, s, cx, base_y, max_w, size, font="Inter", weight=cairo.FONT_WEIGHT_BOLD):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    sc = min(1.0, max_w / max(ext.width, 1e-3))
    ctx.save()
    ctx.translate(cx, base_y)
    ctx.scale(sc, 1.0)
    ctx.move_to(-ext.width / 2 - ext.x_bearing, 0)
    ctx.text_path(s)
    ctx.restore()
    ctx.set_source_rgb(*SHIRT_TRIM)
    ctx.fill()


def _jersey_back(ctx):
    """Nombre en arco y dorsal en la espalda."""
    name = JERSEY_NAME
    ctx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(10)
    total10 = sum(ctx.text_extents(c).x_advance for c in name)
    size = 10 * 34.0 / total10            # el nombre ocupa 34 de ancho
    ctx.set_font_size(size)
    widths = [ctx.text_extents(c).x_advance for c in name]
    total = sum(widths)
    radius = 80.0
    cy = -63 + radius                     # centro del arco por debajo
    ang = -total / radius / 2
    for c, w in zip(name, widths):
        a = ang + w / radius / 2
        ctx.save()
        ctx.translate(math.sin(a) * radius, cy - math.cos(a) * radius)
        ctx.rotate(a)
        ctx.move_to(-w / 2, 0)
        ctx.text_path(c)
        ctx.restore()
        ang += w / radius
    ctx.set_source_rgb(*SHIRT_TRIM)
    ctx.fill()
    _fit_text(ctx, JERSEY_NUMBER, 0, -17, 34, 34, font="Inter Display")


def _draw_arm(ctx, p: Pose, j, s, sleeve=True, edge=True):
    sh, el, ha = j[f"shoulder_{s}"], j[f"elbow_{s}"], j[f"hand_{s}"]
    fa = math.degrees(math.atan2(ha[0] - el[0], ha[1] - el[1]))
    kind = getattr(p, f"hand_{s}")
    if not sleeve:     # solo la mano (capa delante de la cara)
        _draw_hand(ctx, ha, fa, kind, p.torso)
        return
    end = _along(sh, el, 0.55)
    if edge:
        # borde gris donde brazo y mano cruzan la ropa negra
        ctx.save()
        _body_clip(ctx, p, j)
        ctx.move_to(*end); ctx.line_to(*el); ctx.line_to(*ha)
        _stroke(ctx, ARM_EDGE, LINE + 5)
        ctx.arc(ha[0], ha[1], HAND_R + 5.5, 0, 2 * math.pi)
        ctx.set_source_rgb(*ARM_EDGE)
        ctx.fill()
        _draw_hand(ctx, ha, fa, kind, p.torso, color=ARM_EDGE, grow=2.6)
        ctx.restore()
    ctx.move_to(*sh); ctx.line_to(*el); ctx.line_to(*ha)
    _stroke(ctx)
    # manga corta con puño blanco
    _outlined(ctx, lambda: _tube(ctx, sh, end, 9.0), SHIRT)
    crossing = _profile(p) or abs(el[0]) < abs(sh[0]) - 6
    if edge and crossing:
        ctx.save()
        _body_clip(ctx, p, j)
        _tube(ctx, sh, end, 9.0)
        _stroke(ctx, SLEEVE_EDGE, 2.2)
        ctx.restore()
    cuff = _along(sh, el, 0.50)
    dx, dy = el[0] - sh[0], el[1] - sh[1]
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * 8.0, dx / L * 8.0
    ctx.move_to(cuff[0] + nx, cuff[1] + ny); ctx.line_to(cuff[0] - nx, cuff[1] - ny)
    _stroke(ctx, SHIRT_TRIM, 2.2)
    _draw_hand(ctx, ha, fa, kind, p.torso)


def _draw_hand(ctx, pos, a, kind, torso, color=INK, grow=0.0):
    hx, hy = pos
    def finger(ang, length, w=4.6):
        d = _dir(ang)
        ctx.move_to(hx, hy)
        ctx.line_to(hx + d[0] * length, hy + d[1] * length)
        _stroke(ctx, color, w + 2 * grow)
    def palm(r):
        ctx.arc(hx, hy, r + grow, 0, 2 * math.pi)
        ctx.set_source_rgb(*color)
        ctx.fill()

    if kind == "abierta":
        for da in (-34, -12, 10, 32):
            finger(a + da, 12.5)
        finger(a + 75, 9)
        palm(6.2)
    elif kind == "dedo":
        finger(a, 15)
        palm(7)
    elif kind == "paz":
        finger(a - 13, 14.5)
        finger(a + 13, 14.5)
        palm(7)
    elif kind == "pulgar":
        palm(8.5)
        finger(180 + torso, 13, 5.2)      # siempre apunta hacia arriba
    elif kind == "puno":
        palm(8.8)
    else:
        palm(HAND_R)


# ----------------------------------------------------------------------------
# Cabeza, pelo y cara
# ----------------------------------------------------------------------------
def _draw_head(ctx: cairo.Context, p: Pose):
    R = HEAD_R
    mirror = -1 if p.facing == -1 else 1
    back = p.facing == 2

    ctx.save()
    ctx.scale(R * mirror, R)
    _draw_bun(ctx, p)
    ctx.restore()

    ctx.arc(0, 0, R, 0, 2 * math.pi)
    ctx.set_source_rgb(*SKIN)
    ctx.fill()

    ctx.save()
    ctx.scale(R * mirror, R)
    _draw_hair(ctx, p)
    ctx.restore()

    ctx.arc(0, 0, R, 0, 2 * math.pi)
    _stroke(ctx)

    if not back:
        ex = EXPRESSIONS.get(p.expr, EXPRESSIONS["neutral"])
        ctx.save()
        ctx.scale(R * mirror, R)
        _draw_face(ctx, p, ex)
        ctx.restore()


def _bun_center(p: Pose):
    return (-0.22 if _profile(p) else 0.04) + p.bun_x, -1.13 + p.bun_y


def _draw_bun(ctx, p: Pose):
    """Moño despeinado con mechas rubias."""
    lw = LINE / HEAD_R
    bx, by = _bun_center(p)
    ctx.save()
    ctx.translate(bx, by)
    ctx.move_to(0.36, 0.02)
    pts = [(0.30, -0.24), (0.08, -0.38), (-0.18, -0.34), (-0.36, -0.12),
           (-0.34, 0.14), (-0.10, 0.30), (0.20, 0.26)]
    for (x0, y0), (x1, y1) in zip([(0.36, 0.02)] + pts, pts + [(0.36, 0.02)]):
        mx, my = (x0 + x1) / 2 * 1.12, (y0 + y1) / 2 * 1.12
        ctx.curve_to(mx, my, mx, my, x1, y1)
    ctx.close_path()
    ctx.set_source_rgb(*HAIR)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.7)
    ctx.stroke()
    # mechas en el moño
    for (x0, y0, x1, y1, x2, y2) in ((-0.22, 0.08, -0.12, -0.20, 0.10, -0.26),
                                     (-0.05, 0.16, 0.10, -0.02, 0.24, -0.10)):
        ctx.move_to(x0, y0); ctx.curve_to(x1, y1, x1, y1, x2, y2)
        ctx.set_source_rgb(*STREAK); ctx.set_line_width(0.075); ctx.stroke()
    # mechón suelto
    sw = p.bun_x * 1.5
    ctx.move_to(0.22, -0.28)
    ctx.curve_to(0.38 + sw * 0.5, -0.46, 0.50 + sw, -0.40, 0.52 + sw, -0.30 + abs(sw) * 0.3)
    ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.45); ctx.stroke()
    ctx.restore()
    # goma del pelo
    ctx.move_to(bx - 0.20, by + 0.24); ctx.line_to(bx + 0.20, by + 0.24)
    ctx.set_source_rgb(*HAIR_DARK); ctx.set_line_width(0.11); ctx.stroke()


def _hair_path(ctx, p: Pose):
    if p.facing == 2:
        ctx.move_to(-1.1, 0.30)
        ctx.curve_to(-0.6, 0.45, 0.6, 0.45, 1.1, 0.30)
    elif _profile(p):
        ctx.move_to(-1.1, 0.25)
        ctx.curve_to(-0.6, 0.20, -0.2, -0.20, 0.05, -0.50)
        ctx.curve_to(0.30, -0.62, 0.65, -0.70, 1.1, -0.45)
    else:
        ctx.move_to(-1.1, 0.0)
        ctx.curve_to(-0.95, -0.42, -0.62, -0.52, -0.30, -0.50)
        ctx.curve_to(0.0, -0.48, 0.30, -0.64, 0.62, -0.55)
        ctx.curve_to(0.88, -0.48, 1.0, -0.25, 1.1, 0.0)
    ctx.line_to(1.1, -1.2)
    ctx.line_to(-1.1, -1.2)
    ctx.close_path()


def _draw_hair(ctx, p: Pose):
    """Pelo recogido hacia el moño: flequillo lateral, mechas rubias."""
    ctx.save()
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.clip()
    _hair_path(ctx, p)
    ctx.set_source_rgb(*HAIR)
    ctx.fill_preserve()
    ctx.clip()
    # mechas rubias peinadas hacia el moño
    bx, by = _bun_center(p)
    if p.facing == 2:
        starts = [(-0.85, 0.15), (-0.40, 0.32), (0.10, 0.36), (0.55, 0.30), (0.90, 0.10)]
    elif _profile(p):
        starts = [(-0.80, 0.05), (-0.35, -0.30), (0.20, -0.58), (0.70, -0.60)]
    else:
        starts = [(-0.85, -0.25), (-0.45, -0.52), (0.05, -0.52), (0.50, -0.60), (0.88, -0.30)]
    for i, (sx, sy) in enumerate(starts):
        ctx.move_to(sx, sy)
        ctx.curve_to(sx * 0.85, sy - 0.20, bx + (sx - bx) * 0.45, by + 0.35, bx + sx * 0.15, by + 0.1)
        ctx.set_source_rgb(*(STREAK if i % 2 == 0 else HAIR_DARK))
        ctx.set_line_width(0.085 if i % 2 == 0 else 0.045)
        ctx.stroke()
    # borde del nacimiento del pelo
    ctx.restore()
    ctx.save()
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.clip()
    _hair_path(ctx, p)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(LINE / HEAD_R * 0.45)
    ctx.stroke()
    ctx.restore()


def _draw_face(ctx, p: Pose, ex: Expr):
    lw = LINE / HEAD_R
    side = 0.30 if p.facing else 0.0
    fx = side + p.look_x * 0.10
    fy = p.look_y * 0.08
    sep = 0.30 if not p.facing else 0.24

    openness = max(0.0, min(1.4, ex.eye_open * p.blink))
    for i, sx in enumerate((-sep, sep)):
        cx, cy = sx + fx, 0.02 + fy
        style = ex.eyes
        if style == "wink":
            style = "normal" if i == 0 else "happy"
        if p.blink < 0.3 and style in ("normal", "half"):
            style = "closed"
        _draw_eye(ctx, style, cx, cy, openness, ex, p, lw)

        # ceja (tilt > 0: extremo interior abajo; < 0: arriba)
        raise_ = ex.brow_l if i == 0 else ex.brow_r
        by = -0.30 - raise_ * 0.6 + fy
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

        if ex.tears:
            ctx.move_to(cx + 0.02, cy + 0.10)
            ctx.curve_to(cx + 0.05, cy + 0.35, cx - 0.02, cy + 0.50, cx + 0.03, cy + 0.68)
            ctx.set_source_rgba(*SWEAT, 0.9)
            ctx.set_line_width(0.09)
            ctx.stroke()

    if ex.blush:
        for sx in (-0.52, 0.52):
            ctx.arc(sx + fx * 0.8, 0.24 + fy, 0.11, 0, 2 * math.pi)
            ctx.set_source_rgba(*BLUSH, 0.55)
            ctx.fill()

    mx, my = fx * 0.9, 0.44 + fy
    _draw_mouth(ctx, ex.mouth, mx, my, p.mouth_open, lw)

    if ex.sweat:
        ctx.save()
        ctx.translate(0.78, -0.30)
        ctx.move_to(0, -0.16)
        ctx.curve_to(0.10, 0.0, 0.10, 0.10, 0, 0.10)
        ctx.curve_to(-0.10, 0.10, -0.10, 0.0, 0, -0.16)
        ctx.set_source_rgb(*SWEAT)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(lw * 0.35)
        ctx.stroke()
        ctx.restore()

    if ex.zzz:
        for k, (zx, zy, zs) in enumerate(((0.95, -0.55, 0.22), (1.25, -0.95, 0.30), (1.6, -1.4, 0.38))):
            ctx.move_to(zx, zy); ctx.line_to(zx + zs, zy); ctx.line_to(zx, zy + zs)
            ctx.line_to(zx + zs, zy + zs)
            ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.55); ctx.stroke()


def _heart(ctx, cx, cy, s):
    ctx.move_to(cx, cy + 0.9 * s)
    ctx.curve_to(cx - 1.3 * s, cy - 0.1 * s, cx - 0.7 * s, cy - 1.1 * s, cx, cy - 0.45 * s)
    ctx.curve_to(cx + 0.7 * s, cy - 1.1 * s, cx + 1.3 * s, cy - 0.1 * s, cx, cy + 0.9 * s)
    ctx.close_path()


def _star(ctx, cx, cy, r):
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = math.pi / 5 * k - math.pi / 2
        (ctx.move_to if k == 0 else ctx.line_to)(cx + math.cos(a) * rr, cy + math.sin(a) * rr)
    ctx.close_path()


def _draw_eye(ctx, style, cx, cy, openness, ex: Expr, p: Pose, lw):
    ctx.set_source_rgb(*INK)
    if style == "happy":
        ctx.move_to(cx - 0.12, cy + 0.04)
        ctx.curve_to(cx - 0.06, cy - 0.12, cx + 0.06, cy - 0.12, cx + 0.12, cy + 0.04)
        ctx.set_line_width(lw * 0.85); ctx.stroke()
    elif style == "closed" or openness < 0.12:
        ctx.move_to(cx - 0.12, cy - 0.02)
        ctx.curve_to(cx - 0.06, cy + 0.08, cx + 0.06, cy + 0.08, cx + 0.12, cy - 0.02)
        ctx.set_line_width(lw * 0.8); ctx.stroke()
    elif style == "heart":
        _heart(ctx, cx, cy, 0.15)
        ctx.set_source_rgb(*HEART); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.35); ctx.stroke()
    elif style == "star":
        _star(ctx, cx, cy, 0.17)
        ctx.set_source_rgb(*STREAK); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.35); ctx.stroke()
    elif style == "spiral":
        ctx.move_to(cx, cy)
        for k in range(1, 60):
            a = k * 0.3
            r = 0.0034 * k
            ctx.line_to(cx + math.cos(a) * r, cy + math.sin(a) * r)
        ctx.set_line_width(0.04); ctx.stroke()
    else:
        rx, ry = 0.12 * min(1.15, 0.85 + 0.15 * openness), 0.20 * openness
        ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.fill()
        hr = 0.05 * ex.pupil
        ctx.arc(cx + 0.035 + p.look_x * 0.02, cy - ry * 0.4, hr, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
        if style == "half":   # párpado caído
            ctx.rectangle(cx - 0.16, cy - 0.26, 0.32, 0.24)
            ctx.set_source_rgb(*SKIN); ctx.fill()
            ctx.move_to(cx - 0.15, cy - 0.02); ctx.line_to(cx + 0.15, cy - 0.02)
            ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.7); ctx.stroke()


def _filled_mouth(ctx, lw):
    ctx.set_source_rgb(*INK)
    ctx.fill_preserve()
    ctx.set_line_width(lw * 0.6)
    ctx.stroke()


def _ellipse(ctx, x, y, rx, ry, a0=0.0, a1=2 * math.pi):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, a0, a1); ctx.restore()


def _draw_mouth(ctx, kind, mx, my, open_amt, lw):
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw * 0.8)
    if kind == "talk":
        o = max(0.0, min(1.0, open_amt))
        if o < 0.08:
            kind = "smile"
        else:
            w, h = 0.13 + 0.05 * o, 0.03 + 0.16 * o
            _ellipse(ctx, mx, my + h * 0.3, w, h)
            _filled_mouth(ctx, lw)
            if o > 0.45:
                _ellipse(ctx, mx, my + h * 0.85, w * 0.6, h * 0.35, math.pi, 2 * math.pi)
                ctx.set_source_rgb(*TONGUE); ctx.fill()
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
        _ellipse(ctx, mx, my + 0.17, 0.13, 0.06, math.pi, 2 * math.pi)
        ctx.set_source_rgb(*TONGUE); ctx.fill()
    elif kind == "grin":   # sonrisa con dientes
        ctx.move_to(mx - 0.26, my - 0.04)
        ctx.curve_to(mx - 0.15, my + 0.20, mx + 0.15, my + 0.20, mx + 0.26, my - 0.04)
        ctx.close_path()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.65); ctx.stroke()
        ctx.move_to(mx - 0.22, my + 0.04); ctx.curve_to(mx - 0.1, my + 0.08, mx + 0.1, my + 0.08, mx + 0.22, my + 0.04)
        ctx.set_line_width(lw * 0.35); ctx.stroke()
    elif kind == "open":
        _ellipse(ctx, mx, my + 0.05, 0.17, 0.17); _filled_mouth(ctx, lw)
    elif kind == "o":
        _ellipse(ctx, mx, my + 0.05, 0.09, 0.12); _filled_mouth(ctx, lw)
    elif kind == "scream":
        ctx.move_to(mx - 0.22, my - 0.08)
        ctx.curve_to(mx - 0.10, my - 0.14, mx + 0.10, my - 0.14, mx + 0.22, my - 0.08)
        ctx.curve_to(mx + 0.22, my + 0.30, mx - 0.22, my + 0.30, mx - 0.22, my - 0.08)
        ctx.close_path(); _filled_mouth(ctx, lw)
        _ellipse(ctx, mx, my + 0.20, 0.12, 0.06, math.pi, 2 * math.pi)
        ctx.set_source_rgb(*TONGUE); ctx.fill()
    elif kind == "yawn":
        _ellipse(ctx, mx, my + 0.06, 0.14, 0.22); _filled_mouth(ctx, lw)
    elif kind == "tongue":
        ctx.move_to(mx - 0.20, my + 0.02); ctx.line_to(mx + 0.20, my + 0.02); ctx.stroke()
        ctx.move_to(mx - 0.02, my + 0.02); ctx.line_to(mx - 0.02, my + 0.14)
        ctx.curve_to(mx - 0.02, my + 0.24, mx + 0.16, my + 0.24, mx + 0.16, my + 0.14)
        ctx.line_to(mx + 0.16, my + 0.02); ctx.close_path()
        ctx.set_source_rgb(*TONGUE); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 0.5); ctx.stroke()
    elif kind == "flat":
        ctx.move_to(mx - 0.16, my + 0.04); ctx.line_to(mx + 0.16, my + 0.04); ctx.stroke()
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
