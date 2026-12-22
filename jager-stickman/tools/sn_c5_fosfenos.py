"""Short c5 · ¿Por qué ves lucecitas al frotarte los ojos? (L1 cuerpo · Short E)."""
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"


def negro(c, lt):
    c.set_source_rgb(0.02, 0.02, 0.05); c.paint()


def luces(c, lt):
    negro(c, lt)
    V.fosfenos(c, 1010, 400, 0.75, lt, 1.0)


def escenas(tm):
    hook = dict(cam=CAM, bg=luces, jag=j("llorar", 1010, 900, 1.45, "dormido"))

    def apretar(c, lt, jp):
        V.ojo_corte(c, 980, 450, 0.72, min(1.0, lt * 1.5), lt, 0.0)

    def chispa(c, lt, jp):
        V.ojo_corte(c, 980, 450, 0.72, 1.0, lt, 1.0)

    def cerebro(c, lt, jp):
        V.fosfenos(c, 1010, 450, 0.6, lt, 0.8)
        V.cerebro(c, 1010, 400, 0.7 * pop(lt), 0.0, lt)

    def nombre(c, lt, jp):
        text_center(c, "FOSFENOS", 1010, 430, 110 * pop(lt) + 1, YEL, "Inter Display", outline=12)

    def cornea(c, lt, jp):
        V.ojo_corte(c, 980, 450, 0.72, 0.0, lt, 0.0)
        c.arc(1147, 450, 100, 0, 6.3); c.set_source_rgba(*RED, 0.25 + 0.2 * abs(__import__("math").sin(lt * 5))); c.fill()

    return [
        esc(tm, 0.0, "No hay", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "No hay", "Al apretar", CAM, negro, j("encogerse", 1010, 900, 1.45, "sorprendido")),
        esc(tm, "Al apretar", "y sus", CAMC, lab, None, mid=apretar),
        esc(tm, "y sus", "Tu cerebro", CAMC, lab, None, mid=chispa, sfx=[(0.1, S.pop(), 0.5)]),
        esc(tm, "Tu cerebro", "Se llaman", CAMC, negro, None, mid=cerebro),
        esc(tm, "Se llaman", "Pero ojo", CAMC, luces, None, mid=nombre),
        esc(tm, "Pero ojo", "y si ves", CAMC, lab, None, mid=cornea),
        esc(tm, "y si ves", "¿Qué formas", CAM, lab, j("stop", 900, 900, 1.45, "asustado"), sfx=[(0.2, S.stamp_hit(), 0.5)]),
        esc(tm, "¿Qué formas", "por qué ve", CAM, luces, j("pensando", 840, 900, 1.45, "pensativo")),
        esc(tm, "por qué ve", tm.end + 1, **hook),
    ]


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
        share(T, "Y mándaselo", "por qué ve", "MÁNDASELO AL QUE SE FROTA LOS OJOS"),
        (T("por qué ve"), end, st("¿QUÉ SON ESTAS LUCES?", 540, 280, 86, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Se llaman"), S.boom(0.5), 0.5), (T("Pero ojo"), S.stamp_hit(), 0.5), (T("¿Qué formas"), S.pop(), 0.7)]
