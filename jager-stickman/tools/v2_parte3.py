"""Vídeo 2 · Nº 3 (Grecia) + Nº 2 (Belsnickel) + Nº 1 (Perchta) + cierre."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, dance, laugh, pose, reach, run, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v2 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, coin, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager import montaje as M  # noqa: E402
from jager.montaje import Scene, montar, stills  # noqa: E402
M.MUSIC = "vals_oscuro"
from v2_parte2 import titulo  # noqa: E402

ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
ARMS = ARM_R + ARM_L


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def subsuelo(ctx, lt):
    F._grad(ctx, (0.18, 0.12, 0.10), (0.08, 0.05, 0.04), 0, 1080)
    for k in range(40):
        x, y = (k * 197) % 1920, (k * 113) % 1080
        ctx.arc(x, y, 6 + k % 5, 0, 2 * math.pi); ctx.set_source_rgba(0.35, 0.25, 0.18, 0.5); ctx.fill()


# =============================================================================
# Nº 3 · GRECIA (64.4 s)
# =============================================================================
class K_Duendes(Scene):
    """«Bajo la tierra viven los kalikántzaros... serrar el árbol que sostiene el mundo. Sierran y sierran.»"""
    t0, t1, trans = 2.3, 18.1, "whip"
    B = Pose(x=360, ground=1000, scale=1.5)

    def cut(self, lt):
        return ease(win(lt, 3.0, 15.6)) * 0.95

    def jager(self, lt):
        if lt < 8.0:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("miedo" if lt > 12.5 else "pensando", self.B, look_x=1), ()

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 3 * self.cut(lt))

    def bg(self, ctx, lt):
        subsuelo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.world_tree(ctx, 1250, 1040, self.cut(lt), lt)
        for k, (x, d) in enumerate(((1100, 1), (1420, -1))):
            V.kallikantzaros(ctx, x, 1000, 1.4, lt, k, "saw")
            V.saw(ctx, 1250 - 70 * d, 1040 - 300, 0 if d > 0 else 180, 1.0)
        for k in range(10):                                    # serrín
            u = (lt * 1.2 + k / 10) % 1
            ctx.arc(1250 + math.sin(k * 3) * 60, 740 + u * 280, 4, 0, 2 * math.pi)
            ctx.set_source_rgba(0.85, 0.7, 0.45, 1 - u); ctx.fill()

    def ui(self, ctx, lt, jp):
        chip(ctx, "GRECIA · BAJO TIERRA", "los kalikántzaros", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "SIERRAN Y SIERRAN", 960, 160, win(lt, 10.9, 11.3) * (lt < 15.6), 84, GOLD, 12, -3)
        pop_text(ctx, "¡CASI!", 1250, 300, win(lt, 15.0, 15.3), 120, RED, 12, -6)

    def sfx(self):
        return [(0.2, S.pop(), 0.5)] + [(2.8 + k * 0.4, S.whoosh(0.2), 0.2) for k in range(32)] + [(15.0, S.boom(0.8), 0.6)]


class K_Navidad(Scene):
    """«Llega la Navidad. Suben a la superficie... chimeneas, apagan el fuego, tiran la comida.»"""
    t0, t1, trans = 18.1, 31.5, "flash"
    B = Pose(x=1500, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 2.0:
            return pose("sorpresa", self.B), ()
        return pose("flipando" if int(lt) % 2 else "miedo", self.B, look_x=-1), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)
        if lt < 7.0:
            P.fireplace(ctx, 600, 900, lt, 520)
        else:
            ctx.rectangle(340, 480, 520, 420); ctx.set_source_rgb(0.62, 0.35, 0.25); ctx.fill()
            ctx.rectangle(450, 640, 300, 260); ctx.set_source_rgb(0.12, 0.08, 0.06); ctx.fill()
            P.smoke(ctx, 600, 780, lt, 0.8)
        ctx.rectangle(950, 720, 360, 30); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()

    def mid(self, ctx, lt, jp):
        if lt < 2.0:
            return
        for k in range(5):
            u = win(lt, 2.0 + k * 0.5, 3.5 + k * 0.5)
            x = lerp(600, 300 + k * 260, ease_out(u))
            y = lerp(500, 900, ease_out(u))
            V.kallikantzaros(ctx, x + math.sin(lt * 3 + k) * 30, y, 1.0, lt, k, "walk")
        for k in range(3):                                   # comida volando
            u = (lt * 0.6 + k / 3) % 1
            if lt > 9.0:
                V.drumstick(ctx, 1100 + k * 80 + u * 300, 700 - math.sin(math.pi * u) * 300, 1.0, u * 400)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LLEGA LA NAVIDAD", 960, 160, win(lt, 0.1, 0.5) * (lt < 1.8), 90, GOLD, 12, -3)
        pop_text(ctx, "12 DÍAS DE TRAVESURAS", 960, 160, win(lt, 2.0, 2.4) * (lt < 5.6), 80, (1, 1, 1), 10, -3)
        caps = [(5.6, "POR LA CHIMENEA"), (7.0, "APAGAN EL FUEGO"), (9.0, "TIRAN LA COMIDA")]
        for k, (t, s) in enumerate(caps):
            nxt = caps[k + 1][0] if k + 1 < len(caps) else 99
            pop_text(ctx, s, 960, 160, win(lt, t, t + 0.3) * (lt < nxt), 80, GOLD, 10, -3)

    def sfx(self):
        return [(0.1, S.boom(0.8), 0.6)] + [(2.0 + k * 0.5, S.pop(300, 600), 0.4) for k in range(5)] + \
            [(7.0, S.whoosh(0.5, False), 0.5)] + [(9.0 + k * 0.6, S.pop(500, 200, 0.06), 0.3) for k in range(6)]


class K_Cura(Scene):
    """«Mientras están arriba, el árbol se cura solo. Cuando vuelven, en Reyes, empezar desde cero.»"""
    t0, t1, trans = 31.5, 36.8, "zoom"
    B = Pose(x=360, ground=1000, scale=1.5)

    def jager(self, lt):
        return pose("encogerse" if lt < 3.0 else "triste", self.B, expr="picaro" if lt < 3 else "aburrido"), ()

    def bg(self, ctx, lt):
        subsuelo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.world_tree(ctx, 1250, 1040, 0.95 * (1 - ease(win(lt, 0.3, 2.5))), lt)
        if lt > 3.0:
            for k in range(2):
                V.kallikantzaros(ctx, 1100 + k * 320, 1000, 1.4, lt, k, "walk")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SE CURA SOLO", 1250, 160, win(lt, 0.6, 1.0) * (lt < 3.0), 84, (0.5, 1, 0.6), 12, -3)
        pop_text(ctx, "DESDE CERO", 1250, 160, win(lt, 3.2, 3.6), 96, RED, 12, -3)

    def sfx(self):
        return [(0.5, S.riser(1.6), 0.4), (3.2, S.pop(400, 200, 0.15), 0.6)]


class K_Colador(Scene):
    """«¿Cómo te defiendes? Fuego toda la noche. Y un colador en la puerta: se ponen a contar agujeros...»"""
    t0, t1, trans = 36.8, 58.8, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 3.7:
            return pose("pensando", self.B), ()
        if lt < 6.0:
            return pose("presentar", self.B, expr="feliz", look_x=0.8), ()
        if lt < 15.4:
            return pose("shh", self.B), ()
        if lt < 18.0:
            return pose("pulgar_arriba", self.B, expr="guino"), ()
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        day = ease(win(lt, 13.0, 15.0))
        F.casa_madera(ctx, lt, 0.7 - 0.5 * day)
        P.fireplace(ctx, 1600, 900, lt, 380)
        P.door(ctx, 1050, 900, 0.0)

    def mid(self, ctx, lt, jp):
        if lt > 5.9:
            V.colander(ctx, 1050, 880, 1.1)
        if 7.6 < lt < 15.5:
            x = 1050 + 120
            if lt > 13.5:
                x = lerp(1170, 2200, ease(win(lt, 13.5, 15.2)))
            V.kallikantzaros(ctx, x, 900, 1.2, lt, 1, "walk" if lt > 13.5 else "stand")
            if lt < 13.5:
                n = int((lt - 7.6) * 3) % 12 + 1
                text_center(ctx, f"{n}... ¿{n + 1}?", x, 600, 46, (1, 1, 1), "Inter Display", outline=8)
        if lt > 13.0:
            glow(ctx, 1050, 300, 400, (1, 0.9, 0.5), 0.3 * ease(win(lt, 13.0, 15.0)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CÓMO TE DEFIENDES?", 960, 160, win(lt, 0.05, 0.4) * (lt < 1.2), 84, GOLD, 12, -3)
        pop_text(ctx, "1. FUEGO TODA LA NOCHE", 960, 160, win(lt, 1.3, 1.7) * (lt < 5.9), 70, (1, 0.6, 0.2), 10, -3)
        pop_text(ctx, "2. UN COLADOR", 960, 160, win(lt, 5.9, 6.3) * (lt < 15.4), 84, GOLD, 12, -3)
        pop_text(ctx, "¡SALE EL SOL!", 960, 160, win(lt, 15.5, 15.9) * (lt < 17.8), 90, (1, 0.85, 0.3), 12, -3)
        if lt > 17.8:
            stamp(ctx, "1 € EN EL BAZAR", 1300, 300, win(lt, 20.8, 21.4), 80, RED, -6, "método antiduendes")

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (5.9, S.clink(2400), 0.6)] + [(7.6 + k * 0.66, S.tick(), 0.3) for k in range(9)] + \
            [(13.5, S.whoosh(0.6), 0.5), (15.5, S.riser(0.5), 0.4), (20.8, S.stamp_hit(), 0.8)]


class K_Leccion(Scene):
    """«Pero lo que viene ahora no se distrae con un colador. Lo que viene ahora te pregunta la lección.»"""
    t0, t1, trans = 58.8, 64.8, "flash"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("explicar" if lt < 2.8 else "miedo", self.B, expr="picaro" if lt < 2.8 else "asustado"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.85)

    def mid(self, ctx, lt, jp):
        if lt > 2.8:
            x = lerp(2200, 1350, ease_out(win(lt, 2.8, 4.0)))
            bp = Pose(x=x, ground=900, scale=2.0, facing=-1, expr="enfadado")
            bp = pose("senalar_izq", bp)
            V.draw_char(ctx, bp, "belsnickel", lt)
            xx, yy, a = P.hand_frame(world_joints(bp), "r")
            P.birch(ctx, xx, yy, a, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿TE SABES LA LECCIÓN?", 960, 160, win(lt, 3.6, 4.0), 84, RED, 12, -3)
        if lt > 5.4:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.4, 5.9)); ctx.paint()

    def sfx(self):
        return [(2.8, S.boom(1.0), 0.8), (3.6, S.stamp_hit(), 0.7)]


# =============================================================================
# Nº 2 · PENSILVANIA, BELSNICKEL (48.8 s)
# =============================================================================
def granja(ctx, lt, inside=False):
    if inside:
        F.casa_madera(ctx, lt, 0.45)
        P.fireplace(ctx, 1700, 900, lt, 320)
    else:
        F._grad(ctx, (0.75, 0.80, 0.90), (0.95, 0.96, 1.0), 0, 860)
        ctx.rectangle(1150, 480, 500, 380); ctx.set_source_rgb(0.70, 0.18, 0.15); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(1120, 480); ctx.line_to(1400, 300); ctx.line_to(1680, 480); ctx.close_path()
        ctx.set_source_rgb(0.40, 0.25, 0.15); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.stroke()
        ctx.rectangle(0, 860, 1920, 220); ctx.set_source_rgb(0.95, 0.96, 1.0); ctx.fill()
        F.islandia_fg(ctx, lt)


class P_Inmigrantes(Scene):
    """«Inmigrantes alemanes... Belsnickel. Pieles viejas y sucias, hollín, y una vara.»"""
    t0, t1, trans = 4.3, 19.3, "whip"
    B = Pose(x=420, ground=900, scale=1.7)
    tr = Trayecto([(5.6, 2200), (8.4, 1300)])

    def jager(self, lt):
        if lt < 5.6:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("miedo", self.B, look_x=1).copy(hip_lift=hop(lt, 7.0, 40)), ()

    def bg(self, ctx, lt):
        granja(ctx, lt, False)

    def mid(self, ctx, lt, jp):
        if lt < 5.6:
            ctx.rectangle(0, 760, 1920, 110); ctx.set_source_rgb(0.30, 0.45, 0.62); ctx.fill()
            P.ship_big(ctx, lerp(-400, 760, ease(win(lt, 0, 4.5))), 760, 1.0, lt)
            return
        base = Pose(x=2200, ground=900, scale=2.0, facing=-1, expr="enfadado")
        x, moving, f, ph, u = self.tr.at(lt, base.scale)
        p = walk(base.copy(x=x), ph, -1).copy(expr="enfadado") if moving else base.copy(x=x)
        V.draw_char(ctx, p, "belsnickel", lt)
        xx, yy, a = P.hand_frame(world_joints(p), "r")
        P.birch(ctx, xx, yy, a, 1.0)

    def ui(self, ctx, lt, jp):
        chip(ctx, "PENSILVANIA, EE. UU.", "inmigrantes alemanes", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "BELSNICKEL", 1300, 160, win(lt, 5.8, 6.2), 110, RED, 12, -3)
        lab = [(9.0, "PIELES SUCIAS"), (11.5, "CARA CON HOLLÍN"), (13.0, "Y UNA VARA")]
        for k, (t, s) in enumerate(lab):
            nxt = lab[k + 1][0] if k + 1 < len(lab) else 99
            pop_text(ctx, s, 1300, 980, win(lt, t, t + 0.3) * (lt < nxt), 70, GOLD, 10, -3)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (5.6, S.boom(1.0), 0.7)] + [(5.8 + k * 0.7, S.boom(0.4), 0.3) for k in range(4)] + \
            [(t, S.pop(), 0.4) for t in (9.0, 11.5, 13.0)]


class P_Examen(Scene):
    """«Y entonces empezaba el examen. ¿Te has portado bien? ¿La lección? ¿Rezar? ¿Cantar?...»"""
    t0, t1, trans = 19.3, 38.0, "zoom"
    B = Pose(x=1100, ground=900, scale=1.6)
    Q = [(2.6, "¿TE HAS PORTADO BIEN?"), (4.0, "¿TE SABES LA LECCIÓN?"), (5.3, "¿SABES REZAR?"), (6.5, "¿SABES CANTAR?")]

    def jager(self, lt):
        if lt < 7.7:
            return pose("miedo", self.B, look_x=1).copy(torso=math.sin(lt * 20) * 1.5), ()
        if lt < 11.5:
            return pose("celebrar", self.B).copy(hip_lift=hop(lt, 7.8, 40)), ()
        if lt < 13.0:
            return pose("agachado", self.B, expr="sonrisa"), ()
        return pose("agachado", self.B, expr="llorando").copy(hip_lift=hop(lt, 12.0, 30) + hop(lt, 17.6, 30)), ()

    def bg(self, ctx, lt):
        granja(ctx, lt, True)

    def mid(self, ctx, lt, jp):
        bp = Pose(x=1500, ground=900, scale=2.0, facing=-1, expr="enfadado")
        swing = (11.8 < lt < 12.2) or (17.4 < lt < 17.8)
        bp = bp.copy(arm_r_up=150 if not swing else 60, arm_r_lo=20, hand_r="puno")
        V.draw_char(ctx, bp, "belsnickel", lt)
        xx, yy, a = P.hand_frame(world_joints(bp), "r")
        P.birch(ctx, xx, yy, a, 1.0)
        for k in range(3):
            kid = Pose(x=420 + k * 150, ground=900, scale=1.1, facing=1, expr="asustado")
            draw_extra(ctx, pose("miedo", kid).copy(torso=math.sin(lt * 18 + k) * 2), "basico")
        if 7.7 < lt < 11.5:
            for k in range(6):
                u = win(lt, 7.8 + k * 0.1, 8.6 + k * 0.1)
                ctx.arc(lerp(1450, 1100 + k * 15, u), lerp(520, 700, u) - math.sin(math.pi * u) * 120, 10, 0, 2 * math.pi)
                ctx.set_source_rgb(*((0.95, 0.3, 0.4), GOLD, (0.4, 0.8, 1))[k % 3]); ctx.fill()
        if lt > 12.8:
            for k in range(8):                                # caramelos en el suelo
                ctx.arc(1000 + k * 40, 890, 9, 0, 2 * math.pi)
                ctx.set_source_rgb(*((0.95, 0.3, 0.4), GOLD, (0.4, 0.8, 1))[k % 3]); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL EXAMEN", 960, 160, win(lt, 0.1, 0.5) * (lt < 2.6), 100, RED, 12, -3)
        for k, (t, s) in enumerate(self.Q):
            nxt = self.Q[k + 1][0] if k + 1 < len(self.Q) else 7.7
            pop_text(ctx, s, 960, 160, win(lt, t, t + 0.25) * (lt < nxt), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "BIEN: CARAMELOS", 960, 160, win(lt, 7.8, 8.2) * (lt < 11.0), 84, (0.5, 1, 0.6), 12, -3)
        pop_text(ctx, "MAL: ¡VARAZO!", 960, 160, win(lt, 11.9, 12.2) * (lt < 12.9), 100, RED, 12, -4)
        pop_text(ctx, "TRAMPA DE CARAMELOS", 960, 160, win(lt, 13.0, 13.4) * (lt < 17.5), 76, GOLD, 10, -3)
        pop_text(ctx, "¡VARAZO!", 1100, 400, win(lt, 17.5, 17.8), 110, RED, 12, 6)

    def sfx(self):
        return [(t, S.pop(), 0.4) for t, _ in self.Q] + [(7.8, S.coins(5), 0.4), (11.9, S.whoosh(0.2), 0.6),
                                                      (12.0, S.stamp_hit(), 0.8), (17.5, S.whoosh(0.2), 0.6), (17.6, S.stamp_hit(), 0.8)]


class P_TodoEnUno(Scene):
    """«Es Papá Noel, Krampus y un profesor de matemáticas... todo en uno.»"""
    t0, t1, trans = 38.0, 42.6, "glitch"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)

    def mid(self, ctx, lt, jp):
        draw_extra(ctx, Pose(x=800, ground=900, scale=1.4, expr="feliz"), "santa")
        draw_extra(ctx, Pose(x=1150, ground=900, scale=1.4, expr="enfadado"), "krampus", tongue=0.5)
        draw_extra(ctx, pose("senalar", Pose(x=1500, ground=900, scale=1.4, expr="enfadado")), "inventor")
        text_center(ctx, "2+2=?", 1700, 450, 50, (0.1, 0.1, 0.11), "Inter Display")
        for k, x in enumerate((975, 1325)):
            text_center(ctx, "+", x, 650, 90, GOLD, "Inter Display", outline=8)
        if lt > 3.4:
            text_center(ctx, "= BELSNICKEL", 1150, 950, 70, RED, "Inter Display", outline=10, alpha=win(lt, 3.4, 3.7))

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (1.3, S.pop(), 0.4), (2.4, S.pop(), 0.4), (3.4, S.stamp_hit(), 0.7)]


class P_Uno(Scene):
    """«Y ahora sí. El número uno. La que te dije al principio. La que no vas a poder olvidar.»"""
    t0, t1, trans = 42.6, 49.2, "flash"
    B = Pose(x=700, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("senalar" if lt > 1.2 else "reposo", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.alpes(ctx, lt, 0.6)
        if lt > 2.3:
            x = lerp(2200, 1450, ease_out(win(lt, 2.3, 3.6)))
            V.draw_char(ctx, Pose(x=x, ground=900, scale=2.1, facing=-1, expr="enfadado"), "perchta_fea", lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 1", 1750, 150, win(lt, 1.2, 1.6), 130, GOLD, 12, -4)
        vignette(ctx, 1920, 1080, 0.4 + 0.5 * win(lt, 3.6, 6.0))
        if lt > 5.8:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.8, 6.4)); ctx.paint()

    def sfx(self):
        return [(1.2, S.boom(0.8), 0.7), (2.3, S.drone(4.0, 38), 1.0), (3.6, S.boom(1.2), 0.8)]


# =============================================================================
# Nº 1 · ALPES, PERCHTA (63.6 s)
# =============================================================================
class Pe_Intro(Scene):
    """«Folclore de Austria y sur de Alemania: Perchta. Doce noches, víspera de Reyes.»"""
    t0, t1, trans = 2.3, 13.0, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 5 else "agachado", self.B, expr="hablando" if lt < 5 else "asustado"), ()

    def bg(self, ctx, lt):
        F.pueblo_alpino(ctx, lt)
        ctx.set_source_rgba(0.05, 0.03, 0.1, 0.35); ctx.paint()

    def mid(self, ctx, lt, jp):
        x = lerp(2200, -300, ((lt - 4.0) / 6.5)) if lt > 4.0 else 2300
        V.draw_char(ctx, walk(Pose(x=x, ground=900, scale=1.9, facing=-1, expr="enfadado"), lt, -1).copy(expr="enfadado"),
                    "perchta_fea", lt)

    def fg(self, ctx, lt):
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "AUSTRIA · SUR DE ALEMANIA", "Perchta", 60, 60, win(lt, 0.2, 0.9), 660)
        text_center(ctx, f"NOCHE {min(12, 1 + int(max(0, lt - 4.5) * 1.8))} / 12", 1600, 200, 50, (1, 1, 1), "Inter Display",
                    outline=8, alpha=win(lt, 4.5, 4.9))

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (4.0, S.drone(6.0, 40), 1.0)] + [(4.5 + k * 0.55, S.tick(), 0.3) for k in range(11)]


class Pe_Reglas(Scene):
    """«Vigila dos cosas: trabajo del año (hilar el lino) y comer lo que manda la tradición. Si cumples, moneda de plata.»"""
    t0, t1, trans = 13.0, 29.7, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.2:
            return pose("contar", self.B, hand_r="paz"), ()
        if lt < 7.2:
            p = self.B.copy(expr="nervioso", hand_r="puno")
            return reach(p, "r", (820 + math.sin(lt * 6) * 20, 640)), ARM_R
        if lt < 13.9:
            p = self.B.copy(expr="asco", hand_r="puno")
            jj = world_joints(p)
            k = abs(math.sin(lt * 3))
            return reach(p, "r", (jj["head"][0] + 30, jj["head"][1] + 40 + 60 * (1 - k))), ARM_R
        return pose("celebrar", self.B).copy(hip_lift=hop(lt, 14.1, 50)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)

    def mid(self, ctx, lt, jp):
        if 2.2 < lt < 7.2:
            P.spinning_wheel(ctx, 900, 900, lt, 1.5)
        if 7.2 < lt < 13.9:
            ctx.rectangle(700, 720, 300, 24); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()
            ctx.save(); ctx.translate(850, 712); ctx.scale(90, 20); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.95, 0.95, 0.92); ctx.fill()
            ctx.save(); ctx.translate(830, 700); ctx.scale(40, 14); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.75, 0.8, 0.85); ctx.fill()
        pp = Pose(x=1500, ground=900, scale=2.0, facing=-1, expr="neutral")
        V.draw_char(ctx, pose("jarras", pp) if lt < 13.9 else reach(pp, "l", (1250, 600)), "perchta", lt)
        if lt > 13.9:
            coin(ctx, lerp(1250, 700, ease(win(lt, 14.0, 14.8))), lerp(600, 520, ease(win(lt, 14.0, 14.8))) -
                 math.sin(math.pi * win(lt, 14.0, 14.8)) * 120, 22, lt * 8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VIGILA 2 COSAS", 960, 160, win(lt, 0.05, 0.4) * (lt < 2.2), 90, GOLD, 12, -3)
        pop_text(ctx, "1. HILAR EL LINO", 960, 160, win(lt, 2.4, 2.8) * (lt < 7.2), 84, (1, 1, 1), 10, -3)
        pop_text(ctx, "2. PESCADO Y GACHAS", 960, 160, win(lt, 7.4, 7.8) * (lt < 13.9), 84, (1, 1, 1), 10, -3)
        pop_text(ctx, "¡MONEDA DE PLATA!", 960, 160, win(lt, 14.0, 14.4), 90, (0.85, 0.88, 0.95), 12, -3)

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (2.4, S.pop(), 0.4), (7.4, S.pop(), 0.4), (14.0, S.clink(3000), 0.7)]


class Pe_Tripa(Scene):
    """«Si no has cumplido... te abre la tripa, la rellena de paja y piedras, y te la cose.»"""
    t0, t1, trans = 29.7, 39.6, "glitch"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 1.6:
            return pose("miedo", self.B, look_x=1), ()
        p = self.B.copy(expr="flipando", hand_r="abierta", hand_l="abierta")
        jj = world_joints(p)
        p = reach(p, "r", (jj["hip"][0] + 30, jj["hip"][1] - 50)); p = reach(p, "l", (jj["hip"][0] - 30, jj["hip"][1] - 50))
        return p, ARMS

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.9)

    def mid(self, ctx, lt, jp):
        pp = Pose(x=1350, ground=900, scale=2.1, facing=-1, expr="enfadado")
        V.draw_char(ctx, pose("senalar_izq", pp), "perchta_fea", lt)

    def front(self, ctx, lt, jp):
        if lt > 1.6:
            jj = world_joints(jp)
            hx, hy = jj["hip"]
            ctx.set_source_rgb(0, 0, 0); ctx.rectangle(hx - 60, hy - 90, 120, 40); ctx.fill()
            text_center(ctx, "CENSURADO", hx, hy - 70, 22, (1, 1, 1), "Inter Display")
            for k in range(16):                              # paja y piedras saliendo
                u = (lt * 0.9 + k / 16) % 1
                x = hx + (k - 8) * 14 + u * (k - 8) * 20
                y = hy - 70 - math.sin(math.pi * u) * 160
                if k % 3:
                    ctx.move_to(x, y); ctx.line_to(x + 18, y - 6)
                    ctx.set_source_rgba(0.95, 0.80, 0.35, 1 - u); ctx.set_line_width(5); ctx.stroke()
                else:
                    ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.55, 0.58, 1 - u); ctx.fill()
            if lt > 7.9:                                     # cosido
                for k in range(5):
                    ctx.move_to(hx - 40 + k * 20, hy - 100); ctx.line_to(hx - 30 + k * 20, hy - 40)
                ctx.set_source_rgb(0.9, 0.9, 0.9); ctx.set_line_width(4); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SI NO HAS CUMPLIDO...", 960, 160, win(lt, 0.05, 0.4) * (lt < 1.6), 84, RED, 12, -3)
        pop_text(ctx, "PAJA Y PIEDRAS", 960, 160, win(lt, 4.4, 4.8) * (lt < 7.9), 96, GOLD, 12, -3)
        pop_text(ctx, "...Y TE COSE", 960, 160, win(lt, 7.9, 8.3), 96, (1, 1, 1), 12, -3)

    def sfx(self):
        return [(0.05, S.boom(1.0), 0.7), (1.6, S.glitch_sfx(0.5), 0.6), (1.7, S.stamp_hit(), 0.6)] + \
            [(7.9 + k * 0.2, S.tick(), 0.4) for k in range(6)]


class Pe_Deberes(Scene):
    """«Sí. La versión alpina de que te regañen por no hacer los deberes.»"""
    t0, t1, trans = 39.6, 44.1, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("facepalm" if lt < 0.6 else "encogerse", self.B, expr="aburrido" if lt < 0.6 else "picaro"), ()

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)

    def mid(self, ctx, lt, jp):
        ctx.rectangle(820, 200, 760, 460); ctx.set_source_rgb(0.15, 0.30, 0.20); ctx.fill_preserve()
        ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.set_line_width(16); ctx.stroke()
        text_center(ctx, "DEBERES: 0/10", 1200, 330, 60, (0.95, 0.95, 0.9), "Inter Display")
        text_center(ctx, "CASTIGO: PAJA", 1200, 450, 60, (1, 0.7, 0.7), "Inter Display", alpha=win(lt, 1.0, 1.4))
        V.draw_char(ctx, reach(Pose(x=1700, ground=900, scale=1.9, facing=-1, expr="enfadado"), "l", (1500, 400)),
                    "perchta_fea", lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SÍ.", 420, 300, win(lt, 0.0, 0.3) * (lt < 0.8), 120, (1, 1, 1), 12, 0)

    def sfx(self):
        return [(0.0, S.stamp_hit(), 0.6), (1.0, S.pop(), 0.4)]


class Pe_Desfile(Scene):
    """«Hoy se celebran desfiles con máscaras: bonitas que dan suerte, horribles que ahuyentan... la gente las persigue.»"""
    t0, t1, trans = 44.1, 57.2, "zoom"
    B = Pose(x=960, ground=930, scale=1.6)

    def jager(self, lt):
        if lt < 4.8:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 10.0:
            return pose("flipando", self.B), ()
        return run(self.B.copy(expr="feliz"), lt * 1.5, 1).copy(expr="feliz"), ()

    def bg(self, ctx, lt):
        off = max(0.0, lt - 10.0) * 400
        ctx.save(); ctx.translate(-(off % 330), 0)
        F.calle_fiesta(ctx, lt, 0.3)
        ctx.restore()

    def mid(self, ctx, lt, jp):
        for k in range(4):
            ugly = k % 2 == 1
            x = 300 + k * 430 if lt < 10 else 1300 + k * 160
            p = Pose(x=x, ground=930, scale=1.4, facing=-1, expr="feliz")
            if lt > 10:
                p = run(p, lt * 1.6 + k, 1).copy(expr="feliz")
            if abs(x - 960) > 120 or lt > 10:
                V.draw_char(ctx, p, "perchta_fea" if ugly else "perchta", lt)
        if lt > 10:
            for k in range(3):
                p = run(Pose(x=500 - k * 160, ground=930, scale=1.2, expr="feliz"), lt * 1.6 + k * 0.4, 1).copy(expr="feliz")
                draw_extra(ctx, p, "basico")

    def ui(self, ctx, lt, jp):
        chip(ctx, "AUSTRIA, HOY", "desfiles de Perchta", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "BONITAS = SUERTE", 960, 160, win(lt, 4.9, 5.3) * (lt < 7.4), 80, (0.95, 0.6, 0.7), 10, -3)
        pop_text(ctx, "HORRIBLES = AHUYENTAN", 960, 160, win(lt, 7.4, 7.8) * (lt < 10.0), 80, RED, 10, -3)
        pop_text(ctx, "¡Y LAS PERSIGUEN!", 960, 160, win(lt, 10.2, 10.6), 90, GOLD, 12, -3)

    def sfx(self):
        bells = [(k * 0.3, S.clink(1100 + (k % 4) * 200, 0.25), 0.2) for k in range(40)]
        return bells + [(4.9, S.pop(), 0.4), (7.4, S.pop(), 0.4), (10.2, S.pop(), 0.5)]


class Pe_Colador(Scene):
    """«Si este año no terminas lo que tenías pendiente... ten cerca un colador. Por si acaso.»"""
    t0, t1, trans = 57.2, 64.0, "flash"
    B = Pose(x=700, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 4.0:
            return pose("explicar", self.B, expr="picaro"), ()
        p = self.B.copy(expr="guino", hand_r="puno")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 120, jj["head"][1] - 40)), ARM_R

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt > 4.0:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            V.colander(ctx, x + 30, y - 20, 1.3 * back(win(lt, 4.0, 4.4)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "POR SI ACASO", 1300, 980, win(lt, 5.6, 6.0), 96, GOLD, 12, -3)

    def sfx(self):
        return [(4.0, S.clink(2400), 0.6), (5.6, S.pop(), 0.5)]


# =============================================================================
# CIERRE (43.2 s)
# =============================================================================
class C_Pepinillo(Scene):
    """«Antes de irme, un regalo: un pepinillo en el árbol... el primero que lo encuentra gana.»"""
    t0, t1, trans = 0.0, 12.6, "open"
    B = Pose(x=560, ground=900, scale=1.8)
    PK = (1330, 520)

    def jager(self, lt):
        if lt < 6.6:
            p = self.B.copy(expr="pensativo", hand_r="dedo", look_x=1)
            k = lt * 0.9
            return reach(p, "r", (1150 + math.sin(k) * 100, 520 + math.cos(k * 1.3) * 100)), ARM_R
        if lt < 9.5:
            p = self.B.copy(x=900, expr="estrella", hand_r="puno")
            return reach(p, "r", self.PK), ARM_R
        return pose("celebrar", self.B.copy(x=900)).copy(hip_lift=hop(lt, 9.6, 50)), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1300, 900, lt, 0, 0, bulbs=1.0)
        if lt < 7.0:
            V.pickle_ornament(ctx, *self.PK, 1.0, 0.0)
        if lt > 9.5:
            P.trophy(ctx, 1600, 900 - 40, 1.2 * back(win(lt, 9.6, 10.0)))

    def front(self, ctx, lt, jp):
        if lt >= 7.0:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            V.pickle_ornament(ctx, x, y - 30, 1.1, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN REGALO", 960, 160, win(lt, 0.1, 0.5) * (lt < 2.0), 90, GOLD, 12, -3)
        pop_text(ctx, "¿DÓNDE ESTÁ EL PEPINILLO?", 960, 160, win(lt, 2.2, 2.6) * (lt < 6.8), 72, (0.5, 0.9, 0.4), 10, -3)
        pop_text(ctx, "¡PREMIO!", 960, 160, win(lt, 7.0, 7.4) * (lt < 9.8), 100, GOLD, 12, -3)
        pop_text(ctx, "«TRADICIÓN ALEMANA»", 960, 160, win(lt, 9.9, 10.3), 80, (1, 1, 1), 10, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (2.2, S.pop(), 0.4), (7.0, S.clink(2800), 0.6), (9.6, S.riser(0.4), 0.4)]


class C_Aleman(Scene):
    """«Si le preguntas a un alemán, no tiene ni idea. Invento para vender adornos. Es mentira.»"""
    t0, t1, trans = 12.6, 28.2, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.0:
            p = self.B.copy(expr="feliz", hand_r="puno")
            return reach(p, "r", (820, 560)), ARM_R
        if lt < 14.6:
            return pose("pensando", self.B), ()
        return pose("facepalm", self.B), ()

    def bg(self, ctx, lt):
        if lt < 6.0:
            F.pueblo_alpino(ctx, lt)
        else:
            F.galeria(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 6.0:
            de = Pose(x=1150, ground=900, scale=1.8, facing=-1, expr="sorprendido" if lt > 1.5 else "neutral")
            draw_extra(ctx, pose("encogerse", de) if lt > 1.5 else de, "basico")
            h = world_joints(de)["head"]
            if lt > 2.0:
                text_center(ctx, "???", h[0], h[1] - 90, 70, (1, 1, 1), "Inter Display", outline=8)
        elif lt < 14.6:
            ctx.rectangle(950, 360, 600, 380); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "¡ADORNOS DE CRISTAL!", 1250, 420, 40, RED, "Inter Display")
            V.pickle_ornament(ctx, 1150, 560, 1.6)
            text_center(ctx, "OFERTA", 1400, 600, 50, (0.1, 0.1, 0.11), "Inter Display")
            for k in range(5):
                coin(ctx, 1000 + k * 120, 690, 16, lt * 6 + k)
        else:
            V.pickle_ornament(ctx, 1250, 520, 2.5)
            stamp(ctx, "MENTIRA", 1250, 520, win(lt, 15.4, 15.9), 130, RED, -8)

    def ui(self, ctx, lt, jp):
        if lt < 6.0:
            chip(ctx, "ALEMANIA", "«¿pepinillo? ¿qué pepinillo?»", 60, 60, win(lt, 0.2, 0.9), 680)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (2.0, S.pop(400, 900), 0.5), (6.0, S.whoosh(0.4), 0.4), (7.0, S.coins(5), 0.4),
                (15.4, S.stamp_hit(), 1.0)]


class C_CTA(Scene):
    """«Like, que la Befana lo apunta todo. Suscríbete... Yo soy Jager... esconde la escoba. Por si las brujas.»"""
    t0, t1, trans = 28.2, 44.0, "flash"
    B = Pose(x=560, ground=900, scale=2.0)
    LIKE = (1250, 420)
    SUB = (1250, 600)
    tr_out = Trayecto([(12.0, 560), (15.0, 2200)])

    def jager(self, lt):
        if lt < 1.0:
            return pose("senalar", self.B, expr="feliz"), ()
        if lt < 1.6:
            return reach(self.B.copy(expr="feliz", hand_r="dedo"), "r", self.LIKE), ARM_R
        if lt < 3.3:
            return pose("pulgar_arriba", self.B, expr="guino"), ()
        if lt < 4.0:
            return reach(self.B.copy(expr="feliz", hand_r="dedo"), "r", self.SUB), ARM_R
        if lt < 10.3:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 11.6:
            return pose("senalarse", self.B), ()
        if lt < 12.0:
            return self.B.copy(facing=2), ()
        p = self.tr_out.pose(lt, self.B.copy(expr="picaro"))
        return (p.copy(facing=2) if not self.tr_out.at(lt, 2.0)[1] else p), ()

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.like_button(ctx, *self.LIKE, win(lt, 0.2, 0.6) * (lt < 10.3), 1.0 if 1.4 < lt < 10.3 else 0)
        P.sub_button(ctx, *self.SUB, win(lt, 3.0, 3.5) * (lt < 10.3), 1.0 if lt > 3.8 else 0)
        P.comment_bubble(ctx, 1300, 820, win(lt, 6.8, 7.3) * (lt < 10.3), "¡Yo, la de los patines!")
        if 0.8 < lt < 3.2:                                   # la Befana apuntando
            V.draw_char(ctx, Pose(x=1650, ground=900, scale=1.4, facing=-1, expr="picaro"), "befana", lt)
        if lt > 13.5:
            x = lerp(2300, 1200, ease(win(lt, 13.5, 15.0)))
            V.broom(ctx, x, 300 + math.sin(lt * 3) * 20, 180, 1.2)
            V.draw_char(ctx, Pose(x=x, ground=480, scale=0.9, facing=-1, expr="picaro").copy(
                leg_l_up=60, leg_l_lo=-80, leg_r_up=40, leg_r_lo=-70), "befana", lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LA BEFANA LO APUNTA", 1250, 200, win(lt, 0.8, 1.2) * (lt < 3.2), 60, RED, 10, -3)
        pop_text(ctx, "YO SOY JAGER", 960, 160, win(lt, 10.3, 10.7) * (lt < 13.5), 100, GOLD, 12, -3)
        pop_text(ctx, "ESCONDE LA ESCOBA", 960, 980, win(lt, 11.5, 11.9) * (lt < 13.9), 84, (1, 1, 1), 12, -2)
        pop_text(ctx, "POR SI LAS BRUJAS.", 960, 980, win(lt, 14.0, 14.3), 90, RED, 12, -3)
        if lt > 15.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 15.0, 15.6)); ctx.paint()

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (1.4, S.pop(900, 1600), 0.7), (3.0, S.pop(), 0.5), (3.8, S.clink(2400), 0.5),
                (6.8, S.pop(700, 1300), 0.5), (10.3, S.riser(0.5), 0.4), (13.5, S.whoosh(1.2), 0.6), (14.0, S.boom(1.0), 0.6)]


BLOQUES = {
    "b03": ("salida/voz2/b03.mp3", "salida/v2_b03.mp4",
            [titulo(3, "GRECIA", subsuelo, t1=2.3), K_Duendes(), K_Navidad(), K_Cura(), K_Colador(), K_Leccion()]),
    "b02": ("salida/voz2/b02.mp3", "salida/v2_b02.mp4",
            [titulo(2, "PENSILVANIA", lambda c, t: granja(c, t, False), t1=4.3), P_Inmigrantes(), P_Examen(),
             P_TodoEnUno(), P_Uno()]),
    "b01": ("salida/voz2/b01.mp3", "salida/v2_b01.mp4",
            [titulo(1, "LOS ALPES", F.pueblo_alpino, t1=2.3, expr="asustado", name="miedo"), Pe_Intro(), Pe_Reglas(),
             Pe_Tripa(), Pe_Deberes(), Pe_Desfile(), Pe_Colador()]),
    "b99": ("salida/voz2/b99_cierre.mp3", "salida/v2_b99.mp4", [C_Pepinillo(), C_Aleman(), C_CTA()]),
}

if __name__ == "__main__":
    name = sys.argv[1]
    voice, out, scenes = BLOQUES[name]
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(scenes, voice, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(scenes, voice, out))
