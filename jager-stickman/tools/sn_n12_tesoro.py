"""Short nativo 12 · Los piratas no enterraban tesoros. Enlaza con el vídeo 7 (piratas)."""
from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v3, v7 as V, v9
from jager.fx import back, ease, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, esc, st
from sn_n08_piratas import coin_rain, hat

MUSIC = "jiga_pirata"


def pir(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def con_sombrero(extra=None):
    def f(ctx, lt, jp):
        hat(ctx, jp)
        if extra:
            extra(ctx, lt, jp)
    return f


def escenas(tm):
    hook = dict(cam=(1040, 560, 1.15), bg=lambda c, lt: V.isla(c, lt, True), jag=pir("stop", 840, 900, 1.5, "enfadado"),
                mid=lambda c, lt, jp: V.treasure_chest(c, 1150, 900, 1.1, 1.0, lt, True), front=con_sombrero())
    return [
        esc(tm, 0.0, "El botín", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "El botín", "¿Para qué", (990, 560, 1.05), lambda c, lt: V.bodega(c, lt), pir("contar", 830),
            mid=lambda c, lt, jp: (coin_rain(c, lt, 1000, 1250, 0.2), V.barrel(c, 1180, 900, 1.0, "RON") if lt > 2.2 else None),
            front=con_sombrero()),
        esc(tm, "¿Para qué", "El único", (990, 560, 1.05), lambda c, lt: V.puerto(c, lt), pir("encogerse", 830, ex="picaro"),
            mid=lambda c, lt, jp: V.gallows(c, 1180, 900, lt), front=con_sombrero()),
        esc(tm, "El único", "Enterró", (990, 560, 1.05), lambda c, lt: V.biblioteca(c, lt), pir("explicar_uno", 830),
            mid=lambda c, lt, jp: v9.calendar(c, 1130, 480, 1.0, "KIDD", "1699", back(win(lt, 0.2, 0.6))),
            front=con_sombrero()),
        esc(tm, "Enterró", "Acabó", (1040, 560, 1.1), lambda c, lt: V.isla(c, lt, True), pir("senalar_abajo", 840, ex="sorprendido"),
            mid=lambda c, lt, jp: V.treasure_chest(c, 1150, 900, 1.0, ease(win(lt, 3.0, 3.8)), lt, lt > 3.8),
            front=con_sombrero()),
        esc(tm, "Acabó", "¿Tú", (1000, 520, 1.2), lambda c, lt: V.puerto(c, lt, True), pir("miedo", 860, ex="asustado"),
            mid=lambda c, lt, jp: V.noose(c, 1130, 330, 1.0, 0.3), front=con_sombrero(), sfx=[(0.0, S.boom(0.6), 0.5)]),
        esc(tm, "¿Tú", "Así que", (990, 560, 1.0), lambda c, lt: V.bodega(c, lt), pir("senalar", 830, ex="picaro"),
            mid=lambda c, lt, jp: V.treasure_chest(c, 1160, 900, 0.9, 1.0, lt), front=con_sombrero()),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Los piratas"), st("VAS A CAVAR PARA NADA", 540, 280, 76, WHITE, -3, RED)),
        (T("Los piratas"), T("Casi"), st("NO ENTERRABAN TESOROS", 540, 300, 84, YEL, 3)),
        (T("Casi"), T("El botín"), st("CASI NUNCA", 540, 300, 120, YEL, 3)),
        (T("El botín"), T("¿Para qué"), st("SE LO GASTABAN", 540, 300, 110, YEL, -3)),
        (T("¿Para qué"), T("El único"), st("¿Y SI MAÑANA TE AHORCAN?", 540, 300, 74, WHITE, 3, DARK)),
        (T("El único"), T("Enterró"), st("CAPITÁN KIDD · 1699", 540, 300, 90, YEL, -4)),
        (T("Enterró"), T("y lo"), st("ISLA DE NUEVA YORK", 540, 300, 94, WHITE, 3)),
        (T("y lo"), T("Acabó"), st("PRUEBA EN SU JUICIO", 540, 300, 90, YEL, -3)),
        (T("Acabó"), T("¿Tú"), st("A LA HORCA", 540, 300, 130, RED, 3, DARK)),
    ] + cierre(T, end, ["¿ENTERRAR", "O GASTAR?"], "¿Tú", "El día", "Así que", "¿SOBREVIVIRÍAS COMO PIRATA?") + [
        (T("Así que"), end, st("VAS A CAVAR PARA NADA", 540, 280, 76, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("El botín"), S.pop(), 0.5), (T("Acabó"), S.stamp_hit(), 0.5), (T("¿Tú"), S.pop(), 0.7)]
