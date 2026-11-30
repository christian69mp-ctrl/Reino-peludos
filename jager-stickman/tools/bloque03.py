"""Bloque nº 3 · La Navidad estuvo prohibida (60 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, pose, reach, run, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, coin, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b03.mp3"
OUT = "salida/bloque03.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


class Titulo(Scene):
    t0, t1, trans = 0.0, 3.4, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("sorpresa" if lt > 1.2 else "senalar", self.B, expr="flipando" if lt > 1.2 else "picaro"), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1300, 900, lt, 0, 0, bulbs=1.0)
        if lt > 1.2:
            ctx.set_source_rgba(0.1, 0.1, 0.11, 0.5 * win(lt, 1.2, 1.6)); ctx.rectangle(1000, 300, 600, 620); ctx.fill()

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 10 * win(lt, 1.2, 1.3) * (1 - win(lt, 1.3, 1.8)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 3", 960, 170, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        stamp(ctx, "PROHIBIDA", 1300, 560, win(lt, 1.2, 1.8), 130, RED, -8, "la Navidad")

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.2, S.stamp_hit(), 1.0), (1.25, S.boom(0.8), 0.6)]


class Parlamento(Scene):
    """«En 1647, el Parlamento inglés... abolió oficialmente la Navidad...»"""
    t0, t1, trans = 3.4, 11.0, "whip"
    B = Pose(x=1650, ground=900, scale=1.7)

    def speaker(self, lt):
        p = Pose(x=900, ground=900, scale=2.0, facing=1, expr="enfadado")
        strike = abs(math.sin(lt * 3)) if lt > 5.0 else 1
        return reach(p, "r", (1120, 600 - 120 * strike), bend=-1).copy(hand_r="puno")

    def jager(self, lt):
        return pose("miedo" if lt > 5.2 else "explicar", self.B, expr="asustado" if lt > 5.2 else "hablando", look_x=-1), ()

    def bg(self, ctx, lt):
        F.parlamento(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(6):
            p = Pose(x=150 + k * 110, ground=720, scale=1.1, facing=1, expr="enfadado")
            draw_extra(ctx, pose("jarras" if (k + int(lt * 2)) % 3 else "senalar", p), "puritano")
        ctx.rectangle(1050, 600, 220, 300); ctx.set_source_rgb(0.40, 0.24, 0.12); ctx.fill()
        sp = self.speaker(lt)
        draw_extra(ctx, sp, "puritano")
        x, y, a = P.hand_frame(world_joints(sp), "r")
        P.gavel(ctx, x, y, -60 + 70 * abs(math.sin(lt * 3)) if lt > 5 else -40, 1.4)

    def cam(self, lt):
        hits = sum(win(lt, 5.0 + k * 1.05, 5.05 + k * 1.05) * (1 - win(lt, 5.05 + k * 1.05, 5.4 + k * 1.05)) for k in range(3))
        return 960, 540, 1.0, shake_offset(lt, 8 * hits)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1647 · PARLAMENTO INGLÉS", "dominado por los puritanos", 60, 60, win(lt, 0.2, 0.9), 720)
        stamp(ctx, "ABOLIDA", 1150, 330, win(lt, 5.1, 5.6), 100, RED, -6)

    def sfx(self):
        return [(0.2, S.pop(), 0.5)] + [(5.0 + k * 1.05, S.stamp_hit(), 0.8) for k in range(3)]


class Motivo(Scene):
    """«¿El motivo? Una excusa para el exceso, y no veían en la Biblia ninguna base...»"""
    t0, t1, trans = 11.0, 17.4, "whip_left"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 0.9:
            return pose("pensando", self.B), ()
        if lt < 3.0:
            return pose("explicar", self.B, expr="hablando"), ()
        p = self.B.copy(expr="pensativo", hand_r="puno", look_x=1)
        return reach(p, "r", (900, 560)), ARM_R

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1650, ground=900, scale=1.9, facing=-1, expr="enfadado")
        draw_extra(ctx, pose("jarras", p), "puritano")
        if lt > 3.0:
            P.bible(ctx, 1220, 520, 1.0 * back(win(lt, 3.0, 3.4)), ease(win(lt, 3.2, 3.6)), lt)
            text_center(ctx, "25 DIC: ???", 1320, 520, 34, RED, "Inter Display", alpha=win(lt, 4.5, 4.9))

    def front(self, ctx, lt, jp):
        if lt > 3.0:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.magnifier(ctx, x, y, 1.6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿EL MOTIVO?", 960, 170, win(lt, 0.05, 0.4) * (lt < 1.0), 90, GOLD, 12, -3)
        pop_text(ctx, "«EXCESO»", 960, 170, win(lt, 1.1, 1.5) * (lt < 3.0), 90, RED, 12, -3)

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (1.1, S.stamp_hit(), 0.6), (3.0, S.whoosh(0.4, False), 0.5), (4.5, S.pop(400, 900), 0.5)]


class Liarla(Scene):
    """«¿Y la gente qué hizo? Lo que haría cualquiera: liarla. Disturbios en Canterbury... acebo...»"""
    t0, t1, trans = 17.4, 29.2, "zoom"
    B = Pose(x=900, ground=930, scale=1.6)

    def jager(self, lt):
        if lt < 3.0:
            return pose("encogerse", self.B, expr="picaro"), ()
        if lt < 7.2:
            return pose("celebrar", self.B).copy(hip_lift=hop(lt % 0.8, 0, 40, 0.8)), ()
        p = self.B.copy(expr="chulo", hand_r="puno")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 60, jj["head"][1] - 110)), ARM_R

    def bg(self, ctx, lt):
        F.canterbury(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        if lt < 3.0:
            return
        for k in range(7):
            x = 200 + k * 230
            if abs(x - 900) < 120:
                continue
            p = Pose(x=x, ground=930, scale=1.45, facing=1 if x < 900 else -1, expr="gritando")
            p = pose("celebrar" if (k + int(lt * 2)) % 2 else "senalar_arriba", p).copy(hip_lift=hop((lt + k * 0.2) % 0.8, 0, 30, 0.8))
            draw_extra(ctx, p, "basico")
            x2, y2, _ = P.hand_frame(world_joints(p), "r")
            if k % 2:
                P.holly(ctx, x2, y2 - 20, 1.1)
            else:
                P.torch(ctx, x2, y2 - 100, lt, 0.8, k)

    def front(self, ctx, lt, jp):
        if lt > 7.2:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.holly(ctx, x, y - 25, 1.6)
            glow(ctx, x, y - 25, 90, GOLD, 0.3)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 3 * (lt > 3.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LIARLA.", 960, 170, win(lt, 3.0, 3.4), 120, RED, 14, -5)
        chip(ctx, "CANTERBURY, 1647", "disturbios por la Navidad", 60, 60, win(lt, 4.2, 4.9), 680)
        pop_text(ctx, "¡QUEREMOS ACEBO!", 960, 320, win(lt, 7.3, 7.7), 80, GOLD, 12, -3)

    def sfx(self):
        crowd = [(3.0 + k * 0.4, S.pop(300 + (k * 53) % 400, 200, 0.08), 0.35) for k in range(20)]
        return crowd + [(3.0, S.boom(0.9), 0.8), (4.2, S.pop(), 0.5), (7.3, S.clink(2900), 0.5)]


class Restauracion(Scene):
    """«La Navidad no volvió oficialmente hasta la restauración de la monarquía, en 1660.»"""
    t0, t1, trans = 29.2, 35.1, "flash"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("celebrar" if lt > 3.0 else "explicar", self.B, expr="feliz" if lt > 3 else "hablando").copy(
            hip_lift=hop(lt, 3.1, 60)), ()

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        k = Pose(x=1300, ground=900, scale=2.0, expr="feliz")
        draw_extra(ctx, pose("saludo_doble", k), "basico")
        h = world_joints(k)["head"]
        y = lerp(h[1] - 500, h[1] - 75, ease_out(win(lt, 0.8, 1.6)))
        ctx.move_to(h[0] - 60, y + 30); ctx.line_to(h[0] - 70, y - 30); ctx.line_to(h[0] - 30, y)
        ctx.line_to(h[0], y - 40); ctx.line_to(h[0] + 30, y); ctx.line_to(h[0] + 70, y - 30); ctx.line_to(h[0] + 60, y + 30)
        ctx.close_path(); ctx.set_source_rgb(0.98, 0.78, 0.2); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()
        if lt > 3.0:
            P.candle_tree(ctx, 1700, 900, lt, 0, 0, bulbs=1.0)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1660", "vuelve la monarquía... y la Navidad", 60, 60, win(lt, 0.3, 1.0), 700)
        pop_text(ctx, "¡HA VUELTO!", 960, 170, win(lt, 3.1, 3.5), 100, GOLD, 12, -3)

    def sfx(self):
        return [(0.8, S.whoosh(0.5, False), 0.5), (1.5, S.clink(2600), 0.6), (3.1, S.riser(0.4), 0.4),
                (3.2, S.boom(0.7), 0.6)]


class Massachusetts(Scene):
    """«Al otro lado del océano... 1659... cinco chelines... hasta 1681. Veintidós años...»"""
    t0, t1, trans = 35.1, 51.5, "whip"
    B = Pose(x=700, ground=860, scale=1.8)

    def puritan(self, lt):
        p = Pose(x=1500, ground=860, scale=1.75, facing=-1, expr="enfadado")
        if 5.0 < lt < 7.0:
            return reach(p, "l", (1180, 600)).copy(hand_l="abierta")
        return pose("jarras", p)

    def jager(self, lt):
        if lt < 2.5:
            return pose("senalar", self.B, expr="hablando"), ()
        if lt < 5.0:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 7.0:
            hand = world_joints(self.puritan(lt))["hand_l"]
            return reach(self.B.copy(expr="triste", hand_r="abierta", look_x=1), "r", (hand[0] - 40, hand[1] - 10)), ARM_R
        return pose("triste" if lt < 12.2 else "encogerse", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        if lt < 2.5:
            F.puerto(ctx, lt)
        else:
            F.boston(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 2.5:
            P.ship_big(ctx, lerp(-200, 1400, ease(win(lt, 0, 2.5))), 640, 1.2, lt)
            return
        draw_extra(ctx, self.puritan(lt), "puritano")
        F.scroll(ctx, 1050, 90, win(lt, 2.6, 3.4), lt,
                 [("Prohibido celebrar", 34, (0.1, 0.1, 0.11)), ("la Navidad", 34, (0.1, 0.1, 0.11)),
                  ("Multa: 5 chelines", 38, RED), ("Massachusetts, 1659", 26, (0.35, 0.3, 0.25))], "LEY", 470, 340)

    def front(self, ctx, lt, jp):
        if 5.4 < lt < 6.3:
            jj = world_joints(jp)
            for k in range(5):
                u = win(lt, 5.4 + k * 0.1, 5.9 + k * 0.1)
                if 0 < u < 1:
                    hx, hy = jj["hand_r"]
                    coin(ctx, lerp(hx, hx + 80, u), hy - 20 - math.sin(math.pi * u) * 60, 13, lt * 10 + k)

    def fg(self, ctx, lt):
        if lt > 2.5:
            F.boston_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "AL OTRO LADO DEL OCÉANO", "colonia de Massachusetts", 60, 60, win(lt, 0.2, 0.9), 720)
        if lt > 9.0:
            y = 1659 + int(22 * ease(win(lt, 9.1, 11.9)))
            text_center(ctx, str(y), 960, 980, 90, (1, 1, 1), "Inter Display", outline=12)
        stamp(ctx, "22 AÑOS", 1100, 760, win(lt, 12.3, 12.9), 90, RED, -6, "sin «feliz Navidad»")

    def sfx(self):
        return [(0.0, S.whoosh(0.8), 0.4), (2.6, S.whoosh(0.5, False), 0.5), (5.4, S.coins(5), 0.7)] + \
            [(9.1 + k * 0.13, S.tick(), 0.4) for k in range(22)] + [(12.3, S.stamp_hit(), 0.9)]


class Respeto(Scene):
    """«Ahora, el número dos. Y aquí te pido un segundo de respeto...»"""
    t0, t1, trans = 51.5, 60.2, "flash"
    B = Pose(x=960, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 2.0:
            return pose("explicar", self.B, expr="hablando"), ()
        p = self.B.copy(expr="triste", look_y=0.6, hand_r="abierta")
        jj = world_joints(p)
        return reach(p, "r", (jj["neck"][0] - 5, jj["neck"][1] + 40)), ARM_R

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.0)
        F.spotlight(ctx, 960, -40, 960, 900, 220, 0.25 * win(lt, 2.0, 3.0))

    def mid(self, ctx, lt, jp):
        if lt > 2.0:
            ctx.rectangle(1490, 760, 20, 140); ctx.set_source_rgb(0.98, 0.96, 0.85); ctx.fill()
            P.flame(ctx, 1500, 760, 40, lt, 1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 2", 960, 170, win(lt, 0.1, 0.5) * (lt < 2.2), 140, GOLD, 12, -4)
        vignette(ctx, 1920, 1080, 0.4 + 0.5 * win(lt, 2.0, 8.5))
        if lt > 8.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 8.2, 8.7)); ctx.paint()

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.0, S.drone(6.5, 49), 1.0)]


SCENES = [Titulo(), Parlamento(), Motivo(), Liarla(), Restauracion(), Massachusetts(), Respeto()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
