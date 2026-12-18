"""Short nativo 13 · Los cavernícolas no vivían en cuevas. Enlaza con el vídeo 8 (Prehistoria)."""
from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v3, v8 as V, v9
from jager.fx import back, ease, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, esc, st

MUSIC = "tribal_hielo"


def cav(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def capa(ctx, lt, jp):
    V.fur_cape(ctx, jp)


def escenas(tm):
    hook = dict(cam=(1040, 560, 1.15), bg=lambda c, lt: V.cueva_interior(c, lt, 0.45), jag=cav("miedo", 830, 900, 1.5, "asustado"),
                mid=lambda c, lt, jp: V.wolf(c, 1200, 900, 1.5, lt, -1, 0.0, 1.0, (0.40, 0.30, 0.22)),
                front=capa)
    return [
        esc(tm, 0.0, "Por eso", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Por eso", "Las cuevas", (1000, 560, 1.1), lambda c, lt: V.tundra(c, lt, 0.4), cav("encogerse", 840, ex="picaro"),
            mid=lambda c, lt, jp: V.skin_hut(c, 1180, 900, 1.0), front=capa),
        esc(tm, "Las cuevas", "Lo normal", (990, 560, 1.05), lambda c, lt: V.cueva_interior(c, lt, 0.35), cav("miedo", 830, ex="asustado"),
            mid=lambda c, lt, jp: V.wolf(c, 1180, 900, 1.0, lt, -1, 0.0, 1.0, (0.40, 0.30, 0.22)) if lt > 2.0 else None, front=capa),
        esc(tm, "Lo normal", "Algunas,", (1000, 560, 1.05), lambda c, lt: V.refugio(c, lt), cav("presentar", 830, ex="feliz"), front=capa),
        esc(tm, "Algunas,", "Y al fondo", (1000, 560, 1.05), lambda c, lt: V.tundra(c, lt, 0.5), cav("flipando", 830, ex="flipando"),
            mid=lambda c, lt, jp: V.mammoth_hut(c, 1180, 900, 1.0 * back(win(lt, 0.2, 0.7))), front=capa),
        esc(tm, "Y al fondo", "Como en", (960, 540, 1.15), lambda c, lt: V.cueva_interior(c, lt, 0.7, 1150, 600, ease(win(lt, 1.5, 3.5)), 0.6),
            cav("senalar_arriba", 860, ex="sorprendido"), mid=lambda c, lt, jp: V.stone_lamp(c, 1000, 760, 1.0, lt), front=capa),
        esc(tm, "Como en", "O sea,", (960, 520, 1.4), lambda c, lt: V.cueva_interior(c, lt, 1.0, 960, 500, 1.0, 1.0),
            mid=lambda c, lt, jp: V.bison_painting(c, 960, 430, 1.2, 1.0, lt)),
        esc(tm, "O sea,", "¿Tú", (990, 560, 1.05), lambda c, lt: V.cueva_interior(c, lt, 1.0, 1150, 600, 1.0, 1.0),
            cav("presentar", 830, ex="chulo"), front=capa),
        esc(tm, "¿Tú", "Y aunque", (1000, 560, 1.0), lambda c, lt: V.tundra(c, lt, 0.5), cav("senalar", 830, ex="picaro"),
            mid=lambda c, lt, jp: V.mammoth_hut(c, 1190, 900, 0.9), front=capa),
        esc(tm, "Y aunque", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Por eso"), st("TE DESPERTARÍA UN OSO", 540, 280, 76, WHITE, -3, RED)),
        (T("Por eso"), T("Bueno,"), st("NO VIVÍAN EN CUEVAS", 540, 300, 88, YEL, 3)),
        (T("Las cuevas"), T("y en"), st("FRÍAS Y OSCURAS", 540, 300, 104, YEL, 3)),
        (T("y en"), T("Lo normal"), st("¡Y CON OSOS!", 540, 300, 120, RED, -3, DARK)),
        (T("Lo normal"), T("Algunas,"), st("EN LA ENTRADA", 540, 300, 110, YEL, -4)),
        (T("Algunas,"), T("Y al fondo"), st("CABAÑAS DE HUESO DE MAMUT", 540, 300, 70, WHITE, 3)),
        (T("Y al fondo"), T("Como en"), st("AL FONDO, A PINTAR", 540, 300, 96, YEL, -3)),
        (T("Como en"), T("O sea,"), st("ALTAMIRA · 36.000 AÑOS", 540, 300, 80, WHITE, 3, DARK)),
        (T("era su"), T("¿Tú"), st("ERA SU MUSEO", 540, 300, 120, YEL, -4)),
    ] + cierre(T, end, ["¿CABAÑA DE", "HUESOS DE MAMUT?"], "¿Tú", "El día", "Y aunque", "¿SOBREVIVIRÍAS EN LA PREHISTORIA?") + [
        (T("Y aunque"), end, st("TE DESPERTARÍA UN OSO", 540, 280, 76, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("y en"), S.boom(0.5), 0.5), (T("Como en"), S.stamp_hit(), 0.5), (T("¿Tú"), S.pop(), 0.7)]
