"""Short c6 · ¿Por qué los mosquitos te pican a ti y no a tu amigo? (L1 cuerpo · Short F, con sus límites dichos)."""
import math

from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"


def terraza(c, lt):
    V.terraza_noche(c, lt)


def enjambre(c, lt, cx, cy, n=4, r=110, s=0.8):
    for k in range(n):
        a = lt * 2.5 + k * 6.28 / n
        V.mosquito(c, cx + r * math.cos(a), cy + 0.5 * r * math.sin(a), s, lt + k, 1 if math.sin(a) > 0 else -1)


def escenas(tm):
    def picado(c, lt, jp):
        enjambre(c, lt, 870, 560, 4, 130, 0.7)
        for k in range(5):
            c.arc(820 + (k * 37) % 90, 620 + (k * 53) % 160, 9, 0, 6.3); c.set_source_rgb(0.95, 0.35, 0.35); c.fill()

    hook = dict(cam=CAM, bg=terraza, jag=j("rascarse", 860, 900, 1.45, "enfadado"), front=picado)

    def sangre(c, lt, jp):
        text_center(c, "SANGRE DULCE", 1010, 420, 80 * pop(lt) + 1, WHITE, "Inter Display", outline=10)
        u = win(lt, 0.6, 1.0)
        c.move_to(780, 340); c.line_to(780 + 460 * u, 340 + 160 * u); c.set_source_rgb(*RED); c.set_line_width(20); c.stroke()

    def medias(c, lt, jp):
        for k in range(3):
            V.media_nailon(c, 850 + k * 160, 430, 0.75, 0.0, 1.0, lt + k)

    def soltar(c, lt, jp):
        for k in range(3):
            V.media_nailon(c, 850 + k * 160, 450, 0.75, 0.0, 1.0, lt + k)
        enjambre(c, lt, 1010, 200, 5, 160, 0.6)

    def cien(c, lt, jp):
        V.media_nailon(c, 880, 450, 0.75, 0.0, 1.0, lt)
        V.media_nailon(c, 1150, 450, 0.75, 0.0, 0.1, lt)
        enjambre(c, lt, 880, 420, 7, 110, 0.55)
        text_center(c, "x100", 880, 430, 80, YEL, "Inter Display", outline=10)
        text_center(c, "x1", 1150, 430, 70, WHITE, "Inter Display", outline=10)

    def acidos(c, lt, jp):
        V.media_nailon(c, 1010, 450, 0.95, 0.0, 1.0, lt)
        for k in range(6):
            u = (lt * 0.5 + k / 6) % 1
            x = 1080 + 200 * u; y = 300 + k * 50
            V._ell(c, x, y, 34, 22); c.set_source_rgba(0.55, 0.85, 0.35, 0.9 * (1 - u)); c.fill()
            text_center(c, "ÁCIDO", x, y, 18, (0.1, 0.2, 0.05), "Inter Display", outline=0, alpha=1 - u)

    def iman(c, lt, jp):
        c.save(); c.translate(1150, 380); c.scale(pop(lt), pop(lt))
        c.arc(0, 0, 90, 3.14159, 0); c.set_source_rgb(*RED); c.set_line_width(60); c.stroke()
        for dx in (-90, 90):
            c.rectangle(dx - 30, 0, 60, 70); c.set_source_rgb(*RED); c.fill()
            c.rectangle(dx - 30, 50, 60, 30); c.set_source_rgb(0.85, 0.85, 0.9); c.fill()
        c.restore()
        enjambre(c, lt, 1150, 400, 4, 170, 0.5)

    def matiz(c, lt, jp):
        V.mosquito(c, 1180, 330, 1.1, lt)
        text_center(c, "1", 1180, 470, 110, YEL, "Inter Display", outline=10)

    return [
        esc(tm, 0.0, "Lo de", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Lo de", "En dos", CAMC, lab, None, mid=sangre, sfx=[(0.7, S.stamp_hit(), 0.5)]),
        esc(tm, "En dos", "y soltaron", CAMC, lab, None, mid=medias),
        esc(tm, "y soltaron", "Una atraía", CAMC, lab, None, mid=soltar),
        esc(tm, "Una atraía", "tenía", CAMC, lab, None, mid=cien),
        esc(tm, "tenía", "Y años", CAMC, lab, None, mid=acidos),
        esc(tm, "Y años", "Ojo", CAM, terraza, j("triste", 850, 900, 1.45, "triste"), mid=iman),
        esc(tm, "Ojo", "¿Tú eres", CAM, lab, j("explicar_uno", 850, 900, 1.45, "pensativo"), mid=matiz),
        esc(tm, "¿Tú eres", ("por qué los mosquitos", 1), CAM, terraza, j("pensando", 860, 900, 1.45, "nervioso")),
        esc(tm, ("por qué los mosquitos", 1), tm.end + 1, **hook),
    ]


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Lo de"), st("¿POR QUÉ A MÍ?", 540, 280, 110, WHITE, -3, RED)),
        (T("Lo de"), T("En dos"), st("SIN PRUEBAS", 540, 290, 104, YEL, 3, DARK)),
        (T("En dos"), T("y soltaron"), st("2022 · NUEVA YORK", 540, 290, 92, WHITE, -3, DARK)),
        (T("y soltaron"), T("Una atraía"), st("MEDIAS CON TU OLOR", 540, 290, 90, YEL, 3, DARK)),
        (T("Una atraía"), T("tenía"), st("¡100 VECES MÁS!", 540, 290, 104, WHITE, -3, RED)),
        (T("tenía"), T("Y años"), st("MÁS ÁCIDOS GRASOS", 540, 290, 88, YEL, 3, DARK)),
        (T("Y años"), T("Ojo"), st("IMÁN PARA SIEMPRE", 540, 290, 92, WHITE, -3, RED)),
        (T("Ojo"), T("¿Tú eres"), st("1 MOSQUITO · POCOS VOLUNTARIOS", 540, 290, 54, WHITE, 3, DARK)),
    ] + cierre(T, end, ["¿TÚ ERES", "IMÁN DE MOSQUITOS?"], "¿Tú eres", "Y mándaselo", ("por qué los mosquitos", 1)) + [
        share(T, "Y mándaselo", ("por qué los mosquitos", 1), "MÁNDASELO AL DE LAS MIL PICADURAS"),
        (T(("por qué los mosquitos", 1)), end, st("¿POR QUÉ A MÍ?", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Una atraía"), S.boom(0.5), 0.5), (T("Y años"), S.stamp_hit(), 0.5), (T("¿Tú eres"), S.pop(), 0.7)]
