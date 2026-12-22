"""Short c8 · ¿Por qué te da hipo? (L1 cuerpo · Short H; la teoría de los renacuajos se cuenta como teoría)."""
import math

from jager import Pose, pose
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401
from jager.fx import text_center

FORMATO = "palabra"


def salon(c, lt):
    V.dormitorio(c, lt)


def hipo_j(x=900, ex="sorprendido"):
    def f(lt):
        hop = 40 * max(0.0, math.sin(lt * 5.2)) ** 8
        return pose("sorpresa", Pose(x=x, ground=900 - hop, scale=1.45), expr=ex)
    return f


def hic(c, lt, x=1150, y=330):
    a = max(0.0, math.sin(lt * 5.2)) ** 6
    text_center(c, "¡HIC!", x, y - 30 * a, 90 + 30 * a, YEL, "Inter Display", outline=12, alpha=0.3 + 0.7 * a)


def escenas(tm):
    hook = dict(cam=CAM, bg=salon, jag=hipo_j(), mid=lambda c, lt, jp: hic(c, lt))

    def tiron(c, lt, jp):
        V.torso_diafragma(c, 1010, 500, 0.68, max(0.0, math.sin(lt * 4)) ** 4, 0.0, lt)

    def tapita(c, lt, jp):
        V.torso_diafragma(c, 1010, 500, 0.68, 1.0, win(lt, 0.3, 0.6), lt)

    def ruido(c, lt, jp):
        V.torso_diafragma(c, 1010, 540, 0.6, 1.0, 1.0, lt)
        text_center(c, "¡HIC!", 1010, 250, 150 * pop(lt) + 1, YEL, "Inter Display", outline=14)

    def renacuajo(c, lt, jp):
        V.renacuajo(c, 1030, 430, 1.4, lt, win(lt, 0.5, 1.0))

    def bebe(c, lt, jp):
        V.tripa_bebe(c, 1010, 440, 0.85, lt, 1.0)

    return [
        esc(tm, 0.0, "Tu diafragma", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Tu diafragma", "y una", CAMC, lab, None, mid=tiron),
        esc(tm, "y una", "Ese es", CAMC, lab, None, mid=tapita),
        esc(tm, "Ese es", "Y hay", CAMC, lab, None, mid=ruido, sfx=[(0.0, S.pop(220, 120, 0.3), 0.8)]),
        esc(tm, "Y hay", "sería", CAM, lab, j("pensando", 900, 900, 1.45, "pensativo")),
        esc(tm, "sería", "No está", CAMC, lambda c, lt: V.agua(c, lt), None, mid=renacuajo),
        esc(tm, "No está", "pero los", CAM, lab, j("encogerse", 900, 900, 1.45, "pensativo"), sfx=[(0.2, S.stamp_hit(), 0.5)]),
        esc(tm, "pero los", "¿Tu truco", CAMC, lab, None, mid=bebe),
        esc(tm, "¿Tu truco", "por qué le", CAM, salon, j("shh", 880, 900, 1.45, "nervioso")),
        esc(tm, "por qué le", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Tu diafragma"), st("¿POR QUÉ EL HIPO?", 540, 280, 104, WHITE, -3, RED)),
        (T("Tu diafragma"), T("y una"), st("EL DIAFRAGMA DA UN TIRÓN", 540, 290, 64, YEL, 3, DARK)),
        (T("y una"), T("Ese es"), st("LA GARGANTA SE CIERRA", 540, 290, 76, WHITE, -3, DARK)),
        (T("Y hay"), T("sería"), st("TEORÍA RARA", 540, 290, 104, YEL, 3, DARK)),
        (T("sería"), T("No está"), st("¿UN RESTO DE RENACUAJO?", 540, 290, 72, WHITE, -3, DARK)),
        (T("No está"), T("pero los"), st("NO DEMOSTRADO", 540, 290, 100, WHITE, 3, RED)),
        (T("pero los"), T("¿Tu truco"), st("HIPO ANTES DE NACER", 540, 290, 84, YEL, -3, DARK)),
    ] + cierre(T, end, ["¿TU TRUCO", "PARA QUITARLO?"], "¿Tu truco", "Y mándaselo", "por qué le") + [
        share(T, "Y mándaselo", "por qué le", "MÁNDASELO A QUIEN TIENE HIPO AHORA MISMO"),
        (T("por qué le"), end, st("¿POR QUÉ EL HIPO?", 540, 280, 104, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("sería"), S.whoosh(0.5), 0.5), (T("pero los"), S.pop(), 0.6), (T("¿Tu truco"), S.pop(), 0.7)]
