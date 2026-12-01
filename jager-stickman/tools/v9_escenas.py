"""Vídeo 9 · ¿Qué pasaría si no durmieras en 7 días? (serie «¿Qué pasaría si…?», cap. 1)

Uso: python3 tools/v9_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import kid  # noqa: E402
from v4_comun import ARM_R, S, Scene, check, main  # noqa: E402
from jager import Pose, draw_jager, pose, reach, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3, v4 as V4, v9 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)

M.MUSIC = "lofi_insomnio"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
CYAN = (0.5, 0.85, 1.0)


def hud(ctx, lt, day, hour, hrs, batt, batt_to=None, t0=0.0, t1=0.6):
    V.day_chip(ctx, 230, 80, day, hour, hrs)
    v = batt if batt_to is None else lerp(batt, batt_to, win(lt, t0, t1))
    V.battery(ctx, 110, 990, 380, v)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=36, col=(0.96, 0.95, 0.98)):
    if u <= 0:
        return
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -w / 2, -h / 2, w, h, 22); ctx.set_source_rgb(*col); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if icon:
        ctx.save(); ctx.translate(0, -24); icon(ctx); ctx.restore()
    text_center(ctx, text, 0, h / 2 - 26, size, INK, "Inter Display", outline=0)
    ctx.restore()


def ban(ctx, x, y, r, u):
    v3.ban_sign(ctx, x, y, r, u)


def lying(ctx, x, y, s=1.4, expr="dormido", lt=0.0):
    """Jager tumbado en la cama (cabeza a la izquierda)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-math.pi / 2)
    jp = pose("reposo", Pose(x=0, ground=0, scale=s), expr=expr)
    jp = jp.copy(hip_lift=3 * math.sin(lt * 1.5))
    draw_jager(ctx, jp)
    ctx.restore()


def blanket(ctx, x0=1240, x1=1700, y=700):
    rounded(ctx, x0, y, x1 - x0, 110, 30); ctx.set_source_rgb(0.35, 0.50, 0.85); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def big_battery(ctx, x, y, u, lt, scale=1.0, charging=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    w = 700
    col = (0.9, 0.2, 0.2) if u < 0.25 else ((1.0, 0.75, 0.2) if u < 0.5 else (0.35, 0.85, 0.45))
    blink = 1 if u >= 0.25 or math.sin(lt * 10) > -0.3 else 0.3
    rounded(ctx, -w / 2, -150, w, 300, 40); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
    rounded(ctx, -w / 2, -150, w, 300, 40); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(14); ctx.stroke()
    rounded(ctx, w / 2 + 6, -60, 40, 120, 12); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if u > 0:
        rounded(ctx, -w / 2 + 24, -126, (w - 48) * u, 252, 26); ctx.set_source_rgba(*col, blink); ctx.fill()
    text_center(ctx, f"{int(round(u * 100))} %", 0, 40, 130, WHITE, "Inter Display", outline=12)
    if charging:
        ctx.move_to(-20, -200); ctx.line_to(-60, -120); ctx.line_to(-10, -120); ctx.line_to(-40, -50); ctx.line_to(40, -150)
        ctx.line_to(-5, -150); ctx.line_to(20, -200); ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def tired(ctx, jp, level):
    V.ojeras(ctx, jp, level)


# =============================================================================
# GANCHO (40.2 s)
# =============================================================================
class A_Despertador(Scene):
    """Lunes, 7:00. Suena el despertador. Decisión seria: no vas a volver a dormir."""
    t0, t1, trans = 0.0, 8.3, "open"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.6:
            return pose("bostezar", self.B, expr="bostezo"), ()
        if lt < 6.5:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("senalarse", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt)
        V.alarm_clock(ctx, 1760, 560, 0.6, lt, 1.0 if 2.0 < lt < 3.6 else 0.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LUNES · 07:00", 1100, 200, win(lt, 0.0, 0.4), 80, GOLD, 10, -3)
        stamp(ctx, "NO VAS A DORMIR", 1100, 380, win(lt, 6.5, 6.9), 90, RED, -6)
        hud(ctx, lt, "LUN", "07:00", 0, 1.0)

    def sfx(self):
        return [(2.0, S.clink(2600, 0.2), 0.5), (2.3, S.clink(2400, 0.2), 0.5), (2.6, S.clink(2600, 0.2), 0.5),
                (2.9, S.clink(2400, 0.2), 0.5), (6.5, S.stamp_hit(), 0.8)]


class A_Siete(Scene):
    """En siete días. Ni una siesta. Ni una cabezadita."""
    t0, t1, trans = 8.3, 13.97, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("stop", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt)

    def mid(self, ctx, lt, jp):
        ban(ctx, 1450, 720, 300, win(lt, 2.6, 3.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "7 DÍAS", 1100, 260, win(lt, 0.0, 0.4), 180, GOLD, 16, -5)
        pop_text(ctx, "NI UNA SIESTA", 1100, 440, win(lt, 2.6, 2.9), 70, WHITE, 10, -3)
        pop_text(ctx, "NI UNA CABEZADITA", 1100, 540, win(lt, 4.2, 4.5), 64, WHITE, 10, -3)
        hud(ctx, lt, "LUN", "07:00", 0, 1.0)

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6), (2.6, S.stamp_hit(), 0.6), (4.2, S.pop(), 0.4)]


class A_Avances(Scene):
    """Conducir como con cervezas, ver cosas que no existen y un chaval 11 días despierto que se creyó estrella del fútbol."""
    t0, t1, trans = 13.97, 27.4, "whip"
    B = Pose(x=330, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 10.6 else "flipando", self.B, expr="hablando" if lt < 10.6 else "flipando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        card(ctx, 900, 420, win(lt, 0.8, 1.2), "< 1 DÍA", lambda c: V.beer(c, 0, 0, 0.8), 360, 340, 50)
        card(ctx, 1300, 420, win(lt, 4.8, 5.2), "3 DÍAS", lambda c: V.kitten(c, 0, 10, 1.2, lt, 0.6), 360, 340, 50)
        card(ctx, 1700, 420, win(lt, 7.5, 7.9), "11 DÍAS", lambda c: V.football_helmet(c, -20, 0, 0.9), 360, 340, 50)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "COMO BORRACHO", 900, 690, win(lt, 2.0, 2.4), 44, GOLD, 8, -3)
        pop_text(ctx, "ALUCINACIONES", 1300, 690, win(lt, 5.4, 5.8), 44, GOLD, 8, -3)
        pop_text(ctx, "¿ESTRELLA DEL FÚTBOL?", 1550, 800, win(lt, 10.6, 11.0), 54, WHITE, 8, -3)
        hud(ctx, lt, "LUN", "07:00", 0, 1.0)

    def sfx(self):
        return [(0.8, S.pop(), 0.4), (4.8, S.pop(600, 1200), 0.4), (7.5, S.pop(700, 1400), 0.4), (10.6, S.boom(0.6), 0.5)]


class A_Bateria(Scene):
    """Hoy no hay barra de vida: hay barra de batería. Y empieza en el 100 %."""
    t0, t1, trans = 27.4, 33.4, "glitch"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, bed=False)

    def mid(self, ctx, lt, jp):
        if lt < 2.2:
            ctx.save(); ctx.translate(1250, 500); ctx.scale(1.8, 1.8); V4.life_bar(ctx, -190, -23, 380, 1.0); ctx.restore()
            ban(ctx, 1250, 520, 260, win(lt, 0.8, 1.2))
        else:
            u = back(win(lt, 2.2, 2.6))
            big_battery(ctx, 1250, 500, ease(win(lt, 2.6, 4.2)), lt, u)

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "LUN", "07:00", 0, 1.0)

    def sfx(self):
        return [(0.8, S.stamp_hit(), 0.6), (2.2, S.pop(), 0.4), (2.6, S.riser(1.4), 0.4)]


class A_Titulo(Scene):
    """¿Qué pasaría si no durmieras en siete días? Vamos a comprobarlo. Eso sí: no se prueba en casa."""
    t0, t1, trans = 33.4, 40.25, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.2:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("stop", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿QUÉ PASARÍA SI", 1250, 170, win(lt, 0.1, 0.5), 90, WHITE, 12, -4)
        pop_text(ctx, "NO DURMIERAS", 1250, 300, win(lt, 0.6, 1.0), 110, GOLD, 14, -4)
        pop_text(ctx, "EN 7 DÍAS?", 1250, 430, win(lt, 1.1, 1.5), 110, GOLD, 14, -4)
        stamp(ctx, "NO LO PRUEBES EN CASA", 1250, 640, win(lt, 4.3, 4.7), 70, RED, -5)
        hud(ctx, lt, "LUN", "07:00", 0, 1.0)
        if lt > 6.3:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.3, 6.8)); ctx.paint()

    def sfx(self):
        return [(0.1, S.boom(0.8), 0.6), (0.6, S.pop(), 0.4), (1.1, S.boom(1.0), 0.7), (4.3, S.stamp_hit(), 0.8)]


# =============================================================================
# BLOQUE 1 · ADENOSINA Y CAFÉ (43.1 s)
# =============================================================================
class B_Hora1(Scene):
    """Hora uno. Todo va genial: persona funcional. Pero en tu cerebro empieza una cuenta atrás."""
    t0, t1, trans = 0.0, 9.9, "open"
    B = Pose(x=600, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("doble_pulgar" if lt < 6.3 else "sorpresa", self.B, expr="feliz" if lt < 6.3 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.oficina(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 6.3:
            u = back(win(lt, 6.3, 6.7))
            ctx.save(); ctx.translate(1100, 300); ctx.scale(u * 0.8, u * 0.8); V.brain(ctx, 0, 0, 1.0); ctx.restore()
            sec = max(0, 10 - int((lt - 6.3) * 3))
            text_center(ctx, f"00:0{sec}" if sec < 10 else "00:10", 1100, 460, 60, RED, "Inter Display", outline=8, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HORA 1", 1250, 160, win(lt, 0.0, 0.3), 100, GOLD, 12, -4)
        pop_text(ctx, "PERSONA FUNCIONAL ✓", 1250, 280, win(lt, 4.0, 4.4) * (lt < 6.3), 60, WHITE, 8, -3)
        pop_text(ctx, "CUENTA ATRÁS", 1500, 300, win(lt, 7.0, 7.4), 64, RED, 8, -3)
        hud(ctx, lt, "LUN", "08:00", 1, 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.0, S.pop(900, 1600), 0.4), (6.3, S.tick(), 0.5), (7.0, S.tick(), 0.5), (7.7, S.tick(), 0.5)]


class B_Adenosina(Scene):
    """La adenosina se acumula como la arena de un reloj: más arena, más presión. A las 23:00, bostezo de hipopótamo."""
    t0, t1, trans = 9.9, 22.37, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.8:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("bostezar", self.B, expr="bostezo"), ()

    def bg(self, ctx, lt):
        V.laboratorio(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 0.3, 0.7))
        if u > 0:
            V.hourglass(ctx, 1250, 460, 1.3 * u, ease(win(lt, 1.0, 11.5)), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ADENOSINA", 1250, 130, win(lt, 2.0, 2.4) * (lt < 6.2), 80, GOLD, 10, -3)
        pop_text(ctx, "+ ARENA = + SUEÑO", 1250, 130, win(lt, 6.2, 6.6) * (lt < 8.8), 70, WHITE, 8, -3)
        pop_text(ctx, "23:00 · MODO HIPOPÓTAMO", 1250, 130, win(lt, 8.9, 9.3), 64, GOLD, 8, -3)
        hour = "%02d:00" % min(23, 9 + int(lt * 1.2))
        hud(ctx, lt, "LUN", hour, min(16, 2 + int(lt * 1.2)), 1.0, 0.92, 2, 12)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.0, S.pop(), 0.4), (6.2, S.pop(), 0.4), (8.9, S.whoosh(0.8, False), 0.5)]


class B_Cafe(Scene):
    """El café no quita el sueño, lo esconde: la cafeína tapa los receptores como cinta en la luz de la reserva."""
    t0, t1, trans = 22.37, 36.6, "zoom"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        p = self.B.copy(expr="feliz" if lt < 3.9 else "picaro")
        return reach(p, "r", (560, 560)), ARM_R

    def bg(self, ctx, lt):
        V.oficina(ctx, lt, night=lt > 3.0)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        V.coffee(ctx, jj["hand_r"][0] + 10, jj["hand_r"][1] + 20, 0.55, lt)

    def mid(self, ctx, lt, jp):
        if lt > 3.6:
            u = back(win(lt, 3.6, 4.0))
            ctx.save(); ctx.translate(1200, 520); ctx.scale(u, u)
            rounded(ctx, -330, -230, 660, 400, 40); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()
            ctx.arc(0, 60, 220, math.pi * 1.15, math.pi * 1.85); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(10); ctx.stroke()
            text_center(ctx, "E", -190, 20, 50, RED, "Inter Display", outline=0)
            text_center(ctx, "F", 190, 20, 50, WHITE, "Inter Display", outline=0)
            needle = lerp(-0.2, -0.95, ease(win(lt, 4.0, 12.0)))
            ctx.move_to(0, 60); ctx.line_to(220 * math.sin(needle), 60 - 220 * math.cos(needle)); ctx.set_source_rgb(1, 0.4, 0.2)
            ctx.set_line_width(8); ctx.stroke()
            warn = 1.0 if (lt * 3) % 1 < 0.6 else 0.3
            ctx.arc(0, 110, 34, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.65, 0.1, warn); ctx.fill()
            text_center(ctx, "⛽", 0, 124, 40, INK, "Inter Display", outline=0)
            tape = ease_out(win(lt, 7.4, 8.0))
            if tape > 0:
                ctx.save(); ctx.translate(0, 110); ctx.rotate(-0.25)
                rounded(ctx, -60 * tape, -22, 120 * tape, 44, 6); ctx.set_source_rgb(0.85, 0.80, 0.65); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
            text_center(ctx, "CAFEÍNA", 0, -150, 44, GOLD, "Inter Display", outline=0, alpha=tape)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y EL CAFÉ?", 1250, 140, win(lt, 0.0, 0.3) * (lt < 2.8), 90, GOLD, 10, -3)
        pop_text(ctx, "NO QUITA EL SUEÑO…", 1250, 140, win(lt, 2.8, 3.1) * (lt < 3.9), 64, WHITE, 8, -3)
        pop_text(ctx, "LO ESCONDE", 1250, 140, win(lt, 3.9, 4.2), 80, RED, 10, -3)
        hud(ctx, lt, "LUN", "23:00", 16, 0.92)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.8, S.pop(), 0.3), (3.9, S.stamp_hit(), 0.6), (7.4, S.whoosh(0.3), 0.5)]


class B_Medianoche(Scene):
    """Las doce de la noche. Tu cuerpo te pide cama. Tú dices que no. Aquí empieza lo raro."""
    t0, t1, trans = 36.6, 43.15, "whip"
    B = Pose(x=640, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.6:
            return pose("bostezar", self.B, expr="bostezo"), ()
        return pose("stop", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True)
        V.alarm_clock(ctx, 1760, 560, 0.6, lt)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.3)

    def mid(self, ctx, lt, jp):
        if 2.0 < lt < 3.6:
            u = (lt - 2.0) / 1.6
            text_center(ctx, "VEN…", 1450, 600, 60, CYAN, "Inter Display", outline=6, alpha=math.sin(math.pi * u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "00:00", 1250, 170, win(lt, 0.0, 0.3), 120, GOLD, 12, -4)
        stamp(ctx, "NO", 1250, 380, win(lt, 3.7, 4.0), 160, RED, -6)
        hud(ctx, lt, "MAR", "00:00", 17, 0.92, 0.85, 3.7, 4.5)

    def sfx(self):
        return [(0.0, S.tick(), 0.5), (3.7, S.stamp_hit(), 0.8), (5.0, S.riser(1.2), 0.3)]


# =============================================================================
# BLOQUE 2 · COMO BORRACHO Y MICROSUEÑOS (50.9 s)
# =============================================================================
class C_Borracho(Scene):
    """17-19 h sin dormir ≈ 0,5 g/l (límite legal en España). A las 24 h, el doble. Sin una gota."""
    t0, t1, trans = 0.0, 23.9, "open"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 18.9:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True, bed=False)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.4)

    def mid(self, ctx, lt, jp):
        card(ctx, 1000, 460, win(lt, 5.5, 5.9), "17-19 H DESPIERTO", None, 460, 140, 40)
        text_center(ctx, "=", 1290, 480, 120, GOLD, "Inter Display", outline=10, alpha=win(lt, 7.0, 7.4))
        u = win(lt, 7.4, 7.8)
        if u > 0:
            V.beer(ctx, 1520, 460, 0.9, back(u))
            text_center(ctx, "0,5 g/l", 1520, 620, 50, WHITE, "Inter Display", outline=8)
        if lt > 18.9:
            V.beer(ctx, 1700, 460, 0.9, back(win(lt, 18.9, 19.3)))
            text_center(ctx, "24 H = ×2", 1600, 760, 60, RED, "Inter Display", outline=8, alpha=win(lt, 19.0, 19.4))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HORA 17 · MEDIANOCHE", 1250, 150, win(lt, 0.0, 0.4) * (lt < 5.5), 70, GOLD, 10, -3)
        pop_text(ctx, "LÍMITE LEGAL PARA CONDUCIR", 1250, 200, win(lt, 16.6, 17.0) * (lt < 18.9), 54, WHITE, 8, -3)
        stamp(ctx, "0 GOTAS", 1250, 220, win(lt, 21.8, 22.2), 90, RED, -6)
        hud(ctx, lt, "MAR", "00:00" if lt < 18.9 else "07:00", 17 if lt < 18.9 else 24, 0.85, 0.75, 18.9, 19.6)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (5.5, S.pop(), 0.4), (7.4, S.clink(1800, 0.3), 0.5), (18.9, S.clink(1600, 0.3), 0.5),
                (21.8, S.stamp_hit(), 0.7)]


class C_Micro(Scene):
    """Microsueños: el cerebro se apaga unos segundos sin que te enteres. A 100 km/h, 3 s son casi 100 m a ciegas."""
    t0, t1, trans = 23.9, 39.7, "glitch"
    show_jager = False

    def bg(self, ctx, lt):
        black = 0.0
        if 3.3 < lt < 4.4:
            black = math.sin(math.pi * (lt - 3.3) / 1.1)
        if 11.4 < lt < 14.6:
            black = min(1, win(lt, 11.4, 11.7)) * (1 - win(lt, 14.3, 14.6))
        V.carretera(ctx, lt, True, 1.0, black)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MICROSUEÑOS", 960, 200, win(lt, 1.8, 2.2) * (lt < 7.4), 110, GOLD, 12, -4)
        pop_text(ctx, "OJOS ABIERTOS… NADIE AL VOLANTE", 960, 200, win(lt, 7.4, 7.8) * (lt < 11.3), 60, WHITE, 8, -3)
        if 11.4 < lt < 14.6:
            n = 1 + int((lt - 11.6) / 0.95)
            text_center(ctx, f"{max(1, min(3, n))} s", 960, 520, 160, WHITE, "Inter Display", outline=10)
            text_center(ctx, f"{int(min(83, (lt - 11.6) / 2.85 * 83))} m A CIEGAS", 960, 660, 60, RED, "Inter Display", outline=8)
        hud(ctx, lt, "MAR", "03:00", 20, 0.75, 0.62, 11.4, 14.6)

    def sfx(self):
        return [(1.8, S.boom(0.6), 0.5), (3.3, S.glitch_sfx(0.4), 0.4), (11.4, S.drone(3.0, 50), 0.6), (14.6, S.boom(0.8), 0.6)]


class C_Peligro(Scene):
    """El cansancio está detrás de muchísimos accidentes de tráfico. No es una broma: peligro real."""
    t0, t1, trans = 39.7, 46.6, "flash"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("stop", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.carretera(ctx, lt * 0.2, True, 0.3)
        ctx.set_source_rgba(0, 0, 0, 0.45); ctx.paint()

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.5)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ACCIDENTES DE TRÁFICO", 1250, 250, win(lt, 0.3, 0.7), 70, WHITE, 10, -3)
        stamp(ctx, "PELIGRO REAL", 1250, 440, win(lt, 5.0, 5.4), 110, RED, -6)
        hud(ctx, lt, "MAR", "04:00", 21, 0.62)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (5.0, S.stamp_hit(), 0.8)]


class C_Martes(Scene):
    """Amanece el martes. Y tu cuerpo empieza a hacer cosas extrañas."""
    t0, t1, trans = 46.6, 50.95, "whip"
    B = Pose(x=640, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MARTES", 1250, 220, win(lt, 0.0, 0.3), 110, GOLD, 12, -4)
        pop_text(ctx, "COSAS EXTRAÑAS…", 1250, 360, win(lt, 1.5, 1.9), 70, WHITE, 8, -3)
        hud(ctx, lt, "MAR", "07:00", 24, 0.62)

    def sfx(self):
        return [(0.0, S.whoosh(0.5), 0.4), (1.5, S.riser(1.0), 0.3)]


# =============================================================================
# BLOQUE 3 · HAMBRE, HUMOR Y DEFENSAS (48.9 s)
# =============================================================================
class D_Hambre(Scene):
    """Día 2: hambre. Sube la hormona del hambre, baja la de saciedad: pizza, bollos y patatas. Engordar."""
    t0, t1, trans = 0.0, 18.73, "open"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 11.2:
            return pose("explicar" if lt > 5.4 else "flipando", self.B, expr="hablando" if lt > 5.4 else "flipando"), ()
        p = self.B.copy(expr="enamorado")
        return reach(p, "r", (1150, 520)), ARM_R

    def bg(self, ctx, lt):
        V.cocina(ctx, lt, True, ease(win(lt, 0.5, 1.5)))

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.6)

    def mid(self, ctx, lt, jp):
        for t, f in ((11.3, lambda u: V.pizza(ctx, 1380, 380, u)), (12.4, lambda u: V.donut(ctx, 1560, 560, 0.9 * u)),
                     (13.6, lambda u: V.fries(ctx, 1400, 780, 0.9 * u))):
            u = back(win(lt, t, t + 0.3))
            if u > 0:
                f(u)
        if 5.4 < lt < 11.2:
            for i, (s, up) in enumerate((("HAMBRE", True), ("SACIEDAD", False))):
                u = back(win(lt, 5.8 + i * 1.6, 6.2 + i * 1.6))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(1080 + i * 360, 440); ctx.scale(u, u)
                rounded(ctx, -150, -110, 300, 220, 20); ctx.set_source_rgb(0.96, 0.95, 0.98); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, "↑" if up else "↓", 0, 20, 110, (0.3, 0.8, 0.4) if up else RED, "Inter Display", outline=0)
                text_center(ctx, s, 0, 85, 36, INK, "Inter Display", outline=0)
                ctx.restore()
        if lt > 15.5:
            u = back(win(lt, 15.5, 15.9))
            ctx.save(); ctx.translate(980, 820); ctx.scale(u * 1.4, u * 1.4); V.scale_icon(ctx, 0, 0); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DÍA 2", 1250, 160, win(lt, 0.0, 0.3) * (lt < 5.4), 110, GOLD, 12, -4)
        pop_text(ctx, "Y NO DE ENSALADA", 1250, 290, win(lt, 4.1, 4.5) * (lt < 5.4), 60, WHITE, 8, -3)
        hud(ctx, lt, "MAR", "10:00", 27, 0.62)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (0.5, S.whoosh(0.5), 0.3), (5.8, S.pop(800, 1500), 0.4), (7.4, S.pop(400, 700), 0.4)] + \
            [(t, S.pop(), 0.4) for t in (11.3, 12.4, 13.6)] + [(15.5, S.coins(2), 0.4)]


class D_Humor(Scene):
    """La amígdala reacciona ~60 % más sin dormir: ríes por nada, lloras con un anuncio y te enfadas con el wifi."""
    t0, t1, trans = 18.73, 35.87, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 11.2:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 12.9:
            return pose("celebrar", self.B.copy(hip_lift=abs(math.sin(lt * 9)) * 10), expr="riendo"), ()
        if lt < 14.6:
            return pose("llorar", self.B, expr="llorando"), ()
        return pose("biceps", self.B, expr="gritando"), ()

    def bg(self, ctx, lt):
        V.laboratorio(ctx, lt) if lt < 11.2 else V.dormitorio(ctx, lt, bed=False)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.7)

    def mid(self, ctx, lt, jp):
        if lt < 11.2:
            u = back(win(lt, 0.3, 0.7))
            if u > 0:
                V.brain(ctx, 1250, 460, 1.6 * u, ease(win(lt, 4.0, 8.0)), lt)
        elif lt < 12.9:
            pass
        elif lt < 14.6:
            v3.tv_set(ctx, 1300, 560, 1.0, 1.0, lambda c: text_center(c, "SEGUROS", 0, 10, 40, WHITE, "Inter Display", outline=0), lt)
        else:
            V.wifi(ctx, 1300, 560, 2.0, (lt * 0.6) % 1)
            text_center(ctx, "CARGANDO…", 1300, 700, 50, WHITE, "Inter Display", outline=8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AMÍGDALA", 1250, 150, win(lt, 2.0, 2.4) * (lt < 11.2), 80, GOLD, 10, -3)
        pop_text(ctx, "≈ +60 %", 1250, 800, win(lt, 8.3, 8.7) * (lt < 11.2), 110, RED, 12, -4)
        pop_text(ctx, "JAJAJA", 1300, 300, win(lt, 11.3, 11.6) * (lt < 12.9), 100, GOLD, 10, -5)
        pop_text(ctx, "¡2 SEGUNDOS!", 1300, 260, win(lt, 15.0, 15.3), 90, RED, 10, -5)
        hud(ctx, lt, "MAR", "16:00", 33, 0.62, 0.52, 8.3, 9.5)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (4.0, S.riser(3.5), 0.3), (8.3, S.boom(0.6), 0.5), (11.3, S.pop(900, 1600), 0.5),
                (12.9, S.whoosh(0.4, False), 0.4), (15.0, S.stamp_hit(), 0.6)]


class D_Defensas(Scene):
    """Y tus defensas bajan: quien duerme poco se resfría bastante más al exponerse al virus."""
    t0, t1, trans = 35.87, 43.47, "zoom"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, bed=False)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.7)

    def mid(self, ctx, lt, jp):
        for k in range(6):
            u = ease_out(win(lt, 0.5 + k * 0.5, 2.0 + k * 0.5))
            if u <= 0:
                continue
            a = k * 1.05
            x = lerp(700 + math.cos(a) * 900, 700 + math.cos(a) * 260, u)
            y = lerp(520 + math.sin(a) * 600, 520 + math.sin(a) * 260, u)
            V.germ(ctx, x, y, 0.8, lt + k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DEFENSAS ↓", 1450, 200, win(lt, 0.2, 0.6), 90, RED, 10, -3)
        pop_text(ctx, "RESFRIADOS ↑", 1450, 320, win(lt, 2.4, 2.8), 70, WHITE, 8, -3)
        hud(ctx, lt, "MAR", "20:00", 37, 0.52, 0.45, 2.4, 3.6)

    def sfx(self):
        return [(0.2, S.pop(400, 700), 0.4)] + [(0.5 + k * 0.5, S.pop(300, 600), 0.2) for k in range(6)]


class D_Bateria(Scene):
    """Batería por debajo de la mitad. Y lo que viene... da miedo de verdad."""
    t0, t1, trans = 43.47, 48.95, "flash"
    show_jager = False

    def bg(self, ctx, lt):
        ctx.set_source_rgb(0.05, 0.05, 0.10); ctx.paint()

    def mid(self, ctx, lt, jp):
        big_battery(ctx, 960, 480, 0.45, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DA MIEDO DE VERDAD", 960, 820, win(lt, 4.0, 4.4), 80, RED, 10, -3)
        if lt > 5.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.0, 5.4)); ctx.paint()

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (4.0, S.drone(1.4, 45), 0.5)]


# =============================================================================
# BLOQUE 4 · ALUCINACIONES Y PETER TRIPP (52.3 s)
# =============================================================================
class E_Pared(Scene):
    """Día 3: 72 horas. La pared se mueve. Alucinaciones y paranoia."""
    t0, t1, trans = 0.0, 20.7, "open"
    B = Pose(x=640, ground=900, scale=1.8)

    def jager(self, lt):
        sh = 4 * math.sin(lt * 40) if lt > 15.6 else 0
        return pose("miedo" if lt > 3.3 else "mirar_lejos", self.B.copy(x=640 + sh), expr="asustado" if lt > 3.3 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True, wobble=win(lt, 3.3, 5.0))

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.85)

    def mid(self, ctx, lt, jp):
        a = win(lt, 11.0, 12.0)
        if a > 0:
            V.spider(ctx, 1100, 300 + 40 * math.sin(lt), 1.4, lt, 0.7 * a)
            V.kitten(ctx, 1500, 760, 1.0, lt, 0.6 * a)
            V.mouse(ctx, 300, 860, 1.0, 0.7 * a)
        if lt > 15.6:
            for k, (ex, ey) in enumerate(((1250, 250), (1650, 500), (250, 300), (1800, 200))):
                bl = 0 if (lt * 1.2 + k) % 2.5 < 0.15 else 1
                for dx in (-16, 16):
                    ctx.arc(ex + dx, ey, 8 * bl, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, win(lt, 15.8 + k * 0.3, 16.2 + k * 0.3)); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DÍA 3 · 72 H", 1250, 160, win(lt, 0.0, 0.3) * (lt < 6.7), 100, GOLD, 12, -4)
        pop_text(ctx, "ALUCINACIONES", 1250, 160, win(lt, 6.8, 7.2) * (lt < 15.6), 100, (0.8, 0.5, 1.0), 12, -4)
        pop_text(ctx, "PARANOIA", 1250, 160, win(lt, 15.7, 16.1), 110, RED, 12, -4)
        hud(ctx, lt, "JUE", "07:00", 72, 0.45, 0.35, 6.8, 8.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.3, S.glitch_sfx(0.6), 0.4), (6.8, S.riser(1.5), 0.4), (11.0, S.cat_growl(0.6), 0.3),
                (15.7, S.boom(0.8), 0.5)]


class E_Tripp(Scene):
    """Peter Tripp, 1959: más de 200 horas despierto en una cabina de Times Square. Ratones, gatitos, fuego en un cajón y paranoia."""
    t0, t1, trans = 20.7, 41.63, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.estudio_radio(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.mic(ctx, 1150, 560, 0.9)
        expr = "hablando" if lt < 12.6 else ("asustado" if lt < 18.0 else "enfadado")
        p = kid(ctx, 980, 920, lt, 1.6, 1, expr, "explicar" if lt < 12.6 else "miedo", "empleado")
        V.ojeras(ctx, p, win(lt, 4.0, 12.0))
        a = win(lt, 12.8, 13.6)
        if a > 0:
            V.mouse(ctx, 500 + 60 * math.sin(lt * 2), 860, 1.0, a)
            V.kitten(ctx, 1500, 840, 0.9, lt, a)
            V.kitten(ctx, 600, 450, 0.7, lt + 1, 0.6 * a, (0.6, 0.6, 0.65))
        if lt > 15.0:
            rounded(ctx, 1320, 760, 220, 100, 8); ctx.set_source_rgb(*V.WOOD_D); ctx.fill()
            P.fire(ctx, 1430, 770, 120, 120, lt, win(lt, 15.0, 15.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PETER TRIPP · 1959", 960, 130, win(lt, 0.2, 0.6) * (lt < 9.3), 70, GOLD, 10, -3)
        pop_text(ctx, "+200 HORAS", 960, 130, win(lt, 4.5, 4.9) * (lt < 9.3), 90, RED, 10, -3)
        pop_text(ctx, "TIMES SQUARE", 960, 130, win(lt, 9.3, 9.7) * (lt < 12.6), 80, CYAN, 10, -3)
        pop_text(ctx, "¿FUEGO EN UN CAJÓN?", 960, 130, win(lt, 15.0, 15.4) * (lt < 18.0), 70, GOLD, 10, -3)
        pop_text(ctx, "«¡LOS MÉDICOS ME QUIEREN HACER DAÑO!»", 960, 130, win(lt, 18.0, 18.4), 54, WHITE, 8, -3)
        hud(ctx, lt, "JUE", "12:00", 77, 0.35)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.5, S.boom(0.6), 0.5), (9.3, S.pop(), 0.4), (12.8, S.glitch_sfx(0.4), 0.4),
                (15.0, S.whoosh(0.5), 0.4), (18.0, S.stamp_hit(), 0.5)]


class E_Colador(Scene):
    """Tu memoria funciona como un colador: al terminar una frase ya no sabes cómo empezaba."""
    t0, t1, trans = 41.63, 47.8, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("rascarse" if lt > 3.5 else "pensando", self.B, expr="nervioso" if lt > 3.5 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True, bed=False)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 0.9)

    def mid(self, ctx, lt, jp):
        words = ("LEES", "UNA", "FRASE", "Y", "AL", "TERMINARLA…")
        for i, w in enumerate(words):
            t = 2.4 + i * 0.4
            a = win(lt, t, t + 0.2) * (1 - win(lt, t + 1.0, t + 1.6))
            text_center(ctx, w, 760 + i * 200, 520 + (i % 2) * 30, 54, WHITE, "Inter Display", outline=8, alpha=a)
        if lt > 5.3:
            pop_text(ctx, "¿?", 1250, 520, win(lt, 5.3, 5.6), 160, GOLD, 12, -4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MEMORIA = COLADOR", 1250, 200, win(lt, 0.2, 0.6), 80, GOLD, 10, -3)
        hud(ctx, lt, "JUE", "18:00", 83, 0.35)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (5.3, S.glitch_sfx(0.3), 0.4)]


class E_Record(Scene):
    """Pero Tripp no tiene el récord. El récord lo tiene un adolescente."""
    t0, t1, trans = 47.8, 52.35, "flash"
    show_jager = False

    def bg(self, ctx, lt):
        ctx.set_source_rgb(0.06, 0.06, 0.1); ctx.paint()
        glow(ctx, 960, 560, 500, (1, 0.9, 0.6), 0.3)

    def mid(self, ctx, lt, jp):
        ctx.push_group()
        kid(ctx, 960, 900, lt, 1.8, 0, "neutral", None, "jersey")
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.25 + 0.5 * win(lt, 1.5, 3.0))
        pop_text(ctx, "?", 1100, 400, win(lt, 2.0, 2.4), 200, GOLD, 12, 8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL RÉCORD", 960, 160, win(lt, 0.0, 0.3), 110, GOLD, 12, -4)
        pop_text(ctx, "UN ADOLESCENTE", 960, 990, win(lt, 2.0, 2.4), 70, WHITE, 8, -3)
        if lt > 4.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.0, 4.5)); ctx.paint()

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6), (2.0, S.riser(1.2), 0.4)]


# =============================================================================
# BLOQUE 5 · RANDY GARDNER (50.5 s)
# =============================================================================
class F_Randy(Scene):
    """Randy Gardner, 17 años, San Diego, invierno de 1963. Feria de ciencias. 264 horas: unos 11 días."""
    t0, t1, trans = 0.0, 16.13, "open"
    show_jager = False

    def bg(self, ctx, lt):
        V.feria_ciencias(ctx, lt)

    def mid(self, ctx, lt, jp):
        kid(ctx, 620, 920, lt, 1.8, 1, "chulo" if lt < 11.4 else "estrella", "jarras" if lt < 11.4 else "celebrar", "jersey")
        V.calendar(ctx, 300, 300, 0.8, "1963", "28", back(win(lt, 2.8, 3.2)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RANDY GARDNER · 17 AÑOS", 960, 110, win(lt, 0.0, 0.4) * (lt < 11.4), 64, GOLD, 10, -3)
        if lt > 11.4:
            k = int(min(264, 264 * ease(win(lt, 11.5, 13.5))))
            text_center(ctx, f"{k} HORAS", 1440, 900, 110, RED, "Inter Display", outline=12)
            pop_text(ctx, "≈ 11 DÍAS", 1440, 760, win(lt, 14.8, 15.1), 80, GOLD, 10, -3)
        hud(ctx, lt, "JUE", "20:00", 85, 0.35)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.8, S.pop(500, 900), 0.4), (11.5, S.riser(2.0), 0.4), (13.5, S.boom(0.8), 0.6), (14.8, S.pop(), 0.4)]


class F_Turnos(Scene):
    """Sus amigos lo vigilaban por turnos; se sumó William Dement, investigador del sueño de Stanford."""
    t0, t1, trans = 16.13, 24.17, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.feria_ciencias(ctx, lt)

    def mid(self, ctx, lt, jp):
        kid(ctx, 700, 920, lt, 1.6, 1, "aburrido", None, "jersey")
        kid(ctx, 400, 920, lt, 1.4, 1, "feliz", "senalar", "basico")
        kid(ctx, 1000, 920, lt, 1.4, -1, "feliz", "pulgar_arriba", "marinero")
        if lt > 3.0:
            ctx.save(); x = lerp(2200, 1400, ease_out(win(lt, 3.0, 4.0)))
            kid(ctx, x, 920, lt, 1.7, -1, "hablando", "explicar_uno", "inventor"); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VIGILANCIA POR TURNOS", 960, 110, win(lt, 0.2, 0.6) * (lt < 3.0), 64, GOLD, 10, -3)
        pop_text(ctx, "WILLIAM DEMENT · STANFORD", 1300, 110, win(lt, 4.0, 4.4), 60, WHITE, 8, -3)
        hud(ctx, lt, "VIE", "07:00", 96, 0.35)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.0, S.whoosh(0.6), 0.4), (4.0, S.pop(), 0.4)]


class F_Final(Scene):
    """Problemas para hablar, concentrarse y recordar; mal humor; y llegó a creerse un jugador famoso de fútbol americano."""
    t0, t1, trans = 24.17, 35.07, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.feria_ciencias(ctx, lt, poster=False)
        ctx.set_source_rgba(0.1, 0.05, 0.2, 0.25); ctx.paint()

    def mid(self, ctx, lt, jp):
        p = kid(ctx, 600, 920, lt, 1.8, 1, "mareado" if lt < 6.8 else "estrella", "mareado" if lt < 6.8 else "celebrar", "jersey")
        V.ojeras(ctx, p, 1.0)
        if lt > 6.8:
            jj = world_joints(p)
            hx, hy = jj["head"]
            V.football_helmet(ctx, hx, hy - 10, 0.9 * back(win(lt, 6.8, 7.2)))
        for i, (t, s) in enumerate(((0.6, "HABLAR"), (1.8, "CONCENTRARSE"), (3.0, "RECORDAR"), (5.6, "MAL HUMOR"))):
            card(ctx, 1450, 230 + i * 130, win(lt, t, t + 0.3) * (lt < 6.8), "✗ " + s, None, 460, 100, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«¡SOY UNA ESTRELLA DEL FÚTBOL!»", 1250, 200, win(lt, 7.0, 7.4), 56, GOLD, 8, -3)
        hud(ctx, lt, "SÁB", "07:00", 120, 0.35)

    def sfx(self):
        return [(t, S.stamp_hit(), 0.4) for t in (0.6, 1.8, 3.0, 5.6)] + [(6.8, S.boom(0.8), 0.6)]


class F_Duerme(Scene):
    """Cuando terminó, durmió unas 14 horas seguidas y se despertó bastante recuperado."""
    t0, t1, trans = 35.07, 40.7, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=lt < 3.3)

    def mid(self, ctx, lt, jp):
        if lt < 3.3:
            ctx.save(); ctx.translate(1700, 715); ctx.rotate(-math.pi / 2)
            kid(ctx, 0, 0, lt, 1.3, 0, "dormido", "reposo", "jersey"); ctx.restore()
            blanket(ctx)
            V.zzz(ctx, 1260, 560, lt)
        else:
            kid(ctx, 800, 900, lt, 1.8, 1, "feliz", "celebrar", "jersey")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "14 HORAS", 960, 200, win(lt, 0.2, 0.6), 110, GOLD, 12, -4)
        pop_text(ctx, "RECUPERADO", 1300, 360, win(lt, 3.4, 3.8), 80, (0.4, 1, 0.5), 10, -3)
        hud(ctx, lt, "SÁB", "07:00", 120, 0.35)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.3, S.pop(900, 1600), 0.5)]


class F_Guinness(Scene):
    """Guinness dejó de aceptar récords de no dormir. ¿Por qué necesitamos dormir?"""
    t0, t1, trans = 40.7, 50.55, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("pensando" if lt > 5.6 else "explicar_uno", self.B, expr="pensativo" if lt > 5.6 else "hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0)

    def mid(self, ctx, lt, jp):
        if lt < 5.6:
            V.guinness_book(ctx, 1250, 520, 1.0, back(win(lt, 0.2, 0.6)))
            stamp(ctx, "YA NO", 1250, 560, win(lt, 2.0, 2.4), 110, RED, -10)
        else:
            u = back(win(lt, 5.8, 6.2))
            ctx.save(); ctx.translate(1250, 480); ctx.scale(u, u); V.brain(ctx, 0, 0, 1.3); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«POR ALGO SERÁ»", 1250, 900, win(lt, 4.6, 5.0) * (lt < 5.6), 60, WHITE, 8, -3)
        pop_text(ctx, "¿POR QUÉ DORMIMOS?", 1250, 180, win(lt, 7.6, 8.0), 90, GOLD, 10, -4)
        hud(ctx, lt, "LUN", "07:00", 96, 0.30)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (2.0, S.stamp_hit(), 0.7), (5.8, S.pop(), 0.4), (7.6, S.boom(0.6), 0.5)]


# =============================================================================
# BLOQUE 6 · PARA QUÉ DORMIMOS (49.1 s)
# =============================================================================
class G_Limpieza(Scene):
    """El cerebro no se apaga: hace limpieza. Un sistema de lavado arrastra los desechos: el camión de la basura."""
    t0, t1, trans = 0.0, 17.2, "open"
    show_jager = False

    def bg(self, ctx, lt):
        _night = (0.06, 0.07, 0.16)
        ctx.set_source_rgb(*_night); ctx.paint()

    def mid(self, ctx, lt, jp):
        V.brain(ctx, 960, 520, 3.2)
        dirt = 1 - win(lt, 12.0, 16.0)
        for k in range(14):
            a = k * 2.3
            ctx.arc(960 + math.cos(a) * (120 + k * 18), 520 + math.sin(a) * (60 + k * 9), 14, 0, 2 * math.pi)
            ctx.set_source_rgba(0.45, 0.35, 0.20, 0.85 * dirt); ctx.fill()
        if lt > 4.3:
            for k in range(4):
                u = ((lt - 4.3) * 0.3 + k / 4) % 1
                ctx.move_to(500 + 920 * u, 300); ctx.curve_to(520 + 920 * u, 500, 480 + 920 * u, 600, 500 + 920 * u, 760)
                ctx.set_source_rgba(0.4, 0.75, 1.0, 0.5 * win(lt, 4.3, 5.0)); ctx.set_line_width(14); ctx.stroke()
        if lt > 12.0:
            V.trash_truck(ctx, lerp(-300, 2300, (lt - 12.0) / 5.0), 900, 1.2, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO SE APAGA…", 960, 140, win(lt, 0.3, 0.7) * (lt < 2.9), 80, WHITE, 10, -3)
        pop_text(ctx, "HACE LIMPIEZA", 960, 140, win(lt, 2.9, 3.3), 100, GOLD, 12, -4)
        hud(ctx, lt, "LUN", "07:00", 96, 0.30)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.9, S.boom(0.6), 0.5), (4.3, S.whoosh(1.5), 0.3), (12.0, S.whoosh(1.0), 0.4)]


class G_Recuerdos(Scene):
    """Ordena tus recuerdos. Estudiar toda la noche antes del examen: estudias más... y recuerdas menos."""
    t0, t1, trans = 17.2, 29.4, "whip"
    B = Pose(x=700, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 4.4:
            return pose("presentar", self.B, expr="hablando"), ()
        return pose("facepalm" if lt > 11.5 else "pensando", self.B, expr="aburrido" if lt > 11.5 else "nervioso"), ()

    def bg(self, ctx, lt):
        V.oficina(ctx, lt, night=lt > 4.4)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0 if lt > 4.4 else 0.8)

    def mid(self, ctx, lt, jp):
        if lt < 4.4:
            V.brain(ctx, 1430, 300, 0.9)
            for k in range(5):
                u = ((lt * 0.7 + k / 5) % 1)
                x = lerp(1150, 1430, u); y = lerp(600, 320, u)
                rounded(ctx, x - 30, y - 20, 60, 40, 6); ctx.set_source_rgba(1, 1, 0.8, 1 - u); ctx.fill()
        else:
            for k in range(int(min(6, (lt - 4.4) * 1.5))):
                rounded(ctx, 1150 + k * 12, 660 - k * 14, 160, 30, 4); ctx.set_source_rgb(*((0.85, 0.3, 0.3), (0.3, 0.5, 0.85), (0.35, 0.7, 0.4))[k % 3])
                ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ORDENA RECUERDOS", 1250, 150, win(lt, 0.0, 0.4) * (lt < 4.4), 70, GOLD, 10, -3)
        pop_text(ctx, "ESTUDIAR TODA LA NOCHE", 1250, 150, win(lt, 4.5, 4.9), 64, WHITE, 8, -3)
        pop_text(ctx, "ESTUDIAS ↑", 1250, 280, win(lt, 10.1, 10.4), 80, (0.4, 1, 0.5), 10, -3)
        pop_text(ctx, "RECUERDAS ↓", 1250, 400, win(lt, 11.5, 11.8), 80, RED, 10, -3)
        hud(ctx, lt, "LUN", "07:00", 96, 0.30)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.5, S.pop(), 0.4), (10.1, S.pop(900, 1600), 0.5), (11.5, S.glitch_sfx(0.3), 0.5)]


class G_Delfin(Scene):
    """Casi todos los animales duermen. Los delfines, con medio cerebro: una mitad descansa y la otra vigila y respira."""
    t0, t1, trans = 29.4, 42.93, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.dolphin(ctx, lerp(-300, 900, ease_out(win(lt, 3.5, 6.0))), 640, 1.3, lt)
        if lt > 8.9:
            u = back(win(lt, 8.9, 9.3))
            ctx.save(); ctx.translate(1450, 300); ctx.scale(u, u)
            ctx.save(); ctx.rectangle(-150, -110, 150, 220); ctx.clip(); V.brain(ctx, 0, 0, 1.0); ctx.restore()
            ctx.save(); ctx.rectangle(0, -110, 150, 220); ctx.clip(); V.brain(ctx, 0, 0, 1.0)
            ctx.set_source_rgba(0.05, 0.05, 0.25, 0.6); ctx.paint(); ctx.restore()
            text_center(ctx, "DESPIERTA", -120, 150, 30, WHITE, "Inter Display", outline=6)
            text_center(ctx, "DORMIDA", 120, 150, 30, CYAN, "Inter Display", outline=6)
            ctx.restore()
            V.zzz(ctx, 1560, 230, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CASI TODOS LOS ANIMALES", 960, 140, win(lt, 0.2, 0.6) * (lt < 5.4), 64, WHITE, 8, -3)
        pop_text(ctx, "MEDIO CEREBRO", 1100, 140, win(lt, 5.5, 5.9), 90, GOLD, 10, -4)
        hud(ctx, lt, "LUN", "07:00", 96, 0.30)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.5, S.whoosh(1.0), 0.4), (5.5, S.boom(0.5), 0.4), (8.9, S.pop(), 0.4)]


class G_Rojo(Scene):
    """Tú no tienes ese truco. Día cuatro... y tu batería en números rojos."""
    t0, t1, trans = 42.93, 49.15, "flash"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True, bed=False, wobble=0.4)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0)

    def mid(self, ctx, lt, jp):
        big_battery(ctx, 1250, 500, lerp(0.30, 0.20, win(lt, 3.8, 4.8)), lt, back(win(lt, 1.8, 2.2)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DÍA 4", 1250, 160, win(lt, 1.8, 2.1), 110, GOLD, 12, -4)
        hud(ctx, lt, "VIE", "07:00", 96, 0.30, 0.20, 3.8, 4.8)

    def sfx(self):
        return [(1.8, S.boom(0.6), 0.5), (3.8, S.glitch_sfx(0.4), 0.5)]


# =============================================================================
# BLOQUE 7 · ¿Y SI NUNCA MÁS? (48.0 s)
# =============================================================================
class H_Ratas(Scene):
    """Años 80: las ratas sin dormir morían en pocas semanas. Perdían peso aunque comían más y no regulaban la temperatura."""
    t0, t1, trans = 0.0, 13.5, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar_uno", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        V.laboratorio(ctx, lt)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0)

    def mid(self, ctx, lt, jp):
        V.cage(ctx, 1300, 640, 460, 300)
        V.rat(ctx, 1300, 600, 1.1, win(lt, 4.0, 9.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y SI NUNCA MÁS?", 1250, 150, win(lt, 0.0, 0.3) * (lt < 2.3), 90, GOLD, 10, -4)
        pop_text(ctx, "EXPERIMENTOS · AÑOS 80", 1250, 150, win(lt, 2.4, 2.8) * (lt < 9.0), 64, WHITE, 8, -3)
        pop_text(ctx, "PESO ↓ AUNQUE COMÍAN ↑", 1250, 150, win(lt, 9.0, 9.4), 60, RED, 8, -3)
        pop_text(ctx, "TEMPERATURA DESCONTROLADA", 1250, 800, win(lt, 11.0, 11.4), 50, WHITE, 8, -3)
        hud(ctx, lt, "VIE", "12:00", 101, 0.20)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (2.4, S.pop(), 0.4), (9.0, S.stamp_hit(), 0.5), (11.0, S.pop(), 0.4)]


class H_IFF(Scene):
    """En humanos existe una enfermedad genética rarísima, el insomnio familiar fatal. Sin sueño no se puede vivir."""
    t0, t1, trans = 13.5, 27.3, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 11.6 else "stop", self.B, expr="hablando" if lt < 11.6 else "enfadado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0)

    def mid(self, ctx, lt, jp):
        card(ctx, 1250, 420, win(lt, 2.0, 2.4), "INSOMNIO FAMILIAR FATAL", None, 760, 160, 50)
        card(ctx, 1250, 620, win(lt, 8.0, 8.4), "MUY POCO FRECUENTE", None, 520, 110, 40, (0.85, 0.95, 1.0))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "SIN SUEÑO NO SE VIVE", 1250, 860, win(lt, 11.7, 12.1), 70, RED, -5)
        hud(ctx, lt, "VIE", "18:00", 107, 0.20)

    def sfx(self):
        return [(2.0, S.boom(0.6), 0.5), (8.0, S.pop(), 0.4), (11.7, S.stamp_hit(), 0.8)]


class H_Trozos(Scene):
    """Por suerte tu cuerpo no te deja: los microsueños son más largos y frecuentes. El cerebro duerme a trozos."""
    t0, t1, trans = 27.3, 39.67, "zoom"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        nod = (lt * 0.8) % 2.2 < (0.5 + 0.08 * lt)
        if lt > 4.3 and nod:
            return pose("dormido", self.B, expr="dormido"), ()
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.oficina(ctx, lt)

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0)
        if lt > 4.3 and (lt * 0.8) % 2.2 < (0.5 + 0.08 * lt):
            V.zzz(ctx, 820, 330, lt, 2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TU CUERPO NO TE DEJA", 1300, 160, win(lt, 0.2, 0.6) * (lt < 4.3), 64, GOLD, 8, -3)
        pop_text(ctx, "MICROSUEÑOS + LARGOS", 1300, 160, win(lt, 4.4, 4.8) * (lt < 7.5), 64, WHITE, 8, -3)
        pop_text(ctx, "DORMIR A TROZOS", 1300, 160, win(lt, 7.6, 8.0), 80, GOLD, 10, -3)
        hud(ctx, lt, "SÁB", "07:00", 120, 0.20, 0.14, 4.4, 6.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.4, S.glitch_sfx(0.3), 0.4), (7.6, S.pop(), 0.4)]


class H_Dias(Scene):
    """Día cinco. Día seis. Hablas despacio, olvidas palabras, todo parece un sueño raro. Por fin, el día siete."""
    t0, t1, trans = 39.67, 48.0, "glitch"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("mareado", self.B.copy(x=480 + 10 * math.sin(lt * 1.5)), expr="mareado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True, bed=False, wobble=0.6)
        ctx.set_source_rgba(0.4, 0.2, 0.6, 0.15); ctx.paint()

    def front(self, ctx, lt, jp):
        tired(ctx, jp, 1.0)

    def mid(self, ctx, lt, jp):
        for t, d in ((0.0, "5"), (1.2, "6"), (5.9, "7")):
            u = win(lt, t, t + 0.3)
            if u > 0 and (lt < t + 1.2 or d == "7"):
                V.calendar(ctx, 1300, 460, 1.4, "DÍA", d, back(u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HABLAS… DES… PA… CIO…", 1300, 820, win(lt, 3.9, 4.3) * (lt < 5.9), 54, WHITE, 8, -3)
        hud(ctx, lt, "DOM", "07:00" if lt > 5.9 else "07:00", 144 if lt < 5.9 else 168, 0.14, 0.08, 5.9, 6.8)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.2, S.pop(), 0.4), (5.9, S.boom(0.8), 0.6)]


# =============================================================================
# BLOQUE 8 · POR FIN A DORMIR (49.2 s)
# =============================================================================
class I_Cama(Scene):
    """Domingo noche. 168 horas. Te metes en la cama y te duermes antes de tocar la almohada."""
    t0, t1, trans = 0.0, 9.6, "open"
    B = Pose(x=800, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.6:
            return pose("mareado", self.B.copy(x=lerp(800, 1100, win(lt, 3.0, 5.6))), expr="mareado"), ()
        return pose("reposo", self.B.copy(x=-2000)), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True)

    def front(self, ctx, lt, jp):
        if lt < 5.6:
            tired(ctx, jp, 1.0)

    def mid(self, ctx, lt, jp):
        if lt > 5.6:
            lying(ctx, 1690, 715, 1.2, "dormido", lt)
            blanket(ctx)
            V.zzz(ctx, 1260, 560, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "168 HORAS", 960, 200, win(lt, 1.6, 2.0), 120, GOLD, 12, -4)
        hud(ctx, lt, "DOM", "23:00", 168, 0.08)

    def sfx(self):
        return [(1.6, S.boom(0.8), 0.6), (5.6, S.whoosh(0.5, False), 0.5), (6.0, S.pop(200, 300, 0.2), 0.4)]


class I_Deuda(Scene):
    """¿168 horas de sueño para recuperarte? No: no se devuelve hora a hora. La primera noche, quizá 12-14 horas."""
    t0, t1, trans = 9.6, 24.67, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.7:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("stop" if lt < 10.2 else "explicar_uno", self.B, expr="chulo" if lt < 10.2 else "hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 10.2:
            card(ctx, 1250, 420, win(lt, 0.3, 0.7), "¿168 HORAS DE SUEÑO?", None, 680, 150, 54)
            ban(ctx, 1250, 420, 200, win(lt, 4.7, 5.1))
        if lt > 10.2:
            V.alarm_clock(ctx, 1250, 720, 1.0 * back(win(lt, 10.2, 10.6)), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO SE DEVUELVE HORA A HORA", 1250, 200, win(lt, 7.3, 7.7) * (lt < 10.2), 54, WHITE, 8, -3)
        pop_text(ctx, "1.ª NOCHE: 12-14 H", 1250, 200, win(lt, 10.3, 10.7), 80, GOLD, 10, -3)
        hud(ctx, lt, "LUN", "09:00", 0, 0.08, 0.5, 10.2, 14.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (4.7, S.stamp_hit(), 0.7), (7.3, S.pop(), 0.4), (10.2, S.clink(2600, 0.2), 0.4)]


class I_REM(Scene):
    """El cerebro va directo a lo que más echó de menos: sueño profundo y mucha fase REM. Esa noche sueñas como nunca."""
    t0, t1, trans = 24.67, 37.3, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        lying(ctx, 1690, 715, 1.2, "dormido", lt)
        blanket(ctx)
        V.hypnogram(ctx, 140, 160, 1000, 420, ease(win(lt, 1.8, 7.0)), True)
        if lt > 9.4:
            for k in range(3):
                ctx.arc(1360 + k * 40, 560 - k * 50, 10 + k * 8, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
            u = back(win(lt, 9.6, 10.0))
            ctx.save(); ctx.translate(1520, 330); ctx.scale(u, u)
            rounded(ctx, -180, -110, 360, 220, 100); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            V.dolphin(ctx, 0, 10, 0.55, lt, False)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PROFUNDO + REM", 640, 660, win(lt, 5.5, 5.9), 70, GOLD, 10, -3)
        pop_text(ctx, "SUEÑAS COMO NUNCA", 960, 900, win(lt, 9.4, 9.8), 70, WHITE, 8, -3)
        hud(ctx, lt, "LUN", "02:00", 0, 0.5, 0.8, 0, 12.0)

    def sfx(self):
        return [(1.8, S.riser(4.0), 0.3), (5.5, S.pop(), 0.4), (9.4, S.pop(900, 1600), 0.4)]


class I_Deuda2(Scene):
    """Una vez no es lo mismo que dormir mal siempre: corazón, memoria y peso. La deuda de sueño se acaba pagando."""
    t0, t1, trans = 37.3, 49.25, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 9.6 else "stop", self.B, expr="hablando" if lt < 9.6 else "enfadado"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt)

    def mid(self, ctx, lt, jp):
        for i, (t, s, f) in enumerate(((4.4, "CORAZÓN", lambda c: V.heart_icon(c, 0, 0, 1.3)),
                                       (5.6, "MEMORIA", lambda c: V.brain(c, 0, 0, 0.5)),
                                       (6.8, "PESO", lambda c: V.scale_icon(c, 0, 0, 1.3)))):
            card(ctx, 900 + i * 360, 450, win(lt, t, t + 0.3), s, f, 320, 260, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1 VEZ ≠ SIEMPRE", 1250, 160, win(lt, 0.8, 1.2), 80, GOLD, 10, -3)
        stamp(ctx, "LA DEUDA SE PAGA", 1250, 800, win(lt, 9.6, 10.0), 90, RED, -6)
        hud(ctx, lt, "LUN", "12:00", 0, 0.8, 1.0, 0, 9.0)

    def sfx(self):
        return [(0.8, S.pop(), 0.4)] + [(t, S.pop(), 0.4) for t in (4.4, 5.6, 6.8)] + [(9.6, S.stamp_hit(), 0.8)]


# =============================================================================
# VEREDICTO (56.1 s)
# =============================================================================
class V_Cuentas(Scene):
    """Conducir como bebido, microsueños, media nevera, llorar con un anuncio, gatitos que no existen y olvidar frases."""
    t0, t1, trans = 0.0, 15.63, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("CONDUCIR COMO BEBIDO", "MICROSUEÑOS", "MEDIA NEVERA", "LLORAR CON UN ANUNCIO", "GATITOS QUE NO EXISTEN",
             "OLVIDAR FRASES")

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, bed=False)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 820, 110, 1000, 720, 30); ctx.set_source_rgba(0.96, 0.95, 0.98, 0.95); ctx.fill()
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.6 + i * 2.1, 2.0 + i * 2.1)
            if u <= 0:
                continue
            y = 200 + i * 110
            check(ctx, 900, y, 0.8, u, False)
            text_center(ctx, s, 1340, y + 16, 44, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "LUN", "12:00", 0, 1.0)

    def sfx(self):
        return [(1.6 + i * 2.1, S.pop(700 + i * 80, 1400), 0.5) for i in range(6)]


class V_Respuesta(Scene):
    """¿Qué pasaría si no durmieras en 7 días? Lo pasarías fatal. Y sería peligroso de verdad."""
    t0, t1, trans = 15.63, 24.3, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 5.0 else "stop", self.B, expr="pensativo" if lt < 5.0 else "enfadado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿QUÉ PASARÍA?", 1250, 200, win(lt, 2.0, 2.4), 100, WHITE, 12, -4)
        pop_text(ctx, "LO PASARÍAS FATAL", 1250, 380, win(lt, 5.0, 5.4), 90, GOLD, 12, -4)
        stamp(ctx, "PELIGROSO", 1250, 580, win(lt, 6.7, 7.1), 120, RED, -6)

    def sfx(self):
        return [(2.0, S.pop(), 0.4), (5.0, S.boom(0.6), 0.5), (6.7, S.stamp_hit(), 0.8)]


class V_Remedio(Scene):
    """El remedio es gratis: adultos, entre 7 y 9 horas; adolescentes, algo más."""
    t0, t1, trans = 24.3, 33.7, "whip"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.dormitorio(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 2.8, 3.2))
        if u > 0:
            ctx.save(); ctx.translate(1300, 380); ctx.scale(u, u)
            rounded(ctx, -260, -120, 520, 240, 30); ctx.set_source_rgb(0.35, 0.50, 0.85); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            text_center(ctx, "7-9 H", 0, 40, 130, WHITE, "Inter Display", outline=10)
            ctx.restore()
            text_center(ctx, "ADULTOS", 1300, 560, 44, WHITE, "Inter Display", outline=8)
        if lt > 7.2:
            pop_text(ctx, "ADOLESCENTES: MÁS", 1300, 660, win(lt, 7.2, 7.6), 56, GOLD, 8, -3)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "GRATIS", 1300, 160, win(lt, 0.4, 0.8), 110, (0.2, 0.7, 0.3), -6)

    def sfx(self):
        return [(0.4, S.stamp_hit(), 0.6), (2.8, S.pop(), 0.4), (7.2, S.pop(), 0.4)]


class V_CTA(Scene):
    """Like (menos que una siesta), suscríbete, próximo ¿Qué pasaría si...?: comida rápida, agujero en la Tierra o sin internet. A dormir."""
    t0, t1, trans = 33.7, 56.15, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.4:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 7.7:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.6, 4.2))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 18.7:
            return pose("pensando", self.B, expr="picaro"), ()
        if lt < 20.0:
            return pose("bostezar", self.B, expr="bostezo"), ()
        return pose("reposo", self.B.copy(x=-2000)), ()

    def bg(self, ctx, lt):
        if lt < 18.7:
            F.plato(ctx, lt, number=1, show_meter=False)
        else:
            V.dormitorio(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        if lt < 3.4:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 7.7:
            P.sub_button(ctx, 1280, 560, win(lt, 3.4, 3.7), win(lt, 4.1, 4.3))
        elif lt < 18.7:
            for i, s in enumerate(("COMIDA RÁPIDA 1 MES", "AGUJERO EN LA TIERRA", "1 SEMANA SIN INTERNET")):
                u = back(win(lt, 11.8 + i * 1.6, 12.2 + i * 1.6))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(1300, 380 + i * 170); ctx.scale(u, u)
                rounded(ctx, -330, -60, 660, 120, 24); ctx.set_source_rgb(0.96, 0.95, 0.98); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 44, INK, "Inter Display", outline=0)
                ctx.restore()
        elif lt > 20.0:
            lying(ctx, 1690, 715, 1.2, "dormido", lt)
            blanket(ctx)
            V.zzz(ctx, 1260, 560, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CUESTA MENOS QUE UNA SIESTA", 1200, 300, win(lt, 1.2, 1.6) * (lt < 3.4), 54, GOLD, 8, -3)
        pop_text(ctx, "PROBAMOS LOCURAS POR TI", 1280, 340, win(lt, 4.4, 4.8) * (lt < 7.7), 56, GOLD, 8, -3)
        pop_text(ctx, "¿PRÓXIMO «QUÉ PASARÍA SI…»?", 1300, 200, win(lt, 7.8, 8.2) * (lt < 18.7), 60, WHITE, 8, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 18.7, 19.0), 110, GOLD, 12, -4)
        if lt > 21.4:
            ctx.set_source_rgba(0, 0, 0, win(lt, 21.4, 22.3)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.4, S.pop(), 0.4), (4.2, S.pop(900, 1600), 0.6)] + \
            [(11.8 + i * 1.6, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(19.0, S.whoosh(0.4, False), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz9/b00_gancho.mp3", "salida/v9_gancho.mp4", [A_Despertador(), A_Siete(), A_Avances(), A_Bateria(), A_Titulo()]),
    "b01": ("salida/voz9/b01.mp3", "salida/v9_b01.mp4", [B_Hora1(), B_Adenosina(), B_Cafe(), B_Medianoche()]),
    "b02": ("salida/voz9/b02.mp3", "salida/v9_b02.mp4", [C_Borracho(), C_Micro(), C_Peligro(), C_Martes()]),
    "b03": ("salida/voz9/b03.mp3", "salida/v9_b03.mp4", [D_Hambre(), D_Humor(), D_Defensas(), D_Bateria()]),
    "b04": ("salida/voz9/b04.mp3", "salida/v9_b04.mp4", [E_Pared(), E_Tripp(), E_Colador(), E_Record()]),
    "b05": ("salida/voz9/b05.mp3", "salida/v9_b05.mp4", [F_Randy(), F_Turnos(), F_Final(), F_Duerme(), F_Guinness()]),
    "b06": ("salida/voz9/b06.mp3", "salida/v9_b06.mp4", [G_Limpieza(), G_Recuerdos(), G_Delfin(), G_Rojo()]),
    "b07": ("salida/voz9/b07.mp3", "salida/v9_b07.mp4", [H_Ratas(), H_IFF(), H_Trozos(), H_Dias()]),
    "b08": ("salida/voz9/b08.mp3", "salida/v9_b08.mp4", [I_Cama(), I_Deuda(), I_REM(), I_Deuda2()]),
    "b99": ("salida/voz9/b99_veredicto.mp3", "salida/v9_b99.mp4", [V_Cuentas(), V_Respuesta(), V_Remedio(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
