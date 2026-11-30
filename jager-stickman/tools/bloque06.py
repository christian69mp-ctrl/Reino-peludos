"""Bloque nº 6 · Krampus, el anti Papá Noel (59 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, pose, reach, run, walk, walk_offset, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b06.mp3"
OUT = "salida/bloque06.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def krampus(ctx, p, lt, tongue=0.0, birch_ang=None, sack=0):
    draw_extra(ctx, p, "krampus", tongue=tongue)
    j = world_joints(p)
    P.chains(ctx, j["hip"][0] - 60 * p.scale, j["hip"][1] - 40 * p.scale,
             j["hip"][0] + 60 * p.scale, j["hip"][1] - 10 * p.scale, lt, 8)
    x, y, a = P.hand_frame(j, "r")
    P.birch(ctx, x, y, a if birch_ang is None else birch_ang, p.scale / 1.6)
    if sack:
        n = j["neck"]
        P.back_sack(ctx, n[0] - 70 * p.scale * (p.facing or 1), n[1] + 40 * p.scale, p.scale / 1.8, sack, lt)


def nicolas(ctx, p):
    draw_extra(ctx, p, "nicolas")
    x, y, _ = P.hand_frame(world_joints(p), "l")
    P.crozier(ctx, x, y, p.scale / 1.6)


# -----------------------------------------------------------------------------
class Titulo(Scene):
    t0, t1, trans = 0.0, 3.6, "open"
    B = Pose(x=520, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("miedo", self.B, look_x=1.0).copy(hip_lift=hop(lt, 1.4, 40)), ()

    def bg(self, ctx, lt):
        F.alpes(ctx, lt, 0.5)

    def mid(self, ctx, lt, jp):
        k = Pose(x=lerp(2200, 1350, ease_out(win(lt, 0.8, 1.6))), ground=900, scale=2.1, facing=-1,
                 expr="enfadado")
        krampus(ctx, pose("jarras", k), lt, 0.5 + 0.5 * math.sin(lt * 4))

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 10 * win(lt, 1.5, 1.6) * (1 - win(lt, 1.6, 2.1)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 6", 960, 170, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "KRAMPUS", 1350, 300, win(lt, 1.5, 1.9), 110, RED, 12, -3)
        pop_text(ctx, "EL ANTI PAPÁ NOEL", 960, 990, win(lt, 2.1, 2.5), 80, (1, 1, 1), 10, -2)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (0.8, S.whoosh(0.6), 0.6), (1.5, S.boom(1.0), 0.8),
                (1.5, S.cat_growl(0.8), 0.5)] + [(1.6 + k * 0.2, S.clink(900, 0.2), 0.3) for k in range(8)]


class Nicolas5(Scene):
    """«En Austria, en Baviera... la noche del 5 de diciembre no viene solo San Nicolás.»"""
    t0, t1, trans = 3.6, 10.35, "whip"
    B = Pose(x=1450, ground=900, scale=1.8)
    tr = Trayecto([(0.3, -300), (2.6, 820)])

    def nico(self, lt):
        base = Pose(x=820, ground=900, scale=1.9, facing=1, expr="feliz")
        x, moving, f, ph, u = self.tr.at(lt, base.scale)
        if moving:
            return walk(base.copy(x=x), ph, 1).copy(expr="feliz")
        return reach(base, "r", (1080, 640)).copy(hand_r="abierta")

    def jager(self, lt):
        if lt < 2.6:
            return pose("saludo", self.B, expr="feliz", look_x=-0.8), ()
        if lt < 4.0:                                     # recibe el regalo
            return reach(self.B.copy(expr="feliz", hand_l="abierta", look_x=-0.6), "l", (1150, 640)), ARM_L
        return pose("encogerse", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.pueblo_alpino(ctx, lt)

    def mid(self, ctx, lt, jp):
        nicolas(ctx, self.nico(lt))
        if 2.6 < lt < 4.0:
            P.gift(ctx, 1115, 610, 1.2)
        elif lt >= 4.0:
            x, y = world_joints(jp)["hand_l"]
            P.gift(ctx, x, y - 30, 1.1)

    def fg(self, ctx, lt):
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "AUSTRIA · BAVIERA · ALPES", "la noche del 5 de diciembre", 60, 60, win(lt, 0.2, 0.9), 760)
        cal = back(win(lt, 3.0, 3.5))
        if cal > 0:
            ctx.save(); ctx.translate(1700, 300); ctx.scale(cal, cal)
            ctx.rectangle(-100, -120, 200, 240); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            ctx.rectangle(-100, -120, 200, 60); ctx.set_source_rgb(*RED); ctx.fill()
            text_center(ctx, "DICIEMBRE", 0, -90, 30, (1, 1, 1), "Inter Display")
            text_center(ctx, "5", 0, 30, 130, (0.1, 0.1, 0.11), "Inter Display")
            ctx.restore()
        pop_text(ctx, "NO VIENE SOLO...", 960, 990, win(lt, 5.2, 5.6), 76, GOLD, 10, -2)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (2.7, S.clink(2800), 0.5), (3.0, S.pop(800, 1400), 0.6),
                (5.2, S.pop(), 0.5)]


PARTS = [(3.0, "MITAD CABRA", "leg"), (3.9, "MITAD DEMONIO", "body"), (4.8, "CUERNOS", "horn"),
         (5.6, "LENGUA LARGUÍSIMA", "tongue"), (7.0, "CADENAS", "chain"), (8.0, "UN MANOJO DE VARAS", "birch")]


class Anatomia(Scene):
    """«Viene con un acompañante: Krampus. Mitad cabra, mitad demonio...»"""
    t0, t1, trans = 10.35, 19.7, "flash"
    B = Pose(x=520, ground=900, scale=1.8)
    KX = 1250

    def kp(self, lt):
        k = Pose(x=self.KX, ground=900, scale=2.2, facing=-1, expr="enfadado")
        return pose("jarras", k).copy(hip_lift=hop(lt, 1.9, 120, 0.5))

    def target(self, lt, part):
        j = world_joints(self.kp(lt))
        return {"leg": j["knee_l"], "body": (j["hip"][0], j["hip"][1] - 120), "horn": (j["head"][0] - 60, j["head"][1] - 80),
                "tongue": (j["head"][0], j["head"][1] + 110), "chain": (j["hip"][0], j["hip"][1] - 30),
                "birch": world_joints(self.kp(lt))["hand_r"]}[part]

    def active(self, lt):
        a = None
        for k, (t, *_r) in enumerate(PARTS):
            if lt >= t:
                a = k
        return a

    def jager(self, lt):
        a = self.active(lt)
        if lt < 1.9:
            return pose("senalar", self.B, expr="hablando"), ()
        if a is None:
            return pose("miedo", self.B, look_x=1).copy(hip_lift=hop(lt, 2.4, 40)), ()
        tx, ty = self.target(lt, PARTS[a][2])
        p = self.B.copy(x=780, expr="hablando", hand_r="dedo", look_x=1)
        return reach(p, "r", (tx - 30, ty)), ARM_R

    def bg(self, ctx, lt):
        F.alpes(ctx, lt, 0.4)

    def mid(self, ctx, lt, jp):
        if lt < 1.9:
            return
        a = self.active(lt)
        tongue = 1.0 if a is not None and PARTS[a][2] == "tongue" else 0.2
        krampus(ctx, self.kp(lt), lt, tongue)
        if a is not None:
            tx, ty = self.target(lt, PARTS[a][2])
            glow(ctx, tx, ty, 90, GOLD, 0.35)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 12 * win(lt, 2.35, 2.4) * (1 - win(lt, 2.4, 2.9)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN ACOMPAÑANTE...", 960, 170, win(lt, 0.1, 0.5) * (lt < 1.9), 84, (1, 1, 1), 10, -3)
        pop_text(ctx, "¡KRAMPUS!", 1250, 170, win(lt, 2.0, 2.4) * (lt < 3.0), 120, RED, 12, -3)
        a = self.active(lt)
        if a is not None:
            t, s, _ = PARTS[a]
            pop_text(ctx, s, 960, 170, win(lt, t, t + 0.3), 84, GOLD, 12, -3)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (1.9, S.whoosh(0.4), 0.6), (2.35, S.boom(1.2), 1.0),
                (2.4, S.cat_growl(0.8), 0.6)] + [(t, S.pop(), 0.5) for t, *_ in PARTS] + \
            [(7.0 + k * 0.15, S.clink(900, 0.2), 0.3) for k in range(6)]


class Reparto(Scene):
    """«El reparto es sencillo: San Nicolás premia a los buenos, y Krampus se encarga de los malos.»"""
    t0, t1, trans = 19.7, 25.7, "whip"
    B = Pose(x=960, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 1.6:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 3.6:
            return pose("senalar_izq", self.B, expr="feliz"), ()
        return pose("senalar", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        ctx.save(); ctx.rectangle(0, 0, 960, 1080); ctx.clip(); F.pueblo_alpino(ctx, lt); ctx.restore()
        ctx.save(); ctx.rectangle(960, 0, 960, 1080); ctx.clip(); F.alpes(ctx, lt, 0.7); ctx.restore()

    def mid(self, ctx, lt, jp):
        nico = Pose(x=260, ground=900, scale=1.7, facing=1, expr="feliz")
        nico = reach(nico, "r", (460, 700)).copy(hand_r="abierta")
        nicolas(ctx, nico)
        good = Pose(x=560, ground=900, scale=1.1, facing=-1, expr="feliz")
        draw_extra(ctx, pose("celebrar" if lt > 1.9 else "reposo", good).copy(hip_lift=hop(lt % 0.6, 0, 20, 0.6) if lt > 1.9 else 0), "basico")
        if lt > 1.6:
            P.gift(ctx, 480, 680, 1.0)
        bad = Pose(x=lerp(1350, 1800, ease(win(lt, 3.6, 5.5))), ground=900, scale=1.1, facing=1, expr="asustado")
        draw_extra(ctx, run(bad, lt * 1.8, 1).copy(expr="asustado") if lt > 3.6 else pose("picaro" if False else "reposo", bad), "basico")
        kp = Pose(x=lerp(1250, 1600, ease(win(lt, 3.6, 5.5))), ground=900, scale=1.8, facing=1, expr="enfadado")
        krampus(ctx, walk(kp, lt * 1.2, 1).copy(expr="enfadado") if lt > 3.6 else pose("jarras", kp), lt, 0.6)
        ctx.move_to(960, 0); ctx.line_to(960, 1080)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(10); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BUENOS", 480, 170, win(lt, 1.6, 2.0), 90, (0.4, 0.9, 0.5), 12, -3)
        pop_text(ctx, "MALOS", 1440, 170, win(lt, 3.6, 4.0), 90, RED, 12, 3)

    def sfx(self):
        return [(1.6, S.pop(900, 1600), 0.6), (1.7, S.clink(2800), 0.5), (3.6, S.pop(300, 150, 0.15), 0.6)] + \
            [(3.8 + k * 0.35, S.boom(0.4), 0.3) for k in range(5)]


class Saco(Scene):
    """«Les da con las varas y... a los peores los mete en un saco y se los lleva.»"""
    t0, t1, trans = 25.7, 31.1, "whip_left"
    B = Pose(x=420, ground=900, scale=1.8)
    KX = 1250

    def kp(self, lt):
        p = Pose(x=self.KX, ground=900, scale=2.1, facing=-1, expr="enfadado")
        if lt < 2.4:                                     # azota con las varas
            sw = math.sin(lt * 9)
            return p.copy(arm_r_up=-120 + 70 * sw, arm_r_lo=-20, hand_r="puno")
        x = self.KX + walk_offset(max(0, lt - 3.4) * 1.0, scale=2.1)
        return walk(p.copy(x=x), max(0, lt - 3.4), 1).copy(expr="feliz") if lt > 3.4 else pose("jarras", p)

    def jager(self, lt):
        return pose("miedo" if lt < 2.4 else "flipando", self.B, look_x=1.0), ()

    def bg(self, ctx, lt):
        F.alpes(ctx, lt, 0.6)

    def mid(self, ctx, lt, jp):
        if lt < 2.4:
            kid = Pose(x=950, ground=900, scale=1.1, facing=1, expr="asustado")
            draw_extra(ctx, pose("miedo", kid).copy(hip_lift=abs(math.sin(lt * 9)) * 40), "basico")
        elif lt < 3.0:
            u = win(lt, 2.4, 3.0)
            kid = Pose(x=lerp(950, 1180, u), ground=900, scale=1.1 * (1 - 0.6 * u), facing=1, expr="asustado")
            draw_extra(ctx, kid.copy(hip_lift=math.sin(math.pi * u) * 300 + u * 280), "basico")
        krampus(ctx, self.kp(lt), lt, 0.5, sack=1 if lt > 3.0 else 0)

    def ui(self, ctx, lt, jp):
        if lt < 2.4 and int(lt * 9 / math.pi) % 2 == 0:
            pop_text(ctx, "¡AY!", 950, 380, 1.0, 70, (1, 1, 1), 10, 8)
        pop_text(ctx, "AL SACO", 1250, 170, win(lt, 2.5, 2.9), 100, RED, 12, -3)

    def sfx(self):
        return [(0.17 + k * 0.35, S.whoosh(0.15), 0.4) for k in range(7)] + \
            [(2.5, S.whoosh(0.4), 0.6), (2.95, S.pop(300, 120, 0.15), 0.7)] + \
            [(3.5 + k * 0.5, S.boom(0.4), 0.3) for k in range(4)]


class Disney(Scene):
    """«Adónde, no está muy claro. Spoiler: no es a Disneyland.»"""
    t0, t1, trans = 31.1, 35.3, "whip"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.0:
            return pose("encogerse", self.B, expr="pensativo"), ()
        p = self.B.copy(expr="picaro", hand_l="dedo")
        jj = world_joints(p)
        wag = math.sin(lt * 16) * 25
        return reach(p, "l", (jj["head"][0] - 110 + wag, jj["head"][1] + 20)), ARM_L

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)
        if lt < 2.0:
            P.signpost(ctx, 1300, 900, lt)
        else:
            P.castle(ctx, 1350, 900, 0.9 * back(win(lt, 2.0, 2.4)), ease(win(lt, 2.7, 3.4)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿ADÓNDE?", 1300, 170, win(lt, 0.1, 0.5) * (lt < 2.0), 90, (0.1, 0.1, 0.11), 0, -3)
        pop_text(ctx, "SPOILER", 1350, 140, win(lt, 2.05, 2.4), 80, RED, 10, 4)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (2.0, S.pop(900, 1600), 0.6), (2.7, S.stamp_hit(), 0.9)]


class Desfile(Scene):
    """«Y lo mejor: hoy todavía se celebra. Hay desfiles... persiguiendo a la gente.»"""
    t0, t1, trans = 35.3, 45.45, "zoom"
    B = Pose(x=1300, ground=930, scale=1.6)

    def jager(self, lt):
        if lt < 2.6:
            return pose("celebrar" if lt < 1.3 else "explicar", self.B.copy(x=960), expr="feliz").copy(
                hip_lift=hop(lt, 0.3, 40)), ()
        ph = (lt - 2.6) * 1.6
        return run(self.B.copy(x=960, expr="asustado"), ph, 1), ()

    def bg(self, ctx, lt):
        off = max(0.0, lt - 2.6) * 420
        ctx.save(); ctx.translate(-(off % 330), 0)
        F.calle_fiesta(ctx, lt, 0.4)
        ctx.restore()

    def mid(self, ctx, lt, jp):
        if lt < 2.6:
            return
        for k in range(7):                               # desfile de krampus detrás
            ph = (lt - 2.6) * 1.4 + k * 0.37
            x = lerp(-400, 600, ease(win(lt, 2.6, 4.0))) - k * 170 + math.sin(lt * 3 + k) * 20
            p = run(Pose(x=x, ground=930 - (k % 2) * 30, scale=1.15, expr="enfadado"), ph, 1).copy(expr="enfadado")
            krampus(ctx, p, lt + k, 0.4)
            j = world_joints(p)
            P.cowbell(ctx, j["hip"][0], j["hip"][1] - 40, 0.8, lt + k)
            if k % 2 == 0:
                x2, y2, _ = P.hand_frame(j, "l")
                P.torch(ctx, x2, y2 - 100, lt, 0.8, k)
        for k in range(3):                               # gente huyendo delante
            ph = (lt - 2.6) * 1.7 + k * 0.5
            p = run(Pose(x=1300 + k * 210, ground=930, scale=1.3, expr="asustado"), ph, 1).copy(expr="asustado")
            draw_extra(ctx, p, "basico")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡HOY TODAVÍA SE CELEBRA!", 960, 170, win(lt, 0.1, 0.5) * (lt < 2.6), 80, GOLD, 12, -3)
        chip(ctx, "KRAMPUSLAUF", "desfiles con cencerros y antorchas", 60, 60, win(lt, 2.8, 3.5), 720)

    def sfx(self):
        bells = [(2.6 + k * 0.23, S.clink(1100 + (k % 4) * 180, 0.25), 0.25) for k in range(32)]
        steps = [(2.6 + k * 0.31, S.boom(0.3), 0.2) for k in range(24)]
        return bells + steps + [(0.1, S.pop(900, 1600), 0.6)]


class Sanfermines(Scene):
    """«Es como unos Sanfermines... pero, en vez de toros, demonios cabra.»"""
    t0, t1, trans = 45.45, 50.7, "whip"
    B = Pose(x=1250, ground=930, scale=1.7)

    def jager(self, lt):
        return run(self.B.copy(expr="flipando"), lt * 1.7, 1).copy(expr="flipando"), ()

    def bg(self, ctx, lt):
        off = lt * 520
        ctx.save(); ctx.translate(-(off % 330), 0)
        F.calle_fiesta(ctx, lt, 0.0)
        ctx.restore()

    def mid(self, ctx, lt, jp):
        for k in range(4):
            ph = lt * 1.6 + k * 0.4
            x = 620 - k * 230 + math.sin(lt * 2 + k) * 30
            p = run(Pose(x=x, ground=930, scale=1.4, expr="enfadado"), ph, 1).copy(expr="enfadado")
            krampus(ctx, p, lt + k, 0.7)

    def front(self, ctx, lt, jp):
        P.neckerchief(ctx, world_joints(jp))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SANFERMINES...", 960, 170, win(lt, 0.1, 0.5) * (lt < 2.2), 90, (1, 1, 1), 12, -3)
        pop_text(ctx, "...CON DEMONIOS CABRA", 960, 170, win(lt, 2.2, 2.6), 84, RED, 12, -3)

    def sfx(self):
        return [(k * 0.21, S.boom(0.3), 0.25) for k in range(24)] + [(0.1, S.pop(), 0.5), (2.2, S.pop(400, 900), 0.6)]


class Real(Scene):
    """«Y vale, Krampus es una leyenda. Pero lo siguiente no... un robo real.»"""
    t0, t1, trans = 50.7, 59.5, "flash"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 1.4:
            return pose("encogerse", self.B, expr="picaro"), ()
        if lt < 3.2:
            return pose("senalar_arriba", self.B, expr="hablando"), ()
        p = self.B.copy(expr="asustado", hand_r="puno", look_x=1)
        return reach(p, "r", (760, 560)), ARM_R

    def bg(self, ctx, lt):
        if lt < 3.2:
            F.fondo_oscuro(ctx, lt, 0.3)
        else:
            F.cripta_oscura(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 1.8:
            def page(c, px, py):
                c.save(); c.translate(px, py + 40); c.scale(0.5, 0.5)
                draw_extra(c, Pose(x=0, ground=150, scale=1.0, expr="enfadado"), "krampus")
                c.restore()
            P.old_book(ctx, 1300, 520, 1.1 * back(win(lt, 0.05, 0.4)), ease(win(lt, 0.2, 0.6)), page)

    def front(self, ctx, lt, jp):
        if lt > 3.2:                                       # linterna
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            sweep = math.sin((lt - 3.2) * 0.9) * 260
            tx, ty = 1350 + sweep, 760
            P.flashlight_beam(ctx, x + 20, y - 10, tx, ty, 200)
            if lt > 5.2:
                P.bone(ctx, 1350, 790, 20, 1.4)
            ctx.rectangle(x - 10, y - 22, 46, 24)
            ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill()
            if lt > 6.8:                                   # cinta policial
                for yy, rot in ((470, -6), (620, 5)):
                    ctx.save(); ctx.translate(960, yy); ctx.rotate(math.radians(rot))
                    ctx.rectangle(-1100, -30, 2200, 60); ctx.set_source_rgb(0.98, 0.82, 0.15); ctx.fill()
                    for k in range(-6, 7):
                        text_center(ctx, "ROBO REAL", k * 330, 0, 32, (0.1, 0.1, 0.11), "Inter Display")
                    ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LEYENDA", 1300, 160, win(lt, 0.1, 0.5) * (lt < 1.8), 90, GOLD, 10, -3)
        stamp(ctx, "REAL", 960, 300, win(lt, 1.85, 2.4) * (lt < 3.2), 140, RED, -8)
        pop_text(ctx, "HUESOS REALES...", 1350, 300, win(lt, 5.25, 5.6) * (lt < 6.8), 80, (1, 1, 1), 10, -3)
        vignette(ctx, 1920, 1080, 0.3 + 0.4 * win(lt, 6.8, 8.6))
        if lt > 8.4:
            ctx.set_source_rgba(0, 0, 0, win(lt, 8.4, 8.8)); ctx.paint()

    def sfx(self):
        return [(0.05, S.whoosh(0.4, False), 0.5), (1.85, S.stamp_hit(), 1.0), (3.2, S.drone(5.2, 40), 1.0),
                (3.3, S.tick(), 0.8), (5.25, S.pop(400, 900), 0.5), (6.8, S.stamp_hit(), 0.8),
                (6.85, S.boom(1.2), 0.8)]


SCENES = [Titulo(), Nicolas5(), Anatomia(), Reparto(), Saco(), Disney(), Desfile(), Sanfermines(), Real()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
