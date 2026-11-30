"""Bloque nº 7 · Islandia: el gato que te devora (77 s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, Trayecto, mix_pose, pose, reach, walk, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b07.mp3"
OUT = "salida/bloque07.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
NIGHT = (0.04, 0.06, 0.22, 0.20)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def night_tint(ctx):
    ctx.set_source_rgba(*NIGHT)
    ctx.paint()


# -----------------------------------------------------------------------------
class Titulo(Scene):
    t0, t1, trans = 0.0, 3.85, "open"
    B = Pose(x=520, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("miedo" if lt > 2.2 else "senalar", self.B, look_x=1.0,
                    expr="asustado" if lt > 2.2 else "picaro"), ()

    def bg(self, ctx, lt):
        F.islandia(ctx, lt, 1.0, win(lt, 2.2, 2.5), 0, 1.0, -0.5)

    def fg(self, ctx, lt):
        night_tint(ctx)
        F.islandia_fg(ctx, lt)

    def cam(self, lt):
        return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 7", 960, 170, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
        pop_text(ctx, "ISLANDIA:", 1300, 300, win(lt, 1.2, 1.6), 76, (1, 1, 1), 10, -2)
        pop_text(ctx, "EL GATO QUE TE DEVORA", 1250, 990, win(lt, 2.2, 2.7), 84, RED, 12, -3)

    def sfx(self):
        return [(0.05, S.boom(), 0.9), (1.2, S.pop(), 0.6), (2.2, S.cat_growl(), 0.8)]


class Libro(Scene):
    """«En el folclore islandés existe el Jólakötturinn, el Gato de Navidad.»"""
    t0, t1, trans = 3.85, 7.45, "whip"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="hablando", hand_r="dedo", look_x=0.8)
        return reach(p, "r", (1000, 520)), ARM_R

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        def page(c, px, py):
            F.yule_cat(c, px, py + 60, 0.35, 1.0, lt)
        P.old_book(ctx, 1250, 520, 1.25 * back(win(lt, 0.1, 0.5)), ease(win(lt, 0.4, 0.9)), page)

    def ui(self, ctx, lt, jp):
        chip(ctx, "FOLCLORE ISLANDÉS", "Jólakötturinn · el Gato de Navidad", 60, 60, win(lt, 0.3, 1.0), 720)

    def sfx(self):
        return [(0.1, S.whoosh(0.4, False), 0.5), (0.5, S.pop(400, 900), 0.5)]


class Ronda(Scene):
    """«Un gato gigantesco que ronda por la nieve en Nochebuena.»"""
    t0, t1, trans = 7.45, 12.3, "zoom"
    B = Pose(x=1080, ground=900, scale=1.6)
    tr = Trayecto([(0.0, 2500), (4.8, 250)])

    def cx(self, lt):
        return self.tr.at(lt, 1.0)[0]

    def jager(self, lt):
        p = pose("agachado", self.B, expr="asustado", look_x=max(-1, min(1, (self.cx(lt) - 1080) / 500)))
        return p, ()

    def bg(self, ctx, lt):
        F.aldea_nevada(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.cat_body(ctx, self.cx(lt), 905, 0.75, lt * 0.5, -1, 1.0, lt)

    def fg(self, ctx, lt):
        night_tint(ctx)
        F.islandia_fg(ctx, lt)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 3 * abs(math.sin(lt * 3.2)), 2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NOCHEBUENA", 960, 150, win(lt, 2.0, 2.4), 80, GOLD, 10, -3)

    def sfx(self):
        steps = [(0.3 + k * 0.62, S.boom(0.5), 0.35) for k in range(7)]
        return steps + [(0.2, S.drone(4.6, 41), 1.0), (2.0, S.pop(), 0.4)]


class Come(Scene):
    """«¿Y qué hace? Se come a la gente que no ha recibido ropa nueva...»"""
    t0, t1, trans = 12.3, 17.2, "whip"
    B = Pose(x=600, ground=900, scale=1.9)
    VX = 1300

    def lift(self, lt):
        return ease(win(lt, 1.85, 2.6)) * 1200

    def jager(self, lt):
        if lt < 1.1:
            return pose("pensando", self.B, expr="pensativo"), ()
        if lt < 1.8:
            return pose("senalar", self.B, expr="hablando"), ()
        return pose("miedo", self.B, look_x=1, look_y=-0.6).copy(hip_lift=hop(lt, 1.85, 40)), ()

    def bg(self, ctx, lt):
        F.aldea_nevada(ctx, lt)

    def mid(self, ctx, lt, jp):
        shiver = math.sin(lt * 40) * 3 if lt < 1.8 else 0
        v = Pose(x=self.VX + shiver, ground=900, scale=1.8, expr="asustado" if lt > 1.5 else "triste")
        v = pose("miedo" if lt > 1.5 else "triste", v).copy(hip_lift=self.lift(lt))
        draw_extra(ctx, v, "harapos")
        py = lerp(-300, 900 - 520, ease_out(win(lt, 1.4, 1.85))) - self.lift(lt)
        if lt > 1.4:
            P.paw(ctx, self.VX, py, 0.9)

    def fg(self, ctx, lt):
        night_tint(ctx)
        F.islandia_fg(ctx, lt)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 10 * win(lt, 1.8, 1.9) * (1 - win(lt, 1.9, 2.4)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y QUÉ HACE?", 600, 180, win(lt, 0.1, 0.5) * (lt < 1.2), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "¡ÑAM!", 1300, 260, win(lt, 1.85, 2.2), 130, GOLD, 12, 6)
        pop_text(ctx, "SIN ROPA NUEVA = CENA", 960, 990, win(lt, 2.8, 3.2), 72, RED, 10, -2)

    def sfx(self):
        return [(0.1, S.pop(), 0.5), (1.4, S.whoosh(0.4, False), 0.6), (1.85, S.boom(), 0.9),
                (1.9, S.cat_growl(0.8), 0.6), (2.8, S.stamp_hit(), 0.7)]


class Calcetines(Scene):
    """«Así, sin más. ¿No has estrenado calcetines? A la tripa del gato.»"""
    t0, t1, trans = 17.2, 21.45, "whip_left"
    B = Pose(x=760, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 1.3:
            return pose("encogerse", self.B, expr="picaro"), ()
        if lt < 2.9:                                    # levanta el pie y enseña el calcetín
            return self.B.copy(expr="sorprendido", leg_r_up=75, leg_r_lo=-95, arm_l_up=-60, arm_l_lo=-40,
                               arm_r_up=70, arm_r_lo=40, look_y=0.8), ()
        p = self.B.copy(expr="asustado", hand_r="dedo", look_x=1)
        return reach(p, "r", (1350, 560)), ARM_R

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)

    def mid(self, ctx, lt, jp):
        if lt > 2.9:
            P.cat_body(ctx, lerp(2200, 1450, ease_out(win(lt, 2.9, 3.3))), 905, 0.72, 0, -1, 1.0, lt, 1.0)

    def cam(self, lt):
        if 1.3 < lt < 2.95:
            k = ease(win(lt, 1.3, 1.6))
            return lerp(960, 900, k), lerp(540, 760, k), lerp(1.0, 1.9, k), (0, 0)
        return 960, 540, 1.0, (0, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ASÍ, SIN MÁS", 960, 160, win(lt, 0.05, 0.4) * (lt < 1.3), 80, (1, 1, 1), 10, -3)
        pop_text(ctx, "¿CALCETINES NUEVOS?", 960, 160, win(lt, 1.4, 1.8) * (lt < 2.9), 84, GOLD, 12, -3)
        pop_text(ctx, "A LA TRIPA", 1450, 140, win(lt, 3.0, 3.4), 100, RED, 12, 5)

    def sfx(self):
        return [(0.05, S.pop(), 0.5), (1.3, S.whoosh(0.3), 0.5), (1.4, S.pop(700, 1400), 0.6),
                (2.9, S.whoosh(0.4, False), 0.6), (3.0, S.glitch_sfx(0.3), 0.5)]


class Estrenado(Scene):
    """«Tranquilos, yo voy estrenado.»"""
    t0, t1, trans = 21.45, 23.45, "glitch"
    B = Pose(x=820, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("chulo", self.B), ()

    def bg(self, ctx, lt):
        F.plato_influencer(ctx, lt)

    def front(self, ctx, lt, jp):
        n = world_joints(jp)["neck"]
        ctx.move_to(n[0] + 30, n[1] + 40); ctx.line_to(n[0] + 70, n[1] + 90)
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke()
        ctx.save(); ctx.translate(n[0] + 85, n[1] + 115); ctx.rotate(0.3 + math.sin(lt * 3) * 0.1)
        ctx.rectangle(-40, -22, 80, 44); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke()
        text_center(ctx, "NUEVO", 0, 0, 22, RED, "Inter Display")
        ctx.restore()
        for k in range(6):
            a = lt * 2 + k
            glow(ctx, 820 + math.cos(a) * 260, 500 + math.sin(a) * 280, 18, (1, 1, 1), 0.8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "100 % ESTRENADO", 1400, 300, win(lt, 0.2, 0.6), 84, GOLD, 12, -4)

    def sfx(self):
        return [(0.2, S.pop(900, 1800), 0.6), (0.3, S.clink(3000), 0.4)]


class Lana(Scene):
    """«Se usaba para que terminaran de procesar la lana... Los que no... gatito.»"""
    t0, t1, trans = 23.45, 34.3, "whip"
    B = Pose(x=1680, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.0:
            return pose("explicar" if lt < 6.8 else "presentar", self.B,
                        expr="hablando", look_x=-0.7), ()
        return pose("senalar_izq", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.35)

    def mid(self, ctx, lt, jp):
        P.sheep(ctx, 230, 900, 1.2, lt, ease(win(lt, 1.0, 5.0)))
        done = lt > 6.8
        w1 = Pose(x=560, ground=900, scale=1.7, facing=1, expr="feliz" if done else "neutral")
        P.spinning_wheel(ctx, 780, 900, lt, 1.0 if not done else 0.2)
        w1 = reach(w1, "r", (740 + math.sin(lt * 6) * 20, 650)) if not done else pose("celebrar", w1)
        draw_extra(ctx, w1, "jersey" if done else "basico")
        P.progress_bar(ctx, 600, 330, 260, ease(win(lt, 0.8, 6.5)), "" if not done else "¡HECHO!")
        if done:
            P.sparks(ctx, 560, 600, win(lt, 6.8, 7.4), 12, 1, GOLD, 160)
        gone = ease(win(lt, 10.05, 10.4))
        if gone < 1:                                    # el vago duerme... hasta que llega el gatito
            w2 = Pose(x=1220 + gone * 900, ground=900, scale=1.7, expr="dormido", head=18, torso=4)
            draw_extra(ctx, w2, "harapos")
            P.progress_bar(ctx, 1220, 330, 260, 0.3)
            for k in range(3):
                u = (lt * 0.5 + k / 3) % 1
                text_center(ctx, "z", 1290 + u * 50, 400 - u * 100, 30 + 20 * u, (0.1, 0.1, 0.11), "Inter Display",
                            alpha=1 - u)
        if 9.9 < lt < 10.8:
            P.paw(ctx, lerp(1900, 1000, ease_out(win(lt, 9.9, 10.1))) + 900 * win(lt, 10.4, 10.8), 620, 0.8)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 9 * win(lt, 10.05, 10.1) * (1 - win(lt, 10.1, 10.5)))

    def ui(self, ctx, lt, jp):
        chip(ctx, "TIENE SU LÓGICA", "terminar la lana antes de las fiestas", 60, 60, win(lt, 0.2, 0.9), 700)
        pop_text(ctx, "¡ROPA NUEVA!", 560, 230, win(lt, 6.85, 7.3), 70, GOLD, 10, -4)
        pop_text(ctx, "LOS QUE NO...", 1220, 230, win(lt, 9.0, 9.4) * (lt < 10.0), 70, (1, 1, 1), 10, 4)
        pop_text(ctx, "GATITO.", 1220, 230, win(lt, 10.1, 10.4), 100, RED, 12, -4)

    def sfx(self):
        return [(0.2, S.pop(), 0.5), (6.8, S.riser(0.4), 0.4), (6.9, S.clink(2900), 0.6),
                (9.9, S.whoosh(0.4), 0.7), (10.1, S.boom(0.8), 0.8), (10.1, S.cat_growl(0.6), 0.6)]


class KPI(Scene):
    """«Es el método de productividad más agresivo de la historia de la humanidad.»"""
    t0, t1, trans = 34.3, 38.2, "whip"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="hablando", hand_r="dedo", look_x=0.8)
        k = ease(win(lt, 0.3, 3.0))
        return reach(p, "r", (lerp(1000, 1450, k), lerp(620, 380, k))), ARM_R

    def bg(self, ctx, lt):
        F.galeria(ctx, lt)
        P.chart(ctx, 1250, 470, ease(win(lt, 0.3, 3.0)), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL MÉTODO MÁS AGRESIVO", 1250, 980, win(lt, 0.5, 0.9), 72, RED, 10, -2)

    def sfx(self):
        return [(0.3 + k * 0.5, S.pop(600 + k * 150, 900 + k * 150, 0.05), 0.4) for k in range(6)] + \
            [(3.0, S.cat_growl(0.6), 0.5)]


class Gryla(Scene):
    """«Pero el gato es solo la mascota. La jefa es su dueña: Grýla...»"""
    t0, t1, trans = 38.2, 48.75, "zoom"
    B = Pose(x=1200, ground=900, scale=1.8)
    tr = Trayecto([(3.8, -400), (6.6, 430)])

    def gryla(self, lt):
        base = Pose(x=430, ground=900, scale=2.15, facing=1, expr="enfadado")
        x, moving, f, ph, u = self.tr.at(lt, base.scale)
        if moving:
            return walk(base.copy(x=x), ph, 1).copy(expr="enfadado")
        if lt > 7.2:                                     # remueve el caldero
            return reach(base, "r", (870 + math.sin(lt * 3) * 60, 650), bend=-1)
        return base.copy(x=x)

    def jager(self, lt):
        if lt < 3.6:                                      # acaricia la pata del gato
            p = self.B.copy(expr="nervioso", hand_r="abierta", look_x=1, look_y=-0.6)
            return reach(p, "r", (1380, 700 + math.sin(lt * 6) * 25)), ARM_R
        return pose("miedo", self.B, look_x=-1).copy(hip_lift=hop(lt, 3.9, 40)), ()

    def bg(self, ctx, lt):
        F.islandia(ctx, lt, 0, 0)

    def mid(self, ctx, lt, jp):
        P.cat_body(ctx, 1500, 905, 0.6, 0, -1, 1.0, lt)
        ctx.arc(1500 - 320 * 0.6, 905 - 470 * 0.6, 55, 0.2, math.pi - 0.2)     # collar y chapa
        ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.set_line_width(12); ctx.stroke()
        ctx.arc(1500 - 320 * 0.6, 905 - 470 * 0.6 + 60, 22, 0, 2 * math.pi)
        ctx.set_source_rgb(0.98, 0.8, 0.25); ctx.fill()
        if lt > 3.8:
            P.cauldron(ctx, 880, 905, lt, 0.9 * back(win(lt, 6.4, 6.9)) if lt > 6.4 else 0.001)
            g = self.gryla(lt)
            draw_extra(ctx, g, "ogresa")
            if lt < 7.2:                                  # saco con niños
                x, y = world_joints(g)["hand_l"]
                ctx.arc(x - 60, y + 80, 85, 0, 2 * math.pi)
                ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(4); ctx.stroke()
                for k in range(3):
                    hx = x - 110 + k * 50
                    ctx.arc(hx, y + 5 + math.sin(lt * 6 + k) * 6, 20, 0, 2 * math.pi)
                    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
                    ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke()

    def fg(self, ctx, lt):
        night_tint(ctx)
        F.islandia_fg(ctx, lt)

    def cam(self, lt):
        steps = sum(win(lt, 3.9 + k * 0.7, 3.95 + k * 0.7) * (1 - win(lt, 3.95 + k * 0.7, 4.3 + k * 0.7)) for k in range(4))
        return 960, 540, 1.0, shake_offset(lt, 6 * steps, 6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MASCOTA", 1500, 250, win(lt, 0.8, 1.2) * (lt < 3.6), 80, GOLD, 10, 4)
        chip(ctx, "GRÝLA", "la ogresa dueña del gato", 60, 60, win(lt, 4.4, 5.1))
        pop_text(ctx, "NIÑOS MALOS AL CALDERO", 900, 990, win(lt, 7.6, 8.0), 70, (0.5, 1, 0.5), 10, -2)

    def sfx(self):
        steps = [(3.9 + k * 0.7, S.boom(0.6), 0.5) for k in range(4)]
        return steps + [(0.8, S.pop(), 0.5), (4.4, S.pop(), 0.5), (6.4, S.pop(300, 600, 0.15), 0.6),
                        (7.6, S.pop(), 0.4)] + [(7.0 + k * 0.33, S.pop(200, 120, 0.05), 0.25) for k in range(10)]


GAGS = [(4.6, 330, "UNO ROBA SALCHICHAS"), (6.1, 760, "OTRO LAME CUCHARAS"),
        (7.7, 1190, "OTRO OLISQUEA PUERTAS"), (9.4, 1620, "OTRO SE COME LAS VELAS")]


class Duendes(Scene):
    """«Y sus hijos son trece duendes... salchichas, cucharas, puertas, velas.»"""
    t0, t1, trans = 48.75, 59.9, "whip"
    B = Pose(x=960, ground=980, scale=1.45)

    def active(self, lt):
        a = None
        for k, (t, x, _) in enumerate(GAGS):
            if lt >= t:
                a = k
        return a

    def jager(self, lt):
        a = self.active(lt)
        if a is None:
            return pose("explicar", self.B, expr="hablando", look_x=-0.8), ()
        x = GAGS[a][1]
        return pose("flipando" if a % 2 else "senalar" if x > 960 else "senalar_izq", self.B,
                    look_x=max(-1, min(1, (x - 960) / 500))), ()

    def bg(self, ctx, lt):
        F.casa_madera(ctx, lt, 0.4)
        P.door(ctx, 1300, 900, 0.3)

    def mid(self, ctx, lt, jp):
        if lt < 4.45:                                    # desfile de los 13
            for k in range(13):
                ph = lt * 1.2 + k * 0.3
                x = -200 + (lt * 520) - k * 150
                if -150 < x < 2050:
                    d = walk(Pose(x=x, ground=900, scale=1.0, expr="picaro"), ph, 1)
                    draw_extra(ctx, d, "duende")
            return
        a = self.active(lt)
        for k, (t, x, _) in enumerate(GAGS):
            on = k == a
            if on:
                F.spotlight(ctx, x, -20, x, 900, 170, 0.18)
            d = Pose(x=x, ground=900, scale=1.15, facing=1 if k != 2 else 1, expr="picaro")
            if k == 0:                                   # salchichas
                d = pose("celebrar" if on else "reposo", d).copy(hip_lift=hop(lt % 0.5, 0, 25, 0.5) if on else 0)
                draw_extra(ctx, d, "duende")
                j = world_joints(d)
                P.sausages(ctx, [(j["hand_r"][0] + 10 + i * 6, j["hand_r"][1] + 22 + i * 26) for i in range(5)])
            elif k == 1:                                 # cuchara
                d = reach(d, "r", (x + 40, 900 - 230 + math.sin(lt * 10) * 10))
                draw_extra(ctx, d, "duende")
                hx, hy = world_joints(d)["hand_r"]
                P.spoon(ctx, hx, hy, -150, 1.0)
            elif k == 2:                                 # olisquea la puerta
                d = d.copy(x=x - 20, torso=14 if on else 6, head=10)
                draw_extra(ctx, d, "duende")
                if on:
                    for i in range(3):
                        u = (lt * 1.5 + i / 3) % 1
                        ctx.move_to(x + 60 + u * 60, 900 - 230 - i * 14)
                        ctx.curve_to(x + 80 + u * 60, 900 - 250 - i * 14, x + 100 + u * 60, 900 - 210 - i * 14,
                                     x + 120 + u * 60, 900 - 230 - i * 14)
                        ctx.set_source_rgba(0.2, 0.6, 0.2, 1 - u); ctx.set_line_width(4); ctx.stroke()
            else:                                        # se come una vela
                d = reach(d, "r", (x + 20, 900 - 210))
                draw_extra(ctx, d, "duende")
                hx, hy = world_joints(d)["hand_r"]
                bite = 1 - 0.5 * win(lt, 9.6, 10.6)
                ctx.rectangle(hx - 7, hy - 40 * bite, 14, 40 * bite)
                ctx.set_source_rgb(0.98, 0.96, 0.85); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(2); ctx.stroke()
                if lt < 9.6:
                    P.flame(ctx, hx, hy - 40, 22, lt, 2)

    def ui(self, ctx, lt, jp):
        if lt < 4.45:
            n = min(13, int(lt / 4.2 * 13) + 1)
            pop_text(ctx, f"{n} DUENDES", 960, 160, win(lt, 0.1, 0.5), 96, GOLD, 12, -3)
        a = self.active(lt)
        if a is not None:
            t, x, s = GAGS[a]
            pop_text(ctx, s, 960, 160, win(lt, t, t + 0.3), 76, (1, 1, 1), 10, -3)

    def sfx(self):
        march = [(0.1 + k * 0.32, S.tick(), 0.4) for k in range(13)]
        return march + [(t, S.pop(), 0.6) for t, *_ in GAGS] + [(9.6, S.pop(300, 150, 0.1), 0.5)]


class Decreto(Scene):
    """«...en 1746 hubo un decreto... Imagínate el nivel del trauma...»"""
    t0, t1, trans = 59.9, 72.45, "whip_left"
    B = Pose(x=820, ground=900, scale=1.8)
    STAMP = (1250, 470)

    def jager(self, lt):
        if 5.4 < lt < 6.6:                                # estampa el sello
            k = math.sin(math.pi * win(lt, 5.6, 6.3))
            p = self.B.copy(x=1000, expr="enfadado", hand_r="puno", look_x=1)
            return reach(p, "r", (self.STAMP[0], self.STAMP[1] - 120 + 120 * k)), ARM_R
        if lt < 8.8:
            return pose("explicar", self.B.copy(x=1000 if lt > 5.0 else 820), expr="hablando"), ()
        return pose("facepalm", self.B.copy(x=1000)), ()

    def bg(self, ctx, lt):
        F.estudio_1863(ctx, lt)
        F.scroll(ctx, 1250, 110, win(lt, 0.5, 1.5), lt,
                 [("Queda prohibido asustar", 34, (0.1, 0.1, 0.11)), ("a los niños", 34, (0.1, 0.1, 0.11)),
                  ("con los trece duendes", 34, (0.1, 0.1, 0.11)), ("Islandia, 1746", 26, (0.35, 0.3, 0.25))],
                 "DECRETO", 560, 380)
        if lt > 6.0:
            stamp(ctx, "OFICIAL", 1400, 420, win(lt, 6.0, 6.4), 60, RED, -12)

    def mid(self, ctx, lt, jp):
        parent = Pose(x=330, ground=900, scale=1.7, facing=1, expr="enfadado")
        draw_extra(ctx, pose("jarras", parent), "basico")
        kid = Pose(x=470, ground=900, scale=1.0, facing=-1, expr="asustado")
        draw_extra(ctx, pose("miedo", kid).copy(hip_lift=abs(math.sin(lt * 20)) * 3), "basico")

    def front(self, ctx, lt, jp):
        if 5.0 < lt < 6.8:
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.rubber_stamp(ctx, x, y - 10, 1.2)

    def fg(self, ctx, lt):
        ctx.set_source_rgba(0.55, 0.40, 0.20, 0.08)
        ctx.paint()

    def ui(self, ctx, lt, jp):
        chip(ctx, "SEGÚN CUENTAN", "un decreto de 1746", 60, 60, win(lt, 0.3, 1.0))
        if lt > 8.8:
            P.gauge(ctx, 1450, 860, ease(win(lt, 8.9, 10.5)))
            pop_text(ctx, "¡INTERVINO EL ESTADO!", 1250, 640, win(lt, 10.6, 11.0), 76, GOLD, 12, -3)

    def sfx(self):
        return [(0.5, S.whoosh(0.5, False), 0.5), (6.0, S.stamp_hit(), 1.0), (6.05, S.boom(0.6), 0.5),
                (8.9, S.riser(1.6), 0.5), (10.6, S.pop(), 0.6)]


class Alpes(Scene):
    """«Y si esto te parece turbio, espera a conocer a su primo de los Alpes.»"""
    t0, t1, trans = 72.45, 77.2, "flash"
    B = Pose(x=1000, ground=960, scale=1.6)
    tr = Trayecto([(1.8, 1000), (3.6, 560)])

    def jager(self, lt):
        x, moving, *_ = self.tr.at(lt, self.B.scale)
        if moving:
            return self.tr.pose(lt, self.B.copy(expr="asustado")), ()
        if lt < 1.8:
            return pose("senalar_arriba", self.B, expr="picaro"), ()
        return pose("miedo", self.B.copy(x=x), look_x=1), ()

    def bg(self, ctx, lt):
        F.alpes(ctx, lt, win(lt, 1.5, 3.5))
        P.horns(ctx, 960, lerp(900, 380, ease_out(win(lt, 1.2, 3.0))), 1.4, lt)
        F._mountains(ctx, 960, [(0, 900), (400, 620), (760, 780), (1100, 560), (1500, 800), (1920, 640)],
                     (0.06, 0.06, 0.12), snow=False)

    def front(self, ctx, lt, jp):
        if lt > 2.0:
            P.chains(ctx, -50, 1000, 1970, 1000, lt, 18)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SU PRIMO DE LOS ALPES...", 960, 160, win(lt, 2.3, 2.8), 80, RED, 12, -3)
        vignette(ctx, 1920, 1080, 0.3 + 0.6 * win(lt, 3.0, 4.4))
        if lt > 4.3:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.3, 4.7)); ctx.paint()

    def sfx(self):
        rattle = [(2.0 + k * 0.18, S.clink(900 + (k % 3) * 200, 0.2), 0.3) for k in range(12)]
        return rattle + [(1.2, S.drone(3.6, 38), 1.0), (2.3, S.boom(1.2), 0.8)]


SCENES = [Titulo(), Libro(), Ronda(), Come(), Calcetines(), Estrenado(), Lana(), KPI(), Gryla(),
          Duendes(), Decreto(), Alpes()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
