"""Vídeo 3 · Gancho + Nº 10 (muñeca) + Nº 9 (dardos) + Nº 8 (bolitas).

Uso: python3 tools/v3_parte1.py gancho|b10|b09|b08 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import (ARM_L, ARM_R, ARMS, S, Scene, hop, kid, main, titulo)  # noqa: E402
from jager import Pose, Trayecto, dance, laugh, pose, reach, run, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win, coins_arc)

WHITE = (1, 1, 1)


# =============================================================================
# GANCHO (35.4 s)
# =============================================================================
class GAtomico(Scene):
    """1950: un niño abre el regalo... uranio de verdad. Radiactivo. Geiger."""
    t0, t1, trans = 0.0, 12.3, "open"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.4:
            p = pose("agachado", self.B, expr="feliz", look_y=0.6)
            return reach(reach(p, "r", (760, 800)), "l", (720, 790)), ARMS
        if lt < 10.6:
            p = pose("flipando", self.B, expr="estrella").copy(hip_lift=hop(lt, 5.5, 50))
            return p, ()
        p = self.B.copy(expr="asustado", look_x=0.8)
        return reach(p, "r", (820, 640)), ARM_R

    def bg(self, ctx, lt):
        V.laboratorio_50s(ctx, lt)
        P.candle_tree(ctx, 1600, 900, lt, bulbs=1.0)

    def mid(self, ctx, lt, jp):
        u = ease_out(win(lt, 5.4, 6.2))
        if lt < 5.4:                                       # regalo envuelto que se agita
            P.gift(ctx, 880, 830 + math.sin(lt * 20) * 3 * win(lt, 1, 5), 2.4, (0.85, 0.2, 0.2))
        V.atomic_kit(ctx, 1080, 900, 0.75 * back(u) if u > 0 else 0.01, u, lt)
        if lt > 9.4:
            glow(ctx, 1080, 760, 420, V.GREEN_RAD, 0.25 + 0.1 * math.sin(lt * 9))

    def front(self, ctx, lt, jp):
        if lt > 10.6:
            jj = world_joints(jp)
            V.geiger(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1], 0.8, lt, win(lt, 10.6, 11.5))

    def cam(self, lt):
        z = lerp(1.0, 1.15, ease(win(lt, 9.3, 10.0)))
        return 960, 560, z, shake_offset(lt, 10 * win(lt, 9.4, 9.6) * (1 - win(lt, 10.0, 10.6)))

    def ui(self, ctx, lt, jp):
        chip(ctx, "NAVIDAD DE 1950", "Estados Unidos", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "URANIO DE VERDAD", 1250, 160, win(lt, 7.0, 7.4) * (lt < 9.4), 84, V.GREEN_RAD, 12, -3)
        stamp(ctx, "RADIACTIVO", 1250, 170, win(lt, 9.4, 9.8), 100, RED, -6)

    def sfx(self):
        clicks = [(10.7 + k * 0.09 + 0.05 * math.sin(k * 7), S.tick(), 0.35) for k in range(16)]
        return [(0.3, S.pop(), 0.4), (5.4, S.pop(300, 1500, 0.2), 0.7), (5.5, S.riser(1.0), 0.4),
                (9.4, S.stamp_hit(), 0.8), (9.4, S.boom(0.9), 0.5)] + clicks


class GAmianto(Scene):
    """Nieve de amianto en el árbol... la que hoy se quita con traje de astronauta."""
    t0, t1, trans = 12.3, 21.0, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.0:
            p = self.B.copy(expr="feliz", torso=4)
            k = math.sin(lt * 8)
            return reach(p, "r", (900, 470 + 25 * k)), ARM_R
        if lt < 5.9:
            return pose("pulgar_arriba", self.B, expr="guino"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt)
        P.candle_tree(ctx, 1150, 900, lt, bulbs=0.8)

    def mid(self, ctx, lt, jp):
        V.flakes(ctx, lt, 50, 900, 1450, 250, 900, alpha=0.95, fibers=win(lt, 4.8, 5.4) * 0.6)

    def front(self, ctx, lt, jp):
        if lt < 5.0:
            jj = world_joints(jp)
            V.snow_box(ctx, jj["hand_r"][0] + 30, jj["hand_r"][1] + 40, 0.55, 140 + 10 * math.sin(lt * 8))
            for k in range(6):
                u = (lt * 2 + k / 6) % 1
                ctx.arc(jj["hand_r"][0] + 90 + 40 * u, jj["hand_r"][1] + 60 + 220 * u, 5, 0, 2 * math.pi)
                ctx.set_source_rgba(1, 1, 1, 1 - u); ctx.fill()
        if lt > 5.9:
            jj = world_joints(jp)
            hx, hy = jj["head"]
            V.hazmat_head(ctx, hx, hy - 10, 0.95 * back(win(lt, 5.9, 6.3)))

    def cam(self, lt):
        return 960, 540, lerp(1.0, 1.1, ease(win(lt, 4.6, 5.2))), (0, 0)

    def ui(self, ctx, lt, jp):
        chip(ctx, "AÑOS 30 Y 40", "nieve para el árbol", 60, 60, win(lt, 0.2, 0.9))
        stamp(ctx, "AMIANTO", 1400, 180, win(lt, 4.7, 5.1), 110, RED, -6)
        pop_text(ctx, "¡SÍ!", 960, 560, win(lt, 5.2, 5.5) * (lt < 5.9), 160, GOLD, 14, 6)

    def sfx(self):
        return [(4.7, S.stamp_hit(), 0.8), (5.2, S.pop(), 0.5), (5.9, S.whoosh(0.4), 0.6), (6.0, S.pop(200, 120, 0.2), 0.5)]


class GPeluche(Scene):
    """1996: un muñeco que se ríe provoca estampidas."""
    t0, t1, trans = 21.0, 27.4, "glitch"
    B = Pose(x=420, ground=920, scale=1.8)

    def jager(self, lt):
        if lt < 3.0:
            return pose("sorpresa", self.B, expr="sorprendido", look_x=1), ()
        f = run(self.B.copy(facing=-1, expr="gritando"), lt * 2.4, -1)
        return f.copy(x=self.B.x - 30 * math.sin(lt * 3)), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt, empty=win(lt, 2.5, 5.5))

    def mid(self, ctx, lt, jp):
        V.tickle_plush(ctx, 1000, 900, 1.05, lt, laugh=1.0, shake=1.0)
        if lt > 2.4:                                       # estampida de adultos
            for k in range(9):
                x = 2100 - (lt - 2.4) * 720 + k * 150
                p = Pose(x=x, ground=930 + (k % 3) * 18, scale=1.5 - (k % 3) * 0.1, facing=-1,
                         expr=("gritando", "enfadado", "flipando")[k % 3])
                draw_extra(ctx, run(p, lt * 3 + k, -1), ("basico", "empleado", "abuela", "jersey")[k % 4])

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 12 * win(lt, 2.4, 3.0))

    def ui(self, ctx, lt, jp):
        chip(ctx, "NAVIDAD DE 1996", "un peluche que se ríe", 60, 60, win(lt, 0.1, 0.8))
        pop_text(ctx, "¡JAJAJA!", 1000, 330, win(lt, 0.6, 1.0) * (lt < 2.6), 90, GOLD, 12, 5)
        stamp(ctx, "ESTAMPIDA", 1400, 230, win(lt, 2.6, 3.0), 110, RED, -6)

    def sfx(self):
        return [(0.6, S.pop(600, 1100), 0.5), (2.4, S.boom(1.4), 0.9), (2.6, S.stamp_hit(), 0.8)]


class GTop(Scene):
    """Diez regalos más peligrosos... y el número uno lo tienes en casa."""
    t0, t1, trans = 27.4, 35.45, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.6:
            return pose("presentar", self.B, expr="picaro"), ()
        if lt < 5.9:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("senalar", self.B, expr="picaro", look_x=0, look_y=0), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        cols = ((0.85, 0.2, 0.2), (0.2, 0.5, 0.85), (0.3, 0.7, 0.35), (0.95, 0.7, 0.2), (0.6, 0.3, 0.8))
        for k in range(10):
            u = win(lt, 0.3 + k * 0.18, 0.6 + k * 0.18)
            if u <= 0:
                continue
            x = 900 + (k % 5) * 190
            y = 600 + (k // 5) * 200
            P.gift(ctx, x, y + 6 * math.sin(lt * 3 + k), 2.2 * back(u), cols[k % 5])
            text_center(ctx, str(10 - k), x, y - 90, 40, WHITE, "Inter Display", outline=6, alpha=u)
        if lt > 4.6:
            g = 0.5 + 0.5 * math.sin(lt * 6)
            glow(ctx, 1280, 400, 260, RED, 0.4 * g)
            text_center(ctx, "?", 1280, 430, 200 * back(win(lt, 4.6, 5.0)), WHITE, "Inter Display", outline=12)

    def cam(self, lt):
        if lt > 5.9:
            return 760, 520, lerp(1.0, 1.45, ease(win(lt, 5.9, 7.2))), (0, 0)
        return 960, 540, 1.0, (0, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LOS 10 REGALOS", 1300, 120, win(lt, 0.2, 0.6) * (lt < 4.6), 86, WHITE, 12, -3)
        pop_text(ctx, "MÁS PELIGROSOS", 1300, 950, win(lt, 1.6, 2.0) * (lt < 4.6), 86, RED, 12, -3)
        pop_text(ctx, "¿LO TIENES EN CASA?", 960, 950, win(lt, 6.0, 6.4), 90, GOLD, 12, -3)
        vignette(ctx, 1920, 1080, 0.3 + 0.4 * win(lt, 6.0, 7.5))
        if lt > 7.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.6, 8.0)); ctx.paint()

    def sfx(self):
        return [(0.3 + k * 0.18, S.pop(500 + k * 60, 1100 + k * 60), 0.35) for k in range(10)] + \
            [(4.6, S.boom(0.9), 0.6), (5.9, S.riser(1.6), 0.5), (7.6, S.boom(1.2), 0.7)]


# =============================================================================
# Nº 10 · LA MUÑECA QUE COMÍA PELO (44.9 s)
# =============================================================================
TABLE_Y = 760


def mesa(ctx, x0=820, x1=1560, y=TABLE_Y):
    ctx.rectangle(x0, y, x1 - x0, 26); ctx.set_source_rgb(0.62, 0.42, 0.25); ctx.fill_preserve()
    ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()
    for lx in (x0 + 30, x1 - 50):
        ctx.rectangle(lx, y + 26, 20, 900 - y - 26); ctx.set_source_rgb(0.50, 0.33, 0.18); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.stroke()


class D_Comia(Scene):
    """1996: muñeca con boca mecánica que masticaba zanahorias. Comía de verdad. Los niños flipaban."""
    t0, t1, trans = 3.2, 13.9, "whip"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.0:
            return pose("presentar", self.B, expr="feliz"), ()
        k = (lt - 4.0) % 2.2
        p = self.B.copy(expr="feliz", torso=6)
        tx = lerp(800, 1010, ease(min(1, k / 0.9)))
        return reach(p, "r", (tx, 560)).copy(hand_r="bola"), ARM_R

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)
        mesa(ctx)

    def mid(self, ctx, lt, jp):
        chew = abs(math.sin(lt * 7)) if lt > 4.6 else 0.2
        V.doll(ctx, 1150, TABLE_Y, 1.05, chew, lt)
        if lt > 9.0:
            for k in range(3):
                kid(ctx, 1450 + k * 150, 900, lt, 1.0, -1, "flipando" if lt > 9.0 else "feliz",
                    bob=9 + k)

    def front(self, ctx, lt, jp):
        if lt > 4.0:
            jj = world_joints(jp)
            k = (lt - 4.0) % 2.2
            bite = win(k, 1.0, 2.1)
            P_x, P_y = jj["hand_r"]
            V.carrot(ctx, P_x, P_y, 1.0, 0, bite)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1996", "una muñeca que come", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "BOCA MECÁNICA", 1150, 260, win(lt, 4.2, 4.6) * (lt < 7.6), 72, WHITE, 10, -3)
        pop_text(ctx, "¡ÑAM ÑAM!", 1150, 260, win(lt, 7.7, 8.1) * (lt < 10.6), 80, GOLD, 10, 4)
        stamp(ctx, "COMÍA DE VERDAD", 1150, 250, win(lt, 10.7, 11.1), 70, RED, -5)

    def sfx(self):
        ch = [(4.6 + k * 0.45, S.stamp_hit(), 0.12) for k in range(20)]
        return ch + [(0.2, S.pop(), 0.4), (10.7, S.stamp_hit(), 0.6)]


class D_Flequillo(Scene):
    """No distinguía una zanahoria... de un flequillo."""
    t0, t1, trans = 13.9, 18.8, "zoom"
    B = Pose(x=880, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.3:
            return pose("explicar", self.B.copy(x=620), expr="pensativo"), ()
        # Jager se inclina... y la muñeca le atrapa el pelo
        tug = win(lt, 3.3, 4.0)
        p = self.B.copy(torso=18 + 6 * math.sin(lt * 14) * tug, expr="gritando", head=10,
                        x=lerp(620, 880, ease(win(lt, 3.0, 3.4))))
        jj = world_joints(p)
        p = reach(p, "l", (jj["head"][0] - 80, jj["head"][1] - 40)).copy(hand_l="abierta")
        return p, ARM_L

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)
        mesa(ctx)

    def mid(self, ctx, lt, jp):
        hair = win(lt, 3.4, 4.0)
        V.doll(ctx, 1200, TABLE_Y, 1.05, abs(math.sin(lt * 9)) if lt > 3.4 else 0.2, lt,
               "loco" if lt > 3.4 else "feliz")
        if hair > 0:
            jj = world_joints(self.jager(lt)[0])
            hx, hy = jj["head"]
            mx, my = 1200, TABLE_Y - 210
            ctx.move_to(hx + 40, hy - 50); ctx.curve_to(hx + 140, hy - 90, mx - 80, my - 40, mx, my)
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(16); ctx.stroke()
            ctx.move_to(hx + 40, hy - 50); ctx.curve_to(hx + 140, hy - 90, mx - 80, my - 40, mx, my)
            ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.set_line_width(10); ctx.stroke()

    def cam(self, lt):
        return lerp(960, 1050, win(lt, 3.3, 3.8)), 520, lerp(1.0, 1.3, ease(win(lt, 3.3, 3.8))), \
            shake_offset(lt, 6 * win(lt, 3.4, 3.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿ZANAHORIA?", 1300, 200, win(lt, 1.0, 1.4) * (lt < 3.3), 80, (1, 0.6, 0.2), 10, -4)
        stamp(ctx, "¿FLEQUILLO?", 1300, 200, win(lt, 3.6, 4.0), 90, RED, -6)

    def sfx(self):
        return [(1.0, S.pop(), 0.4), (3.4, S.glitch_sfx(0.5), 0.7), (3.6, S.stamp_hit(), 0.7)] + \
            [(3.5 + k * 0.2, S.stamp_hit(), 0.15) for k in range(7)]


class D_Quejas(Scene):
    """Empezaron a llegar quejas de niñas con el pelo atrapado; la muñeca seguía masticando."""
    t0, t1, trans = 18.8, 25.6, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("facepalm" if lt > 4.2 else "explicar", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        V.doll(ctx, 1300, 900, 1.3, abs(math.sin(lt * 7)), lt, "loco", hair_in=1.0)
        for k in range(14):                                # cartas de queja cayendo
            u = win(lt, 0.4 + k * 0.32, 1.2 + k * 0.32)
            if u <= 0:
                continue
            x = 900 + (k * 137) % 800
            y = lerp(-100, 820 - (k % 4) * 30, ease_out(u))
            ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(k) * 0.4)
            ctx.rectangle(-60, -40, 120, 80); ctx.set_source_rgb(0.98, 0.96, 0.9); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke()
            ctx.move_to(-60, -40); ctx.line_to(0, 5); ctx.line_to(60, -40); ctx.stroke()
            text_center(ctx, "!", 0, 20, 34, RED, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "QUEJAS", 1300, 140, win(lt, 0.4, 0.8), 100, RED, 12, -4)
        n = int(min(1, lt / 5) * 100)
        text_center(ctx, f"+{n}", 1650, 260, 70, GOLD, "Inter Display", outline=8, alpha=win(lt, 0.8, 1.2))
        pop_text(ctx, "Y SEGUÍA MASTICANDO", 960, 980, win(lt, 4.3, 4.7), 70, WHITE, 10, -2)

    def sfx(self):
        return [(0.4 + k * 0.32, S.pop(300, 600, 0.06), 0.25) for k in range(14)] + [(4.3, S.boom(0.6), 0.4)]


class D_Pilas(Scene):
    """La única forma de pararla era quitarle las pilas."""
    t0, t1, trans = 25.6, 28.8, "cut"
    B = Pose(x=820, ground=900, scale=1.9)

    def jager(self, lt):
        yank = ease_out(win(lt, 1.0, 1.4))
        p = self.B.copy(expr="enfadado" if lt < 1.4 else "chulo", torso=-6 * yank)
        return reach(p, "r", (lerp(1080, 1040, yank), lerp(600, 380, yank))).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)
        mesa(ctx)

    def mid(self, ctx, lt, jp):
        on = lt < 1.2
        V.doll(ctx, 1150, TABLE_Y, 1.05, abs(math.sin(lt * 9)) if on else 0.0, lt, "loco" if on else "feliz")

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        if lt > 1.0:
            V.battery(ctx, jj["hand_r"][0], jj["hand_r"][1] - 10, 1.0, 20)
            for k in range(2):
                u = win(lt, 1.1, 2.2)
                V.battery(ctx, 1100 + k * 60 + 300 * u, 560 - 300 * math.sin(math.pi * u) + 340 * u * u, 0.8, 300 * u + k * 90)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "QUITAR LAS PILAS", 1250, 180, win(lt, 1.2, 1.6), 80, GOLD, 12, -3)

    def sfx(self):
        return [(1.1, S.pop(800, 200, 0.12), 0.7), (1.2, S.whoosh(0.4), 0.5), (2.2, S.clink(), 0.4)]


class D_Reembolso(Scene):
    """La empresa devolvió el dinero y la muñeca desapareció de las tiendas."""
    t0, t1, trans = 28.8, 34.0, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.4:
            return pose("contar", self.B, expr="feliz"), ()
        return pose("saludo", self.B, expr="sonrisa"), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt, empty=win(lt, 2.4, 4.5))

    def mid(self, ctx, lt, jp):
        u = win(lt, 2.4, 4.2)
        x = lerp(1250, 2300, ease(u))
        V.doll(ctx, x, 900, 1.0, 0, lt, "feliz")
        if u > 0:
            P.gift(ctx, x - 140, 820, 1.2)

    def front(self, ctx, lt, jp):
        coins_arc(ctx, lt, 0.4, (1500, 300), (520, 560), 8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TE DEVOLVEMOS EL DINERO", 1200, 160, win(lt, 0.3, 0.7), 70, GOLD, 10, -3)
        stamp(ctx, "RETIRADA", 1450, 420, win(lt, 2.6, 3.0), 100, RED, -8)

    def sfx(self):
        return [(0.4, S.coins(8), 0.6), (2.6, S.stamp_hit(), 0.7), (2.5, S.whoosh(0.6), 0.5)]


class D_Moraleja(Scene):
    """Moraleja: nunca te fíes de un juguete con más hambre que tú."""
    t0, t1, trans = 34.0, 38.0, "zoom"
    B = Pose(x=700, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("explicar_uno", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt > 2.2:                                         # la muñeca asoma por la derecha
            x = lerp(2100, 1600, ease_out(win(lt, 2.2, 2.8)))
            V.doll(ctx, x, 900, 1.2, abs(math.sin(lt * 10)), lt, "loco")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MORALEJA", 1300, 200, win(lt, 0.0, 0.4), 110, GOLD, 12, -4)
        pop_text(ctx, "NO TE FÍES DE UN JUGUETE", 1250, 340, win(lt, 1.0, 1.4), 58, WHITE, 8, -2)
        pop_text(ctx, "CON MÁS HAMBRE QUE TÚ", 1250, 420, win(lt, 1.6, 2.0), 58, WHITE, 8, -2)

    def sfx(self):
        return [(0.0, S.boom(0.7), 0.6), (2.2, S.whoosh(0.4), 0.5)] + [(2.6 + k * 0.2, S.stamp_hit(), 0.12) for k in range(6)]


class D_Lanza(Scene):
    """El siguiente lo vendían para jugar en el jardín... y era básicamente una lanza."""
    t0, t1, trans = 38.0, 44.95, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.4:
            return pose("pulgar_arriba", self.B, expr="feliz"), ()
        if lt < 4.9:
            return pose("sorpresa", self.B, expr="sorprendido", look_y=-0.6).copy(hip_lift=hop(lt, 4.4, 70, 0.4)), ()
        return pose("miedo", self.B, expr="asustado", look_x=1), ()

    def bg(self, ctx, lt):
        V.jardin_50s(ctx, lt)

    def front(self, ctx, lt, jp):
        u = win(lt, 3.8, 4.6)
        if u > 0:
            y = lerp(-200, 900, u * u)
            V.lawn_dart(ctx, 860, y, 2.0, 90)
        if lt > 4.6:
            P.sparks(ctx, 860, 900, win(lt, 4.6, 5.2), 10, 3, (0.5, 0.35, 0.2), 80)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 16 * win(lt, 4.6, 4.75) * (1 - win(lt, 4.75, 5.4)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PARA JUGAR EN EL JARDÍN", 1250, 160, win(lt, 2.0, 2.4) * (lt < 4.6), 66, WHITE, 10, -2)
        stamp(ctx, "UNA LANZA", 1350, 200, win(lt, 4.8, 5.2), 110, RED, -7)
        if lt > 6.5:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.5, 6.9)); ctx.paint()

    def sfx(self):
        return [(3.8, S.whoosh(0.8, False), 0.7), (4.6, S.boom(0.8), 0.8), (4.8, S.stamp_hit(), 0.7)]


# =============================================================================
# Nº 9 · DARDOS DE JARDÍN (53.2 s)
# =============================================================================
class L_Dardo(Scene):
    """Un dardo de casi 30 cm con punta de metal... se lanza muy alto para caer en un aro."""
    t0, t1, trans = 2.9, 13.9, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.6:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 6.0:                                        # carga el brazo
            p = self.B.copy(expr="chulo", torso=-8)
            return reach(p, "r", (430, 640)).copy(hand_r="puno"), ARM_R
        if lt < 7.0:
            u = ease_out(win(lt, 6.0, 6.3))
            p = self.B.copy(expr="feliz", torso=10 * u)
            return reach(p, "r", (lerp(430, 700, u), lerp(640, 300, u))).copy(hand_r="abierta"), ARM_R
        return pose("senalar_arriba", self.B, expr="sorprendido", look_y=-1), ()

    def bg(self, ctx, lt):
        V.jardin_50s(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.ring_target(ctx, 1500, 900, 1.3)
        if lt < 4.6:                                        # infografía del dardo
            u = back(win(lt, 0.2, 0.7))
            V.lawn_dart(ctx, 1250, 650, 3.2 * u, 0)
            if lt > 1.4:
                ctx.move_to(780, 720); ctx.line_to(1250, 720); ctx.set_source_rgb(*RED); ctx.set_line_width(6)
                ctx.stroke()
                text_center(ctx, "≈ 30 cm", 1010, 780, 50, RED, "Inter Display", outline=6, alpha=win(lt, 1.4, 1.8))
            if lt > 2.6:
                glow(ctx, 1250, 650, 60, (1, 1, 1), 0.7)
                text_center(ctx, "PUNTA DE METAL", 1400, 560, 44, WHITE, "Inter Display", outline=6,
                            alpha=win(lt, 2.6, 3.0))

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        if 4.6 <= lt < 6.15:
            V.lawn_dart(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1] - 20, 1.1, -60)
        if lt >= 6.15:
            u = win(lt, 6.15, 10.4)
            x = lerp(700, 1500, u)
            y = 300 - 1400 * math.sin(math.pi * u) * 0.6 + 600 * u
            ang = -60 + 300 * u
            if y > -300:
                V.lawn_dart(ctx, x, y, 1.1, ang)
            if lt > 10.4:
                V.lawn_dart(ctx, 1500, 900, 1.1, 90)

    def cam(self, lt):
        if 6.2 < lt < 10.4:
            u = win(lt, 6.2, 10.4)
            return 960, 540 - 380 * math.sin(math.pi * u), 1.0, (0, 0)
        return 960, 540, 1.0, shake_offset(lt, 10 * win(lt, 10.4, 10.5) * (1 - win(lt, 10.5, 11)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MUY ALTO", 960, 160, win(lt, 7.6, 8.0) * (lt < 10.4), 100, GOLD, 12, -3)
        pop_text(ctx, "¡DENTRO!", 1500, 600, win(lt, 10.4, 10.7), 90, (0.4, 0.9, 0.4), 10, 4)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (6.1, S.whoosh(0.6), 0.6), (7.6, S.riser(2.6), 0.35), (10.4, S.stamp_hit(), 0.8)]


class L_Todo(Scene):
    """¿Qué podía salir mal? Pues todo: en el aro, en el perro, en la cabeza del primo."""
    t0, t1, trans = 13.9, 21.4, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)
    DROPS = ((2.6, 760), (3.0, 1500), (3.3, 1150), (4.6, 1520), (5.3, 1180), (6.1, 1760))

    def jager(self, lt):
        if lt < 1.4:
            return pose("encogerse", self.B, expr="picaro"), ()
        if lt < 2.4:
            return pose("pulgar_arriba", self.B, expr="sonrisa"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=abs(math.sin(lt * 7)) * 20), ()

    def bg(self, ctx, lt):
        V.jardin_50s(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.ring_target(ctx, 1500, 900, 1.3)
        dx = lerp(1150, -300, ease(win(lt, 5.2, 7.0)))
        V.dog(ctx, dx, 905, 1.0, lt, win(lt, 5.0, 5.4), -1 if lt > 5.2 else 1)
        px = lerp(1760, 2400, ease(win(lt, 6.4, 7.4)))
        p = Pose(x=px, ground=900, scale=1.6, facing=-1, expr="asustado" if lt > 6.0 else "feliz")
        draw_extra(ctx, run(p, lt * 3, 1) if lt > 6.4 else pose("saludo", p), "basico")
        if 6.1 < lt < 6.4 + 1.0:
            text_center(ctx, "PRIMO", px, 460, 40, WHITE, "Inter Display", outline=6)

    def front(self, ctx, lt, jp):
        for t, x in self.DROPS:
            u = win(lt, t - 0.5, t)
            if u <= 0:
                continue
            y = lerp(-200, 900, u * u)
            if t == 6.1:
                y = min(y, 900)
            V.lawn_dart(ctx, x, y, 1.1, 90)
            if u >= 1:
                P.sparks(ctx, x, 900, win(lt, t, t + 0.4), 8, int(t * 10), (0.5, 0.35, 0.2), 60)

    def cam(self, lt):
        sh = sum(8 * win(lt, t, t + 0.1) * (1 - win(lt, t + 0.1, t + 0.4)) for t, _ in self.DROPS)
        return 960, 540, 1.0, shake_offset(lt, sh)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿QUÉ PODÍA SALIR MAL?", 1150, 150, win(lt, 0.0, 0.4) * (lt < 1.4), 76, WHITE, 10, -3)
        pop_text(ctx, "TODO", 1150, 150, win(lt, 1.4, 1.7), 130, RED, 14, -5)
        for t, s in ((4.5, "EN EL ARO"), (5.3, "EN EL PERRO"), (6.0, "EN EL PRIMO")):
            pop_text(ctx, s, 1250, 300 + (t - 4.5) * 120, win(lt, t, t + 0.3), 60, GOLD, 10, -3)

    def sfx(self):
        out = [(1.4, S.boom(0.8), 0.6)]
        for t, _ in self.DROPS:
            out += [(t - 0.45, S.whoosh(0.4, False), 0.4), (t, S.stamp_hit(), 0.6)]
        return out + [(5.3, S.pop(1200, 1800, 0.1), 0.4)]


class L_Urgencias(Scene):
    """Durante años hubo miles de visitas a urgencias en EE. UU., la mayoría niños."""
    t0, t1, trans = 21.4, 26.9, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("senalar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.urgencias(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(4):                                # pacientes con tiritas
            u = win(lt, 0.3 + k * 0.5, 0.8 + k * 0.5)
            if u > 0:
                x = 260 + k * 460 - 80
                ctx.save(); ctx.translate(x, 690); ctx.scale(u, u)
                ctx.arc(0, -20, 40, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
                ctx.restore()
                V.bandage(ctx, x, 670, 0.6 * u)
        V.lawn_dart(ctx, 1700, 900, 1.2, 80)
        V.ban_sign(ctx, 1700, 820, 0, 0)

    def ui(self, ctx, lt, jp):
        n = int(lerp(0, 6000, ease_out(win(lt, 0.5, 3.0))))
        pop_text(ctx, f"{n:,}".replace(",", ".") + " VISITAS", 1150, 300, win(lt, 0.5, 0.9), 90, RED, 12, -3)
        pop_text(ctx, "LA MAYORÍA, NIÑOS", 1150, 420, win(lt, 3.6, 4.0), 66, WHITE, 10, -2)
        chip(ctx, "EE. UU.", "en unos pocos años", 60, 60, win(lt, 0.2, 0.9))

    def sfx(self):
        return [(0.5, S.riser(2.5), 0.3), (3.6, S.pop(), 0.5)]


class L_Prohibido(Scene):
    """1988: el gobierno los prohibió. Prohibición total. Vender uno pasó a ser ilegal."""
    t0, t1, trans = 26.9, 37.8, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.9:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 6.9:
            return pose("stop", self.B, expr="enfadado"), ()
        p = self.B.copy(expr="chulo")
        k = abs(math.sin((lt - 6.9) * 5))
        jj = world_joints(p)
        return reach(p, "r", (jj["hip"][0] + 260, jj["hip"][1] - 260 + 120 * k)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        F.parlamento(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.lawn_dart(ctx, 1300, 760, 2.6, 0)
        V.ban_sign(ctx, 1300, 560, 260, back(win(lt, 0.6, 1.1)))

    def front(self, ctx, lt, jp):
        if lt >= 6.9:
            jj = world_joints(jp)
            x, y, a = P.hand_frame(jj, "r")
            P.gavel(ctx, x, y, a - 40, 1.2)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1988", "Estados Unidos", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "NI AVISO", 1350, 960, win(lt, 4.1, 4.4) * (lt < 6.9), 64, WHITE, 8, -2)
        pop_text(ctx, "NI ADVERTENCIA", 1350, 1030, win(lt, 5.2, 5.5) * (lt < 6.9), 64, WHITE, 8, -2)
        stamp(ctx, "PROHIBICIÓN TOTAL", 1300, 200, win(lt, 6.9, 7.3), 86, RED, -6)
        stamp(ctx, "ILEGAL", 1300, 960, win(lt, 8.6, 9.0), 110, RED, 5)

    def sfx(self):
        return [(0.6, S.pop(300, 900, 0.15), 0.5), (6.9, S.stamp_hit(), 0.9), (7.3, S.stamp_hit(), 0.5),
                (7.7, S.stamp_hit(), 0.5), (8.6, S.stamp_hit(), 0.9), (8.6, S.boom(0.8), 0.4)]


class L_Asedio(Scene):
    """El regalo perfecto para tu sobrino: un arma de asedio medieval en versión familiar."""
    t0, t1, trans = 37.8, 46.0, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.8:
            return pose("encogerse", self.B, expr="picaro"), ()
        p = self.B.copy(expr="feliz", torso=8)
        return reach(reach(p, "r", (900, 640)), "l", (860, 660)), ARMS

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1180, ground=900, scale=1.15, facing=-1, expr="estrella" if lt > 3.5 else "feliz")
        draw_extra(ctx, pose("celebrar" if lt > 3.5 else "saludo", p), "basico")
        text_center(ctx, "SOBRINO", 1180, 520, 40, WHITE, "Inter Display", outline=6, alpha=win(lt, 1.0, 1.4))

    def front(self, ctx, lt, jp):
        if lt > 2.8:
            u = back(win(lt, 2.8, 3.3))
            V.lawn_dart(ctx, 980, 640, 3.5 * u, -20)
            ctx.save(); ctx.translate(900, 560)
            for a in (-0.6, 0.6):
                ctx.save(); ctx.rotate(a); ctx.scale(36 * u, 18 * u); ctx.arc(1, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*RED); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3)
            ctx.stroke(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "REGALO PERFECTO", 1250, 150, win(lt, 1.0, 1.4), 76, GOLD, 10, -3)
        stamp(ctx, "ARMA DE ASEDIO", 1300, 300, win(lt, 4.2, 4.6), 84, RED, -6, "versión familiar")

    def sfx(self):
        return [(1.0, S.pop(), 0.5), (2.8, S.pop(400, 1400, 0.15), 0.6), (4.2, S.stamp_hit(), 0.8)]


class L_Bolitas(Scene):
    """Los dardos al menos se veían venir. El siguiente: bolitas de colores... y una droga."""
    t0, t1, trans = 46.0, 53.2, "whip"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.2:
            if 0.6 < lt < 1.4:
                return pose("agachado", self.B, expr="asustado"), ()
            return pose("chulo", self.B, expr="chulo"), ()
        if lt < 5.6:
            return pose("pensando", self.B, expr="pensativo", look_x=1), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        if lt < 2.2:
            V.jardin_50s(ctx, lt)
        else:
            F.fondo_oscuro(ctx, lt, win(lt, 5.6, 6.0))

    def front(self, ctx, lt, jp):
        if lt < 2.2:
            u = win(lt, 0.4, 1.0)
            V.lawn_dart(ctx, lerp(-100, 2100, u), 640 + 40 * math.sin(u * 3), 1.2, 0)
        else:
            u = win(lt, 2.4, 4.0)
            V.beads(ctx, 1050, 560, 8, 6, 18, u, 3)
            if lt > 5.6:
                V.molecule(ctx, 1210, 670, 1.2 * back(win(lt, 5.6, 6.0)), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SE VEÍAN VENIR", 1250, 160, win(lt, 1.2, 1.6) * (lt < 2.2), 76, WHITE, 10, -3)
        pop_text(ctx, "BOLITAS DE COLORES", 1250, 160, win(lt, 2.6, 3.0) * (lt < 5.6), 76, GOLD, 10, -3)
        stamp(ctx, "UNA DROGA", 1250, 200, win(lt, 5.7, 6.1), 110, RED, -6)
        if lt > 6.8:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.8, 7.2)); ctx.paint()

    def sfx(self):
        return [(0.4, S.whoosh(0.6), 0.7)] + [(2.4 + k * 0.1, S.pop(800 + k * 40, 1400, 0.05), 0.2) for k in range(14)] + \
            [(5.6, S.glitch_sfx(0.5), 0.7), (5.7, S.stamp_hit(), 0.8)]


# =============================================================================
# Nº 8 · LAS BOLITAS MÁGICAS (55.3 s)
# =============================================================================
def heart_pat(i, j):
    cx, cy = i - 3.5, j - 2.0
    inside = (cx * cx + (cy * 1.2 - math.sqrt(abs(cx)) * 0.9) ** 2) < 7
    return 0 if inside else 2


class A_Juguete(Scene):
    """2007: bolitas que se pegaban con agua. Bonito, creativo, barato. Juguete del año."""
    t0, t1, trans = 3.1, 17.3, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.0:
            p = self.B.copy(expr="feliz", torso=8)
            k = (lt * 3) % 1
            return reach(p, "r", (lerp(900, 1100, k), lerp(620, 700, math.sin(k * math.pi)))).copy(hand_r="bola"), ARM_R
        if lt < 9.4:
            p = self.B.copy(expr="sonrisa", torso=8)
            return reach(p, "r", (900, 560)).copy(hand_r="puno"), ARM_R
        if lt < 12.0:
            return pose("contar", self.B, expr="feliz"), ()
        return pose("celebrar", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)
        mesa(ctx, 820, 1700)

    def mid(self, ctx, lt, jp):
        V.beads(ctx, 1050, 560, 8, 6, 17, win(lt, 0.3, 5.0), 1, heart_pat, wet=win(lt, 5.2, 5.6) * (lt < 9.0), lt=lt)
        if lt > 12.0:
            P.trophy(ctx, 1500, 640, 1.4 * back(win(lt, 12.0, 12.5)))

    def front(self, ctx, lt, jp):
        if 5.0 <= lt < 9.4:
            jj = world_joints(jp)
            V.spray(ctx, jj["hand_r"][0], jj["hand_r"][1], 1.0, 0, abs(math.sin(lt * 5)))

    def ui(self, ctx, lt, jp):
        chip(ctx, "NAVIDAD DE 2007", "el juguete estrella", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "+ AGUA = SE PEGAN", 1300, 170, win(lt, 5.4, 5.8) * (lt < 9.4), 72, (0.5, 0.8, 1), 10, -3)
        for i, s in enumerate(("BONITO", "CREATIVO", "BARATO")):
            pop_text(ctx, s, 1350, 180 + i * 100, win(lt, 9.6 + i * 0.7, 10.0 + i * 0.7) * (lt < 12.0), 70, GOLD, 10, -3)
        pop_text(ctx, "JUGUETE DEL AÑO", 1450, 300, win(lt, 12.1, 12.5), 76, GOLD, 12, -3)

    def sfx(self):
        return [(0.3 + k * 0.25, S.pop(700 + (k % 5) * 80, 1200, 0.05), 0.2) for k in range(18)] + \
            [(5.4 + k * 0.4, S.whoosh(0.15), 0.15) for k in range(8)] + \
            [(9.6 + i * 0.7, S.pop(), 0.4) for i in range(3)] + [(12.1, S.coins(5), 0.4)]


class A_Tragar(Scene):
    """Unos niños se las tragaron: vómitos, desmayos... algunos en coma."""
    t0, t1, trans = 17.3, 24.8, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.4:
            return pose("sorpresa", self.B, expr="asustado", look_x=1), ()
        return pose("llorar", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        if lt < 2.4:
            V.jugueteria(ctx, lt)
            mesa(ctx, 820, 1700)
        else:
            V.urgencias(ctx, lt)
            ctx.set_source_rgba(0.1, 0, 0.05, 0.3); ctx.paint()

    def mid(self, ctx, lt, jp):
        if lt < 2.4:
            V.beads(ctx, 1050, 560, 8, 6, 17, 1.0 - win(lt, 0.3, 2.0) * 0.4, 1, heart_pat)
            kid(ctx, 1450, 900, lt, 1.1, -1, "feliz", "senalar")
            for k in range(4):                              # bolitas volando a la boca
                u = (lt * 1.4 + k / 4) % 1
                ctx.arc(lerp(1250, 1430, u), lerp(600, 610, u) - 60 * math.sin(math.pi * u), 14, 0, 2 * math.pi)
                ctx.set_source_rgb(*V.BEAD_COLS[k]); ctx.fill()
        else:
            for k in range(3):
                x = 260 + (k + 1) * 460 - 80
                ctx.arc(x, 670, 40, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            # monitor cardiaco
            ctx.rectangle(1400, 300, 380, 220); ctx.set_source_rgb(0.05, 0.08, 0.06); ctx.fill()
            ctx.move_to(1410, 420)
            for k in range(36):
                x = 1410 + k * 10
                ph = (k * 10 + lt * 300) % 180
                y = 420 - (90 if 40 < ph < 50 else (-30 if 50 <= ph < 60 else 0))
                ctx.line_to(x, y)
            ctx.set_source_rgb(0.3, 1, 0.4); ctx.set_line_width(4); ctx.stroke()

    def ui(self, ctx, lt, jp):
        stamp(ctx, "SE LAS TRAGARON", 1250, 160, win(lt, 0.4, 0.8) * (lt < 2.4), 80, RED, -5)
        for i, s in enumerate(("VÓMITOS", "DESMAYOS", "COMA")):
            pop_text(ctx, s, 900, 220 + i * 100, win(lt, 2.8 + i * 1.3, 3.2 + i * 1.3), 70,
                     RED if i == 2 else WHITE, 10, -3)

    def sfx(self):
        beeps = [(2.6 + k * 0.6, S.clink(1800, 0.15), 0.25) for k in range(8)]
        return beeps + [(0.4, S.stamp_hit(), 0.7), (2.4, S.drone(5.0, 50), 0.6)]


class A_Pegamento(Scene):
    """¿Qué había pasado? Cambiaron el pegamento por uno más barato... que en el cuerpo
    se transformaba en algo parecido a una droga sedante. De las peores."""
    t0, t1, trans = 24.8, 37.1, "whip"
    B = Pose(x=460, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.0:
            return pose("pensando", self.B, expr="pensativo"), ()
        if lt < 4.4:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(700, 1050, ease(win(lt, 1.6, 3.0))), 600)).copy(hand_r="bola"), ARM_R
        if lt < 10.8:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("facepalm", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        F.taller(ctx, lt)

    def mid(self, ctx, lt, jp):
        # dos botes de pegamento: el bueno sale, el barato entra
        u = ease(win(lt, 1.6, 3.0))
        for k, (col, lab, x0, x1) in enumerate((((0.3, 0.6, 0.9), "PEGAMENTO", 1100, 1900),
                                                ((0.85, 0.3, 0.3), "BARATO", 2100, 1100))):
            x = lerp(x0, x1, u)
            ctx.save(); ctx.translate(x, 760)
            ctx.rectangle(-60, -200, 120, 200); ctx.set_source_rgb(*col); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()
            ctx.rectangle(-20, -240, 40, 40); ctx.fill()
            text_center(ctx, lab, 0, -100, 24, WHITE, "Inter Display", outline=4)
            ctx.restore()
        if lt > 3.0 and lt < 4.4:
            P.price_tag(ctx, 1300, 450, win(lt, 3.0, 3.4), "BARATO", "-50 %")
        if lt > 4.4:                                       # la molécula se transforma
            m = win(lt, 6.0, 7.5)
            col = tuple(lerp(a, b, m) for a, b in zip((0.5, 0.8, 1.0), (0.75, 0.2, 0.9)))
            V.molecule(ctx, 1350, 450, 1.4, lt, col)
            # silueta de cuerpo
            ctx.save(); ctx.translate(1350, 760)
            ctx.arc(0, -230, 50, 0, 2 * math.pi); ctx.rectangle(-60, -180, 120, 180)
            ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿QUÉ HABÍA PASADO?", 1250, 150, win(lt, 0.0, 0.4) * (lt < 1.2), 76, WHITE, 10, -3)
        pop_text(ctx, "DENTRO DEL CUERPO...", 1350, 160, win(lt, 4.6, 5.0) * (lt < 7.5), 66, WHITE, 10, -3)
        stamp(ctx, "DROGA SEDANTE", 1350, 170, win(lt, 7.6, 8.0), 90, RED, -6)
        pop_text(ctx, "DE LAS PEORES", 1350, 960, win(lt, 10.9, 11.3), 76, RED, 10, -3)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.6, S.whoosh(0.8), 0.5), (3.0, S.coins(3), 0.4), (6.0, S.riser(1.6), 0.4),
                (7.6, S.stamp_hit(), 0.8), (10.9, S.boom(0.8), 0.5)]


class A_Retirada(Scene):
    """Se retiraron millones de unidades en pocos días."""
    t0, t1, trans = 37.1, 40.0, "whip"
    B = Pose(x=1500, ground=900, scale=1.8, facing=-1)

    def jager(self, lt):
        p = self.B.copy(expr="enfadado", torso=-10)
        k = math.sin(lt * 9)
        return reach(p, "l", (1250 + 120 * k, 560)).copy(hand_l="abierta"), ARM_L

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt, empty=win(lt, 0.2, 2.4))

    def mid(self, ctx, lt, jp):
        for k in range(16):                                # cajas volando fuera
            u = win(lt, 0.2 + k * 0.12, 1.2 + k * 0.12)
            if 0 < u < 1:
                x = lerp(1200, -200, u)
                y = 600 - 300 * math.sin(math.pi * u) + (k % 4) * 60
                ctx.save(); ctx.translate(x, y); ctx.rotate(u * 6 + k)
                ctx.rectangle(-40, -50, 80, 100); ctx.set_source_rgb(*V.BEAD_COLS[k % 6]); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MILLONES", 760, 200, win(lt, 0.3, 0.7), 120, RED, 14, -4)
        pop_text(ctx, "EN POCOS DÍAS", 760, 330, win(lt, 1.4, 1.8), 64, WHITE, 10, -3)

    def sfx(self):
        return [(0.2 + k * 0.12, S.whoosh(0.2), 0.2) for k in range(12)] + [(0.3, S.boom(0.7), 0.5)]


class A_Fugitivo(Scene):
    """Al año siguiente volvieron con otro nombre y sabor amargo... como un fugitivo."""
    t0, t1, trans = 40.0, 49.7, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.5:
            return pose("mirar_lejos", self.B, expr="pensativo", look_x=1), ()
        if lt < 6.2:
            return pose("sorpresa", self.B, expr="sorprendido", look_x=1), ()
        return pose("senalar", self.B, expr="riendo"), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)

    def mid(self, ctx, lt, jp):
        x = lerp(2200, 1250, ease_out(win(lt, 0.3, 2.0)))
        bob = abs(math.sin(lt * 6)) * 10 * (lt < 2.0)
        V.fugitive_box(ctx, x, 880 - bob, 1.5, back(win(lt, 2.6, 3.0)), back(win(lt, 2.3, 2.7)),
                       "BOLITAS" if lt < 3.2 else "BOLITAS 2")
        if 3.6 < lt < 6.2:                                 # lengua de Jager probando: amargo
            text_center(ctx, "PUAJ", 820, 420, 60, (0.5, 0.8, 0.3), "Inter Display", outline=8, alpha=win(lt, 4.2, 4.5))
        if lt > 6.2:                                       # cartel de SE BUSCA
            u = back(win(lt, 6.2, 6.7))
            ctx.save(); ctx.translate(1650, 380); ctx.scale(u, u); ctx.rotate(0.05)
            ctx.rectangle(-150, -200, 300, 400); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "SE BUSCA", 0, -140, 48, (0.3, 0.15, 0.08), "Inter Display", outline=0)
            V.beads(ctx, -70, -60, 5, 4, 13, 1.0, 2)
            text_center(ctx, "ALIAS: OTRO NOMBRE", 0, 150, 22, (0.3, 0.15, 0.08), "Inter", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AL AÑO SIGUIENTE...", 1200, 150, win(lt, 0.1, 0.5) * (lt < 2.5), 70, WHITE, 10, -3)
        pop_text(ctx, "OTRO NOMBRE", 1200, 150, win(lt, 2.6, 3.0) * (lt < 4.0), 80, GOLD, 10, -3)
        pop_text(ctx, "SABOR AMARGO", 1200, 150, win(lt, 4.0, 4.4) * (lt < 6.2), 80, (0.5, 0.85, 0.3), 10, -3)
        pop_text(ctx, "COMO UN FUGITIVO", 960, 980, win(lt, 6.4, 6.8), 76, WHITE, 10, -2)

    def sfx(self):
        return [(0.3, S.whoosh(0.7, False), 0.5), (2.3, S.pop(), 0.5), (2.6, S.pop(500, 900), 0.5),
                (4.2, S.glitch_sfx(0.3), 0.4), (6.2, S.stamp_hit(), 0.7)]


class A_Detective(Scene):
    """Lo siguiente: un juguete para pequeños detectives... con amianto."""
    t0, t1, trans = 49.7, 55.4, "zoom"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="picaro" if lt < 4.6 else "asustado", torso=6)
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 120, jj["head"][1] + 20)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, win(lt, 4.6, 5.0) * 0.6)

    def mid(self, ctx, lt, jp):
        V.detective_kit(ctx, 1300, 860, 1.4 * back(win(lt, 1.8, 2.3)) + 0.01, win(lt, 2.4, 3.2))
        if lt > 4.6:
            V.dust_cloud(ctx, 1300, 600, win(lt, 4.6, 5.6), lt)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        x, y, a = P.hand_frame(jj, "r")
        P.magnifier(ctx, x + 10, y - 40, 1.1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PEQUEÑOS DETECTIVES", 1300, 160, win(lt, 2.0, 2.4) * (lt < 4.6), 72, GOLD, 10, -3)
        stamp(ctx, "CON AMIANTO", 1300, 200, win(lt, 4.7, 5.1), 100, RED, -6)
        if lt > 5.3:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.3, 5.6)); ctx.paint()

    def sfx(self):
        return [(1.8, S.pop(400, 1200, 0.15), 0.5), (4.6, S.glitch_sfx(0.5), 0.7), (4.7, S.stamp_hit(), 0.8)]


BLOQUES = {
    "gancho": ("salida/voz3/b00_gancho.mp3", "salida/v3_gancho.mp4", [GAtomico(), GAmianto(), GPeluche(), GTop()]),
    "b10": ("salida/voz3/b10.mp3", "salida/v3_b10.mp4",
            [titulo(10, "LA MUÑECA\nQUE COMÍA", V.jugueteria, 3.2), D_Comia(), D_Flequillo(), D_Quejas(), D_Pilas(),
             D_Reembolso(), D_Moraleja(), D_Lanza()]),
    "b09": ("salida/voz3/b09.mp3", "salida/v3_b09.mp4",
            [titulo(9, "DARDOS\nDE JARDÍN", V.jardin_50s, 2.9), L_Dardo(), L_Todo(), L_Urgencias(), L_Prohibido(),
             L_Asedio(), L_Bolitas()]),
    "b08": ("salida/voz3/b08.mp3", "salida/v3_b08.mp4",
            [titulo(8, "LAS BOLITAS\nMÁGICAS", V.jugueteria, 3.1), A_Juguete(), A_Tragar(), A_Pegamento(), A_Retirada(),
             A_Fugitivo(), A_Detective()]),
}

if __name__ == "__main__":
    main(BLOQUES)
