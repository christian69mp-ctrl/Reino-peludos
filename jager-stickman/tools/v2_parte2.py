"""Vídeo 2 · Nº 7 (Befana) + Nº 6 (Noruega) + Nº 5 (Guatemala) + Nº 4 (Gales)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, clap, pose, reach, run, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v2 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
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


def titulo(num, pais, bg, B=Pose(x=560, ground=900, scale=2.0), t1=2.3, expr="feliz", name="saludo"):
    class T(Scene):
        t0, trans = 0.0, "open"

        def jager(self, lt):
            return pose(name, B, expr=expr), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def cam(self, lt):
            return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

        def ui(self, ctx, lt, jp):
            pop_text(ctx, f"Nº {num}", 1300, 230, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
            pop_text(ctx, pais, 1300, 460, win(lt, 1.1, 1.5), 110, (1, 1, 1), 12, -3)

        def sfx(self):
            return [(0.05, S.boom(), 0.9), (1.1, S.pop(), 0.6)]
    T.t1 = t1
    return T()


def befana(ctx, x, y, lt, s=0.9, flying=True, expr="picaro", name=None):
    p = Pose(x=x, ground=y + 180 * s / 0.9, scale=s, facing=-1, expr=expr)
    if flying:
        p = p.copy(leg_l_up=60, leg_l_lo=-80, leg_r_up=40, leg_r_lo=-70)
        V.broom(ctx, x + 20 * s, y + 120 * s / 0.9, 180, 1.2 * s / 0.9)
    elif name:
        p = pose(name, p, expr=expr)
    V.draw_char(ctx, p, "befana", lt)
    return p


# =============================================================================
# Nº 7 · ITALIA, LA BEFANA (46.3 s)
# =============================================================================
class B_Regalos(Scene):
    """«En Italia, los regalos no siempre los trae Papá Noel. La noche del 5 al 6 de enero llega la Befana...»"""
    t0, t1, trans = 2.3, 15.0, "whip"
    B = Pose(x=420, ground=830, scale=1.6)

    def jager(self, lt):
        if lt < 3.6:
            return pose("encogerse", self.B, expr="picaro"), ()
        return pose("senalar_arriba", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        F.tejado_nevado(ctx, lt)
        P.chimney_top(ctx, 1350, 640, 230)

    def mid(self, ctx, lt, jp):
        if lt < 3.6:
            sp = Pose(x=1000, ground=830, scale=1.7, facing=-1, expr="triste")
            draw_extra(ctx, pose("encogerse", sp), "santa")
            return
        x = lerp(2200, 1350, ease_out(win(lt, 3.6, 6.0)))
        y = lerp(200, 380, ease(win(lt, 3.6, 6.0))) + math.sin(lt * 3) * 15
        if lt < 9.0:
            befana(ctx, x, y, lt, 1.4)
        else:                                               # baja por la chimenea
            dy = ease(win(lt, 9.0, 12.0)) * 360
            ctx.save(); ctx.rectangle(0, 0, 1920, 640); ctx.clip()
            befana(ctx, 1350, 380 + dy, lt, 0.95, False, name="saludo")
            ctx.restore()

    def fg(self, ctx, lt):
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "ITALIA · 5 DE ENERO", "llega la Befana", 60, 60, win(lt, 3.7, 4.4))
        pop_text(ctx, "NO SIEMPRE PAPÁ NOEL", 1100, 170, win(lt, 0.2, 0.6) * (lt < 3.6), 70, (1, 1, 1), 10, -3)
        pop_text(ctx, "ESCOBA · NARIZ GANCHUDA · HOLLÍN", 960, 990, win(lt, 7.2, 7.6) * (lt < 12.0), 56, GOLD, 10, -2)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (3.6, S.whoosh(1.0), 0.5), (9.0, S.whoosh(0.8, False), 0.4)]


class B_Carbon(Scene):
    """«A los niños buenos les deja dulces. A los malos... carbón.»"""
    t0, t1, trans = 15.0, 19.3, "zoom"
    B = Pose(x=1350, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.2:
            return pose("celebrar", self.B).copy(hip_lift=hop(lt, 0.3, 40)), ()
        return pose("triste", self.B, expr="llorando"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.4)
        P.fireplace(ctx, 700, 900, lt, 520)

    def mid(self, ctx, lt, jp):
        P.stocking(ctx, 600, 470, 1.4, (0.86, 0.16, 0.18), math.sin(lt * 2) * 3)
        P.stocking(ctx, 800, 470, 1.4, (0.2, 0.55, 0.3), math.sin(lt * 2 + 1) * 3)
        if lt < 2.2:
            for k in range(4):
                ctx.arc(590 + k * 14, 520 + (k % 2) * 10, 10, 0, 2 * math.pi)
                ctx.set_source_rgb(*((0.95, 0.4, 0.5), GOLD, (0.4, 0.8, 1), (0.6, 0.9, 0.4))[k]); ctx.fill()
        else:
            for k in range(3):
                u = win(lt, 2.4 + k * 0.15, 2.9 + k * 0.15)
                V.coal(ctx, 800 + k * 10, lerp(360, 520, u), 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BUENOS: DULCES", 960, 170, win(lt, 0.1, 0.5) * (lt < 2.2), 84, (0.5, 1, 0.6), 12, -3)
        pop_text(ctx, "MALOS: CARBÓN", 960, 170, win(lt, 3.5, 3.9), 96, (0.3, 0.3, 0.32), 0, -3)

    def sfx(self):
        return [(0.1, S.clink(3000), 0.5), (2.4, S.pop(200, 100, 0.1), 0.5), (3.5, S.stamp_hit(), 0.6)]


class B_Leyenda(Scene):
    """«Los Reyes Magos la invitaron... ella dijo que no, que tenía que barrer. Luego se arrepintió...»"""
    t0, t1, trans = 19.3, 33.3, "whip"
    B = Pose(x=300, ground=900, scale=1.6)

    def jager(self, lt):
        if lt < 7.0:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("facepalm", self.B), ()

    def bg(self, ctx, lt):
        if lt < 7.0:
            F.myra(ctx, lt)
        else:
            F.noche_renos(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.0:
            for k, col in enumerate(((0.75, 0.2, 0.4), (0.2, 0.45, 0.75), (0.85, 0.65, 0.2))):
                x = lerp(1900, 1100, ease(win(lt, 0.0, 2.0))) + k * 170
                if lt > 4.0:
                    x = lerp(1100, 2300, ease(win(lt, 4.5, 6.8))) + k * 170
                p = walk(Pose(x=x, ground=900, scale=1.5, expr="feliz"), lt + k * 0.3, -1 if lt < 4 else 1).copy(expr="feliz")
                draw_extra(ctx, p, "basico")
                h = world_joints(p)["head"]
                ctx.move_to(h[0] - 30, h[1] - 30); ctx.line_to(h[0] - 30, h[1] - 75); ctx.line_to(h[0] - 10, h[1] - 50)
                ctx.line_to(h[0], h[1] - 80); ctx.line_to(h[0] + 10, h[1] - 50); ctx.line_to(h[0] + 30, h[1] - 75)
                ctx.line_to(h[0] + 30, h[1] - 30); ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill()
            bf = Pose(x=780, ground=900, scale=1.6, facing=1, expr="enfadado" if lt > 2.5 else "neutral")
            bf = reach(bf, "r", (900 + math.sin(lt * 6) * 40, 880)).copy(hand_r="puno")
            V.draw_char(ctx, bf, "befana", lt)
            x, y, a = P.hand_frame(world_joints(bf), "r")
            V.broom(ctx, x - 60, y, 75, 1.0)
        else:
            x = lerp(-200, 2200, ease(win(lt, 7.5, 13.5)))
            befana(ctx, x, 300 + math.sin(lt * 2) * 40, lt, 1.4, expr="triste")
            for k in range(4):
                u = win(lt, 8.5 + k * 1.2, 9.5 + k * 1.2)
                if u > 0:
                    P.gift(ctx, 400 + k * 380, lerp(300, 880, ease(u)), 1.1)

    def ui(self, ctx, lt, jp):
        chip(ctx, "LA LEYENDA", "los Reyes Magos la invitaron", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "«TENGO QUE BARRER»", 900, 300, win(lt, 2.6, 3.0) * (lt < 7.0), 70, (1, 1, 1), 10, -4)
        pop_text(ctx, "DESDE ENTONCES, BUSCÁNDOLOS", 960, 990, win(lt, 9.6, 10.0), 60, GOLD, 10, -2)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (2.6, S.pop(400, 200, 0.12), 0.5), (7.5, S.whoosh(1.2), 0.5)] + \
            [(8.5 + k * 1.2, S.pop(600, 1200), 0.4) for k in range(4)]


class B_Tarde(Scene):
    """«Es la primera persona que dijo "ya voy luego"... y lleva 2.000 años llegando tarde.»"""
    t0, t1, trans = 33.3, 40.4, "glitch"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.6:
            return pose("explicar", self.B, expr="picaro"), ()
        return pose("reposo", self.B).copy(expr="riendo", torso=-3 + math.sin(lt * 40) * 1.5), ()

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)

    def mid(self, ctx, lt, jp):
        ctx.save(); ctx.translate(1300, 470)
        ctx.arc(0, 0, 230, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(10); ctx.stroke()
        for k in range(12):
            a = k * math.pi / 6
            ctx.move_to(math.cos(a) * 190, math.sin(a) * 190); ctx.line_to(math.cos(a) * 215, math.sin(a) * 215); ctx.stroke()
        a1 = lt * 8; a2 = lt * 0.7
        ctx.move_to(0, 0); ctx.line_to(math.sin(a1) * 170, -math.cos(a1) * 170); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(math.sin(a2) * 110, -math.cos(a2) * 110); ctx.set_line_width(14); ctx.stroke()
        ctx.restore()
        if lt > 4.6:
            n = int(lerp(0, 2000, ease(win(lt, 4.7, 6.5))))
            text_center(ctx, f"+{n:,} AÑOS TARDE".replace(",", "."), 1300, 820, 64, RED, "Inter Display", outline=10)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«YA VOY LUEGO»", 960, 160, win(lt, 0.4, 0.8), 100, GOLD, 12, -4)

    def sfx(self):
        return [(0.4, S.pop(), 0.5)] + [(k * 0.25, S.tick(), 0.25) for k in range(28)]


class B_Escobas(Scene):
    """«Y hablando de escobas: en el siguiente país, las esconden.»"""
    t0, t1, trans = 40.4, 46.8, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="picaro", hand_r="puno", hand_l="puno")
        jj = world_joints(p)
        hx, hy = jj["hip"]
        if lt < 3.0:
            p = reach(p, "r", (hx + 60, hy - 140)); p = reach(p, "l", (hx - 60, hy - 120))
            return p, ARMS
        return pose("shh", self.B), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.6)

    def front(self, ctx, lt, jp):
        if lt < 3.0:
            jj = world_joints(jp)
            V.broom(ctx, jj["hand_l"][0], jj["hand_l"][1], -30, 1.2)
        else:
            u = win(lt, 3.0, 3.8)
            V.broom(ctx, lerp(760, 1500, u), lerp(700, 860, u), -30 + 30 * u, 1.2)
            ctx.rectangle(1380, 560, 300, 340); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.rectangle(1380, 560, 300, 340); ctx.stroke()
            if lt > 4.0:
                text_center(ctx, "NO MIRAR", 1530, 720, 40, (1, 1, 1), "Inter Display")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LAS ESCONDEN", 960, 160, win(lt, 1.6, 2.0), 90, GOLD, 12, -3)
        if lt > 5.9:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.9, 6.3)); ctx.paint()

    def sfx(self):
        return [(1.6, S.pop(), 0.5), (3.0, S.whoosh(0.4), 0.5), (3.8, S.stamp_hit(), 0.5)]


# =============================================================================
# Nº 6 · NORUEGA (42 s)
# =============================================================================
class N_Esconden(Scene):
    """«En Noruega... en Nochebuena, muchas familias esconden todas las escobas.»"""
    t0, t1, trans = 2.2, 9.3, "whip"
    B = Pose(x=1100, ground=900, scale=1.7)

    def jager(self, lt):
        u = (lt % 1.8) / 1.8
        p = self.B.copy(expr="nervioso", hand_r="puno", look_x=math.sin(lt * 3))
        jj = world_joints(p)
        return reach(p, "r", (lerp(jj["hip"][0] + 80, 1480, ease(u)), jj["hip"][1] - 120)), ARM_R

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)
        P.window(ctx, 300, 330, 260, 260, True)
        ctx.rectangle(1400, 450, 300, 450); ctx.set_source_rgb(0.40, 0.25, 0.12); ctx.fill()

    def mid(self, ctx, lt, jp):
        for k in range(2):
            p = Pose(x=600 + k * 220, ground=900, scale=1.5, facing=1, expr="nervioso")
            p = reach(p, "r", (760 + k * 220, 700)).copy(hand_r="puno")
            draw_extra(ctx, p, "abuela" if k else "basico")
            x, y, a = P.hand_frame(world_joints(p), "r")
            V.broom(ctx, x, y, -70, 1.0)

    def front(self, ctx, lt, jp):
        x, y, _ = P.hand_frame(world_joints(jp), "r")
        if (lt % 1.8) / 1.8 < 0.85:
            V.broom(ctx, x, y, -60, 1.0)
        n = min(6, int(lt / 1.8))
        for k in range(n):
            V.broom(ctx, 1430 + k * 40, 880, -88, 0.9)
        ctx.rectangle(1400, 450, 300, 450); ctx.set_line_width(6)
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.stroke()

    def ui(self, ctx, lt, jp):
        chip(ctx, "NORUEGA · NOCHEBUENA", "se esconden las escobas", 60, 60, win(lt, 0.2, 0.9), 680)
        text_center(ctx, f"ESCOBAS ESCONDIDAS: {min(6, int(lt / 1.8))}", 1550, 400, 34, (1, 1, 1), "Inter Display", outline=6)

    def sfx(self):
        return [(0.2, S.pop(), 0.5)] + [(1.6 + k * 1.8, S.pop(500, 900, 0.08), 0.4) for k in range(4)]


class N_Brujas(Scene):
    """«¿El motivo? Salían las brujas buscando escobas... te la robaban.»"""
    t0, t1, trans = 9.3, 19.8, "zoom"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.0:
            return pose("pensando", self.B), ()
        if lt < 7.5:
            return pose("senalar_arriba", self.B, expr="asustado"), ()
        p = self.B.copy(expr="gritando", hand_r="abierta", look_x=1)
        return reach(p, "r", (1100, 450)), ARM_R

    def bg(self, ctx, lt):
        F.noche_renos(ctx, lt)
        F._chalet(ctx, 1500, 900, 300, 260, lt)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            x = lerp(2300 + k * 300, -400, ((lt * 0.18 + k * 0.33) % 1))
            y = 180 + k * 90 + math.sin(lt * 2 + k) * 30
            ctx.save(); ctx.translate(x, y); ctx.scale(-1.0, 1.0)
            ctx.move_to(-40, 0); ctx.line_to(0, -120); ctx.line_to(40, 0); ctx.close_path()
            glow(ctx, 0, -40, 120, (0.6, 0.3, 1), 0.35)
            ctx.move_to(-40, 0); ctx.line_to(0, -120); ctx.line_to(40, 0); ctx.close_path()
            ctx.set_source_rgb(0.35, 0.15, 0.50); ctx.fill()
            ctx.arc(0, -10, 28, 0, 2 * math.pi); ctx.set_source_rgb(0.55, 0.85, 0.45); ctx.fill()
            ctx.set_source_rgb(0.35, 0.15, 0.50)
            ctx.move_to(-60, 20); ctx.line_to(80, 50); ctx.set_line_width(10); ctx.stroke()
            ctx.restore()
        if lt > 7.5:
            u = ease(win(lt, 7.6, 8.8))
            V.broom(ctx, lerp(1100, 1500, u), lerp(450, 150, u), 20, 1.2)
            x = lerp(1250, 1700, u)
            bp = Pose(x=x, ground=lerp(520, 220, u), scale=0.9, facing=1, expr="picaro")
            V.draw_char(ctx, bp, "befana", lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿EL MOTIVO?", 960, 160, win(lt, 0.05, 0.4) * (lt < 1.0), 90, GOLD, 12, -3)
        pop_text(ctx, "BRUJAS SIN ESCOBA", 960, 160, win(lt, 1.6, 2.0) * (lt < 7.5), 84, (0.7, 0.5, 1), 12, -3)
        pop_text(ctx, "¡ME LA ROBAN!", 960, 160, win(lt, 9.5, 9.9), 100, RED, 12, -4)

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (1.0, S.drone(6.5, 44), 1.0), (2.0, S.whoosh(1.0), 0.4),
                (7.6, S.whoosh(0.6), 0.6), (9.5, S.pop(400, 200, 0.15), 0.6)]


class N_Inventario(Scene):
    """«Mientras otros cuelgan calcetines, en Noruega se hace inventario... disparar al aire.»"""
    t0, t1, trans = 19.8, 30.2, "whip_left"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.0:
            p = self.B.copy(expr="pensativo", hand_r="dedo")
            k = (lt * 1.2) % 1
            return reach(p, "r", (960, lerp(420, 640, k))), ARM_R
        return pose("miedo", self.B, look_y=-0.6).copy(hip_lift=hop(lt, 6.3, 40) + hop(lt, 7.6, 30)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.4)

    def mid(self, ctx, lt, jp):
        if lt < 6.0:
            ctx.rectangle(840, 260, 420, 520); ctx.set_source_rgb(1, 1, 0.95); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "INVENTARIO", 1050, 310, 40, RED, "Inter Display")
            items = ["escoba ✔", "fregona ✔", "recogedor ✔", "plumero ✔", "aspiradora ✔"]
            for i, it in enumerate(items):
                if lt > 0.8 + i * 0.8:
                    text_center(ctx, it.replace("✔", "OK"), 1050, 390 + i * 70, 36, (0.1, 0.1, 0.11), "Inter Display")
            P.stocking(ctx, 1500, 380, 1.4, (0.86, 0.16, 0.18), math.sin(lt * 2) * 3)
            ctx.move_to(1440, 330); ctx.line_to(1600, 520); ctx.move_to(1600, 330); ctx.line_to(1440, 520)
            ctx.set_source_rgb(*RED); ctx.set_line_width(14); ctx.stroke()
        else:
            for k in range(3):
                p = Pose(x=1200 + k * 200, ground=900, scale=1.5, facing=-1 if k else 1, expr="gritando")
                draw_extra(ctx, pose("senalar_arriba", p), "basico")
                if (lt * 3 + k) % 1 < 0.2:
                    j = world_joints(pose("senalar_arriba", p))
                    P.sparks(ctx, j["hand_r"][0], j["hand_r"][1] - 20, ((lt * 3 + k) % 1) / 0.2, 8, k, GOLD, 70)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡BANG! ¡BANG!", 1400, 200, win(lt, 6.2, 6.6), 96, RED, 12, 5)

    def sfx(self):
        return [(0.8 + i * 0.8, S.pop(900, 1300, 0.05), 0.4) for i in range(5)] + \
            [(6.2 + k * 0.33, S.stamp_hit(), 0.5) for k in range(8)]


class N_Ventajas(Scene):
    """«Prefiero que me roben la escoba. Si me la quitan, no barro. Todo ventajas.»"""
    t0, t1, trans = 30.2, 34.8, "whip"
    B = Pose(x=820, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 3.3:
            p = self.B.copy(expr="picaro", hand_r="puno")
            return reach(p, "r", (1100, 420 + math.sin(lt * 4) * 20)), ARM_R
        return pose("chulo", self.B), ()

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt < 3.3:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            V.broom(ctx, x, y, -40, 1.3)
        else:
            u = win(lt, 3.3, 4.4)
            V.broom(ctx, lerp(1100, 2200, u), lerp(420, -100, u), -40 + 400 * u, 1.3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TODO VENTAJAS", 960, 980, win(lt, 3.6, 4.0), 96, GOLD, 12, -3)

    def sfx(self):
        return [(3.3, S.whoosh(0.6), 0.6), (3.6, S.clink(2800), 0.5)]


class N_Fuego(Scene):
    """«Escondiendo cosas no se arregla todo. En el siguiente país prefieren... con fuego.»"""
    t0, t1, trans = 34.8, 42.4, "flash"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 6.2:
            return pose("explicar", self.B, expr="picaro"), ()
        return pose("sorpresa", self.B, expr="asustado").copy(hip_lift=hop(lt, 6.3, 50)), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.3 + 0.6 * win(lt, 6.2, 6.8))

    def mid(self, ctx, lt, jp):
        if lt > 6.2:
            P.fire(ctx, 1350, 900, 700, 520, lt, ease_out(win(lt, 6.2, 6.8)), 3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "...CON FUEGO", 960, 160, win(lt, 6.3, 6.7), 110, (1, 0.5, 0.15), 14, -4)
        if lt > 7.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.0, 7.4)); ctx.paint()

    def sfx(self):
        return [(6.2, S.boom(1.2), 0.9), (6.25, S.whoosh(0.6), 0.6)]


# =============================================================================
# Nº 5 · GUATEMALA (42.4 s)
# =============================================================================
def guate_bg(ctx, lt, dusk=0.6):
    V.caracas(ctx, lt, 1 - dusk)
    ctx.set_source_rgba(0.6, 0.2, 0.05, 0.25 * dusk); ctx.paint()


class G_Calle(Scene):
    """«Cada 7 de diciembre, a las seis de la tarde, Guatemala entera sale a quemar al diablo. Literalmente.»"""
    t0, t1, trans = 2.2, 9.7, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.2:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("flipando", self.B), ()

    def bg(self, ctx, lt):
        guate_bg(ctx, lt, 0.7)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            x = 950 + k * 330
            V.devil_figure(ctx, x, 900, 1.0, ease(win(lt, 6.3 + k * 0.2, 7.3 + k * 0.2)), lt)
            p = Pose(x=x - 120, ground=900, scale=1.2, facing=1, expr="feliz")
            draw_extra(ctx, pose("celebrar" if lt > 6.3 else "reposo", p), "basico")

    def ui(self, ctx, lt, jp):
        chip(ctx, "GUATEMALA", "7 de diciembre · 18:00", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "LITERALMENTE.", 960, 160, win(lt, 6.3, 6.7), 100, RED, 12, -4)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (1.0, S.clink(1200, 0.8), 0.3), (6.3, S.boom(1.0), 0.8), (6.4, S.whoosh(0.8), 0.5)]


class G_Limpieza(Scene):
    """«Figuras y piñatas del diablo, trastos viejos... limpieza de primavera, pero con lanzallamas.»"""
    t0, t1, trans = 9.7, 25.3, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.0:
            p = self.B.copy(expr="hablando", hand_r="puno", hand_l="puno")
            jj = world_joints(p)
            p = reach(p, "r", (jj["hip"][0] + 80, jj["hip"][1] - 150)); p = reach(p, "l", (jj["hip"][0] + 20, jj["hip"][1] - 150))
            return p, ARMS
        if lt < 10.8:
            p = self.B.copy(expr="feliz", hand_r="puno")
            return reach(p, "r", (680, 640)), ARM_R
        return pose("chulo", self.B), ()

    def bg(self, ctx, lt):
        guate_bg(ctx, lt, 0.8)

    def mid(self, ctx, lt, jp):
        pile_x = 1250
        burn = ease(win(lt, 11.0, 12.0))
        for k in range(5):                                   # trastos
            u = win(lt, 1.0 + k * 1.1, 1.8 + k * 1.1)
            if u > 0:
                x = lerp(600, pile_x - 120 + k * 60, u)
                y = lerp(560, 860 - (k % 2) * 40, u) - math.sin(math.pi * u) * 160
                ctx.rectangle(x - 35, y - 30, 70, 50)
                ctx.set_source_rgb(*((0.5, 0.35, 0.2), (0.6, 0.6, 0.62), (0.45, 0.3, 0.45), (0.3, 0.5, 0.6), (0.7, 0.55, 0.3))[k])
                ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke()
        V.devil_figure(ctx, pile_x + 80, 820, 1.2, burn, lt)
        if burn > 0:
            P.fire(ctx, pile_x, 900, 420, 300, lt, burn, 6)
            P.smoke(ctx, pile_x, 600, lt, burn)

    def front(self, ctx, lt, jp):
        if lt < 7.0:
            jj = world_joints(jp)
            ctx.rectangle(jj["hand_r"][0] - 60, jj["hand_r"][1] - 50, 110, 80)
            ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill()
        elif lt < 10.8:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.torch(ctx, x, y - 100, lt, 1.0)
            if lt > 9.8:
                for k in range(6):
                    u = win(lt, 9.8 + k * 0.08, 10.8)
                    P.flame(ctx, lerp(x + 60, 1250, u), lerp(y - 100, 820, u), 40, lt, k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TRASTOS + DIABLO = HOGUERA", 960, 160, win(lt, 1.2, 1.6) * (lt < 10.6), 70, GOLD, 10, -3)
        stamp(ctx, "LIMPIEZA CON LANZALLAMAS", 960, 980, win(lt, 13.0, 13.6), 60, RED, -4)

    def sfx(self):
        return [(1.0 + k * 1.1, S.pop(300, 200, 0.08), 0.5) for k in range(5)] + \
            [(10.8, S.whoosh(0.5), 0.6), (11.0, S.boom(1.2), 0.9), (13.0, S.stamp_hit(), 0.8)] + \
            [(11.5 + k * 0.3, S.pop(250, 120, 0.05), 0.3) for k in range(10)]


class G_Humo(Scene):
    """«Hoy usan figuras más pequeñas, porque el humo era tremendo. La tradición sigue viva. El diablo, no tanto.»"""
    t0, t1, trans = 25.3, 34.3, "whip"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.0:
            return pose("facepalm", self.B, expr="asco").copy(torso=math.sin(lt * 6) * 4), ()
        return pose("pulgar_arriba", self.B, expr="sonrisa"), ()

    def bg(self, ctx, lt):
        guate_bg(ctx, lt, 0.9)

    def mid(self, ctx, lt, jp):
        V.devil_figure(ctx, 1300, 900, 0.5, ease(win(lt, 5.5, 6.4)), lt)
        if lt < 5.0:
            ctx.set_source_rgba(0.35, 0.33, 0.33, 0.6 * (1 - win(lt, 3.5, 5.0))); ctx.paint()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "*COF* *COF*", 960, 160, win(lt, 0.2, 0.6) * (lt < 4.5), 84, (1, 1, 1), 10, -3)
        pop_text(ctx, "VERSIÓN MINI", 1300, 420, win(lt, 5.0, 5.4), 70, GOLD, 10, 4)
        pop_text(ctx, "EL DIABLO, NO TANTO", 960, 160, win(lt, 7.2, 7.6), 84, RED, 12, -3)

    def sfx(self):
        return [(0.3 + k * 0.6, S.pop(200, 120, 0.08), 0.4) for k in range(6)] + [(5.5, S.whoosh(0.4), 0.4), (7.2, S.pop(), 0.5)]


class G_SinCara(Scene):
    """«Se acabaron las tradiciones simpáticas. La Navidad llama a tu puerta... y no tiene cara.»"""
    t0, t1, trans = 34.3, 42.8, "flash"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.6:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("miedo", self.B, look_x=1), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.9)
        P.door(ctx, 1350, 900, ease(win(lt, 5.8, 6.4)) * 0.8)

    def mid(self, ctx, lt, jp):
        if lt > 6.0:
            V.horse_skull_mari(ctx, 1320, 380, 0.75, 0, lt)
            ctx.set_source_rgba(0, 0, 0, 0.55); ctx.rectangle(1150, 200, 400, 300); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SE ACABÓ LO SIMPÁTICO", 960, 160, win(lt, 0.2, 0.6) * (lt < 3.6), 76, (1, 1, 1), 10, -3)
        pop_text(ctx, "TOC, TOC", 1350, 300, win(lt, 3.7, 4.0) * (lt < 6.0), 90, (1, 1, 1), 12, 4)
        vignette(ctx, 1920, 1080, 0.3 + 0.6 * win(lt, 6.2, 8.0))
        if lt > 7.7:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.7, 8.1)); ctx.paint()

    def sfx(self):
        return [(3.7, S.stamp_hit(), 0.7), (4.1, S.stamp_hit(), 0.7), (3.7, S.drone(4.5, 40), 1.0), (6.0, S.boom(1.2), 0.8)]


# =============================================================================
# Nº 4 · GALES, MARI LWYD (58.2 s)
# =============================================================================
class M_Puerta(Scene):
    """«Es Navidad. Llaman a la puerta. Abres. Y ahí está: una calavera de caballo... Clac. Clac.»"""
    t0, t1, trans = 2.2, 18.0, "whip"
    B = Pose(x=1000, ground=900, scale=1.8)
    tr = Trayecto([(1.2, 520), (2.5, 1000)])

    def jager(self, lt):
        x, moving, *_ = self.tr.at(lt, self.B.scale)
        if lt < 2.5:
            return self.tr.pose(lt, self.B.copy(x=520, expr="feliz")), ()
        if lt < 2.9:                                         # abre la puerta
            return reach(self.B.copy(expr="feliz", hand_r="puno"), "r", (1200, 640)), ARM_R
        return pose("miedo", self.B.copy(x=900), look_x=1).copy(hip_lift=hop(lt, 3.5, 50)), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)
        P.door(ctx, 1350, 900, ease(win(lt, 2.6, 3.2)))

    def mid(self, ctx, lt, jp):
        if lt > 2.9:
            jaw = abs(math.sin(lt * 5)) if lt > 11.8 else 0.1
            V.horse_skull_mari(ctx, 1340, 380, 0.85, jaw, lt)
            if lt > 11.8:
                for k in range(3):
                    p = Pose(x=1650 + k * 110, ground=900, scale=1.2, facing=-1, expr="feliz")
                    draw_extra(ctx, pose("explicar", p), "basico")
                    P.notes(ctx, 1650 + k * 110, 520, lt, 2, k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOC TOC", 1350, 260, win(lt, 1.3, 1.6) * (lt < 2.6), 80, (1, 1, 1), 10, 4)
        lab = [(4.5, "CALAVERA DE CABALLO"), (6.5, "SÁBANA BLANCA"), (8.5, "CINTAS Y CASCABELES")]
        for k, (t, s) in enumerate(lab):
            nxt = lab[k + 1][0] if k + 1 < len(lab) else 11.8
            pop_text(ctx, s, 960, 160, win(lt, t, t + 0.3) * (lt < nxt), 76, GOLD, 10, -3)
        pop_text(ctx, "¡CLAC!", 1600, 300, win(lt, 14.2, 14.4), 100, (1, 1, 1), 12, 6)
        pop_text(ctx, "¡CLAC!", 1650, 450, win(lt, 15.0, 15.2), 100, (1, 1, 1), 12, -6)
        chip(ctx, "MARI LWYD", "Gales", 60, 60, win(lt, 15.8, 16.5))

    def sfx(self):
        return [(1.3, S.stamp_hit(), 0.6), (1.6, S.stamp_hit(), 0.6), (2.7, S.whoosh(0.5, False), 0.4),
                (3.4, S.boom(1.0), 0.8), (14.2, S.stamp_hit(), 0.8), (15.0, S.stamp_hit(), 0.8)] + \
            [(8.5 + k * 0.25, S.clink(2600 + k * 100, 0.2), 0.25) for k in range(6)]


class M_Duelo(Scene):
    """«Su objetivo es entrar... duelo de versos... si te quedas sin rimas, entra y le das de comer.»"""
    t0, t1, trans = 18.0, 38.0, "zoom"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 8.0:
            return pose("jarras", self.B, expr="chulo"), ()
        if lt < 15.4:
            k = int(lt * 1.3) % 2
            return pose("explicar" if k else "senalar", self.B, expr="gritando"), ()
        return pose("triste", self.B, expr="llorando"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5)

    def mid(self, ctx, lt, jp):
        jaw = abs(math.sin(lt * 6)) if 8.0 < lt < 15.4 else 0.15
        x = 1350 if lt < 15.4 else lerp(1350, 1150, ease(win(lt, 15.4, 16.5)))
        V.horse_skull_mari(ctx, x, 380, 0.85, jaw, lt)
        if lt > 15.4:
            ctx.rectangle(1450, 760, 380, 30); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill()
            for k in range(4):
                u = win(lt, 16.0 + k * 0.5, 16.4 + k * 0.5)
                if u > 0:
                    if k % 2:
                        P.goblet(ctx, 1500 + k * 90, 755, 1.0 * back(u), 0)
                    else:
                        V.drumstick(ctx, 1500 + k * 90, 730, 1.0 * back(u))
        if 8.0 < lt < 15.4:                                  # bocadillos de rima
            ctx.save()
            for k, (sx, txt) in enumerate(((1250, "¡rima, rima!"), (700, "¡rimo, rimo!"))):
                on = (int(lt * 1.3) % 2) == k
                if on:
                    from jager.props import comment_bubble
                    comment_bubble(ctx, sx, 330, 1.0, txt)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "QUIERE ENTRAR", 960, 160, win(lt, 0.2, 0.6) * (lt < 6.0), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "DUELO DE VERSOS", 960, 160, win(lt, 6.2, 6.6) * (lt < 15.4), 90, GOLD, 12, -3)
        stamp(ctx, "SIN RIMAS", 960, 160, win(lt, 15.5, 16.0), 90, RED, -6)

    def sfx(self):
        return [(8.0 + k * 0.77, S.pop(700 + (k % 2) * 400, 1100 + (k % 2) * 400), 0.35) for k in range(10)] + \
            [(15.5, S.stamp_hit(), 0.9)] + [(16.0 + k * 0.5, S.pop(), 0.4) for k in range(4)]


class M_Gallos(Scene):
    """«Es una batalla de gallos navideña... contra un caballo muerto. ¿Que quieres pasar, caballito? Rima con pollito.»"""
    t0, t1, trans = 38.0, 48.6, "glitch"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 6.0:
            return pose("dab" if lt > 2.5 else "chulo", self.B), ()
        p = self.B.copy(expr="picaro", hand_r="dedo")
        return reach(p, "r", (1150, 470)), ARM_R

    def bg(self, ctx, lt):
        F.plato(ctx, lt, 0, 4, show_meter=False)

    def mid(self, ctx, lt, jp):
        jaw = abs(math.sin(lt * 4)) * (lt < 6.0)
        V.horse_skull_mari(ctx, 1350, 380, 0.85, jaw, lt)
        ctx.save(); ctx.translate(1350, 290)                # gorra hacia atrás
        ctx.arc(0, 0, 60, math.pi, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
        ctx.rectangle(-110, -6, 60, 14); ctx.fill(); ctx.restore()
        if lt > 7.0:
            V.drumstick(ctx, 1500, 700, 1.4 * back(win(lt, 7.0, 7.4)), 20)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BATALLA DE GALLOS", 960, 160, win(lt, 2.6, 3.0) * (lt < 6.0), 90, GOLD, 12, -3)
        pop_text(ctx, "VS. CABALLO MUERTO", 960, 980, win(lt, 4.8, 5.2) * (lt < 6.0), 76, (1, 1, 1), 10, -3)
        pop_text(ctx, "«...POLLITO»", 960, 160, win(lt, 7.0, 7.4), 100, GOLD, 12, -3)

    def sfx(self):
        beat = [(2.6 + k * 0.42, S.boom(0.3), 0.35) for k in range(8)]
        return beat + [(7.0, S.pop(900, 1600), 0.6)]


class M_Mundo(Scene):
    """«...en el siguiente país, lo que está en juego... es el mundo entero.»"""
    t0, t1, trans = 48.6, 58.6, "flash"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.0:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("flipando", self.B), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        if lt > 5.0:
            k = ease_out(win(lt, 5.0, 6.5))
            V.world_tree(ctx, 1350, lerp(1700, 1000, k), 0.0, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL MUNDO ENTERO", 960, 160, win(lt, 8.1, 8.5), 100, GOLD, 12, -3)
        if lt > 9.4:
            ctx.set_source_rgba(0, 0, 0, win(lt, 9.4, 9.9)); ctx.paint()

    def sfx(self):
        return [(5.0, S.riser(1.6), 0.4), (6.5, S.boom(1.0), 0.7), (8.1, S.pop(), 0.5)]


BLOQUES = {
    "b07": ("salida/voz2/b07.mp3", "salida/v2_b07.mp4",
            [titulo(7, "ITALIA", F.tejado_nevado), B_Regalos(), B_Carbon(), B_Leyenda(), B_Tarde(), B_Escobas()]),
    "b06": ("salida/voz2/b06.mp3", "salida/v2_b06.mp4",
            [titulo(6, "NORUEGA", F.noche_renos, t1=2.2), N_Esconden(), N_Brujas(), N_Inventario(), N_Ventajas(), N_Fuego()]),
    "b05": ("salida/voz2/b05.mp3", "salida/v2_b05.mp4",
            [titulo(5, "GUATEMALA", lambda c, t: guate_bg(c, t, 0.6), t1=2.2), G_Calle(), G_Limpieza(), G_Humo(), G_SinCara()]),
    "b04": ("salida/voz2/b04.mp3", "salida/v2_b04.mp4",
            [titulo(4, "GALES", lambda c, t: F.casa_madera(c, t, 0.7), t1=2.2, expr="asustado", name="miedo"),
             M_Puerta(), M_Duelo(), M_Gallos(), M_Mundo()]),
}

if __name__ == "__main__":
    name = sys.argv[1]
    voice, out, scenes = BLOQUES[name]
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(scenes, voice, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(scenes, voice, out))
