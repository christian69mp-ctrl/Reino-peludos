"""Short nativo 2 · Krampus. Enlaza con el vídeo 1 (Navidad)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager.extras import draw_extra
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "vals_oscuro"
GREEN = (0.35, 0.85, 0.35)


def krampus(ctx, p, lt, tongue=0.3, birch_ang=None, sack=0):
    draw_extra(ctx, p, "krampus", tongue=tongue)
    j = world_joints(p)
    P.chains(ctx, j["hip"][0] - 60 * p.scale, j["hip"][1] - 40 * p.scale,
             j["hip"][0] + 60 * p.scale, j["hip"][1] - 10 * p.scale, lt, 8)
    x, y, a = P.hand_frame(j, "r")
    P.birch(ctx, x, y, a if birch_ang is None else birch_ang, p.scale / 1.6)
    if sack:
        n = j["neck"]
        P.back_sack(ctx, n[0] - 70 * p.scale * (p.facing or 1), n[1] + 40 * p.scale, p.scale / 1.8, sack, lt)


def nicolas(ctx, p):
    draw_extra(ctx, p, "nicolas")
    x, y, _ = P.hand_frame(world_joints(p), "l")
    P.crozier(ctx, x, y, p.scale / 1.6)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def whip(lt, rate=6.0):
    return -60 + 70 * (0.5 + 0.5 * math.sin(lt * rate))


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «Papá Noel tiene un compañero que se lleva a los niños en un saco.»
        t0, t1 = 0.0, T("Se llama")

        def cam(self, lt):
            return 1000, 560, 1.0 + 0.04 * lt

        def jager(self, lt):
            return pose("miedo", Pose(x=830, ground=900, scale=1.45), expr="gritando", look_x=1.0).copy(
                hip_lift=hop(lt, 0.0, 30)), ()

        def bg(self, ctx, lt):
            F.alpes(ctx, lt, 0.6)

        def mid(self, ctx, lt, jp):
            k = Pose(x=lerp(1250, 1110, ease_out(win(lt, 0, 0.5))), ground=900, scale=1.75, facing=-1, expr="enfadado")
            krampus(ctx, pose("jarras", k), lt, 0.6 + 0.4 * math.sin(lt * 5), sack=3)

        def sfx(self):
            return [(0.1, S.cat_growl(0.9), 0.6)]

    class Nombre(VScene):                    # «Se llama Krampus:»
        t0, t1 = T("Se llama"), T("mitad cabra")
        show_jager = False

        def cam(self, lt):
            return 960, 520, 1.15 + 0.08 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            krampus(ctx, pose("jarras", Pose(x=960, ground=900, scale=1.8, expr="enfadado")), lt, 0.3)

    class Mitad(VScene):                     # «mitad cabra, mitad demonio,»
        t0, t1 = T("mitad cabra"), T("con cuernos")
        show_jager = False

        def cam(self, lt):
            return 960, 430, 1.9

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.8)

        def mid(self, ctx, lt, jp):
            krampus(ctx, pose("reposo", Pose(x=960, ground=900, scale=1.8, expr="enfadado")), lt, 0.2)

    class Lengua(VScene):                    # «con cuernos, cadenas y una lengua larguísima.»
        t0, t1 = T("con cuernos"), T("Cada cinco")
        show_jager = False

        def cam(self, lt):
            return 960, lerp(420, 560, ease(win(lt, 0.6, 1.4))), lerp(1.8, 1.25, ease(win(lt, 0.6, 1.4)))

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.8)

        def mid(self, ctx, lt, jp):
            tg = 0.2 + 0.8 * ease_out(win(lt, 1.8, 2.3))
            krampus(ctx, pose("jarras", Pose(x=960, ground=900, scale=1.8, expr="gritando")), lt, tg + 0.1 * math.sin(lt * 8))

        def sfx(self):
            return [(0.8, S.clink(1800, 0.4), 0.6), (2.0, S.pop(300, 900, 0.2), 0.7)]

    class Desfile(VScene):                   # «Cada cinco de diciembre… acompaña a San Nicolás.»
        t0, t1 = T("Cada cinco"), T("Los niños buenos")
        show_jager = False

        def cam(self, lt):
            return lerp(880, 1060, ease(lt / 4.8)), 540, 1.0

        def bg(self, ctx, lt):
            F.pueblo_alpino(ctx, lt)

        def mid(self, ctx, lt, jp):
            from jager import walk
            x0 = lerp(700, 940, lt / 4.8)
            nicolas(ctx, walk(Pose(x=x0 + 220, ground=900, scale=1.5, facing=1, expr="feliz"), lt * 2.2, 1))
            krampus(ctx, walk(Pose(x=x0, ground=900, scale=1.5, facing=1, expr="enfadado"), lt * 2.2 + 1, 1), lt, 0.4)

    class Buenos(VScene):                    # «Los niños buenos reciben regalos.»
        t0, t1 = T("Los niños buenos"), T("Los malos")

        def cam(self, lt):
            return 960, 560, 1.15

        def jager(self, lt):
            return pose("celebrar", Pose(x=900, ground=900, scale=1.7), expr="estrella").copy(hip_lift=hop(lt, 0.8, 60, 0.4)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def front(self, ctx, lt, jp):
            for k, (x, col) in enumerate(((1080, (0.85, 0.15, 0.2)), (1150, (0.2, 0.5, 0.85)), (1110, (0.2, 0.65, 0.3)))):
                u = back(win(lt, 0.2 + 0.15 * k, 0.45 + 0.15 * k))
                if u > 0:
                    F._gift(ctx, x - 40 * u, 900 - (k == 2) * 80, 80 * u, 80 * u, col)

    class Malos(VScene):                     # «Los malos, palos con ramas de abedul.»
        t0, t1 = T("Los malos"), T("Y los peores")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            return pose("miedo", Pose(x=850, ground=900, scale=1.45), expr="gritando", look_x=1.0).copy(
                hip_lift=abs(math.sin(lt * 6)) * 40 if lt > 0.8 else 0), ()

        def bg(self, ctx, lt):
            F.alpes(ctx, lt, 0.3)

        def mid(self, ctx, lt, jp):
            k = Pose(x=1120, ground=900, scale=1.7, facing=-1, expr="enfadado")
            krampus(ctx, pose("reposo", k, arm_r_up=90 + 50 * math.sin(lt * 6), arm_r_lo=20), lt, 0.6)

        def sfx(self):
            return [(1.0, S.stamp_hit(), 0.5), (1.5, S.stamp_hit(), 0.5), (2.0, S.stamp_hit(), 0.5)]

    class Saco(VScene):                      # «Y los peores, al saco.»
        t0, t1 = T("Y los peores"), T("Y lo más")
        show_jager = False

        def cam(self, lt):
            return 960, 520, 1.35 + 0.1 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            krampus(ctx, pose("jarras", Pose(x=1010, ground=900, scale=1.8, facing=1, expr="picaro")), lt, 0.7,
                    sack=4 if lt > 1.0 else 2)

        def sfx(self):
            return [(1.0, S.boom(0.6), 0.6)]

    class Sigue(VScene):                     # «Y lo más fuerte es que sigue pasando:»
        t0, t1 = T("Y lo más"), T("cada año")

        def cam(self, lt):
            return 960, 470, 1.7

        def jager(self, lt):
            return pose("flipando", Pose(x=960, ground=900, scale=2.0), expr="flipando"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.4)

    class Calle(VScene):                     # «cada año, miles de personas disfrazadas… desfilan por la calle…»
        t0, t1 = T("cada año"), T("y te dan")
        show_jager = False

        def cam(self, lt):
            return lerp(800, 1120, ease(lt / 4.4)), 560, 1.0

        def bg(self, ctx, lt):
            F.calle_fiesta(ctx, lt, 0.5)

        def mid(self, ctx, lt, jp):
            from jager import walk
            for k in range(5):
                x = 520 + k * 230 + lt * 40
                g = 900 - (k % 2) * 30
                krampus(ctx, walk(Pose(x=x, ground=g, scale=1.15 + 0.1 * (k % 2), facing=1, expr="enfadado"),
                                  lt * 2 + k, 1), lt + k, 0.3)

    class Piernas(VScene):                   # «y te dan con las ramas en las piernas.»
        t0, t1 = T("y te dan"), T("De verdad")

        def cam(self, lt):
            return 990, 640, 1.2

        def jager(self, lt):
            return pose("miedo", Pose(x=860, ground=900, scale=1.45), expr="gritando").copy(
                hip_lift=abs(math.sin(lt * 9)) * 50), ()

        def bg(self, ctx, lt):
            F.calle_fiesta(ctx, lt, 0.5)

        def mid(self, ctx, lt, jp):
            k = Pose(x=1110, ground=900, scale=1.6, facing=-1, expr="riendo")
            krampus(ctx, pose("reposo", k, arm_r_up=60 + 45 * math.sin(lt * 9), arm_r_lo=40), lt, 0.8)

        def sfx(self):
            return [(0.2 + 0.35 * i, S.stamp_hit(), 0.45) for i in range(5)]

    class Verdad(VScene):                    # «De verdad.»
        t0, t1 = T("De verdad"), T("¿Tú este")

        def cam(self, lt):
            return 960, 450, 2.0

        def jager(self, lt):
            return pose("brazos_cruzados", Pose(x=960, ground=900, scale=2.0), expr="aburrido"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.0)

    class Pregunta(VScene):
        t0, t1 = T("¿Tú este"), T("Así que")

        def cam(self, lt):
            return 960, 540, 1.0

        def jager(self, lt):
            if lt < 1.6:
                return pose("pensando", Pose(x=880, ground=900, scale=1.5), expr="pensativo"), ()
            return pose("senalar", Pose(x=880, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def front(self, ctx, lt, jp):
            for k, (x, col) in enumerate(((1080, (0.85, 0.15, 0.2)), (1150, (0.2, 0.5, 0.85)), (1110, (0.2, 0.65, 0.3)))):
                u = back(win(lt, 0.2 + 0.15 * k, 0.45 + 0.15 * k))
                if u > 0:
                    F._gift(ctx, x - 40 * u, 900 - (k == 2) * 80, 80 * u, 80 * u, col)

    class Malos(VScene):                     # «Los malos, palos con ramas de abedul.»
        t0, t1 = T("Los malos"), T("Y los peores")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            return pose("miedo", Pose(x=850, ground=900, scale=1.45), expr="gritando", look_x=1.0).copy(
                hip_lift=abs(math.sin(lt * 6)) * 40 if lt > 0.8 else 0), ()

        def bg(self, ctx, lt):
            F.alpes(ctx, lt, 0.3)

        def mid(self, ctx, lt, jp):
            k = Pose(x=1120, ground=900, scale=1.7, facing=-1, expr="enfadado")
            krampus(ctx, pose("reposo", k, arm_r_up=90 + 50 * math.sin(lt * 6), arm_r_lo=20), lt, 0.6)

        def sfx(self):
            return [(1.0, S.stamp_hit(), 0.5), (1.5, S.stamp_hit(), 0.5), (2.0, S.stamp_hit(), 0.5)]

    class Saco(VScene):                      # «Y los peores, al saco.»
        t0, t1 = T("Y los peores"), T("Y lo más")
        show_jager = False

        def cam(self, lt):
            return 960, 520, 1.35 + 0.1 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            krampus(ctx, pose("jarras", Pose(x=1010, ground=900, scale=1.8, facing=1, expr="picaro")), lt, 0.7,
                    sack=4 if lt > 1.0 else 2)

        def sfx(self):
            return [(1.0, S.boom(0.6), 0.6)]

    class Sigue(VScene):                     # «Y lo más fuerte es que sigue pasando:»
        t0, t1 = T("Y lo más"), T("cada año")

        def cam(self, lt):
            return 960, 470, 1.7

        def jager(self, lt):
            return pose("flipando", Pose(x=960, ground=900, scale=2.0), expr="flipando"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.4)

    class Calle(VScene):                     # «cada año, miles de personas disfrazadas… desfilan por la calle…»
        t0, t1 = T("cada año"), T("y te dan")
        show_jager = False

        def cam(self, lt):
            return lerp(800, 1120, ease(lt / 4.4)), 560, 1.0

        def bg(self, ctx, lt):
            F.calle_fiesta(ctx, lt, 0.5)

        def mid(self, ctx, lt, jp):
            from jager import walk
            for k in range(5):
                x = 520 + k * 230 + lt * 40
                g = 900 - (k % 2) * 30
                krampus(ctx, walk(Pose(x=x, ground=g, scale=1.15 + 0.1 * (k % 2), facing=1, expr="enfadado"),
                                  lt * 2 + k, 1), lt + k, 0.3)

    class Piernas(VScene):                   # «y te dan con las ramas en las piernas.»
        t0, t1 = T("y te dan"), T("De verdad")

        def cam(self, lt):
            return 990, 640, 1.2

        def jager(self, lt):
            return pose("miedo", Pose(x=860, ground=900, scale=1.45), expr="gritando").copy(
                hip_lift=abs(math.sin(lt * 9)) * 50), ()

        def bg(self, ctx, lt):
            F.calle_fiesta(ctx, lt, 0.5)

        def mid(self, ctx, lt, jp):
            k = Pose(x=1110, ground=900, scale=1.6, facing=-1, expr="riendo")
            krampus(ctx, pose("reposo", k, arm_r_up=60 + 45 * math.sin(lt * 9), arm_r_lo=40), lt, 0.8)

        def sfx(self):
            return [(0.2 + 0.35 * i, S.stamp_hit(), 0.45) for i in range(5)]

    class Verdad(VScene):                    # «De verdad.»
        t0, t1 = T("De verdad"), T("¿Tú este")

        def cam(self, lt):
            return 960, 450, 2.0

        def jager(self, lt):
            return pose("brazos_cruzados", Pose(x=960, ground=900, scale=2.0), expr="aburrido"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.0)

    class Pregunta(VScene):
        t0, t1 = T("¿Tú este"), T("Así que")

        def cam(self, lt):
            return 960, 540, 1.0

        def jager(self, lt):
            p = "pensando" if lt < 1.6 else "senalar"
            return pose(p, Pose(x=880, ground=900, scale=1.5), expr="picaro" if lt > 1.6 else "pensativo",
                        arm_r_up=70 if lt > 1.6 else None, arm_r_lo=10 if lt > 1.6 else None) if False else (
                pose("pensando", Pose(x=880, ground=900, scale=1.5), expr="pensativo") if lt < 1.6 else
                pose("senalar", Pose(x=880, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def front(self, ctx, lt, jp):
            F._gift(ctx, 1040, 900, 90, 90, (0.85, 0.15, 0.2))
            P.birch(ctx, 1150, 900, -70, 0.9)

    class Final(VScene):                     # «Así que pórtate bien, porque»
        t0, t1 = T("Así que"), tm.end + 1

        def cam(self, lt):
            return 1000, 560, 1.0 + 0.03 * lt

        def jager(self, lt):
            return pose("contar", Pose(x=850, ground=900, scale=1.45), expr="hablando", look_x=-0.3), ()

        def bg(self, ctx, lt):
            F.alpes(ctx, lt, 0.4 + 0.2 * lt / 2)

        def mid(self, ctx, lt, jp):
            x = lerp(1400, 1110, ease_out(win(lt, 0.8, 1.8)))
            krampus(ctx, pose("jarras", Pose(x=x, ground=900, scale=1.75, facing=-1, expr="picaro")), lt, 0.5, sack=3)

    return [Hook(), Nombre(), Mitad(), Lengua(), Desfile(), Buenos(), Malos(), Saco(), Sigue(), Calle(), Piernas(),
            Verdad(), Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("Se llama"), st("SE LLEVA A LOS NIÑOS", 540, 280, 80, (1, 1, 1), -3)),
        (T("en un saco"), T("Se llama"), st("EN UN SACO", 540, 420, 140, YEL, 3)),
        (T("Krampus"), T("mitad cabra"), st("KRAMPUS", 540, 330, 160, RED, -4, (0.08, 0.08, 0.1))),
        (T("mitad cabra"), T("con cuernos"), st("50% CABRA", 540, 300, 110, (1, 1, 1), -4)),
        (T("mitad demonio"), T("con cuernos"), st("50% DEMONIO", 540, 440, 110, RED, 4)),
        (T("cuernos"), T("cadenas"), st("CUERNOS", 540, 330, 120, YEL, -3)),
        (T("cadenas"), T("y una lengua"), st("CADENAS", 540, 330, 120, YEL, 3)),
        (T("y una lengua"), T("Cada cinco"), st("LENGUA XXL", 540, 330, 130, RED, -4)),
        (T("Cada cinco"), T("en Austria"), st("5 DE DICIEMBRE", 540, 330, 100, (1, 1, 1), -3, (0.75, 0.12, 0.15))),
        (T("en Austria"), T("Los niños buenos"), st("AUSTRIA · ALEMANIA", 540, 330, 76, YEL, 3)),
        (T("reciben regalos"), T("Los malos"), st("REGALOS", 540, 330, 130, GREEN, -4)),
        (T("palos"), T("Y los peores"), st("PALOS", 540, 330, 150, RED, 4)),
        (T("al saco"), T("Y lo más"), st("AL SACO", 540, 330, 150, YEL, -5)),
        (T("sigue pasando"), T("cada año"), st("SIGUE PASANDO", 540, 330, 104, (1, 1, 1), -3, RED)),
        (T("miles"), T("y te dan"), st("MILES CADA AÑO", 540, 330, 96, YEL, 3)),
        (T("en las piernas"), T("De verdad"), st("¡ZAS!", 540, 330, 160, RED, -6)),
        (T("De verdad"), T("¿Tú este"), st("DE VERDAD", 540, 1000, 140, YEL, -4)),
        (T("¿Tú este"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿REGALO O PALOS?"], u)),
        (T("¿Tú este") + 0.4, T("Así que") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Así que"), end, st("PÓRTATE BIEN…", 540, 330, 100, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Krampus"), S.boom(0.7), 0.5), (T("reciben regalos"), S.coins(), 0.6), (T("al saco"), S.stamp_hit(), 0.6),
            (T("sigue pasando"), S.stamp_hit(), 0.6), (T("¿Tú este"), S.pop(), 0.7)]
