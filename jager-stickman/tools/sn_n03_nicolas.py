"""Short nativo 3 · Los huesos robados de San Nicolás. Enlaza con el vídeo 1 (Navidad)."""
import math

from jager import Pose, pose, run, walk, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager.extras import draw_extra
from jager.fx import back, ease, ease_out, glow, lerp, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "caja_musica"


def nicolas(ctx, p):
    draw_extra(ctx, p, "nicolas")
    x, y, _ = P.hand_frame(world_joints(p), "l")
    P.crozier(ctx, x, y, p.scale / 1.6)


def sailor(ctx, p, bone=True):
    draw_extra(ctx, p, "marinero")
    if bone:
        P.bone_en_mano(ctx, world_joints(p), "r", p.scale / 1.4)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «El Papá Noel de verdad existió…»
        t0, t1 = 0.0, T("y le robaron")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.0 + 0.05 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.6)

        def mid(self, ctx, lt, jp):
            nicolas(ctx, pose("saludo", Pose(x=960, ground=900, scale=1.9, expr="feliz")))
            u = back(win(lt, 0.3, 0.6))
            if u > 0:
                P.santa_icon(ctx, 1130, 330, 0.9 * u)

    class Robo(VScene):                      # «y le robaron los huesos.»
        t0, t1 = T("y le robaron"), T("Era San")

        def cam(self, lt):
            return 1060, 560, 1.0

        def jager(self, lt):
            p = run(Pose(x=lerp(1350, 900, lt / 1.9), ground=900, scale=1.6, facing=-1, expr="picaro"), lt * 3.0, -1)
            return p, ()

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 1.0)

        def front(self, ctx, lt, jp):
            P.bone_en_mano(ctx, world_joints(jp), "r", 1.2)
            P.bone_en_mano(ctx, world_joints(jp), "l", 1.2)

        def sfx(self):
            return [(0.1, S.whoosh(0.4), 0.5)]

    class Myra(VScene):                      # «Era San Nicolás, un obispo de Myra, en la actual Turquía,»
        t0, t1 = T("Era San"), T("famoso por")
        show_jager = False

        def cam(self, lt):
            return lerp(1180, 1320, ease(lt / 3.8)), 540, 1.0

        def bg(self, ctx, lt):
            F.myra(ctx, lt)

        def mid(self, ctx, lt, jp):
            nicolas(ctx, pose("presentar", Pose(x=1240, ground=900, scale=1.7, expr="feliz")))

    class Escondidas(VScene):                # «famoso por dejar regalos a escondidas.»
        t0, t1 = T("famoso por"), T("Murió")
        show_jager = False

        def cam(self, lt):
            return 960, 520, 1.0

        def bg(self, ctx, lt):
            F.tejado_nevado(ctx, lt)
            P.window(ctx, 960, 420, 300, 260, night=True)

        def mid(self, ctx, lt, jp):
            x = lerp(760, 900, ease(win(lt, 0, 1.2)))
            p = walk(Pose(x=x, ground=820, scale=1.4, facing=1, expr="picaro"), lt * 2, 1) if lt < 1.2 else \
                pose("shh", Pose(x=900, ground=820, scale=1.4, expr="picaro"))
            nicolas(ctx, p)
            u = back(win(lt, 1.3, 1.6))
            if u > 0:
                F._gift(ctx, 1040 - 45 * u, 800, 90 * u, 80 * u, (0.85, 0.15, 0.2))

    class Murio(VScene):                     # «Murió hace más de mil seiscientos años.»
        t0, t1 = T("Murió"), T("Y en el año")

        def cam(self, lt):
            return 1080, 560, 1.05

        def jager(self, lt):
            return pose("pensando", Pose(x=900, ground=900, scale=1.5), expr="pensativo"), ()

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 0.0)

    class Tumba(VScene):                     # «Y en el año 1087, unos marineros italianos abrieron su tumba,»
        t0, t1 = T("Y en el año"), T("se llevaron los huesos")
        show_jager = False

        def cam(self, lt):
            return 1180, 600, 1.05

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, ease(win(lt, 2.8, 3.8)))

        def mid(self, ctx, lt, jp):
            for k, x in enumerate((1000, 1360)):
                p = pose("agachado" if lt > 2.6 else "reposo",
                         Pose(x=x, ground=900, scale=1.35, facing=1 if k == 0 else -1, expr="picaro"))
                sailor(ctx, p, bone=False)

        def sfx(self):
            return [(2.9, S.boom(1.0), 0.5)]

    class Huesos(VScene):                    # «se llevaron los huesos»
        t0, t1 = T("se llevaron los huesos"), T("y salieron")
        show_jager = False

        def cam(self, lt):
            return 1000, 560, 1.15

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            sailor(ctx, run(Pose(x=lerp(1250, 850, lt / 1.2), ground=900, scale=1.5, facing=-1, expr="riendo"), lt * 3, -1))

    class Barco(VScene):                     # «y salieron corriendo en barco hasta Bari.»
        t0, t1 = T("y salieron"), T("Años después")
        show_jager = False

        def cam(self, lt):
            return lerp(700, 1150, ease(lt / 2.4)), 560, 1.0

        def bg(self, ctx, lt):
            F.puerto(ctx, lt)

        def mid(self, ctx, lt, jp):
            P.ship_big(ctx, lerp(650, 1180, lt / 2.4), 640, 1.3, lt)

    class Venecia(VScene):                   # «Años después llegaron los venecianos…»
        t0, t1 = T("Años después"), T("y se llevaron los trocitos")
        show_jager = False

        def cam(self, lt):
            return 960, 560, 1.0

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            for k in range(2):
                x = lerp(700 - k * 120, 1000 - k * 120, ease(win(lt, 0, 1.6)))
                sailor(ctx, walk(Pose(x=x, ground=900, scale=1.3, facing=1, expr="picaro"), lt * 2.2 + k, 1), bone=False)

    class Trocitos(VScene):                  # «y se llevaron los trocitos que quedaban.»
        t0, t1 = T("y se llevaron los trocitos"), T("Y aquí")

        def cam(self, lt):
            return 960, 520, 1.5

        def jager(self, lt):
            return pose("facepalm", Pose(x=960, ground=900, scale=1.9)), ()

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 1.0)

    class Raro(VScene):                      # «Y aquí viene lo raro:»
        t0, t1 = T("Y aquí"), T("de su tumba")

        def cam(self, lt):
            return 960, 460, 1.9

        def jager(self, lt):
            return pose("sorpresa", Pose(x=960, ground=900, scale=2.0), expr="sorprendido"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.2)

    class Mana(VScene):                      # «de su tumba en Bari sale un líquido que llaman maná, y cada año lo recogen.»
        t0, t1 = T("de su tumba"), T("¿Lo sabías?")

        def cam(self, lt):
            return lerp(1110, 1060, ease(lt / 4.8)), 600, 1.05

        def jager(self, lt):
            return pose("senalar", Pose(x=950, ground=900, scale=1.4, facing=1), expr="asco"), ()

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 0.0)

        def mid(self, ctx, lt, jp):
            glow(ctx, 1180, 690, 120, (0.6, 0.85, 1), 0.5 + 0.2 * math.sin(lt * 3))
            u = back(win(lt, 2.4, 2.8))
            if u > 0:
                P.vial(ctx, 1180, 640, 1.3 * u, 0.3 + 0.7 * ease(win(lt, 3.0, 4.5)), lt)

    class Pregunta(VScene):
        t0, t1 = T("¿Lo sabías?"), T("Y sí")

        def cam(self, lt):
            return 960, 540, 1.0

        def jager(self, lt):
            return pose("senalar", Pose(x=880, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            F.cripta(ctx, lt, 1.0)

    class Final(VScene):                     # «Y sí, aunque parezca un cuento,»
        t0, t1 = T("Y sí"), tm.end + 1

        def cam(self, lt):
            return 1030, 540, 1.0 + 0.03 * lt

        def jager(self, lt):
            return pose("explicar", Pose(x=880, ground=900, scale=1.45), expr="hablando", look_x=0.6), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.5)

        def mid(self, ctx, lt, jp):
            x = lerp(1350, 1150, ease_out(win(lt, 0.6, 1.6)))
            nicolas(ctx, pose("saludo", Pose(x=x, ground=900, scale=1.6, expr="feliz")))

    return [Hook(), Robo(), Myra(), Escondidas(), Murio(), Tumba(), Huesos(), Barco(), Venecia(), Trocitos(), Raro(),
            Mana(), Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("y le robaron"), st("EL PAPÁ NOEL REAL", 540, 280, 90, (1, 1, 1), -3)),
        (T("existió"), T("y le robaron"), st("EXISTIÓ", 540, 420, 150, YEL, 3)),
        (T("y le robaron"), T("Era San"), st("LE ROBARON", 540, 280, 110, (1, 1, 1), -3)),
        (T("los huesos"), T("Era San"), st("LOS HUESOS", 540, 420, 140, RED, 3)),
        (T("Era San"), T("un obispo"), st("SAN NICOLÁS", 540, 330, 120, (1, 1, 1), -3, (0.75, 0.12, 0.15))),
        (T("de Myra"), T("famoso por"), st("MYRA · TURQUÍA", 540, 330, 96, YEL, 3)),
        (T("dejar regalos"), T("Murió"), st("REGALOS A ESCONDIDAS", 540, 300, 78, YEL, -3)),
        (T("mil seiscientos"), T("Y en el año"), st("+1.600 AÑOS", 540, 330, 130, (1, 1, 1), -4)),
        (T("Y en el año"), T("unos marineros"), st("AÑO 1087", 540, 330, 140, YEL, 3, (0.08, 0.08, 0.1))),
        (T("abrieron"), T("se llevaron los huesos"), st("ABREN LA TUMBA", 540, 330, 100, RED, -3)),
        (T("hasta Bari"), T("Años después"), st("BARI · ITALIA", 540, 330, 110, YEL, 3)),
        (T("venecianos"), T("y se llevaron los trocitos"), st("VENECIANOS", 540, 330, 120, (1, 1, 1), -3)),
        (T("trocitos"), T("Y aquí"), st("¡LOS TROCITOS!", 540, 1000, 110, RED, -4)),
        (T("lo raro"), T("de su tumba"), st("LO RARO", 540, 1000, 150, YEL, 4)),
        (T("maná"), T("¿Lo sabías?"), st("MANÁ", 540, 330, 150, (0.6, 0.85, 1), -4)),
        (T("¿Lo sabías?"), T("Y sí"), lambda ctx, u: comment_card(ctx, ["¿LO SABÍAS?", "SÍ / NO"], u)),
        (T("¿Lo sabías?") + 0.4, T("Y sí") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("aunque parezca"), end, st("PARECE UN CUENTO…", 540, 330, 90, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("existió"), S.stamp_hit(), 0.6), (T("los huesos"), S.boom(0.6), 0.5), (T("Y en el año"), S.stamp_hit(), 0.5),
            (T("lo raro"), S.riser(0.9), 0.4), (T("maná"), S.clink(), 0.6), (T("¿Lo sabías?"), S.pop(), 0.7)]
