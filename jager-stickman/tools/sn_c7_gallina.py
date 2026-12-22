"""Short c7 · ¿Por qué se te pone la piel de gallina? (L1 cuerpo · Short G)."""
import math

from jager import v3
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"


def concierto(c, lt):
    V.concierto(c, lt)


def escenas(tm):
    def brazo_g(c, lt, jp):
        V.brazo(c, 1010, 300, 0.62, min(1.0, max(0.0, (lt - 0.3) * 1.5)), lt)

    hook = dict(cam=CAM, bg=concierto, jag=j("celebrar", 1010, 900, 1.45, "flipando"), front=brazo_g)

    def peludo(c, lt, jp):
        for k in range(60):
            a = k * 0.4
            r = 60 + (k % 7) * 18
            c.move_to(1010 + r * math.cos(a), 420 + r * math.sin(a))
            c.line_to(1010 + (r + 40) * math.cos(a + 0.1 * math.sin(lt * 4 + k)), 420 + (r + 40) * math.sin(a))
            c.set_source_rgb(0.45, 0.30, 0.18); c.set_line_width(8); c.stroke()
        c.arc(1010, 420, 70 * pop(lt), 0, 6.3); c.set_source_rgb(*RED); c.fill()
        c.arc(1010, 420, 70 * pop(lt), 0, 6.3); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(6); c.stroke()

    def musculo(c, lt, jp):
        V.pelo_musculo(c, 1010, 380, 0.85, 0.5 - 0.5 * math.cos(min(lt, 3.0) * 2.0))

    def frio(c, lt, jp):
        V.brazo(c, 1010, 430, 0.65, 1.0, lt)
        c.rectangle(740, 300, 540, 40); c.set_source_rgba(1, 0.6, 0.3, 0.35); c.fill()
        v3.flakes(c, lt, 30, 720, 1300, 0, 700, seed=3, alpha=0.8, size=1.2)

    def miedo(c, lt, jp):
        V.gato_erizado(c, 1050, 640, 0.75, min(1.0, lt * 2), lt)

    def boton(c, lt, jp):
        V.brazo(c, 1010, 300, 0.5, 0.0, lt)

    return [
        esc(tm, 0.0, "Es un", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Es un", "Cada pelo", CAMC, lab, None, mid=peludo),
        esc(tm, "Cada pelo", "Con frío", CAMC, lab, None, mid=musculo),
        esc(tm, "Con frío", "Con miedo", CAMC, lab, None, mid=frio),
        esc(tm, "Con miedo", "Perdimos", CAM, lambda c, lt: V.dormitorio(c, lt, 0.4), None, mid=miedo, sfx=[(0.2, S.cat_growl(0.8), 0.5)]),
        esc(tm, "Perdimos", "¿Qué canción", CAM, lab, j("encogerse", 860, 900, 1.45, "triste"), mid=boton),
        esc(tm, "¿Qué canción", "por qué se le", CAM, concierto, j("celebrar", 860, 900, 1.45, "estrella")),
        esc(tm, "por qué se le", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Es un"), st("PIEL DE GALLINA", 540, 280, 110, WHITE, -3, RED)),
        (T("Es un"), T("Cada pelo"), st("UN BOTÓN ANTIGUO", 540, 290, 96, YEL, 3, DARK)),
        (T("Cada pelo"), T("Con frío"), st("UN MÚSCULO POR PELO", 540, 290, 84, WHITE, -3, DARK)),
        (T("Con frío"), T("Con miedo"), st("FRÍO: ABRIGO DE AIRE", 540, 290, 84, YEL, 3, DARK)),
        (T("Con miedo"), T("Perdimos"), st("MIEDO: PARECER GRANDE", 540, 290, 78, WHITE, -3, RED)),
        (T("Perdimos"), T("¿Qué canción"), st("SIN ABRIGO, CON BOTÓN", 540, 290, 80, YEL, 3, DARK)),
    ] + cierre(T, end, ["¿QUÉ CANCIÓN TE PONE", "LA PIEL DE GALLINA?"], "¿Qué canción", "Y mándaselo", "por qué se le") + [
        share(T, "Y mándaselo", "por qué se le", "MÁNDASELO A QUIEN SE EMOCIONA CON TODO"),
        (T("por qué se le"), end, st("PIEL DE GALLINA", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Es un"), S.pop(), 0.6), (T("Con frío"), S.whoosh(0.5), 0.5), (T("¿Qué canción"), S.pop(), 0.7)]
