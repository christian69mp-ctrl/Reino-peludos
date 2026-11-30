"""Vídeo 3 · Nº 3 (peluche) + Nº 2 (patinetes) + Nº 1 (luces) + cierre.

Uso: python3 tools/v3_parte3.py b03|b02|b01|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import (ARM_L, ARM_R, ARMS, S, Scene, hop, kid, main, titulo)  # noqa: E402
from jager import Pose, Trayecto, pose, reach, run, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win)

WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
KINDS = ("basico", "empleado", "abuela", "jersey")


def stampede(ctx, lt, t0, speed=760, n=9, x0=2100, ground=930, s=1.5, facing=-1):
    if lt < t0:
        return
    for k in range(n):
        x = x0 + facing * (lt - t0) * speed - facing * k * 150
        p = Pose(x=x, ground=ground + (k % 3) * 18, scale=s - (k % 3) * 0.1, facing=facing,
                 expr=("gritando", "enfadado", "flipando")[k % 3])
        draw_extra(ctx, run(p, lt * 3 + k, facing), KINDS[k % 4])


def pedestal(ctx, x, ground, w=260, h=180):
    ctx.rectangle(x - w / 2, ground - h, w, h); ctx.set_source_rgb(0.92, 0.88, 0.80); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(x - w / 2 - 15, ground - h - 20, w + 30, 20); ctx.set_source_rgb(0.85, 0.15, 0.2); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.stroke()


# =============================================================================
# Nº 3 · EL MUÑECO DE LAS COSQUILLAS (51.4 s)
# =============================================================================
class T_Peluche(Scene):
    """1996: un peluche rojo que se ríe con cosquillas: el juguete más buscado del planeta."""
    t0, t1, trans = 3.2, 12.3, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.4:
            return pose("presentar", self.B, expr="feliz"), ()
        p = self.B.copy(expr="riendo", torso=8)
        k = math.sin(lt * 18)
        return reach(p, "r", (1040 + 20 * k, 580 + 14 * k)).copy(hand_r="dedo"), ARM_R

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)

    def mid(self, ctx, lt, jp):
        pedestal(ctx, 1150, 900)
        lg = win(lt, 2.5, 2.8)
        V.tickle_plush(ctx, 1150, 700, 0.95, lt, lg, lg)
        for k in range(3):
            glow(ctx, 1150, 450, 240, GOLD, 0.15 * (lt > 6.0))

    def ui(self, ctx, lt, jp):
        chip(ctx, "NAVIDAD DE 1996", "un peluche rojo", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "¡JAJAJA!", 1450, 330, win(lt, 2.7, 3.0) * (lt < 6.0), 90, GOLD, 12, 5)
        pop_text(ctx, "EL MÁS BUSCADO", 1300, 170, win(lt, 6.2, 6.6), 86, GOLD, 12, -3)
        pop_text(ctx, "DEL PLANETA", 1300, 270, win(lt, 7.0, 7.4), 70, WHITE, 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (2.7, S.pop(600, 1100), 0.5), (6.2, S.coins(5), 0.4), (7.0, S.boom(0.6), 0.4)]


def ad_screen(lt):
    def draw(ctx):
        ctx.rectangle(-150, -110, 300, 220); ctx.set_source_rgb(0.98, 0.85, 0.3); ctx.fill()
        V.tickle_plush(ctx, 0, 100, 0.55, lt, 1.0, 0.4)
        text_center(ctx, "¡NUEVO!", 80, -70, 32, RED, "Inter Display", outline=4)
    return draw


class T_Tele(Scene):
    """Lo anuncian en la tele, se agota y los padres entran en modo supervivencia."""
    t0, t1, trans = 12.3, 17.9, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.2:
            return pose("senalar", self.B, expr="sorprendido"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 3.3, 40)), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt, empty=win(lt, 1.6, 3.0))

    def mid(self, ctx, lt, jp):
        if lt < 3.2:
            V.tv_set(ctx, 1150, 560, 1.2, 1.0, ad_screen(lt), lt)
        stampede(ctx, lt, 3.2, 900, 10)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EN LA TELE", 1550, 200, win(lt, 0.2, 0.6) * (lt < 1.6), 70, WHITE, 10, -3)
        V.sold_out(ctx, 1550, 220, win(lt, 1.7, 2.1) * (lt < 3.3))
        stamp(ctx, "MODO SUPERVIVENCIA", 1200, 220, win(lt, 3.4, 3.8), 80, RED, -6)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 10 * win(lt, 3.2, 3.6))

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (1.7, S.stamp_hit(), 0.7), (3.2, S.boom(1.2), 0.8), (3.4, S.stamp_hit(), 0.6)]


class T_Peleas(Scene):
    """Peleas en los pasillos, gente durmiendo en la puerta, reventas por cientos de dólares."""
    t0, t1, trans = 17.9, 26.0, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 1.9:
            return pose("flipando", self.B, expr="flipando"), ()
        if lt < 4.3:
            return pose("bostezar", self.B, expr="bostezo"), ()
        return pose("contar", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        if lt < 1.9:
            V.jugueteria(ctx, lt, empty=0.9)
        elif lt < 4.3:
            V.calle_tienda(ctx, lt, 0.3)
        else:
            F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 1.9:                                         # tirón de peluche
            k = math.sin(lt * 9) * 30
            V.tickle_plush(ctx, 1150 + k, 760, 0.6, lt, 1.0, 0.6)
            for sgn, kind in ((-1, "jersey"), (1, "empleado")):
                p = Pose(x=1150 + sgn * 260 + k, ground=920, scale=1.6, facing=-sgn, expr="enfadado", torso=-sgn * 12)
                p = reach(reach(p, "r", (1150 + k - sgn * 70, 600)), "l", (1150 + k - sgn * 60, 640))
                draw_extra(ctx, p, kind)
        elif lt < 4.3:
            for k in range(4):
                V.sleeping_bag(ctx, 800 + k * 300, 870, 1.0, lt + k, ((0.35, 0.55, 0.85), (0.85, 0.35, 0.35),
                                                                     (0.4, 0.7, 0.4), (0.8, 0.6, 0.2))[k])
        else:
            V.tickle_plush(ctx, 1000, 820, 0.8, lt, 0.5, 0)
            P.price_tag(ctx, 1450, 400, win(lt, 0.0 + 4.3, 4.7), "30 $", "precio")
            if lt > 5.4:
                ctx.move_to(1300, 330); ctx.line_to(1620, 470); ctx.set_source_rgb(*RED); ctx.set_line_width(14)
                ctx.stroke()
                V.money_stack(ctx, 1500, 820, 1.5, int(lerp(1, 14, win(lt, 5.4, 7.0))))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PELEAS", 1150, 200, win(lt, 0.1, 0.5) * (lt < 1.9), 110, RED, 12, -4)
        pop_text(ctx, "DURMIENDO EN LA PUERTA", 1150, 160, win(lt, 2.0, 2.4) * (lt < 4.3), 66, WHITE, 10, -3)
        pop_text(ctx, "REVENTA: CIENTOS", 1150, 160, win(lt, 5.4, 5.8), 80, GOLD, 10, -3)

    def sfx(self):
        return [(0.1, S.stamp_hit(), 0.6), (0.6, S.whoosh(0.3), 0.3), (1.2, S.whoosh(0.3), 0.3),
                (1.9, S.whoosh(0.5), 0.5), (4.3, S.whoosh(0.5), 0.5), (5.4, S.coins(10), 0.5)]


class T_Empleado(Scene):
    """Un empleado reponiendo muñecos fue arrollado por la multitud: espalda, rodilla y mandíbula. Por un peluche."""
    t0, t1, trans = 26.0, 40.2, "whip"

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.6)
        if lt < 7.6:
            return pose("explicar", B, expr="hablando"), ()
        if lt < 11.7:
            return pose("contar", B, expr="nervioso"), ()
        return pose("facepalm", B, expr="triste"), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt, empty=0.6)

    def mid(self, ctx, lt, jp):
        flat = win(lt, 3.4, 3.6)
        if flat <= 0:
            p = Pose(x=1150, ground=900, scale=1.6, facing=1, expr="feliz")
            k = (lt * 0.8) % 1
            p = reach(p, "r", (1350, lerp(700, 480, k)))
            draw_extra(ctx, p, "empleado")
            V.tickle_plush(ctx, 1360, lerp(760, 540, k), 0.35, lt)
        else:                                                # tumbado en el suelo
            ctx.save(); ctx.translate(1150, 890); ctx.rotate(-math.pi / 2 * flat)
            p = Pose(x=0, ground=0, scale=1.6, expr="mareado")
            draw_extra(ctx, pose("mareado", p, expr="mareado"), "empleado")
            ctx.restore()
            if lt > 7.6:
                for i, (bx, by) in enumerate(((1050, 860), (1250, 880), (1380, 830))):
                    if lt > 7.8 + i * 1.0:
                        V.bandage(ctx, bx, by, 1.0, -20 + i * 30)
            for k in range(3):                               # estrellitas
                a = lt * 4 + k * 2.1
                text_center(ctx, "★", 1380 + math.cos(a) * 60, 800 + math.sin(a) * 20, 30, GOLD, "Inter", outline=3)
        stampede(ctx, lt, 2.6, 1200, 11, 2200, 930, 1.5)

    def ui(self, ctx, lt, jp):
        chip(ctx, "UNA GRAN SUPERFICIE", "un empleado reponiendo", 60, 60, win(lt, 0.2, 0.9))
        stamp(ctx, "ARROLLADO", 1250, 230, win(lt, 3.6, 4.0) * (lt < 7.6), 100, RED, -6)
        for i, s in enumerate(("ESPALDA", "RODILLA", "MANDÍBULA")):
            pop_text(ctx, "✗ " + s, 1250, 200 + i * 95, win(lt, 7.8 + i * 1.0, 8.2 + i * 1.0) * (lt < 11.7), 64, RED, 10, -2)
        pop_text(ctx, "POR UN PELUCHE", 1150, 200, win(lt, 11.8, 12.2), 86, GOLD, 12, -3)
        pop_text(ctx, "QUE DICE «JAJAJA»", 1150, 310, win(lt, 12.6, 13.0), 70, WHITE, 10, -3)

    def sfx(self):
        return [(2.6, S.boom(1.4), 0.8), (3.4, S.stamp_hit(), 0.8), (3.6, S.stamp_hit(), 0.6)] + \
            [(7.8 + i, S.stamp_hit(), 0.5) for i in range(3)] + [(11.8, S.pop(600, 1100), 0.5)]


class T_Adultos(Scene):
    """El muñeco no era peligroso. Los adultos, sí."""
    t0, t1, trans = 40.2, 43.1, "cut"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("encogerse" if lt < 1.8 else "senalar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.4 * (lt > 1.8))

    def mid(self, ctx, lt, jp):
        if lt < 1.8:
            V.tickle_plush(ctx, 1250, 880, 1.0, lt, 1.0, 0.3)
        else:
            for k in range(7):
                p = Pose(x=950 + k * 140, ground=900, scale=1.5, facing=-1, expr=("enfadado", "gritando")[k % 2])
                draw_extra(ctx, pose("biceps" if k % 2 else "jarras", p, expr=("enfadado", "gritando")[k % 2]), KINDS[k % 4])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "INOFENSIVO", 1250, 200, win(lt, 0.1, 0.5) * (lt < 1.8), 90, (0.4, 0.95, 0.5), 12, -3)
        stamp(ctx, "LOS ADULTOS", 1300, 200, win(lt, 1.9, 2.3), 110, RED, -5)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (1.9, S.stamp_hit(), 0.9), (1.9, S.boom(0.8), 0.5)]


class T_Ardiendo(Scene):
    """La locura no ha parado: el siguiente no te atropellaba... te esperaba en el salón para arder."""
    t0, t1, trans = 43.1, 51.45, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.4:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 6.4, 60)), ()

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt, 0.5 * win(lt, 5.4, 6.4), win(lt, 6.2, 7.5))

    def mid(self, ctx, lt, jp):
        V.hoverboard(ctx, 1150, 860, 1.4, 0, lt, win(lt, 6.2, 7.6), 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO HA PARADO", 1250, 170, win(lt, 0.1, 0.5) * (lt < 2.4), 80, WHITE, 10, -3)
        pop_text(ctx, "TE ESPERABA EN EL SALÓN", 1250, 170, win(lt, 5.5, 5.9) * (lt < 6.4), 66, GOLD, 10, -3)
        stamp(ctx, "ARDIENDO", 1250, 180, win(lt, 6.5, 6.9), 110, RED, -6)
        if lt > 7.9:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.9, 8.3)); ctx.paint()

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (6.2, S.whoosh(0.8, False), 0.6), (6.3, S.boom(1.0), 0.6), (6.5, S.stamp_hit(), 0.8)]


# =============================================================================
# Nº 2 · LOS PATINETES QUE ARDÍAN (49.2 s)
# =============================================================================
class H_Futuro(Scene):
    """2015: una tabla con dos ruedas que se mueve sola. Parecía el futuro. Todo el mundo quería uno."""
    t0, t1, trans = 3.1, 13.5, "whip"

    def jager(self, lt):
        x = 960 + 500 * math.sin(lt * 0.7)
        lean = 8 * math.cos(lt * 0.7)
        B = Pose(x=x, ground=830, scale=1.8, expr="estrella" if lt > 7.0 else "feliz", torso=lean)
        return pose("chulo" if lt < 7.0 else "doble_pulgar", B, torso=lean), ()

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 8.6:
            for k in range(5):
                x = 260 + k * 360
                if abs(x - jp.x) < 220:
                    continue
                p = Pose(x=x, ground=1000, scale=1.0, facing=1 if x < jp.x else -1, expr="enamorado")
                draw_extra(ctx, pose("celebrar", p, expr="enamorado").copy(hip_lift=abs(math.sin(lt * 7 + k)) * 14), KINDS[k % 4])

    def front(self, ctx, lt, jp):
        V.hoverboard(ctx, jp.x, 880, 1.1, 6 * math.cos(lt * 0.7), lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "NAVIDAD DE 2015", "el regalo del año", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "SE MUEVE SOLA", 960, 170, win(lt, 2.4, 2.8) * (lt < 7.2), 80, WHITE, 10, -3)
        pop_text(ctx, "EL FUTURO", 960, 170, win(lt, 7.3, 7.7) * (lt < 8.7), 110, GOLD, 12, -3)
        pop_text(ctx, "TODOS QUERÍAN UNO", 960, 170, win(lt, 8.8, 9.2), 80, GOLD, 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (0.5, S.riser(2.0), 0.2), (7.3, S.coins(4), 0.4), (8.8, S.pop(), 0.5)]


class H_Baterias(Scene):
    """Copias baratas con baterías malas: al cargar se calentaban... y empezaban a arder."""
    t0, t1, trans = 13.5, 23.45, "zoom"
    B = Pose(x=460, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.7:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 8.2:
            return pose("pensando", self.B, expr="nervioso"), ()
        return pose("miedo", self.B.copy(x=lerp(460, 300, win(lt, 8.2, 8.6))), expr="gritando").copy(
            hip_lift=hop(lt, 8.2, 70, 0.4)), ()

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt, 0.3 * win(lt, 8.2, 9.0), win(lt, 8.6, 9.9) * 0.7)

    def mid(self, ctx, lt, jp):
        heat = win(lt, 4.7, 8.2)
        V.hoverboard(ctx, 1150, 860, 1.4, 0, lt, win(lt, 8.2, 9.4), 1 - heat * 0.5)
        ctx.move_to(1290, 850); ctx.curve_to(1400, 880, 1450, 880, 1500, 880)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        V.charger(ctx, 1530, 870, 1.0, heat, lt)
        V.thermometer(ctx, 1750, 760, 1.0, 0.15 + 0.85 * heat)
        if lt < 4.7:
            V.battery(ctx, 1150, 560, 2.0 * back(win(lt, 0.4, 0.8)))
            P.price_tag(ctx, 1350, 480, win(lt, 1.6, 2.0), "BARATA", "imitación")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "COPIAS BARATAS", 1150, 160, win(lt, 0.2, 0.6) * (lt < 4.7), 80, WHITE, 10, -3)
        pop_text(ctx, "SE CALENTABAN...", 1150, 160, win(lt, 4.8, 5.2) * (lt < 8.2), 80, (1, 0.6, 0.2), 10, -3)
        stamp(ctx, "¡FUEGO!", 1150, 180, win(lt, 8.3, 8.7), 120, RED, -6)

    def sfx(self):
        return [(0.4, S.pop(), 0.4), (1.6, S.stamp_hit(), 0.4), (4.8, S.riser(3.2), 0.4),
                (8.2, S.boom(1.2), 0.8), (8.3, S.whoosh(0.8, False), 0.6)]


class H_Mundo(Scene):
    """Incendios en varios países, aerolíneas que los prohíben, tiendas online que los retiran."""
    t0, t1, trans = 23.45, 31.0, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 2.6:
            return pose("senalar", self.B, expr="sorprendido"), ()
        if lt < 4.8:
            return pose("stop", self.B, expr="enfadado"), ()
        return pose("contar", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        F.mapa(ctx, lt, 0.0, (0.0, 0.0)) if lt < 2.6 else F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 2.6:
            for k, (x, y) in enumerate(((560, 380), (980, 330), (1100, 420), (1500, 520), (1700, 360), (800, 600))):
                u = win(lt, 0.2 + k * 0.25, 0.6 + k * 0.25)
                if u > 0:
                    P.fire(ctx, x, y, 80, 110 * back(u), lt, 1.0, k)
        elif lt < 4.8:
            V.plane(ctx, lerp(2200, 1250, ease_out(win(lt, 2.6, 3.4))), 480, 1.3, -4)
            V.hoverboard(ctx, 1250, 760, 0.8, 0, lt)
            V.ban_sign(ctx, 1250, 740, 150, back(win(lt, 3.3, 3.7)))
        else:
            V.browser_window(ctx, 1200, 540, 900, 560, win(lt, 4.8, 5.2), lt, win(lt, 5.4, 6.8))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "INCENDIOS", 1150, 150, win(lt, 0.2, 0.6) * (lt < 2.6), 100, RED, 12, -3)
        pop_text(ctx, "PROHIBIDOS EN AVIONES", 1150, 150, win(lt, 2.8, 3.2) * (lt < 4.8), 72, WHITE, 10, -3)
        pop_text(ctx, "RETIRADOS DE GOLPE", 1150, 160, win(lt, 5.0, 5.4), 72, GOLD, 10, -3)

    def sfx(self):
        return [(0.2 + k * 0.25, S.whoosh(0.3, False), 0.3) for k in range(6)] + \
            [(2.6, S.whoosh(1.0), 0.5), (3.3, S.stamp_hit(), 0.7), (4.8, S.pop(), 0.5)] + \
            [(5.4 + k * 0.45, S.stamp_hit(), 0.5) for k in range(3)]


class H_Video(Scene):
    """Vídeos de gente viendo su regalo de Navidad echando humo en mitad del salón."""
    t0, t1, trans = 31.0, 35.6, "glitch"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="flipando")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 140, jj["head"][1] + 60)), ARM_R

    def bg(self, ctx, lt):
        F.phone(ctx, lt, 0.0, int(lerp(1000, 2_000_000, win(lt, 0.3, 4.0))))

    def mid(self, ctx, lt, jp):
        from jager.fondos import PHONE
        from jager.fx import rounded
        x, y, w, h = PHONE
        ctx.save(); rounded(ctx, x, y + 70, w, h - 200, 10); ctx.clip()
        sc = (h - 200) / 1080
        ctx.translate(x + w / 2 - 1000 * sc, y + 70); ctx.scale(sc, sc)
        V.salon_90(ctx, lt, 0.3, 0.6)
        V.hoverboard(ctx, 960, 860, 2.0, 0, lt, 0.8, 0.5)
        ctx.restore()

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        x, y, a = P.hand_frame(jj, "r")
        P.small_phone(ctx, x + 10, y - 20, -10, 1.0, True, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VIRAL", 1550, 300, win(lt, 1.0, 1.4), 100, RED, 12, -6)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (1.0, S.stamp_hit(), 0.6)] + [(1.5 + k * 0.3, S.pop(900, 1500, 0.05), 0.2) for k in range(8)]


class H_Ironia(Scene):
    """Pasamos de la nieve que no ardía... al juguete que ardía solo."""
    t0, t1, trans = 35.6, 42.6, "whip"
    B = Pose(x=960, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.6:
            return pose("senalar_izq", self.B, expr="picaro"), ()
        return pose("senalar", self.B, expr="riendo"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.snow_box(ctx, 420, 860, 1.5 * back(win(lt, 0.6, 1.1)) + 0.01)
        V.flakes(ctx, lt, 30, 220, 620, 300, 860, alpha=0.9, fibers=0.5)
        if lt > 5.0:
            V.hoverboard(ctx, 1500, 860, 1.2, 0, lt, win(lt, 5.1, 5.8), 0.5)
        elif lt > 3.6:
            V.hoverboard(ctx, 1500, 860, 1.2 * back(win(lt, 3.6, 4.1)), 0, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ARDÍA", 420, 300, win(lt, 1.6, 2.0), 80, (0.5, 0.8, 1), 10, -3)
        pop_text(ctx, "ARDÍA SOLO", 1500, 300, win(lt, 5.2, 5.6), 80, (1, 0.5, 0.15), 10, -3)

    def sfx(self):
        return [(0.6, S.pop(), 0.5), (3.6, S.pop(), 0.5), (5.1, S.whoosh(0.8, False), 0.6), (5.2, S.boom(0.7), 0.5)]


class H_Uno(Scene):
    """Y ahora el número uno: lo tienes en casa, colgado de tu árbol."""
    t0, t1, trans = 42.6, 49.25, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.8:
            return pose("presentar", self.B, expr="picaro"), ()
        return pose("senalar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1300, 900, lt, bulbs=1.0 if lt < 3.8 else 0.7 + 0.3 * math.sin(lt * 20))

    def cam(self, lt):
        z = lerp(1.0, 1.5, ease(win(lt, 3.8, 6.0)))
        return lerp(960, 1300, ease(win(lt, 3.8, 6.0))), lerp(540, 560, ease(win(lt, 3.8, 6.0))), z, (0, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL NÚMERO 1", 1250, 140, win(lt, 0.0, 0.4) * (lt < 3.8), 100, GOLD, 12, -3)
        pop_text(ctx, "COLGADO DE TU ÁRBOL", 960, 980, win(lt, 4.0, 4.4), 80, WHITE, 10, -3)
        if lt > 6.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.2, 6.6)); ctx.paint()

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6), (3.8, S.riser(2.2), 0.5), (6.2, S.boom(1.0), 0.6)]


# =============================================================================
# Nº 1 · LAS LUCES DEL ÁRBOL (71.8 s)
# =============================================================================
class U_Velas(Scene):
    """Antes de la electricidad: velas de verdad en un árbol seco, en casa de madera. Cubo de agua como adorno."""
    t0, t1, trans = 2.9, 18.5, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.8:
            p = self.B.copy(expr="feliz", torso=4)
            return reach(p, "r", (860, 560)), ARM_R
        if lt < 9.1:
            return pose("explicar", self.B, expr="nervioso"), ()
        if lt < 11.0:
            return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 9.2, 50)), ()
        return pose("presentar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.35)

    def mid(self, ctx, lt, jp):
        burn = win(lt, 9.1, 10.0) * (1 - win(lt, 11.0, 11.6))
        P.candle_tree(ctx, 1150, 900, lt, burn, lit=int(min(7, 1 + lt * 1.5)))
        if lt > 11.0:
            P.bucket(ctx, 1500, 900, 1.4 * back(win(lt, 11.0, 11.5)))
            if lt > 12.0:                                 # lacito de adorno en el cubo
                ctx.save(); ctx.translate(1500, 820)
                for a in (-0.6, 0.6):
                    ctx.save(); ctx.rotate(a); ctx.scale(30, 15); ctx.arc(1, 0, 1, 0, 2 * math.pi); ctx.restore()
                ctx.set_source_rgb(*RED); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
                ctx.restore()

    def front(self, ctx, lt, jp):
        if lt < 4.8:
            jj = world_joints(jp)
            x, y, a = P.hand_frame(jj, "r")
            P.match(ctx, x, y, a, 1.0, True, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "ANTES DE LA ELECTRICIDAD", "el árbol se iluminaba así", 60, 60, win(lt, 0.2, 0.9), 700)
        for i, s in enumerate(("VELAS", "ÁRBOL SECO", "CASA DE MADERA")):
            pop_text(ctx, s, 1550, 220 + i * 90, win(lt, 4.9 + i * 1.1, 5.3 + i * 1.1) * (lt < 9.1), 64, GOLD, 10, -3)
        stamp(ctx, "INCENDIOS", 1300, 200, win(lt, 9.2, 9.6) * (lt < 11.0), 100, RED, -6)
        pop_text(ctx, "PARTE DE LA DECORACIÓN", 1250, 200, win(lt, 12.2, 12.6), 64, WHITE, 10, -3)

    def sfx(self):
        return [(0.3, S.whoosh(0.3), 0.3)] + [(4.9 + i * 1.1, S.pop(), 0.4) for i in range(3)] + \
            [(9.1, S.whoosh(0.8, False), 0.6), (9.2, S.stamp_hit(), 0.8), (11.0, S.clink(1500), 0.4)]


class U_Electricas(Scene):
    """Las luces eléctricas parecían la salvación. Pero eran carísimas y necesitaban electricista."""
    t0, t1, trans = 18.5, 27.9, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.6:
            return pose("celebrar", self.B, expr="estrella"), ()
        return pose("contar", self.B, expr="aburrido"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.4)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1100, 900, lt, bulbs=win(lt, 0.3, 1.2))
        if lt > 2.0:
            glow(ctx, 1100, 520, 380, (1, 0.95, 0.7), 0.15)
        if lt > 4.6:
            P.price_tag(ctx, 1550, 340, win(lt, 4.6, 5.0), "CARÍSIMAS", "1900")
            p = Pose(x=1580, ground=900, scale=1.5, facing=-1, expr="chulo")
            if lt > 6.5:
                draw_extra(ctx, pose("pulgar_arriba", p.copy(x=lerp(2100, 1580, ease_out(win(lt, 6.5, 7.3))))), "empleado")
                text_center(ctx, "ELECTRICISTA", lerp(2100, 1580, ease_out(win(lt, 6.5, 7.3))), 500, 36, WHITE,
                            "Inter Display", outline=6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡LA SALVACIÓN!", 1250, 150, win(lt, 1.0, 1.4) * (lt < 4.6), 100, GOLD, 12, -3)

    def sfx(self):
        return [(0.3, S.clink(2600), 0.4), (1.0, S.coins(3), 0.3), (4.6, S.stamp_hit(), 0.6), (6.5, S.whoosh(0.5), 0.4)]


class U_Baratas(Scene):
    """Versiones baratas: cables mal aislados, bombillas muy calientes y enchufes sobrecargados."""
    t0, t1, trans = 27.9, 35.7, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 2.2:
            return pose("encogerse", self.B, expr="picaro"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=abs(math.sin(lt * 5)) * 10 * (lt > 5.4)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)

    def mid(self, ctx, lt, jp):
        V.string_lights(ctx, [(640, 200), (1100, 260), (1500, 200), (1880, 260)], lt, 1.0, win(lt, 2.2, 3.0))
        if lt > 2.2:
            P.sparks(ctx, 1100, 300, (lt * 1.7) % 1, 10, int(lt * 1.7), length=70)
        if lt > 3.8:
            for k in range(3):
                glow(ctx, 760 + k * 300, 330, 60, (1, 0.4, 0.1), 0.6 * win(lt, 3.8, 4.5))
            V.thermometer(ctx, 1750, 700, 0.8, 0.3 + 0.6 * win(lt, 3.8, 5.0))
        V.power_strip(ctx, 1050, 860, 1.4, 5, lt, win(lt, 5.4, 6.4), win(lt, 5.6, 6.0) > 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VERSIONES BARATAS", 1250, 120, win(lt, 0.1, 0.5) * (lt < 2.2), 76, GOLD, 10, -3)
        for i, (t, s) in enumerate(((2.3, "CABLES MAL AISLADOS"), (3.8, "BOMBILLAS QUE QUEMAN"), (5.4, "ENCHUFES SOBRECARGADOS"))):
            pop_text(ctx, s, 1150, 450 + i * 90, win(lt, t, t + 0.4), 58, WHITE if i < 2 else RED, 8, -2)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.3, S.glitch_sfx(0.3), 0.5), (3.8, S.pop(), 0.4), (5.4, S.glitch_sfx(0.4), 0.6),
                (5.6, S.stamp_hit(), 0.5)]


class U_Joven(Scene):
    """1917: un incendio por velas hizo que un joven pensara en luces eléctricas baratas para todos.
    Su familia hacía luces de colores... y acabó creando una de las mayores empresas de iluminación navideña."""
    t0, t1, trans = 35.7, 53.1, "whip"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.9:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 11.7:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("celebrar", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        if lt < 3.6:
            F.boston(ctx, lt)
        else:
            F.taller(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 3.6:
            P.fire(ctx, 1300, 760, 300, 360, lt, 1.0, 4)
            P.smoke(ctx, 1300, 420, lt, 1.0, 2)
            return
        p = Pose(x=1050, ground=900, scale=1.5, facing=-1, expr="pensativo" if lt < 6.4 else "estrella")
        draw_extra(ctx, pose("pensando" if lt < 6.4 else "senalar_arriba", p), "basico")
        text_center(ctx, "UN JOVEN", 1050, 330, 38, WHITE, "Inter Display", outline=6, alpha=win(lt, 3.6, 4.0) * (lt < 8.9))
        if lt > 6.4:                                       # bombilla de idea
            u = back(win(lt, 6.4, 6.8))
            glow(ctx, 1050, 360, 120 * u, (1, 0.95, 0.5), 0.8)
            ctx.arc(1050, 360, 34 * u, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.95, 0.55); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        if lt > 8.9:                                       # luces de colores de la familia
            V.string_lights(ctx, [(800, 180), (1300, 240), (1880, 180)], lt, win(lt, 8.9, 9.6))
        if lt > 11.7:                                      # gráfico de la empresa
            u = win(lt, 11.7, 14.5)
            for k in range(6):
                h = 60 + k * 70 * u
                ctx.rectangle(1300 + k * 90, 860 - h, 64, h); ctx.set_source_rgb(*V.BEAD_COLS[k % 6]); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def ui(self, ctx, lt, jp):
        chip(ctx, "1917", "un incendio por velas", 60, 60, win(lt, 0.1, 0.8))
        pop_text(ctx, "LUCES BARATAS PARA TODOS", 1250, 140, win(lt, 6.5, 6.9) * (lt < 8.9), 66, GOLD, 10, -3)
        pop_text(ctx, "LUCES DE COLORES", 1250, 330, win(lt, 9.0, 9.4) * (lt < 11.7), 76, WHITE, 10, -3)
        pop_text(ctx, "UN IMPERIO DE LUCES", 1250, 330, win(lt, 12.0, 12.4), 80, GOLD, 12, -3)

    def sfx(self):
        return [(0.1, S.boom(0.8), 0.5), (3.6, S.whoosh(0.5), 0.5), (6.4, S.clink(3200), 0.6), (8.9, S.pop(), 0.4),
                (11.7, S.riser(2.6), 0.3), (12.0, S.coins(6), 0.4)]


class U_Hoy(Scene):
    """Hoy son más seguras. Pero los bomberos avisan: árboles secos y regletas con veinte cosas enchufadas."""
    t0, t1, trans = 53.1, 64.9, "whip"
    B = Pose(x=460, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.4:
            return pose("pulgar_arriba", self.B, expr="sonrisa"), ()
        if lt < 5.1:
            return pose("explicar_uno", self.B, expr="chulo"), ()
        return pose("stop", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1150, 900, lt, bulbs=1.0)
        if lt > 5.1:
            n = int(lerp(1, 9, win(lt, 5.5, 9.0)))
            V.plug_stack(ctx, 1600, 900, n, lt, 1.0)
            if n > 6:
                P.sparks(ctx, 1600, 900 - n * 60, (lt * 2) % 1, 10, int(lt * 2), length=80)
            if lt > 5.2:
                text_center(ctx, "ÁRBOL SECO", 1150, 260, 48, (1, 0.7, 0.3), "Inter Display", outline=6,
                            alpha=win(lt, 5.2, 5.6))

    def front(self, ctx, lt, jp):
        if lt > 2.4:
            jj = world_joints(jp)
            hx, hy = jj["head"]
            V.fire_helmet(ctx, hx, hy - 55, 0.75 * back(win(lt, 2.4, 2.8)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÁS SEGURAS", 1250, 160, win(lt, 0.1, 0.5) * (lt < 2.4), 86, (0.4, 0.95, 0.5), 10, -3)
        pop_text(ctx, "AVISO DE LOS BOMBEROS", 1250, 160, win(lt, 2.6, 3.0), 70, RED, 10, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.4, S.pop(300, 900, 0.15), 0.6), (2.6, S.stamp_hit(), 0.5)] + \
            [(5.5 + k * 0.45, S.pop(400 + k * 50, 700, 0.06), 0.3) for k in range(8)] + [(9.0, S.glitch_sfx(0.4), 0.5)]


class U_Final(Scene):
    """El regalo más peligroso no está debajo del árbol. Está enrollado alrededor de él."""
    t0, t1, trans = 64.9, 71.85, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.5:
            return pose("senalar_abajo", self.B, expr="pensativo"), ()
        return pose("senalar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.6)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1250, 900, lt, bulbs=1.0)
        for k in range(3):
            P.gift(ctx, 1110 + k * 140, 870, 1.4, ((0.85, 0.2, 0.2), (0.2, 0.5, 0.85), (0.3, 0.7, 0.35))[k])
        if lt > 4.5:                                       # la guirnalda se ilumina en espiral
            u = win(lt, 4.5, 6.0)
            pts = []
            for i in range(40):
                t = i / 39 * u
                y = 860 - t * 560
                w = 230 * (1 - t * 0.85)
                pts.append((1250 + math.sin(t * 18) * w, y))
            for (a, b) in zip(pts, pts[1:]):
                ctx.move_to(*a); ctx.line_to(*b)
            ctx.set_source_rgb(1, 0.85, 0.3); ctx.set_line_width(5); ctx.stroke()
            glow(ctx, 1250, 600, 380, (1, 0.6, 0.2), 0.25 * u)

    def cam(self, lt):
        return lerp(960, 1200, ease(win(lt, 4.5, 6.5))), 540, lerp(1.0, 1.3, ease(win(lt, 4.5, 6.5))), (0, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ESTÁ DEBAJO", 1250, 160, win(lt, 0.4, 0.8) * (lt < 4.5), 86, WHITE, 10, -3)
        stamp(ctx, "ALREDEDOR", 1250, 180, win(lt, 4.6, 5.0), 110, RED, -6)

    def sfx(self):
        return [(0.4, S.pop(), 0.4), (4.5, S.riser(1.5), 0.4), (4.6, S.stamp_hit(), 0.8)]


# =============================================================================
# CIERRE (37.1 s)
# =============================================================================
class C_Dato(Scene):
    """¿Qué regalo provoca más visitas a urgencias? No es un juguete raro. Ni un invento loco."""
    t0, t1, trans = 0.0, 9.5, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.0:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("stop", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.urgencias(ctx, lt, 3)

    def mid(self, ctx, lt, jp):
        if lt > 6.0:
            V.tickle_plush(ctx, 1150, 880, 0.7, lt)
            V.ban_sign(ctx, 1150, 720, 140, back(win(lt, 6.3, 6.7)))
        if lt > 7.8:
            V.hoverboard(ctx, 1600, 840, 0.9, 0, lt)
            V.ban_sign(ctx, 1600, 800, 140, back(win(lt, 7.9, 8.3)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN ÚLTIMO DATO", 1250, 230, win(lt, 0.1, 0.5) * (lt < 2.1), 86, GOLD, 10, -3)
        pop_text(ctx, "¿EL REGALO MÁS PELIGROSO?", 1250, 230, win(lt, 2.2, 2.6) * (lt < 6.0), 66, WHITE, 10, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.2, S.riser(1.6), 0.3), (6.3, S.stamp_hit(), 0.6), (7.9, S.stamp_hit(), 0.6)]


class C_Envoltorio(Scene):
    """Los envoltorios de plástico duro: la gente los ataca con cuchillos. Miles de cortes al año."""
    t0, t1, trans = 9.5, 20.2, "zoom"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.8:
            p = self.B.copy(expr="enfadado", torso=6)
            k = math.sin(lt * 7)
            p = reach(p, "l", (900, 620))
            return reach(p, "r", (860 + 40 * k, 520 + 30 * k)).copy(hand_r="puno", hand_l="puno"), ARMS
        if lt < 7.0:
            p = self.B.copy(expr="gritando", torso=6)
            k = math.sin(lt * 14)
            return reach(reach(p, "l", (900, 620)), "r", (900 + 60 * k, 560)).copy(hand_r="puno"), ARMS
        return pose("llorar", self.B, expr="llorando"), ()

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.clamshell(ctx, 1050, 620, 0.9, win(lt, 4.8, 6.8) * 0.4, lt,
                    lambda c, x, y: V.tickle_plush(c, x, y + 120, 0.45, lt))

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        if 4.8 <= lt < 7.0:
            x, y, a = P.hand_frame(jj, "r")
            V.knife(ctx, x, y, 1.0, a)
        if lt >= 7.0:
            V.bandage(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8)
            V.bandage(ctx, jj["hand_l"][0], jj["hand_l"][1], 0.8, 30)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PLÁSTICO DURO", 1300, 160, win(lt, 0.1, 0.5) * (lt < 4.8), 86, WHITE, 10, -3)
        pop_text(ctx, "NI CON SÚPLICAS", 1300, 260, win(lt, 2.4, 2.8) * (lt < 4.8), 64, GOLD, 10, -3)
        stamp(ctx, "MILES DE CORTES", 1300, 180, win(lt, 7.2, 7.6), 90, RED, -6, "al año, solo en EE. UU.")

    def sfx(self):
        return [(0.3 + k * 0.45, S.pop(250, 180, 0.08), 0.25) for k in range(9)] + \
            [(4.8 + k * 0.22, S.whoosh(0.15), 0.25) for k in range(9)] + [(7.2, S.stamp_hit(), 0.8)]


class C_Tijeras(Scene):
    """Así que este año: tijeras."""
    t0, t1, trans = 20.2, 21.6, "cut"
    B = Pose(x=640, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("pulgar_arriba", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        V.scissors(ctx, 1250, 520, 2.5 * back(win(lt, 0.0, 0.4)), -20, abs(math.sin(lt * 8)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TIJERAS", 1300, 860, win(lt, 0.1, 0.4), 120, GOLD, 12, -4)

    def sfx(self):
        return [(0.1, S.pop(), 0.6), (0.4, S.clink(4000, 0.1), 0.4), (0.8, S.clink(4000, 0.1), 0.4)]


class C_Like(Scene):
    """Like (no tiene amianto) y suscríbete (más seguro que un patinete de imitación)."""
    t0, t1, trans = 21.6, 29.0, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.0:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(800, 1150, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        p = self.B.copy(expr="picaro")
        return reach(p, "r", (lerp(800, 1150, ease(win(lt, 4.2, 4.8))), 560)).copy(hand_r="dedo"), ARM_R

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 4.0:
            P.like_button(ctx, 1250, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        else:
            P.sub_button(ctx, 1300, 560, win(lt, 4.0, 4.3), win(lt, 4.7, 4.9))
            V.hoverboard(ctx, 1500, 860, 0.9, 0, lt, 0.4, 0.4)
            V.ban_sign(ctx, 1500, 820, 120, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN AMIANTO", 1250, 230, win(lt, 1.2, 1.6) * (lt < 4.0), 76, (0.4, 0.95, 0.5), 10, -3)
        pop_text(ctx, "MÁS SEGURO", 1300, 300, win(lt, 5.0, 5.4), 76, GOLD, 10, -3)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (4.0, S.pop(), 0.4), (4.8, S.pop(900, 1600), 0.6)]


class C_Coment(Scene):
    """Cuéntame en comentarios cuál es el regalo más peligroso que te han hecho."""
    t0, t1, trans = 29.0, 33.3, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        P.comment_bubble(ctx, 1250, 420, win(lt, 0.2, 0.6), "Un dardo de jardín")
        P.comment_bubble(ctx, 1350, 640, win(lt, 1.6, 2.0), "La muñeca come-pelo")

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (1.6, S.pop(700, 1300), 0.5)]


class C_Final(Scene):
    """Yo soy Jager... y esta Navidad, aléjate del espumillón."""
    t0, t1, trans = 33.3, 37.1, "zoom"
    B = Pose(x=760, ground=900, scale=2.0)
    TR = Trayecto([(1.4, 760), (3.2, 300)], "run")

    def jager(self, lt):
        if lt < 1.2:
            return pose("saludo", self.B, expr="guino"), ()
        return self.TR.pose(lt, self.B.copy(expr="gritando", facing=-1)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.2)
        P.candle_tree(ctx, 1450, 900, lt, bulbs=1.0)

    def mid(self, ctx, lt, jp):
        reach_u = win(lt, 1.1, 2.4)
        V.tinsel_strands(ctx, 1450, 420, 300, 10, 200 + 300 * reach_u, lt * 2, 1.2 * reach_u, (0.85, 0.85, 0.95))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "JAGER", 1300, 170, win(lt, 0.0, 0.4) * (lt < 1.3), 120, GOLD, 12, -4)
        pop_text(ctx, "¡ALÉJATE DEL ESPUMILLÓN!", 960, 980, win(lt, 1.3, 1.7), 80, RED, 12, -3)
        if lt > 3.3:
            ctx.set_source_rgba(0, 0, 0, win(lt, 3.3, 3.75)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.2, S.whoosh(0.5), 0.6), (3.3, S.boom(1.0), 0.6)]


BLOQUES = {
    "b03": ("salida/voz3/b03.mp3", "salida/v3_b03.mp4",
            [titulo(3, "EL MUÑECO DE\nLAS COSQUILLAS", V.jugueteria, 3.2), T_Peluche(), T_Tele(), T_Peleas(),
             T_Empleado(), T_Adultos(), T_Ardiendo()]),
    "b02": ("salida/voz3/b02.mp3", "salida/v3_b02.mp4",
            [titulo(2, "LOS PATINETES\nQUE ARDÍAN", V.salon_90, 3.1), H_Futuro(), H_Baterias(), H_Mundo(), H_Video(),
             H_Ironia(), H_Uno()]),
    "b01": ("salida/voz3/b01.mp3", "salida/v3_b01.mp4",
            [titulo(1, "LAS LUCES\nDEL ÁRBOL", lambda c, t: (F.casa_madera(c, t, 0.3),
                                                          P.candle_tree(c, 1650, 900, t, bulbs=1.0)), 2.9),
             U_Velas(), U_Electricas(), U_Baratas(), U_Joven(), U_Hoy(), U_Final()]),
    "b99": ("salida/voz3/b99_cierre.mp3", "salida/v3_b99.mp4",
            [C_Dato(), C_Envoltorio(), C_Tijeras(), C_Like(), C_Coment(), C_Final()]),
}

if __name__ == "__main__":
    main(BLOQUES)
