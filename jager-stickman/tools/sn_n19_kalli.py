"""Short nativo 19 · Secuela de Krampus: los kallikántzaros. Anuncia el vídeo 2 (Tradiciones terroríficas, 23-12, 19:00)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v7 as V7
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st
from sn_n02_krampus import krampus

MUSIC = "vals_oscuro"
INK = (0.1, 0.09, 0.1)
SKIN = (0.30, 0.36, 0.26)
SKIN_D = (0.20, 0.24, 0.17)


def kalli(ctx, x, ground, s=1.0, lt=0.0, facing=1, mood="malo", arms=0.0, hop=True):
    """Kallikántzaro: duendecillo oscuro, orejas grandes, ojos rojos, cola."""
    b = -abs(14 * math.sin(lt * 7)) if hop else 0
    ctx.save(); ctx.translate(x, ground + b); ctx.scale(s * facing, s)
    ctx.set_line_cap(1); ctx.set_line_join(1)
    for lx in (-28, 28):                                    # piernas
        ctx.move_to(lx, -70); ctx.line_to(lx * 1.3, 0)
        ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-50, -90); ctx.curve_to(-120, -80, -130, -150, -95, -170)   # cola
    ctx.set_source_rgb(*SKIN_D); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-95, -170); ctx.line_to(-115, -190); ctx.line_to(-80, -185); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(0, -120); ctx.scale(1, 1.15)       # cuerpo
    ctx.arc(0, 0, 55, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for sgn in (-1, 1):                                     # brazos
        a = -0.4 - arms * 1.4
        ctx.move_to(sgn * 45, -140)
        ctx.line_to(sgn * (45 + 60 * math.cos(a)), -140 + 60 * math.sin(a) * (1 if sgn else 1))
        ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    hy = -230
    for sgn in (-1, 1):                                     # orejas
        ctx.move_to(sgn * 40, hy - 15); ctx.line_to(sgn * 115, hy - 55); ctx.line_to(sgn * 50, hy + 20); ctx.close_path()
        ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(sgn * 20, hy - 50); ctx.line_to(sgn * 32, hy - 85); ctx.line_to(sgn * 40, hy - 45)   # cuernitos
        ctx.set_source_rgb(0.9, 0.85, 0.75); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, hy, 58, 0, 2 * math.pi)                      # cabeza
    ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for ex in (-20, 20):                                    # ojos rojos
        glow(ctx, ex, hy - 8, 22, (1, 0.2, 0.1), 0.5)
        ctx.arc(ex, hy - 8, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.25, 0.15); ctx.fill()
        ctx.arc(ex + 2, hy - 8, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if mood == "malo":                                      # sonrisa con dientes
        ctx.move_to(-28, hy + 20); ctx.curve_to(-10, hy + 40, 10, hy + 40, 28, hy + 20)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        for tx in (-14, 0, 14):
            ctx.move_to(tx - 5, hy + 28); ctx.line_to(tx, hy + 38); ctx.line_to(tx + 5, hy + 28)
            ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif mood == "confuso":
        ctx.move_to(-20, hy + 30); ctx.line_to(-5, hy + 25); ctx.line_to(8, hy + 32); ctx.line_to(22, hy + 26)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    else:                                                   # dormido / asustado
        ctx.arc(0, hy + 28, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def colador(ctx, x, y, s=1.0, hi=-1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-110, 0); ctx.line_to(-170, -10); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(0, 0, 110, 0, math.pi); ctx.close_path()
    ctx.set_source_rgb(0.78, 0.80, 0.84); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    k = 0
    for row in range(4):
        for col in range(-4, 5):
            hx, hy = col * 22 + (row % 2) * 11, 18 + row * 22
            if hx * hx + hy * hy < 95 * 95:
                ctx.arc(hx, hy, 6, 0, 2 * math.pi)
                ctx.set_source_rgb(*((1, 0.85, 0.2) if k < hi else (0.25, 0.25, 0.3))); ctx.fill()
                k += 1
    ctx.restore()


def arbol_mundo(ctx, x, ground, cut=0.6, lt=0.0):
    """Tronco gigante bajo tierra con un corte de sierra."""
    ctx.rectangle(x - 120, 0, 240, ground)
    ctx.set_source_rgb(0.42, 0.28, 0.16); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for k in range(7):
        ctx.move_to(x - 90 + k * 30, 0); ctx.line_to(x - 85 + k * 30, ground)
        ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4); ctx.stroke()
    cy = ground - 300
    ctx.move_to(x + 120, cy - 12); ctx.line_to(x + 120 - 240 * cut, cy); ctx.line_to(x + 120, cy + 12); ctx.close_path()
    ctx.set_source_rgb(0.08, 0.05, 0.03); ctx.fill()
    for k in range(5):                                       # raíces
        a = -0.4 + k * 0.2
        ctx.move_to(x, ground); ctx.curve_to(x + 300 * math.cos(a + 1.5), ground + 60, x + 500 * math.cos(a + 1.5), ground + 40,
                                            x + 700 * math.cos(a + 1.4), ground + 120)
        ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.set_line_width(22 - 3 * k); ctx.stroke()


def bajo_tierra(ctx, lt):
    F.fondo_oscuro(ctx, lt, 0.0)
    ctx.rectangle(0, 0, 1920, 1080); ctx.set_source_rgba(0.25, 0.15, 0.08, 0.85); ctx.fill()
    for k in range(40):
        ctx.arc((k * 173) % 1920, (k * 97) % 1080, 6 + k % 5, 0, 2 * math.pi)
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    arbol_mundo(ctx, 1000, 900, 0.55 + 0.05 * math.sin(lt * 2), lt)
    ctx.rectangle(0, 900, 1920, 180); ctx.set_source_rgb(0.18, 0.10, 0.05); ctx.fill()


def salon_chimenea(c, lt, dark=0.25, fx=1180):
    F.casa_madera(c, lt, dark, wallpaper=True)
    P.fireplace(c, fx, 900, lt, 460)


def jag(name, x=820, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    def hook_mid(c, lt, jp):
        u = ease_out(win(lt, 0.2, 0.9))
        for k in range(8):                                   # hollín cayendo
            c.arc(1150 + (k * 37) % 120, 640 + ((lt * 300 + k * 60) % 220), 6, 0, 2 * math.pi)
            c.set_source_rgba(0.1, 0.1, 0.1, 0.7); c.fill()
        kalli(c, 1180, 900 - 260 * (1 - u), 0.75, lt, -1)
    hook = dict(cam=(1010, 560, 1.05), bg=lambda c, lt: salon_chimenea(c, lt), jag=jag("miedo", 830, 900, 1.4, "asustado"),
                mid=hook_mid)
    return [
        esc(tm, 0.0, "En Grecia,", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "En Grecia,", "El resto", (1010, 560, 1.05), lambda c, lt: salon_chimenea(c, lt), jag("sorpresa", 820, ex="sorprendido"),
            mid=lambda c, lt, jp: (kalli(c, 1120, 900, 0.75 * back(win(lt, 0.0, 0.4)), lt, -1),
                                   kalli(c, 1260, 900, 0.6 * back(win(lt, 0.5, 0.9)), lt + 0.3, -1))),
        esc(tm, "El resto", "Pero en", (1000, 560, 1.05), bajo_tierra, None,
            mid=lambda c, lt, jp: (kalli(c, 790, 900, 0.75, lt, 1, arms=0.6 + 0.3 * math.sin(lt * 8)),
                                   V7.saw(c, 830 + 30 * math.sin(lt * 8), 610, 1.3, 0),
                                   kalli(c, 1210, 900, 0.65, lt + 0.5, -1, arms=0.6))),
        esc(tm, "Pero en", "Durante", (1000, 560, 1.05), lambda c, lt: (F.tejado_nevado(c, lt), P.chimney_top(c, 1050, 560, 240)), None,
            mid=lambda c, lt, jp: (kalli(c, 960, lerp(980, 560, ease_out(win(lt, 0.0, 0.6))), 0.6, lt, 1),
                                   kalli(c, 1130, lerp(1080, 560, ease_out(win(lt, 0.4, 1.0))), 0.55, lt + 0.3, -1))),
        esc(tm, "Durante", "¿Cómo te", (1000, 560, 1.05), lambda c, lt: salon_chimenea(c, lt, 0.4), jag("miedo", 800, ex="asustado"),
            mid=lambda c, lt, jp: (P.gift(c, 1000, 880, 0.9, (0.85, 0.2, 0.2)),
                                   kalli(c, 1060 + 80 * math.sin(lt * 3), 900, 0.6, lt, -1),
                                   kalli(c, 1230, 900, 0.55, lt + 0.2, -1, arms=1.0),
                                   P.sparks(c, 1000, 820, win(lt, 0.8, 1.6), 10, 3))),
        esc(tm, "¿Cómo te", "Deja el", (1000, 560, 1.05), lambda c, lt: salon_chimenea(c, lt), jag("pensando", 900, ex="pensativo")),
        esc(tm, "Deja el", "Y pon", (1000, 560, 1.05), lambda c, lt: (salon_chimenea(c, lt, 0.5),
                                                                       glow(c, 1180, 760, 320, (1, 0.6, 0.2), 0.5)),
            jag("senalar", 820, ex="picaro"),
            mid=lambda c, lt, jp: P.fire(c, 1180, 880, 300, 260, lt, 1.4)),
        esc(tm, "Y pon", "¿Por qué?", (1000, 560, 1.05), lambda c, lt: (F.casa_madera(c, lt, 0.3), P.door(c, 1180, 900, 0.0)),
            jag("explicar", 820, ex="feliz"),
            mid=lambda c, lt, jp: colador(c, 1180, lerp(700, 840, ease_out(win(lt, 0.0, 0.5))), 0.9)),
        esc(tm, "¿Por qué?", "Se pasan", (1000, 560, 1.05), lambda c, lt: (F.casa_madera(c, lt, 0.6), P.door(c, 1180, 900, 0.0)), None,
            mid=lambda c, lt, jp: (colador(c, 930, 840, 0.9, hi=int(lt * 1.2) % 3),
                                   kalli(c, 1180, 900, 0.8, lt, -1, "confuso", arms=0.3, hop=False),
                                   text_center(c, ("1…", "2…", "¿?")[int(lt * 1.2) % 3], 1180, 560, 90, YEL, "Inter Display", outline=10))),
        esc(tm, "Se pasan", "¿Tú", (1000, 560, 1.05),
            lambda c, lt: (F.casa_madera(c, lt, lerp(0.6, 0.0, win(lt, 0.8, 2.4))), P.window(c, 850, 420, 260, 240, night=lt < 1.6),
                           glow(c, 850, 420, 260, (1, 0.85, 0.4), 0.6 * win(lt, 1.2, 2.4))),
            jag("celebrar", 1150, ex="feliz"),
            mid=lambda c, lt, jp: (colador(c, 930, 840, 0.9),
                                   kalli(c, lerp(960, 300, ease_out(win(lt, 1.4, 2.4))), 900, 0.7, lt, -1, "asustado"))),
        esc(tm, "¿Tú", "Así que", (1000, 560, 1.05), lambda c, lt: salon_chimenea(c, lt), jag("senalar", 760, ex="picaro"),
            mid=lambda c, lt, jp: (krampus(c, pose("jarras", Pose(x=1000, ground=900, scale=1.2, facing=-1, expr="enfadado")), lt, 0.3),
                                   kalli(c, 1240, 900, 0.7, lt, -1))),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En Grecia,"), st("NO ES PAPÁ NOEL", 540, 280, 96, WHITE, -3, RED)),
        (T("En Grecia,"), T("El resto"), st("KALLIKÁNTZAROS", 540, 300, 104, YEL, 3)),
        (T("El resto"), T("Pero en"), st("SIERRAN EL ÁRBOL DEL MUNDO", 540, 300, 66, WHITE, -3, DARK)),
        (T("Pero en"), T("Durante"), st("…Y EN NAVIDAD SALEN", 540, 300, 84, YEL, 3)),
        (T("Durante"), T("¿Cómo te"), st("12 DÍAS DE CAOS", 540, 300, 100, RED, -3, DARK)),
        (T("¿Cómo te"), T("Deja el"), st("¿CÓMO TE LIBRAS?", 540, 300, 96, WHITE, -3)),
        (T("Deja el"), T("Y pon"), st("FUEGO TODA LA NOCHE", 540, 300, 84, YEL, 3)),
        (T("Y pon"), T("¿Por qué?"), st("UN COLADOR", 540, 300, 130, WHITE, -4, DARK)),
        (T("¿Por qué?"), T("Se pasan"), st("NO SABEN PASAR DEL 2", 540, 300, 84, YEL, 3)),
        (T("Se pasan"), T("¿Tú"), st("…HASTA QUE SALE EL SOL", 540, 300, 78, WHITE, -3)),
    ] + cierre_estreno(T, end, ["¿KRAMPUS O UN", "KALLIKÁNTZARO?"], "¿Tú", "¿Tú", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("GUÁRDALO PARA NOCHEBUENA", 540, 1600, 58, YEL, 2, DARK)),
        (T("Así que"), end, st("NO ES PAPÁ NOEL", 540, 280, 96, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("En Grecia,"), S.pop(), 0.6), (T("Durante"), S.boom(0.5), 0.5), (T("¿Tú"), S.pop(), 0.7)]
