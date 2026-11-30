"""Bloque nº 9 · Los renos de Papá Noel son chicas (52 s)."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, clap, mix_pose, pose, reach, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, Snow, back, chip, ease, ease_out, flash, glow, lerp,  # noqa: E402
                      pop_text, shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b09.mp3"
OUT = "salida/bloque09.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
PINK = (0.95, 0.35, 0.6)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def nose_of(x, ground, s, facing):
    return x + 210 * s * facing, ground - 275 * s


def neck_of(x, ground, s, facing):
    return x + 125 * s * facing, ground - 165 * s


def confetti(ctx, lt, t0, n=60, seed=3):
    if lt < t0:
        return
    r = random.Random(seed)
    for _ in range(n):
        x0, v, ph = r.uniform(0, 1920), r.uniform(200, 420), r.uniform(0, 6)
        y = -40 + (lt - t0) * v
        if y > 1100:
            continue
        x = x0 + math.sin(lt * 3 + ph) * 30
        ctx.save(); ctx.translate(x, y); ctx.rotate(lt * 4 + ph)
        ctx.rectangle(-8, -4, 16, 8)
        ctx.set_source_rgb(*((0.95, 0.3, 0.4), GOLD, (0.3, 0.7, 1), (0.4, 0.85, 0.5))[int(ph * 10) % 4])
        ctx.fill(); ctx.restore()


# -----------------------------------------------------------------------------
class Titulo(Scene):
    t0, t1, trans = 0.0, 3.9, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 2.6:
            return pose("senalar", self.B, expr="picaro"), ()
        return pose("sorpresa", self.B).copy(hip_lift=hop(lt, 2.6, 40)), ()

    def bg(self, ctx, lt):
        F.noche_renos(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.reindeer_toon(ctx, 1380, 905, 1.25, -1, True, lt > 2.6, lt=lt,
                        expr="feliz" if lt > 2.6 else "neutral")
        P.sparks(ctx, 1150, 520, win(lt, 2.6, 3.1), 12, 2, PINK, 160)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 9", 960, 180, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "LOS RENOS DE PAPÁ NOEL", 1300, 330, win(lt, 1.3, 1.8), 72, (1, 1, 1), 10, -2)
        pop_text(ctx, "¡SON CHICAS!", 1350, 980, win(lt, 2.6, 3.0), 100, PINK, 12, -4)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.3, S.pop(), 0.6), (2.6, S.pop(900, 1800), 0.7),
                (2.65, S.clink(3000), 0.4)]


class Cornamenta(Scene):
    """Los machos pierden la cornamenta... las hembras la mantienen."""
    t0, t1, trans = 3.9, 14.13, "whip"
    B = Pose(x=1050, ground=900, scale=1.8)
    MALE = (520, 905, 1.0, 1)
    FEMALE = (1560, 905, 1.0, -1)
    tr = Trayecto([(2.3, 1050), (2.95, 820), (6.3, 820), (7.2, 1180)])
    CATCH = 3.15

    def winter(self, lt):
        return ease(win(lt, 5.0, 8.5))

    def antler_fall(self, lt, side):
        """Posición de cada cuerna al caer de la cabeza del macho."""
        x, g, s, f = self.MALE
        hx, hy = x + 128 * s + side * 12, g - 305 * s
        u = win(lt, 2.5 + (0.1 if side > 0 else 0), 3.2 + (0.25 if side > 0 else 0))
        if side < 0:                                        # esta la caza Jager
            tx, ty = 760, 520
        else:
            tx, ty = x + 260, g - 15
        return lerp(hx, tx, u), lerp(hy, ty, u * u) - math.sin(math.pi * u) * 90, u

    def jager(self, lt):
        x, moving, *_ = self.tr.at(lt, self.B.scale)
        if moving:
            return self.tr.pose(lt, self.B.copy(expr="hablando")), ()
        if lt < 2.3:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < self.CATCH:                                # estira la mano para cazar la cuerna
            ax, ay, _ = self.antler_fall(lt, -1)
            return reach(self.B.copy(x=820, expr="sorprendido", hand_l="abierta"), "l", (ax, ay)), ARM_L
        if lt < 6.3:                                       # la sostiene, extrañado
            p = self.B.copy(x=820, expr="pensativo", hand_l="puno", look_x=-0.6)
            jj = world_joints(p)
            return reach(p, "l", (jj["head"][0] - 110, jj["head"][1] + 40)), ARM_L
        return pose("presentar", self.B.copy(x=1180), expr="feliz", look_x=0.8), ()

    def bg(self, ctx, lt):
        F.bosque_nevado(ctx, lt, self.winter(lt))

    def mid(self, ctx, lt, jp):
        x, g, s, f = self.MALE
        P.reindeer_toon(ctx, x, g, s, f, lt < 2.5, lt=lt, expr="neutral")
        x2, g2, s2, f2 = self.FEMALE
        P.reindeer_toon(ctx, x2, g2, s2, f2, True, True, lt=lt, expr="feliz" if lt > 6.3 else "neutral")
        ax, ay, u = self.antler_fall(lt, 1)
        if lt > 2.5:
            P.antler(ctx, ax, ay, 0.85, 1)

    def front(self, ctx, lt, jp):
        if lt > 2.5:
            if lt < self.CATCH:
                ax, ay, _ = self.antler_fall(lt, -1)
            elif lt < 6.3:
                ax, ay = world_joints(jp)["hand_l"]
            else:                                          # la deja en el suelo
                ax, ay = 760, 890
            P.antler(ctx, ax, ay, 0.85, -1)
        P.sparks(ctx, 1560 - 128, 905 - 300, win(lt, 6.5, 7.1), 10, 4, GOLD, 120)

    def fg(self, ctx, lt):
        F.bosque_fg(ctx, lt, self.winter(lt))

    def ui(self, ctx, lt, jp):
        chip(ctx, "FINAL DEL OTOÑO" if lt < 5.0 else "INVIERNO", "después de la época de celo" if lt < 5 else
             "todo el invierno", 60, 60, win(lt, 0.2, 0.9), 640)
        pop_text(ctx, "MACHO", 520, 420, win(lt, 0.6, 1.0), 64, (1, 1, 1), 10, -4)
        pop_text(ctx, "¡CLONK!", 820, 760, win(lt, 3.45, 3.8) * (lt < 5), 70, GOLD, 10, 6)
        pop_text(ctx, "HEMBRA", 1560, 420, win(lt, 6.5, 6.9), 64, PINK, 10, 4)
        pop_text(ctx, "¡LOS MANTIENE!", 1420, 980, win(lt, 7.6, 8.0), 70, PINK, 10, -3)

    def sfx(self):
        return [(0.6, S.pop(), 0.5), (2.5, S.whoosh(0.4, False), 0.5), (3.15, S.pop(400, 900, 0.1), 0.7),
                (3.45, S.stamp_hit(), 0.7), (6.5, S.clink(2800), 0.5), (6.55, S.pop(900, 1600), 0.5),
                (7.6, S.pop(), 0.5)]


class Trineo(Scene):
    """«Si el 24 ves a un reno con cuernos impresionantes... es una chica»"""
    t0, t1, trans = 14.13, 22.5, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def sleigh_pos(self, lt):
        u = ease(win(lt, 0.4, 6.4))
        x = lerp(-900, 950, u)
        return x, 360 + math.sin(lt * 2) * 30

    def jager(self, lt):
        sx, sy = self.sleigh_pos(lt)
        p = self.B.copy(expr="hablando" if lt < 6.5 else "flipando", hand_r="dedo", look_y=-0.9,
                        look_x=0.6)
        if lt > 6.5:
            p = p.copy(hip_lift=hop(lt, 6.5, 40))
        return reach(p, "r", (min(sx + 400, 1400), sy + 60)), ARM_R

    def bg(self, ctx, lt):
        F.noche_renos(ctx, lt)

    def mid(self, ctx, lt, jp):
        sx, sy = self.sleigh_pos(lt)
        girls = lt > 6.5
        for k in range(3):
            rx = sx + 360 + k * 270
            ctx.move_to(sx + 150, sy + 20); ctx.line_to(rx + 120 * 0.7, sy - 150 * 0.7 + 120)
            ctx.set_source_rgb(0.5, 0.3, 0.15); ctx.set_line_width(4); ctx.stroke()
            P.reindeer_toon(ctx, rx, sy + 120, 0.7, 1, True, girls, flying=True, lt=lt + k,
                            expr="feliz" if girls else "neutral")
            if girls:
                P.sparks(ctx, rx + 90, sy - 100, win(lt, 6.5 + k * 0.1, 7.0 + k * 0.1), 8, k, PINK, 90)
        P.sleigh(ctx, sx, sy, 0.9, lt)
        for k in range(8):                                 # estela de estrellas
            u = (lt * 2 + k / 8) % 1
            glow(ctx, sx - 180 - u * 300, sy + 60 + math.sin(u * 9) * 20, 14, GOLD, 0.8 * (1 - u))

    def ui(self, ctx, lt, jp):
        chip(ctx, "24 DE DICIEMBRE", "reparto de regalos", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "CUERNOS IMPRESIONANTES", 1250, 820, win(lt, 2.8, 3.3) * (lt < 6.4), 60, (1, 1, 1), 10, -3)
        pop_text(ctx, "¡SON CHICAS!", 1250, 820, win(lt, 6.55, 7.0), 100, PINK, 12, -4)

    def sfx(self):
        bells = [(0.4 + k * 0.5, S.clink(2400 + (k % 3) * 300, 0.3), 0.35) for k in range(13)]
        return bells + [(2.8, S.pop(), 0.5), (6.55, S.pop(900, 1800), 0.7), (6.6, S.clink(3200), 0.4)]


class Podio(Scene):
    """«El equipo de reparto más eficiente... nadie se lo ha reconocido en 200 años»"""
    t0, t1, trans = 22.5, 29.4, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)
    PX = 1250
    SPOTS = [(1250 - 220, 900 - 160), (1250, 900 - 240), (1250 + 220, 900 - 120)]
    MEDAL_T = [1.0, 1.8, 2.6]
    tr = Trayecto([(0.3, 420), (0.95, 760)])

    def jager(self, lt):
        if lt < 0.95:
            return self.tr.pose(lt, self.B.copy(expr="hablando")), ()
        for i, t in enumerate(self.MEDAL_T):
            if t - 0.3 < lt < t + 0.25:                    # cuelga una medalla
                x, g = self.SPOTS[i]
                nx, ny = neck_of(x, g, 0.55, -1)
                return reach(self.B.copy(x=760, expr="feliz", hand_r="puno"), "r", (nx, ny)), ARM_R
        if lt > 4.3:
            return clap(self.B.copy(x=760), lt), ()
        return pose("presentar", self.B.copy(x=760), expr="hablando", look_x=0.8), ()

    def bg(self, ctx, lt):
        F.escenario_rojo(ctx, lt)
        P.podium(ctx, self.PX, 900)

    def mid(self, ctx, lt, jp):
        for i, (x, g) in enumerate(self.SPOTS):
            P.reindeer_toon(ctx, x, g, 0.55, -1, True, True, lt=lt + i, expr="feliz",
                            medal=lt > self.MEDAL_T[i])
        if lt > 3.3:
            P.trophy(ctx, self.PX, 900 - 240 - 200 - 30 * back(win(lt, 3.3, 3.8)), 1.0)

    def fg(self, ctx, lt):
        confetti(ctx, lt, 3.2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EMPLEADAS DEL SIGLO", 1250, 140, win(lt, 0.4, 0.9), 76, GOLD, 12, -2)
        stamp(ctx, "200 AÑOS", 1640, 420, win(lt, 4.6, 5.2), 90, RED, 8, "sin un «gracias»")

    def sfx(self):
        return [(0.4, S.pop(), 0.6)] + [(t, S.clink(2600), 0.6) for t in self.MEDAL_T] + \
            [(3.2, S.riser(0.6), 0.4), (3.3, S.boom(0.7), 0.5), (4.6, S.stamp_hit(), 0.9)] + \
            [(4.4 + k * 0.2, S.pop(700, 500, 0.05), 0.3) for k in range(10)]


class Rudolph(Scene):
    """«¿Y Rudolph, el de la nariz roja? No viene de ninguna leyenda antigua.»"""
    t0, t1, trans = 29.4, 33.6, "whip"
    B = Pose(x=820, ground=900, scale=1.8)
    tr_r = Trayecto([(0.0, 2100), (0.9, 1320)])

    def rx(self, lt):
        return self.tr_r.at(lt, 1.0)[0]

    def jager(self, lt):
        if 1.0 < lt < 1.55:                                # ¡boop!
            nx, ny = nose_of(self.rx(lt), 905, 1.0, -1)
            return reach(self.B.copy(expr="feliz", hand_r="dedo"), "r", (nx, ny)), ARM_R
        if lt > 2.2:
            p = self.B.copy(expr="picaro", hand_l="dedo")
            jj = world_joints(p)
            wag = math.sin(lt * 16) * 25
            return reach(p, "l", (jj["head"][0] - 110 + wag, jj["head"][1] + 20)), ARM_L
        return pose("senalar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.4)

    def mid(self, ctx, lt, jp):
        x = self.rx(lt)
        moving = lt < 0.9
        glow_n = 1 + 2.5 * (1 - win(lt, 1.25, 1.9)) * (lt > 1.25)
        P.reindeer_toon(ctx, x, 905, 1.0, -1, True, False, True, phase=lt * 1.6 if moving else None,
                        lt=lt, expr="feliz", nose_glow=glow_n)
        if lt > 2.2:                                       # el libro de leyendas, sin Rudolph
            def page(c, px, py):
                P.santa_icon(c, px, py - 20, 0.7, "boceto")
                c.move_to(px - 70, py - 100); c.line_to(px + 70, py + 60)
                c.move_to(px + 70, py - 100); c.line_to(px - 70, py + 60)
                c.set_source_rgb(*RED); c.set_line_width(10); c.stroke()
            P.old_book(ctx, 1320, 330, 0.85 * back(win(lt, 2.2, 2.6)), ease(win(lt, 2.4, 2.8)), page)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡BOOP!", 1180, 480, win(lt, 1.25, 1.6) * (lt < 2.2), 90, RED, 12, 8)
        pop_text(ctx, "RUDOLPH", 1320, 980, win(lt, 0.4, 0.8) * (lt < 2.2), 80, (1, 1, 1), 10, -3)
        if lt > 2.6:
            pop_text(ctx, "NO ES UNA LEYENDA", 1320, 620, win(lt, 2.7, 3.1), 64, RED, 10, -4)

    def sfx(self):
        return [(0.1, S.whoosh(0.5), 0.5), (1.25, S.pop(1500, 2600, 0.08), 0.8), (1.3, S.clink(3500), 0.4),
                (2.2, S.whoosh(0.4, False), 0.5), (2.7, S.stamp_hit(), 0.6)]


class Almacenes(Scene):
    """«Lo inventó en 1939 un empleado de unos grandes almacenes de Chicago...»"""
    t0, t1, trans = 33.6, 42.3, "whip_left"
    B = Pose(x=1500, ground=930, scale=1.7)
    EMP_X = 760

    def emp(self, lt):
        p = Pose(x=self.EMP_X, ground=930, scale=1.7, facing=1, expr="neutral" if lt < 6 else "feliz")
        if lt < 5.8:
            k = lt * 4
            return reach(p, "r", (1010 + math.sin(k) * 50, 640 + math.cos(k * 1.4) * 30), bend=-1).copy(hand_r="dedo")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 80, jj["head"][1] - 80)).copy(hand_r="puno")

    def jager(self, lt):
        if lt < 5.8:
            return self.B.copy(look_x=-1, torso=-10, head=-6, expr="pensativo"), ()
        return pose("pulgar_arriba", self.B, expr="sonrisa", look_x=-0.6), ()

    def bg(self, ctx, lt):
        _sky = (0.75, 0.82, 0.92)
        ctx.set_source_rgb(*_sky); ctx.paint()
        P.store_front(ctx, 960, 930, lt)
        ctx.rectangle(0, 930, 1920, 150); ctx.set_source_rgb(0.55, 0.55, 0.58); ctx.fill()

    def mid(self, ctx, lt, jp):
        ctx.rectangle(900, 660, 300, 22); ctx.set_source_rgb(0.42, 0.27, 0.14); ctx.fill()
        for lx in (920, 1170):
            ctx.rectangle(lx, 680, 14, 250); ctx.fill()
        if lt > 2.5 and lt < 5.8:
            P.booklet(ctx, 1050, 625, -10, 1.0 * back(win(lt, 2.5, 2.9)))
        ep = self.emp(lt)
        draw_extra(ctx, ep, "empleado")
        if lt >= 5.8:
            x, y, a = P.hand_frame(world_joints(ep), "r")
            P.booklet(ctx, x, y - 50, 0, 1.3)
            glow(ctx, x, y - 50, 120, GOLD, 0.35)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1939 · CHICAGO", "un empleado de unos grandes almacenes", 60, 60, win(lt, 0.2, 0.9), 720)
        pop_text(ctx, "UN LIBRITO DE REGALO", 960, 170, win(lt, 6.0, 6.5), 76, GOLD, 12, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.6), (2.5, S.pop(800, 1400), 0.5), (6.0, S.riser(0.6), 0.4),
                (6.6, S.clink(2900), 0.5)] + [(0.5 + k * 0.4, S.tick(), 0.2) for k in range(12)]


class Marketing(Scene):
    """«Repartieron millones de copias... un reno de marketing.»"""
    t0, t1, trans = 42.3, 47.5, "glitch"
    B = Pose(x=520, ground=900, scale=1.8)
    tr_r = Trayecto([(1.0, -400), (3.5, 1250)])

    def jager(self, lt):
        p = self.B.copy(expr="flipando" if lt < 1.5 else "picaro", hand_r="abierta")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 120, jj["head"][1] - 70)), ARM_R

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)

    def mid(self, ctx, lt, jp):
        x, moving, *_ = self.tr_r.at(lt, 1.0)
        P.reindeer_toon(ctx, x, 905, 0.95, 1, True, False, True, phase=lt * 1.5 if moving else None,
                        lt=lt, expr="feliz")
        ctx.save(); ctx.translate(x - 20, 650)             # cartel publicitario
        ctx.rectangle(-150, -90, 300, 150); ctx.set_source_rgb(1, 0.95, 0.5); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
        text_center(ctx, "¡COMPRA!", 0, -15, 54, RED, "Inter Display")
        ctx.restore()

    def fg(self, ctx, lt):
        r = random.Random(9)
        for _ in range(45):
            x0, v, ph = r.uniform(0, 1920), r.uniform(250, 500), r.uniform(0, 6)
            y = -150 + ((lt * v + ph * 200) % 1300)
            P.booklet(ctx, x0 + math.sin(lt + ph) * 40, y, lt * 90 + ph * 60, 0.7)

    def front(self, ctx, lt, jp):
        x, y, a = P.hand_frame(world_joints(jp), "r")
        P.booklet(ctx, x, y - 40, 10, 1.1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MILLONES DE COPIAS", 960, 150, win(lt, 0.1, 0.5), 90, GOLD, 12, -2)
        stamp(ctx, "RENO DE MARKETING", 1150, 330, win(lt, 3.8, 4.4), 80, RED, -6)

    def sfx(self):
        return [(0.1, S.pop(), 0.6)] + [(0.2 + k * 0.15, S.pop(1200, 700, 0.04), 0.2) for k in range(20)] + \
            [(3.8, S.stamp_hit(), 0.9)]


class Velas(Scene):
    """«Y hablando de cosas que brillan... lo siguiente quemó casas de verdad.»"""
    t0, t1, trans = 47.5, 53.0, "flash"
    B = Pose(x=560, ground=900, scale=1.9)

    def burn(self, lt):
        return ease(win(lt, 2.6, 3.6))

    def jager(self, lt):
        if lt < 2.6:
            return pose("enamorado", self.B, expr="enamorado"), ()
        if lt < 3.4:
            return pose("sorpresa", self.B).copy(hip_lift=hop(lt, 2.7, 50)), ()
        return pose("miedo", self.B, look_x=1.0), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 1)
        glow(ctx, 1250, 520, 500, (1, 0.75, 0.35), 0.25 + 0.3 * self.burn(lt))

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1250, 900, lt, self.burn(lt))
        b = self.burn(lt)
        P.smoke(ctx, 1400, 620, lt, b)
        P.fire(ctx, 1400, 820, 300 * b + 1, 260, lt, b, 2)
        P.fire(ctx, 1300, 650, 220 * b + 1, 200, lt, max(0, b - 0.3) / 0.7, 5)

    def cam(self, lt):
        sh = 8 * win(lt, 2.6, 2.7) * (1 - win(lt, 2.7, 3.4)) + 3 * self.burn(lt)
        return 960, 540, 1.0 + 0.12 * ease(win(lt, 2.6, 5.5)), shake_offset(lt, sh, 7)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡FUEGO!", 960, 160, win(lt, 3.0, 3.4), 140, (1, 0.45, 0.1), 14, -6)
        vignette(ctx, 1920, 1080, 0.3 + 0.5 * win(lt, 3.5, 5.3), (0.25, 0.02, 0))
        if lt > 5.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.0, 5.4)); ctx.paint()

    def sfx(self):
        crackle = [(2.7 + k * 0.17, S.pop(300 + (k * 97) % 500, 150, 0.04), 0.35) for k in range(15)]
        return [(0.2, S.clink(3200), 0.3), (2.6, S.boom(1.2), 0.9), (2.65, S.whoosh(0.5), 0.6)] + crackle


SCENES = [Titulo(), Cornamenta(), Trineo(), Podio(), Rudolph(), Almacenes(), Marketing(), Velas()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
