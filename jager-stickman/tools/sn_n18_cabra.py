"""Short nativo 18 · Secuela de Krampus: la cabra de Navidad. Enlaza con el vídeo 6 (vikingos, 22-12)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v6 as V
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st
from sn_n02_krampus import krampus

MUSIC = "saga_nordica"
STRAW = (0.88, 0.72, 0.36)
STRAW_D = (0.62, 0.46, 0.18)
INK = (0.1, 0.09, 0.1)


def cabra(ctx, x, ground, s=1.0, lt=0.0, facing=1, straw=True, col=None, bob=True):
    """Cabra de Navidad: de paja con lazos rojos (julbock) o de pelo (cabras de Thor)."""
    body = col or (STRAW if straw else (0.85, 0.85, 0.82))
    dark = STRAW_D if straw else (0.45, 0.42, 0.40)
    b = 6 * math.sin(lt * 5) if bob else 0
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    ctx.set_line_join(1); ctx.set_line_cap(1)
    for lx in (-95, -60, 60, 95):                      # patas
        ctx.move_to(lx, -150); ctx.line_to(lx + 4, 0)
        ctx.set_source_rgb(*dark); ctx.set_line_width(20); ctx.stroke()
    ctx.save(); ctx.translate(0, -200 + b); ctx.scale(1.0, 0.55)   # cuerpo
    ctx.arc(0, 0, 135, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*body); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if straw:                                          # rayas de paja + lazos rojos
        for k in range(-4, 5):
            ctx.move_to(k * 28 - 10, -238 + b); ctx.line_to(k * 28 + 10, -165 + b)
            ctx.set_source_rgb(*dark); ctx.set_line_width(3); ctx.stroke()
        for rx in (-70, 70):
            ctx.rectangle(rx - 9, -270 + b, 18, 140); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.move_to(-130, -215 + b); ctx.line_to(-175, -250 + b)          # cola
    ctx.set_source_rgb(*dark); ctx.set_line_width(14); ctx.stroke()
    hx, hy = 150, -300 + b                             # cuello y cabeza
    ctx.move_to(95, -215 + b); ctx.line_to(hx - 10, hy + 30)
    ctx.set_source_rgb(*body); ctx.set_line_width(46); ctx.stroke()
    ctx.save(); ctx.translate(hx + 20, hy); ctx.rotate(0.35); ctx.scale(1.0, 0.62)
    ctx.arc(0, 0, 55, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*body); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for sgn, off in ((1, 0), (-1, -18)):              # cuernos
        ctx.move_to(hx + off, hy - 25)
        ctx.curve_to(hx - 30 + off, hy - 110, hx - 110 + off, hy - 110, hx - 120 + off, hy - 40)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(hx + off, hy - 25)
        ctx.curve_to(hx - 30 + off, hy - 110, hx - 110 + off, hy - 110, hx - 120 + off, hy - 40)
        ctx.set_source_rgb(*(0.95, 0.9, 0.8)); ctx.set_line_width(9); ctx.stroke()
    ctx.arc(hx + 25, hy - 8, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()     # ojo
    ctx.move_to(hx + 55, hy + 30); ctx.line_to(hx + 45, hy + 75); ctx.line_to(hx + 70, hy + 40)  # barba
    ctx.set_source_rgb(*dark); ctx.fill()
    if straw:
        ctx.arc(hx - 5, hy + 25, 14, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.restore()


def gorro_cabra(ctx, lt, jp):
    """Jager disfrazado de cabra: cuernos y orejas sobre la cabeza."""
    hx, hy = world_joints(jp)["head"]
    r = 46 * jp.scale / 1.9 * 1.25
    for sgn in (-1, 1):
        ctx.move_to(hx + sgn * r * 0.35, hy - r * 0.8)
        ctx.curve_to(hx + sgn * r * 0.6, hy - r * 2.0, hx + sgn * r * 1.5, hy - r * 1.9, hx + sgn * r * 1.6, hy - r * 1.1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.34); ctx.stroke()
        ctx.move_to(hx + sgn * r * 0.35, hy - r * 0.8)
        ctx.curve_to(hx + sgn * r * 0.6, hy - r * 2.0, hx + sgn * r * 1.5, hy - r * 1.9, hx + sgn * r * 1.6, hy - r * 1.1)
        ctx.set_source_rgb(0.95, 0.9, 0.8); ctx.set_line_width(r * 0.2); ctx.stroke()
        ctx.save(); ctx.translate(hx + sgn * r * 1.05, hy - r * 0.35); ctx.rotate(sgn * 0.5); ctx.scale(1, 0.45)
        ctx.arc(0, 0, r * 0.42, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*STRAW); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def jag(name, x=820, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def puerta(c, lt, open_t=0.4):
    F.casa_madera(c, lt, 0.25)
    P.door(c, 1190, 900, ease_out(win(lt, open_t, open_t + 0.5)))


def thor(c, x, lt, s=1.6, expr="feliz"):
    V.viking(c, x, 900, lt, s, -1, expr, name=None)
    V.thor_hammer(c, x - 75 * s / 1.6, 735, 1.0 * s / 1.6)


def escenas(tm):
    hook = dict(cam=(1010, 560, 1.05), bg=lambda c, lt: puerta(c, lt, 0.2), jag=jag("miedo", 850, 900, 1.4, "asustado"),
                mid=lambda c, lt, jp: krampus(c, pose("jarras", Pose(x=1180, ground=900, scale=1.45, facing=-1, expr="enfadado")),
                                              lt, 0.5 + 0.3 * math.sin(lt * 6), sack=2))
    return [
        esc(tm, 0.0, "En el norte,", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "En el norte,", "En Suecia", (1010, 560, 1.05), lambda c, lt: puerta(c, lt, -1), jag("sorpresa", 850, ex="sorprendido"),
            mid=lambda c, lt, jp: cabra(c, lerp(1400, 1150, ease_out(win(lt, 0.0, 0.7))), 900, 0.7, lt, -1)),
        esc(tm, "En Suecia", "Y durante", (1000, 560, 1.05), lambda c, lt: F.aldea_nevada(c, lt), jag("explicar", 840, ex="feliz"),
            mid=lambda c, lt, jp: (cabra(c, 1150, 900, 0.7, lt, -1),
                                   P.gift(c, 1010, 870, 1.0 * back(win(lt, 1.2, 1.6))),
                                   P.gift(c, 1080, 885, 0.8 * back(win(lt, 1.5, 1.9)), (0.85, 0.2, 0.2)))),
        esc(tm, "Y durante", "¿De dónde", (1000, 560, 1.05), lambda c, lt: F.aldea_nevada(c, lt),
            lambda lt: pose("saludo", Pose(x=900, ground=900, scale=1.45), expr="picaro").copy(hip_lift=12 * abs(math.sin(lt * 4))),
            mid=lambda c, lt, jp: P.door(c, 1150, 900, 0.8), front=gorro_cabra),
        esc(tm, "¿De dónde", "el dios", (1000, 540, 1.05), lambda c, lt: V.fiordo(c, lt, 1.0, 0.3), jag("pensando", 850, ex="pensativo"),
            mid=lambda c, lt, jp: V.drakkar(c, 1170, 780, 0.6, lt, True, 0.5, -1)),
        esc(tm, "el dios", "y cuando", (1000, 560, 1.0), lambda c, lt: V.fiordo(c, lt, 1.0, 0.6), None,
            mid=lambda c, lt, jp: (cabra(c, 1090 + 20 * math.sin(lt * 2), 900, 0.5, lt, -1, straw=False),
                                   cabra(c, 1210 + 20 * math.sin(lt * 2), 900, 0.5, lt + 0.4, -1, straw=False, col=(0.55, 0.50, 0.46)),
                                   thor(c, 870, lt, 1.4))),
        esc(tm, "y cuando", "Al día", (1000, 560, 1.05), lambda c, lt: V.casa_larga(c, lt, 0.2), jag("flipando", 840, ex="asco"),
            mid=lambda c, lt, jp: (thor(c, 1170, lt, 1.4, "riendo"), P.fire(c, 1010, 900, 160, 130, lt))),
        esc(tm, "Al día", "¿Tú", (1000, 560, 1.05), lambda c, lt: V.fiordo(c, lt, 1.0, 0.0), jag("sorpresa", 840, ex="flipando"),
            mid=lambda c, lt, jp: (thor(c, 1040, lt, 1.3),
                                   cabra(c, 1210, 900, 0.5 * back(win(lt, 1.2, 1.7)), lt, -1, straw=False)),
            sfx=[(1.1, S.boom(0.5), 0.5)]),
        esc(tm, "¿Tú", "Así que", (1000, 560, 1.05), lambda c, lt: puerta(c, lt, -1), jag("senalar", 830, ex="picaro"),
            mid=lambda c, lt, jp: (krampus(c, pose("jarras", Pose(x=1120, ground=900, scale=1.2, facing=-1, expr="enfadado")), lt, 0.3),
                                   cabra(c, 1250, 900, 0.5, lt, -1))),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En el norte,"), st("PEOR QUE KRAMPUS", 540, 280, 96, WHITE, -3, RED)),
        (T("En el norte,"), T("En Suecia"), st("UNA CABRA", 540, 300, 140, YEL, 3)),
        (T("En Suecia"), T("Y durante"), st("TRAÍA LOS REGALOS", 540, 300, 84, WHITE, -3)),
        (T("Y durante"), T("¿De dónde"), st("DISFRAZADOS DE CABRA", 540, 300, 78, YEL, 3)),
        (T("¿De dónde"), T("el dios"), st("¿VIKINGOS?", 540, 300, 130, WHITE, -4, DARK)),
        (T("el dios"), T("y cuando"), st("THOR Y SUS 2 CABRAS", 540, 300, 84, YEL, 3)),
        (T("y cuando"), T("Al día"), st("…SE LAS COMÍA", 540, 300, 110, RED, -3, DARK)),
        (T("Al día"), T("¿Tú"), st("Y LAS RESUCITABA", 540, 300, 92, YEL, 3)),
    ] + cierre_estreno(T, end, ["¿KRAMPUS", "O LA CABRA?"], "¿Tú", "¿Tú", "Así que", "VIKINGOS: MAÑANA 19:00") + [
        (T("Comenta."), T("Así que"), st("GUÁRDALO PARA NOCHEBUENA", 540, 1600, 58, YEL, 2, DARK)),
        (T("Así que"), end, st("PEOR QUE KRAMPUS", 540, 280, 96, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("En el norte,"), S.pop(), 0.6), (T("y cuando"), S.boom(0.6), 0.5), (T("¿Tú"), S.pop(), 0.7)]
