"""Short nativo 17 · La crema de belleza con radio. Enlaza con el vídeo 12 (modas peligrosas)."""
from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v12 as V, v3, v9
from jager.fx import back, ease, glow, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, cierre_estreno, esc, st

MUSIC = "minueto_moda"


def j(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    hook = dict(cam=(1040, 560, 1.15), bg=lambda c, lt: V.fabrica_relojes(c, lt, 0.85), jag=j("flipando", 840, 900, 1.5, "flipando"),
                mid=lambda c, lt, jp: V.radium_jar(c, 1170, 560, 1.1, "CREMA", lt))
    return [
        esc(tm, 0.0, "Sí,", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Sí,", "En los", (960, 540, 1.7), lambda c, lt: F.fondo_oscuro(c, lt, 0.3), show=False,
            mid=lambda c, lt, jp: v3.element_tile(c, 960, 480, 0.8, "Ra", 88, "RADIO", "226", (0.55, 0.85, 0.45))),
        esc(tm, "En los", "En Francia,", (1000, 560, 1.05), lambda c, lt: V.salon_victoriano(c, lt), j("presentar", 830, ex="feliz"),
            mid=lambda c, lt, jp: (V.radium_jar(c, 1100, 560, 0.8, "POLVOS", lt), V.radium_jar(c, 1250, 560, 0.8, "AGUA", lt) if lt > 2.0 else None)),
        esc(tm, "En Francia,", "Mientras,", (1000, 560, 1.05), lambda c, lt: V.salon_victoriano(c, lt), j("senalar", 830, ex="hablando"),
            mid=lambda c, lt, jp: V.radium_jar(c, 1170, 560, 1.1, "CREMA", lt)),
        esc(tm, "Mientras,", "Se las", (1000, 560, 1.05), lambda c, lt: V.fabrica_relojes(c, lt, 0.3), j("triste", 830, ex="triste"),
            mid=lambda c, lt, jp: V.watch_dial(c, 1160, 560, 1.2, 1.0, lt)),
        esc(tm, "Se las", "¿Te habrías echado", (1000, 540, 1.2), lambda c, lt: V.fabrica_relojes(c, lt, 0.9), show=False,
            mid=lambda c, lt, jp: (V.watch_dial(c, 880, 520, 1.0, 1.0, lt), V.watch_dial(c, 1120, 520, 1.0, 1.0, lt))),
        esc(tm, "¿Te habrías echado", "Así que", (990, 560, 1.0), lambda c, lt: V.salon_victoriano(c, lt), j("senalar", 830, ex="picaro"),
            mid=lambda c, lt, jp: V.radium_jar(c, 1170, 560, 1.0, "CREMA", lt)),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Sí,"), st("RADIO EN TU CARA", 540, 280, 96, WHITE, -3, RED)),
        (T("Sí,"), T("En los"), st("RADIACTIVO", 540, 300, 130, YEL, -4)),
        (T("En los"), T("cremas,"), st("AÑOS 20 Y 30", 540, 300, 120, WHITE, 3)),
        (T("cremas,"), T("En Francia,"), st("¡HASTA AGUA CON RADIO!", 540, 300, 80, YEL, -3)),
        (T("En Francia,"), T("Mientras,"), st("COSMÉTICA CON RADIO", 540, 300, 86, WHITE, 3, DARK)),
        (T("Mientras,"), T("Se las"), st("PINTABAN RELOJES", 540, 300, 100, YEL, -3)),
        (T("Se las"), T("¿Te habrías echado"), st("LAS CHICAS DEL RADIO", 540, 300, 88, WHITE, 3, RED)),
    ] + cierre_estreno(T, end, ["¿TE LA", "HABRÍAS ECHADO?"], "¿Te habrías echado", "¿Te habrías echado", "Así que", "VÍDEO COMPLETO: 8 DE ENERO") + [
        (T("Así que"), end, st("RADIO EN TU CARA", 540, 280, 96, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Sí,"), S.boom(0.6), 0.5), (T("Se las"), S.stamp_hit(), 0.5), (T("¿Te habrías echado"), S.pop(), 0.7)]
