"""Short nativo 25 · Secuela de Krampus: el papel pintado verde de arsénico. Anuncia el vídeo 12 (modas mortales, 08-01, 19:00)."""
import math
import random

from jager import Pose, pose
from jager import audio as S
from jager import fondos as F
from jager import v12 as V, v3
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st

MUSIC = "minueto_moda"
INK = (0.1, 0.09, 0.1)
GREEN = V.ARSENIC


def j(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def polvo(ctx, x, y, lt, n=40, w=420, h=520, a=0.8):
    """Polvo verde cayendo de la pared."""
    rnd = random.Random(3)
    for _ in range(n):
        px = x + rnd.uniform(-w / 2, w / 2) + 10 * math.sin(lt * 2 + rnd.random() * 6)
        py = y + (rnd.uniform(0, h) + lt * 90) % h
        ctx.arc(px, py, rnd.uniform(4, 8), 0, 2 * math.pi); ctx.set_source_rgba(0.85, 1.0, 0.55, a); ctx.fill_preserve()
        ctx.set_source_rgba(0.05, 0.25, 0.05, a); ctx.set_line_width(2); ctx.stroke()


def mano_pared(ctx, lt):
    """Fondo del gancho: habitación verde con polvo que se suelta."""
    V.cuarto_verde(ctx, lt)
    polvo(ctx, 1120, 250, lt, 45, 300, 600, 0.9)


def flor(ctx, x, y, s=1.0, col=GREEN):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 120); ctx.set_source_rgb(0.2, 0.5, 0.2); ctx.set_line_width(6); ctx.stroke()
    for k in range(6):
        a = k * math.pi / 3
        ctx.arc(math.cos(a) * 22, math.sin(a) * 22, 16, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, 0, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.85, 0.3); ctx.fill()
    ctx.restore()


def cuadro_napoleon(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-130, -170, 260, 340); ctx.set_source_rgb(0.80, 0.62, 0.22); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-105, -145, 210, 290); ctx.set_source_rgb(0.92, 0.88, 0.78); ctx.fill()
    ctx.arc(0, -10, 55, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.move_to(-100, -40); ctx.curve_to(-60, -130, 60, -130, 100, -40); ctx.curve_to(40, -60, -40, -60, -100, -40)
    ctx.set_source_rgb(0.08, 0.08, 0.1); ctx.fill()                         # bicornio
    ctx.rectangle(-60, 50, 120, 95); ctx.set_source_rgb(0.15, 0.2, 0.45); ctx.fill()
    ctx.restore()


def escenas(tm):
    hook = dict(cam=(1010, 560, 1.05), bg=mano_pared, jag=j("stop", 860, 900, 1.45, "asustado"))

    def tile(c, lt, jp):
        u = back(win(lt, 0.0, 0.5))
        v3.element_tile(c, 1130, 470, 0.75 * u + 0.01, "As", 33, "ARSÉNICO", "74,9", GREEN)
        V.skull(c, 1130, 300, 0.7 * u + 0.01, GREEN)

    def moda(c, lt, jp):
        V.lady(c, 1140, 900, lt, 1.5, 0, "feliz", "presentar", dress=GREEN, width=1.4, hoop=True)
        if lt > 2.5:
            flor(c, 1240, 520, 0.9 * back(win(lt, 2.5, 3.0)) + 0.01)

    def polvo_mid(c, lt, jp):
        polvo(c, 1010, 120, lt, 90, 560, 800, 0.9)

    def anio(c, lt, jp):
        text_center(c, "1861", 1130, 420, 150 * back(win(lt, 0.0, 0.5)) + 1, WHITE, "Inter Display", outline=12)
        V.lady(c, 1150, 900, lt, 1.35, 0, "triste", "triste", dress=(0.55, 0.50, 0.48))
        for k in range(3):
            flor(c, 1060 + k * 80, 760, 0.6)

    def ojo(c, lt, jp):
        V.big_eye(c, 1010, 520, 1.1, 0.3)
        g = ease_out(win(lt, 0.2, 1.6))
        c.save(); c.translate(1010, 520); c.scale(1.1, 1.1)
        c.move_to(-200, 0); c.curve_to(-100, -120, 100, -120, 200, 0); c.curve_to(100, 120, -100, 120, -200, 0); c.close_path()
        c.arc_negative(0, 0, 80, 2 * math.pi, 0)
        c.set_source_rgba(0.45, 0.85, 0.30, 0.75 * g); c.fill(); c.restore()

    def napoleon(c, lt, jp):
        cuadro_napoleon(c, 1150, 440, 0.95)
        if lt > 2.6:
            V.skull(c, 1000, 300, 0.55 * back(win(lt, 2.6, 3.1)) + 0.01, GREEN)

    def dilema(c, lt, jp):
        V.lady(c, 1170, 900, lt, 1.35, 0, "feliz", "saludo", dress=GREEN, width=1.3, hoop=True)

    return [
        esc(tm, 0.0, "Puede", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Puede", "En el", (1010, 560, 1.05), lambda c, lt: V.cuarto_verde(c, lt), j("flipando", 840, ex="flipando"), mid=tile),
        esc(tm, "En el", "Y su", (1010, 560, 1.05), lambda c, lt: V.salon_victoriano(c, lt), j("presentar", 820, ex="feliz"), mid=moda),
        esc(tm, "Y su", "En 1861,", (1010, 560, 1.05), lambda c, lt: V.cuarto_verde(c, lt), j("mareado", 960, ex="mareado"), front=polvo_mid),
        esc(tm, "En 1861,", "hasta", (1010, 560, 1.05), lambda c, lt: F.fondo_oscuro(c, lt, 0.2), j("triste", 830, ex="triste"), mid=anio),
        esc(tm, "hasta", "Y el", (1010, 540, 1.05), lambda c, lt: F.fondo_oscuro(c, lt, 0.3), None, mid=ojo),
        esc(tm, "Y el", "¿Tú", (1010, 560, 1.05), lambda c, lt: V.cuarto_verde(c, lt), j("senalar", 830, ex="sorprendido"), mid=napoleon,
            sfx=[(3.0, S.stamp_hit(), 0.5)]),
        esc(tm, "¿Tú", "Así que", (1010, 560, 1.05), lambda c, lt: V.salon_victoriano(c, lt), j("pensando", 830, ex="pensativo"), mid=dilema),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Puede"), st("NO TOQUES LA PARED", 540, 280, 96, WHITE, -3, RED)),
        (T("Puede"), T("En el"), st("VERDE DE ARSÉNICO", 540, 290, 96, YEL, 3, DARK)),
        (T("En el"), T("Y su"), st("SIGLO XIX: LA MODA", 540, 290, 96, WHITE, -3, DARK)),
        (T("Y su"), T("En 1861,"), st("POLVO VENENOSO", 540, 290, 110, WHITE, 3, RED)),
        (T("En 1861,"), T("hasta"), st("MATILDA, 19 AÑOS", 540, 290, 100, YEL, -3, DARK)),
        (T("hasta"), T("Y el"), st("¡OJOS VERDES!", 540, 290, 116, WHITE, 3, RED)),
        (T("Y el"), T("¿Tú"), st("NAPOLEÓN: PARED CON ARSÉNICO", 540, 290, 64, YEL, -3, DARK)),
    ] + cierre_estreno(T, end, ["¿A LA MODA EN VERDE", "O ABURRIDO Y VIVO?"], "¿Tú", "Si quieres", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("MÁNDASELO A QUIEN TODO LO QUIERE EN VERDE", 540, 1600, 40, YEL, 2, DARK)),
        (T("Así que"), end, st("NO TOQUES LA PARED", 540, 280, 96, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Puede"), S.boom(0.6), 0.5), (T("En 1861,"), S.stamp_hit(), 0.5), (T("hasta"), S.pop(), 0.6),
            (T("¿Tú"), S.pop(), 0.7)]
