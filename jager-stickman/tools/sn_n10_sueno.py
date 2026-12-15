"""Short nativo 10 · 17 horas sin dormir = conducir bebido. Enlaza con el vídeo 9 (7 días sin dormir)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import v9 as V
from jager.fx import back, ease, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "lofi_insomnio"
INK = (0.10, 0.10, 0.11)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def wheel(ctx, x, y, r, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.22); ctx.stroke()
    for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6):
        ctx.move_to(0, 0); ctx.line_to(r * math.cos(a), r * math.sin(a)); ctx.set_line_width(r * 0.14); ctx.stroke()
    ctx.arc(0, 0, r * 0.22, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


class Conducir(VScene):
    """Jager al volante de noche, con ojeras (gancho y final, para que el bucle empalme)."""
    sway = 1.0

    def cam(self, lt):
        return 960, 620, 1.35

    def jager(self, lt):
        p = pose("reposo", Pose(x=960, ground=1000, scale=1.7), expr="mareado" if lt > 2.3 else "bostezo",
                 arm_l_up=-40, arm_l_lo=-70, arm_r_up=40, arm_r_lo=70, head=8 * math.sin(lt * 2.2) * self.sway)
        return p, ()

    def bg(self, ctx, lt):
        V.carretera(ctx, lt, True, 1.0, 0.0)

    def front(self, ctx, lt, jp):
        V.ojeras(ctx, jp, 1.0)
        wheel(ctx, 960, 815, 140, 0.25 * math.sin(lt * 2.2) * self.sway)
        ctx.rectangle(0, 880, 1920, 300); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(Conducir):                    # «Si llevas diecisiete horas sin dormir, conduces como si hubieras bebido.»
        t0, t1 = 0.0, T("Lo dice")

        def sfx(self):
            return [(2.4, S.glitch_sfx(0.4), 0.5)]

    class Estudio(VScene):                   # «Lo dice un estudio famoso:»
        t0, t1 = T("Lo dice"), T("entre")

        def cam(self, lt):
            return 990, 560, 1.05

        def jager(self, lt):
            return pose("explicar_uno", Pose(x=850, ground=900, scale=1.45), expr="hablando"), ()

        def bg(self, ctx, lt):
            V.laboratorio(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.hypnogram(ctx, 1000, 380, 300, 200, ease(win(lt, 0.1, 1.4)))

    class Cerveza(VScene):                   # «entre 17 y 19 horas despierto te dejan igual que medio gramo de alcohol por litro.»
        t0, t1 = T("entre"), T("El límite")

        def cam(self, lt):
            return 990, 560, 1.05

        def jager(self, lt):
            return pose("bostezar" if lt < 2.6 else "mareado", Pose(x=850, ground=900, scale=1.45),
                        expr="bostezo" if lt < 2.6 else "mareado"), ()

        def bg(self, ctx, lt):
            V.oficina(ctx, lt, True)

        def mid(self, ctx, lt, jp):
            V.alarm_clock(ctx, 1130, 420, 0.9, lt, 0.0)
            V.beer(ctx, 1110, 660, 1.5, 0.2 + 0.8 * ease(win(lt, 2.6, 4.4)))

        def front(self, ctx, lt, jp):
            V.ojeras(ctx, jp, 0.7)

    class Limite(VScene):                    # «El límite para conducir en España.»
        t0, t1 = T("El límite"), T("A las veinticuatro")

        def cam(self, lt):
            return 960, 470, 1.8

        def jager(self, lt):
            return pose("stop", Pose(x=960, ground=900, scale=2.0), expr="enfadado"), ()

        def bg(self, ctx, lt):
            V.carretera(ctx, lt, True, 0.3, 0.0)

    class Doble(VScene):                     # «A las 24 horas, como el doble. Sin probar ni una gota.»
        t0, t1 = T("A las veinticuatro"), T("Y en mil")

        def cam(self, lt):
            return 990, 560, 1.05

        def jager(self, lt):
            if lt < 2.4:
                return pose("mareado", Pose(x=850, ground=900, scale=1.45), expr="mareado"), ()
            return pose("stop", Pose(x=850, ground=900, scale=1.45), expr="aburrido"), ()

        def bg(self, ctx, lt):
            V.oficina(ctx, lt, True)

        def mid(self, ctx, lt, jp):
            for k in range(2):
                u = back(win(lt, 0.3 + 0.3 * k, 0.6 + 0.3 * k))
                if u > 0:
                    V.beer(ctx, 1080 + 110 * k, 780, 1.0 * u, 1.0)
            if lt > 2.4:
                V3ban(ctx, 1135, 700, 150, win(lt, 2.4, 2.8))

        def front(self, ctx, lt, jp):
            V.ojeras(ctx, jp, 1.0)

    class Chaval(VScene):                    # «Y en 1964, un chaval de 17 años aguantó once días sin dormir.»
        t0, t1 = T("Y en mil"), T("Once", 1)

        def cam(self, lt):
            return 990, 560, 1.05

        def jager(self, lt):
            return pose("biceps" if lt < 3.2 else "chulo", Pose(x=850, ground=900, scale=1.45),
                        expr="chulo"), ()

        def bg(self, ctx, lt):
            V.dormitorio(ctx, lt, False, True)

        def mid(self, ctx, lt, jp):
            day = 1 + int(10 * ease(win(lt, 3.6, 5.6)))
            V.calendar(ctx, 1140, 500, 1.0, "1964", str(day), back(win(lt, 0.2, 0.6)))

        def front(self, ctx, lt, jp):
            V.ojeras(ctx, jp, win(lt, 3.6, 5.6))

        def sfx(self):
            return [(3.6 + 0.2 * k, S.tick(), 0.5) for k in range(10)]

    class Once(VScene):                      # «Once.»
        t0, t1 = T("Once", 1), T("Acabó")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.9

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.6)

        def mid(self, ctx, lt, jp):
            V.calendar(ctx, 960, 560, 1.2, "DÍAS", "11", 1.0)

        def sfx(self):
            return [(0.0, S.stamp_hit(), 0.7)]

    class Alucina(VScene):                   # «Acabó viendo cosas que no existían…»
        t0, t1 = T("Acabó"), T("y creyéndose")

        def cam(self, lt):
            return 960, 520, 1.25

        def jager(self, lt):
            return pose("mareado", Pose(x=960, ground=900, scale=1.6), expr="mareado").copy(
                head=10 * math.sin(lt * 3)), ()

        def bg(self, ctx, lt):
            V.dormitorio(ctx, lt, True, False, 0.6)

        def front(self, ctx, lt, jp):
            V.ojeras(ctx, jp, 1.0)
            a = 0.5 + 0.4 * math.sin(lt * 3)
            V.kitten(ctx, 800 + 20 * math.sin(lt * 2), 330, 0.8, lt, a)
            V.spider(ctx, 1130, 300 + 30 * math.sin(lt * 2.5), 0.8, lt, 1 - a * 0.5)
            V.mouse(ctx, 1100, 620 + 15 * math.sin(lt * 4), 0.8, a)

        def sfx(self):
            return [(0.0, S.glitch_sfx(0.5), 0.6)]

    class Estrella(VScene):                  # «y creyéndose una estrella del fútbol americano.»
        t0, t1 = T("y creyéndose"), T("Luego")

        def cam(self, lt):
            return 960, 520, 1.3

        def jager(self, lt):
            return pose("celebrar", Pose(x=960, ground=900, scale=1.7), expr="estrella").copy(hip_lift=hop(lt, 0.9, 50)), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.2)

        def front(self, ctx, lt, jp):
            hx, hy = world_joints(jp)["head"]
            V.football_helmet(ctx, hx, hy - 25, jp.scale / 1.9)

        def sfx(self):
            return [(0.9, S.boom(0.5), 0.5)]

    class Dormir(VScene):                    # «Luego durmió catorce horas seguidas.»
        t0, t1 = T("Luego"), T("¿Cuántas")
        show_jager = False

        def cam(self, lt):
            return 960, 600, 1.2

        def bg(self, ctx, lt):
            V.dormitorio(ctx, lt, True, True)

        def mid(self, ctx, lt, jp):
            from jager import draw_jager
            p = pose("dormido", Pose(x=960, ground=700, scale=1.2))
            ctx.save(); ctx.translate(960, 520); ctx.rotate(-math.pi / 2); ctx.translate(-960, -530)
            draw_jager(ctx, p)
            ctx.restore()
            V.zzz(ctx, 1060, 330, lt)

    class Pregunta(VScene):                  # «¿Cuántas horas llevas tú despierto ahora mismo? Comenta.»
        t0, t1 = T("¿Cuántas"), T("Y cuidado")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            if lt < 1.5:
                return pose("bostezar", Pose(x=860, ground=900, scale=1.5), expr="bostezo"), ()
            return pose("senalar", Pose(x=860, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            V.dormitorio(ctx, lt, True, False)

        def mid(self, ctx, lt, jp):
            V.coffee(ctx, 1130, 760, 1.2, lt)

        def front(self, ctx, lt, jp):
            V.ojeras(ctx, jp, 0.6)

    class Final(Conducir):                   # «Y cuidado al volante, porque»
        t0, t1 = T("Y cuidado"), tm.end + 1

    return [Hook(), Estudio(), Cerveza(), Limite(), Doble(), Chaval(), Once(), Alucina(), Estrella(), Dormir(),
            Pregunta(), Final()]


def V3ban(ctx, x, y, r, u):
    from jager import v3
    v3.ban_sign(ctx, x, y, r, u)


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("conduces"), st("17 HORAS SIN DORMIR", 540, 280, 90, (1, 1, 1), -3)),
        (T("conduces"), T("Lo dice"), st("= CONDUCIR BEBIDO", 540, 280, 94, RED, 3, (0.08, 0.08, 0.1))),
        (T("Lo dice"), T("entre"), st("ESTUDIO REAL", 540, 300, 120, YEL, -4)),
        (T("medio gramo"), T("El límite"), st("0,5 g/L", 540, 300, 160, YEL, -4)),
        (T("El límite"), T("A las veinticuatro"), st("LÍMITE EN ESPAÑA", 540, 300, 100, (1, 1, 1), 3, RED)),
        (T("veinticuatro"), T("Sin probar"), st("24 H = EL DOBLE", 540, 300, 110, RED, -4)),
        (T("Sin probar"), T("Y en mil"), st("SIN BEBER NADA", 540, 300, 110, YEL, 3)),
        (T("mil novecientos"), T("aguantó"), st("1964", 540, 280, 150, YEL, -4)),
        (T("aguantó"), T("Once", 1), st("17 AÑOS", 540, 280, 140, (1, 1, 1), 3)),
        (T("Once", 1), T("Acabó"), st("11 DÍAS DESPIERTO", 540, 300, 96, RED, -4, (0.08, 0.08, 0.1))),
        (T("cosas que"), T("y creyéndose"), st("ALUCINACIONES", 540, 300, 110, YEL, -3)),
        (T("estrella"), T("Luego"), st("SE CREÍA UNA ESTRELLA", 540, 300, 80, YEL, 3)),
        (T("catorce"), T("¿Cuántas"), st("14 HORAS DURMIENDO", 540, 300, 90, (1, 1, 1), -3)),
        (T("¿Cuántas"), T("Y cuidado"), lambda ctx, u: comment_card(ctx, ["¿CUÁNTAS HORAS", "LLEVAS DESPIERTO?"], u)),
        (T("¿Cuántas") + 0.4, T("Y cuidado") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Y cuidado"), end, st("CUIDADO AL VOLANTE", 540, 280, 90, RED, -3, (0.08, 0.08, 0.1))),
    ]


def sfx(tm):
    T = tm.at
    return [(T("medio gramo"), S.stamp_hit(), 0.5), (T("Once", 1), S.boom(0.7), 0.5), (T("¿Cuántas"), S.pop(), 0.7)]
