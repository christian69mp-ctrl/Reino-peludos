"""Short nativo 1 · El Gato de Navidad (Jólakötturinn). Enlaza con el vídeo 1 (Navidad)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager.fx import back, ease, ease_out, glow, lerp, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "vals_oscuro"
GREEN = (0.35, 0.85, 0.35)
J = Pose(x=1040, ground=900, scale=1.75)


def turf_house(ctx, x, ground, s=1.0, lit=True):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-95, -100, 190, 100); ctx.set_source_rgb(0.35, 0.28, 0.22); ctx.fill_preserve()
    ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-115, -95); ctx.curve_to(-55, -180, 45, -180, 115, -95); ctx.close_path()
    ctx.set_source_rgb(0.25, 0.45, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.stroke()
    ctx.rectangle(-55, -70, 40, 34); ctx.set_source_rgb(*((1, 0.8, 0.4) if lit else (0.1, 0.1, 0.2))); ctx.fill()
    if lit:
        glow(ctx, -35, -53, 70, (1, 0.8, 0.4), 0.4)
    ctx.restore()


def cat_eye_window(ctx, x, y, u, lt):
    """Ventana de noche con el ojo gigante del gato mirando dentro."""
    P.window(ctx, x, y, 380, 320, night=True)
    if u <= 0:
        return
    ctx.save(); ctx.rectangle(x - 186, y - 156, 372, 312); ctx.clip()
    glow(ctx, x, y, 260, (1, 0.85, 0.1), 0.5 * u)
    ctx.save(); ctx.translate(x + 30, y + 10); ctx.scale(1, u)
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 0.86, 0.15); ctx.fill()
    pw = 22 + 6 * math.sin(lt * 2)
    ctx.save(); ctx.translate(x + 30 + 20 * math.sin(lt * 1.3), y + 10); ctx.scale(1, u)
    ctx.move_to(0, -130); ctx.curve_to(pw, -30, pw, 30, 0, 130); ctx.curve_to(-pw, 30, -pw, -30, 0, -130); ctx.restore()
    ctx.set_source_rgb(0.05, 0.03, 0.02); ctx.fill()
    ctx.restore()
    ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(10)
    ctx.move_to(x, y - 160); ctx.line_to(x, y + 160); ctx.move_to(x - 190, y); ctx.line_to(x + 190, y); ctx.stroke()


def table(ctx, x, ground, food=1.0):
    ctx.rectangle(x - 200, ground - 190, 400, 26); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve()
    ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(4); ctx.stroke()
    for dx in (-170, 150):
        ctx.rectangle(x + dx, ground - 164, 20, 164); ctx.set_source_rgb(0.40, 0.24, 0.12); ctx.fill()
    if food > 0:
        ctx.save(); ctx.translate(x, ground - 196); ctx.scale(1, 0.32); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.96, 0.96, 0.94); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.stroke()
        ctx.save(); ctx.translate(x, ground - 230); ctx.scale(1.2, 0.8); ctx.arc(0, 0, 60, math.pi, 2 * math.pi)
        ctx.close_path(); ctx.restore()
        ctx.set_source_rgb(0.80, 0.50, 0.18); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.stroke()


def wool(ctx, x, y, s=1.0):
    for dx, dy, r in ((-40, 0, 46), (10, -20, 52), (55, 5, 44), (0, 28, 50), (-55, 30, 36), (50, 40, 38)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
        ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.fill_preserve()
        ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(3); ctx.stroke()


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «Te come un gato.» (y final del bucle)
        t0, t1 = 0.0, T("Literal")

        def cam(self, lt):
            return 1210, 540, 1.0 + 0.05 * lt

        def jager(self, lt):
            return pose("miedo", J, expr="gritando", look_x=0.3, look_y=-0.6).copy(hip_lift=hop(lt, 0.0, 30)), ()

        def bg(self, ctx, lt):
            F.islandia(ctx, 1.0 + lt, cat_rise=1.0, cat_eyes=1.0, cat_scale=1.15, cat_look=-0.3)

        def fg(self, ctx, lt):
            F.islandia_fg(ctx, lt)

        def sfx(self):
            return [(0.55, S.cat_growl(1.0), 0.9)]

    class Literal(VScene):
        t0, t1 = T("Literal"), T("En Islandia")

        def cam(self, lt):
            return 960, 470, 1.9

        def jager(self, lt):
            return pose("jarras", Pose(x=960, ground=900, scale=2.0), expr="aburrido"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.2)

    class Islandia(VScene):
        t0, t1 = T("En Islandia"), T("un gato negro")

        def cam(self, lt):
            return lerp(500, 760, ease(lt / 2.0)), 540, 1.0

        def jager(self, lt):
            return pose("presentar", Pose(x=760, ground=900, scale=1.6), expr="feliz", look_x=-0.5), ()

        def bg(self, ctx, lt):
            F.islandia(ctx, lt, cat_rise=0.0)

        def mid(self, ctx, lt, jp):
            turf_house(ctx, 560, 880, 1.6)

        def fg(self, ctx, lt):
            F.islandia_fg(ctx, lt)

    class Gigante(VScene):                   # «un gato negro más alto que las casas»
        t0, t1 = T("un gato negro"), T("se asoma")
        show_jager = False

        def cam(self, lt):
            return 1280, lerp(620, 500, ease(lt / 2.0)), 1.0

        def bg(self, ctx, lt):
            r = ease_out(win(lt, 0.0, 1.2))
            F.islandia(ctx, 5 + lt, cat_rise=r, cat_eyes=win(lt, 1.0, 1.4), cat_scale=1.1)

        def mid(self, ctx, lt, jp):
            turf_house(ctx, 1150, 880, 1.0)
            turf_house(ctx, 1420, 890, 0.8)

        def fg(self, ctx, lt):
            F.islandia_fg(ctx, lt)

    class Ventana(VScene):                   # «se asoma a tu ventana… y mira qué llevas puesto»
        t0, t1 = T("se asoma"), T("¿Calcetines nuevos?")

        def cam(self, lt):
            return 960, 500, 1.0 + 0.04 * lt

        def jager(self, lt):
            look = win(lt, 1.6, 1.9)
            p = pose("reposo", Pose(x=960, ground=900, scale=1.7), expr="neutral", look_y=-0.2)
            if lt > 1.7:
                p = pose("miedo", Pose(x=960, ground=900, scale=1.7), expr="asustado", look_y=-1.0, look_x=0.2)
            return p.copy(hip_lift=hop(lt, 1.7, 35)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, dark=0.55)
            cat_eye_window(ctx, 960, 300, ease_out(win(lt, 0.3, 0.8)), lt)

        def sfx(self):
            return [(1.7, S.stamp_hit(), 0.6)]

    class Calcetines(VScene):
        t0, t1 = T("¿Calcetines nuevos?"), T("¿El jersey")

        def cam(self, lt):
            return 960, 560, 1.15

        def jager(self, lt):
            if lt < 1.3:
                return pose("senalar_abajo", Pose(x=960, ground=900, scale=1.9), expr="sorprendido"), ()
            return pose("celebrar", Pose(x=960, ground=900, scale=1.9), expr="riendo").copy(hip_lift=hop(lt, 1.3, 70, 0.45)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, dark=0.2)

        def sfx(self):
            return [(1.35, S.pop(), 0.8)]

    class Cena(VScene):                      # «¿El jersey de siempre? Primero se come tu cena.»
        t0, t1 = T("¿El jersey"), T("Y después")

        def cam(self, lt):
            return 960, 560, 1.05

        def jager(self, lt):
            e = "triste" if lt < 1.3 else "gritando"
            n = "encogerse" if lt < 1.3 else "sorpresa"
            return pose(n, Pose(x=830, ground=900, scale=1.8), expr=e, look_x=0.8), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, dark=0.45)

        def front(self, ctx, lt, jp):
            grab = ease(win(lt, 1.45, 1.9))
            gone = lt > 1.9
            table(ctx, 1080, 900, 0 if gone else 1)
            px = lerp(1400, 1090, grab) if lt < 1.9 else lerp(1090, 1500, ease(win(lt, 1.9, 2.3)))
            py = lerp(380, 690, grab) if lt < 1.9 else lerp(690, 420, ease(win(lt, 1.9, 2.3)))
            if lt > 1.3:
                P.paw(ctx, px, py, 1.6)

        def sfx(self):
            return [(1.85, S.cat_growl(0.7), 0.8)]

    class ATi(VScene):                       # «Y después, a ti.»
        t0, t1 = T("Y después"), T("Se llama")

        def cam(self, lt):
            return 1200, 520, 1.1 + 0.1 * lt

        def jager(self, lt):
            return pose("miedo", J, expr="gritando", look_y=-0.8), ()

        def bg(self, ctx, lt):
            F.islandia(ctx, 8 + lt, cat_rise=1.0, cat_eyes=1.0, cat_scale=1.25, cat_look=-0.2)

        def ui(self, ctx, lt, jp):
            P.cat_jaws(ctx, win(lt, 0.75, 1.35), 1080, 1920)

        def sfx(self):
            return [(1.2, S.boom(0.8), 0.8)]

    class Nombre(VScene):                    # «Se llama Jólakötturinn.»
        t0, t1 = T("Se llama"), T("Y el origen")

        def cam(self, lt):
            return 960, 560, 1.0

        def jager(self, lt):
            return pose("rascarse", Pose(x=960, ground=900, scale=1.6), expr="mareado"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.0)
            F.yule_cat(ctx, 960, 420, 0.75, 1.0, lt)

    class Origen(VScene):
        t0, t1 = T("Y el origen"), T("los granjeros")

        def cam(self, lt):
            return 960, 520, 1.5 - 0.1 * lt

        def jager(self, lt):
            return pose("flipando", Pose(x=960, ground=900, scale=2.0), expr="flipando"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 1.0)

    class Lana(VScene):                      # granjeros, ropa nueva, lana
        t0, t1 = T("los granjeros"), T("El que no")

        def cam(self, lt):
            return lerp(860, 1060, ease(lt / 4.5)), 540, 1.0

        def jager(self, lt):
            ph = math.sin(lt * 9)
            return pose("explicar", Pose(x=900, ground=900, scale=1.6), expr="hablando",
                        arm_l_lo=-62 + 30 * ph, arm_r_lo=62 - 30 * ph), ()

        def bg(self, ctx, lt):
            F.aldea_nevada(ctx, lt)

        def mid(self, ctx, lt, jp):
            wool(ctx, 1080, 820, 1.0)
            u = win(lt, 2.0, 2.4)
            if u > 0:
                k = back(u)
                ctx.save(); ctx.translate(740, 900); ctx.scale(k, k)
                F._gift(ctx, -70, 0, 140, 120, (0.85, 0.15, 0.2)); ctx.restore()

    class SinRopa(VScene):
        t0, t1 = T("El que no"), T("O sea")

        def cam(self, lt):
            return 960, 600, 1.3

        def jager(self, lt):
            return pose("triste", Pose(x=960, ground=900, scale=1.9), expr="llorando"), ()

        def bg(self, ctx, lt):
            F.aldea_nevada(ctx, lt)

    class Jefe(VScene):                      # «un gato gigante para que curraras más»
        t0, t1 = T("O sea"), T("¿Tú qué")

        def cam(self, lt):
            return 1210, 540, 1.0

        def jager(self, lt):
            ph = math.sin(lt * 18)
            return pose("explicar", J.copy(scale=1.5), expr="asustado", arm_l_lo=-40 + 45 * ph,
                        arm_r_lo=40 - 45 * ph, look_y=0.6), ()

        def bg(self, ctx, lt):
            F.islandia(ctx, 12 + lt, cat_rise=0.85, cat_eyes=1.0, cat_scale=1.1, cat_look=-0.4)

        def mid(self, ctx, lt, jp):
            wool(ctx, 1060, 790 + 6 * math.sin(lt * 18), 0.9)

    class Pregunta(VScene):
        t0, t1 = T("¿Tú qué"), T("Así que")

        def cam(self, lt):
            return 960, 540, 1.0

        def jager(self, lt):
            return pose("senalar", Pose(x=900, ground=900, scale=1.5, facing=0), expr="picaro", look_x=0.0,
                        arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, dark=0.1)

    class Final(VScene):                     # «Así que ya sabes: en Islandia, si en Navidad no estrenas ropa,»
        t0, t1 = T("Así que"), tm.end + 1

        def cam(self, lt):
            return 1210, 540, 1.0 + 0.012 * lt

        def jager(self, lt):
            if lt < 1.4:
                return pose("shh", J.copy(scale=1.7), expr="picaro"), ()
            return pose("contar", J.copy(scale=1.7), expr="hablando"), ()

        def bg(self, ctx, lt):
            r = ease(win(lt, 1.4, 4.0))
            F.islandia(ctx, 14 + lt, cat_rise=r, cat_eyes=win(lt, 3.4, 4.1), cat_scale=1.15, cat_look=-0.3)

        def fg(self, ctx, lt):
            F.islandia_fg(ctx, lt)

    return [Hook(), Literal(), Islandia(), Gigante(), Ventana(), Calcetines(), Cena(), ATi(), Nombre(), Origen(),
            Lana(), SinRopa(), Jefe(), Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("Literal"), st("TE COME", 540, 300, 150, (1, 1, 1), -3)),
        (0.0, T("Literal"), st("UN GATO", 540, 470, 170, YEL, 3)),
        (T("Literal"), T("En Islandia"), st("LITERAL", 540, 1000, 170, RED, -5)),
        (T("En Islandia"), T("un gato negro"), st("ISLANDIA", 540, 330, 120, (1, 1, 1), -3, (0.15, 0.35, 0.75))),
        (T("más alto"), T("se asoma"), st("+ ALTO QUE TU CASA", 540, 330, 84, YEL, 3)),
        (T("¿Calcetines"), T("Te salvas"), st("¿CALCETINES NUEVOS?", 540, 330, 80, (1, 1, 1), -3)),
        (T("Te salvas"), T("¿El jersey"), st("TE SALVAS", 540, 330, 130, GREEN, 4)),
        (T("¿El jersey"), T("Primero"), st("¿EL JERSEY DE SIEMPRE?", 540, 330, 74, (1, 1, 1), -3)),
        (T("Primero"), T("Y después"), st("ADIÓS CENA", 540, 330, 120, RED, 3)),
        (T("Se llama"), T("Y el origen"), st("JÓLAKÖTTURINN", 540, 1000, 104, YEL, -3, (0.08, 0.08, 0.12))),
        (T("Y el origen"), T("los granjeros"), st("EL ORIGEN ES PEOR", 540, 330, 88, (1, 1, 1), -3)),
        (T("ropa nueva"), T("El que no"), st("ROPA NUEVA = PREMIO", 540, 330, 82, YEL, 3)),
        (T("se quedaba"), T("O sea"), st("SIN ROPA", 540, 330, 140, RED, -4)),
        (T("un gato gigante"), T("¿Tú qué"), st("EL GATO ERA TU JEFE", 540, 330, 80, YEL, -3)),
        (T("¿Tú qué"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿QUÉ LLEVAS PUESTO", "AHORA MISMO?"], u)),
        (T("¿Tú qué") + 0.4, T("Así que") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("si en Navidad", 0), end, st("SI NO ESTRENAS ROPA…", 540, 330, 80, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Literal"), S.stamp_hit(), 0.6), (T("Te salvas"), S.pop(), 0.6), (T("Se llama"), S.riser(1.0), 0.4),
            (T("se quedaba"), S.stamp_hit(), 0.6), (T("¿Tú qué"), S.pop(), 0.7)]
