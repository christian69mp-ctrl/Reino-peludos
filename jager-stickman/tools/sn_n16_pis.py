"""Short nativo 16 · En Roma lavaban la ropa con pis. Enlaza con el vídeo 10 (trabajos asquerosos)."""
from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v10 as V, v9
from jager.fx import back, ease, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, cierre_estreno, esc, st

MUSIC = "polka_asco"


def j(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    hook = dict(cam=(1040, 560, 1.15), bg=lambda c, lt: V.fullonica(c, lt), jag=j("stop", 840, 900, 1.5, "asco"),
                mid=lambda c, lt, jp: (V.tub_pee(c, 1170, 900, 1.0, lt), V.stink(c, 1170, 640, lt)))
    return [
        esc(tm, 0.0, "Los lavanderos", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Los lavanderos", "El amoniaco", (1000, 560, 1.05), lambda c, lt: F.roma(c, lt, 0.0), j("explicar_uno", 830),
            mid=lambda c, lt, jp: (V.amphora(c, 1130, 780, 1.0), V.amphora(c, 1250, 800, 0.8), V.flies(c, 1180, 650, lt))),
        esc(tm, "El amoniaco", "Luego", (1000, 560, 1.05), lambda c, lt: V.fullonica(c, lt), j("presentar", 830, ex="feliz"),
            mid=lambda c, lt, jp: V.urine_flask(c, 1150, 640, 1.2, lt, 0.8)),
        esc(tm, "Luego", "El negocio", (1000, 520, 1.2),
            lambda c, lt: V.fullonica(c, lt), show=False,
            mid=lambda c, lt, jp: V.tub_pee(c, 1000, 900, 1.3, lt, 0.6)),
        esc(tm, "El negocio", "Y cuando", (1000, 560, 1.05), lambda c, lt: F.roma(c, lt, 0.0),
            lambda lt: pose("chulo", Pose(x=830, ground=900, scale=1.45), expr="chulo"),
            mid=lambda c, lt, jp: V.coin(c, 1150, 520, 70 * back(win(lt, 0.3, 0.8)), "IVA")),
        esc(tm, "Y cuando", "¿Te pondrías", (1000, 560, 1.05), lambda c, lt: F.roma(c, lt, 0.0), j("senalarse", 830, ex="chulo"),
            mid=lambda c, lt, jp: V.coin(c, 1150, 520, 70, "$")),
        esc(tm, "¿Te pondrías", "Así que", (990, 560, 1.0), lambda c, lt: V.fullonica(c, lt), j("senalar", 830, ex="picaro"),
            mid=lambda c, lt, jp: V.stink(c, 1150, 640, lt)),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Allí"), st("TU ROPA OLERÍA A PIS", 540, 280, 84, WHITE, -3, RED)),
        (T("Allí"), T("Los lavanderos"), st("NO USABAN JABÓN", 540, 300, 100, YEL, 3)),
        (T("Los lavanderos"), T("El amoniaco"), st("RECOGIDO EN LA CALLE", 540, 300, 86, YEL, 3)),
        (T("El amoniaco"), T("Luego"), st("AMONIACO = QUITAGRASAS", 540, 300, 76, WHITE, -3, DARK)),
        (T("Luego"), T("El negocio"), st("¡Y LO PISABAN!", 540, 300, 120, YEL, -4)),
        (T("El negocio"), T("Y cuando"), st("IMPUESTO AL PIS", 540, 300, 110, WHITE, 3, RED)),
        (T("el dinero"), T("¿Te pondrías"), st("«EL DINERO NO HUELE»", 540, 300, 90, YEL, -3)),
    ] + cierre_estreno(T, end, ["¿TE PONDRÍAS", "ESA TOGA?"], "¿Te pondrías", "¿Te pondrías", "Así que", "VÍDEO COMPLETO: 2 DE ENERO") + [
        (T("Así que"), end, st("TU ROPA OLERÍA A PIS", 540, 280, 84, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Luego"), S.pop(), 0.5), (T("el dinero"), S.stamp_hit(), 0.5), (T("¿Te pondrías"), S.pop(), 0.7)]
