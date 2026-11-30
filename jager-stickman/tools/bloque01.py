"""Bloque nº 1 · Jesús, probablemente, no nació el 25 de diciembre (70 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, clap, dance, pose, reach, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b01.mp3"
OUT = "salida/bloque01.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


class Titulo(Scene):
    t0, t1, trans = 0.0, 5.1, "open"
    B = Pose(x=560, ground=900, scale=2.0)
    MS = 1.5

    def jager(self, lt):
        if lt < 1.2:
            return pose("senalar_arriba", self.B, expr="picaro"), ()
        if lt < 3.6:
            x, y = 1300, 520
            u = win(lt, 1.6, 3.4)
            a = -2.2 + 2 * math.pi * 1.08 * ease(u)
            tgt = (x + math.cos(a) * 190 * 0.65, y + 45 + math.sin(a) * 150 * 0.65)
            return reach(self.B.copy(expr="hablando", hand_r="puno", look_x=1), "r", tgt,
                         tool=P.MARKER_TIP * self.MS / self.B.scale), ARM_R
        return pose("chulo", self.B), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.5)
        F.calendar(ctx, 1300, 470, 0.65, lt, win(lt, 1.6, 3.4), win(lt, 3.7, 4.3))

    def front(self, ctx, lt, jp):
        if 1.2 < lt < 3.6:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            u = win(lt, 1.6, 3.4)
            a = -2.2 + 2 * math.pi * 1.08 * ease(u)
            tx, ty = 1300 + math.cos(a) * 190 * 0.65, 515 + math.sin(a) * 150 * 0.65
            P.marker(ctx, x, y, math.degrees(math.atan2(ty - y, tx - x)), self.MS)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * win(lt, 3.7, 3.8) * (1 - win(lt, 3.8, 4.3)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 1", 960, 150, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "¿NACIÓ EL 25?", 1300, 950, win(lt, 1.4, 1.8), 84, (1, 1, 1), 10, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.4, S.pop(), 0.6), (3.7, S.glitch_sfx(0.3), 0.6), (3.75, S.boom(0.8), 0.6)]


class Biblia(Scene):
    """«La Biblia no dice en qué día nació Jesús. Ni el día, ni el mes. Nada.»"""
    t0, t1, trans = 5.1, 11.3, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.8:
            p = self.B.copy(expr="pensativo", hand_r="puno", look_x=1)
            k = lt * 1.6
            return reach(p, "r", (880 + math.sin(k) * 60, 540 + math.cos(k * 1.3) * 40)), ARM_R
        return pose("encogerse", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.bible(ctx, 1250, 520, 1.1, 1.0, lt)

    def front(self, ctx, lt, jp):
        if lt < 3.8:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.magnifier(ctx, x, y, 1.8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NI EL DÍA", 1250, 200, win(lt, 3.9, 4.2) * (lt < 5.5), 76, RED, 10, -3)
        pop_text(ctx, "NI EL MES", 1250, 840, win(lt, 4.6, 4.9) * (lt < 5.5), 76, RED, 10, 3)
        pop_text(ctx, "NADA.", 1250, 520, win(lt, 5.6, 5.9), 140, (1, 1, 1), 14, -4)

    def sfx(self):
        return [(0.2, S.pop(400, 900), 0.4), (3.9, S.pop(), 0.5), (4.6, S.pop(), 0.5), (5.6, S.stamp_hit(), 0.9)]


class Registro(Scene):
    """«El primer registro... Roma, año 336. Más de tres siglos después.»"""
    t0, t1, trans = 11.3, 21.9, "zoom"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 8.6:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("flipando", self.B), ()

    def bg(self, ctx, lt):
        F.roma(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        F.scroll(ctx, 1250, 160, win(lt, 0.8, 2.0), lt,
                 [("Natalis Christi", 34, (0.1, 0.1, 0.11)), ("VIII Kal. Ian.", 34, (0.1, 0.1, 0.11)),
                  ("= 25 de diciembre", 34, RED), ("Roma, año 336", 28, (0.35, 0.3, 0.25))], "CALENDARIO", 520, 360)
        F.timeline(ctx, 760, 1780, 820, [(0.0, "Año 0", (0.4, 0.4, 0.45)), (1.0, "336", RED)], win(lt, 6.0, 8.5))

    def ui(self, ctx, lt, jp):
        chip(ctx, "PRIMER REGISTRO", "Roma, año 336", 60, 60, win(lt, 0.3, 1.0))
        pop_text(ctx, "+300 AÑOS DESPUÉS", 1270, 940, win(lt, 8.7, 9.1), 80, GOLD, 12, -3)

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (0.8, S.whoosh(0.5, False), 0.5), (8.7, S.boom(0.7), 0.6)]


class Teorias(Scene):
    """«¿Y por qué ese día? Dos teorías. La primera: el Sol Invicto... reciclar una fiesta...»"""
    t0, t1, trans = 21.9, 39.85, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.2:
            p = pose("contar", self.B)
            return p.copy(hand_r="paz" if lt > 1.6 else "dedo"), ()
        if lt < 12.8:
            return pose("senalar_arriba", self.B, expr="hablando"), ()
        p = self.B.copy(expr="picaro", hand_r="abierta")
        return reach(p, "r", (1080, 520)), ARM_R

    def bg(self, ctx, lt):
        if lt < 3.2:
            F.galeria(ctx, lt)
        else:
            F.templo_sol(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 3.2:
            return
        P.sun(ctx, 1350, lerp(900, 380, ease_out(win(lt, 3.6, 5.0))), 140, lt)
        if lt > 12.8:                                        # «reciclar»: la fiesta del Sol se convierte en Navidad
            k = ease(win(lt, 13.2, 14.4))
            ctx.save(); ctx.translate(1100, 620); ctx.rotate(lt * 2)
            for i in range(3):
                a = i * 2 * math.pi / 3
                ctx.move_to(math.cos(a) * 90, math.sin(a) * 90)
                ctx.line_to(math.cos(a + 0.7) * 90, math.sin(a + 0.7) * 90)
                ctx.set_source_rgb(0.2, 0.65, 0.35); ctx.set_line_width(22); ctx.stroke()
            ctx.restore()
            if k > 0:
                P.candle_tree(ctx, 1700, 900, lt, 0, 0, bulbs=k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿POR QUÉ ESE DÍA?", 960, 170, win(lt, 0.05, 0.4) * (lt < 1.6), 84, GOLD, 12, -3)
        pop_text(ctx, "2 TEORÍAS", 960, 170, win(lt, 1.6, 2.0) * (lt < 3.2), 96, (1, 1, 1), 12, -3)
        chip(ctx, "TEORÍA 1", "el nacimiento del Sol Invicto", 60, 60, win(lt, 3.5, 4.2), 680)
        pop_text(ctx, "SOLSTICIO", 1350, 130, win(lt, 7.5, 7.9) * (lt < 12.8), 70, GOLD, 10, 3)
        stamp(ctx, "RECICLAJE", 1100, 330, win(lt, 13.2, 13.8), 90, (0.2, 0.6, 0.3), -6)

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (1.6, S.pop(900, 1500), 0.5), (3.6, S.riser(1.2), 0.4), (4.8, S.clink(2400), 0.5),
                (13.2, S.stamp_hit(), 0.9)]


class Concepcion(Scene):
    """«La segunda: calcularon desde la concepción, el 25 de marzo, sumando nueve meses.»"""
    t0, t1, trans = 39.85, 51.6, "whip_left"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.0:
            return pose("contar", self.B, hand_r="paz"), ()
        if lt < 8.6:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("pensando", self.B), ()

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)

    def mid(self, ctx, lt, jp):
        months = ["MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]
        u = win(lt, 3.0, 8.0)
        n = int(u * 9.999)
        for i, m in enumerate(months):
            x = 760 + i * 110
            on = i <= n
            ctx.rectangle(x - 48, 440, 96, 120)
            ctx.set_source_rgb(*((1, 1, 1) if on else (0.85, 0.85, 0.85))); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()
            ctx.rectangle(x - 48, 440, 96, 34); ctx.set_source_rgb(*(RED if on else (0.6, 0.6, 0.6))); ctx.fill()
            text_center(ctx, m, x, 457, 24, (1, 1, 1), "Inter Display")
            if i in (0, 9):
                text_center(ctx, "25", x, 520, 50, (0.1, 0.1, 0.11), "Inter Display")
            elif on:
                text_center(ctx, f"+{i}", x, 520, 34, (0.4, 0.4, 0.45), "Inter Display")
        if n >= 9:
            P.halo(ctx, 760 + 9 * 110, 420, 50, lt, 1.0)
        if lt > 8.6:                                        # balanza: ¿cuál pesó más?
            ctx.save(); ctx.translate(1250, 770); ctx.rotate(math.sin(lt * 1.5) * 0.15)
            ctx.move_to(-220, 0); ctx.line_to(220, 0)
            ctx.set_source_rgb(0.45, 0.30, 0.15); ctx.set_line_width(12); ctx.stroke()
            P.sun(ctx, -220, -50, 40, lt, False)
            text_center(ctx, "9 MESES", 220, -40, 34, (0.1, 0.1, 0.11), "Inter Display")
            ctx.restore()
            ctx.move_to(1250, 770); ctx.line_to(1250, 900)
            ctx.set_source_rgb(0.45, 0.30, 0.15); ctx.set_line_width(12); ctx.stroke()

    def ui(self, ctx, lt, jp):
        chip(ctx, "TEORÍA 2", "25 de marzo + 9 meses", 60, 60, win(lt, 0.3, 1.0), 640)
        pop_text(ctx, "¿CUÁL PESÓ MÁS?", 1250, 640, win(lt, 9.0, 9.4), 70, GOLD, 10, -3)

    def sfx(self):
        return [(0.3, S.pop(), 0.5)] + [(3.0 + k * 0.55, S.tick(), 0.5) for k in range(10)] + [(8.0, S.clink(2900), 0.6)]


class Certificado(Scene):
    """«Pero la fecha no viene de un certificado de nacimiento.»"""
    t0, t1, trans = 51.6, 55.9, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("senalar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)
        k = back(win(lt, 0.3, 0.8))
        ctx.save(); ctx.translate(1250, 500); ctx.scale(k, k); ctx.rotate(0.05)
        ctx.rectangle(-300, -210, 600, 420); ctx.set_source_rgb(0.98, 0.96, 0.88); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
        text_center(ctx, "CERTIFICADO", 0, -140, 46, (0.1, 0.1, 0.11), "Inter Display")
        text_center(ctx, "DE NACIMIENTO", 0, -85, 34, (0.1, 0.1, 0.11), "Inter Display")
        text_center(ctx, "Fecha: ??/??/????", 0, 20, 42, (0.35, 0.3, 0.25), "Inter Display")
        ctx.restore()
        stamp(ctx, "NO EXISTE", 1250, 620, win(lt, 2.0, 2.6), 100, RED, -10)

    def sfx(self):
        return [(0.3, S.pop(400, 900), 0.5), (2.0, S.stamp_hit(), 1.0)]


class Fiesta(Scene):
    """«Llevamos 17 siglos celebrando un cumpleaños... grupo de amigos... la fiesta mola.»"""
    t0, t1, trans = 55.9, 70.3, "flash"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 7.2:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 10.5:
            return pose("encogerse", self.B, expr="picaro"), ()
        if lt < 12.2:
            return clap(self.B, lt), ()
        return dance(self.B, lt), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        P.birthday_cake(ctx, 1150, 900, lt, 1.2)
        ctx.rectangle(1060, 690, 180, 60); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        text_center(ctx, "¿25?", 1150, 720, 40, RED, "Inter Display")
        for k in range(3):
            p = Pose(x=1450 + k * 170, ground=900, scale=1.5, facing=-1, expr="feliz")
            if lt < 7.2:
                p = pose("explicar", p)
            elif lt < 10.5:
                p = pose("encogerse", p, expr="picaro")
            else:
                p = dance(p, lt + k * 0.2)
            draw_extra(ctx, p, "basico")
            h = world_joints(p)["head"]
            ctx.move_to(h[0] - 30, h[1] - 30); ctx.line_to(h[0], h[1] - 110); ctx.line_to(h[0] + 30, h[1] - 30)
            ctx.close_path(); ctx.set_source_rgb(*((0.95, 0.3, 0.5), (0.3, 0.6, 1), (0.98, 0.8, 0.25))[k]); ctx.fill()

    def fg(self, ctx, lt):
        if lt > 12.2:
            import random
            r = random.Random(5)
            for _ in range(60):
                x0, v, ph = r.uniform(0, 1920), r.uniform(200, 420), r.uniform(0, 6)
                y = -40 + (lt - 12.2) * v
                if y < 1100:
                    ctx.save(); ctx.translate(x0 + math.sin(lt * 3 + ph) * 30, y); ctx.rotate(lt * 4 + ph)
                    ctx.rectangle(-8, -4, 16, 8)
                    ctx.set_source_rgb(*((0.95, 0.3, 0.4), GOLD, (0.3, 0.7, 1), (0.4, 0.85, 0.5))[int(ph * 10) % 4])
                    ctx.fill(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "17 SIGLOS", 960, 170, win(lt, 0.3, 0.7) * (lt < 7.2), 90, GOLD, 12, -3)
        pop_text(ctx, "FECHA EQUIVOCADA", 960, 170, win(lt, 7.3, 7.7) * (lt < 12.2), 84, RED, 12, -3)
        pop_text(ctx, "...Y LA FIESTA MOLA", 960, 170, win(lt, 12.3, 12.7), 90, (1, 1, 1), 12, -3)

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (7.3, S.pop(400, 200, 0.15), 0.6), (10.6, S.pop(700, 500, 0.05), 0.3),
                (12.2, S.boom(0.7), 0.6), (12.25, S.riser(0.4), 0.4)]


SCENES = [Titulo(), Biblia(), Registro(), Teorias(), Concepcion(), Certificado(), Fiesta()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
