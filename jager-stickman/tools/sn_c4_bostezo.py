"""Short c4 · ¿Por qué se contagia el bostezo? (L1 cuerpo · Short D)."""
from jager import v13 as V13
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz
HAIRS = ((0.3, 0.2, 0.12), (0.85, 0.65, 0.25), (0.12, 0.1, 0.1), (0.6, 0.3, 0.15))


def sala(c, lt):
    V.dormitorio(c, lt, 0.3)


def cadena(c, lt, x0=820, y=380, n=4, speed=1.0):
    for k in range(n):
        u = max(0.0, min(1.0, lt * speed - k * 0.5))
        yaw = __import__("math").sin(min(1.0, u) * 3.14159)
        V.cara(c, x0 + k * 130, y + (k % 2) * 60, 60, yaw, hair=HAIRS[k % 4])


def escenas(tm):
    """UN SOLO MUNDO: el salón de Jager con su familia en el sofá. 0 cortes."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_si, t_na, t_un, t_en, t_pe = T("Si has"), T("Nadie"), T("Una idea"), T("En un"), T("Pero eso")
    t_ot, t_se, t_cu, t_loop, end = T("Otra idea"), T("Se contagia más"), T("¿Cuántas"), T(("por qué se contagia", 1)), tm.end
    cam = camara(T, CAM, [("Una idea", "Pero eso", (860, 470, 1.6))])
    jag = guion_poses(T, [(0, "bostezar", "bostezo"), ("Si has", "senalar", "picaro"), ("Nadie", "encogerse", "pensativo"),
                          ("Una idea", "pensando", "pensativo"), ("Pero eso", "flipando", "sorprendido"), ("Otra idea", "enamorado", "enamorado"),
                          ("Se contagia más", "explicar", "hablando"), ("¿Cuántas", "bostezar", "bostezo"),
                          (("por qué se contagia", 1), "bostezar", "bostezo")])
    FAM = [(1000, 520), (1100, 560), (1200, 520)]

    def bg(c, t):
        V.dormitorio(c, t, 0.45)
        rounded(c, 940, 600, 320, 140, 30); c.set_source_rgb(0.55, 0.25, 0.3); c.fill()   # sofá

    def yawn_at(t, k):
        # la cadena: en el fotograma 0 ya bosteza el primero; se repite en «Pero eso», en el contagio y en el bucle
        def bump(a):
            u = t - a - 0.45 * k
            return math.sin(math.pi * u / 1.4) if 0 <= u < 1.4 else 0.0
        return max(bump(-0.3), bump(t_pe), bump(t_se), bump(t_cu + 0.5), bump(t_loop))

    def mid(c, t, jp):
        stranger = t_se <= t < t_cu
        for k, (x, y) in enumerate(FAM):
            if stranger and k == 2:
                V.cara(c, x, y, 52, 0.0, hair=(0.12, 0.1, 0.1), col=(0.8, 0.65, 0.5))
            else:
                V.cara(c, x, y, 52, yawn_at(t, k), hair=((0.3, 0.2, 0.12), (0.85, 0.65, 0.25), (0.6, 0.3, 0.15))[k])
        if stranger:
            text_center(c, "FAMILIA", 1040, 440, 30, YEL, "Inter Display", outline=6)
            text_center(c, "EXTRAÑO", 1205, 440, 28, WHITE, "Inter Display", outline=6)

    def front(c, t, jp):
        hx, hy = world_joints(jp)["head"]
        if t_un <= t < t_pe:                                     # cerebro caliente → bolsa fría en la frente
            cold = kk(t, t_en, t_en + 0.6)
            V.cerebro(c, hx + 120, hy - 40, 0.28 * kk(t, t_un, t_un + 0.3) + 0.01, 1.0 - 2 * cold, t)
            if t >= t_en:
                V.bolsa_frio(c, hx, hy - 40, 0.35)
                contar(c, lambda u: f"BOSTEZOS: {int(round(10 - 6 * u))}", t, t_en + 2.2, 1.2, 860, 330, 40, YEL)
        if t_ot <= t < t_se:
            V13.heart(c, hx + 150, hy - 60, 0.9 * kk(t, t_ot, t_ot + 0.3) + 0.01)
        if t >= t_cu and t < t_loop:
            contar(c, lambda u: f"¿{int(1 + 2 * u)}?", t, t_cu, 1.2, 1150, 340, 90, YEL)

    return un_mundo(tm, cam, bg, jag, mid, front, sfx=[(0.0, S.stamp_hit(), 0.6)])


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("Si has"), st("NO BOSTECES", 540, 280, 110, WHITE, -3, RED)),
        (T("Si has"), T("Nadie"), st("¿YA HAS BOSTEZADO?", 540, 290, 90, YEL, 3, DARK)),
        (T("Nadie"), T("Una idea"), st("NADIE LO SABE SEGURO", 540, 290, 80, WHITE, -3, DARK)),
        (T("Una idea"), T("En un"), st("IDEA 1: ENFRIAR EL CEREBRO", 540, 290, 62, YEL, 3, DARK)),
        (T("En un"), T("Pero eso"), st("BOLSA FRÍA = MENOS BOSTEZOS", 540, 290, 60, WHITE, -3, DARK)),
        (T("Pero eso"), T("Otra idea"), st("¿Y EL CONTAGIO?", 540, 290, 100, WHITE, 3, RED)),
        (T("Otra idea"), T("Se contagia más"), st("IDEA 2: EMPATÍA", 540, 290, 100, YEL, -3, DARK)),
        (T("Se contagia más"), T("¿Cuántas"), st("MÁS CON LOS TUYOS", 540, 290, 92, WHITE, 3, DARK)),
    ] + cierre(T, end, ["¿CUÁNTAS VECES", "HAS BOSTEZADO YA?"], "¿Cuántas", "Y mándaselo", ("por qué se contagia", 1)) + [
        (T(("por qué se contagia", 1)), end, st("NO BOSTECES", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Una idea"), S.pop(), 0.6), (T("Pero eso"), S.stamp_hit(), 0.5), (T("Otra idea"), S.pop(), 0.6),
            (T("¿Cuántas"), S.pop(), 0.7)]
