"""Short c6 · ¿Por qué los mosquitos te pican a ti y no a tu amigo? (L1 cuerpo · Short F, con sus límites dichos)."""
import math

from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

from jager import Pose, pose, v3, v13 as V13, v15 as V15  # noqa: E402,F401
from jager.fx import lerp, rounded, text_center  # noqa: E402,F401
from sn_cuerpo import contar  # noqa: E402,F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz


def terraza(c, lt):
    V.terraza_noche(c, lt)


def enjambre(c, lt, cx, cy, n=4, r=110, s=0.8):
    for k in range(n):
        a = lt * 2.5 + k * 6.28 / n
        V.mosquito(c, cx + r * math.cos(a), cy + 0.5 * r * math.sin(a), s, lt + k, 1 if math.sin(a) > 0 else -1)


def escenas(tm):
    """UN SOLO MUNDO: la terraza de noche, Jager acribillado y su amigo intacto. 0 cortes."""
    import math
    from jager import world_joints
    from sn_cuerpo import camara, guion_poses, kk, un_mundo
    T = R(tm)
    t_lo, t_en, t_ys, t_un, t_te = T("Lo de"), T("En dos"), T("y soltaron"), T("Una atraía"), T("tenía")
    t_ya, t_oj, t_tu, t_loop, end = T("Y años"), T("Ojo"), T("¿Tú eres"), T(("por qué los mosquitos", 1)), tm.end
    MED = [(960, 420), (1080, 420), (1200, 420)]
    cam = camara(T, CAM, [("Una atraía", "Y años", (1040, 450, 1.5))])
    jag = guion_poses(T, [(0, "rascarse", "enfadado"), ("Lo de", "stop", "chulo"), ("En dos", "presentar", "feliz"),
                          ("Y años", "triste", "triste"), ("Ojo", "explicar_uno", "pensativo"), ("¿Tú eres", "pensando", "nervioso"),
                          (("por qué los mosquitos", 1), "rascarse", "enfadado")])

    def bg(c, t):
        V.terraza_noche(c, t)
        V.cara(c, 1210, 640, 55, 0.0)                              # el amigo: ni una picadura
        if t >= t_en - 0.2:
            u = kk(t, t_en, t_en + 0.5)
            c.move_to(900, 300); c.line_to(900 + 400 * u, 300); c.set_source_rgb(0.9, 0.9, 0.9); c.set_line_width(4); c.stroke()

    def swarm(c, t, cx, cy, n, r, s):
        for i in range(n):
            a = t * 2.5 + i * 6.28 / n
            V.mosquito(c, cx + r * math.cos(a), cy + 0.5 * r * math.sin(a), s, t + i, 1 if math.sin(a) > 0 else -1)

    def mid(c, t, jp):
        if t >= t_en:
            for k, (x, y) in enumerate(MED):
                sm = 1.0 if t >= t_ys else 0.0
                V.media_nailon(c, x, y - 40 * (1 - kk(t, t_en + 0.2 * k, t_en + 0.5 + 0.2 * k)), 0.45, 0.0, sm, t + k)

    def front(c, t, jp):
        hx, hy = world_joints(jp)["head"]
        on_jager = t < t_ys or t >= t_ya
        if on_jager:
            swarm(c, t, hx, hy + 120, 5, 110, 0.5)
            for i in range(7):
                c.arc(hx - 30 + (i * 37) % 70, hy + 90 + (i * 53) % 220, 6, 0, 6.3); c.set_source_rgb(0.95, 0.35, 0.35); c.fill()
        else:
            u = kk(t, t_un, t_un + 0.8)
            x = lerp(1080, 960, u)
            swarm(c, t, x, 440, 6, lerp(160, 70, u), 0.4)
        if t_lo <= t < t_en:                                       # ¿sangre dulce? tachada
            c.save(); c.translate(1040, 420)
            c.move_to(0, -60); c.curve_to(50, 0, 40, 50, 0, 50); c.curve_to(-40, 50, -50, 0, 0, -60); c.set_source_rgb(0.85, 0.1, 0.15); c.fill()
            u = kk(t, t_lo + 1.0, t_lo + 1.3)
            c.move_to(-70, -70); c.line_to(-70 + 140 * u, -70 + 140 * u); c.set_source_rgb(*RED); c.set_line_width(12); c.stroke()
            c.restore()
        if t_en <= t < t_ys:
            contar(c, lambda u: str(int(lerp(2000, 2022, u))), t, t_en, 0.7, 1060, 560, 80, WHITE)
        if t_un <= t < t_ya:
            contar(c, lambda u: f"x{int(round(lerp(1, 100, u)))}", t, T("cien"), 0.8, 1110, 760, 80, YEL)
        if t_te <= t < t_ya:                                       # ácidos grasos que salen de la media 1
            for i in range(5):
                u = (t * 0.5 + i / 5) % 1
                V._ell(c, 960 + 40 * math.sin(i + t), 420 - 140 * u, 22, 14); c.set_source_rgba(0.55, 0.85, 0.35, 0.9 * (1 - u)); c.fill()
        if t_ya <= t < t_oj:                                       # imán para siempre
            c.save(); c.translate(hx, hy - 150); k = kk(t, t_ya, t_ya + 0.3); c.scale(0.5 * k + 0.01, 0.5 * k + 0.01)
            c.arc(0, 0, 90, math.pi, 0); c.set_source_rgb(*RED); c.set_line_width(60); c.stroke()
            for dx in (-90, 90):
                c.rectangle(dx - 30, 0, 60, 70); c.set_source_rgb(*RED); c.fill()
                c.rectangle(dx - 30, 50, 60, 30); c.set_source_rgb(0.85, 0.85, 0.9); c.fill()
            c.restore()

    return un_mundo(tm, cam, bg, jag, mid, front, sfx=[(0.0, S.stamp_hit(), 0.6)])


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
        (T(("por qué los mosquitos", 1)), end, st("¿POR QUÉ A MÍ?", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Una atraía"), S.boom(0.5), 0.5), (T("Y años"), S.stamp_hit(), 0.5), (T("¿Tú eres"), S.pop(), 0.7)]
