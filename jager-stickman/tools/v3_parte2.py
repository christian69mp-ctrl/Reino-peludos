"""Vídeo 3 · Nº 7 (kit de detective) + Nº 6 (nieve de amianto) + Nº 5 (espumillón) + Nº 4 (lab atómico).

Uso: python3 tools/v3_parte2.py b07|b06|b05|b04 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import (ARM_L, ARM_R, ARMS, S, Scene, hop, kid, main, titulo)  # noqa: E402
from jager import Pose, Trayecto, pose, reach, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win, coins_arc)

WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)


def table(ctx, x0, x1, y):
    ctx.rectangle(x0, y, x1 - x0, 24); ctx.set_source_rgb(0.62, 0.42, 0.25); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for lx in (x0 + 30, x1 - 50):
        ctx.rectangle(lx, y + 24, 20, 900 - y - 24); ctx.set_source_rgb(0.5, 0.33, 0.18); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.stroke()


def gray(ctx, a=1.0):
    """Filtro de cine antiguo (desatura con sepia ligera)."""
    import cairo
    ctx.save(); ctx.set_operator(cairo.OPERATOR_HSL_SATURATION)
    ctx.set_source_rgba(0.5, 0.5, 0.5, a); ctx.paint(); ctx.restore()


# =============================================================================
# Nº 7 · EL KIT DE DETECTIVE (42.2 s)
# =============================================================================
def crime_show(ctx):
    ctx.rectangle(-150, -110, 300, 220); ctx.set_source_rgb(0.15, 0.18, 0.28); ctx.fill()
    for k in range(-2, 3):                                  # cinta policial
        ctx.save(); ctx.rotate(-0.25); ctx.rectangle(-200, -20 + k * 0, 400, 30)
        ctx.restore()
    ctx.save(); ctx.rotate(-0.25); ctx.rectangle(-200, 30, 400, 34); ctx.set_source_rgb(0.98, 0.85, 0.15); ctx.fill()
    text_center(ctx, "NO PASAR", 0, 55, 24, INK, "Inter Display", outline=0); ctx.restore()
    V.fingerprint(ctx, 60, -40, 1.0, 1.0, (0.9, 0.9, 1))


class K_Series(Scene):
    """Las series criminales de moda: en 2007 un kit para sacar huellas como en la tele."""
    t0, t1, trans = 3.0, 11.6, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.0:
            return pose("sorpresa", self.B, expr="estrella", look_x=1), ()
        p = self.B.copy(expr="picaro", torso=6)
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 130, jj["head"][1] + 10)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.salon_90(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 4.0:
            V.tv_set(ctx, 1250, 560, 1.3, 1.0, crime_show, lt)
        else:
            V.detective_kit(ctx, 1300, 880, 1.5 * back(win(lt, 4.0, 4.5)) + 0.01, win(lt, 5.0, 6.0))
            for k in range(3):                              # huellas que aparecen
                V.fingerprint(ctx, 1150 + k * 150, 380 + (k % 2) * 60, 1.2, win(lt, 5.5 + k * 0.6, 6.3 + k * 0.6))

    def front(self, ctx, lt, jp):
        if lt >= 4.0:
            jj = world_joints(jp)
            x, y, _ = P.hand_frame(jj, "r")
            P.magnifier(ctx, x + 10, y - 40, 1.1)

    def ui(self, ctx, lt, jp):
        chip(ctx, "2007", "series de detectives de moda", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "COMO EN LA TELE", 1300, 160, win(lt, 5.0, 5.4), 76, GOLD, 10, -3)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (4.0, S.pop(300, 1300, 0.15), 0.6)] + \
            [(5.5 + k * 0.6, S.stamp_hit(), 0.3) for k in range(3)]


class K_Contenido(Scene):
    """Venía con lupa, cinta adhesiva y unos polvos especiales para revelar huellas."""
    t0, t1, trans = 11.6, 17.1, "zoom"
    B = Pose(x=460, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("contar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)
        table(ctx, 760, 1820, 700)

    def mid(self, ctx, lt, jp):
        items = ((0.2, "LUPA"), (1.4, "CINTA"), (2.4, "POLVOS"))
        for k, (t, lab) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x = 960 + k * 300
            if k == 0:
                P.magnifier(ctx, x, 620, 1.4 * u)
            elif k == 1:
                ctx.arc(x, 640, 60 * u, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.85, 0.9); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                ctx.arc(x, 640, 26 * u, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.3, 0.35); ctx.fill()
            else:
                V.powder_jar(ctx, x, 700, 1.5 * u)
            text_center(ctx, lab, x, 800, 40, WHITE, "Inter Display", outline=6, alpha=min(1, u))
        if lt > 3.4:
            glow(ctx, 1560, 640, 140, (1, 1, 1), 0.3 + 0.2 * math.sin(lt * 6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "POLVOS ESPECIALES", 1300, 180, win(lt, 3.4, 3.8), 76, GOLD, 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (1.4, S.pop(600, 1200), 0.5), (2.4, S.pop(800, 1500), 0.5), (3.4, S.clink(), 0.4)]


class K_Analisis(Scene):
    """Unos análisis encontraron en esos polvos un tipo de amianto."""
    t0, t1, trans = 17.1, 21.0, "glitch"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("sorpresa" if lt > 2.2 else "pensando", self.B, expr="asustado" if lt > 2.2 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.laboratorio_50s(ctx, lt)
        ctx.set_source_rgba(0.85, 0.95, 1, 0.5); ctx.paint()

    def mid(self, ctx, lt, jp):
        u = ease_out(win(lt, 0.2, 1.4))
        V.fiber_zoom(ctx, 1200, 500, 330 * u + 1, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "ANÁLISIS", "al microscopio", 60, 60, win(lt, 0.1, 0.7))
        stamp(ctx, "AMIANTO", 1250, 900, win(lt, 2.2, 2.6), 120, RED, -5)

    def sfx(self):
        return [(0.2, S.riser(1.6), 0.4), (2.2, S.stamp_hit(), 0.9), (2.2, S.boom(0.8), 0.5)]


class K_Soplar(Scene):
    """Repito: el juguete te pedía soplar polvo... y el polvo tenía amianto. Un estornudo con fecha de caducidad."""
    t0, t1, trans = 21.0, 30.4, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 0.9:
            return pose("explicar_uno", self.B, expr="enfadado"), ()
        if lt < 4.5:
            return self.B.copy(expr="hablando", torso=22, head=12, mouth_open=0.6), ()
        if lt < 6.4:
            return pose("miedo", self.B, expr="asustado"), ()
        k = win(lt, 6.4, 7.0)
        return pose("sorpresa", self.B, expr="gritando").copy(torso=-14 * k + 26 * win(lt, 7.0, 7.2)), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt)
        table(ctx, 920, 1700, 700)

    def mid(self, ctx, lt, jp):
        V.fingerprint(ctx, 1150, 660, 1.0, 1.0)
        if lt > 0.9:
            V.dust_cloud(ctx, 1100, 640, win(lt, 1.2, 4.5), lt, n=26, spread=380)
            if lt > 4.5:
                V.flakes(ctx, lt, 40, 900, 1700, 300, 900, alpha=0.7, size=0.8, fall=40, fibers=1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "REPITO", 1350, 160, win(lt, 0.0, 0.4) * (lt < 1.2), 110, RED, 12, -4)
        pop_text(ctx, "SOPLA EL POLVO", 1350, 160, win(lt, 1.4, 1.8) * (lt < 4.5), 76, WHITE, 10, -3)
        stamp(ctx, "CON AMIANTO", 1350, 170, win(lt, 4.6, 5.0), 90, RED, -6)
        pop_text(ctx, "¡ACHÍS!", 960, 420, win(lt, 7.0, 7.3), 140, GOLD, 14, 6)
        if lt > 7.5:
            u = back(win(lt, 7.5, 8.0))
            ctx.save(); ctx.translate(1500, 820); ctx.scale(u, u); ctx.rotate(-0.08)
            ctx.rectangle(-220, -60, 440, 120); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "CADUCA: ???", 0, 14, 54, RED, "Inter Display", outline=0)
            ctx.restore()

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 14 * win(lt, 7.0, 7.1) * (1 - win(lt, 7.1, 7.6)))

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (1.2, S.whoosh(1.2), 0.6), (4.6, S.stamp_hit(), 0.8),
                (7.0, S.whoosh(0.3, False), 0.7), (7.0, S.pop(200, 90, 0.3), 0.7), (7.5, S.stamp_hit(), 0.6)]


class K_Retirado(Scene):
    """El kit se retiró de las tiendas."""
    t0, t1, trans = 30.4, 32.3, "cut"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("pulgar_arriba", self.B, expr="sonrisa"), ()

    def bg(self, ctx, lt):
        V.jugueteria(ctx, lt)

    def mid(self, ctx, lt, jp):
        x = lerp(1250, 2400, ease(win(lt, 0.6, 1.6)))
        V.detective_kit(ctx, x, 880, 1.2)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "RETIRADO", 1300, 300, win(lt, 0.1, 0.5), 110, RED, -6)

    def sfx(self):
        return [(0.1, S.stamp_hit(), 0.8), (0.6, S.whoosh(0.6), 0.5)]


class K_Arbol(Scene):
    """Lo inquietante: el amianto en Navidad no era nuevo. Se usaba para decorar el árbol... a propósito."""
    t0, t1, trans = 32.3, 42.25, "whip"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.5:
            return pose("pensando", self.B, expr="pensativo"), ()
        p = self.B.copy(expr="feliz", torso=4)
        k = math.sin(lt * 8)
        return reach(p, "r", (880, 470 + 25 * k)), ARM_R

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.2)
        P.candle_tree(ctx, 1200, 900, lt, bulbs=0.8)

    def mid(self, ctx, lt, jp):
        if lt > 5.5:
            V.flakes(ctx, lt, 50, 950, 1450, 300, 900, 0.95, fibers=0.5)

    def front(self, ctx, lt, jp):
        if lt > 5.5:
            jj = world_joints(jp)
            V.snow_box(ctx, jj["hand_r"][0] + 30, jj["hand_r"][1] + 40, 0.55, 140 + 10 * math.sin(lt * 8))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ERA NUEVO", 1300, 170, win(lt, 2.0, 2.4) * (lt < 5.5), 86, WHITE, 10, -3)
        pop_text(ctx, "PARA DECORAR", 1300, 170, win(lt, 5.6, 6.0) * (lt < 8.9), 86, GOLD, 10, -3)
        stamp(ctx, "A PROPÓSITO", 1300, 180, win(lt, 8.9, 9.3), 100, RED, -6)

    def sfx(self):
        return [(2.0, S.pop(), 0.4), (5.6, S.clink(3000), 0.4), (8.9, S.stamp_hit(), 0.9)]


# =============================================================================
# Nº 6 · LA NIEVE DE AMIANTO (58.6 s)
# =============================================================================
class N_Blanca(Scene):
    """Años 30-40: todos querían Navidad blanca en casa. La nieve de algodón... ardía."""
    t0, t1, trans = 3.1, 13.1, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.0:
            p = self.B.copy(expr="feliz", torso=5)
            k = (lt * 1.6) % 1
            return reach(p, "r", (lerp(860, 1000, k), lerp(720, 520, k))).copy(hand_r="bola"), ARM_R
        if lt < 8.0:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 8.0, 60)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.1)
        P.candle_tree(ctx, 1250, 900, lt, bulbs=1.0)

    def mid(self, ctx, lt, jp):
        n = int(min(5, lt * 1.6))
        for k in range(n):
            x, y = 1100 + (k % 3) * 140, 760 - (k // 3) * 170 - (k % 2) * 40
            ctx.save(); ctx.translate(x, y); ctx.scale(34, 22); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.98, 0.98, 0.96); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2)
            ctx.stroke()
        if lt > 7.9:
            V.cotton_fire(ctx, 1240, 760, 280, lt, win(lt, 7.9, 9.5))

    def ui(self, ctx, lt, jp):
        chip(ctx, "AÑOS 30 Y 40", "Navidad blanca... en casa", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "NIEVE DE ALGODÓN", 1300, 160, win(lt, 5.2, 5.6) * (lt < 7.9), 76, WHITE, 10, -3)
        stamp(ctx, "¡ARDÍA!", 1300, 170, win(lt, 8.0, 8.4), 110, RED, -6)

    def sfx(self):
        return [(0.3 + k * 0.62, S.pop(500, 700, 0.06), 0.25) for k in range(5)] + \
            [(7.9, S.whoosh(0.8, False), 0.6), (8.0, S.stamp_hit(), 0.8)]


class N_Antorcha(Scene):
    """Al lado de un árbol lleno de bombillas, era una antorcha esperando su momento."""
    t0, t1, trans = 13.1, 17.6, "zoom"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.8:
            return pose("senalar", self.B, expr="nervioso"), ()
        p = self.B.copy(expr="gritando", torso=10)
        return reach(reach(p, "r", (760, 560)), "l", (720, 600)), ARMS

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.4)
        P.candle_tree(ctx, 1150, 900, lt, bulbs=1.0)

    def mid(self, ctx, lt, jp):
        heat = win(lt, 0.4, 2.6)
        for k in range(3):
            glow(ctx, 1070 + k * 90, 700 - k * 110, 70, (1, 0.5, 0.1), 0.6 * heat)
        if heat > 0.6:
            P.fire(ctx, 1150, 880, 420, 650 * win(lt, 1.6, 3.0) * (1 - 0.8 * win(lt, 3.4, 4.2)), lt, 1.0, 3)

    def front(self, ctx, lt, jp):
        if lt > 2.8:
            jj = world_joints(jp)
            u = win(lt, 3.0, 3.5)
            P.bucket(ctx, jj["hand_r"][0], jj["hand_r"][1], 1.3, -70 * u, u < 0.5)
            P.splash(ctx, jj["hand_r"][0] + 40, jj["hand_r"][1] - 40, 1150, 600, win(lt, 3.1, 3.9))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UNA ANTORCHA", 1250, 160, win(lt, 1.6, 2.0), 96, (1, 0.55, 0.15), 12, -3)

    def sfx(self):
        return [(1.6, S.whoosh(1.2, False), 0.6), (1.6, S.drone(2.0, 60), 0.4), (3.1, S.whoosh(0.5), 0.6)]


class N_Solucion(Scene):
    """La solución fue genial... para la época: nieve de amianto. No ardía nunca."""
    t0, t1, trans = 17.6, 25.5, "whip"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.2:
            return pose("celebrar" if lt < 2.7 else "encogerse", self.B, expr="estrella" if lt < 2.7 else "picaro"), ()
        if lt < 6.0:
            return pose("presentar", self.B, expr="feliz"), ()
        p = self.B.copy(expr="chulo", torso=6)
        return reach(p, "r", (990, 640)), ARM_R

    def bg(self, ctx, lt):
        F.taller(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 4.2:
            V.snow_box(ctx, 1150, 860, 1.6 * back(win(lt, 4.2, 4.7)))
            V.flakes(ctx, lt, 25, 1000, 1300, 400, 860, 0.9, fibers=0.4)

    def front(self, ctx, lt, jp):
        if lt > 6.0:
            jj = world_joints(jp)
            x, y, a = P.hand_frame(jj, "r")
            P.match(ctx, x, y, a, 1.2, True, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡GENIAL!", 1300, 180, win(lt, 0.2, 0.6) * (lt < 3.2), 110, GOLD, 12, -3)
        pop_text(ctx, "...PARA LA ÉPOCA", 1300, 300, win(lt, 3.2, 3.6) * (lt < 4.2), 70, WHITE, 10, -3)
        stamp(ctx, "AMIANTO", 1400, 180, win(lt, 4.3, 4.7), 110, RED, -5)
        pop_text(ctx, "NO ARDÍA NUNCA", 1400, 320, win(lt, 6.5, 6.9), 70, GOLD, 10, -3)

    def sfx(self):
        return [(0.2, S.coins(4), 0.4), (3.2, S.glitch_sfx(0.3), 0.6), (4.3, S.stamp_hit(), 0.8), (6.2, S.whoosh(0.3), 0.4)]


class N_Cajas(Scene):
    """Blanca, brillante, en cajas con nombres preciosos: por el árbol, el belén y los regalos."""
    t0, t1, trans = 25.5, 34.0, "whip"
    B = Pose(x=480, ground=900, scale=1.8)
    NAMES = ("NIEVE MÁGICA", "COPO ETERNO", "BLANCO ANGELICAL")

    def jager(self, lt):
        if lt < 3.6:
            return pose("presentar", self.B, expr="sonrisa"), ()
        p = self.B.copy(expr="feliz", torso=4)
        k = math.sin(lt * 8)
        tx = lerp(760, 1300, ease(win(lt, 3.6, 8.0)))
        return reach(p.copy(x=lerp(480, 900, ease(win(lt, 3.6, 8.0)))), "r", (tx, 520 + 25 * k)), ARM_R

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.1)
        P.candle_tree(ctx, 1500, 900, lt, bulbs=0.8)

    def mid(self, ctx, lt, jp):
        if lt < 3.6:
            for k, n in enumerate(self.NAMES):
                u = back(win(lt, 0.3 + k * 0.6, 0.7 + k * 0.6))
                if u > 0:
                    V.snow_box(ctx, 1000 + k * 260, 860, 1.2 * u, (k - 1) * 6, n)
        else:
            # belén y regalos nevados
            ctx.rectangle(1050, 780, 220, 120); ctx.set_source_rgb(0.6, 0.42, 0.25); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.move_to(1030, 790); ctx.line_to(1160, 700); ctx.line_to(1290, 790); ctx.close_path()
            ctx.set_source_rgb(0.5, 0.34, 0.2); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
            for k in range(3):
                P.gift(ctx, 1650 + k * 90, 870, 1.3, ((0.85, 0.2, 0.2), (0.2, 0.5, 0.85), (0.3, 0.7, 0.35))[k])
            V.flakes(ctx, lt, 70, 950, 1900, 400, 900, 0.95, fibers=0.4)
            ctx.save(); ctx.translate(0, 0)
            for x0, w in ((1040, 240), (1600, 300)):
                ctx.rectangle(x0, 770 + (0 if x0 < 1500 else 60), w, 12 * win(lt, 4.0, 7.0))
                ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
            ctx.restore()

    def front(self, ctx, lt, jp):
        if lt > 3.6:
            jj = world_joints(jp)
            V.snow_box(ctx, jj["hand_r"][0] + 30, jj["hand_r"][1] + 40, 0.5, 140 + 10 * math.sin(lt * 8))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NOMBRES PRECIOSOS", 1300, 160, win(lt, 0.3, 0.7) * (lt < 3.6), 72, GOLD, 10, -3)
        for i, s in enumerate(("ÁRBOL", "BELÉN", "REGALOS")):
            pop_text(ctx, s, 1300 + (i - 1) * 300, 220, win(lt, 4.8 + i * 1.0, 5.2 + i * 1.0), 60, WHITE, 8, -3)

    def sfx(self):
        return [(0.3 + k * 0.6, S.pop(), 0.45) for k in range(3)] + [(4.8 + i, S.clink(2600 + i * 300), 0.3) for i in range(3)]


class N_Cine(Scene):
    """Incluso en el cine se usó amianto como nieve: actores bajo uno de los materiales más peligrosos."""
    t0, t1, trans = 34.0, 43.3, "flash"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 3.0:
            return pose("senalar", self.B, expr="sorprendido"), ()
        return pose("facepalm", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.plato_cine(ctx, lt, win(lt, 1.0, 5.0))

    def mid(self, ctx, lt, jp):
        for k in range(2):                                  # actores bailando
            p = Pose(x=880 + k * 260, ground=900, scale=1.35, facing=1 - 2 * k, expr="feliz")
            from jager import dance
            draw_extra(ctx, dance(p, lt + k * 0.4, 96), ("abuela", "empleado")[k])
        V.flakes(ctx, lt, 90, 600, 1500, -20, 900, 0.95, fibers=win(lt, 3.0, 4.0) * 0.7)

    def fg(self, ctx, lt):
        V.film_camera(ctx, 1700, 720, 1.1, lt)
        V.clapper(ctx, 1500, 240, 0.9, win(lt, 0.2, 0.35))

    def ui(self, ctx, lt, jp):
        gray(ctx, 0.85)
        chip(ctx, "HOLLYWOOD", "nieve de película", 60, 60, win(lt, 0.2, 0.9))
        stamp(ctx, "AMIANTO", 1100, 180, win(lt, 3.0, 3.4), 110, RED, -5)
        pop_text(ctx, "DE LO MÁS PELIGROSO", 1100, 980, win(lt, 6.4, 6.8), 72, WHITE, 10, -2)

    def sfx(self):
        return [(0.3, S.stamp_hit(), 0.8), (3.0, S.stamp_hit(), 0.8), (6.4, S.boom(0.8), 0.5)]


class N_Hoy(Scene):
    """Hoy sabemos que respirar sus fibras causa enfermedades años después. Entonces: la decoración más segura."""
    t0, t1, trans = 43.3, 52.1, "whip"
    B = Pose(x=460, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.3:
            return pose("explicar", self.B, expr="triste"), ()
        return pose("doble_pulgar", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.1 if lt < 5.3 else 0.0)

    def mid(self, ctx, lt, jp):
        if lt < 5.3:
            V.fiber_zoom(ctx, 1250, 470, 300 * ease_out(win(lt, 0.1, 1.0)) + 1, lt)
            # calendario: los años pasan
            yr = 1940 + int(40 * win(lt, 2.0, 5.0))
            text_center(ctx, str(yr), 1250, 900, 90, GOLD, "Inter Display", outline=10, alpha=win(lt, 2.0, 2.3))
        else:
            u = back(win(lt, 5.3, 5.8))
            ctx.save(); ctx.translate(1250, 520); ctx.scale(u, u); ctx.rotate(-0.04)
            ctx.rectangle(-300, -220, 600, 440); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve()
            ctx.set_source_rgb(0.75, 0.6, 0.25); ctx.set_line_width(14); ctx.stroke()
            text_center(ctx, "CERTIFICADO", 0, -130, 54, (0.5, 0.35, 0.1), "Inter Display", outline=0)
            text_center(ctx, "DECORACIÓN", 0, -40, 48, INK, "Inter Display", outline=0)
            text_center(ctx, "MÁS SEGURA", 0, 20, 48, INK, "Inter Display", outline=0)
            text_center(ctx, "(años 40)", 0, 80, 34, INK, "Inter", outline=0)
            ctx.arc(200, 150, 50, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AÑOS DESPUÉS", 1250, 140, win(lt, 2.0, 2.4) * (lt < 5.3), 76, WHITE, 10, -3)

    def sfx(self):
        return [(0.1, S.riser(1.0), 0.3), (2.0, S.drone(3.0, 50), 0.5), (5.3, S.pop(300, 1300, 0.15), 0.6), (5.5, S.coins(3), 0.3)]


class N_Plomo(Scene):
    """Si el amianto te parece fuerte, agárrate: lo siguiente brillaba... y llevaba plomo."""
    t0, t1, trans = 52.1, 58.65, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.2:
            return pose("jarras", self.B, expr="picaro"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 5.1, 40)), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=5, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt > 3.0:
            V.tinsel_strands(ctx, 1250, 200, 700, 18, 380 * ease_out(win(lt, 3.0, 4.0)), lt, 0)
            for k in range(5):
                glow(ctx, 950 + k * 150, 350 + (k % 2) * 120, 50, (1, 1, 1), 0.5 * abs(math.sin(lt * 4 + k)))
        if lt > 5.1:
            V.element_tile(ctx, 1250, 700, 1.3, "Pb", 82, "Plomo", "207,2", u=win(lt, 5.1, 5.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AGÁRRATE", 1250, 160, win(lt, 1.0, 1.4) * (lt < 3.0), 110, GOLD, 12, -4)
        pop_text(ctx, "BRILLABA...", 1250, 120, win(lt, 3.2, 3.6) * (lt < 5.1), 80, WHITE, 10, -3)
        if lt > 6.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.2, 6.55)); ctx.paint()

    def sfx(self):
        return [(1.0, S.boom(0.7), 0.5), (3.2, S.clink(3200), 0.4), (3.5, S.clink(3600), 0.3),
                (5.1, S.stamp_hit(), 0.8), (5.1, S.boom(0.8), 0.5)]


# =============================================================================
# Nº 5 · EL ESPUMILLÓN DE PLOMO (52.3 s)
# =============================================================================
class E_Metal(Scene):
    """Durante décadas las tiras no eran de plástico. Eran de metal. Y muchas, de plomo."""
    t0, t1, trans = 3.0, 11.1, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.6:
            p = self.B.copy(expr="feliz", torso=4)
            return reach(p, "r", (lerp(860, 1050, (lt * 0.5) % 1), 520)), ARM_R
        if lt < 6.0:
            return pose("explicar", self.B, expr="sorprendido"), ()
        return pose("senalar", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.15)
        P.candle_tree(ctx, 1250, 900, lt, bulbs=0.9)

    def mid(self, ctx, lt, jp):
        n = int(min(14, lt * 3.5))
        for k in range(n):
            x = 1060 + (k % 7) * 60
            y0 = 470 + (k // 7) * 170
            V.tinsel_strands(ctx, x, y0, 30, 3, 120, lt, 0)
        if lt > 6.0:
            V.element_tile(ctx, 1680, 360, 1.0, "Pb", 82, "Plomo", "207,2", u=win(lt, 6.0, 6.5))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ERA PLÁSTICO", 1250, 160, win(lt, 1.0, 1.4) * (lt < 4.6), 76, WHITE, 10, -3)
        pop_text(ctx, "ERA METAL", 1250, 160, win(lt, 4.7, 5.1) * (lt < 6.0), 90, (0.8, 0.82, 0.88), 10, -3)
        stamp(ctx, "PLOMO", 1100, 170, win(lt, 6.1, 6.5), 120, RED, -6)

    def sfx(self):
        return [(0.3 + k * 0.28, S.clink(3000 + k * 100, 0.2), 0.15) for k in range(14)] + [(6.1, S.stamp_hit(), 0.9)]


class E_Pesa(Scene):
    """¿Por qué plomo? Porque pesaba: caían rectas como carámbanos y no se movían. Precioso."""
    t0, t1, trans = 11.1, 20.0, "zoom"
    B = Pose(x=960, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.9:
            return pose("pensando", self.B, expr="pensativo"), ()
        p = self.B.copy(expr="picaro")
        k = math.sin(lt * 10)
        return reach(p, "r", (1120, 520 + 40 * k)).copy(hand_r="abierta"), ARM_R

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        wind = win(lt, 2.0, 2.6)
        V.tinsel_strands(ctx, 420, 220, 500, 12, 420, lt, 0)                       # plomo: rectas
        V.tinsel_strands(ctx, 1500, 220, 500, 12, 420, lt * 2.0, 1.6 * wind, (0.85, 0.9, 1.0))
        for x, s in ((420, "PLOMO"), (1500, "PLÁSTICO")):
            text_center(ctx, s, x, 700, 56, WHITE, "Inter Display", outline=8)
        if wind > 0:
            for k in range(6):
                u = (lt * 1.5 + k / 6) % 1
                ctx.move_to(1150 + 500 * u, 300 + k * 60); ctx.line_to(1230 + 500 * u, 300 + k * 60)
                ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - u)); ctx.set_line_width(4); ctx.stroke()
        if lt > 7.3:
            for k in range(6):
                glow(ctx, 260 + k * 60, 300 + (k % 3) * 100, 40, (1, 1, 1), 0.6 * abs(math.sin(lt * 5 + k)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿POR QUÉ PLOMO?", 960, 120, win(lt, 0.0, 0.4) * (lt < 1.9), 90, GOLD, 12, -3)
        pop_text(ctx, "PORQUE PESABA", 960, 120, win(lt, 2.0, 2.4) * (lt < 7.3), 90, WHITE, 12, -3)
        pop_text(ctx, "PRECIOSO", 420, 820, win(lt, 7.4, 7.8), 80, GOLD, 10, -4)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.0, S.whoosh(1.0), 0.5), (4.0, S.whoosh(1.0), 0.4), (7.4, S.clink(3400), 0.5)]


class E_Abuela(Scene):
    """Se reutilizaba año tras año: las abuelas lo guardaban como un tesoro."""
    t0, t1, trans = 20.0, 25.3, "whip"
    B = Pose(x=440, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("enamorado" if lt > 2.0 else "explicar", self.B, expr="enamorado" if lt > 2.0 else "hablando"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.25)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1150, ground=900, scale=1.6, facing=1, expr="feliz")
        p = reach(reach(p, "r", (1380, 700)), "l", (1330, 710))
        draw_extra(ctx, p, "abuela")
        lid = 1 - win(lt, 3.6, 4.4)
        V.tinsel_box(ctx, 1400, 790, 1.1, lid)
        glow(ctx, 1400, 720, 160, GOLD, 0.35 * lid)
        if lid > 0.2:
            for k in range(5):
                a = lt * 2 + k * 1.25
                ctx.arc(1400 + math.cos(a) * 140, 640 + math.sin(a) * 50, 6, 0, 2 * math.pi)
                ctx.set_source_rgba(1, 0.95, 0.6, 0.9); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AÑO TRAS AÑO", 1250, 160, win(lt, 0.1, 0.5) * (lt < 1.8), 80, WHITE, 10, -3)
        pop_text(ctx, "UN TESORO", 1250, 160, win(lt, 2.0, 2.4), 100, GOLD, 12, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.0, S.clink(2800), 0.4), (3.6, S.stamp_hit(), 0.4)]


class E_Problema(Scene):
    """Los niños lo tocaban y se lo llevaban a la boca; el perro se comía el que caía. El plomo es tóxico."""
    t0, t1, trans = 25.3, 35.0, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 5.9:
            return pose("sorpresa", self.B, expr="asustado", look_x=1), ()
        return pose("stop", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.1)
        P.candle_tree(ctx, 1500, 900, lt, bulbs=0.8)

    def mid(self, ctx, lt, jp):
        V.tinsel_strands(ctx, 1500, 500, 300, 8, 150, lt, 0)
        kp = kid(ctx, 1050, 900, lt, 1.0, 1, "feliz")
        jj = world_joints(kp)
        if lt > 1.0:
            V.tinsel_strands(ctx, jj["head"][0] + 20, jj["head"][1] + 10, 10, 2, 50, lt, 0)
        dx = lerp(2100, 1450, ease_out(win(lt, 2.6, 3.6)))
        V.dog(ctx, dx, 905, 1.0, lt, 0, -1)
        if lt < 4.5:
            V.tinsel_strands(ctx, 1460, 840, 30, 3, 60 * (1 - win(lt, 3.6, 4.5)), lt, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "A LA BOCA", 1050, 420, win(lt, 1.0, 1.4) * (lt < 2.6), 70, WHITE, 10, -3)
        pop_text(ctx, "Y EL PERRO", 1500, 420, win(lt, 3.0, 3.4) * (lt < 5.9), 70, WHITE, 10, -3)
        stamp(ctx, "TÓXICO", 1250, 200, win(lt, 5.9, 6.3), 130, RED, -6, "sobre todo en niños")

    def sfx(self):
        return [(1.0, S.pop(900, 400), 0.4), (3.0, S.whoosh(0.5, False), 0.4), (4.0, S.pop(300, 150, 0.1), 0.5),
                (5.9, S.stamp_hit(), 0.9), (5.9, S.boom(0.8), 0.5)]


class E_Setenta(Scene):
    """Años 70: EE. UU. pidió dejar de usarlo. Nació el de plástico: brilla menos... pero no envenena."""
    t0, t1, trans = 35.0, 44.9, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.4:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 8.5:
            return pose("encogerse", self.B, expr="aburrido"), ()
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.parlamento(ctx, lt) if lt < 4.4 else F.casa_madera(ctx, lt, 0.05)

    def mid(self, ctx, lt, jp):
        if lt < 4.4:
            u = back(win(lt, 0.4, 0.9))
            ctx.save(); ctx.translate(1300, 520); ctx.scale(u, u); ctx.rotate(0.04)
            ctx.rectangle(-260, -300, 520, 600); ctx.set_source_rgb(0.98, 0.97, 0.92); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "A LOS FABRICANTES:", 0, -210, 34, INK, "Inter Display", outline=0)
            text_center(ctx, "DEJEN DE USAR", 0, -80, 50, INK, "Inter Display", outline=0)
            text_center(ctx, "PLOMO", 0, 0, 90, RED, "Inter Display", outline=0)
            for k in range(3):
                ctx.move_to(-200, 100 + k * 50); ctx.line_to(200, 100 + k * 50)
                ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
        else:
            P.candle_tree(ctx, 1350, 900, lt, bulbs=0.9)
            V.tinsel_strands(ctx, 1350, 480, 360, 12, 260, lt * 1.5, 1.0, (0.85, 0.85, 1.0))

    def ui(self, ctx, lt, jp):
        chip(ctx, "AÑOS 70", "Estados Unidos", 60, 60, win(lt, 0.1, 0.8))
        pop_text(ctx, "ESPUMILLÓN DE PLÁSTICO", 1300, 140, win(lt, 4.5, 4.9) * (lt < 8.5), 66, GOLD, 10, -3)
        pop_text(ctx, "BRILLA MENOS...", 1300, 140, win(lt, 6.3, 6.7) * (lt < 8.5), 76, WHITE, 10, -3)
        pop_text(ctx, "PERO NO TE ENVENENA", 1250, 140, win(lt, 8.5, 8.9), 76, (0.4, 0.95, 0.5), 10, -3)

    def sfx(self):
        return [(0.4, S.stamp_hit(), 0.6), (4.4, S.whoosh(0.5), 0.5), (8.5, S.pop(), 0.6), (8.6, S.coins(3), 0.3)]


class E_Radiactivo(Scene):
    """Y ahora sí: el regalo que da título al vídeo. Un laboratorio para niños... con material radiactivo."""
    t0, t1, trans = 44.9, 52.35, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.6:
            return pose("presentar", self.B, expr="picaro"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=4, show_meter=False)

    def mid(self, ctx, lt, jp):
        u = ease_out(win(lt, 1.0, 2.6))
        V.atomic_kit(ctx, 1300, lerp(1300, 900, u), 0.9, win(lt, 3.6, 4.4), lt)
        if lt > 5.6:
            glow(ctx, 1300, 650, 500, V.GREEN_RAD, 0.3 + 0.1 * math.sin(lt * 9))
            V.rad_symbol(ctx, 1700, 250, 90 * back(win(lt, 5.6, 6.0)), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL REGALO DEL TÍTULO", 1300, 140, win(lt, 1.0, 1.4) * (lt < 3.6), 70, GOLD, 10, -3)
        stamp(ctx, "RADIACTIVO", 1100, 160, win(lt, 5.7, 6.1), 100, RED, -6)
        if lt > 7.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.0, 7.4)); ctx.paint()

    def sfx(self):
        return [(1.0, S.riser(1.6), 0.5), (3.6, S.pop(300, 1400, 0.2), 0.6)] + \
            [(5.6 + k * 0.08, S.tick(), 0.3) for k in range(14)] + [(5.7, S.stamp_hit(), 0.8)]


# =============================================================================
# Nº 4 · EL LABORATORIO ATÓMICO (61.9 s)
# =============================================================================
class R_Kit(Scene):
    """1950: un juego de química llamado laboratorio de energía atómica. No es un nombre exagerado."""
    t0, t1, trans = 3.2, 11.25, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 6.3:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("explicar_uno", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.laboratorio_50s(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 0.4, 1.0))
        V.atomic_kit(ctx, 1250, 900, 1.0 * u + 0.01, win(lt, 1.6, 2.6), lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1950", "juego de química", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "NO EXAGERA", 1250, 120, win(lt, 6.4, 6.8), 90, RED, 12, -3)

    def sfx(self):
        return [(0.4, S.pop(300, 1200, 0.15), 0.6), (1.6, S.riser(1.0), 0.3), (6.4, S.stamp_hit(), 0.6)]


class R_Contenido(Scene):
    """Cuatro muestras de uranio, contador Geiger, cámara de niebla... y un cómic."""
    t0, t1, trans = 11.25, 22.4, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.6:
            return pose("contar", self.B, expr="sorprendido"), ()
        if lt < 5.0:
            p = self.B.copy(expr="flipando")
            return reach(p, "r", (700, 560)), ARM_R
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.laboratorio_50s(ctx, lt)
        table(ctx, 760, 1840, 720)

    def mid(self, ctx, lt, jp):
        for k in range(4):
            u = back(win(lt, 0.2 + k * 0.4, 0.6 + k * 0.4))
            if u > 0:
                V.uranium_rock(ctx, 900 + k * 120, 690, 1.3 * u, lt, k)
        if lt > 5.0:
            V.cloud_chamber(ctx, 1450, 560, 140 * back(win(lt, 5.0, 5.5)) + 1, lt)
        if lt > 8.0:
            V.comic_page(ctx, 1720, 500, 0.55, back(win(lt, 8.0, 8.5)), lt)

    def front(self, ctx, lt, jp):
        if 2.6 <= lt < 5.0:
            jj = world_joints(jp)
            V.geiger(ctx, jj["hand_r"][0] + 40, jj["hand_r"][1], 1.0, lt, 0.4 + 0.4 * win(lt, 3.0, 4.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "4 × URANIO", 1080, 520, win(lt, 0.4, 0.8) * (lt < 2.6), 70, V.GREEN_RAD, 10, -3)
        pop_text(ctx, "CONTADOR GEIGER", 1250, 160, win(lt, 2.7, 3.1) * (lt < 5.0), 70, GOLD, 10, -3)
        pop_text(ctx, "CÁMARA DE NIEBLA", 1250, 160, win(lt, 5.1, 5.5) * (lt < 8.0), 70, WHITE, 10, -3)
        pop_text(ctx, "Y UN CÓMIC", 1250, 160, win(lt, 8.1, 8.5), 80, GOLD, 10, -3)

    def sfx(self):
        clicks = [(2.7 + k * 0.11, S.tick(), 0.3) for k in range(20)]
        return [(0.2 + k * 0.4, S.pop(400 + k * 80, 900), 0.4) for k in range(4)] + clicks + \
            [(5.0, S.whoosh(0.4), 0.4), (8.0, S.pop(), 0.5)]


class R_Objetivo(Scene):
    """Objetivo: despertar vocaciones en la era atómica. El manual explicaba cómo buscar uranio. Por si acaso."""
    t0, t1, trans = 22.4, 32.6, "whip"
    B = Pose(x=420, ground=900, scale=1.8)
    TR = Trayecto([(5.0, 300), (8.5, 1300)])

    def jager(self, lt):
        if lt < 4.9:
            return pose("celebrar" if lt < 1.5 else "explicar", self.B, expr="estrella" if lt < 1.5 else "hablando"), ()
        p = self.TR.pose(lt, self.B.copy(expr="feliz", look_y=0.6))
        jj = world_joints(p)
        if lt > 8.7:
            p = pose("encogerse", p, expr="picaro")
            return p, ()
        return reach(p, "r", (jj["hip"][0] + 140, jj["hip"][1] + 20)), ARM_R

    def bg(self, ctx, lt):
        if lt < 4.9:
            V.laboratorio_50s(ctx, lt)
        else:
            F.alpes(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 4.9:
            V.comic_page(ctx, 1300, 520, 0.9, back(win(lt, 0.2, 0.7)), lt)
        else:
            for k, x in enumerate((900, 1500)):
                V.uranium_rock(ctx, x, 905, 1.2, lt, k + 5, 0.6)

    def front(self, ctx, lt, jp):
        if 4.9 <= lt < 8.7:
            jj = world_joints(jp)
            near = max(0.0, 1 - abs(jj["hand_r"][0] - 900) / 400)
            P_x, P_y = jj["hand_r"]
            ctx.move_to(P_x, P_y); ctx.line_to(P_x + 60, P_y + 60)
            ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            V.geiger(ctx, P_x - 60, P_y - 70, 0.7, lt, near)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ERA ATÓMICA", 1300, 120, win(lt, 1.4, 1.8) * (lt < 4.9), 84, GOLD, 10, -3)
        pop_text(ctx, "BUSCA URANIO TÚ MISMO", 1150, 150, win(lt, 5.0, 5.4) * (lt < 8.7), 70, WHITE, 10, -3)
        pop_text(ctx, "POR SI TE QUEDABAS CORTO", 1150, 150, win(lt, 8.7, 9.1), 66, GOLD, 10, -3)

    def sfx(self):
        clicks = [(5.6 + k * 0.17, S.tick(), 0.25) for k in range(16)]
        return [(0.2, S.pop(), 0.4), (1.4, S.coins(3), 0.3), (4.9, S.whoosh(0.5), 0.5), (8.7, S.pop(), 0.4)] + clicks


class R_Peligroso(Scene):
    """¿Era peligroso? Radiación baja... pero el concepto: uranio + caja + árbol + niño de 10 años."""
    t0, t1, trans = 32.6, 46.5, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.3:
            return pose("pensando" if lt < 1.2 else "calma", self.B, expr="pensativo" if lt < 1.2 else "sonrisa"), ()
        return pose("facepalm" if lt > 12.0 else "contar", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.3:
            P.gauge(ctx, 1250, 560, 0.18 * win(lt, 1.2, 2.5), "RADIACIÓN")
        else:
            items = ("URANIO", "CAJA", "ÁRBOL", "NIÑO DE 10")
            for k, s in enumerate(items):
                u = back(win(lt, 7.5 + k * 1.0, 7.9 + k * 1.0))
                if u <= 0:
                    continue
                x = 780 + k * 300
                ctx.save(); ctx.translate(x, 540); ctx.scale(u, u)
                if k == 0:
                    V.uranium_rock(ctx, 0, 0, 2.0, lt, 1)
                elif k == 1:
                    P.gift(ctx, 0, 0, 2.6, (0.85, 0.2, 0.2))
                elif k == 2:
                    ctx.save(); ctx.scale(0.35, 0.35); P.candle_tree(ctx, 0, 300, lt, bulbs=1.0); ctx.restore()
                else:
                    glow(ctx, 0, 0, 140, (1, 1, 1), 0.35)
                    draw_extra(ctx, Pose(x=0, ground=120, scale=0.9, expr="feliz"), "basico")
                ctx.restore()
                text_center(ctx, s, x, 760, 40, WHITE, "Inter Display", outline=6, alpha=min(1, u))
                if k > 0:
                    text_center(ctx, "+", x - 150, 560, 80, GOLD, "Inter Display", outline=8, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿ERA PELIGROSO?", 1250, 150, win(lt, 0.0, 0.4) * (lt < 1.2), 86, WHITE, 10, -3)
        pop_text(ctx, "RADIACIÓN BAJA", 1250, 150, win(lt, 1.3, 1.7) * (lt < 7.3), 80, (0.4, 0.95, 0.5), 10, -3)
        stamp(ctx, "EL CONCEPTO...", 1250, 170, win(lt, 7.4, 7.8), 80, RED, -5)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.3, S.tick(), 0.3), (7.4, S.stamp_hit(), 0.7)] + \
            [(7.5 + k * 1.0, S.pop(500 + k * 100, 1200), 0.5) for k in range(4)]


class R_Museo(Scene):
    """Se vendieron pocos: carísimo. Hoy es de coleccionista. Algunos museos lo exponen... tras un cristal."""
    t0, t1, trans = 46.5, 54.9, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.9:
            return pose("contar" if lt < 2.6 else "flipando", self.B, expr="sorprendido"), ()
        return pose("shh", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        if lt < 4.9:
            V.jugueteria(ctx, lt)
        else:
            V.museo(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 4.9:
            V.atomic_kit(ctx, 1250, 900, 0.8, 0.0, lt)
            P.price_tag(ctx, 1500, 380, win(lt, 0.6, 1.0), "CARÍSIMO", "1950")
            if lt > 2.6:
                V.money_stack(ctx, 1700, 860, 1.4, int(lerp(1, 12, win(lt, 2.6, 4.0))))
        else:
            V.atomic_kit(ctx, 1150, 760, 0.65, 1.0, lt)
            V.glass_case(ctx, 1150, 900, 520, 480, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SE VENDIERON POCOS", 1250, 140, win(lt, 0.2, 0.6) * (lt < 2.6), 72, WHITE, 10, -3)
        pop_text(ctx, "PIEZA DE COLECCIONISTA", 1250, 140, win(lt, 2.7, 3.1) * (lt < 4.9), 66, GOLD, 10, -3)
        pop_text(ctx, "DETRÁS DE UN CRISTAL", 1150, 140, win(lt, 7.0, 7.4), 72, WHITE, 10, -3)

    def sfx(self):
        return [(0.6, S.stamp_hit(), 0.5), (2.7, S.coins(8), 0.5), (4.9, S.whoosh(0.5), 0.5), (7.0, S.clink(3000), 0.5)]


class R_Gente(Scene):
    """Lo peligroso no siempre es el regalo. A veces es la gente que quiere comprarlo."""
    t0, t1, trans = 54.9, 61.95, "glitch"
    B = Pose(x=440, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.3:
            return pose("explicar_uno", self.B, expr="picaro"), ()
        return pose("miedo", self.B, expr="asustado", look_x=1), ()

    def bg(self, ctx, lt):
        V.calle_tienda(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 3.3:
            for k in range(10):
                x = 900 + k * 110
                p = Pose(x=x, ground=880 + (k % 2) * 20, scale=1.3, facing=-1,
                         expr=("enfadado", "gritando", "flipando")[k % 3])
                p = p.copy(hip_lift=abs(math.sin(lt * 8 + k)) * 18 * win(lt, 3.3, 3.8))
                draw_extra(ctx, pose("stop" if k % 3 == 0 else "celebrar", p), ("basico", "empleado", "abuela", "jersey")[k % 4])

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 6 * win(lt, 3.3, 3.8))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO SIEMPRE ES EL REGALO", 1250, 150, win(lt, 0.2, 0.6) * (lt < 3.3), 70, WHITE, 10, -3)
        stamp(ctx, "LA GENTE", 1250, 160, win(lt, 3.4, 3.8), 120, RED, -6)
        if lt > 6.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.6, 7.0)); ctx.paint()

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.3, S.boom(1.0), 0.7), (3.4, S.stamp_hit(), 0.8)]


BLOQUES = {
    "b07": ("salida/voz3/b07.mp3", "salida/v3_b07.mp4",
            [titulo(7, "EL KIT DE\nDETECTIVE", lambda c, t: F.fondo_oscuro(c, t), 3.0), K_Series(), K_Contenido(),
             K_Analisis(), K_Soplar(), K_Retirado(), K_Arbol()]),
    "b06": ("salida/voz3/b06.mp3", "salida/v3_b06.mp4",
            [titulo(6, "NIEVE DE\nAMIANTO", lambda c, t: (V.salon_90(c, t), V.flakes(c, t, 70)), 3.1), N_Blanca(),
             N_Antorcha(), N_Solucion(), N_Cajas(), N_Cine(), N_Hoy(), N_Plomo()]),
    "b05": ("salida/voz3/b05.mp3", "salida/v3_b05.mp4",
            [titulo(5, "ESPUMILLÓN\nDE PLOMO", lambda c, t: (F.casa_madera(c, t, 0.2),
                                                           P.candle_tree(c, 1600, 900, t, bulbs=1.0)), 3.0),
             E_Metal(), E_Pesa(), E_Abuela(), E_Problema(), E_Setenta(), E_Radiactivo()]),
    "b04": ("salida/voz3/b04.mp3", "salida/v3_b04.mp4",
            [titulo(4, "EL LABORATORIO\nATÓMICO", V.laboratorio_50s, 3.2), R_Kit(), R_Contenido(), R_Objetivo(),
             R_Peligroso(), R_Museo(), R_Gente()]),
}

if __name__ == "__main__":
    main(BLOQUES)
