"""Bloque nº 8 · El árbol de Navidad era una trampa mortal (64 s)."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, mix_pose, pose, reach, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b08.mp3"
OUT = "salida/bloque08.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
ARMS = ARM_R + ARM_L
SILVER = (0.86, 0.88, 0.92)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def hold_both(p, dx=70, dy=-150):
    """Sujeta algo con las dos manos delante del pecho."""
    jj = world_joints(p)
    hx, hy = jj["hip"]
    p = reach(p, "l", (hx - dx, hy + dy))
    return reach(p, "r", (hx + dx, hy + dy))


# -----------------------------------------------------------------------------
class Titulo(Scene):
    t0, t1, trans = 0.0, 4.25, "open"
    B = Pose(x=560, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("senalar" if lt < 1.3 else "miedo", self.B, expr="picaro" if lt < 1.3 else "asustado"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.7)
        glow(ctx, 1300, 520, 500, (1, 0.75, 0.35), 0.3)

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, 1300, 900, lt)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 8", 960, 170, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "EL ÁRBOL DE NAVIDAD", 1300, 300, win(lt, 1.3, 1.8), 76, (1, 1, 1), 10, -2)
        stamp(ctx, "TRAMPA MORTAL", 1300, 980, win(lt, 2.1, 2.7), 80, RED, -5)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.3, S.pop(), 0.6), (2.1, S.stamp_hit(), 0.9)]


ORDER = [0, 2, 4, 6, 5, 3, 1]           # velas de izquierda a derecha


class Velas(Scene):
    """«Antes de las bombillas... con velas. Velas de verdad. Con fuego...»"""
    t0, t1, trans = 4.25, 15.6, "whip"
    TX = 1250
    B = Pose(x=950, ground=900, scale=1.8)

    def lit(self, lt):
        return sum(1 for k in range(7) if lt > 0.4 + k * 0.5)

    def jager(self, lt):
        if lt < 4.0:
            k = min(6, max(0, int((lt - 0.15) / 0.5)))
            i = ORDER[k]
            tx, ty = P.candle_tip(self.TX, 900, i)
            x = lerp(900, 1130, k / 6)
            p = self.B.copy(x=x, expr="feliz", hand_r="puno", look_x=0.6, look_y=-0.3)
            return reach(p, "r", (tx, ty), tool=110 * 1.3 / self.B.scale), ARM_R
        if lt < 10.1:
            return pose("explicar", self.B.copy(x=1130), expr="hablando"), ()
        return pose("encogerse", self.B.copy(x=1130), expr="picaro"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.55)
        glow(ctx, self.TX, 560, 520, (1, 0.75, 0.35), 0.08 * self.lit(lt))

    def mid(self, ctx, lt, jp):
        lit = [False] * 7
        for k in range(7):
            if lt > 0.4 + k * 0.5:
                lit[ORDER[k]] = True
        ctx.save()
        P.candle_tree(ctx, self.TX, 900, lt, 0, 0)
        ctx.restore()
        for i in range(7):                                # llamas de las velas encendidas
            if lit[i]:
                x, y = P.candle_tip(self.TX, 900, i)
                P.flame(ctx, x, y + 6, 26, lt, i)
        if lt > 6.6:                                      # árbol seco: caen agujas
            for k in range(30):
                u = ((lt - 6.6) * 0.5 + k / 30) % 1
                x = self.TX - 200 + (k * 53) % 400
                ctx.move_to(x, 400 + u * 500); ctx.line_to(x + 8, 400 + u * 500 + 14)
                ctx.set_source_rgba(0.45, 0.35, 0.15, 1 - u); ctx.set_line_width(4); ctx.stroke()

    def front(self, ctx, lt, jp):
        if lt < 4.3:
            x, y, a = P.hand_frame(world_joints(jp), "r")
            k = min(6, max(0, int((lt - 0.15) / 0.5)))
            tx, ty = P.candle_tip(self.TX, 900, ORDER[k])
            P.match(ctx, x, y, math.degrees(math.atan2(ty - y, tx - x)), 1.3, True, lt)

    def cam(self, lt):
        z = 1.0
        if lt > 8.35:                                     # «casas de madera»: abre plano
            z = lerp(1.15, 1.0, ease(win(lt, 8.35, 9.6)))
        elif lt > 4.2:
            z = 1.15
        return 960, 540, z, (0, 0)

    def ui(self, ctx, lt, jp):
        caps = [(4.25, "VELAS DE VERDAD", (1, 1, 1)), (5.58, "CON FUEGO", (1, 0.6, 0.2)),
                (6.62, "ENCIMA DE UN ÁRBOL SECO", (0.9, 0.75, 0.4)),
                (8.38, "DENTRO DE CASAS DE MADERA", (0.95, 0.7, 0.45))]
        for k, (t, s, c) in enumerate(caps):
            nxt = caps[k + 1][0] if k + 1 < len(caps) else 10.1
            pop_text(ctx, s, 960, 160, win(lt, t, t + 0.35) * (lt < nxt), 80, c, 10, -3)
        pop_text(ctx, "¿QUÉ PODÍA SALIR MAL?", 960, 160, win(lt, 10.12, 10.5), 84, GOLD, 12, -3)

    def sfx(self):
        return [(0.4 + k * 0.5, S.pop(1500, 900, 0.06), 0.4) for k in range(7)] + \
            [(t, S.pop(), 0.5) for t in (4.25, 5.58, 6.62, 8.38)] + [(10.12, S.pop(600, 1300), 0.6)]


class Incendios(Scene):
    """«Pues todo. ...gente vigilando el árbol con un cubo de agua... plan de evacuación.»"""
    t0, t1, trans = 15.6, 26.3, "flash"
    TX = 1150
    B = Pose(x=1550, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.0:
            return pose("miedo", self.B, look_x=-1).copy(hip_lift=hop(lt, 0.1, 50)), ()
        if lt < 6.9:                                      # vigila con el cubo, mirando a todos lados
            p = self.B.copy(expr="nervioso", look_x=math.sin(lt * 2.5), hand_r="puno")
            jj = world_joints(p)
            return reach(p, "r", (jj["hip"][0] + 70, jj["hip"][1] - 30)), ARM_R
        if lt < 7.8:                                      # ¡cubo de agua!
            p = self.B.copy(expr="gritando", hand_r="puno", hand_l="puno", look_x=-1)
            jj = world_joints(p)
            return hold_both(p, 0, -200 - 80 * ease(win(lt, 6.9, 7.2))), ARMS
        p = self.B.copy(expr="picaro", hand_r="dedo")
        return reach(p, "r", (1680, 360)), ARM_R

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.4)
        P.exit_sign(ctx, 1730, 300, win(lt, 8.1, 8.6))

    def mid(self, ctx, lt, jp):
        P.candle_tree(ctx, self.TX, 900, lt, 1.0 * (1 - win(lt, 0.6, 1.0)))
        if lt < 1.0:
            P.fire(ctx, self.TX, 880, 420, 330, lt, 1 - win(lt, 0.6, 1.0))
        flare = win(lt, 6.4, 6.6) * (1 - win(lt, 7.35, 7.6))
        if flare > 0:
            P.fire(ctx, self.TX + 150, 805, 120, 120, lt, flare, 9)
        if lt > 7.4:
            P.smoke(ctx, self.TX + 150, 780, lt, 1 - win(lt, 7.4, 9.5), 3)
        for i, (x, kind) in enumerate(((420, "abuela"), (650, "basico"))):    # la familia canta
            p = Pose(x=x, ground=900, scale=1.6, facing=1, expr="feliz")
            draw_extra(ctx, pose("explicar", p).copy(head=math.sin(lt * 3 + i) * 6), kind)
            if lt > 1.2:
                P.notes(ctx, x + 60, 480, lt, 3, i)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        if 1.0 < lt < 6.9:
            P.bucket(ctx, jj["hand_r"][0], jj["hand_r"][1] + 40, 1.1)
        elif 6.9 <= lt < 7.8:
            x = (jj["hand_l"][0] + jj["hand_r"][0]) / 2
            y = (jj["hand_l"][1] + jj["hand_r"][1]) / 2
            P.bucket(ctx, x, y + 30, 1.1, -60 * ease(win(lt, 6.95, 7.2)), lt < 7.1)
            P.splash(ctx, x - 40, y, self.TX + 150, 760, win(lt, 7.05, 7.6))

    def cam(self, lt):
        sh = 10 * (1 - win(lt, 0, 0.8))
        return 960, 540, 1.0, shake_offset(lt, sh, 3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PUES TODO.", 960, 160, win(lt, 0.15, 0.5) * (lt < 1.2), 110, (1, 0.5, 0.15), 14, -4)
        chip(ctx, "SIEMPRE ALERTA", "un cubo de agua junto al árbol", 60, 60, win(lt, 1.3, 2.0), 700)
        pop_text(ctx, "¡SPLASH!", 1300, 600, win(lt, 7.15, 7.5) * (lt < 8.6), 90, (0.3, 0.7, 1), 12, 6)
        pop_text(ctx, "VILLANCICOS + PLAN DE EVACUACIÓN", 960, 990, win(lt, 8.2, 8.7), 64, GOLD, 10, -2)

    def sfx(self):
        crack = [(0.05 + k * 0.12, S.pop(250 + (k * 71) % 300, 120, 0.05), 0.4) for k in range(7)]
        return crack + [(0.0, S.boom(1.0), 0.8), (1.3, S.pop(), 0.5), (6.45, S.whoosh(0.3), 0.4),
                        (7.1, S.whoosh(0.5, False), 0.7), (7.3, S.glitch_sfx(0.25), 0.3),
                        (8.1, S.pop(800, 1400), 0.6), (8.2, S.pop(), 0.5)]


class Espumillon(Scene):
    """«¿Y el espumillón? ...plata de verdad... hasta que se ennegrecía.»"""
    t0, t1, trans = 26.3, 37.55, "whip_left"
    B = Pose(x=1380, ground=900, scale=1.8)
    ANVIL = 850

    def color(self, lt):
        k = ease(win(lt, 9.7, 10.6))
        return tuple(lerp(a, b, k) for a, b in zip(SILVER, (0.12, 0.12, 0.13)))

    def jager(self, lt):
        expr = "sorprendido" if lt < 8.5 else ("enamorado" if lt < 9.7 else "asco")
        p = self.B.copy(expr=expr, hand_l="puno", hand_r="puno", look_x=-0.3 if lt < 1 else 0.0)
        return hold_both(p, 110, -170 + 20 * math.sin(lt * 2)), ARMS

    def bg(self, ctx, lt):
        F.taller(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.anvil(ctx, self.ANVIL, 900)
        smith = Pose(x=600, ground=900, scale=1.8, facing=1, expr="enfadado")
        strike = abs(math.sin(lt * 4))
        smith = reach(smith, "r", (self.ANVIL - 10, 740 - 160 * strike), bend=-1).copy(hand_r="puno")
        draw_extra(ctx, smith, "herrero")
        x, y, a = P.hand_frame(world_joints(smith), "r")
        P.hammer(ctx, x, y, -30 + 50 * (1 - strike), 1.2)
        if strike < 0.25:
            P.sparks(ctx, self.ANVIL + 20, 740, 1 - strike * 4, 10, int(lt * 4), GOLD, 110)
        for k in range(6):                                # tiras de plata en el yunque
            ctx.move_to(self.ANVIL - 60 + k * 14, 742); ctx.line_to(self.ANVIL - 50 + k * 14, 700)
            ctx.set_source_rgb(*SILVER); ctx.set_line_width(4); ctx.stroke()

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        a, b = jj["hand_l"], jj["hand_r"]
        pts = [a] + [((a[0] * (6 - k) + b[0] * k) / 6, (a[1] * (6 - k) + b[1] * k) / 6 + math.sin(k / 6 * math.pi) * 80)
                     for k in range(1, 6)] + [b]
        P.garland(ctx, pts, self.color(lt), lt, 1 - win(lt, 9.7, 10.2))
        if 8.5 < lt < 9.7:
            P.sparks(ctx, (a[0] + b[0]) / 2, a[1] + 60, win(lt, 8.6, 9.2), 12, 2, (1, 1, 1), 140)

    def ui(self, ctx, lt, jp):
        chip(ctx, "ALEMANIA · SIGLO XVII", "espumillón de plata de verdad", 60, 60, win(lt, 1.2, 1.9), 700)
        pop_text(ctx, "¡PLATA!", 1380, 260, win(lt, 4.5, 4.9) * (lt < 8.5), 90, SILVER, 12, -4)
        pop_text(ctx, "PRECIOSO...", 1380, 260, win(lt, 8.6, 9.0) * (lt < 9.7), 80, GOLD, 10, -4)
        pop_text(ctx, "...Y SE PONÍA NEGRO", 1300, 260, win(lt, 9.75, 10.2), 76, (0.2, 0.2, 0.22), 0, -4)

    def sfx(self):
        return [(0.2 + k * 0.785, S.clink(1800, 0.25), 0.35) for k in range(11)] + \
            [(1.2, S.pop(), 0.5), (4.5, S.clink(3200), 0.5), (8.6, S.riser(0.5), 0.3),
             (9.75, S.pop(400, 200, 0.2), 0.6)]


class Tatarabuela(Scene):
    """«Tu tatarabuela... y tú con el espumillón del chino... purpurina hasta en agosto.»"""
    t0, t1, trans = 37.55, 44.6, "zoom"
    B = Pose(x=1430, ground=900, scale=1.8)

    def jager(self, lt):
        expr = "aburrido" if lt < 4.5 else "asco"
        p = self.B.copy(expr=expr, hand_l="abierta", hand_r="abierta", look_y=-0.6)
        if lt > 5.6:
            p = pose("encogerse", self.B, expr="aburrido")
        return p, ()

    def bg(self, ctx, lt):
        ctx.save(); ctx.rectangle(0, 0, 960, 1080); ctx.clip()
        F.casa_madera(ctx, lt, 0.3)
        ctx.restore()
        ctx.save(); ctx.rectangle(960, 0, 960, 1080); ctx.clip()
        F.salon(ctx, lt, 0)
        ctx.restore()

    def mid(self, ctx, lt, jp):
        ctx.save(); ctx.rectangle(0, 0, 960, 1080); ctx.clip()
        P.candle_tree(ctx, 600, 900, lt, 0, 7, tinsel=SILVER)
        ab = Pose(x=300, ground=900, scale=1.7, facing=1, expr="feliz")
        draw_extra(ctx, reach(ab, "r", (470 + math.sin(lt * 2) * 30, 640)), "abuela")
        ctx.set_source_rgba(0.55, 0.40, 0.20, 0.25); ctx.paint()
        ctx.restore()
        ctx.move_to(960, 0); ctx.line_to(960, 1080)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(12); ctx.stroke()
        if lt > 4.5:                                      # calendario de agosto
            k = back(win(lt, 4.5, 5.0))
            ctx.save(); ctx.translate(1760, 330); ctx.scale(k, k)
            ctx.rectangle(-110, -130, 220, 260); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
            ctx.rectangle(-110, -130, 220, 70); ctx.set_source_rgb(*RED); ctx.fill()
            text_center(ctx, "AGOSTO", 0, -95, 40, (1, 1, 1), "Inter Display")
            text_center(ctx, "15", 0, 40, 110, (0.1, 0.1, 0.11), "Inter Display")
            ctx.restore()

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)                             # espumillón barato colgando del cuello
        n = jj["neck"]
        pts = [(n[0] - 90, n[1] + 10), (n[0] - 40, n[1] + 120), (n[0] + 40, n[1] + 120), (n[0] + 90, n[1] + 10)]
        P.garland(ctx, pts, (0.85, 0.3, 0.8), lt, 0.5)
        ctx.save(); ctx.rectangle(960, 0, 960, 1080); ctx.clip()
        P.glitter(ctx, n[0], n[1] + 40, lt, 70, 260)
        P.glitter(ctx, 1440, 0, lt * 0.7, 60, 500, 9)
        ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TATARABUELA", 480, 120, win(lt, 0.1, 0.5), 72, (1, 0.92, 0.75), 10, -3)
        pop_text(ctx, "TÚ", 1440, 120, win(lt, 2.4, 2.8), 90, (1, 1, 1), 10, 3)
        pop_text(ctx, "PURPURINA HASTA EN AGOSTO", 1440, 980, win(lt, 4.6, 5.0), 56, (0.95, 0.3, 0.8), 10, -2)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (2.4, S.pop(), 0.5), (4.5, S.pop(900, 1500), 0.6)] + \
            [(2.6 + k * 0.3, S.clink(4000 + k * 120, 0.15), 0.12) for k in range(14)]


class Luces(Scene):
    """«Las primeras luces eléctricas... 1882... socio de Thomas Edison... carísimas.»"""
    t0, t1, trans = 44.6, 55.55, "whip"
    TX = 1050
    B = Pose(x=1480, ground=900, scale=1.8)
    SW = (1680, 560)

    def bulbs(self, lt):
        return ease(win(lt, 3.05, 3.5))

    def jager(self, lt):
        if 2.5 < lt < 3.3:                                # le da al interruptor
            on = lt > 3.0
            return reach(self.B.copy(expr="picaro", hand_r="dedo", look_x=1), "r",
                         (self.SW[0], self.SW[1] - (15 if on else -15))), ARM_R
        if lt < 6.7:
            return pose("sorpresa" if lt > 3.3 else "explicar", self.B,
                        expr="estrella" if lt > 3.3 else "hablando"), ()
        return pose("encogerse", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.5 - 0.35 * self.bulbs(lt), wallpaper=True)
        P.switch(ctx, *self.SW, lt > 3.0, 1.0)

    def mid(self, ctx, lt, jp):
        glow(ctx, self.TX, 560, 560, (1, 0.9, 0.6), 0.35 * self.bulbs(lt))
        P.candle_tree(ctx, self.TX, 900, lt, 0, 0, bulbs=self.bulbs(lt))
        inv = Pose(x=560, ground=900, scale=1.75, facing=1, expr="feliz")
        inv = reach(inv, "r", (760, 760))
        draw_extra(ctx, inv, "inventor")
        hx, hy = world_joints(inv)["hand_r"]
        ctx.move_to(hx, hy); ctx.curve_to(hx + 100, 900, 900, 900, self.TX - 60, 860)
        ctx.set_source_rgb(0.15, 0.15, 0.16); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(self.SW[0], self.SW[1] + 50); ctx.curve_to(self.SW[0], 860, 1300, 880, self.TX + 60, 860)
        ctx.stroke()

    def front(self, ctx, lt, jp):
        P.sparks(ctx, self.TX, 500, win(lt, 3.05, 3.6), 16, 5, GOLD, 260)

    def ui(self, ctx, lt, jp):
        chip(ctx, "1882 · SOCIO DE EDISON", "las primeras luces eléctricas", 60, 60, win(lt, 0.2, 0.9), 700)
        pop_text(ctx, "¡LUZ!", 1050, 170, win(lt, 3.1, 3.5) * (lt < 6.7), 120, GOLD, 12, -6)
        P.price_tag(ctx, 1050, 200, win(lt, 6.75, 7.3))
        pop_text(ctx, "DÉCADAS HASTA SER NORMALES", 960, 990, win(lt, 7.0, 7.5), 60, (1, 1, 1), 10, -2)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (3.0, S.tick(), 1.0), (3.05, S.riser(0.4), 0.4),
                (3.1, S.clink(2600), 0.5), (6.75, S.coins(5), 0.6), (6.8, S.stamp_hit(), 0.7)]


class AIslandia(Scene):
    """«Hasta aquí todo majo. Nos vamos a Islandia... allí la Navidad te come.»"""
    t0, t1, trans = 55.55, 65.0, "whip"
    B = Pose(x=700, ground=900, scale=1.9)
    tr = Trayecto([(0.0, -150), (2.1, 700)])

    def jager(self, lt):
        if lt < 2.1:
            p = self.tr.pose(lt, self.B.copy(expr="feliz", hand_r="puno"))
        elif lt < 4.4:
            p = self.B.copy(expr="feliz", hand_r="puno", look_x=0.6)
        elif lt < 6.5:
            p = self.B.copy(expr="asustado", hand_r="puno", look_x=1.0)
        else:
            p = pose("miedo", self.B, expr="flipando", look_x=1.0)
            return p.copy(hip_lift=hop(lt, 6.5, 40)), ()
        jj = world_joints(p)
        return reach(p, "r", (jj["hip"][0] + 60, jj["hip"][1] + 10)), ARM_R

    def bg(self, ctx, lt):
        F.noche_renos(ctx, lt)
        eyes = win(lt, 4.4, 4.8)
        if eyes > 0:
            F.yule_cat(ctx, 1380, 900 + 120 * (1 - ease_out(win(lt, 4.3, 5.2))), 0.9, eyes, lt, 0, -0.6)
        k = back(win(lt, 2.4, 2.9))                       # señal «Islandia»
        ctx.save(); ctx.translate(1100, 900); ctx.scale(k, k)
        ctx.rectangle(-8, -300, 16, 300); ctx.set_source_rgb(0.4, 0.25, 0.12); ctx.fill()
        ctx.move_to(-130, -300); ctx.line_to(130, -300); ctx.line_to(170, -250); ctx.line_to(130, -200)
        ctx.line_to(-130, -200); ctx.close_path()
        ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
        text_center(ctx, "ISLANDIA", 0, -250, 44, (0.1, 0.1, 0.11), "Inter Display")
        ctx.restore()

    def front(self, ctx, lt, jp):
        x, y, a = P.hand_frame(world_joints(jp), "r")
        if lt < 6.5:
            P.suitcase(ctx, x - 70, y, 1.1)
        else:
            u = win(lt, 6.5, 7.0)
            P.suitcase(ctx, 700 - 70, lerp(y, 800, u), 1.1)

    def fg(self, ctx, lt):
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TODO MÁS O MENOS MAJO", 960, 160, win(lt, 0.3, 0.7) * (lt < 2.4), 72, (1, 1, 1), 10, -3)
        pop_text(ctx, "NO ES MONA", 1500, 160, win(lt, 4.45, 4.8) * (lt < 6.4), 84, GOLD, 10, 4)
        P.cat_jaws(ctx, win(lt, 6.55, 7.4))
        if lt > 7.4:
            ctx.set_source_rgb(0.04, 0.03, 0.05); ctx.paint()
            pop_text(ctx, "TE COME", 960, 540, win(lt, 7.45, 7.8), 140, RED, 0, -4)

    def sfx(self):
        return [(0.3, S.pop(), 0.5), (2.4, S.pop(800, 1400), 0.6), (4.4, S.cat_growl(1.2), 0.8),
                (4.4, S.drone(4.5, 44), 1.0), (6.55, S.whoosh(0.5), 0.6), (7.35, S.boom(1.4), 1.0),
                (7.4, S.stamp_hit(), 0.9)]


SCENES = [Titulo(), Velas(), Incendios(), Espumillon(), Tatarabuela(), Luces(), AIslandia()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
