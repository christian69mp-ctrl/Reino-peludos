"""Short c7 · ¿Por qué se te pone la piel de gallina? (L1 cuerpo · Short G)."""
import math

from jager import v3
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def concierto(c, lt):
    V.concierto(c, lt)


def escenas(tm):
    """UN SOLO MUNDO: Jager en un concierto, con una lupa sobre su brazo. 0 cortes."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_es, t_ca, t_fr, t_mi, t_pe = T("Es un"), T("Cada pelo"), T("Con frío"), T("Con miedo"), T("Perdimos")
    t_qu, t_loop, end = T("¿Qué canción"), T("por qué se le"), tm.end
    LX, LY, LR = 1110, 400, 150
    cam = camara(T, CAM, [("Cada pelo", "Con frío", (1090, 430, 1.5))])
    jag = guion_poses(T, [(0, "celebrar", "flipando"), ("Es un", "explicar", "hablando"), ("Con frío", "encogerse", "sorprendido"),
                          ("Con miedo", "miedo", "asustado"), ("Perdimos", "encogerse", "triste"), ("¿Qué canción", "celebrar", "estrella"),
                          ("por qué se le", "celebrar", "flipando")])

    def bg(c, t):
        V.concierto(c, t)
        if t_fr <= t < t_mi:
            v3.flakes(c, t, 30, 720, 1300, 0, 900, seed=3, alpha=0.8, size=1.1)

    def goose(t):
        return max(1 - kk(t, 1.4, 2.0) if t < 2.0 else 0.0, kk(t, t_fr + 0.3, t_fr + 1.0) * (1 - kk(t, t_mi + 2.5, t_mi + 3.0)),
                   kk(t, t_qu + 0.4, t_qu + 1.0) * (1 - kk(t, t_loop - 0.4, t_loop)), kk(t, end - 0.3, end + 0.2), 0.0)

    def front(c, t, jp):
        hr = world_joints(jp)["hand_r"]
        # lupa: siempre la misma, unida al brazo de Jager
        c.move_to(*hr); c.line_to(LX - LR * 0.7, LY + LR * 0.7); c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(6); c.stroke()
        c.save(); c.arc(LX, LY, LR, 0, 6.3); c.clip()
        c.set_source_rgb(0.98, 0.9, 0.82); c.paint()
        if t_es <= t < t_ca:                                        # cuando éramos peludos
            for i in range(70):
                a = i * 0.37; r = (i * 13) % LR
                x, y = LX + r * math.cos(a), LY + r * math.sin(a)
                c.move_to(x, y); c.line_to(x + 8, y - 30 - 6 * math.sin(t * 4 + i)); c.set_source_rgb(0.45, 0.3, 0.18); c.set_line_width(5); c.stroke()
        elif t_ca <= t < t_fr:
            V.pelo_musculo(c, LX, LY + 10, 0.45, 0.5 - 0.5 * math.cos(min(t - t_ca, 3.0) * 2.0))
        else:
            V.brazo(c, LX, LY, 0.5, goose(t), t)
        c.restore()
        c.arc(LX, LY, LR, 0, 6.3); c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(12); c.stroke()
        if t_mi <= t < t_pe:                                        # el gato del escenario se infla
            V.gato_erizado(c, 1150, 900, 0.45, kk(t, t_mi + 1.0, t_mi + 1.6), t)
        if t_qu <= t < t_loop:
            for i in range(3):
                u = (t * 0.7 + i / 3) % 1
                text_center(c, "♪", 760 + 60 * i, 420 - 200 * u, 50, YEL, "Inter Display", outline=5, alpha=1 - u)

    return un_mundo(tm, cam, bg, jag, None, front, sfx=[(0.0, S.stamp_hit(), 0.6)])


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
        (T("por qué se le"), end, st("PIEL DE GALLINA", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Es un"), S.pop(), 0.6), (T("Con frío"), S.whoosh(0.5), 0.5), (T("¿Qué canción"), S.pop(), 0.7)]
