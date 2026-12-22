"""Short c2 · ¿Por qué odias tu voz cuando la oyes grabada? (L1 cuerpo · Short B)."""
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def escenas(tm):
    """UN SOLO MUNDO: el cuarto de Jager con su móvil. 0 cortes; la cámara entra en su cabeza y vuelve."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_po, t_cu, t_ta, t_el, t_pe = T("Porque"), T("Cuando hablas"), T("y también"), T("Y el"), T("Por eso")
    t_gr, t_es, t_loop, end = T("La grabación"), T("esa es"), T(("por qué odias", 1)), tm.end
    cam = camara(T, CAM, [("Cuando hablas", "Por eso", (900, 470, 1.65))])
    jag = guion_poses(T, [(0, "miedo", "asustado"), ("Porque", "encogerse", "sorprendido"), ("Cuando hablas", "explicar", "hablando"),
                          ("Por eso", "biceps", "estrella"), ("La grabación", "senalar", "sorprendido"), ("esa es", "facepalm", "triste"),
                          ("¿Te has", "pensando", "pensativo"), ("Mándaselo", "senalar", "picaro"), (("por qué odias", 1), "miedo", "asustado")])

    def bg(c, t):
        V.dormitorio(c, t, 0.3)
        if t_pe <= t < t_gr:                                   # versión épica: rayos dorados en el cuarto
            for i in range(10):
                a = i * 0.628 + t * 0.6
                c.move_to(840, 560); c.line_to(840 + 1400 * math.cos(a), 560 + 1400 * math.sin(a))
                c.set_source_rgba(1, 0.85, 0.3, 0.18 * kk(t, t_pe, t_pe + 0.3)); c.set_line_width(80); c.stroke()

    def blast(t):                                              # el móvil «revienta» con el audio (fotograma 0 y bucle)
        return max(1 - t / 2.0, kk(t, t_loop, end), 1.0 if t_gr <= t < t_es else 0.0)

    def mid(c, t, jp):
        b = blast(t)
        s = 0.5 * (1 + 0.06 * b * math.sin(t * 40))
        V.movil(c, 1140, 660, s, t, 0.3 + b, "TU VOZ REAL" if t >= t_gr and t < t_loop else "AUDIO 0:07")
        for i in range(4):                                     # ondas que salen del móvil
            u = (t * 1.5 + i / 4) % 1
            c.arc(1140, 630, 60 + 200 * u, math.pi * 0.9, math.pi * 1.5)
            c.set_source_rgba(0.2, 0.85, 0.45, b * (1 - u)); c.set_line_width(10); c.stroke()

    def front(c, t, jp):
        hx, hy = world_joints(jp)["head"]
        if t_cu <= t < t_pe:                                    # 1 · por el aire: ondas azules de la boca a la oreja
            for i in range(3):
                u = (t * 1.2 + i / 3) % 1
                c.arc(hx + 10, hy + 10, 50 + 70 * u, -0.9, 0.9); c.set_source_rgba(0.3, 0.6, 1, 1 - u); c.set_line_width(7); c.stroke()
        if t_ta <= t < t_pe:                                    # 2 · por el hueso: la cabeza vibra por dentro
            for i in range(3):
                u = (t * 2 + i / 3) % 1
                c.arc(hx, hy, 12 + 30 * u, 0, 6.3); c.set_source_rgba(1, 0.45, 0.1, 0.9 * (1 - u)); c.set_line_width(6); c.stroke()
        if t_el <= t < t_pe:                                    # el hueso sube los graves: barras al lado de la cabeza
            for i in range(6):
                h = (130 - i * 18) * kk(t, t_el, t_el + 0.6)
                c.rectangle(925 + i * 24, 560 - h, 18, h); c.set_source_rgb(*((0.95, 0.3, 0.2) if i < 2 else (0.6, 0.65, 0.75))); c.fill()
            text_center(c, "GRAVES", 950, 585, 22, WHITE, "Inter Display", outline=4)

    return un_mundo(tm, cam, bg, jag, mid, front, sfx=[(0.0, S.stamp_hit(), 0.6)])


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Porque"), st("¿ESA ES MI VOZ?", 540, 280, 104, WHITE, -3, RED)),
        (T("Porque"), T("Cuando hablas"), st("NUNCA LA HAS OÍDO", 540, 290, 92, YEL, 3, DARK)),
        (T("Cuando hablas"), T("y también"), st("1 · POR EL AIRE", 540, 290, 100, WHITE, -3, DARK)),
        (T("y también"), T("Y el"), st("2 · POR EL HUESO", 540, 290, 100, YEL, 3, RED)),
        (T("Y el"), T("Por eso"), st("EL HUESO SUBE LOS GRAVES", 540, 290, 64, WHITE, -3, DARK)),
        (T("Por eso"), T("La grabación"), st("VERSIÓN ÉPICA", 540, 290, 104, YEL, 3, DARK)),
        (T("La grabación"), T("esa es"), st("LO QUE OYE TODO EL MUNDO", 540, 290, 64, WHITE, -3, DARK)),
        (T("esa es"), T("¿Te has"), st("ESA ES TU VOZ REAL", 540, 290, 92, WHITE, 3, RED)),
    ] + cierre(T, end, ["¿TE HAS LLEVADO", "ESE SUSTO?"], "¿Te has", "Mándaselo", ("por qué odias", 1)) + [
        (T(("por qué odias", 1)), end, st("¿ESA ES MI VOZ?", 540, 280, 104, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Cuando hablas"), S.whoosh(0.4), 0.5), (T("Por eso"), S.pop(), 0.6), (T("¿Te has"), S.pop(), 0.7)]
