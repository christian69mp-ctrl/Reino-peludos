"""Short nativo 14 · Dos bañeras para 700 pasajeros. Enlaza con el vídeo 11 (Titanic)."""
from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v11 as V, v9
from jager.fx import back, ease, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, cierre_estreno, esc, st

MUSIC = "vals_titanic"


def j(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def gorra(ctx, lt, jp):
    V.flat_cap(ctx, jp)


def escenas(tm):
    hook = dict(cam=(1040, 560, 1.15), bg=lambda c, lt: V.camarote(c, lt), jag=j("stop", 840, 900, 1.5, "enfadado"),
                mid=lambda c, lt, jp: V.bathtub(c, 1170, 900, 1.0), front=gorra)
    return [
        esc(tm, 0.0, "Había", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Había", "Dos.", (1000, 560, 1.05), lambda c, lt: V.comedor_tercera(c, lt), j("contar", 830),
            mid=lambda c, lt, jp: (V.bathtub(c, 1110, 900, 0.7), V.bathtub(c, 1260, 900, 0.7) if lt > 1.0 else None), front=gorra),
        esc(tm, "Dos.", "Mientras,", (960, 540, 1.7), lambda c, lt: F.fondo_oscuro(c, lt, 0.4), show=False,
            mid=lambda c, lt, jp: v9.calendar(c, 960, 540, 1.3, "BAÑERAS", "2", 1.0), sfx=[(0.0, S.boom(0.6), 0.5)]),
        esc(tm, "Mientras,", "Y aun así,", (1000, 560, 1.05), lambda c, lt: V.cubierta_primera(c, lt), j("chulo", 830, ex="chulo"),
            mid=lambda c, lt, jp: V.pool(c, 1170, 900, 0.9, lt)),
        esc(tm, "Y aun así,", "El problema", (1000, 560, 1.05), lambda c, lt: V.comedor_tercera(c, lt), j("pulgar_arriba", 830, ex="feliz"),
            mid=lambda c, lt, jp: V.bunk_bed(c, 1180, 900, 0.9), front=gorra),
        esc(tm, "El problema", "cuando", (1000, 520, 1.1), lambda c, lt: V.oceano_noche(c, lt), show=False,
            mid=lambda c, lt, jp: (V.titanic(c, 900, 640, 0.8, lt, 1.0), V.iceberg(c, 1250, 660, 0.8, lt, False))),
        esc(tm, "cuando", "¿Tú", (1000, 560, 1.05), lambda c, lt: V.cubierta_noche(c, lt, 0.05), j("miedo", 830, ex="asustado"),
            mid=lambda c, lt, jp: V.lifeboat(c, 1180, 700, 0.9, 20, 40, lt), front=gorra),
        esc(tm, "¿Tú", "Y ya", (990, 560, 1.0), lambda c, lt: V.camarote(c, lt), j("senalar", 830, ex="picaro"), front=gorra),
        esc(tm, "Y ya", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Había"), st("BAÑERA PARA 700", 540, 280, 100, WHITE, -3, RED)),
        (T("Había"), T("Dos."), st("2 BAÑERAS EN TERCERA", 540, 300, 84, YEL, 3)),
        (T("Para más"), T("Mientras,"), st("PARA +700 PASAJEROS", 540, 300, 90, WHITE, -3, DARK)),
        (T("Mientras,"), T("Y aun así,"), st("PRIMERA: PISCINA", 540, 300, 100, YEL, -4)),
        (T("Y aun así,"), T("El problema"), st("Y ERA DE LO MEJORCITO", 540, 300, 80, WHITE, 3)),
        (T("El problema"), T("cuando"), st("23:40", 540, 300, 160, RED, -4, DARK)),
        (T("cuando"), T("¿Tú"), st("BOTES PARA LA MITAD", 540, 300, 90, YEL, 3)),
    ] + cierre_estreno(T, end, ["¿PRIMERA", "O TERCERA?"], "¿Tú", "¿Tú", "Y ya", "VÍDEO COMPLETO: 5 DE ENERO") + [
        (T("Y ya"), end, st("BAÑERA PARA 700", 540, 280, 100, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Mientras,"), S.pop(), 0.5), (T("El problema"), S.boom(0.7), 0.5), (T("¿Tú"), S.pop(), 0.7)]
