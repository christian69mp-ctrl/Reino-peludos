"""Short nativo 8 · Los piratas tenían seguro médico. Enlaza con el vídeo 7 (piratas)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v7 as V
from jager.fx import back, coin, ease, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "jiga_pirata"
GREEN = (0.35, 0.85, 0.35)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def hat(ctx, jp):
    hx, hy = world_joints(jp)["head"]
    r = 46 * jp.scale / 1.9 * 1.25
    V.tricorn(ctx, hx, hy - r * 0.8, r / 50)


def coin_rain(ctx, lt, x0, x1, t0=0.0, n=14, top=150, bottom=900):
    for k in range(n):
        t = lt - t0 - k * 0.08
        if t <= 0:
            continue
        x = x0 + (x1 - x0) * ((k * 37) % n) / n
        y = min(bottom, top + 900 * t * t)
        coin(ctx, x, y, 24, lt * 8 + k)


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «Los piratas tenían seguro médico.»
        t0, t1 = 0.0, T("Si perdías")

        def cam(self, lt):
            return 990, 540, 1.05 + 0.04 * lt

        def jager(self, lt):
            return pose("presentar", Pose(x=850, ground=900, scale=1.5), expr="estrella").copy(hip_lift=hop(lt, 1.1, 30)), ()

        def bg(self, ctx, lt):
            V.cubierta(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.pirate(ctx, 1130, 900, lt, 1.5, -1, "riendo", "pulgar_arriba", patch=True, peg=True)
            u = back(win(lt, 1.1, 1.5))
            if u > 0:
                ctx.save(); ctx.translate(1000, 430); ctx.scale(u, u)
                ctx.rectangle(-70, -70, 140, 140); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(6); ctx.stroke()
                ctx.rectangle(-18, -50, 36, 100); ctx.rectangle(-50, -18, 100, 36); ctx.set_source_rgb(*RED); ctx.fill()
                ctx.restore()

        def sfx(self):
            return [(1.1, S.pop(), 0.7)]

    class Brazo(VScene):                     # «Si perdías un brazo en combate, te pagaban.»
        t0, t1 = T("Si perdías"), T("Y había")

        def cam(self, lt):
            return 1000, 560, 1.0

        def jager(self, lt):
            if lt < 1.8:
                return pose("miedo", Pose(x=860, ground=900, scale=1.45), expr="asustado"), ()
            return pose("celebrar", Pose(x=860, ground=900, scale=1.45), expr="estrella").copy(hip_lift=hop(lt, 1.85, 40)), ()

        def bg(self, ctx, lt):
            V.cubierta(ctx, lt, smoke_u=0.5 * win(lt, 0.3, 1.0))

        def mid(self, ctx, lt, jp):
            V.cannon(ctx, 1170, 900, 1.0, -1, win(lt, 0.3, 0.8), lt)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)
            coin_rain(ctx, lt, 760, 1060, 1.85)

        def sfx(self):
            return [(0.3, S.boom(1.0), 0.7), (1.85, S.coins(10), 0.7)]

    class Tabla(VScene):                     # «Y había tabla de precios: 600… 500… y solo cien por un ojo o un dedo.»
        t0, t1 = T("Y había"), T("Todo firmado")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.25

        def bg(self, ctx, lt):
            V.bodega(ctx, lt)

        def mid(self, ctx, lt, jp):
            k = 0 if lt < 1.7 else 1 if lt < 4.3 else 2 if lt < 6.5 else 4
            V.compensation_table(ctx, 960, 420, 0.72, k / 4 + 0.01)

    class Contrato(VScene):                  # «Todo firmado en un contrato antes de zarpar.»
        t0, t1 = T("Todo firmado"), T("Y no solo")

        def cam(self, lt):
            return 990, 560, 1.05

        def jager(self, lt):
            return pose("explicar_uno", Pose(x=850, ground=900, scale=1.45), expr="hablando"), ()

        def bg(self, ctx, lt):
            V.puerto(ctx, lt)

        def mid(self, ctx, lt, jp):
            F.scroll(ctx, 1120, 470, ease_out(win(lt, 0.1, 0.8)), lt,
                     [("NADA DE PELEAS", 30, (0.1, 0.1, 0.1)), ("LUCES FUERA A LAS 8", 30, (0.1, 0.1, 0.1)),
                      ("SEGURO INCLUIDO", 32, (0.7, 0.1, 0.1))], "ARTÍCULOS", w=330, hmax=300)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)

    class Votar(VScene):                     # «Y no solo eso: al capitán se le elegía votando.»
        t0, t1 = T("Y no solo"), T("Si lo hacía")
        show_jager = False

        def cam(self, lt):
            return 960, 560, 1.0

        def bg(self, ctx, lt):
            V.cubierta(ctx, lt)

        def mid(self, ctx, lt, jp):
            for k, x in enumerate((780, 960, 1140)):
                up = lt > 1.4 + 0.2 * k
                V.pirate(ctx, x, 900 - (k == 1) * 20, lt, 1.25, 1 if k == 0 else -1, "feliz",
                         "senalar_arriba" if up else "reposo", hat=k != 1, patch=k == 2)
            V.ballot(ctx, 960, 960, 0.9, int(min(3, max(0, (lt - 1.2) / 0.2))))

        def sfx(self):
            return [(1.4 + 0.2 * k, S.pop(500 + 100 * k, 1300, 0.08), 0.6) for k in range(3)]

    class Fuera(VScene):                     # «Si lo hacía mal, otra votación y fuera.»
        t0, t1 = T("Si lo hacía"), T("El botín")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            return pose("stop" if lt < 1.8 else "pulgar_arriba", Pose(x=850, ground=900, scale=1.45),
                        expr="enfadado" if lt < 1.8 else "riendo"), ()

        def bg(self, ctx, lt):
            V.cubierta(ctx, lt)

        def mid(self, ctx, lt, jp):
            u = ease(win(lt, 2.0, 2.5))
            x = lerp(1130, 1600, u)
            V.pirate(ctx, x, 900 - 300 * math.sin(math.pi * min(u, 1)) * 0.5, lt, 1.5, -1,
                     "gritando" if u > 0 else "enfadado", "sorpresa" if u > 0 else "jarras", kind="dickens", hat=True)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)

        def sfx(self):
            return [(2.0, S.whoosh(0.5), 0.8)]

    class Botin(VScene):                     # «El botín se repartía: el capitán, dos partes; tú, una.»
        t0, t1 = T("El botín"), T("Más derechos")
        show_jager = False

        def cam(self, lt):
            return 960, 560, 1.0

        def bg(self, ctx, lt):
            V.bodega(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            V.treasure_chest(ctx, 960, 920, 1.2, 1.0, lt)
            glow(ctx, 960, 760, 160, (1, 0.85, 0.3), 0.4)
            for k in range(2):
                u = back(win(lt, 1.4 + 0.2 * k, 1.7 + 0.2 * k))
                if u > 0:
                    coin(ctx, 830, 470 - 70 * k, 46 * u, 0.3)
            u = back(win(lt, 3.3, 3.6))
            if u > 0:
                coin(ctx, 1090, 470, 46 * u, 0.3)
            if lt > 1.4:
                text_center(ctx, "CAPITÁN", 830, 580, 40, (1, 1, 1), outline=6)
            if lt > 3.3:
                text_center(ctx, "TÚ", 1090, 580, 44, (1, 1, 1), outline=6)

        def sfx(self):
            return [(1.4, S.coins(2), 0.6), (3.3, S.coins(1), 0.6)]

    class Derechos(VScene):                  # «Más derechos que un marinero de la armada.»
        t0, t1 = T("Más derechos"), T("¿Y la pata")

        def cam(self, lt):
            return 960, 480, 1.7

        def jager(self, lt):
            return pose("biceps", Pose(x=960, ground=900, scale=2.0), expr="chulo"), ()

        def bg(self, ctx, lt):
            V.caribe(ctx, lt)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)

    class Carpintero(VScene):                # «¿Y la pata de palo? Te la ponía el carpintero del barco.»
        t0, t1 = T("¿Y la pata"), T("Con la misma")

        def cam(self, lt):
            return 1000, 560, 1.0

        def jager(self, lt):
            return pose("pensando" if lt < 1.2 else "sorpresa", Pose(x=850, ground=900, scale=1.45),
                        expr="pensativo" if lt < 1.2 else "sorprendido"), ()

        def bg(self, ctx, lt):
            V.bodega(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            p = V.pirate(ctx, 1140, 900, lt, 1.5, -1, "picaro", "jarras", kind="carnicero", hat=False,
                         bandana=(0.8, 0.1, 0.1))
            u = back(win(lt, 0.2, 0.6))
            if u > 0:
                V.peg_leg(ctx, 1000, 760, 1.2 * u)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)

    class Sierra(VScene):                    # «Con la misma sierra.»
        t0, t1 = T("Con la misma"), T("¿Qué venderías")

        def cam(self, lt):
            return 990, 470, 1.6

        def jager(self, lt):
            return pose("miedo", Pose(x=900, ground=900, scale=1.8), expr="gritando").copy(
                hip_lift=abs(math.sin(lt * 10)) * 15), ()

        def bg(self, ctx, lt):
            V.bodega(ctx, lt, 0.4)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)
            V.saw(ctx, 1060 + 25 * math.sin(lt * 14), 560, 1.2, -0.4)

        def sfx(self):
            return [(0.1 + 0.18 * k, S.whoosh(0.15, k % 2 == 0), 0.5) for k in range(8)]

    class Pregunta(VScene):                  # «¿Qué venderías tú más caro, un brazo o un ojo? Comenta.»
        t0, t1 = T("¿Qué venderías"), T("Porque sí")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            if lt < 1.8:
                return pose("pensando", Pose(x=860, ground=900, scale=1.5), expr="pensativo"), ()
            return pose("senalar", Pose(x=860, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            V.cubierta(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.parrot(ctx, 1130, 700, 1.0, lt, 0.5 + 0.5 * math.sin(lt * 9))
            V.barrel(ctx, 1130, 900, 0.9)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)

    class Final(VScene):                     # «Porque sí, aunque parezca broma,»
        t0, t1 = T("Porque sí"), tm.end + 1

        def cam(self, lt):
            return 990, 540, 1.0 + 0.03 * lt

        def jager(self, lt):
            return pose("contar", Pose(x=850, ground=900, scale=1.5), expr="hablando", look_x=0.6), ()

        def bg(self, ctx, lt):
            V.cubierta(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.pirate(ctx, 1130, 900, lt, 1.5, -1, "riendo", "jarras", patch=True, peg=True)

        def front(self, ctx, lt, jp):
            hat(ctx, jp)

    return [Hook(), Brazo(), Tabla(), Contrato(), Votar(), Fuera(), Botin(), Derechos(), Carpintero(), Sierra(),
            Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("Si perdías"), st("PIRATAS", 540, 260, 130, (1, 1, 1), -3)),
        (T("seguro médico"), T("Si perdías"), st("CON SEGURO MÉDICO", 540, 400, 92, YEL, 3, RED)),
        (T("te pagaban"), T("Y había"), st("TE PAGABAN", 540, 300, 130, YEL, -4)),
        (T("seiscientas"), T("quinientas"), st("BRAZO DCHO: 600", 540, 280, 100, YEL, -3, (0.08, 0.08, 0.1))),
        (T("quinientas"), T("y solo cien"), st("BRAZO IZQ: 500", 540, 280, 100, YEL, 3, (0.08, 0.08, 0.1))),
        (T("y solo cien"), T("Todo firmado"), st("OJO: 100", 540, 280, 130, RED, -4, (0.08, 0.08, 0.1))),
        (T("contrato"), T("Y no solo"), st("CONTRATO", 540, 300, 140, YEL, -4)),
        (T("votando"), T("Si lo hacía"), st("DEMOCRACIA PIRATA", 540, 300, 90, (1, 1, 1), -3, RED)),
        (T("y fuera"), T("El botín"), st("¡FUERA!", 540, 300, 160, RED, -6)),
        (T("dos partes"), T("Más derechos"), st("CAPITÁN 2 · TÚ 1", 540, 300, 96, YEL, -3)),
        (T("Más derechos"), T("¿Y la pata"), st("MÁS DERECHOS", 540, 300, 120, YEL, -4)),
        (T("carpintero"), T("Con la misma"), st("EL CARPINTERO", 540, 300, 110, (1, 1, 1), 3)),
        (T("sierra"), T("¿Qué venderías"), st("¡¡LA SIERRA!!", 540, 300, 140, RED, -5)),
        (T("¿Qué venderías"), T("Porque sí"), lambda ctx, u: comment_card(ctx, ["¿QUÉ VALE MÁS:", "UN BRAZO O UN OJO?"], u)),
        (T("¿Qué venderías") + 0.4, T("Porque sí") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Porque sí"), end, st("NO ES BROMA", 540, 300, 130, YEL, -4)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("seiscientas"), S.stamp_hit(), 0.5), (T("quinientas"), S.stamp_hit(), 0.5),
            (T("y solo cien"), S.stamp_hit(), 0.5), (T("contrato"), S.pop(), 0.6), (T("¿Qué venderías"), S.pop(), 0.7)]
