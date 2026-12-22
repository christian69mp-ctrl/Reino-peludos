"""Short c2 · ¿Por qué odias tu voz cuando la oyes grabada? (L1 cuerpo · Short B)."""
from jager.fx import text_center
from sn_cuerpo import CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, R, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"


def escenas(tm):
    def hook_bg(c, lt):
        V.dormitorio(c, lt)

    def movil_d(c, lt, jp):
        V.movil(c, 1160, 470, 0.75 * pop(lt, 0, 0.3), lt)

    hook = dict(cam=CAM, bg=hook_bg, jag=j("miedo", 850, 900, 1.45, "asustado"), front=movil_d)

    def aire(c, lt, jp):
        V.cabeza_perfil(c, 960, 430, 0.85, lt, 0.0, 1.0)

    def hueso(c, lt, jp):
        V.cabeza_perfil(c, 960, 430, 0.85, lt, 1.0, 0.25)

    def graves(c, lt, jp):
        for k in range(7):
            h = (240 - k * 28) * min(1, lt * 2)
            c.rectangle(800 + k * 62, 560 - h, 44, h); c.set_source_rgb(*((0.95, 0.3, 0.2) if k < 3 else (0.6, 0.65, 0.75))); c.fill()
        text_center(c, "GRAVES", 880, 600, 40, WHITE, "Inter Display", outline=6)
        text_center(c, "AGUDOS", 1150, 600, 40, WHITE, "Inter Display", outline=6)

    def epico(c, lt, jp):
        for k in range(8):
            a = k * 0.785 + lt
            c.move_to(900, 560); c.line_to(900 + 700 * __import__("math").cos(a), 560 + 700 * __import__("math").sin(a))
            c.set_source_rgba(1, 0.85, 0.3, 0.18); c.set_line_width(60); c.stroke()

    def grab(c, lt, jp):
        V.movil(c, 1010, 430, 1.0, lt, 1.0, "TU VOZ REAL")

    def chulo_movil(c, lt, jp):
        V.movil(c, 1180, 520, 0.45, lt)

    return [
        esc(tm, 0.0, "Porque", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Porque", "Cuando hablas", CAM, hook_bg, j("pensando", 900, 900, 1.45, "pensativo")),
        esc(tm, "Cuando hablas", "y también", CAMC, hook_bg, None, mid=aire),
        esc(tm, "y también", "Y el", CAMC, hook_bg, None, mid=hueso, sfx=[(0.2, S.boom(0.5), 0.4)]),
        esc(tm, "Y el", "Por eso", CAMC, lab, None, mid=graves),
        esc(tm, "Por eso", "La grabación", CAM, lab, j("biceps", 1010, 900, 1.5, "estrella"), mid=epico),
        esc(tm, "La grabación", "esa es", CAMC, hook_bg, None, mid=grab),
        esc(tm, "esa es", "¿Te has", CAM, hook_bg, j("facepalm", 960, 900, 1.5, "triste"), sfx=[(0.2, S.stamp_hit(), 0.5)]),
        esc(tm, "¿Te has", ("por qué odias", 1), CAM, hook_bg, j("encogerse", 850, 900, 1.45, "nervioso"), mid=chulo_movil),
        esc(tm, ("por qué odias", 1), tm.end + 1, **hook),
    ]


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
        share(T, "Mándaselo", ("por qué odias", 1), "MÁNDASELO AL QUE CANTA EN LOS AUDIOS"),
        (T(("por qué odias", 1)), end, st("¿ESA ES MI VOZ?", 540, 280, 104, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Cuando hablas"), S.whoosh(0.4), 0.5), (T("Por eso"), S.pop(), 0.6), (T("¿Te has"), S.pop(), 0.7)]
