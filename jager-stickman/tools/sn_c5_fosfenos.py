"""Short c5 · ¿Por qué ves lucecitas al frotarte los ojos? (L1 cuerpo · Short E)."""
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def negro(c, lt):
    c.set_source_rgb(0.02, 0.02, 0.05); c.paint()


def luces(c, lt):
    negro(c, lt)
    V.fosfenos(c, 1010, 400, 0.75, lt, 1.0)


def escenas(tm):
    """UN SOLO MUNDO: Jager a oscuras frotándose los ojos. 0 cortes; la cámara entra en su ojo y vuelve."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_no, t_ap, t_ys, t_tu, t_se = T("No hay"), T("Al apretar"), T("y sus"), T("Tu cerebro"), T("Se llaman")
    t_po, t_si, t_qu, t_loop, end = T("Pero ojo"), T("y si ves"), T("¿Qué formas"), T("por qué ve"), tm.end
    cam = camara(T, CAM, [("Al apretar", "Tu cerebro", (850, 500, 2.2))])
    jag = guion_poses(T, [(0, "llorar", "dormido"), ("No hay", "encogerse", "sorprendido"), ("Al apretar", "llorar", "dormido"),
                          ("Tu cerebro", "flipando", "flipando"), ("Pero ojo", "stop", "asustado"), ("y si ves", "senalar", "nervioso"),
                          ("¿Qué formas", "pensando", "pensativo"), ("por qué ve", "llorar", "dormido")])

    def lights(t):                                              # las luces explotan en el fotograma 0 y en el bucle
        return max(1 - kk(t, 1.8, 2.6), kk(t, t_tu, t_tu + 0.4) * (1 - kk(t, t_po - 0.3, t_po)), kk(t, t_qu, t_qu + 0.4), kk(t, t_loop - 0.2, t_loop + 0.2))

    def bg(c, t):
        c.set_source_rgb(0.04, 0.04, 0.08); c.paint()
        c.rectangle(0, 900, 2200, 400); c.set_source_rgb(0.1, 0.09, 0.14); c.fill()
        a = lights(t)
        if a > 0.01:
            burst = 1 + 0.6 * max(0.0, 1 - t / 0.5)
            V.fosfenos(c, 1010, 420, 0.55 * burst, t, a)

    def front(c, t, jp):
        hx, hy = world_joints(jp)["head"]
        if t_ap <= t < t_tu:                                     # dentro del ojo: el dedo empuja la retina
            V.ojo_corte(c, hx + 6, hy - 4, 0.16 * kk(t, t_ap, t_ap + 0.3) + 0.01, kk(t, t_ap + 0.3, t_ys), t, kk(t, t_ys, t_ys + 0.3))
        if t_tu <= t < t_po:
            V.cerebro(c, hx, hy - 110, 0.3 * kk(t, t_tu, t_tu + 0.3) + 0.01, 0.0, t)
        if t_po <= t < t_si:                                     # aviso: córnea
            c.arc(hx + 18, hy - 6, 22, 0, 6.3); c.set_source_rgba(*RED, 0.4 + 0.3 * abs(math.sin(t * 6))); c.fill()
        if t_si <= t < t_qu:                                     # oculista: destello sin frotar
            u = (t * 1.5) % 1
            c.arc(hx + 18, hy - 6, 10 + 60 * u, 0, 6.3); c.set_source_rgba(1, 1, 0.7, 1 - u); c.set_line_width(5); c.stroke()

    return un_mundo(tm, cam, bg, jag, None, front, sfx=[(0.0, S.stamp_hit(), 0.6), (0.02, S.boom(0.5), 0.4)])


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("No hay"), st("¿QUÉ SON ESTAS LUCES?", 540, 280, 86, WHITE, -3, RED)),
        (T("No hay"), T("Al apretar"), st("NO HAY NINGUNA LUZ", 540, 290, 90, YEL, 3, DARK)),
        (T("Al apretar"), T("y sus"), st("EMPUJAS LA RETINA", 540, 290, 90, WHITE, -3, DARK)),
        (T("y sus"), T("Tu cerebro"), st("SEÑAL FALSA DE LUZ", 540, 290, 90, YEL, 3, RED)),
        (T("Tu cerebro"), T("Se llaman"), st("TU CEREBRO SE LO CREE", 540, 290, 80, WHITE, -3, DARK)),
        (T("Pero ojo"), T("y si ves"), st("FROTAR FUERTE DAÑA LA CÓRNEA", 540, 290, 58, WHITE, 3, RED)),
        (T("y si ves"), T("¿Qué formas"), st("DESTELLOS SIN FROTAR: OCULISTA", 540, 290, 56, YEL, -3, RED)),
    ] + cierre(T, end, ["¿QUÉ FORMAS", "VES TÚ?"], "¿Qué formas", "Y mándaselo", "por qué ve") + [
        (T("por qué ve"), end, st("¿QUÉ SON ESTAS LUCES?", 540, 280, 86, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Se llaman"), S.boom(0.5), 0.5), (T("Pero ojo"), S.stamp_hit(), 0.5), (T("¿Qué formas"), S.pop(), 0.7)]
