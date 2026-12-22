"""Short c3 · ¿Por qué lloras al cortar cebolla? (L1 cuerpo · Short C)."""
import math

from jager import world_joints
from jager import v12 as V12, v15 as V15
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def cocina(c, lt):
    V.cocina(c, lt)


def escenas(tm):
    """UN SOLO MUNDO: la cocina de Jager y SU cebolla. 0 cortes; la cámara entra en la cebolla y vuelve."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_po, t_de, t_cu, t_ga, t_eg = T("Porque"), T("Dentro"), T("Cuando"), T("un gas."), T("Ese gas")
    t_su, t_tr, t_go, t_y, t_loop, end = T("Es su"), T("Truco:"), T("¿Gafas"), T("Y mándaselo"), T(("por qué lloras", 1)), tm.end
    OX, OY = 1150, 690
    cam = camara(T, CAM, [("Dentro", "Ese gas", (1150, 640, 1.9))])
    jag = guion_poses(T, [(0, "llorar", "llorando"), ("Porque", "miedo", "asustado"), ("Dentro", "pensando", "pensativo"),
                          ("Ese gas", "llorar", "llorando"), ("Es su", "senalar", "sorprendido"), ("Truco:", "senalar", "chulo"),
                          ("¿Gafas", "jarras", "chulo"), ("Y mándaselo", "senalar", "picaro"), (("por qué lloras", 1), "llorar", "llorando")])

    def bg(c, t):
        V.cocina(c, t)

    def gas_on(t):
        return max(1 - kk(t, 1.6, 2.2), kk(t, t_ga - 0.3, t_ga + 0.3) * (1 - kk(t, t_tr - 0.3, t_tr)), kk(t, t_y, t_y + 0.5))

    def mid(c, t, jp):
        V.cebolla_cortada(c, OX, OY, 0.55, 1.0, 0.0, t)
        if t_de <= t < t_eg:                                    # dentro de la cebolla: los dos cajones se mezclan
            V.celula_cajones(c, OX, OY - 50, 0.42 * kk(t, t_de, t_de + 0.35) + 0.01, kk(t, t_cu + 0.3, t_ga), t)
        # cuchillo: cae en el fotograma 0, vuelve a cortar en «Cuando», y en el truco brilla
        drop = max(1 - kk(t, 0.0, 0.25), 1 - kk(t, t_cu + 0.2, t_cu + 0.6) if t >= t_cu and t < t_eg else 0, 1 - kk(t, end - 0.3, end) if t >= end - 0.3 else 0)
        kx, ky = OX + 40, OY - 120 - 160 * drop
        V.cuchillo(c, kx, ky, 0.55, -0.3)
        if t_tr <= t < t_go:
            u = (t * 2) % 1
            c.move_to(kx - 80 + 160 * u, ky - 30); c.line_to(kx - 60 + 160 * u, ky - 60)
            c.set_source_rgba(1, 1, 1, 1 - u); c.set_line_width(6); c.stroke()

    def front(c, t, jp):
        hx, hy = world_joints(jp)["head"]
        g = gas_on(t)
        if g > 0.01:                                            # gas de la cebolla a los ojos de Jager
            for i in range(9):
                u = (t * 0.6 + i / 9) % 1
                x = OX + (hx + 20 - OX) * u; y = OY - 60 + (hy - OY + 60) * u - 80 * math.sin(math.pi * u)
                V._ell(c, x, y, 22, 14); c.set_source_rgba(0.85, 0.95, 0.5, 0.75 * g * (1 - 0.5 * u)); c.fill()
        if t < t_po or t_eg <= t < t_su or t >= t_loop:         # lágrimas
            for i in range(2):
                u = (t * 1.4 + i / 2) % 1
                c.arc(hx - 15 + 30 * i, hy + 20 + 120 * u, 7, 0, 6.3); c.set_source_rgba(*V.WATER, 1 - u); c.fill()
        if t_su <= t < t_tr:                                     # los bichos van a morderla y huyen del gas
            for i in range(3):
                u = kk(t, t_su + 0.2 * i, t_su + 1.2 + 0.2 * i)
                back_ = kk(t, t_su + 1.4, t_su + 2.0)
                x = lerp(1290, OX + 40, u) + 200 * back_
                V15.bedbug(c, x, OY + 40 - 40 * i, 2.4, t)
        if t_go <= t < t_y:                                       # gafas de bucear
            V.gafas_buceo(c, hx, hy - 6, 0.5)

    return un_mundo(tm, cam, bg, jag, mid, front, sfx=[(0.0, S.stamp_hit(), 0.6)])


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Porque"), st("NO ESTÁS TRISTE", 540, 280, 104, WHITE, -3, RED)),
        (T("Porque"), T("Dentro"), st("TE ESTÁ ATACANDO", 540, 290, 96, YEL, 3, DARK)),
        (T("Dentro"), T("Cuando"), st("2 INGREDIENTES SEPARADOS", 540, 290, 66, WHITE, -3, DARK)),
        (T("Cuando"), T("Ese gas"), st("SE MEZCLAN = GAS", 540, 290, 96, YEL, 3, RED)),
        (T("Ese gas"), T("Es su"), st("IRRITA TUS OJOS", 540, 290, 100, WHITE, -3, DARK)),
        (T("Es su"), T("Truco:"), st("DEFENSA ANTIBICHOS", 540, 290, 90, YEL, 3, DARK)),
        (T("Truco:"), T("¿Gafas"), st("CUCHILLO BIEN AFILADO", 540, 290, 80, WHITE, -3, RED)),
    ] + cierre(T, end, ["¿GAFAS DE BUCEAR", "O CUCHILLO AFILADO?"], "¿Gafas", "Y mándaselo", ("por qué lloras", 1)) + [
        (T(("por qué lloras", 1)), end, st("NO ESTÁS TRISTE", 540, 280, 104, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Porque"), S.boom(0.5), 0.5), (T("Ese gas"), S.whoosh(0.5), 0.5), (T("Truco:"), S.pop(), 0.6),
            (T("¿Gafas"), S.pop(), 0.7)]
