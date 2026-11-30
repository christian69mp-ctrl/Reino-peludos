"""Cierre · caganer, Tió y CTA (51 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, dance, laugh, pose, reach, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b99_cierre.mp3"
OUT = "salida/bloque99.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


class Regalo(Scene):
    """«Y antes de irme, un regalo... mira lo que tenemos aquí.»"""
    t0, t1, trans = 0.0, 6.4, "open"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.0:
            p = self.B.copy(expr="feliz", hand_l="abierta", hand_r="abierta")
            jj = world_joints(p)
            p = reach(p, "l", (jj["hip"][0] - 70, jj["hip"][1] - 160))
            return reach(p, "r", (jj["hip"][0] + 70, jj["hip"][1] - 160)), ARM_L + ARM_R
        return pose("presentar", self.B, expr="picaro", look_x=0.8), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        if lt < 2.0:
            jj = world_joints(jp)
            P.gift(ctx, jj["hip"][0], jj["hip"][1] - 190, 2.0)
        else:
            u = win(lt, 2.0, 2.6)
            P.gift(ctx, 1150, lerp(670, 820, u), 2.0)
            ctx.save(); ctx.translate(1150 + u * 120, 600 - u * 200); ctx.rotate(u * 1.5)
            ctx.rectangle(-62, -15, 124, 30); ctx.set_source_rgb(0.2, 0.5, 0.85); ctx.fill(); ctx.restore()
            P.sparks(ctx, 1150, 700, win(lt, 2.0, 2.6), 14, 3, GOLD, 200)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN REGALO", 960, 170, win(lt, 0.2, 0.6) * (lt < 2.0), 90, GOLD, 12, -3)
        pop_text(ctx, "MIRA LO QUE TENEMOS AQUÍ", 960, 170, win(lt, 4.0, 4.4), 76, (1, 1, 1), 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (2.0, S.whoosh(0.3), 0.5), (2.1, S.pop(900, 1800), 0.7), (2.2, S.clink(2800), 0.5)]


class Caganer(Scene):
    """«En Cataluña... un muñequito llamado caganer... al lado del Niño Jesús.»"""
    t0, t1, trans = 6.4, 16.4, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.0:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 6.0:
            return pose("shh", self.B), ()
        return laugh(self.B, lt), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        ctx.rectangle(800, 700, 1050, 200); ctx.set_source_rgb(0.62, 0.48, 0.30); ctx.fill()     # belén
        ctx.move_to(1050, 700); ctx.line_to(1250, 450); ctx.line_to(1450, 700); ctx.close_path()
        ctx.set_source_rgb(0.50, 0.32, 0.18); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11)
        ctx.set_line_width(4); ctx.stroke()
        glow(ctx, 1250, 400, 80, GOLD, 0.5)
        ctx.rectangle(1200, 640, 100, 40); ctx.set_source_rgb(0.85, 0.7, 0.4); ctx.fill()      # cuna
        ctx.arc(1250, 630, 18, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        P.halo(ctx, 1250, 600, 26, lt, 0.9)
        for x in (1100, 1400):
            draw_extra(ctx, Pose(x=x, ground=700, scale=0.8, facing=1 if x < 1250 else -1, expr="feliz"), "basico")
        u = back(win(lt, 1.8, 2.4))
        if u > 0:
            P.caganer(ctx, 1680, 700, 1.6 * u, 1.0)

    def ui(self, ctx, lt, jp):
        chip(ctx, "CATALUÑA", "el «caganer» del belén", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "AL LADO DEL NIÑO JESÚS", 1250, 980, win(lt, 6.2, 6.6), 64, GOLD, 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (1.8, S.pop(600, 1400), 0.6), (4.0, S.pop(900, 400), 0.4)] + \
            [(6.1 + k * 0.25, S.pop(500, 300, 0.05), 0.3) for k in range(8)]


class Tio(Scene):
    """«El Tió: un tronco con cara... lo golpean con palos para que cague regalos.»"""
    t0, t1, trans = 16.4, 27.0, "zoom"
    B = Pose(x=360, ground=900, scale=1.7)
    TX = 1200

    def kid(self, lt, k):
        p = Pose(x=950 + k * 520, ground=900, scale=1.3, facing=1 if k == 0 else -1, expr="feliz")
        if lt < 6.0:
            return reach(p, "r" if k == 0 else "l", (self.TX + 60, 760)).copy(hand_r="abierta", hand_l="abierta")
        hit = abs(math.sin((lt - 6.0) * 5 + k))
        tgt = (self.TX + (-60 if k == 0 else 120), 660 + 120 * hit)
        return reach(p, "r" if k == 0 else "l", tgt).copy(hand_r="puno", hand_l="puno", expr="gritando")

    def jager(self, lt):
        if lt < 6.0:
            return pose("explicar", self.B, expr="hablando", look_x=1), ()
        return pose("celebrar", self.B, expr="feliz").copy(hip_lift=hop(lt % 0.8, 0, 30, 0.8)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.3)
        P.fireplace(ctx, 1720, 900, lt, 360)

    def mid(self, ctx, lt, jp):
        sq = 1 - 0.08 * abs(math.sin((lt - 6.0) * 5)) if lt > 6 else 1
        P.tio(ctx, self.TX, 900, 1.0, 1.0, sq)
        for k in range(2):
            kp = self.kid(lt, k)
            draw_extra(ctx, kp, "basico")
            if lt > 6.0:
                x, y, a = P.hand_frame(world_joints(kp), "r" if k == 0 else "l")
                P.stick(ctx, x, y, a, 1.0)
            if lt > 6.0:
                P.notes(ctx, 950 + k * 520, 520, lt, 2, k)
        if lt > 7.5:                                         # regalos y turrón saliendo
            for i in range(4):
                u = win(lt, 7.5 + i * 0.6, 8.2 + i * 0.6)
                if u > 0:
                    x = lerp(self.TX - 170, self.TX - 380 - i * 60, u)
                    y = lerp(800, 880, u) - math.sin(math.pi * u) * 120
                    if i % 2:
                        P.turron(ctx, x, y, 1.2, u * 4)
                    else:
                        P.gift(ctx, x, y - 10, 1.0, ((0.86, 0.16, 0.18), (0.2, 0.5, 0.85))[i // 2])

    def ui(self, ctx, lt, jp):
        chip(ctx, "EL TIÓ", "un tronco con cara (y con manta)", 60, 60, win(lt, 0.2, 0.9), 660)
        pop_text(ctx, "¡CAGA TIÓ!", 1200, 300, win(lt, 6.1, 6.5), 100, GOLD, 12, -4)

    def sfx(self):
        hits = [(6.0 + k * 0.63, S.stamp_hit(), 0.45) for k in range(7)]
        return hits + [(0.2, S.pop(), 0.5)] + [(7.5 + i * 0.6, S.pop(600, 1200), 0.5) for i in range(4)]


class Felices(Scene):
    """«De todas las tradiciones... la nuestra es pegarle a un tronco... Y somos felices.»"""
    t0, t1, trans = 27.0, 35.3, "whip"
    B = Pose(x=960, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 6.8:
            return pose("encogerse", self.B, expr="picaro"), ()
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, 0, 1, show_meter=False)

    def mid(self, ctx, lt, jp):
        items = [(250, "gato"), (560, "krampus"), (1380, "renos"), (1680, "tio")]
        for i, (x, kind) in enumerate(items):
            u = back(win(lt, 0.3 + i * 0.3, 0.8 + i * 0.3))
            if u <= 0:
                continue
            ctx.save(); ctx.translate(x, 900); ctx.scale(u * 0.62, u * 0.62)
            if kind == "gato":
                F.yule_cat(ctx, 0, 300, 0.7, 1.0, lt)
            elif kind == "krampus":
                draw_extra(ctx, Pose(x=0, ground=0, scale=1.6, expr="enfadado"), "krampus", tongue=0.5)
            elif kind == "renos":
                P.reindeer_toon(ctx, -100, 0, 1.0, 1, True, True, lt=lt, expr="feliz")
            else:
                P.tio(ctx, -50, 0, 1.0, 1.0)
            ctx.restore()
        if lt > 3.5:
            glow(ctx, 1680, 830, 220, GOLD, 0.4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LA NUESTRA:", 960, 170, win(lt, 3.5, 3.9) * (lt < 6.8), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "Y SOMOS FELICES", 960, 170, win(lt, 6.9, 7.3), 96, GOLD, 12, -3)

    def sfx(self):
        return [(0.3 + i * 0.3, S.pop(), 0.5) for i in range(4)] + [(3.5, S.pop(400, 900), 0.5), (6.9, S.clink(2800), 0.6)]


class CTA(Scene):
    """«Dale a like... Suscríbete... cuéntame en comentarios... Yo soy Jager... estrena calcetines. Por si el gato.»"""
    t0, t1, trans = 35.3, 52.0, "flash"
    B = Pose(x=560, ground=900, scale=2.0)
    LIKE = (1250, 420)
    SUB = (1250, 600)
    tr_out = Trayecto([(13.0, 560), (16.0, 2200)])

    def jager(self, lt):
        if lt < 1.4:
            return pose("senalar", self.B, expr="feliz"), ()
        if lt < 2.0:
            return reach(self.B.copy(expr="feliz", hand_r="dedo"), "r", self.LIKE), ARM_R
        if lt < 4.3:
            return pose("pulgar_arriba", self.B, expr="guino"), ()
        if lt < 5.0:
            return reach(self.B.copy(expr="feliz", hand_r="dedo"), "r", self.SUB), ARM_R
        if lt < 11.4:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 12.6:
            return pose("senalarse", self.B), ()
        if lt < 13.0:
            return self.B.copy(facing=2), ()
        p = self.tr_out.pose(lt, self.B.copy(expr="picaro"))
        return p.copy(facing=2) if not self.tr_out.at(lt, 2.0)[1] else p, ()

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)
        if lt > 15.0:
            F.yule_cat(ctx, 1500, 1000 - 400 * ease_out(win(lt, 15.0, 15.8)), 0.6, 1.0, lt, 0, 1)

    def mid(self, ctx, lt, jp):
        P.like_button(ctx, *self.LIKE, win(lt, 0.3, 0.8) * (lt < 11.4), 1.0 if 1.8 < lt < 11.4 else 0)
        P.sub_button(ctx, *self.SUB, win(lt, 4.0, 4.5) * (lt < 11.4), 1.0 if lt > 4.8 else 0)
        P.comment_bubble(ctx, 1300, 820, win(lt, 7.8, 8.3) * (lt < 11.4), "¡No sabía lo del gato!")

    def ui(self, ctx, lt, jp):
        if 0.6 < lt < 4.3:
            pop_text(ctx, "QUE KRAMPUS VIGILA", 1250, 200, win(lt, 1.0, 1.4), 64, RED, 10, -3)
        pop_text(ctx, "YO SOY JAGER", 960, 160, win(lt, 11.4, 11.8) * (lt < 14.5), 100, GOLD, 12, -3)
        pop_text(ctx, "ESTRENA CALCETINES", 960, 980, win(lt, 12.6, 13.0) * (lt < 15.0), 84, (1, 1, 1), 12, -2)
        pop_text(ctx, "POR SI EL GATO.", 960, 980, win(lt, 15.2, 15.5), 96, RED, 12, -3)
        if lt > 16.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 16.0, 16.6)); ctx.paint()

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (1.8, S.pop(900, 1600), 0.8), (4.0, S.pop(), 0.5), (4.8, S.clink(2400), 0.6),
                (7.8, S.pop(700, 1300), 0.5), (11.4, S.riser(0.5), 0.4), (12.6, S.pop(), 0.5),
                (15.0, S.cat_growl(1.2), 0.8), (15.2, S.boom(1.2), 0.8)]


SCENES = [Regalo(), Caganer(), Tio(), Felices(), CTA()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
