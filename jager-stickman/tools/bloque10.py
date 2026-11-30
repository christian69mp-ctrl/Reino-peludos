"""Bloque nº 10 · Coca-Cola no inventó a Papá Noel (60 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, mix_pose, pose, reach, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, Snow, back, chip, coin, ease, ease_out, flash, heart,  # noqa: E402
                      lerp, pop_text, shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b10.mp3"
OUT = "salida/bloque10.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
ARMS = ARM_R + ARM_L


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


# -----------------------------------------------------------------------------
class Titulo(Scene):
    """«Número diez. Coca-Cola no inventó a Papá Noel.»"""
    t0, t1, trans = 0.0, 4.03, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 1.3:
            p = pose("presentar", self.B, expr="feliz", hand_l="bola")
            return p.copy(hip_lift=hop(lt, 0.1, 50, 0.35)), ()
        p = self.B.copy(expr="picaro", hand_l="dedo")         # «no, no, no» con el dedo
        jj = world_joints(p)
        wag = math.sin((lt - 1.3) * 16) * 30
        p = reach(p, "l", (jj["head"][0] - 120 + wag, jj["head"][1] + 10))
        p = reach(p, "r", (jj["hip"][0] + 90, jj["hip"][1] - 120))
        return p.copy(head=math.sin((lt - 1.3) * 12) * 8), ARMS

    def bg(self, ctx, lt):
        F.plato(ctx, lt, 0.0, 10, show_meter=False)

    def front(self, ctx, lt, jp):
        P.can_en_mano(ctx, world_joints(jp), "r", 1.2)

    def cam(self, lt):
        return 960, 540, lerp(1.25, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 10 * (1 - win(lt, 0.05, 0.4)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 10", 1350, 260, win(lt, 0.05, 0.5), 170, GOLD, 14, -6)
        pop_text(ctx, "COCA-COLA NO INVENTÓ", 1350, 560, win(lt, 1.4, 1.9), 76, (1, 1, 1), 10, -3)
        pop_text(ctx, "A PAPÁ NOEL", 1350, 660, win(lt, 1.7, 2.2), 96, RED, 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (0.1, S.stamp_hit(), 0.7), (1.4, S.pop(), 0.6), (1.7, S.pop(400, 1100), 0.6)]


class Mentira(Scene):
    """«Empezamos suave, que luego viene lo gordo... media mentira...»"""
    t0, t1, trans = 4.03, 16.43, "whip"
    B = Pose(x=1000, ground=900, scale=1.9)
    tr = Trayecto([(0.2, 520), (1.2, 1000), (2.8, 1000), (3.4, 760)])
    SANTA_X = 1330

    def santa(self, lt):
        p = Pose(x=self.SANTA_X, ground=900, scale=2.0, expr="feliz")
        bounce = hop(lt, 1.35, 30, 0.35) + hop(lt, 1.75, 18, 0.3)
        if lt < 2.8:
            p = pose("saludo", p).copy(hip_lift=bounce)
        elif lt < 7.3:                                   # posa con la lata en alto
            jj = world_joints(p)
            p = reach(p, "r", (jj["head"][0] + 110, jj["head"][1] - 40)).copy(hand_r="bola")
        elif lt < 10.4:
            p = pose("sorpresa", p, expr="sorprendido")
        else:
            p = pose("triste", p, expr="neutral")
        return p

    def belly(self):
        jj = world_joints(Pose(x=self.SANTA_X, ground=900, scale=2.0))
        return jj["hip"][0] - 40, jj["hip"][1] - 70

    def jager(self, lt):
        if lt < 1.2 or 2.8 <= lt < 3.4:
            return self.tr.pose(lt, self.B.copy(expr="hablando")), ()
        if lt < 2.4:                                      # palmadita en la barriga: «lo gordo»
            p = self.tr.pose(lt, self.B.copy(expr="picaro", hand_r="abierta"))
            bx, by = self.belly()
            pat = math.sin(max(0, lt - 1.3) * 18) * 14
            return reach(p, "r", (bx, by + pat)), ARM_R
        if lt < 2.8:
            return self.B.copy(expr="picaro"), ()
        b = self.B.copy(x=760)
        if lt < 7.3:
            return pose("presentar", b, expr="hablando", look_x=0.8), ()
        if lt < 8.85:
            return pose("senalar", b, expr="enfadado"), ()
        if lt < 10.4:
            return pose("encogerse", b, expr="picaro"), ()
        return pose("facepalm", b), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        sp = self.santa(lt)
        draw_extra(ctx, sp, "santa")
        if lt < 7.3:
            P.can_en_mano(ctx, world_joints(sp), "r", 1.2)
        else:                                             # se le cae la lata
            u = win(lt, 7.3, 7.8)
            P.can(ctx, self.SANTA_X + 140 + u * 60, lerp(470, 862, u * u), u * 160, 1.2)

    def cam(self, lt):
        sh = 8 * win(lt, 7.33, 7.4) * (1 - win(lt, 7.4, 7.8))
        z = 1.0 + 0.05 * ease(win(lt, 0, 12))
        return 960, 540, z, shake_offset(lt, sh)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡LO GORDO!", 1330, 260, win(lt, 1.4, 1.9) * (lt < 2.8), 80, GOLD, 10, -6)
        chip(ctx, "EL MITO", "«Papá Noel viste de rojo por Coca-Cola»", 60, 60, win(lt, 2.9, 3.6), 760)
        if lt < 8.85:
            stamp(ctx, "MENTIRA", 1100, 560, win(lt, 7.34, 7.9), 140, RED, -8)
        else:                                             # «media mentira»: el sello se parte
            u = win(lt, 8.87, 9.6)
            ctx.save(); ctx.rectangle(1100, 0, 820, 1080); ctx.clip()
            stamp(ctx, "MENTIRA", 1100, 560, 1.0, 140, RED, -8); ctx.restore()
            ctx.save(); ctx.translate(-u * 60, u * u * 700); ctx.rotate(-u * 0.4)
            ctx.rectangle(0, 0, 1100, 1080); ctx.clip()
            stamp(ctx, "MENTIRA", 1100, 560, 1.0, 140, RED, -8); ctx.restore()
            pop_text(ctx, "MEDIA", 1100, 380, win(lt, 8.9, 9.3), 90, (1, 1, 1), 12, -8)

    def sfx(self):
        return [(1.35, S.pop(250, 700, 0.12), 0.7), (1.6, S.pop(250, 700, 0.12), 0.6),
                (3.0, S.pop(), 0.5), (7.34, S.stamp_hit(), 1.0), (7.4, S.clink(900), 0.6),
                (7.8, S.clink(1300), 0.5), (8.9, S.whoosh(0.4, False), 0.6),
                (10.45, S.pop(200, 500, 0.12), 0.6)]


class Nast(Scene):
    """«En 1863, un dibujante llamado Thomas Nast...»"""
    t0, t1, trans = 16.43, 23.4, "whip"
    B = Pose(x=1280, ground=900, scale=1.9)
    DESK = 760

    def nast(self, lt):
        p = Pose(x=560, ground=900, scale=1.9, facing=1, expr="neutral")
        sx, sy = self.DESK + 20, 900 - 330
        k = lt * 3
        pen = (sx + math.sin(k * 2.3) * 70 + math.sin(k * 5) * 20, sy - 90 + math.cos(k * 1.7) * 60)
        return reach(p, "r", pen, bend=-1).copy(hand_r="dedo")

    def jager(self, lt):
        p = self.B.copy(look_x=-1.0, torso=-10, head=-8, expr="pensativo")
        if lt > 4.3:
            p = pose("pulgar_arriba", self.B, expr="sonrisa", look_x=-0.6)
        return p, ()

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)

    def mid(self, ctx, lt, jp):
        F_u = ease(win(lt, 0.5, 6.0))
        P.desk(ctx, self.DESK, 900, F_u, lt)
        draw_extra(ctx, self.nast(lt), "nast")

    def fg(self, ctx, lt):
        ctx.set_source_rgba(0.55, 0.40, 0.20, 0.10)          # toque sepia
        ctx.paint()

    def ui(self, ctx, lt, jp):
        chip(ctx, "1863 · THOMAS NAST", "dibujante de una revista de EE. UU.", 60, 60, win(lt, 0.2, 0.9), 760)
        stamp(ctx, "1863", 1650, 300, win(lt, 0.4, 1.0), 110, (0.45, 0.25, 0.1), 7)

    def sfx(self):
        return [(0.4, S.stamp_hit(), 0.7)] + [(0.6 + k * 0.45, S.tick(), 0.25) for k in range(12)]


COVERS = [(0.75, 360, "REVISTA", "1902"), (2.1, 680, "REVISTA", "1904"),
          (3.5, 1000, "SEMANARIO", "1910s"), (5.0, 1320, "ALMANAQUE", "1920s")]


class Portadas(Scene):
    """«Décadas antes... ya iba de rojo. Incluso otra marca de refrescos...»"""
    t0, t1, trans = 23.4, 34.8, "whip_left"
    B = Pose(x=240, ground=900, scale=1.75)
    tr = Trayecto([(0.5, 240), (1.6, 560), (2.9, 880), (4.4, 1200), (6.4, 1450), (7.7, 1560)])

    def jager(self, lt):
        x, moving, *_ = self.tr.at(lt, self.B.scale)
        if moving:
            return self.tr.pose(lt, self.B.copy(expr="hablando")), ()
        if lt > 7.9:                                       # toca el cartel del refresco
            p = self.B.copy(x=1560, expr="sorprendido", hand_r="dedo")
            k = 1 - abs(math.sin((lt - 7.9) * 3))
            return reach(p, "r", (1760, 520 + 30 * k)), ARM_R
        target = min(COVERS, key=lambda c: abs(c[1] - x))
        p = self.B.copy(x=x, expr="hablando", hand_r="dedo")
        return reach(p, "r", (target[1] + 40, 430)), ARM_R

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)
        for t, x, title, year in COVERS:
            P.magazine(ctx, x, 380, win(lt, t, t + 0.4), title, year, "rojo", (x % 7) - 3)
        u = win(lt, 7.8, 8.3)
        if u > 0:                                          # cartel de otra marca de refrescos
            ctx.save(); ctx.translate(1760, 420); ctx.scale(back(u), back(u))
            ctx.rectangle(-140, -220, 280, 440)
            ctx.set_source_rgb(0.95, 0.97, 0.92); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            P.santa_icon(ctx, -30, -40, 1.0, "rojo")
            ctx.rectangle(55, -60, 40, 120); ctx.set_source_rgb(0.2, 0.55, 0.35); ctx.fill()
            text_center(ctx, "OTRA MARCA", 0, 150, 30, (0.1, 0.1, 0.11), "Inter Display")
            text_center(ctx, "1915", 0, 190, 30, RED, "Inter Display")
            ctx.restore()
        F.timeline(ctx, 140, 1780, 1000,
                   [(0.0, "1863", (0.45, 0.25, 0.1)), (0.3, "1900s", RED), (0.55, "1915", (0.2, 0.55, 0.35)),
                    (1.0, "1931: Coca-Cola", (0.6, 0.6, 0.6))], win(lt, 0.4, 9.5))

    def ui(self, ctx, lt, jp):
        chip(ctx, "ANTES DE 1931", "Papá Noel ya iba de rojo", 60, 60, win(lt, 0.2, 0.9))

    def sfx(self):
        return [(t, S.pop(), 0.6) for t, *_ in COVERS] + [(7.8, S.stamp_hit(), 0.8)]


class Pintor(Scene):
    """«¿Qué hizo Coca-Cola? En 1931 contrató a Haddon Sundblom...»"""
    t0, t1, trans = 34.8, 45.6, "zoom"
    B = Pose(x=1640, ground=900, scale=1.8)
    SANTA_X = 1290
    MEET = (1470, 590)

    def fat(self, lt):
        return 1 + 0.35 * ease(win(lt, 4.6, 6.6))

    def santa(self, lt):
        p = Pose(x=self.SANTA_X, ground=900, scale=1.9, expr="neutral" if lt < 6.0 else "feliz")
        if lt < 8.7:
            return pose("jarras", p)
        k = ease(win(lt, 8.7, 9.3))                        # le pasa una moneda a escondidas
        return reach(pose("jarras", p), "r", (lerp(1380, self.MEET[0], k), lerp(700, self.MEET[1], k)))

    def jager(self, lt):
        if lt < 8.7:
            return pose("pensando" if lt < 4.6 else "explicar", self.B,
                        expr="hablando", look_x=-0.8), ()
        k = ease(win(lt, 8.9, 9.3))
        p = self.B.copy(expr="guino" if lt > 9.6 else "picaro", hand_r="abierta", look_x=-0.5)
        return mix_pose(pose("explicar", self.B), reach(p, "r", self.MEET), k).copy(hand_r="abierta"), ARM_R

    def bg(self, ctx, lt):
        F.estudio_1931(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.easel(ctx, 760, 900, ease(win(lt, 1.0, 7.5)), self.fat(lt), win(lt, 7.0, 7.8))
        painter = Pose(x=470, ground=900, scale=1.8, facing=1, expr="feliz")
        k = lt * 4
        brush = (680 + math.sin(k) * 60, 470 + math.cos(k * 1.3) * 80)
        draw_extra(ctx, reach(painter, "r", brush, bend=-1).copy(hand_r="dedo"), "pintor")
        draw_extra(ctx, self.santa(lt), "santa", fat=self.fat(lt))

    def front(self, ctx, lt, jp):
        if 9.0 < lt < 9.7:
            coin(ctx, *self.MEET, 16, lt * 10)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1931 · HADDON SUNDBLOM", "ilustrador contratado por Coca-Cola", 60, 60, win(lt, 0.8, 1.5), 780)
        pop_text(ctx, "+ GORDITO", 1290, 250, win(lt, 4.7, 5.2) * (lt < 7.0), 70, GOLD, 10, -5)
        pop_text(ctx, "+ MOFLETES", 1290, 250, win(lt, 7.0, 7.5) * (lt < 8.7), 70, (1, 0.6, 0.6), 10, 5)
        pop_text(ctx, "psst...", 1470, 420, win(lt, 8.8, 9.2), 56, (1, 1, 1), 8, -6)

    def sfx(self):
        return [(0.8, S.pop(), 0.6), (4.7, S.pop(200, 600, 0.15), 0.6), (7.0, S.pop(900, 1500), 0.5),
                (9.0, S.clink(), 0.8), (9.6, S.pop(1200, 1800, 0.05), 0.5)]


class Influencer(Scene):
    """«No inventaron al personaje: le hicieron el branding... influencer»"""
    t0, t1, trans = 45.6, 52.8, "whip"
    B = Pose(x=640, ground=900, scale=1.9)
    SANTA = Pose(x=1300, ground=900, scale=2.0, expr="feliz")

    def santa(self, lt):
        poses = ["victoria", "doble_pulgar", "biceps", "saludo_doble"]
        name = poses[min(3, int(lt / 1.8))]
        p = pose(name, self.SANTA, expr="feliz")
        return p.copy(hip_lift=abs(math.sin(lt * 3)) * 6)

    def jager(self, lt):
        p = self.B.copy(expr="hablando", look_x=0.7)
        return reach(p, "r", (880, 520)), ARM_R

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)
        P.ring_light(ctx, 1300, 900, 640, lt)

    def mid(self, ctx, lt, jp):
        sp = self.santa(lt)
        draw_extra(ctx, sp, "santa", fat=1.35)
        for k in range(6):
            u = (lt * 0.7 + k / 6) % 1
            heart(ctx, 1300 + math.sin(u * 7 + k) * 160, 400 - u * 380, 22, alpha=1 - u)

    def front(self, ctx, lt, jp):
        x, y, a = P.hand_frame(world_joints(jp), "r")
        P.small_phone(ctx, x, y - 10, 0, 1.4, True, lt)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "BRANDING", 1300, 180, win(lt, 1.87, 2.5), 90, RED, -6)
        pop_text(ctx, "PRIMER INFLUENCER", 960, 980, win(lt, 3.6, 4.1), 80, GOLD, 12, 0)
        n = int(1_000_000 * ease(win(lt, 3.5, 6.8)))
        if lt > 3.5:
            text_center(ctx, f"{n:,} seguidores".replace(",", "."), 1640, 120, 40, (1, 1, 1),
                        "Inter Display", outline=8)

    def sfx(self):
        return [(1.87, S.stamp_hit(), 0.9), (3.6, S.riser(1.0), 0.4)] + \
            [(0.3 + k * 0.6, S.pop(1200, 1900, 0.05), 0.25) for k in range(11)]


class Renos(Scene):
    """«Pero esto es un caramelito... los renos esconden un secreto...»"""
    t0, t1, trans = 52.8, 61.0, "flash"
    B = Pose(x=700, ground=900, scale=2.0)
    SNOW = Snow(110, seed=40, speed=(30, 70), wind=20)

    def jager(self, lt):
        if lt < 3.6:                                       # se come el caramelito
            p = self.B.copy(expr="feliz", look_x=0.2)
            jj = world_joints(p)
            lick = math.sin(lt * 7) * 10
            return reach(p, "r", (jj["head"][0] + 30, jj["head"][1] + 60 + lick)), ARM_R
        if lt < 5.8:                                       # se gira despacio
            p = self.B.copy(expr="asustado", look_x=1.0, torso=4)
            jj = world_joints(p)
            return reach(p, "r", (jj["hip"][0] + 80, jj["hip"][1] - 140)), ARM_R
        p = pose("miedo", self.B, expr="flipando", look_x=0.9)
        return p.copy(hip_lift=hop(lt, 5.85, 40, 0.3)), ()

    def bg(self, ctx, lt):
        F.noche_renos(ctx, lt)
        for i, x in enumerate((1250, 1600)):                # entran desde la derecha
            k = ease_out(win(lt, 1.8 + i * 0.4, 3.2 + i * 0.4))
            P.reindeer(ctx, lerp(2300 + i * 300, x, k), 900, 0.95,
                       win(lt, 3.0 + i * 0.3, 3.4 + i * 0.3), lt, i)

    def front(self, ctx, lt, jp):
        x, y, a = P.hand_frame(world_joints(jp), "r")
        P.candy_cane(ctx, x, y - 30, 8, 1.4, win(lt, 5.8, 6.1))

    def fg(self, ctx, lt):
        self.SNOW.draw(ctx, lt)

    def cam(self, lt):
        k = ease(win(lt, 3.2, 7.4))
        sh = 10 * win(lt, 5.8, 5.85) * (1 - win(lt, 5.85, 6.3))
        return lerp(960, 820, k), lerp(540, 380, k), lerp(1.0, 1.6, k), shake_offset(lt, sh)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿?", 1420, 300, win(lt, 3.4, 3.8), 120, GOLD, 12, 8)
        pop_text(ctx, "¡CRACK!", 900, 220, win(lt, 5.85, 6.2), 100, RED, 12, -8)
        vignette(ctx, 1920, 1080, 0.3 + 0.6 * win(lt, 6.0, 7.6))
        if lt > 7.45:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.45, 7.7)); ctx.paint()

    def sfx(self):
        return [(0.3, S.pop(1400, 2000, 0.06), 0.4), (0.9, S.pop(1400, 2000, 0.06), 0.4),
                (2.0, S.drone(5.5, 46), 1.0), (3.0, S.cat_growl(1.0), 0.4),
                (5.85, S.glitch_sfx(0.3), 0.7), (5.85, S.stamp_hit(), 0.9), (6.0, S.boom(1.4), 0.8)]


SCENES = [Titulo(), Mentira(), Nast(), Portadas(), Pintor(), Influencer(), Renos()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
        stills(SCENES, VOICE, ts, sys.argv[sys.argv.index("--stills") + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
