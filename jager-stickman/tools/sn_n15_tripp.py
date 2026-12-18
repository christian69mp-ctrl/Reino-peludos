"""Short nativo 15 · Peter Tripp, 201 horas sin dormir. Enlaza con el vídeo 9 (7 días sin dormir)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v9 as V
from jager.fx import back, ease, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre, esc, st

MUSIC = "lofi_insomnio"


def j(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def ojeras(level):
    return lambda c, lt, jp: V.ojeras(c, jp, level)


def escenas(tm):
    hook = dict(cam=(980, 520, 1.25), bg=lambda c, lt: V.dormitorio(c, lt, True, False, 0.6), jag=j("mareado", 960, 900, 1.6, "mareado"),
                front=lambda c, lt, jp: (V.ojeras(c, jp, 1.0), V.kitten(c, 800 + 20 * math.sin(lt * 2), 330, 0.9, lt, 0.85),
                                         V.kitten(c, 1130, 420 + 15 * math.sin(lt * 3), 0.7, lt, 0.7)))
    return [
        esc(tm, 0.0, "Le pasó", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Le pasó", "Al tercer", (1000, 560, 1.05), lambda c, lt: V.estudio_radio(c, lt), j("explicar_uno", 830),
            mid=lambda c, lt, jp: (V.calendar(c, 1140, 460, 1.0, "ENERO", "1959", back(win(lt, 0.3, 0.7))), V.mic(c, 1140, 700, 0.8)),
            front=ojeras(0.3)),
        esc(tm, "Al tercer", "Al final", (980, 520, 1.25), lambda c, lt: V.dormitorio(c, lt, True, False, 0.6), j("mareado", 960, 900, 1.6, "mareado"),
            front=lambda c, lt, jp: (V.ojeras(c, jp, 1.0), V.kitten(c, 800 + 20 * math.sin(lt * 2), 330, 0.8, lt, 0.8),
                                     V.spider(c, 1120, 760 + 10 * math.sin(lt * 3), 0.7, lt, 0.9 if lt > 2.0 else 0.0)),
            sfx=[(0.0, S.glitch_sfx(0.5), 0.6)]),
        esc(tm, "Al final", "Aguantó", (980, 540, 1.15), lambda c, lt: F.cementerio(c, lt) if False else V.laboratorio(c, lt),
            j("miedo", 840, ex="asustado"), mid=lambda c, lt, jp: None, front=ojeras(1.0)),
        esc(tm, "Aguantó", "¿Cuántas", (960, 540, 1.7), lambda c, lt: F.fondo_oscuro(c, lt, 0.5), show=False,
            mid=lambda c, lt, jp: V.calendar(c, 960, 540, 1.3, "HORAS", "201", 1.0), sfx=[(0.0, S.boom(0.7), 0.5)]),
        esc(tm, "¿Cuántas", "Y no", (990, 560, 1.0), lambda c, lt: V.dormitorio(c, lt, True, False), j("senalar", 830, ex="picaro"),
            mid=lambda c, lt, jp: V.coffee(c, 1130, 760, 1.2, lt), front=ojeras(0.6)),
        esc(tm, "Y no", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Le pasó"), st("VAS A VER GATITOS", 540, 280, 92, WHITE, -3, RED)),
        (T("Le pasó"), T("En mil"), st("PETER TRIPP", 540, 300, 120, YEL, 3)),
        (T("En mil"), T("por caridad,"), st("8 DÍAS SIN DORMIR", 540, 300, 96, WHITE, -3, DARK)),
        (T("por caridad,"), T("Al tercer"), st("TIMES SQUARE · 1959", 540, 300, 88, YEL, 3)),
        (T("Al tercer"), T("telarañas"), st("VEÍA GATITOS", 540, 300, 120, YEL, -4)),
        (T("telarañas"), T("Al final"), st("ARAÑAS EN LOS ZAPATOS", 540, 300, 80, WHITE, 3)),
        (T("Al final"), T("Aguantó"), st("¿EL MÉDICO? UN ENTERRADOR", 540, 300, 74, RED, -3, DARK)),
        (T("Aguantó"), T("¿Cuántas"), st("201 HORAS", 540, 300, 140, YEL, 3)),
    ] + cierre(T, end, ["¿CUÁNTAS HORAS", "SIN DORMIR?"], "¿Cuántas", "Los siete", "Y no", "7 DÍAS SIN DORMIR") + [
        (T("Y no"), end, st("VAS A VER GATITOS", 540, 280, 92, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Al final"), S.glitch_sfx(0.4), 0.5), (T("¿Cuántas"), S.pop(), 0.7)]
