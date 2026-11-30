"""Bloque nº 4 · La Navidad era una fiesta de borrachos (78 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, dance, pose, reach, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b04.mp3"
OUT = "salida/bloque04.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def tipsy(p, lt, amt=1.0):
    """Balanceo de borrachín."""
    return p.copy(torso=p.torso + 8 * amt * math.sin(lt * 2.3), head=p.head + 10 * amt * math.sin(lt * 1.7 + 1),
                  expr="mareado" if amt > 0.5 else p.expr)


# -----------------------------------------------------------------------------
class Titulo(Scene):
    t0, t1, trans = 0.0, 3.9, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        p = pose("reposo", self.B, expr="feliz", hand_r="puno")
        jj = world_joints(p)
        p = reach(p, "r", (jj["head"][0] + 80, jj["head"][1] - 30 + 20 * math.sin(lt * 3)))
        return tipsy(p, lt, win(lt, 1.2, 2.0)), ARM_R

    def bg(self, ctx, lt):
        F.roma(ctx, lt, 1.0)

    def front(self, ctx, lt, jp):
        x, y, _ = P.hand_frame(world_joints(jp), "r")
        P.goblet(ctx, x, y - 20, 1.3, 15 * math.sin(lt * 3))

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), (0, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 4", 1300, 220, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "UNA FIESTA DE BORRACHOS", 1300, 560, win(lt, 1.3, 1.7), 76, RED, 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.3, S.pop(), 0.6), (1.6, S.clink(2200), 0.4)]


class Saturnales(Scene):
    """«Mucho antes del cristianismo, Roma celebraba en diciembre las Saturnales...»"""
    t0, t1, trans = 3.9, 10.1, "whip"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar", self.B, expr="hablando", look_x=0.8), ()

    def bg(self, ctx, lt):
        F.roma(ctx, lt, 0.0)

    def mid(self, ctx, lt, jp):
        s = Pose(x=1350, ground=900, scale=2.2 * back(win(lt, 2.8, 3.4)) + 0.001, expr="feliz")
        if lt > 2.8:
            glow(ctx, 1350, 450, 400, GOLD, 0.25)
            draw_extra(ctx, pose("saludo", s), "romano")

    def ui(self, ctx, lt, jp):
        chip(ctx, "ROMA · DICIEMBRE", "las Saturnales", 60, 60, win(lt, 0.3, 1.0))
        pop_text(ctx, "DIOS SATURNO", 1350, 200, win(lt, 3.0, 3.4), 80, GOLD, 10, -3)

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (2.8, S.riser(0.5), 0.4), (3.0, S.clink(2600), 0.5)]


ACTS = [(0.0, "SE APOSTABA"), (1.4, "SE BEBÍA"), (2.3, "SE HACÍAN REGALOS"), (3.9, "EL MUNDO DEL REVÉS")]


class Fiesta(Scene):
    """«Se apostaba, se bebía, se hacían regalos y el mundo se ponía del revés: los amos servían...»"""
    t0, t1, trans = 10.1, 18.6, "zoom"
    B = Pose(x=360, ground=900, scale=1.6)

    def act(self, lt):
        a = 0
        for k, (t, _) in enumerate(ACTS):
            if lt >= t:
                a = k
        return a

    def jager(self, lt):
        a = self.act(lt)
        if a == 0:
            return pose("sorpresa", self.B, expr="estrella").copy(hip_lift=hop(lt, 0.8, 40)), ()
        if a == 1:
            p = self.B.copy(expr="feliz", hand_r="puno")
            jj = world_joints(p)
            return reach(p, "r", (jj["head"][0] + 40, jj["head"][1] + 30)), ARM_R
        if a == 2:
            return pose("explicar", self.B, expr="feliz", hand_l="abierta"), ()
        return pose("flipando", self.B), ()

    def bg(self, ctx, lt):
        F.roma(ctx, lt, 1.0)

    def mid(self, ctx, lt, jp):
        a = self.act(lt)
        if a == 0:                                       # dados
            for k in range(3):
                u = win(lt, 0.2 + k * 0.1, 0.9 + k * 0.1)
                x = lerp(1000, 1200 + k * 120, u)
                y = lerp(500, 870, u) - math.sin(math.pi * u) * 200
                P.dice(ctx, x, y, 1.5, u * 8 + k, (5, 6, 3)[k])
            for k, xx in enumerate((1000, 1600)):
                draw_extra(ctx, pose("celebrar" if k else "senalar", Pose(x=xx, ground=900, scale=1.7, facing=-1 if k else 1,
                           expr="feliz")), "romano")
        elif a == 1:
            for k, xx in enumerate((900, 1200, 1500)):
                p = Pose(x=xx, ground=900, scale=1.7, expr="feliz")
                p = tipsy(reach(p, "r", (xx + 60, 520)), lt + k)
                draw_extra(ctx, p, "romano")
                x, y, _ = P.hand_frame(world_joints(p), "r")
                P.goblet(ctx, x, y - 20, 1.1, 20 * math.sin(lt * 4 + k))
        elif a == 2:
            for k, xx in enumerate((950, 1350)):
                p = Pose(x=xx, ground=900, scale=1.7, facing=1 if k == 0 else -1, expr="feliz")
                draw_extra(ctx, reach(p, "r" if k == 0 else "l", (1150, 620)), "romano")
            P.gift(ctx, 1150, 590, 1.5)
        else:                                            # el amo sirve al esclavo
            k = ease(win(lt, 3.9, 4.6))
            ctx.save(); ctx.translate(1250, 540); ctx.rotate(math.pi * k); ctx.translate(-1250, -540)
            ctx.restore()
            master = Pose(x=1000, ground=900, scale=1.8, facing=1, expr="nervioso")
            master = reach(master, "r", (1180, 560)).copy(hand_r="abierta")
            draw_extra(ctx, master, "amo")
            x, y, _ = P.hand_frame(world_joints(master), "r")
            P.tray(ctx, x + 40, y - 10, 1.2)
            slave = Pose(x=1500, ground=900, scale=1.8, facing=-1, expr="feliz")
            draw_extra(ctx, pose("chulo", slave), "basico")

    def cam(self, lt):
        rot = 0.0
        return 960, 540, 1.0, shake_offset(lt, 6 * win(lt, 3.9, 4.0) * (1 - win(lt, 4.0, 4.6)))

    def ui(self, ctx, lt, jp):
        a = self.act(lt)
        t, s = ACTS[a]
        pop_text(ctx, s, 1200, 170, win(lt, t, t + 0.3), 84, GOLD, 12, -3)
        if a == 3:
            pop_text(ctx, "EL AMO SIRVE", 1250, 330, win(lt, 5.0, 5.4), 64, (1, 1, 1), 10, -4)

    def sfx(self):
        return [(t, S.pop(), 0.5) for t, _ in ACTS] + [(0.6 + k * 0.12, S.tick(), 0.5) for k in range(5)] + \
            [(1.6, S.clink(2200), 0.5), (3.9, S.whoosh(0.5), 0.6)]


class Plinio(Scene):
    """«Plinio el Joven... habitación apartada... El primer señor que se escondió de la cena de empresa.»"""
    t0, t1, trans = 18.6, 30.6, "whip_left"
    B = Pose(x=1450, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.3:
            return pose("explicar", self.B.copy(x=1100), expr="hablando", look_x=-0.6), ()
        return pose("riendo" if False else "reposo", self.B.copy(x=1100), expr="riendo"), ()

    def bg(self, ctx, lt):
        F.roma(ctx, lt, 1.0)
        ctx.rectangle(0, 0, 820, 1080); ctx.set_source_rgb(0.92, 0.88, 0.80); ctx.fill()   # habitación tranquila
        ctx.rectangle(0, 860, 820, 220); ctx.set_source_rgb(0.70, 0.58, 0.42); ctx.fill()
        ctx.rectangle(800, 0, 40, 1080); ctx.set_source_rgb(0.6, 0.55, 0.5); ctx.fill()
        ctx.rectangle(820, 400, 0, 0)

    def mid(self, ctx, lt, jp):
        pl = Pose(x=420, ground=900, scale=1.8, facing=1, expr="aburrido" if lt < 8.3 else "enfadado")
        jj = world_joints(pl)
        pl = reach(pl, "l", (jj["head"][0] - 38, jj["head"][1] + 4))
        pl = reach(pl, "r", (jj["head"][0] + 40, jj["head"][1] + 4)).copy(hand_l="abierta", hand_r="abierta")
        draw_extra(ctx, pl, "romano")
        if lt > 0.5:                                    # ruido que atraviesa la pared
            for k in range(3):
                P.notes(ctx, 1100 + k * 230, 520, lt, 3, k)
        for k, xx in enumerate((1450, 1720)):
            p = Pose(x=xx, ground=900, scale=1.6, expr="feliz")
            draw_extra(ctx, dance(p, lt + k * 0.3).copy(hand_l="bola", hand_r="bola"), "romano")

    def ui(self, ctx, lt, jp):
        chip(ctx, "PLINIO EL JOVEN", "escritor romano", 60, 60, win(lt, 0.3, 1.0))
        pop_text(ctx, "SHHH...", 420, 300, win(lt, 4.0, 4.4) * (lt < 8.3), 80, (0.1, 0.1, 0.11), 0, -4)
        stamp(ctx, "CENA DE EMPRESA", 960, 980, win(lt, 8.5, 9.1), 70, RED, -4)

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (4.0, S.pop(900, 400), 0.5), (8.5, S.stamp_hit(), 0.9)]


class Desgobierno(Scene):
    """«La cosa siguió en la Edad Media... Señor del Desgobierno...»"""
    t0, t1, trans = 30.6, 39.4, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def lord(self, lt):
        p = Pose(x=1200, ground=900, scale=2.0, facing=-1, expr="picaro")
        return pose("celebrar" if (lt % 1.4) < 0.7 and lt > 3 else "senalar_izq", p).copy(hip_lift=hop(lt % 1.4, 0, 30, 0.6) if lt > 3 else 0)

    def jager(self, lt):
        if lt < 3:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("saludo", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        lp = self.lord(lt)
        draw_extra(ctx, lp, "basico")
        h = world_joints(lp)["head"]
        P.jester_hat(ctx, h[0], h[1] - 50, 1.4, lt)
        if lt > 3.0:
            for k in range(5):                           # el caos: cosas volando
                u = (lt * 0.6 + k / 5) % 1
                x = 900 + k * 180 + math.sin(u * 6) * 40
                y = 800 - math.sin(math.pi * u) * 500
                if k % 3 == 0:
                    P.goblet(ctx, x, y, 1.0, u * 300)
                elif k % 3 == 1:
                    P.dice(ctx, x, y, 1.3, u * 6)
                else:
                    P.gift(ctx, x, y, 1.0)

    def ui(self, ctx, lt, jp):
        chip(ctx, "EDAD MEDIA · INGLATERRA", "el «Señor del Desgobierno»", 60, 60, win(lt, 0.2, 0.9), 720)
        pop_text(ctx, "¡CAOS!", 1300, 200, win(lt, 4.5, 4.9), 110, RED, 12, -4)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (2.2, S.clink(2800), 0.5), (4.5, S.boom(0.7), 0.6)] + \
            [(3.0 + k * 0.7, S.pop(1100, 1700, 0.05), 0.3) for k in range(8)]


class Extorsion(Scene):
    """«Grupos de jóvenes... casa por casa exigiendo comida... El villancico como método de extorsión.»"""
    t0, t1, trans = 39.4, 55.8, "whip_left"
    B = Pose(x=1650, ground=900, scale=1.6)
    DOOR = 1400

    def jager(self, lt):
        if lt < 9.6:
            return pose("explicar", self.B, expr="hablando", look_x=-1), ()
        if lt < 13.5:
            return pose("asustado" if False else "miedo", self.B, look_x=-1), ()
        return pose("encogerse", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.calle_fiesta(ctx, lt, 0.1)
        P.door(ctx, self.DOOR, 860, 0.0 if lt < 4 else (0.6 if lt < 9.6 else 0.0))

    def mid(self, ctx, lt, jp):
        for k in range(4):
            x = lerp(-300, 800 + k * 120, ease(win(lt, 0.0, 3.0))) - k * 0 if lt < 9.6 else 800 + k * 120
            p = Pose(x=x if lt < 3 else 800 + k * 120, ground=880, scale=1.5, facing=1, expr="feliz")
            if lt < 3:
                p = walk(p, lt * 1.3 + k * 0.3, 1).copy(expr="feliz")
            elif lt < 9.6:
                p = tipsy(reach(p, "r", (820 + k * 120 + 50, 560)).copy(hand_r="puno"), lt * 1.3 + k, 1.0)
                P.notes(ctx, 820 + k * 120, 420, lt, 2, k)
            else:
                p = pose("jarras", p, expr="enfadado")
            draw_extra(ctx, p, "basico")
            if 3 < lt < 9.6:
                x, y, _ = P.hand_frame(world_joints(p), "r")
                P.goblet(ctx, x, y - 20, 1.0, 25 * math.sin(lt * 3 + k))
        if 4 < lt < 9.6:                                  # el vecino da comida
            v = Pose(x=self.DOOR, ground=860, scale=1.4, facing=-1, expr="nervioso")
            draw_extra(ctx, reach(v, "l", (self.DOOR - 140, 600)), "abuela")
            P.tray(ctx, self.DOOR - 160, 590, 1.0)
        if lt > 11.0:                                     # «a veces acababa mal»: huevos a la puerta
            for k in range(4):
                u = win(lt, 11.0 + k * 0.25, 11.5 + k * 0.25)
                if 0 < u < 1:
                    ctx.arc(lerp(900, self.DOOR, u), lerp(560, 600, u) - math.sin(math.pi * u) * 150, 14, 0, 2 * math.pi)
                    ctx.set_source_rgb(1, 1, 0.95); ctx.fill()
                elif u >= 1:
                    ctx.arc(self.DOOR + (k - 2) * 30, 640 + k * 30, 22, 0, 2 * math.pi)
                    ctx.set_source_rgb(1, 0.85, 0.25); ctx.fill()

    def ui(self, ctx, lt, jp):
        chip(ctx, "SIGLOS XVIII Y XIX", "cantar a cambio de comida y bebida", 60, 60, win(lt, 0.2, 0.9), 720)
        pop_text(ctx, "SI NO LES DABAS NADA...", 960, 170, win(lt, 9.7, 10.1) * (lt < 13.6), 76, RED, 10, -3)
        stamp(ctx, "VILLANCICO-EXTORSIÓN", 960, 300, win(lt, 13.7, 14.3), 70, RED, -5)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (4.0, S.pop(400, 900), 0.5), (9.7, S.boom(0.6), 0.6)] + \
            [(11.2 + k * 0.25, S.pop(200, 100, 0.06), 0.6) for k in range(4)] + [(13.7, S.stamp_hit(), 0.9)]


class Domestica(Scene):
    """«¿Quién domesticó la Navidad? Dos textos: un poema de 1823... Cuento de Navidad, Dickens...»"""
    t0, t1, trans = 55.8, 73.8, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 3.5:
            return pose("pensando", self.B), ()
        if lt < 10.0:
            return pose("senalar", self.B, expr="hablando"), ()
        return pose("pulgar_arriba", self.B, expr="sonrisa"), ()

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)
        if lt > 10:
            ctx.set_source_rgba(1, 0.9, 0.7, 0.15 * win(lt, 10, 12)); ctx.paint()

    def mid(self, ctx, lt, jp):
        P.poem_book(ctx, 900, 480, win(lt, 3.5, 4.0), "UNA VISITA\\nDE SAN\\nNICOLÁS", "1823")
        if lt > 5.0:
            P.sleigh(ctx, lerp(2300, 1500, ease(win(lt, 5.0, 8.0))), 300 + math.sin(lt * 2) * 20, 0.7, lt)
            for k in range(3):
                P.reindeer_toon(ctx, lerp(2300, 1500, ease(win(lt, 5.0, 8.0))) + 260 + k * 190, 380 + math.sin(lt * 2) * 20,
                                0.45, 1, True, False, k == 2, flying=True, lt=lt + k)
        P.poem_book(ctx, 1380, 640, win(lt, 10.2, 10.7), "CUENTO DE\\nNAVIDAD", "1843", (0.55, 0.12, 0.15))
        if lt > 11.0:
            d = Pose(x=1700, ground=900, scale=1.7, facing=-1, expr="feliz")
            draw_extra(ctx, pose("saludo", d), "dickens")
            for k, kind in enumerate(("abuela", "basico")):
                p = Pose(x=1050 + k * 150, ground=900, scale=1.2 - k * 0.2, expr="feliz")
                draw_extra(ctx, pose("celebrar", p).copy(hip_lift=hop((lt + k * 0.3) % 0.8, 0, 20, 0.8)), kind)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿QUIÉN LA DOMESTICÓ?", 960, 170, win(lt, 0.1, 0.5) * (lt < 3.5), 84, GOLD, 12, -3)
        if lt > 11.0:
            chip(ctx, "CHARLES DICKENS", "familia, caridad y buen rollo", 60, 60, win(lt, 11.0, 11.7), 680)

    def sfx(self):
        bells = [(5.0 + k * 0.5, S.clink(2400 + (k % 3) * 300, 0.3), 0.3) for k in range(7)]
        return bells + [(0.1, S.pop(), 0.5), (3.5, S.pop(400, 900), 0.6), (10.2, S.pop(400, 900), 0.6),
                        (11.0, S.riser(0.5), 0.3)]


class Prohibir(Scene):
    """«Y claro, si una fiesta es un desfase... alguien acaba prohibiéndola.»"""
    t0, t1, trans = 73.8, 78.9, "flash"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.8:
            return dance(self.B, lt), ()
        return pose("miedo", self.B, look_x=1), ()

    def bg(self, ctx, lt):
        F.roma(ctx, lt, 1.0 - win(lt, 2.8, 3.2))
        if lt > 2.8:
            ctx.set_source_rgba(0, 0, 0, 0.5 * win(lt, 2.8, 3.2)); ctx.paint()

    def mid(self, ctx, lt, jp):
        if lt > 2.8:
            p = Pose(x=lerp(2200, 1400, ease_out(win(lt, 2.8, 3.4))), ground=900, scale=2.0, facing=-1, expr="enfadado")
            from jager.extras import draw_extra as dx
            dx(ctx, pose("stop", p.copy(facing=0)), "puritano")

    def ui(self, ctx, lt, jp):
        stamp(ctx, "PROHIBIDO", 960, 900, win(lt, 3.3, 3.9), 120, RED, -8)
        if lt > 4.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.6, 5.0)); ctx.paint()

    def sfx(self):
        return [(0.0, S.riser(2.5), 0.3), (2.8, S.glitch_sfx(0.3), 0.6), (3.3, S.stamp_hit(), 1.0), (3.35, S.boom(1.0), 0.8)]


SCENES = [Titulo(), Saturnales(), Fiesta(), Plinio(), Desgobierno(), Extorsion(), Domestica(), Prohibir()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
