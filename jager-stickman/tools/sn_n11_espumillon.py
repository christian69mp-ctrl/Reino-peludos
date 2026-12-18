"""Short nativo 11 · El espumillón era de plomo. Enlaza con el vídeo 3 (regalos peligrosos)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import fondos as F
from jager import v3, v9
from jager.fx import back, ease, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, esc, st

MUSIC = "swing_jugueteria"
SILVER = (0.80, 0.82, 0.86)


def arbol(ctx, lt, col=SILVER, dark=0.0):
    F.salon(ctx, lt, dark)
    F._tree(ctx, 1180, 880, 1.25, lt)
    for k, (yy, ww) in enumerate(((560, 120), (660, 200), (760, 280))):
        v3.tinsel_strands(ctx, 1180, yy, ww, 7 + 2 * k, 60, lt, 0.5, col)


def escenas(tm):
    T = tm.at
    hook = dict(cam=(1060, 560, 1.15), bg=arbol, jag=("flipando", 860, 900, 1.5, "flipando"))
    return [
        esc(tm, 0.0, "Durante", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Durante", "Sí,", (990, 560, 1.05), arbol, ("explicar_uno", 830, 900, 1.45, "hablando"),
            mid=lambda c, lt, jp: v3.element_tile(c, 1130, 360, 1.0 * back(win(lt, 0.3, 0.7)), "Pb", 82, "PLOMO", "207,2")),
        esc(tm, "Sí,", "Brillaba", (960, 540, 1.8), lambda c, lt: F.fondo_oscuro(c, lt, 0.5),
            mid=lambda c, lt, jp: v3.element_tile(c, 960, 440, 0.9, "Pb", 82, "PLOMO", "207,2", (0.85, 0.35, 0.30)),
            sfx=[(0.0, S.boom(0.6), 0.5)]),
        esc(tm, "Brillaba", "En mil", (1060, 600, 1.2), arbol, ("sorpresa", 860, 900, 1.5, "asustado"),
            front=lambda c, lt, jp: v3.tinsel_strands(c, 900, 520, 90, 5, 160, lt, 1.0, SILVER) if lt > 2.5 else None),
        esc(tm, "En mil", "Y el primero", (990, 560, 1.05), lambda c, lt: F.salon(c, lt, 0.2), ("stop", 830, 900, 1.45, "enfadado"),
            mid=lambda c, lt, jp: (v9.calendar(c, 1110, 470, 1.0, "EE. UU.", "1972", back(win(lt, 0.2, 0.6))),
                                    v3.ban_sign(c, 1110, 700, 120, win(lt, 2.0, 2.5)))),
        esc(tm, "Y el primero", "¿Tú", (1060, 560, 1.15),
            lambda c, lt: arbol(c, lt, SILVER if lt < 3.6 else (0.30, 0.30, 0.32)),
            lambda lt: pose("presentar" if lt < 3.6 else "facepalm", Pose(x=860, ground=900, scale=1.5),
                            expr="feliz" if lt < 3.6 else "aburrido")),
        esc(tm, "¿Tú", "Así que", (990, 560, 1.0), arbol, ("senalar", 830, 900, 1.45, "picaro")),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("El espumillón"), st("TU ÁRBOL TE ENVENENABA", 540, 280, 70, WHITE, -3, RED)),
        (T("El espumillón"), T("Durante"), st("NO ERA DE PLÁSTICO", 540, 300, 96, YEL, 3)),
        (T("Durante"), T("Sí,"), st("ERA DE PLOMO", 540, 300, 120, YEL, 3)),
        (T("Brillaba"), T("y los"), st("BRILLABA MÁS", 540, 300, 110, WHITE, -3)),
        (T("y los"), T("En mil"), st("LOS NIÑOS LO CHUPABAN", 540, 300, 84, RED, 3, DARK)),
        (T("En mil"), T("Y el primero"), st("1972: ¡FUERA!", 540, 300, 120, YEL, -4)),
        (T("Y el primero"), T("Precioso"), st("PLATA DE VERDAD", 540, 300, 104, WHITE, 3)),
        (T("Precioso"), T("¿Tú"), st("…Y SE PONÍA NEGRO", 540, 300, 96, YEL, -3)),
    ] + cierre(T, end, ["¿ESPUMILLÓN", "O BOLAS?"], "¿Tú", "La lista", "Así que", "LOS 10 REGALOS MÁS PELIGROSOS") + [
        (T("Así que"), end, st("TU ÁRBOL TE ENVENENABA", 540, 280, 70, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Sí,"), S.boom(0.6), 0.5), (T("En mil"), S.stamp_hit(), 0.5), (T("¿Tú"), S.pop(), 0.7)]
