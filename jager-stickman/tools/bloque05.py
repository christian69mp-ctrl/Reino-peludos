"""Bloque nº 5 · El San Nicolás de verdad, y sus huesos robados (85 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, pose, reach, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import carry_box, draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, coin, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b05.mp3"
OUT = "salida/bloque05.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def nicolas(ctx, p, lt=0.0, halo=0.0):
    draw_extra(ctx, p, "nicolas")
    x, y, _ = P.hand_frame(world_joints(p), "l")
    P.crozier(ctx, x, y, p.scale / 1.6)
    if halo > 0:
        h = world_joints(p)["head"]
        P.halo(ctx, h[0], h[1] - 120 * p.scale / 1.8, 55 * p.scale / 1.8, lt, halo)


# -----------------------------------------------------------------------------
class Titulo(Scene):
    t0, t1, trans = 0.0, 4.65, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 2.6:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("flipando", self.B), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        n = Pose(x=1300, ground=900, scale=2.0, expr="feliz")
        if lt < 2.6:
            nicolas(ctx, pose("saludo", n), lt, 1.0)
        else:
            ctx.set_source_rgba(0.1, 0.9, 0.6, 0.15); ctx.rectangle(1050, 300, 500, 620); ctx.fill()
            draw_extra(ctx, pose("sorpresa", n), "esqueleto")

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 5", 960, 170, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "EL SAN NICOLÁS DE VERDAD", 1250, 990, win(lt, 1.3, 1.7), 72, (1, 1, 1), 10, -2)
        pop_text(ctx, "Y SUS HUESOS ROBADOS", 1300, 280, win(lt, 2.6, 3.0), 76, RED, 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.3, S.pop(), 0.6), (2.6, S.glitch_sfx(0.3), 0.7), (2.65, S.boom(0.8), 0.6)]


class Myra(Scene):
    """«Papá Noel viene de una persona que existió: Nicolás, obispo de Mira...»"""
    t0, t1, trans = 4.65, 11.8, "whip"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.5:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("presentar", self.B, expr="hablando", look_x=0.8), ()

    def bg(self, ctx, lt):
        F.myra(ctx, lt)

    def mid(self, ctx, lt, jp):
        n = Pose(x=1200, ground=900, scale=1.9, facing=-1, expr="feliz")
        nicolas(ctx, pose("saludo", n) if lt > 2.6 else n, lt, 0.8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EXISTIÓ DE VERDAD", 960, 170, win(lt, 0.4, 0.8) * (lt < 2.6), 80, GOLD, 10, -3)
        chip(ctx, "NICOLÁS, OBISPO DE MYRA", "actual Turquía · siglo IV", 60, 60, win(lt, 2.8, 3.5), 720)

    def sfx(self):
        return [(0.4, S.pop(), 0.5), (2.8, S.pop(), 0.5)]


class Dote(Scene):
    """Hombre arruinado, tres hijas... bolsas de oro por la ventana... medias junto al fuego."""
    t0, t1, trans = 11.8, 33.0, "zoom"
    WIN = (1180, 380)
    B = Pose(x=230, ground=900, scale=1.6)

    def jager(self, lt):
        if lt < 8.9:
            return pose("triste" if lt > 3.5 else "explicar", self.B, expr="hablando"), ()
        if lt < 17.5:
            return pose("sorpresa", self.B, expr="sorprendido"), ()
        return pose("senalar", self.B, expr="feliz"), ()

    def bags(self, lt):
        out = []
        for k in range(3):
            t0 = 9.0 + k * 0.7
            u = win(lt, t0, t0 + 0.8)
            if u <= 0:
                continue
            tx = 760 + k * 170 + 10
            ty = 560
            x = lerp(self.WIN[0], tx, u)
            y = lerp(self.WIN[1], ty, u) - math.sin(math.pi * u) * 120
            out.append((x, y, u * 360 * (1 - u), u))
        return out

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)
        P.window(ctx, *self.WIN, 260, 260, True)
        P.fireplace(ctx, 930, 900, lt, 560)

    def mid(self, ctx, lt, jp):
        sway = math.sin(lt * 1.5) * 4
        for k in range(3):                                 # medias en la chimenea
            P.stocking(ctx, 760 + k * 170, 470, 1.1, ((0.86, 0.16, 0.18), (0.2, 0.55, 0.3), (0.2, 0.4, 0.8))[k], sway)
        for x, y, a, u in self.bags(lt):
            if u < 1:
                P.gold_bag(ctx, x, y, 1.2, a)
            else:                                          # dentro de la media, asomando
                P.gold_bag(ctx, x + 6, y + 30, 0.9, 0)
        dad = Pose(x=470, ground=900, scale=1.7, facing=1, expr="triste" if lt < 9.2 else "sorprendido")
        draw_extra(ctx, pose("triste" if lt < 9.2 else "celebrar", dad), "basico")
        for k in range(3):
            g = Pose(x=1450 + k * 130, ground=900, scale=1.15, facing=-1, expr="triste" if lt < 9.5 else "feliz")
            draw_extra(ctx, pose("triste" if lt < 9.5 else "celebrar", g), "abuela" if False else "basico")
        if lt < 8.9:                                       # pagaré vacío
            pass
        if 8.4 < lt < 10.2:                                # Nicolás asoma por la ventana
            nx = self.WIN[0] + 10
            ctx.save(); ctx.rectangle(self.WIN[0] - 130, self.WIN[1] - 130, 260, 260); ctx.clip()
            n = Pose(x=nx, ground=self.WIN[1] + 260, scale=1.4, facing=-1, expr="picaro")
            nicolas(ctx, reach(n, "r", (self.WIN[0] - 120, self.WIN[1] + 20)), lt)
            ctx.restore()

    def front(self, ctx, lt, jp):
        if lt > 17.5:
            for k in range(3):
                glow(ctx, 760 + k * 170, 580, 70, GOLD, 0.4 + 0.2 * math.sin(lt * 4 + k))

    def ui(self, ctx, lt, jp):
        chip(ctx, "LA LEYENDA MÁS FAMOSA", "un padre arruinado y tres hijas", 60, 60, win(lt, 0.2, 0.9), 700)
        stamp(ctx, "SIN DOTE", 470, 300, win(lt, 3.5, 4.1) * (lt < 8.8), 70, RED, -8)
        pop_text(ctx, "¡EN SECRETO!", 1180, 170, win(lt, 9.0, 9.4) * (lt < 12.5), 80, GOLD, 10, 4)
        pop_text(ctx, "¿EN LAS MEDIAS?", 1250, 300, win(lt, 12.9, 13.3) * (lt < 17.5), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "→ CALCETINES EN NAVIDAD", 960, 170, win(lt, 17.6, 18.0), 76, GOLD, 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (3.5, S.stamp_hit(), 0.8), (9.0, S.whoosh(0.4), 0.5)] + \
            [(9.8 + k * 0.7, S.coins(4), 0.6) for k in range(3)] + [(12.9, S.pop(), 0.5), (17.6, S.clink(2900), 0.6)]


class Carnicero(Scene):
    """«Bonito, ¿verdad? Pues agárrate... un carnicero... un barril en salmuera...»"""
    t0, t1, trans = 33.0, 42.95, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.0:
            return pose("pulgar_arriba", self.B, expr="feliz"), ()
        if lt < 3.2:
            return pose("explicar", self.B, expr="picaro"), ()
        return pose("miedo", self.B, look_x=1.0).copy(hip_lift=hop(lt, 3.4, 40)), ()

    def bg(self, ctx, lt):
        if lt < 1.0:
            F.salon(ctx, lt, 0)
        else:
            F.taller(ctx, lt)
            ctx.set_source_rgba(0.3, 0, 0, 0.35 * win(lt, 1.0, 2.0)); ctx.paint()

    def mid(self, ctx, lt, jp):
        if lt < 1.0:
            for k in range(6):
                u = (lt + k / 6) % 1
                from jager.fx import heart
                heart(ctx, 1300 + math.sin(u * 7 + k) * 160, 700 - u * 400, 24, alpha=1 - u)
            return
        P.barrel(ctx, 1300, 900, 1.2, win(lt, 3.3, 3.8) * (1 - win(lt, 5.5, 6.0)))
        c = Pose(x=920, ground=900, scale=1.9, facing=1, expr="picaro")
        draw_extra(ctx, pose("jarras", c) if lt < 3.3 else reach(c, "r", (1250, 560)), "carnicero")
        vignette(ctx, 1920, 1080, 0.5 * win(lt, 2.5, 4.0), (0.3, 0, 0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BONITO, ¿VERDAD?", 1250, 170, win(lt, 0.05, 0.4) * (lt < 1.0), 80, (0.95, 0.4, 0.6), 10, -3)
        pop_text(ctx, "AGÁRRATE...", 960, 170, win(lt, 1.1, 1.5) * (lt < 3.3), 84, RED, 12, -3)
        pop_text(ctx, "[CENSURADO]", 1300, 400, win(lt, 3.6, 4.0), 90, (1, 1, 1), 12, -6)

    def sfx(self):
        return [(1.0, S.drone(9.0, 40), 1.0), (1.1, S.pop(400, 200, 0.15), 0.6), (3.3, S.whoosh(0.3), 0.5),
                (3.6, S.stamp_hit(), 0.9), (3.65, S.glitch_sfx(0.4), 0.5)]


class Resucita(Scene):
    """«Nicolás llega, lo descubre y resucita a los tres niños. Sí. Ese es el currículum...»"""
    t0, t1, trans = 42.95, 50.9, "flash"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.8:
            return pose("flipando", self.B), ()
        if lt < 4.8:
            return pose("encogerse", self.B, expr="aburrido"), ()
        p = self.B.copy(expr="picaro", hand_r="dedo")
        return reach(p, "r", (1450, 560)), ARM_R

    def bg(self, ctx, lt):
        F.taller(ctx, lt)
        glow(ctx, 1100, 500, 600, (1, 0.95, 0.7), 0.5 * win(lt, 1.6, 2.2) * (1 - win(lt, 3.8, 4.6)))

    def mid(self, ctx, lt, jp):
        if lt < 4.6:
            P.barrel(ctx, 1150, 900, 1.2, 1.0)
            n = Pose(x=850, ground=900, scale=1.9, facing=1, expr="enfadado" if lt < 1.6 else "feliz")
            nicolas(ctx, reach(n, "r", (1100, 520)).copy(hand_r="abierta") if lt > 1.4 else pose("senalar", n), lt,
                    win(lt, 1.6, 2.0))
            for k in range(3):                             # salen los niños
                u = win(lt, 2.0 + k * 0.4, 2.6 + k * 0.4)
                if u > 0:
                    kid = Pose(x=1150 + (k - 1) * 120 + u * (k - 1) * 120, ground=900, scale=1.05, expr="feliz")
                    draw_extra(ctx, pose("celebrar", kid).copy(hip_lift=lerp(260, 0, ease_out(u))), "basico")
        else:
            P.cv(ctx, 1450, 520, win(lt, 4.8, 5.6),
                 [("Repartir regalos", (0.1, 0.1, 0.11)), ("Dotes secretas", (0.1, 0.1, 0.11)),
                  ("Resucitar niños", (0.86, 0.16, 0.18)), ("Entrar por chimeneas", (0.86, 0.16, 0.18))])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡RESUCITA!", 1150, 170, win(lt, 2.0, 2.4) * (lt < 3.8), 100, GOLD, 12, -3)
        pop_text(ctx, "SÍ.", 380, 300, win(lt, 3.85, 4.1) * (lt < 4.8), 120, (1, 1, 1), 12, 0)

    def sfx(self):
        return [(1.6, S.riser(0.5), 0.5), (2.0, S.clink(3000), 0.6)] + [(2.0 + k * 0.4, S.pop(700, 1500), 0.5) for k in range(3)] + \
            [(3.85, S.stamp_hit(), 0.7), (4.8, S.pop(), 0.5)]


class Robo(Scene):
    """«Y ahora, lo de los huesos. En 1087, unos marineros... se llevaron sus restos a Italia.»"""
    t0, t1, trans = 50.9, 60.3, "whip"
    B = Pose(x=1650, ground=870, scale=1.6)

    def jager(self, lt):
        if lt < 2.0:
            return pose("explicar", self.B, expr="hablando", look_x=-1), ()
        return pose("flipando", self.B, look_x=-1), ()

    def bg(self, ctx, lt):
        F.cripta(ctx, lt, ease(win(lt, 3.0, 4.0)))
        stamp(ctx, "1087", 1640, 260, win(lt, 2.0, 2.6), 90, RED, 8)

    def mid(self, ctx, lt, jp):
        if lt < 4.5:                                       # marineros abren la tumba
            for k, (x, kind) in enumerate(((860, "marinero"), (1480, "marinero2"))):
                m = Pose(x=x, ground=870, scale=1.6, facing=1 if k == 0 else -1, expr="picaro")
                draw_extra(ctx, reach(m, "r" if k == 0 else "l", (x + (150 if k == 0 else -150), 680)), kind)
        else:
            ph = (lt - 4.5) * 0.9
            x = 1100 - (lt - 4.5) * 230
            f = walk(Pose(x=x, ground=870, scale=1.6), ph, -1)
            b = walk(Pose(x=x + 230, ground=870, scale=1.6), ph + 0.5, -1)
            f = f.copy(arm_l_up=40, arm_l_lo=10, arm_r_up=40, arm_r_lo=10)
            b = b.copy(arm_l_up=-40, arm_l_lo=-10, arm_r_up=-40, arm_r_lo=-10)
            jf, jb = world_joints(f), world_joints(b)
            draw_extra(ctx, b, "marinero2")
            carry_box(ctx, jf["hand_r"], jb["hand_l"])
            draw_extra(ctx, f, "marinero")

    def ui(self, ctx, lt, jp):
        chip(ctx, "LO DE LOS HUESOS", "marineros de Bari llegan a Myra", 60, 60, win(lt, 0.1, 0.8), 700)
        pop_text(ctx, "RUMBO A ITALIA", 700, 170, win(lt, 5.0, 5.4), 80, GOLD, 10, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (2.0, S.stamp_hit(), 0.9), (3.0, S.whoosh(0.6, False), 0.5)] + \
            [(4.6 + k * 0.5, S.tick(), 0.3) for k in range(9)]


class Bari(Scene):
    """«Hoy siguen en la basílica de San Nicolás de Bari. Y cada año extraen... maná.»"""
    t0, t1, trans = 60.3, 67.5, "whip"
    B = Pose(x=560, ground=870, scale=1.8)

    def jager(self, lt):
        if lt < 3.0:
            return pose("presentar", self.B, expr="hablando", look_x=1), ()
        p = self.B.copy(x=900, expr="asco", hand_r="puno", look_x=0.3)
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 120, jj["head"][1] - 20)), ARM_R

    def bg(self, ctx, lt):
        F.cripta(ctx, lt, 0.0)
        glow(ctx, 1180, 700, 300, (1, 0.9, 0.6), 0.3)

    def front(self, ctx, lt, jp):
        if lt > 3.0:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.vial(ctx, x, y - 30, 1.1, 1.0, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "BARI, HOY", "basílica de San Nicolás", 60, 60, win(lt, 0.1, 0.8))
        pop_text(ctx, "«MANÁ»", 1300, 300, win(lt, 5.5, 5.9), 100, (0.5, 0.85, 1), 12, -4)
        pop_text(ctx, "CADA AÑO", 1300, 180, win(lt, 3.1, 3.5), 70, GOLD, 10, 4)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (3.1, S.pop(900, 1500), 0.5), (5.5, S.clink(3200), 0.6)]


class Repartidor(Scene):
    """«Papá Noel es el único que reparte regalos estando muerto... le robaron el cuerpo.»"""
    t0, t1, trans = 67.5, 76.8, "zoom"
    B = Pose(x=360, ground=830, scale=1.6)

    def jager(self, lt):
        if lt < 6.8:
            return pose("pensando", self.B, expr="pensativo", look_x=1), ()
        return pose("facepalm", self.B), ()

    def bg(self, ctx, lt):
        F.tejado_nevado(ctx, lt)
        P.chimney_top(ctx, 1250, 720, 230)

    def mid(self, ctx, lt, jp):
        u = ease(win(lt, 1.0, 3.0))
        sk = Pose(x=1250, ground=lerp(1200, 860, u), scale=1.4, expr="feliz")
        ctx.save(); ctx.rectangle(0, 0, 1920, 722); ctx.clip()
        draw_extra(ctx, pose("saludo", sk), "esqueleto")
        x, y = world_joints(sk)["hand_l"]
        P.back_sack(ctx, x - 30, y + 40, 0.9, 0, lt)
        h = world_joints(sk)["head"]
        ctx.restore()
        if u > 0.3:
            ctx.save(); ctx.translate(h[0], h[1] - 30)
            ctx.move_to(-48, 10); ctx.curve_to(-20, -60, 40, -70, 70, -20); ctx.line_to(48, 10); ctx.close_path()
            ctx.set_source_rgb(0.8, 0.1, 0.12); ctx.fill(); ctx.restore()
        if lt > 6.8:
            P.gift(ctx, 1250, 650, 1.1)

    def fg(self, ctx, lt):
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "+1.600 AÑOS MUERTO", 1250, 140, win(lt, 2.5, 2.9), 80, GOLD, 12, -3)
        stamp(ctx, "Y SIN CUERPO", 1250, 950, win(lt, 6.85, 7.4), 80, RED, -5)

    def sfx(self):
        return [(1.0, S.whoosh(0.5), 0.4), (2.5, S.pop(), 0.6), (6.85, S.stamp_hit(), 0.9)]


class Desfase(Scene):
    """«Pero aguanta, que ahora viene el cambio de verdad... no fue una fiesta familiar. Fue un desfase.»"""
    t0, t1, trans = 76.8, 85.3, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.8:
            return pose("stop", self.B), ()
        if lt < 6.8:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("celebrar", self.B).copy(hip_lift=hop(lt, 6.9, 60)), ()

    def bg(self, ctx, lt):
        if lt < 6.8:
            F.salon(ctx, lt, 0)
        else:
            F.roma(ctx, lt, 1.0)

    def mid(self, ctx, lt, jp):
        if lt < 6.8:
            for k, kind in enumerate(("abuela", "basico", "basico")):
                p = Pose(x=1200 + k * 200, ground=900, scale=1.6 - k * 0.2, expr="feliz")
                draw_extra(ctx, p, kind)
            stamp(ctx, "FAMILIAR", 1400, 300, win(lt, 3.5, 4.0), 80, (0.3, 0.6, 0.3), -6)
            if lt > 5.0:
                ctx.move_to(1150, 380); ctx.line_to(1650, 620); ctx.move_to(1650, 380); ctx.line_to(1150, 620)
                ctx.set_source_rgb(*RED); ctx.set_line_width(20); ctx.stroke()
        else:
            for k in range(3):
                p = Pose(x=1150 + k * 230, ground=900, scale=1.6, expr="feliz")
                draw_extra(ctx, pose("celebrar", p).copy(hip_lift=hop((lt + k * 0.2) % 0.6, 0, 30, 0.6)), "romano")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡AGUANTA!", 700, 170, win(lt, 0.05, 0.4) * (lt < 2.8), 100, GOLD, 12, -4)
        pop_text(ctx, "UN DESFASE", 1300, 170, win(lt, 6.9, 7.3), 110, RED, 12, -4)

    def sfx(self):
        return [(0.05, S.pop(), 0.6), (3.5, S.stamp_hit(), 0.7), (5.0, S.whoosh(0.3), 0.5),
                (6.9, S.boom(0.8), 0.8), (6.95, S.riser(0.5), 0.4)]


SCENES = [Titulo(), Myra(), Dote(), Carnicero(), Resucita(), Robo(), Bari(), Repartidor(), Desfase()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
