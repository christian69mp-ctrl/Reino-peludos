"""Short nativo 6 · El juguete con uranio de 1950. Enlaza con el vídeo 3 (regalos peligrosos)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v3 as V
from jager.fx import back, ease, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "swing_jugueteria"
GREEN = (0.45, 1.0, 0.35)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def rock_in_hand(ctx, jp, lt, side="r"):
    x, y, _ = P.hand_frame(world_joints(jp), side)
    glow(ctx, x, y - 10, 90 + 10 * math.sin(lt * 6), GREEN, 0.55)
    V.uranium_rock(ctx, x, y - 10, 0.55, lt, 1)


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «En 1950, a un niño le podían regalar uranio por Navidad.»
        t0, t1 = 0.0, T("Uranio de verdad")

        def cam(self, lt):
            return 990, 560, 1.0 + 0.04 * lt

        def jager(self, lt):
            if lt < 3.3:
                return pose("celebrar", Pose(x=870, ground=900, scale=1.5), expr="estrella").copy(
                    hip_lift=hop(lt, 0.0, 40)), ()
            return pose("sorpresa", Pose(x=870, ground=900, scale=1.5), expr="flipando").copy(
                hip_lift=hop(lt, 3.36, 30)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def mid(self, ctx, lt, jp):
            u = ease_out(win(lt, 3.3, 3.8))
            if u > 0:
                glow(ctx, 1110, 820, 260 * u, GREEN, 0.5 * u)
            V.atomic_kit(ctx, 1110, 900, 0.75, u, lt)

        def sfx(self):
            return [(3.36, S.boom(0.8), 0.55)]

    class Radiactivo(VScene):                # «Uranio de verdad. Radiactivo.»
        t0, t1 = T("Uranio de verdad"), T("Venía")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.5 + 0.12 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            u = win(lt, 1.4, 1.8)
            if u > 0:
                V.rad_symbol(ctx, 960, 540, 230 * back(u), lt * 0.8)
            glow(ctx, 960, 560, 200, GREEN, 0.6)
            V.uranium_rock(ctx, 960, 560, 1.6, lt, 2)

        def sfx(self):
            return [(1.5, S.stamp_hit(), 0.6)]

    class Caja(VScene):                      # «Venía en una caja de juguete: el laboratorio de energía atómica.»
        t0, t1 = T("Venía"), T("Dentro")

        def cam(self, lt):
            return 1000, 600, 1.05

        def jager(self, lt):
            return pose("presentar", Pose(x=850, ground=900, scale=1.4), expr="feliz"), ()

        def bg(self, ctx, lt):
            V.laboratorio_50s(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.atomic_kit(ctx, 1120, 900, 0.62, ease(win(lt, 1.6, 2.6)), lt)

    class Piedras(VScene):                   # «Dentro, cuatro piedras radiactivas,»
        t0, t1 = T("Dentro"), T("un contador")
        show_jager = False

        def cam(self, lt):
            return 960, 560, 1.55

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.8)

        def mid(self, ctx, lt, jp):
            for k in range(4):
                u = back(win(lt, 0.4 + 0.25 * k, 0.7 + 0.25 * k))
                if u <= 0:
                    continue
                x, y = 960 + (k % 2 - 0.5) * 230, 450 + (k // 2) * 220
                glow(ctx, x, y, 140 * u, GREEN, 0.5)
                V.uranium_rock(ctx, x, y, 1.3 * u, lt, k)

        def sfx(self):
            return [(0.4 + 0.25 * k, S.pop(400 + 120 * k, 1200, 0.1), 0.6) for k in range(4)]

    class Geiger(VScene):                    # «un contador Geiger para oír cómo crujían…»
        t0, t1 = T("un contador"), T("y una cámara")

        def cam(self, lt):
            return 1010, 540, 1.3

        def jager(self, lt):
            p = pose("pensando" if lt < 1.2 else "flipando", Pose(x=880, ground=900, scale=1.5),
                     expr="pensativo" if lt < 1.2 else "asustado")
            return p.copy(hip_lift=abs(math.sin(lt * 18)) * 8 if lt > 1.2 else 0), ()

        def bg(self, ctx, lt):
            V.laboratorio_50s(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.geiger(ctx, 1090, 640, 0.9, lt, min(1.0, 0.2 + win(lt, 0.6, 2.2)))
            glow(ctx, 1110, 820, 60, GREEN, 0.5)
            V.uranium_rock(ctx, 1110, 820, 0.5, lt, 3)

        def sfx(self):
            return [(0.6 + 0.09 * i + 0.05 * math.sin(i * 7), S.tick(), 0.5) for i in range(22)]

    class Camara(VScene):                    # «y una cámara para ver las partículas volando.»
        t0, t1 = T("y una cámara"), T("Y de regalo")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.25 + 0.06 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.9)

        def mid(self, ctx, lt, jp):
            V.cloud_chamber(ctx, 960, 540, 200, lt)

    class Comic(VScene):                     # «Y de regalo, un cómic para aprender a partir el átomo.»
        t0, t1 = T("Y de regalo"), T("A los diez")

        def cam(self, lt):
            return 990, 560, 1.15

        def jager(self, lt):
            return pose("pensando", Pose(x=860, ground=900, scale=1.5), expr="pensativo"), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def mid(self, ctx, lt, jp):
            V.comic_page(ctx, 1110, 600, 0.8, ease_out(win(lt, 0.2, 0.8)), lt)

    class Diez(VScene):                      # «A los diez años. Mientras tú pedías una bici.»
        t0, t1 = T("A los diez"), T("Por suerte")

        def cam(self, lt):
            return 960, 470, 1.8

        def jager(self, lt):
            if lt < 1.35:
                return pose("flipando", Pose(x=960, ground=900, scale=2.0), expr="flipando"), ()
            return pose("facepalm", Pose(x=960, ground=900, scale=2.0)), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.4)

    class Fortuna(VScene):                   # «Por suerte costaba una fortuna… y se vendieron muy pocos.»
        t0, t1 = T("Por suerte"), T("Hoy está")

        def cam(self, lt):
            return 990, 580, 1.05

        def jager(self, lt):
            if lt < 3.9:
                return pose("sorpresa", Pose(x=850, ground=900, scale=1.45), expr="sorprendido"), ()
            return pose("pulgar_arriba", Pose(x=850, ground=900, scale=1.45), expr="sonrisa"), ()

        def bg(self, ctx, lt):
            V.calle_tienda(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.atomic_kit(ctx, 1120, 900, 0.55, 0.0, lt)
            u = back(win(lt, 1.2, 1.6))
            if u > 0:
                V.money_stack(ctx, 1120, 690, 1.1 * u, 6)

        def sfx(self):
            return [(1.2, S.coins(), 0.6)]

    class Museo(VScene):                     # «Hoy está en un museo. Detrás de un cristal.»
        t0, t1 = T("Hoy está"), T("¿Tú lo")

        def cam(self, lt):
            return 1010, 600, 1.05 + 0.03 * lt

        def jager(self, lt):
            return pose("mirar_lejos", Pose(x=830, ground=900, scale=1.4), expr="sorprendido", look_x=1.0), ()

        def bg(self, ctx, lt):
            V.museo(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.atomic_kit(ctx, 1120, 860, 0.5, 1.0, lt)
            V.glass_case(ctx, 1120, 900, 300, 330, lt)

        def sfx(self):
            return [(1.6, S.clink(2400, 0.4), 0.6)]

    class Pregunta(VScene):                  # «¿Tú lo habrías abierto o lo habrías devuelto? Comenta.»
        t0, t1 = T("¿Tú lo"), T("Porque sí")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            if lt < 1.6:
                return pose("pensando", Pose(x=860, ground=900, scale=1.5), expr="pensativo"), ()
            return pose("senalar", Pose(x=860, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def mid(self, ctx, lt, jp):
            F._gift(ctx, 1080, 900, 110, 110, (0.85, 0.15, 0.2))

    class Final(VScene):                     # «Porque sí, es real:»
        t0, t1 = T("Porque sí"), tm.end + 1

        def cam(self, lt):
            return 990, 560, 1.0 + 0.03 * lt

        def jager(self, lt):
            return pose("contar", Pose(x=870, ground=900, scale=1.5), expr="hablando", look_x=0.6), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.1)

        def mid(self, ctx, lt, jp):
            F._gift(ctx, 1110, 900, 130, 130, (0.85, 0.15, 0.2))
            glow(ctx, 1110, 820, 120 + 30 * math.sin(lt * 5), GREEN, 0.35)

    return [Hook(), Radiactivo(), Caja(), Piedras(), Geiger(), Camara(), Comic(), Diez(), Fortuna(), Museo(),
            Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("uranio por"), st("REGALO DE NAVIDAD", 540, 280, 84, (1, 1, 1), -3)),
        (0.0, T("uranio por"), st("1950", 540, 420, 150, YEL, 3)),
        (T("uranio por"), T("Uranio de verdad"), st("URANIO", 540, 400, 170, GREEN, -4, (0.08, 0.08, 0.1))),
        (T("Radiactivo"), T("Venía"), st("RADIACTIVO", 540, 300, 130, YEL, -4, (0.08, 0.08, 0.1))),
        (T("el laboratorio"), T("Dentro"), st("LABORATORIO ATÓMICO", 540, 300, 78, YEL, -3)),
        (T("cuatro piedras"), T("un contador"), st("4 PIEDRAS RADIACTIVAS", 540, 300, 76, GREEN, 3, (0.08, 0.08, 0.1))),
        (T("Geiger"), T("y una cámara"), st("CONTADOR GEIGER", 540, 300, 96, YEL, -3)),
        (T("crujían"), T("y una cámara"), st("CRIC CRIC CRIC", 540, 440, 90, GREEN, 4)),
        (T("partículas"), T("Y de regalo"), st("PARTÍCULAS EN DIRECTO", 540, 300, 76, (1, 1, 1), -3)),
        (T("cómic"), T("A los diez"), st("CÓMO PARTIR EL ÁTOMO", 540, 300, 80, YEL, -3)),
        (T("A los diez"), T("Por suerte"), st("10 AÑOS", 540, 330, 150, RED, -5)),
        (T("bici"), T("Por suerte"), st("YO PEDÍA UNA BICI", 540, 480, 80, (1, 1, 1), 3)),
        (T("cincuenta dólares"), T("Hoy está"), st("50 $ DE 1950", 540, 300, 110, YEL, -4)),
        (T("muy pocos"), T("Hoy está"), st("CASI NADIE LO COMPRÓ", 540, 440, 72, (1, 1, 1), 3, RED)),
        (T("museo"), T("¿Tú lo"), st("MUSEO", 540, 300, 140, YEL, -4)),
        (T("cristal"), T("¿Tú lo"), st("NO TOCAR", 540, 450, 110, RED, 4)),
        (T("¿Tú lo"), T("Porque sí"), lambda ctx, u: comment_card(ctx, ["¿LO ABRES", "O LO DEVUELVES?"], u)),
        (T("¿Tú lo") + 0.4, T("Porque sí") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Porque sí"), end, st("ES REAL", 540, 330, 140, RED, -4)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Radiactivo"), S.boom(0.7), 0.5), (T("museo"), S.pop(), 0.6), (T("¿Tú lo"), S.pop(), 0.7),
            (T("cincuenta dólares"), S.coins(), 0.5)]
