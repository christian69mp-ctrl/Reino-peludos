"""Vídeo 2 · Gancho + Nº 10 (Japón) + Nº 9 (Venezuela) + Nº 8 (Ucrania).

Uso: python3 tools/v2_parte1.py gancho|b10|b09|b08 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, dance, pose, reach, run, walk, walk_offset, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v2 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, heart, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager import montaje as M  # noqa: E402
from jager.montaje import Scene, montar, stills  # noqa: E402
M.MUSIC = "vals_oscuro"

ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
ARMS = ARM_R + ARM_L


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def eat(p, lt, side="r"):
    """Lleva la mano a la boca en bucle (comer)."""
    jj = world_joints(p)
    k = abs(math.sin(lt * 4))
    return reach(p, side, (jj["head"][0] + (30 if side == "r" else -30), jj["head"][1] + 30 + 60 * (1 - k)))


# =============================================================================
# GANCHO (30.6 s)
# =============================================================================
class GJapon(Scene):
    t0, t1, trans = 0.0, 6.2, "open"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        return eat(self.B.copy(expr="feliz", hand_r="puno"), lt), ARM_R

    def bg(self, ctx, lt):
        V.tokio(ctx, lt, 1.0)
        V.chicken_shop(ctx, 1350, 900, lt)

    def mid(self, ctx, lt, jp):
        for k in range(5):
            p = Pose(x=1000 + k * 110, ground=905, scale=1.15, facing=1, expr="feliz")
            V.draw_char(ctx, p.copy(hip_lift=abs(math.sin(lt * 3 + k)) * 4), "japones", lt)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        V.chicken_bucket(ctx, jj["hand_l"][0] - 10, jj["hand_l"][1] + 10, 1.1)
        x, y, _ = P.hand_frame(jj, "r")
        V.drumstick(ctx, x, y - 10, 1.0, 20)

    def cam(self, lt):
        return 960, 540, lerp(1.25, 1.0, ease_out(win(lt, 0, 0.6))), (0, 0)

    def ui(self, ctx, lt, jp):
        chip(ctx, "JAPÓN", "Nochebuena = pollo frito", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "MILLONES DE FAMILIAS", 1350, 200, win(lt, 1.5, 1.9), 76, GOLD, 12, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (1.5, S.pop(900, 1500), 0.5)] + [(0.4 + k * 0.78, S.pop(300, 200, 0.05), 0.25) for k in range(7)]


class GGales(Scene):
    t0, t1, trans = 6.2, 13.2, "glitch"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.4:
            return pose("miedo", self.B, look_x=1.0).copy(hip_lift=hop(lt, 1.1, 50)), ()
        return pose("explicar", self.B, expr="nervioso", look_x=1.0), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.85)
        P.door(ctx, 1350, 900, ease(win(lt, 0.3, 1.0)))

    def mid(self, ctx, lt, jp):
        if lt > 0.6:
            jaw = abs(math.sin(lt * 6)) if lt > 1.0 else 0
            V.horse_skull_mari(ctx, 1320, 370, 0.85 * back(win(lt, 0.6, 1.1)), jaw, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "GALES", "una calavera llama a tu puerta", 60, 60, win(lt, 0.1, 0.8), 640)
        pop_text(ctx, "¡CLAC! ¡CLAC!", 1350, 160, win(lt, 1.1, 1.5) * (lt < 4.5), 84, (1, 1, 1), 12, 5)
        pop_text(ctx, "DUELO DE RIMAS", 1350, 160, win(lt, 4.9, 5.3), 84, GOLD, 12, -4)

    def sfx(self):
        clacs = [(1.1 + k * 0.52, S.stamp_hit(), 0.35) for k in range(6)]
        return clacs + [(0.3, S.whoosh(0.5, False), 0.5), (1.0, S.boom(1.0), 0.7)]


class GAlpes(Scene):
    t0, t1, trans = 13.2, 19.5, "glitch"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.6:
            p = self.B.copy(expr="asustado", hand_r="abierta", hand_l="abierta", look_x=1)
            jj = world_joints(p)
            p = reach(p, "r", (jj["hip"][0] + 30, jj["hip"][1] - 60))
            return reach(p, "l", (jj["hip"][0] - 30, jj["hip"][1] - 60)), ARMS
        return pose("flipando", self.B), ()

    def bg(self, ctx, lt):
        F.pueblo_alpino(ctx, lt)
        ctx.set_source_rgba(0.1, 0.02, 0.05, 0.45); ctx.paint()

    def mid(self, ctx, lt, jp):
        x = lerp(2200, 1350, ease_out(win(lt, 0.2, 1.4)))
        p = Pose(x=x, ground=900, scale=1.9, facing=-1, expr="enfadado")
        V.draw_char(ctx, pose("senalar_izq", p), "perchta_fea", lt)
        if lt > 4.6:                                        # paja volando
            for k in range(14):
                u = (lt * 0.8 + k / 14) % 1
                ctx.move_to(700 + k * 40 + u * 200, 600 - u * 300); ctx.line_to(720 + k * 40 + u * 200, 590 - u * 300)
                ctx.set_source_rgba(0.95, 0.80, 0.35, 1 - u); ctx.set_line_width(5); ctx.stroke()

    def fg(self, ctx, lt):
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "LOS ALPES", "una señora con cuchillo", 60, 60, win(lt, 0.1, 0.8))
        stamp(ctx, "RELLENO DE PAJA", 1300, 160, win(lt, 4.7, 5.2), 70, RED, -6)

    def sfx(self):
        return [(0.2, S.whoosh(0.6), 0.5), (0.3, S.drone(6.0, 40), 1.0), (4.7, S.stamp_hit(), 0.8)]


class GViaje(Scene):
    t0, t1, trans = 19.5, 31.0, "whip"
    B = Pose(x=900, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.4:
            return pose("encogerse", self.B, expr="picaro"), ()
        if lt < 8.1:
            p = self.B.copy(expr="feliz", hand_r="dedo")
            k = ease(win(lt, 2.6, 7.6))
            return reach(p, "r", (lerp(1150, 1700, k), lerp(380, 520, math.sin(k * math.pi)))), ARM_R
        return pose("senalar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)
        ctx.save(); ctx.translate(1350, 470)
        ctx.arc(0, 0, 330, 0, 2 * math.pi); ctx.set_source_rgb(0.35, 0.60, 0.85); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(6); ctx.stroke()
        rot = lt * 0.5
        for k, (a, r, w) in enumerate(((0.3, 180, 120), (1.6, 220, 160), (2.9, 150, 110), (4.1, 240, 90), (5.2, 120, 130))):
            x = math.cos(a + rot) * r
            if x > -300:
                ctx.save(); ctx.translate(x * 0.9, math.sin(a * 2) * 160); ctx.scale(max(0.1, math.cos(a + rot)) * 1.0 + 0.1, 1)
                ctx.arc(0, 0, w * 0.5, 0, 2 * math.pi); ctx.restore()
                ctx.set_source_rgb(0.35, 0.65, 0.35); ctx.fill()
        ctx.restore()
        pins = ["JAPÓN", "VENEZUELA", "UCRANIA", "ITALIA", "NORUEGA", "GUATEMALA", "GALES", "GRECIA", "EE. UU.", "ALPES"]
        for i, s in enumerate(pins):
            u = win(lt, 2.6 + i * 0.5, 3.0 + i * 0.5)
            if u > 0:
                a = i * 0.63 + 0.4
                px, py = 1350 + math.cos(a) * 260, 470 + math.sin(a) * 240
                ctx.arc(px, py, 14 * back(u), 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
                text_center(ctx, s, px, py - 32, 26, (1, 1, 1), "Inter Display", outline=6, alpha=u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "10 TRADICIONES", 960, 130, win(lt, 2.7, 3.1), 96, GOLD, 12, -3)
        pop_text(ctx, "TERRORÍFICAS", 960, 980, win(lt, 4.5, 4.9), 96, RED, 12, -3)
        vignette(ctx, 1920, 1080, 0.3 + 0.5 * win(lt, 8.3, 11.0))
        if lt > 10.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 10.6, 11.0)); ctx.paint()

    def sfx(self):
        return [(2.6 + i * 0.5, S.pop(700 + i * 60, 1300 + i * 60), 0.4) for i in range(10)] + \
            [(4.5, S.boom(0.8), 0.6), (8.3, S.riser(2.2), 0.5), (10.6, S.boom(1.2), 0.8)]


# =============================================================================
# Nº 10 · JAPÓN (44.3 s)
# =============================================================================
class J_Titulo(Scene):
    t0, t1, trans = 0.0, 3.5, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("saludo", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.tokio(ctx, lt, 0.9)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 10", 1300, 230, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "JAPÓN", 1300, 460, win(lt, 1.2, 1.6), 120, (1, 1, 1), 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.2, S.pop(), 0.6)]


class J_NoReligiosa(Scene):
    """«En Japón la Navidad no es religiosa. Apenas hay cristianos.»"""
    t0, t1, trans = 3.5, 8.6, "whip"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 3.2 else "encogerse", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.tokio(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        n = 40
        for k in range(n):                                  # gente: solo 1 de cada 100 es cristiana
            x = 900 + (k % 10) * 95
            y = 560 + (k // 10) * 110
            p = Pose(x=x, ground=y, scale=0.45, expr="neutral")
            V.draw_char(ctx, p, "japones", lt)
        if lt > 3.4:
            glow(ctx, 900 + 7 * 95, 560 + 2 * 110 - 60, 60, GOLD, 0.7)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ES RELIGIOSA", 1350, 170, win(lt, 0.1, 0.5) * (lt < 3.4), 76, (1, 1, 1), 10, -3)
        pop_text(ctx, "~1 % CRISTIANOS", 1350, 170, win(lt, 3.4, 3.8), 84, GOLD, 12, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (3.4, S.clink(2800), 0.5)]


class J_Campana(Scene):
    """«En 1974 una cadena de pollo frito lanzó una campaña: en Navidad, pollo frito.»"""
    t0, t1, trans = 8.6, 17.5, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.8:
            return pose("pensando", self.B), ()
        return pose("sorpresa", self.B, expr="estrella").copy(hip_lift=hop(lt, 6.9, 40)), ()

    def bg(self, ctx, lt):
        F.estudio_1931(ctx, lt)
        ctx.rectangle(820, 180, 900, 560); ctx.set_source_rgb(0.97, 0.94, 0.86); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(6); ctx.stroke()
        text_center(ctx, "1974", 1270, 250, 60, RED, "Inter Display")
        u = ease(win(lt, 1.0, 6.5))
        if u > 0.2:
            V.chicken_bucket(ctx, 1120, 520, 2.0 * back(min(1, (u - 0.2) / 0.3)))
        if u > 0.5:
            P.santa_icon(ctx, 1450, 480, 1.6, "rojo")
        if lt > 6.8:
            text_center(ctx, "¡NAVIDAD = POLLO FRITO!", 1270, 690, 56, RED, "Inter Display", alpha=win(lt, 6.8, 7.2))

    def mid(self, ctx, lt, jp):
        ex = Pose(x=1820, ground=900, scale=1.6, facing=-1, expr="picaro")
        draw_extra(ctx, reach(ex, "l", (1700, 460)).copy(hand_l="dedo"), "empleado")

    def ui(self, ctx, lt, jp):
        chip(ctx, "1974", "una campaña de publicidad", 60, 60, win(lt, 0.3, 1.0))

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (1.5, S.pop(400, 900), 0.5), (6.8, S.riser(0.4), 0.4), (7.0, S.clink(2800), 0.6)]


class J_Colas(Scene):
    """«Y funcionó... millones de familias... semanas de antelación... colas.»"""
    t0, t1, trans = 17.5, 30.0, "whip"
    B = Pose(x=260, ground=905, scale=1.6)
    tr = Trayecto([(7.4, 260), (9.5, 440)])

    def jager(self, lt):
        if lt < 1.2:
            return pose("celebrar", self.B).copy(hip_lift=hop(lt, 0.1, 50)), ()
        x, moving, *_ = self.tr.at(lt, self.B.scale)
        if moving:
            return self.tr.pose(lt, self.B.copy(expr="aburrido")), ()
        if lt > 9.5:
            return pose("facepalm", self.B.copy(x=440)), ()
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.tokio(ctx, lt, 0.95)
        V.chicken_shop(ctx, 1500, 905, lt)
        if 1.3 < lt < 7.2:
            from jager.fx import pop_text as _pt
            _pt(ctx, "MILLONES DE FAMILIAS", 960, 160, win(lt, 1.5, 1.9), 80, GOLD, 12, -3)

    def mid(self, ctx, lt, jp):
        for k in range(9):                                  # la cola
            x = 1260 - k * 85 + (0 if lt < 7 else 0)
            p = Pose(x=x, ground=905, scale=1.05, facing=1, expr="aburrido" if k > 3 else "feliz")
            V.draw_char(ctx, p.copy(hip_lift=abs(math.sin(lt * 2 + k)) * 3), "japones", lt)
        if 7.2 < lt < 12.5:                                 # calendario: encargado con semanas
            k = back(win(lt, 7.2, 7.6))
            ctx.save(); ctx.translate(1650, 300); ctx.scale(k, k)
            ctx.rectangle(-110, -120, 220, 240); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "ENCARGO", 0, -80, 34, RED, "Inter Display")
            text_center(ctx, "−4 SEM", 0, 20, 60, (0.1, 0.1, 0.11), "Inter Display")
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡Y FUNCIONÓ!", 960, 160, win(lt, 0.05, 0.4) * (lt < 1.3), 100, GOLD, 12, -4)
        pop_text(ctx, "COLAS DE MANZANA ENTERA", 960, 990, win(lt, 9.6, 10.0), 70, (1, 1, 1), 10, -2)

    def sfx(self):
        return [(0.05, S.pop(900, 1600), 0.6), (1.5, S.pop(), 0.5), (7.2, S.pop(), 0.5), (9.6, S.pop(400, 200, 0.15), 0.5)]


class J_Anuncio(Scene):
    """«Un anuncio inventó una tradición. Coca-Cola le pintó el traje... aquí le cambiaron el menú.»"""
    t0, t1, trans = 30.0, 38.6, "whip_left"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.4:
            return pose("explicar", self.B, expr="hablando"), ()
        return eat(self.B.copy(expr="feliz", hand_r="puno"), lt), ARM_R

    def bg(self, ctx, lt):
        F.escenario_rojo(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1300, ground=900, scale=2.0, expr="feliz")
        draw_extra(ctx, pose("saludo", p), "santa")
        if lt > 5.0:
            j = world_joints(p)
            V.chicken_bucket(ctx, j["hand_l"][0], j["hand_l"][1] + 40, 1.3)
            ctx.save(); ctx.translate(1300, 520); ctx.rectangle(-150, -40, 300, 80)
            ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()
            text_center(ctx, "MENÚ: POLLO", 0, 0, 40, RED, "Inter Display"); ctx.restore()

    def front(self, ctx, lt, jp):
        if lt > 3.4:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            V.drumstick(ctx, x, y - 10, 1.0, 20)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "TRADICIÓN «DE ANUNCIO»", 960, 160, win(lt, 0.4, 1.0), 64, RED, -4)

    def sfx(self):
        return [(0.4, S.stamp_hit(), 0.8), (5.0, S.pop(900, 1500), 0.6)]


class J_Ruedas(Scene):
    """«Pero esto es solo comida rara. Lo siguiente pasa a toda velocidad... y sobre ruedas.»"""
    t0, t1, trans = 38.6, 44.8, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.0:
            return pose("encogerse", self.B, expr="picaro"), ()
        return pose("flipando", self.B, look_x=1.0).copy(hip_lift=hop(lt, 4.5, 40)), ()

    def bg(self, ctx, lt):
        V.caracas(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        if lt > 3.8:
            x = lerp(2300, -400, ease(win(lt, 3.8, 5.6)))
            p = run(Pose(x=x, ground=900, scale=1.5, expr="feliz"), lt * 2, -1).copy(expr="feliz")
            draw_extra(ctx, p, "basico")
            V.skates(ctx, world_joints(p), -1)
            for k in range(6):
                ctx.move_to(x + 120 + k * 50, 700 + k * 25); ctx.line_to(x + 260 + k * 50, 700 + k * 25)
                ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "COMIDA RARA", 960, 160, win(lt, 0.05, 0.4) * (lt < 2.0), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "...Y SOBRE RUEDAS", 960, 160, win(lt, 4.5, 4.9), 84, GOLD, 12, -3)

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (3.8, S.whoosh(1.0), 0.7), (4.5, S.pop(), 0.5)]


# =============================================================================
# Nº 9 · VENEZUELA (33.6 s)
# =============================================================================
class Ve_Titulo(Scene):
    t0, t1, trans = 0.0, 2.4, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("saludo", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.caracas(ctx, lt, 0.5)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 9", 1300, 230, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "VENEZUELA", 1300, 460, win(lt, 1.1, 1.5), 110, (1, 1, 1), 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.1, S.pop(), 0.6)]


class Ve_Misa(Scene):
    """«En Caracas... misas de aguinaldo, muy temprano. Y mucha gente va... en patines.»"""
    t0, t1, trans = 2.4, 12.8, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.5:
            p = pose("bostezar", self.B)
            return p, ()
        if lt < 9.0:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("flipando", self.B, look_x=1), ()

    def bg(self, ctx, lt):
        V.caracas(ctx, lt, ease(win(lt, 0, 6.0)) * 0.7)
        ctx.save(); ctx.translate(1450, 860)                # iglesia
        ctx.rectangle(-220, -420, 440, 420); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(-240, -420); ctx.line_to(0, -560); ctx.line_to(240, -420); ctx.close_path()
        ctx.set_source_rgb(0.85, 0.55, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.stroke()
        ctx.move_to(0, -560); ctx.line_to(0, -650); ctx.move_to(-30, -620); ctx.line_to(30, -620); ctx.stroke()
        ctx.rectangle(-60, -180, 120, 180); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()
        ctx.restore()
        if lt < 6.0:
            text_center(ctx, "5:00", 1450, 360, 70, (1, 1, 1), "Inter Display", outline=8)

    def mid(self, ctx, lt, jp):
        if lt > 8.8:
            for k in range(4):
                ph = (lt - 8.8) * 1.6 + k * 0.4
                x = lerp(-200 - k * 220, 1500, ease(win(lt, 8.8 + k * 0.2, 11.0 + k * 0.2)))
                p = run(Pose(x=x, ground=900, scale=1.3, expr="feliz"), ph, 1).copy(expr="feliz")
                draw_extra(ctx, p, "abuela" if k == 1 else "basico")
                V.skates(ctx, world_joints(p), 1)

    def ui(self, ctx, lt, jp):
        chip(ctx, "CARACAS", "misas de aguinaldo, de madrugada", 60, 60, win(lt, 0.2, 0.9), 680)
        pop_text(ctx, "¡EN PATINES!", 960, 170, win(lt, 9.2, 9.6), 110, GOLD, 12, -4)

    def sfx(self):
        rolls = [(8.9 + k * 0.2, S.whoosh(0.3), 0.2) for k in range(8)]
        return rolls + [(0.2, S.pop(), 0.5), (3.0, S.clink(1500, 0.8), 0.3), (9.2, S.pop(900, 1600), 0.6)]


class Ve_Calles(Scene):
    """«Se cortan calles al tráfico para que los vecinos vayan patinando.»"""
    t0, t1, trans = 12.8, 20.1, "zoom"
    B = Pose(x=1150, ground=930, scale=1.6)

    def jager(self, lt):
        ph = lt * 1.4
        p = run(self.B.copy(expr="feliz"), ph, 1).copy(expr="feliz", torso=8)
        return p, ()

    def bg(self, ctx, lt):
        ctx.save(); ctx.translate(-(lt * 420) % 230, 0)
        V.caracas(ctx, lt, 0.75)
        ctx.restore()
        for k in range(3):                                   # vallas de corte
            x = 200 + k * 700 - (lt * 420) % 700
            ctx.rectangle(x - 90, 820, 180, 30); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            for i in range(4):
                ctx.rectangle(x - 90 + i * 45, 820, 22, 30); ctx.set_source_rgb(0.86, 0.14, 0.16); ctx.fill()

    def mid(self, ctx, lt, jp):
        for k in range(3):
            p = run(Pose(x=180 + k * 220 + math.sin(lt + k) * 40, ground=930, scale=1.2, expr="feliz"), lt * 1.4 + k * 0.3, 1).copy(expr="feliz")
            draw_extra(ctx, p, "basico")
            V.skates(ctx, world_joints(p), 1)

    def front(self, ctx, lt, jp):
        V.skates(ctx, world_joints(jp), 1)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "CALLE CORTADA", 1500, 260, win(lt, 0.8, 1.3), 74, RED, -6)

    def sfx(self):
        return [(k * 0.25, S.whoosh(0.3), 0.15) for k in range(28)] + [(0.8, S.stamp_hit(), 0.7)]


class Ve_Cura(Scene):
    """«Imagínate al cura viendo entrar a media parroquia derrapando...»"""
    t0, t1, trans = 20.1, 27.0, "whip"
    B = Pose(x=300, ground=900, scale=1.6)
    tr = Trayecto([(0.2, -200), (2.4, 700)], kind="run")

    def jager(self, lt):
        x, moving, *_ = self.tr.at(lt, self.B.scale)
        if moving:
            return self.tr.pose(lt, self.B.copy(expr="feliz")), ()
        return pose("chulo", self.B.copy(x=700)), ()

    def bg(self, ctx, lt):
        V.iglesia(ctx, lt)

    def mid(self, ctx, lt, jp):
        c = Pose(x=1550, ground=900, scale=1.8, facing=-1, expr="sorprendido" if lt > 1.0 else "neutral")
        V.draw_char(ctx, pose("sorpresa" if lt > 1.0 else "reposo", c), "cura", lt)
        for k in range(3):
            u = win(lt, 0.6 + k * 0.6, 2.6 + k * 0.6)
            x = lerp(-300, 900 + k * 160, ease_out(u))
            p = run(Pose(x=x, ground=900, scale=1.2, expr="feliz"), lt * 2 + k, 1).copy(expr="feliz", torso=15) if u < 1 \
                else pose("saludo", Pose(x=x, ground=900, scale=1.2, expr="feliz"))
            draw_extra(ctx, p, "basico")
            V.skates(ctx, world_joints(p), 1)
            if 0.85 < u < 1:
                P.sparks(ctx, x, 900, (u - 0.85) / 0.15, 6, k, (1, 1, 1), 60)

    def front(self, ctx, lt, jp):
        V.skates(ctx, world_joints(jp), 1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡DERRAPE!", 900, 200, win(lt, 2.3, 2.7) * (lt < 4.9), 100, GOLD, 12, -6)
        pop_text(ctx, "LLEGAR CON ESTILO", 960, 990, win(lt, 4.9, 5.3), 76, (1, 1, 1), 10, -3)

    def sfx(self):
        return [(0.6 + k * 0.6, S.whoosh(0.5), 0.4) for k in range(3)] + [(2.3, S.pop(400, 200, 0.15), 0.6), (4.9, S.clink(2600), 0.4)]


class Ve_Patas(Scene):
    """«Vale, esto es más divertido que terrorífico. Pero lo siguiente tiene patas. Ocho.»"""
    t0, t1, trans = 27.0, 34.0, "glitch"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.8:
            return pose("encogerse", self.B, expr="feliz"), ()
        return pose("miedo", self.B, look_y=-0.8).copy(hip_lift=hop(lt, 5.2, 40)), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.3)

    def mid(self, ctx, lt, jp):
        if lt > 2.9:
            y = lerp(-100, 380, ease_out(win(lt, 2.9, 4.6)))
            ctx.move_to(1150, -10); ctx.line_to(1150, y - 20)
            ctx.set_source_rgba(0.9, 0.9, 0.95, 0.8); ctx.set_line_width(2); ctx.stroke()
            V.spider(ctx, 1150, y, 3.0, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "8 PATAS", 1500, 600, win(lt, 5.2, 5.6), 110, RED, 12, 5)
        if lt > 6.5:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.5, 6.9)); ctx.paint()

    def sfx(self):
        return [(2.9, S.drone(4.0, 44), 1.0), (2.9, S.whoosh(1.0, False), 0.4), (5.2, S.boom(0.9), 0.8)]


# =============================================================================
# Nº 8 · UCRANIA (41.1 s)
# =============================================================================
class U_Titulo(Scene):
    t0, t1, trans = 0.0, 2.3, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("senalar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.casa_ucrania(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        V.web(ctx, 1550, 300, 200, 1.0)
        V.spider(ctx, 1550, 300, 1.5, lt)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 8", 1100, 230, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "UCRANIA", 1100, 460, win(lt, 1.2, 1.6), 110, (1, 1, 1), 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.2, S.pop(), 0.6)]


class U_Adorno(Scene):
    """«Decoran el árbol con telarañas de adorno. ¿Por qué? Por una leyenda.»"""
    t0, t1, trans = 2.3, 9.4, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.7:
            p = self.B.copy(expr="sorprendido", hand_r="dedo")
            return reach(p, "r", (1080, 520)), ARM_R
        return pose("pensando", self.B), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        V.bare_tree(ctx, 1250, 900, 1.15)
        for k, (x, y) in enumerate(((1150, 640), (1330, 560), (1230, 440), (1290, 720), (1190, 330))):
            V.web(ctx, x, y, 45, win(lt, 0.4 + k * 0.3, 1.2 + k * 0.3), (0.95, 0.95, 1), 1.0, 3)
            if lt > 1.0 + k * 0.3:
                glow(ctx, x, y, 40, (1, 1, 1), 0.35)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TELARAÑAS DE ADORNO", 1250, 150, win(lt, 0.3, 0.7) * (lt < 4.8), 72, (1, 1, 1), 10, -3)
        pop_text(ctx, "¿POR QUÉ?", 1250, 150, win(lt, 4.9, 5.2), 100, GOLD, 12, -4)

    def sfx(self):
        return [(0.4 + k * 0.3, S.clink(3200 + k * 200, 0.2), 0.3) for k in range(5)] + [(4.9, S.pop(), 0.5)]


class U_Leyenda(Scene):
    """Viuda pobre, árbol vacío, niños tristes; por la noche las arañas tejen; el sol las vuelve plata y oro."""
    t0, t1, trans = 9.4, 25.2, "zoom"
    B = Pose(x=330, ground=900, scale=1.6)
    WEBS = ((1150, 640), (1330, 560), (1230, 440), (1290, 720), (1190, 330), (1100, 520), (1380, 420))

    def morning(self, lt):
        return ease(win(lt, 11.3, 13.0))

    def jager(self, lt):
        if lt < 6.4:
            return pose("triste", self.B), ()
        if lt < 11.3:
            return pose("agachado", self.B, expr="nervioso", look_x=1), ()
        return pose("enamorado", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.casa_ucrania(ctx, lt, self.morning(lt))

    def mid(self, ctx, lt, jp):
        V.bare_tree(ctx, 1250, 900, 1.15)
        m = self.morning(lt)
        col = tuple(lerp(a, b, m) for a, b in zip((0.85, 0.85, 0.9), (1.0, 0.85, 0.35)))
        for k, (x, y) in enumerate(self.WEBS):
            u = win(lt, 6.9 + k * 0.5, 8.4 + k * 0.5)
            V.web(ctx, x, y, 55, u, col, 1.0, 3)
            if 6.9 + k * 0.5 < lt < 8.4 + k * 0.5:
                V.spider(ctx, x + math.sin(lt * 3) * 20, y + math.cos(lt * 3) * 20, 0.9, lt, k)
            if m > 0:
                glow(ctx, x, y, 70, col, 0.5 * m)
        if lt < 6.5 or lt > 12.0:                           # madre e hijos
            mom = Pose(x=690, ground=900, scale=1.6, facing=1, expr="triste" if lt < 12 else "feliz")
            draw_extra(ctx, pose("triste" if lt < 12 else "sorpresa", mom), "abuela")
            for k in range(2):
                kid = Pose(x=840 + k * 90, ground=900, scale=1.0, facing=1, expr="triste" if lt < 12 else "feliz")
                draw_extra(ctx, pose("triste" if lt < 12 else "celebrar", kid), "basico")
        if lt < 6.5:
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25 * win(lt, 4.5, 6.4)); ctx.paint()

    def ui(self, ctx, lt, jp):
        chip(ctx, "LA LEYENDA", "una viuda sin adornos", 60, 60, win(lt, 0.2, 0.9))
        if 6.4 < lt < 11.3:
            text_center(ctx, "Z z z", 780, 520, 60, (1, 1, 1), "Inter Display", outline=6, alpha=0.7)
        pop_text(ctx, "¡PLATA Y ORO!", 1250, 160, win(lt, 13.3, 13.7), 100, GOLD, 12, -4)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (6.4, S.drone(4.9, 50), 1.0), (11.3, S.riser(1.6), 0.4)] + \
            [(13.3 + k * 0.15, S.clink(2800 + k * 150, 0.3), 0.3) for k in range(7)]


class U_Espumillon(Scene):
    """«De ahí viene el espumillón. Una araña en el árbol trae buena suerte.»"""
    t0, t1, trans = 25.2, 31.9, "whip"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.8:
            return pose("presentar", self.B, expr="hablando", look_x=0.8), ()
        return pose("pulgar_arriba", self.B, expr="sonrisa"), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        V.bare_tree(ctx, 1300, 900, 1.15)
        P.garland(ctx, [(1100, 680), (1200, 720), (1300, 730), (1400, 710), (1500, 670)], (0.86, 0.88, 0.92), lt)
        P.garland(ctx, [(1160, 520), (1250, 560), (1350, 560), (1440, 520)], (0.98, 0.82, 0.3), lt)
        if lt > 2.8:
            V.spider(ctx, 1300, 400, 1.3, lt)
            glow(ctx, 1300, 400, 80, GOLD, 0.45)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "→ ESPUMILLÓN", 1300, 160, win(lt, 0.3, 0.7) * (lt < 2.9), 84, GOLD, 12, -3)
        pop_text(ctx, "BUENA SUERTE", 1300, 160, win(lt, 2.9, 3.3), 90, (0.5, 1, 0.6), 12, -3)

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (2.9, S.clink(3000), 0.6)]


class U_Mudo(Scene):
    """«Bonito. Pero yo, si tengo el árbol lleno de arañas, me mudo.»"""
    t0, t1, trans = 31.9, 36.9, "glitch"
    B = Pose(x=1000, ground=900, scale=1.8)
    tr = Trayecto([(1.6, 1000), (4.6, -300)], kind="run")

    def jager(self, lt):
        if lt < 1.6:
            return pose("enamorado", self.B, expr="sonrisa"), ()
        p = self.tr.pose(lt, self.B.copy(expr="flipando", hand_l="puno"))
        return p, ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        V.bare_tree(ctx, 1450, 900, 1.15)
        if lt > 0.9:
            for k in range(14):
                u = win(lt, 0.9 + k * 0.05, 1.5 + k * 0.05)
                V.spider(ctx, 1450 + math.sin(k * 2.3) * 160 * (1 - (k % 3) * 0.2), lerp(-60, 400 + (k * 37) % 360, u), 0.8, lt, k)

    def front(self, ctx, lt, jp):
        if lt > 1.6:
            x, y = world_joints(jp)["hand_l"]
            P.suitcase(ctx, x - 70, y, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BONITO.", 1000, 160, win(lt, 0.05, 0.4) * (lt < 1.0), 90, (1, 1, 1), 12, -3)
        pop_text(ctx, "¡ME MUDO!", 960, 160, win(lt, 1.7, 2.1), 120, RED, 14, -5)

    def sfx(self):
        return [(0.9, S.glitch_sfx(0.4), 0.5), (1.7, S.whoosh(0.6), 0.6), (1.7, S.pop(900, 1600), 0.6)]


class U_Escoba(Scene):
    """«Y si a ti te dan miedo las arañas, espera a ver quién llega volando en escoba.»"""
    t0, t1, trans = 36.9, 41.6, "flash"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("senalar_arriba" if lt < 2.4 else "miedo", self.B, expr="picaro" if lt < 2.4 else "asustado",
                    look_y=-0.8), ()

    def bg(self, ctx, lt):
        F.noche_renos(ctx, lt)

    def mid(self, ctx, lt, jp):
        x = lerp(2200, -300, ease(win(lt, 1.6, 4.3)))
        y = 330 + math.sin(lt * 3) * 30
        bf = Pose(x=x, ground=y + 180, scale=0.9, facing=-1, expr="picaro").copy(leg_l_up=60, leg_l_lo=-80, leg_r_up=40, leg_r_lo=-70)
        V.broom(ctx, x + 20, y + 120, 180, 1.2)
        V.draw_char(ctx, bf, "befana", lt)
        for k in range(8):
            u = (lt * 2 + k / 8) % 1
            glow(ctx, x + 200 + u * 260, y + 140 + math.sin(u * 9) * 20, 12, GOLD, 0.8 * (1 - u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "...EN ESCOBA", 960, 160, win(lt, 2.5, 2.9), 100, GOLD, 12, -3)
        if lt > 4.3:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.3, 4.7)); ctx.paint()

    def sfx(self):
        return [(1.6, S.whoosh(1.2), 0.6), (2.5, S.pop(), 0.5), (3.0, S.clink(3000, 0.4), 0.3)]


BLOQUES = {
    "gancho": ("salida/voz2/b00_gancho.mp3", "salida/v2_gancho.mp4", [GJapon(), GGales(), GAlpes(), GViaje()]),
    "b10": ("salida/voz2/b10.mp3", "salida/v2_b10.mp4",
            [J_Titulo(), J_NoReligiosa(), J_Campana(), J_Colas(), J_Anuncio(), J_Ruedas()]),
    "b09": ("salida/voz2/b09.mp3", "salida/v2_b09.mp4", [Ve_Titulo(), Ve_Misa(), Ve_Calles(), Ve_Cura(), Ve_Patas()]),
    "b08": ("salida/voz2/b08.mp3", "salida/v2_b08.mp4",
            [U_Titulo(), U_Adorno(), U_Leyenda(), U_Espumillon(), U_Mudo(), U_Escoba()]),
}

if __name__ == "__main__":
    name = sys.argv[1]
    voice, out, scenes = BLOQUES[name]
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(scenes, voice, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(scenes, voice, out))
