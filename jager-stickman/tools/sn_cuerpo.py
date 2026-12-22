"""Piezas comunes de los Shorts del L1 «8 cosas RARAS que hace tu cuerpo» (c1-c8).

Formato aprobado el 22-12 (D-ESTUDIO-038): subtítulo palabra a palabra y plano por frase (FORMATO = "palabra").
Ventana visible del mundo con cam (1010, 560, 1.05): x 721-1299, y 46-1074. Subtítulo en y≈705 del mundo.
"""
from jager import Pose, pose
from jager import audio as S
from jager import v16 as V
from jager.fx import back, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st

CAM = (1010, 560, 1.05)
CAMC = (1010, 520, 1.05)                    # un poco más arriba para objetos grandes sin Jager
MUSIC = "ragtime_inventos"
LARGO_HOY = "VÍDEO COMPLETO: HOY 19:00"
LARGO_YA = "VÍDEO COMPLETO EN EL CANAL"


def j(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def lab(c, lt):
    V.laboratorio(c, lt)


def pop(lt, a=0.0, b=0.45):
    return back(win(lt, a, b)) + 0.001


def cierre(T, end, pregunta, a_preg, a_pill, a_final, hoy=False):
    return cierre_estreno(T, end, pregunta, a_preg, a_pill, a_final, LARGO_HOY if hoy else LARGO_YA)


def share(T, a, b, text):
    return (T(a), T(b), st(text, 540, 1600, 40, YEL, 2, DARK))





def R(tm):
    """Resolvedor de tiempos que acepta "frase" o ("frase", n)."""
    return lambda v, n=0: tm.at(*v) if isinstance(v, tuple) else tm.at(v, n)
