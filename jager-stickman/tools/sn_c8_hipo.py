"""Short c8 · ¿Por qué te da hipo? (L1 cuerpo · Short H; la teoría de los renacuajos se cuenta como teoría)."""
import math

from jager import Pose, pose
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401
from jager.fx import text_center

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def salon(c, lt):
    V.dormitorio(c, lt)


def hipo_j(x=900, ex="sorprendido"):
    def f(lt):
        hop = 40 * max(0.0, math.sin(lt * 5.2)) ** 8
        return pose("sorpresa", Pose(x=x, ground=900 - hop, scale=1.45), expr=ex)
    return f


def hic(c, lt, x=1150, y=330):
    a = max(0.0, math.sin(lt * 5.2)) ** 6
    text_center(c, "¡HIC!", x, y - 30 * a, 90 + 30 * a, YEL, "Inter Display", outline=12, alpha=0.3 + 0.7 * a)


def escenas(tm):
    """UN SOLO MUNDO: el salón de Jager (con su pecera y la ecografía en la pared). 0 cortes."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_tu, t_yu, t_es, t_yh, t_se = T("Tu diafragma"), T("y una"), T("Ese es"), T("Y hay"), T("sería")
    t_no, t_pl, t_tr, t_loop, end = T("No está"), T("pero los"), T("¿Tu truco"), T("por qué le"), tm.end
    cam = camara(T, CAM, [("Tu diafragma", "Ese es", (850, 640, 1.9)), ("sería", "No está", (1150, 660, 1.9)),
                          ("pero los", "¿Tu truco", (1150, 330, 1.9))])

    def jag(t):
        names = [(0, "sorpresa", "sorprendido"), (t_yh, "pensando", "pensativo"), (t_no, "encogerse", "pensativo"),
                 (t_tr, "shh", "nervioso"), (t_loop, "sorpresa", "sorprendido")]
        cur = names[0]
        for n in names:
            if t >= n[0]:
                cur = n
        hop = 40 * max(0.0, math.sin(t * 5.2)) ** 8 if (t < t_yh or t >= t_loop) else 0.0
        return pose(cur[1], Pose(x=840, ground=900 - hop, scale=1.45), expr=cur[2])

    def bg(c, t):
        V.dormitorio(c, t)
        # pecera
        c.rectangle(1040, 720, 220, 30); c.set_source_rgb(0.45, 0.3, 0.2); c.fill()
        rounded(c, 1050, 560, 200, 160, 16); c.set_source_rgba(0.3, 0.65, 0.85, 0.6); c.fill_preserve()
        c.set_source_rgb(0.1, 0.1, 0.12); c.set_line_width(5); c.stroke()
        # cuadro con la ecografía
        rounded(c, 1060, 240, 180, 180, 10); c.set_source_rgb(0.95, 0.92, 0.85); c.fill_preserve()
        c.set_source_rgb(0.35, 0.25, 0.15); c.set_line_width(10); c.stroke()

    def mid(c, t, jp):
        c.save(); rounded(c, 1050, 560, 200, 160, 16); c.clip()
        V.renacuajo(c, 1170, 640, 0.32, t, kk(t, t_se + 1.5, t_se + 2.0) if t_se <= t < t_no else 0.0)
        c.restore()
        c.save(); rounded(c, 1065, 245, 170, 170, 8); c.clip()
        V.tripa_bebe(c, 1150, 330, 0.3, t, 1.0 if t_pl <= t < t_tr else 0.0)
        c.restore()

    def front(c, t, jp):
        hx, hy = world_joints(jp)["head"]
        if t_tu <= t < t_es + 0.3:                                    # rayos X del pecho: diafragma y tapita
            jerk = max(0.0, math.sin((t - t_tu) * 4)) ** 4 if t < t_yu else 1.0
            V.torso_diafragma(c, 840, 655, 0.24 * kk(t, t_tu, t_tu + 0.3) + 0.01, jerk, kk(t, t_yu + 0.8, t_yu + 1.4) if t >= t_yu else 0.0, t)
        a = max(0.0, math.sin(t * 5.2)) ** 6 if (t < t_yh or t >= t_loop) else 0.0
        if t_es <= t < t_yh:
            a = 1.0
        if t < t_tu or t_es <= t < t_yh or t >= t_loop:
            text_center(c, "¡HIC!", hx + 170, hy - 110 - 20 * a, 70 + 30 * a, YEL, "Inter Display", outline=10, alpha=0.25 + 0.75 * a)

    return un_mundo(tm, cam, bg, jag, mid, front, sfx=[(0.0, S.stamp_hit(), 0.6)])


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Tu diafragma"), st("¿POR QUÉ EL HIPO?", 540, 280, 104, WHITE, -3, RED)),
        (T("Tu diafragma"), T("y una"), st("EL DIAFRAGMA DA UN TIRÓN", 540, 290, 64, YEL, 3, DARK)),
        (T("y una"), T("Ese es"), st("LA GARGANTA SE CIERRA", 540, 290, 76, WHITE, -3, DARK)),
        (T("Y hay"), T("sería"), st("TEORÍA RARA", 540, 290, 104, YEL, 3, DARK)),
        (T("sería"), T("No está"), st("¿UN RESTO DE RENACUAJO?", 540, 290, 72, WHITE, -3, DARK)),
        (T("No está"), T("pero los"), st("NO DEMOSTRADO", 540, 290, 100, WHITE, 3, RED)),
        (T("pero los"), T("¿Tu truco"), st("HIPO ANTES DE NACER", 540, 290, 84, YEL, -3, DARK)),
    ] + cierre(T, end, ["¿TU TRUCO", "PARA QUITARLO?"], "¿Tu truco", "Y mándaselo", "por qué le") + [
        (T("por qué le"), end, st("¿POR QUÉ EL HIPO?", 540, 280, 104, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("sería"), S.whoosh(0.5), 0.5), (T("pero los"), S.pop(), 0.6), (T("¿Tu truco"), S.pop(), 0.7)]
