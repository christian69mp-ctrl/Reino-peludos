"""Short c3 · ¿Por qué lloras al cortar cebolla? (L1 cuerpo · Short C)."""
import math

from jager import world_joints
from jager import v12 as V12, v15 as V15
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"


def cocina(c, lt):
    V.cocina(c, lt)


def escenas(tm):
    def cebolla_d(c, lt, jp):
        V.cebolla_cortada(c, 1150, 600, 0.7, 1.0, 1.0, lt)

    hook = dict(cam=CAM, bg=cocina, jag=j("llorar", 850, 900, 1.45, "llorando"), front=cebolla_d)

    def ataca(c, lt, jp):
        V.cebolla_cortada(c, 1010, 520, 1.3 * pop(lt, 0, 0.3), 1.0, 0.6, lt)
        k = 1.3 * pop(lt, 0, 0.3)
        for dx in (-1, 1):
            ex, ey = 1010 + dx * 75 * k, 470
            c.arc(ex, ey, 22 * k, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(4); c.stroke()
            c.arc(ex - dx * 6, ey + 4, 10 * k, 0, 6.3); c.fill()
            c.move_to(ex - 30 * k, ey - 40 * k + dx * 12 * k); c.line_to(ex + 30 * k, ey - 40 * k - dx * 12 * k); c.set_line_width(9); c.stroke()

    def cajones(c, lt, jp):
        V.celula_cajones(c, 1010, 430, 0.95, 0.0, lt)

    def mezcla(c, lt, jp):
        u = win(lt, 0.3, 1.6)
        V.celula_cajones(c, 1010, 430, 0.95, u, lt)
        V.cuchillo(c, 1200 - 300 * u, 230 + 120 * u, 0.8, 0.5)

    def ojo(c, lt, jp):
        V12.big_eye(c, 1010, 430, 1.2, 0.3)
        for k in range(8):
            u = (lt * 0.6 + k / 8) % 1
            V._ell(c, 900 + k * 30, 700 - 300 * u, 30, 20); c.set_source_rgba(0.85, 0.95, 0.55, 0.6 * (1 - u)); c.fill()
        for k in range(3):
            u = (lt * 1.2 + k / 3) % 1
            c.arc(860 + k * 140, 520 + 150 * u, 14, 0, 6.3); c.set_source_rgba(*V.WATER, 1 - u); c.fill()

    def bichos(c, lt, jp):
        V.cebolla_cortada(c, 1010, 560, 1.0, 0.0, 0.0, lt)
        for k in range(3):
            x = 840 + k * 170 + 40 * math.sin(lt * 2 + k)
            V15.bedbug(c, x, 470 - 30 * math.sin(lt * 3 + k), 3.0, lt)
        if lt > 0.8:
            V.cebolla_cortada(c, 1010, 560, 1.0, 0.0, 1.0, lt)

    def truco(c, lt, jp):
        V.cuchillo(c, 1210, 330, 0.85 * pop(lt), -0.5, True)
        V.glow(c, 860, 430, 80, (1, 1, 1), 0.7 * abs(math.sin(lt * 4))) if hasattr(V, "glow") else None

    def gafas(c, lt, jp):
        hx, hy = world_joints(jp)["head"]
        V.gafas_buceo(c, hx, hy - 6, 0.55 * jp.scale / 1.45)

    return [
        esc(tm, 0.0, "Porque", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Porque", "Dentro", CAMC, cocina, None, mid=ataca),
        esc(tm, "Dentro", "Cuando", CAMC, lab, None, mid=cajones),
        esc(tm, "Cuando", "Ese gas", CAMC, lab, None, mid=mezcla, sfx=[(1.4, S.pop(), 0.5)]),
        esc(tm, "Ese gas", "Es su", CAMC, lab, None, mid=ojo),
        esc(tm, "Es su", "Truco:", CAMC, cocina, None, mid=bichos),
        esc(tm, "Truco:", "¿Gafas", CAM, cocina, j("senalar", 830, 900, 1.45, "chulo"), mid=truco),
        esc(tm, "¿Gafas", ("por qué lloras", 1), CAM, cocina, j("jarras", 900, 900, 1.45, "chulo"), front=gafas),
        esc(tm, ("por qué lloras", 1), tm.end + 1, **hook),
    ]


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
        share(T, "Y mándaselo", ("por qué lloras", 1), "MÁNDASELO A QUIEN SIEMPRE LLORA EN LA COCINA"),
        (T(("por qué lloras", 1)), end, st("NO ESTÁS TRISTE", 540, 280, 104, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Porque"), S.boom(0.5), 0.5), (T("Ese gas"), S.whoosh(0.5), 0.5), (T("Truco:"), S.pop(), 0.6),
            (T("¿Gafas"), S.pop(), 0.7)]
