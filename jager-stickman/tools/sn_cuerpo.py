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


# --- «Puerta viral» (Muse, 22-12 15:00): UN SOLO MUNDO por Short, sin cortes de escena ----------------------------
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def kk(t, a, b):
    """Rampa suavizada 0→1 entre a y b."""
    from jager.fx import ease
    return ease(win(t, a, b))


def guion_poses(T, items, x=840, g=900, s=1.45):
    """items: [(ancla, pose, expresión)] en orden; devuelve jag(t). La primera ancla puede ser 0."""
    ts = [(T(a) if not isinstance(a, (int, float)) else float(a), p, e) for a, p, e in items]

    def f(t):
        cur = ts[0]
        for it in ts:
            if t >= it[0]:
                cur = it
        return pose(cur[1], Pose(x=x, ground=g, scale=s), expr=cur[2])
    return f


def camara(T, base, tramos):
    """tramos: [(ancla_a, ancla_b, (cx, cy, z))]: entre a y b la cámara se acerca a ese encuadre (0,35 s de transición)."""
    from jager.fx import lerp
    tr = [(T(a) if not isinstance(a, (int, float)) else a, T(b) if not isinstance(b, (int, float)) else b, c) for a, b, c in tramos]

    def f(t):
        cx, cy, z = base
        for a, b, c in tr:
            u = kk(t, a - 0.15, a + 0.3) * (1 - kk(t, b - 0.2, b + 0.25))
            cx, cy, z = lerp(cx, c[0], u), lerp(cy, c[1], u), lerp(z, c[2], u)
        return cx, cy, z
    return f


def un_mundo(tm, cam, bg, jag, mid=None, front=None, sfx=None):
    return [esc(tm, 0.0, tm.end + 1, cam, bg, jag, mid=mid, front=front, sfx=sfx)]


def contar(c, txt_fn, t, a, dur, x, y, size, col):
    """Cifra que se cuenta en pantalla: txt_fn(u) con u 0→1 en `dur` segundos desde a."""
    from jager.fx import text_center
    text_center(c, txt_fn(kk(t, a, a + dur)), x, y, size, col, "Inter Display", outline=12)
