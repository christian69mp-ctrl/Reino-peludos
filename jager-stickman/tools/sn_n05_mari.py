"""Short nativo 5 · Mari Lwyd, la calavera de caballo que llama a tu puerta. Enlaza con el vídeo 2 (Tradiciones)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v2 as V
from jager.fx import back, ease, ease_out, glow, lerp, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "vals_oscuro"
WALES = (0.10, 0.55, 0.25)


def mari(ctx, x, ground, s=0.85, jaw=0.0, lt=0.0, walk_ph=None):
    """Mari Lwyd de cuerpo entero: piernas de quien la lleva bajo la sábana."""
    y = ground - 520 * s - 140 * s
    for d in (-1, 1):
        sw = 0 if walk_ph is None else math.sin(walk_ph * 2 * math.pi + (d > 0) * math.pi) * 18
        ctx.move_to(x + d * 30 * s, y + 500 * s); ctx.line_to(x + d * 34 * s + sw, ground)
        ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(11 * s / 0.85); ctx.stroke()
    bob = 0 if walk_ph is None else abs(math.sin(walk_ph * 2 * math.pi)) * 10
    V.horse_skull_mari(ctx, x, y - bob, s, jaw, lt)


def snap(lt, times, d=0.18):
    """Mandíbula: se abre y se cierra de golpe en cada instante de `times`."""
    for t in times:
        u = (lt - t) / d
        if 0 <= u < 1:
            return math.sin(math.pi * u)
    return 0.0


def table(ctx, x, ground):
    ctx.rectangle(x - 200, ground - 190, 400, 26); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve()
    ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(4); ctx.stroke()
    for dx in (-170, 150):
        ctx.rectangle(x + dx, ground - 164, 20, 164); ctx.set_source_rgb(0.40, 0.24, 0.12); ctx.fill()


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def escenas(tm):
    T = tm.at
    t_clac1, t_clac2 = T("Clac"), T("Clac", 1)

    class Hook(VScene):                      # «En Navidad puede llamar a tu puerta una calavera de caballo.»
        t0, t1 = 0.0, T("Y no es")

        def cam(self, lt):
            return 1060, 540, 1.0 + 0.04 * lt

        def jager(self, lt):
            return pose("miedo", Pose(x=870, ground=900, scale=1.45), expr="asustado", look_x=1.0).copy(
                hip_lift=hop(lt, 2.1, 35)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.75)
            P.door(ctx, 1190, 900, 1.0)
            glow(ctx, 1190, 650, 260, (0.4, 0.5, 1.0), 0.25)

        def mid(self, ctx, lt, jp):
            mari(ctx, 1150, 900, 0.8, snap(lt, (0.3, 0.7, 2.1, 2.5)), lt)

        def sfx(self):
            return [(t, S.clink(1500, 0.25), 0.7) for t in (0.3, 0.7, 2.1, 2.5)]

    class Gales(VScene):                     # «Y no es una peli de terror: es Gales.»
        t0, t1 = T("Y no es"), T("Se llama")

        def cam(self, lt):
            return 960, 470, 1.8

        def jager(self, lt):
            if lt < 1.65:
                return pose("stop", Pose(x=960, ground=900, scale=2.0), expr="aburrido"), ()
            return pose("presentar", Pose(x=960, ground=900, scale=2.0), expr="feliz"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.0)
            if lt > 1.65:
                ctx.set_source_rgba(*WALES, 0.35); ctx.paint()

    class Nombre(VScene):                    # «Se llama Mari Lwyd.»
        t0, t1 = T("Se llama"), T("Un cráneo")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.0 + 0.06 * lt

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.6)

        def mid(self, ctx, lt, jp):
            mari(ctx, 900, 900, 0.85, 0.3 * math.sin(lt * 4) ** 2, lt)

    class Partes(VScene):                    # «Un cráneo de caballo de verdad, clavado en un palo, tapado… y lleno de cintas.»
        t0, t1 = T("Un cráneo"), T("Va de casa")
        show_jager = False

        def cam(self, lt):
            a, b = T("clavado") - self.t0, T("tapado") - self.t0
            if lt < a:
                return 1000, 340, 2.2
            if lt < b:
                return 960, 560, 1.25
            return 960, lerp(560, 520, ease(win(lt, b, b + 2))), lerp(1.4, 1.1, ease(win(lt, b, b + 2)))

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.4)

        def mid(self, ctx, lt, jp):
            mari(ctx, 960, 900, 0.85, 0.0, lt)

    class Casas(VScene):                     # «Va de casa en casa, de noche,»
        t0, t1 = T("Va de casa"), T("abriendo")
        show_jager = False

        def cam(self, lt):
            return lerp(700, 1150, ease(lt / 2.0)), 540, 1.0

        def bg(self, ctx, lt):
            F.aldea_nevada(ctx, lt)
            ctx.set_source_rgba(0.02, 0.03, 0.12, 0.45); ctx.paint()

        def mid(self, ctx, lt, jp):
            mari(ctx, lerp(650, 1150, lt / 2.0), 900, 0.7, 0.0, lt, walk_ph=lt * 1.6)

    class Clac(VScene):                      # «abriendo y cerrando la mandíbula. Clac. Clac.»
        t0, t1 = T("abriendo"), T("Y para que")
        show_jager = False

        def cam(self, lt):
            return 1020, 300, 2.0 + 0.15 * (lt > t_clac1 - self.t0) + 0.15 * (lt > t_clac2 - self.t0)

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.8)

        def mid(self, ctx, lt, jp):
            t1, t2 = t_clac1 - self.t0, t_clac2 - self.t0
            jaw = snap(lt, (0.3, 0.9, 1.4, t1, t2), 0.25)
            mari(ctx, 960, 900, 0.85, jaw, lt)

        def sfx(self):
            t1, t2 = t_clac1 - self.t0, t_clac2 - self.t0
            return [(t + 0.1, S.clink(1400, 0.3), 0.9) for t in (0.3, 0.9, 1.4, t1, t2)]

    class Duelo(VScene):                     # «Y para que no entre, tienes que ganarle un duelo… de insultos en verso.»
        t0, t1 = T("Y para que"), T("Ellos te")

        def cam(self, lt):
            return 1020, 540, 1.0 + 0.04 * lt

        def jager(self, lt):
            return pose("biceps" if lt > 2.0 else "stop", Pose(x=860, ground=900, scale=1.45), expr="enfadado",
                        look_x=1.0), ()

        def bg(self, ctx, lt):
            F.aldea_nevada(ctx, lt)
            ctx.set_source_rgba(0.02, 0.03, 0.12, 0.4); ctx.paint()

        def mid(self, ctx, lt, jp):
            mari(ctx, 1110, 900, 0.72, 0.3 * math.sin(lt * 5) ** 2, lt)

    class Rimas(VScene):                     # «Ellos te sueltan una rima, tú contestas con otra.»
        t0, t1 = T("Ellos te"), T("Si te quedas")

        def cam(self, lt):
            return 1020, 540, 1.05

        def jager(self, lt):
            mine = lt > T("tú contestas") - self.t0
            return pose("explicar" if mine else "brazos_cruzados", Pose(x=860, ground=900, scale=1.45),
                        expr="hablando" if mine else "chulo", look_x=1.0), ()

        def bg(self, ctx, lt):
            F.aldea_nevada(ctx, lt)
            ctx.set_source_rgba(0.02, 0.03, 0.12, 0.4); ctx.paint()

        def mid(self, ctx, lt, jp):
            mine = lt > T("tú contestas") - self.t0
            mari(ctx, 1110, 900, 0.72, 0 if mine else 0.5 * abs(math.sin(lt * 9)), lt)

    class SinRimas(VScene):                  # «Si te quedas sin rimas, la calavera entra,»
        t0, t1 = T("Si te quedas"), T("y les toca")

        def cam(self, lt):
            return 1020, 540, 1.0

        def jager(self, lt):
            return pose("rascarse", Pose(x=860, ground=900, scale=1.45), expr="mareado"), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.5)
            P.door(ctx, 1190, 900, 1.0)

        def mid(self, ctx, lt, jp):
            x = lerp(1400, 1110, ease_out(win(lt, 1.2, 2.2)))
            mari(ctx, x, 900, 0.75, 0.4 * math.sin(lt * 6) ** 2, lt, walk_ph=lt * 1.5)

    class Gratis(VScene):                    # «y les toca comida y bebida gratis.»
        t0, t1 = T("y les toca"), T("¿Tú le")

        def cam(self, lt):
            return 1000, 560, 1.05

        def jager(self, lt):
            return pose("triste", Pose(x=820, ground=900, scale=1.35), expr="llorando"), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            table(ctx, 1080, 900)
            for k in range(3):
                V.drumstick(ctx, 1010 + k * 70, 690, 1.1, -10 + k * 15)
            mari(ctx, 1120, 900, 0.7, snap(lt, (0.4, 0.9, 1.4), 0.22), lt)

        def sfx(self):
            return [(t, S.pop(), 0.5) for t in (0.4, 0.9, 1.4)]

    class Pregunta(VScene):
        t0, t1 = T("¿Tú le"), T("Y cuidado")

        def cam(self, lt):
            return 960, 540, 1.0

        def jager(self, lt):
            return pose("senalar", Pose(x=880, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.2)

    class Final(VScene):                     # «Y cuidado, porque»
        t0, t1 = T("Y cuidado"), tm.end + 1

        def cam(self, lt):
            return 1060, 540, 1.0 + 0.03 * lt

        def jager(self, lt):
            return pose("shh", Pose(x=870, ground=900, scale=1.45), expr="picaro"), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.7)
            P.door(ctx, 1190, 900, ease(win(lt, 0.4, 1.4)))

        def mid(self, ctx, lt, jp):
            if lt > 0.9:
                mari(ctx, lerp(1330, 1150, ease_out(win(lt, 0.9, 1.5))), 900, 0.8, 0.0, lt)

        def sfx(self):
            return [(0.05, S.stamp_hit(), 0.6), (0.3, S.stamp_hit(), 0.6)]

    return [Hook(), Gales(), Nombre(), Partes(), Casas(), Clac(), Duelo(), Rimas(), SinRimas(), Gratis(), Pregunta(),
            Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("Y no es"), st("LLAMAN A TU PUERTA…", 540, 280, 84, (1, 1, 1), -3)),
        (T("una calavera"), T("Y no es"), st("UNA CALAVERA", 540, 420, 120, RED, 3)),
        (T("Y no es"), T("es Gales"), st("NO ES UNA PELI", 540, 330, 110, (1, 1, 1), -3)),
        (T("es Gales"), T("Se llama"), st("ES GALES", 540, 330, 140, (1, 1, 1), 3, WALES)),
        (T("Mari Lwyd"), T("Un cráneo"), st("MARI LWYD", 540, 300, 140, YEL, -4, (0.08, 0.08, 0.1))),
        (T("Un cráneo"), T("clavado"), st("CRÁNEO DE CABALLO REAL", 540, 330, 72, (1, 1, 1), -3)),
        (T("clavado"), T("tapado"), st("EN UN PALO", 540, 330, 120, YEL, 3)),
        (T("tapado"), T("Va de casa"), st("SÁBANA + CINTAS", 540, 330, 104, (1, 1, 1), -3)),
        (T("de noche"), T("abriendo"), st("DE NOCHE", 540, 330, 130, YEL, 3)),
        (T("Clac"), T("Clac", 1), st("¡CLAC!", 540, 1000, 170, YEL, -8)),
        (T("Clac", 1), T("Y para que"), st("¡CLAC!", 540, 1000, 190, RED, 8)),
        (T("un duelo"), T("Ellos te"), st("DUELO", 540, 280, 150, YEL, -4)),
        (T("de insultos"), T("Ellos te"), st("DE INSULTOS EN VERSO", 540, 430, 80, (1, 1, 1), 3, RED)),
        (T("Ellos te"), T("tú contestas"), st("ELLOS: RIMA", 540, 330, 110, (1, 1, 1), -3)),
        (T("tú contestas"), T("Si te quedas"), st("TÚ: OTRA RIMA", 540, 330, 110, YEL, 3)),
        (T("la calavera entra"), T("y les toca"), st("ENTRA", 540, 330, 160, RED, -4)),
        (T("y les toca"), T("¿Tú le"), st("COMIDA GRATIS", 540, 330, 110, YEL, 3)),
        (T("¿Tú le"), T("Y cuidado"), lambda ctx, u: comment_card(ctx, ["¿LE GANARÍAS?", "DEJA TU RIMA"], u)),
        (T("¿Tú le") + 0.4, T("Y cuidado") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Y cuidado"), end, st("TOC, TOC…", 540, 330, 130, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("es Gales"), S.stamp_hit(), 0.6), (T("Mari Lwyd"), S.boom(0.7), 0.5), (T("un duelo"), S.stamp_hit(), 0.6),
            (T("la calavera entra"), S.stamp_hit(), 0.6), (T("¿Tú le"), S.pop(), 0.7)]
