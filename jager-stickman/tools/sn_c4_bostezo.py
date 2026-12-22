"""Short c4 · ¿Por qué se contagia el bostezo? (L1 cuerpo · Short D)."""
from jager import v13 as V13
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"
HAIRS = ((0.3, 0.2, 0.12), (0.85, 0.65, 0.25), (0.12, 0.1, 0.1), (0.6, 0.3, 0.15))


def sala(c, lt):
    V.dormitorio(c, lt, 0.3)


def cadena(c, lt, x0=820, y=380, n=4, speed=1.0):
    for k in range(n):
        u = max(0.0, min(1.0, lt * speed - k * 0.5))
        yaw = __import__("math").sin(min(1.0, u) * 3.14159)
        V.cara(c, x0 + k * 130, y + (k % 2) * 60, 60, yaw, hair=HAIRS[k % 4])


def escenas(tm):
    def caras(c, lt, jp):
        cadena(c, lt, 880, 400, 3, 1.4)

    hook = dict(cam=CAM, bg=sala, jag=j("bostezar", 840, 900, 1.45, "bostezo"), mid=caras)

    def caliente(c, lt, jp):
        V.cerebro(c, 1010, 430, 1.0 * pop(lt), 1.0, lt)

    def frio(c, lt, jp):
        V.cerebro(c, 1010, 470, 0.9, -1.0, lt)
        V.bolsa_frio(c, 1010, 290, 0.8 * pop(lt))

    def contagio(c, lt, jp):
        cadena(c, lt, 820, 400, 4, 1.6)

    def empatia(c, lt, jp):
        V13.heart(c, 1150, 380, 1.6 * pop(lt) + 0.01)

    def familia(c, lt, jp):
        text_center(c, "FAMILIA", 880, 330, 40, WHITE, "Inter Display", outline=6)
        text_center(c, "EXTRAÑOS", 1150, 330, 40, WHITE, "Inter Display", outline=6)
        for k in range(2):
            V.cara(c, 880, 430 + k * 150, 60, abs(__import__("math").sin(lt * 1.5 + k)), hair=HAIRS[k])
            V.cara(c, 1150, 430 + k * 150, 60, 0.0, hair=HAIRS[k + 2])
        c.move_to(1010, 300); c.line_to(1010, 640); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4); c.stroke()

    return [
        esc(tm, 0.0, "Si has", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Si has", "Nadie", CAM, sala, j("senalar", 860, 900, 1.45, "picaro")),
        esc(tm, "Nadie", "Una idea", CAM, lab, j("encogerse", 1000, 900, 1.5, "pensativo")),
        esc(tm, "Una idea", "En un", CAMC, lab, None, mid=caliente),
        esc(tm, "En un", "Pero eso", CAMC, lab, None, mid=frio),
        esc(tm, "Pero eso", "Otra idea", CAMC, sala, None, mid=contagio),
        esc(tm, "Otra idea", "Se contagia más", CAM, sala, j("enamorado", 860, 900, 1.45, "enamorado"), mid=empatia),
        esc(tm, "Se contagia más", "¿Cuántas", CAMC, lab, None, mid=familia),
        esc(tm, "¿Cuántas", ("por qué se contagia", 1), CAM, sala, j("bostezar", 860, 900, 1.45, "bostezo")),
        esc(tm, ("por qué se contagia", 1), tm.end + 1, **hook),
    ]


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
        share(T, "Y mándaselo", ("por qué se contagia", 1), "MÁNDASELO A VER SI LE PILLAS"),
        (T(("por qué se contagia", 1)), end, st("NO BOSTECES", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Una idea"), S.pop(), 0.6), (T("Pero eso"), S.stamp_hit(), 0.5), (T("Otra idea"), S.pop(), 0.6),
            (T("¿Cuántas"), S.pop(), 0.7)]
