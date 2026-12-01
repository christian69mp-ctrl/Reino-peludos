"""Vídeo 10 · Los 10 trabajos más asquerosos de la historia (serie de rankings de Jager stickman).

Uso: python3 tools/v10_escenas.py gancho|n10..n01|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import kid  # noqa: E402
from v4_comun import ARM_L, ARM_R, S, Scene, check, main  # noqa: E402
from jager import Pose, pose, reach, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3, v4 as V4, v5 as V5, v8 as V8, v9 as V9, v10 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)

M.MUSIC = "polka_asco"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
GREEN = (0.55, 0.85, 0.35)
LEVEL = {None: 0.0, 10: 0.1, 9: 0.2, 8: 0.3, 7: 0.42, 6: 0.5, 5: 0.6, 4: 0.72, 3: 0.82, 2: 0.92, 1: 1.0}
PREV = {10: None, 9: 10, 8: 9, 7: 8, 6: 7, 5: 6, 4: 5, 3: 4, 2: 3, 1: 2}


def hud(ctx, lt, n, asco, asco_to=None, t0=0.0, t1=0.8):
    V.rank_chip(ctx, 190, 80, n)
    v = asco if asco_to is None else lerp(asco, asco_to, ease(win(lt, t0, t1)))
    V.asco_meter(ctx, 140, 990, 380, v, lt)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=36, col=(0.97, 0.95, 0.88)):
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


def gloves(ctx, jp, col=(1.0, 0.85, 0.15)):
    jj = world_joints(jp)
    for sd in ("l", "r"):
        x, y = jj[f"hand_{sd}"]
        ctx.arc(x, y, 15 * jp.scale, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()


def water_front(ctx, y, lt, col=(0.30, 0.42, 0.30), alpha=0.85):
    ctx.move_to(0, y)
    for k in range(25):
        ctx.line_to(k * 80, y + 8 * math.sin(lt * 2 + k * 0.8))
    ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path(); ctx.set_source_rgba(*col, alpha); ctx.fill()


def intro(n, titulo, bg, t1, expr="asco"):
    """Escena de entrada de cada puesto: medalla + nombre del trabajo."""
    class I(Scene):
        t0, trans = 0.0, "flash"
        B = Pose(x=420, ground=900, scale=1.8)

        def jager(self, lt):
            return pose("sorpresa" if lt < 1.2 else "facepalm", self.B, expr="sorprendido" if lt < 1.2 else expr), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def cam(self, lt):
            return 960, 540, lerp(1.15, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 10 * (1 - win(lt, 0, 0.4)))

        def mid(self, ctx, lt, jp):
            V.rank_badge(ctx, 1280, 400, n, win(lt, 0.0, 0.45))

        def ui(self, ctx, lt, jp):
            pop_text(ctx, titulo, 1280, 720, win(lt, 1.1, 1.5), 74 if len(titulo) < 26 else 60, WHITE, 12, -3)
            hud(ctx, lt, n, LEVEL[PREV[n]])

        def sfx(self):
            return [(0.0, S.boom(1.0), 0.8), (1.1, S.pop(), 0.5)]
    I.t1 = t1
    I.__name__ = f"I{n:02d}"
    return I()


# =============================================================================
# GANCHO (37.1 s)
# =============================================================================
class G_Trabajo(Scene):
    """¿Crees que tu trabajo es malo? ¿Jefe insoportable, madrugar? Espera a ver esto."""
    t0, t1, trans = 0.0, 7.13, "open"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.6:
            return pose("aburrido" if False else "triste", self.B, expr="aburrido"), ()
        return pose("stop", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V9.oficina(ctx, lt)

    def mid(self, ctx, lt, jp):
        if 1.8 < lt < 5.6:
            kid(ctx, 1000, 900, lt, 1.7, -1, "gritando", "jarras", "nast")
            V9.alarm_clock(ctx, 1560, 380, 0.8 * back(win(lt, 3.6, 4.0)), lt, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿TU TRABAJO ES MALO?", 1250, 150, win(lt, 0.0, 0.4) * (lt < 5.6), 74, WHITE, 10, -3)
        pop_text(ctx, "ESPERA A VER ESTO", 1250, 200, win(lt, 5.6, 6.0), 90, GOLD, 12, -4)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.8, S.stamp_hit(), 0.4), (3.6, S.clink(2600, 0.2), 0.4), (5.6, S.whoosh(0.6), 0.6)]


class G_Top(Scene):
    """Los diez trabajos más asquerosos de la historia: reales, y muchas veces por una miseria."""
    t0, t1, trans = 7.13, 16.97, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 6.8 else "encogerse", self.B, expr="feliz" if lt < 6.8 else "triste"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt > 6.8:
            for k in range(3):
                u = ease_out(win(lt, 6.9 + k * 0.25, 7.6 + k * 0.25))
                V.coin(ctx, 1200 + k * 110, lerp(-50, 760, u), 40, "¢")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOP 10", 1250, 190, win(lt, 0.0, 0.4), 160, GOLD, 16, -5)
        pop_text(ctx, "TRABAJOS MÁS ASQUEROSOS", 1250, 340, win(lt, 0.6, 1.0), 70, WHITE, 10, -3)
        pop_text(ctx, "DE LA HISTORIA", 1250, 440, win(lt, 1.1, 1.5), 70, WHITE, 10, -3)
        stamp(ctx, "REALES", 1250, 600, win(lt, 4.0, 4.4) * (lt < 6.8), 100, RED, -6)
        pop_text(ctx, "UNA MISERIA", 1250, 620, win(lt, 7.0, 7.4), 80, RED, 10, -3)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.0, S.boom(1.0), 0.7), (0.6, S.pop(), 0.4), (4.0, S.stamp_hit(), 0.6), (6.9, S.coins(3), 0.4)]


class G_Avance(Scene):
    """Sanguijuelas, lavar ropa con pis, ayudar a un rey a ir al baño... y el Nº 1 te quitará las ganas de comer."""
    t0, t1, trans = 16.97, 27.93, "whip"
    B = Pose(x=320, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 7.8 else "facepalm", self.B, expr="hablando" if lt < 7.8 else "asco"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        card(ctx, 820, 430, win(lt, 0.3, 0.7), "SANGUIJUELAS", lambda c: V.jar(c, 0, 10, 0.75, "leeches", lt=lt), 330, 330, 34)
        card(ctx, 1180, 430, win(lt, 2.6, 3.0), "LAVAR CON PIS", lambda c: V.jar(c, 0, 10, 0.75, "pee"), 330, 330, 34)
        card(ctx, 1540, 430, win(lt, 4.6, 5.0), "EL BAÑO DEL REY", lambda c: V.close_stool(c, 0, 110, 0.6), 330, 330, 34)

        def q(c):
            text_center(c, "?", 0, 60, 200, RED, "Inter Display", outline=0)
        card(ctx, 1180, 800, win(lt, 7.9, 8.3), "Nº 1", q, 300, 260, 50, (1.0, 0.85, 0.8))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.6, S.pop(600, 1200), 0.4), (4.6, S.pop(700, 1400), 0.4), (7.9, S.boom(0.8), 0.6)]


class G_Medidor(Scene):
    """Hoy no hay barra de vida: hay asquerómetro. Empieza en cero."""
    t0, t1, trans = 27.93, 34.8, "glitch"
    B = Pose(x=400, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 2.6:
            ctx.save(); ctx.translate(1250, 500); ctx.scale(1.8, 1.8); V4.life_bar(ctx, -190, -23, 380, 1.0); ctx.restore()
            ban(ctx, 1250, 520, 260, win(lt, 1.2, 1.6))
        else:
            u = back(win(lt, 2.6, 3.0))
            ctx.save(); ctx.translate(1300, 520); ctx.scale(2.0 * u, 2.0 * u)
            V.asco_meter(ctx, -190, -28, 380, 0.25 * math.sin(math.pi * win(lt, 3.2, 4.6)), lt)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ASQUERÓMETRO", 1300, 300, win(lt, 2.7, 3.1), 90, GREEN, 12, -4)
        pop_text(ctx, "EMPIEZA EN 0", 1300, 740, win(lt, 4.3, 4.7), 64, WHITE, 8, -3)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(1.2, S.stamp_hit(), 0.6), (2.6, S.pop(), 0.4), (3.2, S.riser(1.4), 0.3)]


class G_Guantes(Scene):
    """Ponte los guantes. Empezamos."""
    t0, t1, trans = 34.8, 37.15, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("biceps", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def front(self, ctx, lt, jp):
        if lt > 0.3:
            gloves(ctx, jp)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "EMPEZAMOS", 1300, 400, win(lt, 1.2, 1.6), 120, GREEN, -6)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.3, S.pop(200, 400, 0.12), 0.6), (0.6, S.pop(200, 400, 0.12), 0.6), (1.2, S.stamp_hit(), 0.8)]


# =============================================================================
# Nº 10 · RECOLECTOR DE SANGUIJUELAS (44.1 s)
# =============================================================================
class S10a(Scene):
    """Siglo XIX: sanguijuelas para dolor de cabeza, fiebre, inflamación. Sacar sangre "curaba". Francia: decenas de millones al año."""
    t0, t1, trans = 3.4, 17.3, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 7.5 else "flipando", self.B, expr="hablando" if lt < 7.5 else "flipando"), ()

    def bg(self, ctx, lt):
        V9.consulta(ctx, lt) if hasattr(V9, "consulta") else V.consulta(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.jar(ctx, 1000, 560, 1.4, "leeches", "SANGUIJUELAS", lt)
        for i, (t, s) in enumerate(((4.3, "DOLOR DE CABEZA"), (5.4, "FIEBRE"), (6.3, "INFLAMACIÓN"))):
            card(ctx, 1500, 250 + i * 130, win(lt, t, t + 0.3) * (lt < 9.9), s, None, 420, 100, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIGLO XIX", 1250, 130, win(lt, 0.1, 0.5) * (lt < 4.3), 80, GOLD, 10, -3)
        pop_text(ctx, "¿SACAR SANGRE = CURAR?", 1450, 300, win(lt, 7.5, 7.9) * (lt < 9.9), 60, WHITE, 8, -3)
        pop_text(ctx, "FRANCIA: DECENAS DE MILLONES / AÑO", 1250, 900, win(lt, 9.9, 10.3), 54, GOLD, 8, -3)
        hud(ctx, lt, 10, 0.0)

    def sfx(self):
        return [(0.1, S.pop(), 0.4)] + [(t, S.pop(), 0.3) for t in (4.3, 5.4, 6.3)] + [(7.5, S.glitch_sfx(0.3), 0.4), (9.9, S.coins(4), 0.4)]


class S10b(Scene):
    """¿De dónde salían? De las charcas: te metías descalzo y esperabas a que se te pegaran. Luego te las quitabas una a una."""
    t0, t1, trans = 17.3, 31.37, "zoom"
    B = Pose(x=1000, ground=930, scale=1.8)

    def jager(self, lt):
        if lt < 6.3:
            return pose("pensando" if lt < 2.5 else "explicar", self.B, expr="pensativo" if lt < 2.5 else "nervioso"), ()
        if lt < 11.0:
            return pose("miedo", self.B, expr="asustado"), ()
        p = self.B.copy(expr="asco")
        return reach(p, "r", (1080, 860)), ARM_R

    def bg(self, ctx, lt):
        V.charca(ctx, lt)

    def front(self, ctx, lt, jp):
        water_front(ctx, 830, lt)
        jj = world_joints(jp)
        for k in range(5):
            u = win(lt, 6.4 + k * 0.7, 6.8 + k * 0.7)
            if u <= 0 or (lt > 11.5 and k == 0):
                continue
            sd = "l" if k % 2 else "r"
            kx, ky = jj[f"knee_{sd}"]
            V.leech(ctx, kx + (k - 2) * 6, ky + 20 + k * 8, 0.5 * u, lt + k, 1.3)
        if lt > 11.5:
            V.jar(ctx, 1400, 700, 0.8, "leeches", lt=lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DE LAS CHARCAS", 1250, 160, win(lt, 1.2, 1.6) * (lt < 6.3), 80, WHITE, 10, -3)
        pop_text(ctx, "DESCALZO Y A ESPERAR", 1250, 160, win(lt, 6.3, 6.7) * (lt < 11.0), 70, GOLD, 10, -3)
        pop_text(ctx, "UNA A UNA", 1250, 160, win(lt, 11.0, 11.4), 80, WHITE, 10, -3)
        hud(ctx, lt, 10, 0.0)

    def sfx(self):
        return [(1.2, S.pop(), 0.4), (6.3, S.whoosh(0.4), 0.4)] + [(6.4 + k * 0.7, S.pop(300, 500, 0.06), 0.4) for k in range(5)] + \
            [(11.5, S.pop(200, 300, 0.1), 0.6)]


class S10c(Scene):
    """Muchas recolectoras eran mujeres pobres: perdían sangre e infecciones. Tú: un poco de sangre y bastante dignidad."""
    t0, t1, trans = 31.37, 44.15, "whip"
    B = Pose(x=1300, ground=930, scale=1.8)

    def jager(self, lt):
        return pose("triste" if lt < 6.0 else "facepalm", self.B, expr="triste" if lt < 6.0 else "asco"), ()

    def bg(self, ctx, lt):
        V.charca(ctx, lt)

    def mid(self, ctx, lt, jp):
        kid(ctx, 520, 930, lt, 1.6, 1, "triste", None, "abuela")
        kid(ctx, 820, 930, lt, 1.5, 1, "triste", None, "harapos")

    def front(self, ctx, lt, jp):
        water_front(ctx, 830, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MUJERES POBRES", 700, 260, win(lt, 0.2, 0.6) * (lt < 6.0), 70, WHITE, 10, -3)
        pop_text(ctx, "SANGRE + INFECCIONES", 700, 370, win(lt, 2.4, 2.8) * (lt < 6.0), 60, RED, 8, -3)
        pop_text(ctx, "DIGNIDAD −100", 1300, 260, win(lt, 6.2, 6.6), 80, RED, 10, -4)
        hud(ctx, lt, 10, 0.0, LEVEL[10], 6.0, 7.5)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (2.4, S.pop(400, 700), 0.4), (6.2, S.stamp_hit(), 0.6), (10.5, S.riser(1.2), 0.3)]


# =============================================================================
# Nº 9 · RECOLECTOR DE CACA DE PERRO (45.9 s)
# =============================================================================
class S09a(Scene):
    """Londres, siglo XIX: «pure finder», buscador de pureza. ¿Qué buscaban? Excrementos de perro."""
    t0, t1, trans = 3.53, 15.43, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 8.5:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("flipando", self.B, expr="flipando"), ()

    def bg(self, ctx, lt):
        V.calle_victoriana(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 9.7:
            for k, (x, y) in enumerate(((1000, 900), (1350, 930), (1650, 890))):
                u = back(win(lt, 9.8 + k * 0.3, 10.2 + k * 0.3))
                if u > 0:
                    V.poo(ctx, x, y, 0.8 * u, lt + k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LONDRES · SIGLO XIX", 1250, 150, win(lt, 0.0, 0.4) * (lt < 4.9), 70, WHITE, 10, -3)
        pop_text(ctx, "«PURE FINDER»", 1250, 160, win(lt, 4.9, 5.3), 100, GOLD, 12, -4)
        pop_text(ctx, "BUSCADOR DE PUREZA ✨", 1250, 290, win(lt, 6.2, 6.6) * (lt < 8.5), 60, WHITE, 8, -3)
        pop_text(ctx, "¿PUREZA? NO…", 1250, 290, win(lt, 8.5, 8.9), 70, RED, 10, -3)
        hud(ctx, lt, 9, LEVEL[10])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.9, S.boom(0.6), 0.5), (6.2, S.pop(900, 1600), 0.4), (8.5, S.glitch_sfx(0.3), 0.5)] + \
            [(9.8 + k * 0.3, S.pop(150, 250, 0.12), 0.6) for k in range(3)]


class S09b(Scene):
    """Con cubo y guante recogían cacas y las vendían a las curtidurías: ablandaban pieles para guantes y libros."""
    t0, t1, trans = 15.43, 33.8, "zoom"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.6:
            p = self.B.copy(expr="asco")
            return reach(p, "r", (900, 860)), ARM_R
        return pose("explicar", self.B.copy(x=420), expr="hablando"), ()

    def bg(self, ctx, lt):
        V.calle_victoriana(ctx, lt) if lt < 5.6 else V.curtiduria(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 5.6:
            V.bucket(ctx, 520, 880, 0.9)
            if lt < 3.0:
                V.poo(ctx, 920, 900, 0.7, lt)
        else:
            V.stink(ctx, 1100, 820, lt)
            V.stink(ctx, 1500, 820, lt)

    def front(self, ctx, lt, jp):
        if lt < 5.6:
            gloves(ctx, jp, (0.55, 0.40, 0.25))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CUBO + GUANTE (CON SUERTE)", 1250, 160, win(lt, 0.3, 0.7) * (lt < 5.6), 60, WHITE, 8, -3)
        pop_text(ctx, "CURTIDURÍAS", 1250, 120, win(lt, 5.7, 6.1), 90, GOLD, 10, -3)
        pop_text(ctx, "PIELES BLANDITAS", 1250, 560, win(lt, 10.0, 10.4) * (lt < 13.0), 60, WHITE, 8, -3)
        pop_text(ctx, "→ GUANTES Y LIBROS", 1250, 560, win(lt, 13.0, 13.4), 60, WHITE, 8, -3)
        hud(ctx, lt, 9, LEVEL[10])

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (3.0, S.pop(150, 250, 0.12), 0.6), (5.7, S.whoosh(0.5), 0.4), (10.0, S.pop(), 0.4), (13.0, S.pop(), 0.4)]


class S09c(Scene):
    """La mejor pagada: la seca y blanquecina. Había expertos. La próxima vez que toques un libro antiguo... no lo huelas."""
    t0, t1, trans = 33.8, 45.95, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.8:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        p = self.B.copy(expr="asco" if lt > 9.8 else "picaro")
        return reach(p, "r", (620, 560)), ARM_R

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=9, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 5.8:
            V.poo(ctx, 1250, 650, 2.0 * back(win(lt, 0.6, 1.0)), lt, True, (0.92, 0.90, 0.82))
            pop_text(ctx, "+ $$$", 1550, 450, win(lt, 1.4, 1.8), 80, GOLD, 10, -3)

    def front(self, ctx, lt, jp):
        if lt > 5.8:
            jj = world_joints(jp)
            V.old_book(ctx, jj["hand_r"][0] + 40, jj["hand_r"][1] - 20, 0.7)
            if lt > 9.8:
                V.stink(ctx, jj["hand_r"][0] + 40, jj["hand_r"][1] - 100, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SECA Y BLANQUECINA", 1250, 180, win(lt, 0.6, 1.0) * (lt < 5.8), 70, WHITE, 10, -3)
        pop_text(ctx, "EXPERTOS", 1250, 900, win(lt, 3.8, 4.2) * (lt < 5.8), 80, GOLD, 10, -3)
        pop_text(ctx, "NO LO HUELAS", 1300, 260, win(lt, 10.3, 10.7), 90, RED, 10, -4)
        hud(ctx, lt, 9, LEVEL[10], LEVEL[9], 10.3, 11.6)

    def sfx(self):
        return [(0.6, S.pop(150, 250, 0.12), 0.6), (1.4, S.coins(3), 0.4), (3.8, S.pop(), 0.4), (10.3, S.stamp_hit(), 0.6)]


# =============================================================================
# Nº 8 · CAZADOR DE RATAS (47.0 s)
# =============================================================================
class S08a(Scene):
    """Ratas por todas partes: casas, almacenes, barcos. A mano, con hurones, con perros o con trampas."""
    t0, t1, trans = 3.0, 15.93, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 9.5:
            return pose("miedo", self.B.copy(hip_lift=abs(math.sin(lt * 7)) * 18 if lt > 1.0 else 0), expr="asustado"), ()
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.calle_victoriana(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        if lt < 9.5:
            for k in range(7):
                x = (k * 300 + lt * (200 + 40 * k)) % 2300 - 200
                V.rat(ctx, x, 920 + (k % 3) * 40, 0.7, lt + k, 1 if k % 2 else -1)
        else:
            card(ctx, 900, 450, win(lt, 9.6, 9.9), "A MANO", None, 280, 110, 40)
            card(ctx, 1220, 450, win(lt, 10.3, 10.6), "HURONES", lambda c: V.ferret(c, 0, 20, 0.6, lt), 280, 220, 36)
            card(ctx, 1540, 450, win(lt, 11.0, 11.3), "PERROS", lambda c: V8.wolf(c, 0, 80, 0.4, lt, 1, 0, 1.0, (0.65, 0.45, 0.25)), 280, 220, 36)
            card(ctx, 1220, 750, win(lt, 11.6, 11.9), "TRAMPAS", None, 280, 110, 40)

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((4.2, "CASAS"), (5.3, "ALMACENES"), (6.4, "BARCOS"))):
            pop_text(ctx, s, 900 + i * 380, 200, win(lt, t, t + 0.3) * (lt < 9.5), 60, WHITE, 8, -3)
        hud(ctx, lt, 8, LEVEL[9])

    def sfx(self):
        return [(1.0, S.cat_growl(0.6), 0.3)] + [(t, S.pop(), 0.4) for t in (4.2, 5.3, 6.4, 9.6, 10.3, 11.0, 11.6)]


class S08b(Scene):
    """Jack Black, «cazador de ratas de la reina Victoria»: uniforme, cinturón con ratas de hierro y mil mordiscos."""
    t0, t1, trans = 15.93, 31.0, "zoom"
    show_jager = True
    B = Pose(x=380, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("sorpresa" if lt < 5.5 else "explicar_uno", self.B, expr="sorprendido" if lt < 5.5 else "hablando"), ()

    def bg(self, ctx, lt):
        V.calle_victoriana(ctx, lt, fog=0.2)

    def mid(self, ctx, lt, jp):
        p = kid(ctx, 1150, 900, lt, 1.9, -1, "chulo", "jarras" if lt < 10.0 else "presentar", "nast")
        V.rat_belt(ctx, p)
        jj = world_joints(p)
        if lt > 10.0:
            for k in range(4):
                bx, by = jj["hand_r"][0] + (k - 1.5) * 18, jj["hand_r"][1] - 10 + (k % 2) * 14
                ctx.arc(bx, by, 5, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.1, 0.1); ctx.fill()
        V.rat(ctx, 1500, 880, 0.9, lt, -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "JACK BLACK", 1250, 150, win(lt, 0.2, 0.6), 100, GOLD, 12, -4)
        pop_text(ctx, "«CAZADOR DE RATAS DE LA REINA»", 1250, 260, win(lt, 1.4, 1.8) * (lt < 5.5), 50, WHITE, 8, -3)
        pop_text(ctx, "CINTURÓN DE RATAS DE HIERRO", 1250, 260, win(lt, 5.6, 6.0) * (lt < 10.0), 50, WHITE, 8, -3)
        pop_text(ctx, "MORDISCOS: INCONTABLES", 1250, 260, win(lt, 10.0, 10.4), 54, RED, 8, -3)
        hud(ctx, lt, 8, LEVEL[9])

    def sfx(self):
        return [(0.2, S.boom(0.6), 0.5), (1.4, S.pop(), 0.4), (5.6, S.clink(1500, 0.3), 0.4), (10.0, S.stamp_hit(), 0.5)]


class S08c(Scene):
    """Muchas ratas se vendían vivas para apuestas: un perro debía matar el máximo en el menor tiempo. Asquerómetro subiendo."""
    t0, t1, trans = 31.0, 47.05, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 11.0:
            return pose("facepalm", self.B, expr="asco"), ()
        return pose("senalar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=8, show_meter=False) if lt < 13.0 else V5.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 13.0:
            ctx.save(); ctx.translate(1250, 650)
            ctx.save(); ctx.scale(1, 0.4); ctx.arc(0, 0, 450, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.save(); ctx.scale(1, 0.4); ctx.arc(0, 0, 400, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.75, 0.65, 0.45); ctx.fill()
            ctx.restore()
            for k in range(6):
                a = lt * (1.5 + 0.2 * k) + k
                V.rat(ctx, 1250 + math.cos(a) * 300, 660 + math.sin(a) * 100, 0.6, lt + k, 1 if math.sin(a) > 0 else -1)
            for k in range(4):
                V.coin(ctx, 900 + k * 230, lerp(-60, 300 + (k % 2) * 40, ease_out(win(lt, 4.0 + k * 0.2, 4.8 + k * 0.2))), 34, "$")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LO MÁS TURBIO", 1250, 150, win(lt, 0.0, 0.4) * (lt < 3.7), 80, RED, 10, -3)
        pop_text(ctx, "APUESTAS", 1250, 150, win(lt, 3.8, 4.2) * (lt < 13.0), 100, GOLD, 12, -4)
        pop_text(ctx, "ROMA…", 1250, 180, win(lt, 13.1, 13.5), 110, GOLD, 12, -4)
        hud(ctx, lt, 8, LEVEL[9], LEVEL[8], 11.0, 12.4)

    def sfx(self):
        return [(0.0, S.stamp_hit(), 0.4), (3.8, S.coins(5), 0.5), (11.0, S.riser(1.2), 0.3), (13.1, S.whoosh(0.5), 0.5)]


# =============================================================================
# Nº 7 · LAVANDERO ROMANO (44.0 s)
# =============================================================================
class S07a(Scene):
    """En Roma la lana se lavaba con pis: la orina tiene amoniaco, que quita grasa y suciedad."""
    t0, t1, trans = 3.0, 13.4, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.1:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("flipando" if lt < 5.8 else "explicar", self.B, expr="flipando" if lt < 5.8 else "hablando"), ()

    def bg(self, ctx, lt):
        V.fullonica(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 4.0:
            V.jar(ctx, 1250, 700, 1.3 * back(win(lt, 4.0, 4.4)), "pee", "ORINA")
        if lt > 5.8:
            u = back(win(lt, 5.8, 6.2))
            ctx.save(); ctx.translate(1600, 450); ctx.scale(u, u)
            ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.95, 1.0); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "NH₃", 0, 22, 70, INK, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN JABÓN", 1250, 150, win(lt, 0.0, 0.4) * (lt < 4.1), 90, WHITE, 10, -3)
        pop_text(ctx, "CON PIS", 1250, 150, win(lt, 4.1, 4.4), 110, (0.95, 0.85, 0.3), 12, -4)
        pop_text(ctx, "AMONIACO", 1600, 620, win(lt, 6.0, 6.4), 60, WHITE, 8, -3)
        hud(ctx, lt, 7, LEVEL[8])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.1, S.boom(0.6), 0.6), (5.8, S.pop(800, 1500), 0.4)]


class S07b(Scene):
    """Los bataneros pisaban la ropa en tinas de orina durante horas, como quien pisa uvas. Pero no era vino."""
    t0, t1, trans = 13.4, 24.27, "zoom"
    B = Pose(x=960, ground=760, scale=1.7)

    def jager(self, lt):
        h = abs(math.sin(lt * 5)) * 40 if lt > 2.2 else 0
        return pose("celebrar" if lt < 8.3 else "facepalm", self.B.copy(hip_lift=h if lt < 8.3 else 0),
                    expr="estrella" if lt < 8.3 else "asco"), ()

    def bg(self, ctx, lt):
        V.fullonica(ctx, lt)

    def mid(self, ctx, lt, jp):
        kid(ctx, 360, 900, lt, 1.6, 1, "feliz", "pulgar_arriba", "romano")

    def front(self, ctx, lt, jp):
        V.tub_pee(ctx, 960, 940, 1.2, lt, 1.0 if 2.2 < lt < 8.3 and math.sin(lt * 5) < -0.6 else 0.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BATANEROS", 1450, 160, win(lt, 0.0, 0.4) * (lt < 2.3), 90, GOLD, 10, -3)
        pop_text(ctx, "HORAS PISANDO", 1450, 160, win(lt, 2.3, 2.7) * (lt < 8.3), 80, WHITE, 10, -3)
        pop_text(ctx, "…NO ES VINO", 1450, 160, win(lt, 8.4, 8.8), 90, (0.95, 0.85, 0.3), 12, -4)
        hud(ctx, lt, 7, LEVEL[8])

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(2.3 + i * 0.63, S.pop(200, 350, 0.08), 0.5) for i in range(9)] + [(8.4, S.glitch_sfx(0.3), 0.5)]


class S07c(Scene):
    """Vasijas en la calle para recoger pis. Vespasiano le puso impuesto: «el dinero no huele». El trabajo, sí."""
    t0, t1, trans = 24.27, 44.05, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 18.0:
            return pose("explicar" if lt < 5.3 else "presentar", self.B, expr="hablando"), ()
        return pose("facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V5.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k, x in enumerate((780, 980)):
            V.amphora(ctx, x, 800, 0.9 * back(win(lt, 1.9 + k * 0.4, 2.3 + k * 0.4)))
        if lt > 5.3:
            p = kid(ctx, 1450, 900, lt, 1.8, -1, "chulo" if lt < 10.3 else "picaro", "jarras" if lt < 10.3 else "senalar", "amo")
            jj = world_joints(p)
            hx, hy = jj["head"]
            for k in range(7):
                a = math.pi * (1.1 + 0.8 * k / 6)
                V8._ell(ctx, hx + math.cos(a) * 60, hy + math.sin(a) * 50 - 10, 18, 9)
                ctx.set_source_rgb(0.3, 0.6, 0.25); ctx.fill()
        if lt > 10.3:
            for k in range(4):
                V.coin(ctx, 1100 + k * 90, lerp(-60, 600, ease_out(win(lt, 10.4 + k * 0.2, 11.2 + k * 0.2))), 34, "$")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VASIJAS EN LA CALLE", 1250, 150, win(lt, 1.9, 2.3) * (lt < 5.3), 70, WHITE, 10, -3)
        pop_text(ctx, "VESPASIANO", 1250, 150, win(lt, 5.4, 5.8) * (lt < 10.3), 90, GOLD, 10, -3)
        pop_text(ctx, "IMPUESTO AL PIS", 1250, 250, win(lt, 6.6, 7.0) * (lt < 10.3), 64, WHITE, 8, -3)
        pop_text(ctx, "«PECUNIA NON OLET»", 1250, 150, win(lt, 16.4, 16.8), 76, GOLD, 10, -3)
        pop_text(ctx, "EL DINERO NO HUELE", 1250, 250, win(lt, 16.6, 17.0), 60, WHITE, 8, -3)
        stamp(ctx, "EL TRABAJO, SÍ", 1250, 440, win(lt, 18.1, 18.5), 90, RED, -6)
        hud(ctx, lt, 7, LEVEL[8], LEVEL[7], 18.1, 19.4)

    def sfx(self):
        return [(1.9, S.pop(), 0.4), (5.4, S.boom(0.6), 0.5), (6.6, S.coins(3), 0.4), (16.4, S.pop(), 0.4), (18.1, S.stamp_hit(), 0.7)]


# =============================================================================
# Nº 6 · MOZO DEL RETRETE DEL REY (46.7 s)
# =============================================================================
class S06a(Scene):
    """Enrique VIII: el «Groom of the Stool», el mozo del taburete... y el taburete era el retrete del rey."""
    t0, t1, trans = 3.53, 14.83, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.6:
            return pose("presentar", self.B, expr="hablando"), ()
        return pose("flipando", self.B, expr="flipando"), ()

    def bg(self, ctx, lt):
        V.palacio_tudor(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.king(ctx, 1050, 900, lt, 1.8, -1, "chulo", "jarras")
        if lt > 8.0:
            u = back(win(lt, 8.0, 8.4))
            ctx.save(); ctx.translate(1550, 900); ctx.scale(u, u); V.close_stool(ctx, 0, 0, 1.0); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ENRIQUE VIII", 1250, 140, win(lt, 0.4, 0.8) * (lt < 4.4), 90, GOLD, 10, -3)
        pop_text(ctx, "«GROOM OF THE STOOL»", 1250, 140, win(lt, 4.4, 4.8) * (lt < 8.0), 70, WHITE, 10, -3)
        pop_text(ctx, "= EL RETRETE DEL REY", 1300, 140, win(lt, 8.6, 9.0), 70, (0.95, 0.85, 0.3), 10, -3)
        hud(ctx, lt, 6, LEVEL[7])

    def sfx(self):
        return [(0.4, S.boom(0.8), 0.5), (4.4, S.pop(), 0.4), (8.0, S.pop(200, 350, 0.1), 0.5), (8.6, S.glitch_sfx(0.3), 0.4)]


class S06b(Scene):
    """Acompañar al rey al baño, tenerlo todo preparado y ayudarle en lo que hiciera falta. En TODO."""
    t0, t1, trans = 14.83, 23.63, "zoom"
    B = Pose(x=1250, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 6.2:
            p = self.B.copy(expr="nervioso")
            return reach(p, "l", (1150, 620)).copy(hand_l="abierta"), ARM_L
        return pose("facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.palacio_tudor(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.close_stool(ctx, 800, 900, 1.0)
        V.king(ctx, 800, 660, lt, 1.5, 1, "picaro", None)

    def front(self, ctx, lt, jp):
        if lt < 6.2:
            jj = world_joints(jp)
            rounded(ctx, jj["hand_l"][0] - 40, jj["hand_l"][1] - 10, 80, 120, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TODO PREPARADO", 1350, 150, win(lt, 1.2, 1.6) * (lt < 6.2), 70, WHITE, 10, -3)
        stamp(ctx, "EN TODO", 1350, 200, win(lt, 6.4, 6.8), 120, RED, -6)
        hud(ctx, lt, 6, LEVEL[7])

    def sfx(self):
        return [(1.2, S.pop(), 0.4), (6.4, S.stamp_hit(), 0.8)]


class S06c(Scene):
    """El puesto más deseado: los nobles se peleaban por él. Secretos, favores y muchísimo poder. Si tenías estómago."""
    t0, t1, trans = 23.63, 46.75, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.8:
            return pose("sorpresa", self.B, expr="sorprendido"), ()
        if lt < 16.4:
            p = self.B.copy(x=1150, expr="picaro")
            return pose("shh", p, expr="picaro"), ()
        return pose("celebrar", self.B.copy(x=700), expr="estrella"), ()

    def bg(self, ctx, lt):
        V.palacio_tudor(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.8:
            for k, x in enumerate((900, 1150, 1400, 1650)):
                sh = 10 * math.sin(lt * 12 + k)
                kid(ctx, x + sh, 900, lt, 1.5, -1 if k % 2 else 1, "enfadado", "stop" if k % 2 else "biceps", "amo")
            P.sparks(ctx, 1275, 500, (lt * 2) % 1, 10, int(lt * 3))
        elif lt < 16.4:
            V.king(ctx, 1500, 900, lt, 1.7, -1, "feliz", None)
            for k in range(3):
                u = (lt * 0.7 + k / 3) % 1
                text_center(ctx, "🤫" if k == 0 else "…", 1320, 520 - 100 * u, 50, WHITE, "Inter Display", outline=6, alpha=1 - u)
        else:
            for k in range(10):
                u = ease_out(win(lt, 16.5 + k * 0.12, 17.3 + k * 0.12))
                V.coin(ctx, 1000 + (k % 5) * 160, lerp(-80, 700 + (k // 5) * 90, u), 38, "$")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL PUESTO MÁS DESEADO", 1250, 150, win(lt, 1.8, 2.2) * (lt < 7.8), 70, GOLD, 10, -3)
        pop_text(ctx, "SECRETOS Y FAVORES", 1100, 150, win(lt, 11.2, 11.6) * (lt < 16.4), 70, WHITE, 10, -3)
        pop_text(ctx, "PODER", 1300, 200, win(lt, 16.5, 16.9), 140, GOLD, 14, -5)
        pop_text(ctx, "SI TENÍAS ESTÓMAGO", 1300, 380, win(lt, 21.5, 21.9), 60, WHITE, 8, -3)
        hud(ctx, lt, 6, LEVEL[7], LEVEL[6], 21.5, 22.8)

    def sfx(self):
        return [(0.0, S.boom(0.5), 0.4), (1.8, S.pop(), 0.4), (7.8, S.whoosh(0.5), 0.4), (11.2, S.pop(), 0.4),
                (16.5, S.coins(8), 0.6), (21.5, S.pop(), 0.4)]


# =============================================================================
# Nº 5 · TOSHERS (46.2 s)
# =============================================================================
class S05a(Scene):
    """Los «toshers» se metían en las cloacas de Londres a buscar lo perdido: monedas, cucharas, clavos, metal."""
    t0, t1, trans = 3.2, 16.6, "whip"
    B = Pose(x=420, ground=880, scale=1.8)

    def jager(self, lt):
        return pose("mirar_lejos" if lt < 9.4 else "contar", self.B, expr="asco" if lt < 9.4 else "hablando"), ()

    def bg(self, ctx, lt):
        V.cloaca(ctx, lt, 600)

    def front(self, ctx, lt, jp):
        water_front(ctx, 860, lt, (0.25, 0.25, 0.12), 0.9)

    def mid(self, ctx, lt, jp):
        items = ((9.4, lambda u: V.coin(ctx, 1000, 820, 40 * u, "$")), (10.4, lambda u: V.spoon(ctx, 1250, 830, u)),
                 (11.3, lambda u: V.coin(ctx, 1500, 820, 34 * u, "$")), (12.0, lambda u: P.hammer(ctx, 1700, 830, 0.3, 0.6 * u)))
        for t, f in items:
            u = back(win(lt, t, t + 0.3))
            if u > 0:
                glow(ctx, 1250, 820, 400, (1, 0.9, 0.5), 0.1 * u)
                f(u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«TOSHERS»", 1250, 150, win(lt, 0.1, 0.5), 110, GOLD, 12, -4)
        pop_text(ctx, "LAS CLOACAS DE LONDRES", 1250, 280, win(lt, 2.4, 2.8) * (lt < 9.4), 60, WHITE, 8, -3)
        hud(ctx, lt, 5, LEVEL[6])

    def sfx(self):
        return [(0.1, S.boom(0.6), 0.5), (2.4, S.pop(), 0.4)] + [(t, S.clink(2000, 0.3), 0.4) for t in (9.4, 10.4, 11.3, 12.0)]


class S05b(Scene):
    """Lámpara, palo y bolsa. Te jugabas la vida: perderte, que subiera el agua, gases o ratas enormes."""
    t0, t1, trans = 16.6, 30.23, "zoom"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.3:
            p = self.B.copy(expr="chulo")
            return reach(p, "r", (760, 560)), ARM_R
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.cloaca(ctx, lt, 700)

    def front(self, ctx, lt, jp):
        rise = 860 - 120 * ease(win(lt, 7.6, 10.0)) if lt > 7.6 else 860
        water_front(ctx, rise, lt, (0.25, 0.25, 0.12), 0.9)
        if lt < 3.3:
            jj = world_joints(jp)
            V.lantern(ctx, jj["hand_r"][0], jj["hand_r"][1] + 20, 0.9, lt)
        if lt > 9.0:
            V.gas_cloud(ctx, 1300, 450, lt, win(lt, 9.0, 10.0))
        if lt > 10.5:
            V.rat(ctx, 1550, 780, 2.0 * back(win(lt, 10.5, 10.9)), lt, -1)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((4.9, "PERDERTE"), (7.6, "SUBE EL AGUA"), (9.0, "GASES"), (10.5, "RATAS ENORMES"))):
            card(ctx, 1250 + (i % 2) * 400, 180 + (i // 2) * 130, win(lt, t, t + 0.3), s, None, 360, 100, 38, (1.0, 0.88, 0.82))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, 5, LEVEL[6])

    def sfx(self):
        return [(0.3, S.pop(), 0.4)] + [(t, S.stamp_hit(), 0.4) for t in (4.9, 7.6, 9.0, 10.5)] + [(10.5, S.cat_growl(0.8), 0.4)]


class S05c(Scene):
    """Algunos toshers ganaban más que un obrero, y decían estar sanos y fuertes. Lo que viene ahora tiene sabor."""
    t0, t1, trans = 30.23, 46.25, "whip"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.4:
            return pose("doble_pulgar", self.B, expr="feliz"), ()
        if lt < 10.3:
            return pose("biceps", self.B, expr="chulo"), ()
        return pose("facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.cloaca(ctx, lt, 600)

    def front(self, ctx, lt, jp):
        water_front(ctx, 860, lt, (0.25, 0.25, 0.12), 0.9)

    def mid(self, ctx, lt, jp):
        if lt < 6.4:
            for k in range(6):
                V.coin(ctx, 1100 + (k % 3) * 160, lerp(-60, 420 + (k // 3) * 100, ease_out(win(lt, 0.3 + k * 0.15, 1.0 + k * 0.15))), 40, "$")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "> SUELDO DE OBRERO", 1300, 150, win(lt, 0.4, 0.8) * (lt < 6.4), 70, GOLD, 10, -3)
        pop_text(ctx, "«SANOS Y FUERTES»", 1300, 150, win(lt, 6.5, 6.9) * (lt < 10.3), 80, (0.5, 1, 0.6), 10, -3)
        pop_text(ctx, "TIENE SABOR…", 1300, 200, win(lt, 12.8, 13.2), 100, RED, 12, -4)
        hud(ctx, lt, 5, LEVEL[6], LEVEL[5], 10.3, 11.6)

    def sfx(self):
        return [(0.3, S.coins(6), 0.5), (6.5, S.pop(900, 1600), 0.4), (10.3, S.riser(1.2), 0.3), (12.8, S.boom(0.8), 0.6)]


# =============================================================================
# Nº 4 · MÉDICO CATADOR DE ORINA (46.0 s)
# =============================================================================
class S04a(Scene):
    """Durante siglos se diagnosticaba mirando el pis en un frasco: color, olor, espuma..."""
    t0, t1, trans = 3.37, 14.53, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.consulta(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = kid(ctx, 1000, 900, lt, 1.8, 1, "pensativo", "mirar_lejos", "inventor")
        jj = world_joints(p)
        V.urine_flask(ctx, jj["hand_r"][0] + 60, jj["hand_r"][1] - 40, 0.8, lt)
        for i, (t, s) in enumerate(((6.4, "COLOR"), (7.6, "OLOR"), (8.6, "ESPUMA"))):
            card(ctx, 1500, 250 + i * 130, win(lt, t, t + 0.3), s, None, 300, 100, 44)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DIAGNÓSTICO: TU PIS", 1250, 150, win(lt, 0.3, 0.7) * (lt < 6.4), 70, (0.95, 0.85, 0.3), 10, -3)
        hud(ctx, lt, 4, LEVEL[5])

    def sfx(self):
        return [(0.3, S.pop(), 0.4)] + [(t, S.pop(), 0.4) for t in (6.4, 7.6, 8.6)]


class S04b(Scene):
    """Y a veces su sabor: la orina de algunos diabéticos era dulce. «Mellitus» = dulce como la miel. Lo sabían... probándola."""
    t0, t1, trans = 14.53, 34.33, "zoom"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 16.5:
            return pose("pensando" if lt < 3.4 else "explicar_uno", self.B, expr="pensativo" if lt < 3.4 else "hablando"), ()
        p = self.B.copy(expr="asco")
        return reach(p, "r", (820, 420)), ARM_R

    def bg(self, ctx, lt):
        V.consulta(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt > 16.5:
            jj = world_joints(jp)
            V.spoon(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8, -2.4)
            ctx.arc(jj["hand_r"][0] - 50, jj["hand_r"][1] - 40, 10, 0, 2 * math.pi); ctx.set_source_rgb(*V.PEE); ctx.fill()

    def mid(self, ctx, lt, jp):
        V.urine_flask(ctx, 1150, 600, 0.9, lt)
        if 9.4 < lt < 16.5:
            card(ctx, 1500, 400, win(lt, 9.4, 9.8), "MELLITUS", None, 380, 110, 50)
            card(ctx, 1500, 560, win(lt, 11.0, 11.4), "= DULCE COMO LA MIEL", None, 520, 100, 36, (1.0, 0.93, 0.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "…Y SU SABOR", 1250, 150, win(lt, 0.1, 0.5) * (lt < 3.4), 100, RED, 12, -4)
        pop_text(ctx, "DIABETES", 1250, 150, win(lt, 3.5, 3.9) * (lt < 9.4), 100, GOLD, 12, -4)
        pop_text(ctx, "ORINA DULCE", 1250, 270, win(lt, 5.6, 6.0) * (lt < 9.4), 70, WHITE, 8, -3)
        stamp(ctx, "PROBÁNDOLA", 1350, 200, win(lt, 18.8, 19.2), 110, RED, -6)
        hud(ctx, lt, 4, LEVEL[5])

    def sfx(self):
        return [(0.1, S.boom(0.6), 0.5), (3.5, S.pop(), 0.4), (9.4, S.pop(), 0.4), (11.0, S.pop(900, 1500), 0.4),
                (16.5, S.pop(300, 500, 0.08), 0.5), (18.8, S.stamp_hit(), 0.8)]


class S04c(Scene):
    """Hoy un aparatito mide el azúcar con una gota de sangre: da las gracias. Quedan tres, y se ponen oscuros."""
    t0, t1, trans = 34.33, 46.0, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.7:
            return pose("doble_pulgar" if lt > 3.9 else "presentar", self.B, expr="feliz"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V9.oficina(ctx, lt) if lt < 10.0 else V.cementerio(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 10.0:
            V.glucometer(ctx, 1250, 560, 1.4 * back(win(lt, 0.3, 0.7)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UNA GOTA DE SANGRE", 1250, 160, win(lt, 0.5, 0.9) * (lt < 7.7), 70, WHITE, 10, -3)
        pop_text(ctx, "¡GRACIAS, CIENCIA!", 1250, 160, win(lt, 7.8, 8.2) * (lt < 10.0), 80, GOLD, 10, -3)
        pop_text(ctx, "QUEDAN 3…", 1250, 200, win(lt, 10.1, 10.5), 110, RED, 12, -4)
        hud(ctx, lt, 4, LEVEL[5], LEVEL[4], 7.8, 9.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (7.8, S.pop(900, 1600), 0.5), (10.1, S.drone(1.5, 45), 0.5)]


# =============================================================================
# Nº 3 · LADRÓN DE CADÁVERES (47.9 s)
# =============================================================================
class S03a(Scene):
    """Gran Bretaña, s. XVIII-XIX: las escuelas de medicina necesitaban cuerpos; la ley daba pocos. Negocio: robarlos."""
    t0, t1, trans = 2.47, 17.87, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 12.7 else "miedo", self.B, expr="hablando" if lt < 12.7 else "asustado"), ()

    def bg(self, ctx, lt):
        V9.laboratorio(ctx, lt) if lt < 12.7 else V.cementerio(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 12.7:
            kid(ctx, 1450, 900, lt, 1.6, -1, "enfadado", "stop", "inventor")
            card(ctx, 1000, 420, win(lt, 2.0, 2.4), "ANATOMÍA", None, 340, 110, 46)
            card(ctx, 1000, 580, win(lt, 8.6, 9.0), "LA LEY: POCOS CUERPOS", None, 480, 100, 34, (1.0, 0.88, 0.82))
        else:
            V.coffin(ctx, 1250, 700, 1.0)
            V.shovel(ctx, 1500, 700, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GRAN BRETAÑA · S. XVIII-XIX", 1250, 150, win(lt, 0.0, 0.4) * (lt < 12.7), 60, WHITE, 8, -3)
        stamp(ctx, "ROBAR CADÁVERES", 1250, 200, win(lt, 12.8, 13.2), 90, RED, -6)
        hud(ctx, lt, 3, LEVEL[4])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.0, S.pop(), 0.4), (8.6, S.stamp_hit(), 0.4), (12.8, S.stamp_hit(), 0.8)]


class S03b(Scene):
    """Los «resucitadores» cavaban de noche y vendían los cuerpos. Las familias vigilaban y ponían jaulas de hierro."""
    t0, t1, trans = 17.87, 31.47, "zoom"
    B = Pose(x=700, ground=920, scale=1.7)

    def jager(self, lt):
        dig = abs(math.sin(lt * 4))
        if lt < 7.2:
            p = self.B.copy(expr="nervioso")
            return reach(p, "r", (880, lerp(620, 760, dig))), ARM_R
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.cementerio(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt < 7.2:
            jj = world_joints(jp)
            V.shovel(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8, -0.3 + 0.5 * abs(math.sin(lt * 4)))

    def mid(self, ctx, lt, jp):
        ctx.save(); ctx.translate(1000, 960); ctx.scale(1, 0.25); ctx.arc(0, 0, 220, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill()
        if lt > 7.2:
            V.mortsafe(ctx, 1000, 960, 1.0 * back(win(lt, 7.3, 7.7)))
            p = kid(ctx, 1500, 920, lt, 1.6, -1, "enfadado", "senalar", "nast")
            jj = world_joints(p)
            V.lantern(ctx, jj["hand_l"][0], jj["hand_l"][1], 0.8, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«RESUCITADORES»", 1250, 150, win(lt, 0.1, 0.5) * (lt < 7.2), 100, GOLD, 12, -4)
        pop_text(ctx, "VIGILANCIA + JAULAS DE HIERRO", 1250, 150, win(lt, 7.3, 7.7), 60, WHITE, 8, -3)
        hud(ctx, lt, 3, LEVEL[4])

    def sfx(self):
        return [(0.1, S.boom(0.6), 0.5)] + [(0.5 + i * 0.78, S.pop(150, 250, 0.1), 0.4) for i in range(8)] + [(7.3, S.clink(1200, 0.4), 0.5)]


class S03c(Scene):
    """Edimburgo: Burke y Hare mataron a 16 personas para vender sus cuerpos. El escándalo cambió la ley. El Nº 2 es más antiguo."""
    t0, t1, trans = 31.47, 47.95, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("miedo" if lt < 11.1 else "explicar_uno", self.B, expr="asustado" if lt < 11.1 else "hablando"), ()

    def bg(self, ctx, lt):
        V.calle_victoriana(ctx, lt, night=True, fog=0.8)
        ctx.set_source_rgba(0.2, 0.0, 0.0, 0.25 * (lt < 11.1)); ctx.paint()

    def mid(self, ctx, lt, jp):
        if lt < 11.1:
            for k, x in enumerate((1100, 1450)):
                ctx.push_group()
                kid(ctx, x, 900, lt, 1.8, -1, "enfadado", "jarras", "nast")
                ctx.pop_group_to_source(); ctx.paint_with_alpha(0.75)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EDIMBURGO · 1828", 1250, 140, win(lt, 0.0, 0.4) * (lt < 2.3), 70, WHITE, 10, -3)
        pop_text(ctx, "BURKE Y HARE", 1250, 140, win(lt, 2.3, 2.7) * (lt < 11.1), 100, RED, 12, -4)
        stamp(ctx, "16 VÍCTIMAS", 1250, 330, win(lt, 7.6, 8.0) * (lt < 11.1), 100, RED, -6)
        pop_text(ctx, "LA LEY CAMBIÓ (1832)", 1250, 160, win(lt, 11.2, 11.6), 70, GOLD, 10, -3)
        pop_text(ctx, "Nº 2: MÁS ANTIGUO…", 1250, 300, win(lt, 13.6, 14.0), 70, WHITE, 8, -3)
        hud(ctx, lt, 3, LEVEL[4], LEVEL[3], 11.2, 12.4)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.3, S.boom(0.8), 0.6), (7.6, S.stamp_hit(), 0.8), (11.2, S.pop(), 0.4), (13.6, S.whoosh(0.5), 0.4)]


# =============================================================================
# Nº 2 · EMBALSAMADOR EGIPCIO (46.3 s)
# =============================================================================
class S02a(Scene):
    """Para hacer una momia había que vaciarla: según Heródoto, el cerebro salía por la nariz con un gancho. Trozo a trozo."""
    t0, t1, trans = 3.13, 14.63, "whip"
    B = Pose(x=1650, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 5.3:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        p = self.B.copy(expr="asco", facing=-1)
        tug = 30 * abs(math.sin(lt * 3)) if lt > 8.6 else 0
        return reach(p, "r", (1400 + tug, 640)), ARM_R

    def bg(self, ctx, lt):
        V.taller_egipcio(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.mummy_body(ctx, 1100, 660, 0.9, 0.0)

    def front(self, ctx, lt, jp):
        if lt > 5.3:
            jj = world_joints(jp)
            V.hook(ctx, jj["hand_r"][0] - 60, jj["hand_r"][1], 0.8, math.pi)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PRIMERO, VACIARLO", 900, 150, win(lt, 0.1, 0.5) * (lt < 3.4), 70, WHITE, 10, -3)
        pop_text(ctx, "HERÓDOTO", 900, 150, win(lt, 3.4, 3.8) * (lt < 8.6), 90, GOLD, 10, -3)
        pop_text(ctx, "EL CEREBRO… POR LA NARIZ", 900, 260, win(lt, 5.3, 5.7) * (lt < 8.6), 60, RED, 8, -3)
        pop_text(ctx, "TROZO A TROZO", 900, 200, win(lt, 10.2, 10.6), 90, RED, 12, -4)
        hud(ctx, lt, 2, LEVEL[3])

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (3.4, S.boom(0.6), 0.5), (5.3, S.glitch_sfx(0.3), 0.4)] + \
            [(8.6 + i * 1.05, S.pop(250, 400, 0.08), 0.5) for i in range(3)]


class S02b(Scene):
    """Se sacaban los órganos, se lavaba el cuerpo y se secaba con natrón unos 40 días. Todo, unos 70."""
    t0, t1, trans = 14.63, 26.57, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.taller_egipcio(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.mummy_body(ctx, 1180, 660, 0.9, ease(win(lt, 6.0, 11.0)))
        for k, h in enumerate(("humano", "chacal", "humano", "chacal")):
            V.canopic(ctx, 860 + k * 120, 880, 0.7 * back(win(lt, 0.8 + k * 0.3, 1.2 + k * 0.3)), h)
        if lt > 3.8:
            V.natron_pile(ctx, 1550, 880, 0.9 * back(win(lt, 3.8, 4.2)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ÓRGANOS FUERA", 1250, 150, win(lt, 0.8, 1.2) * (lt < 3.8), 70, WHITE, 10, -3)
        pop_text(ctx, "NATRÓN · 40 DÍAS", 1250, 150, win(lt, 3.9, 4.3) * (lt < 8.9), 80, GOLD, 10, -3)
        pop_text(ctx, "TOTAL: 70 DÍAS", 1250, 150, win(lt, 9.0, 9.4), 90, GOLD, 10, -3)
        hud(ctx, lt, 2, LEVEL[3])

    def sfx(self):
        return [(0.8 + k * 0.3, S.pop(), 0.3) for k in range(4)] + [(3.9, S.pop(), 0.4), (9.0, S.boom(0.5), 0.4)]


class S02c(Scene):
    """Al que hacía el primer corte lo perseguían a pedradas. «Hola, soy el nuevo» y ya te tiran piedras. Ahora, el Nº 1."""
    t0, t1, trans = 26.57, 46.35, "whip"
    B = Pose(x=1300, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 12.4:
            return pose("explicar_uno", self.B.copy(x=420), expr="hablando"), ()
        if lt < 15.4:
            return pose("saludo", self.B, expr="feliz"), ()
        x = lerp(1300, 2300, ease(win(lt, 15.4, 17.4)))
        return pose("miedo", self.B.copy(x=x, hip_lift=abs(math.sin(lt * 10)) * 20), expr="asustado"), ()

    def bg(self, ctx, lt):
        V.taller_egipcio(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 12.4:
            V.mummy_body(ctx, 1200, 660, 0.9, 0.3)
        if lt > 15.0:
            for k in range(3):
                kid(ctx, 300 + k * 200, 900, lt, 1.4, 1, "enfadado", "stop", "romano")
            for k in range(5):
                u = ((lt - 15.0) * 0.9 + k / 5) % 1
                V8.stone(ctx, lerp(500, 1700, u), 520 - 220 * math.sin(math.pi * u), 0.5, lt * 4 + k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL PRIMER CORTE", 1250, 150, win(lt, 1.7, 2.1) * (lt < 12.4), 80, GOLD, 10, -3)
        pop_text(ctx, "→ A PEDRADAS", 1250, 270, win(lt, 4.0, 4.4) * (lt < 12.4), 70, RED, 10, -3)
        pop_text(ctx, "«HOLA, SOY EL NUEVO»", 1250, 200, win(lt, 13.9, 14.3) * (lt < 17.4), 70, WHITE, 10, -3)
        pop_text(ctx, "Nº 1…", 960, 300, win(lt, 17.5, 17.9), 160, RED, 14, -5)
        hud(ctx, lt, 2, LEVEL[3], LEVEL[2], 17.5, 18.6)

    def sfx(self):
        return [(1.7, S.pop(), 0.4), (4.0, S.stamp_hit(), 0.5), (13.9, S.pop(900, 1600), 0.4)] + \
            [(15.2 + k * 0.5, S.whoosh(0.3), 0.3) for k in range(4)] + [(17.5, S.drone(1.6, 40), 0.6)]


# =============================================================================
# Nº 1 · LIMPIADOR DE POZOS NEGROS (46.8 s)
# =============================================================================
class S01a(Scene):
    """Inglaterra Tudor: los «gong farmers» vaciaban los pozos de excrementos. Solo de noche."""
    t0, t1, trans = 3.53, 15.33, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 8.4 else "senalar_arriba", self.B, expr="hablando" if lt < 8.4 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.calle_tudor_noche(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.cesspit(ctx, 1300, 760, 520, 240, 0.7, lt)
        V.stink(ctx, 1300, 760, lt, 5)
        V.flies(ctx, 1300, 700, lt, 6, 120)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«GONG FARMERS»", 1250, 150, win(lt, 0.1, 0.5) * (lt < 8.4), 100, GOLD, 12, -4)
        pop_text(ctx, "SOLO DE NOCHE", 1250, 150, win(lt, 8.5, 8.9), 100, WHITE, 12, -4)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(0.1, S.boom(0.8), 0.6), (8.5, S.pop(), 0.4)]


class S01b(Scene):
    """Bajaban al pozo hasta la cintura o el cuello, lo sacaban a cubos y lo llevaban en carros fuera de la ciudad."""
    t0, t1, trans = 15.33, 25.73, "zoom"
    show_jager = True
    B = Pose(x=1300, ground=1000, scale=1.7)

    def jager(self, lt):
        sink = lerp(1000, 1140, ease(win(lt, 2.0, 4.0)))
        return pose("sorpresa", self.B.copy(ground=sink), expr="asco"), ()

    def bg(self, ctx, lt):
        V.calle_tudor_noche(ctx, lt)
        V.cesspit(ctx, 1300, 760, 520, 300, 0.0, lt)

    def front(self, ctx, lt, jp):
        ctx.save(); ctx.rectangle(1040, 760, 520, 300); ctx.clip()
        ctx.move_to(1040, 860)
        for k in range(13):
            ctx.line_to(1040 + k * 520 / 12, 860 + 6 * math.sin(lt * 2 + k))
        ctx.line_to(1560, 1080); ctx.line_to(1040, 1080); ctx.close_path(); ctx.set_source_rgb(*V.POO); ctx.fill()
        ctx.restore()
        V.stink(ctx, 1300, 820, lt, 5)
        if lt > 6.8:
            V5.cart(ctx, lerp(600, 300, ease(win(lt, 6.8, 10.0))), 760, 0.8, lt, -1)
            V.bucket(ctx, 700, 740, 0.6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HASTA LA CINTURA…", 700, 200, win(lt, 0.3, 0.7) * (lt < 2.8), 70, WHITE, 10, -3)
        pop_text(ctx, "…O HASTA EL CUELLO", 700, 200, win(lt, 2.8, 3.2) * (lt < 6.8), 70, RED, 10, -3)
        pop_text(ctx, "A CUBOS Y EN CARROS", 700, 200, win(lt, 6.9, 7.3), 60, WHITE, 8, -3)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(0.3, S.pop(200, 300, 0.12), 0.5), (2.8, S.pop(150, 250, 0.15), 0.6), (6.9, S.whoosh(0.6), 0.4)]


class S01c(Scene):
    """Peligrosísimo: gases que te dejan inconsciente. Algunos murieron ahí dentro."""
    t0, t1, trans = 25.73, 34.57, "glitch"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.calle_tudor_noche(ctx, lt)
        V.cesspit(ctx, 1300, 760, 520, 240, 0.7, lt)

    def front(self, ctx, lt, jp):
        V.gas_cloud(ctx, 1000, 600, lt, win(lt, 0.5, 2.0) * 1.5)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "GASES", 1350, 250, win(lt, 1.6, 2.0), 120, (0.5, 0.75, 0.25), -6)
        pop_text(ctx, "PELIGRO MORTAL", 1350, 420, win(lt, 5.7, 6.1), 80, RED, 10, -3)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(0.5, S.whoosh(1.0, False), 0.4), (1.6, S.stamp_hit(), 0.7), (5.7, S.drone(1.5, 45), 0.5)]


class S01d(Scene):
    """Cobraban bien... pero el olor, todos los días, toda la vida. Asquerómetro al 100 %."""
    t0, t1, trans = 34.57, 46.85, "whip"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.6:
            return pose("doble_pulgar", self.B, expr="feliz"), ()
        return pose("saludo", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.calle_tudor_noche(ctx, lt) if lt < 1.6 else V9.dormitorio(ctx, lt, night=True, bed=False)

    def front(self, ctx, lt, jp):
        if lt > 1.6:
            V.stink(ctx, 600, 400, lt, 5, h=180)
            V.flies(ctx, 600, 300, lt, 7, 140)

    def mid(self, ctx, lt, jp):
        if lt < 1.6:
            for k in range(5):
                V.coin(ctx, 1100 + k * 140, lerp(-60, 500, ease_out(win(lt, k * 0.1, 0.7 + k * 0.1))), 40, "$")
        else:
            for k, x in enumerate((1150, 1450)):
                kid(ctx, x, 900, lt, 1.6 - 0.3 * k, -1, "asco", "facepalm", "abuela" if k == 0 else "basico")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BIEN PAGADO", 1300, 160, win(lt, 0.0, 0.3) * (lt < 1.6), 90, GOLD, 10, -3)
        pop_text(ctx, "TODOS LOS DÍAS", 1300, 160, win(lt, 5.3, 5.7) * (lt < 8.9), 80, WHITE, 10, -3)
        if lt > 8.9:
            u = back(win(lt, 8.9, 9.3))
            ctx.save(); ctx.translate(1250, 420); ctx.scale(2.0 * u, 2.0 * u)
            V.asco_meter(ctx, -190, -28, 380, 1.0, lt); ctx.restore()
            stamp(ctx, "100 %", 1250, 620, win(lt, 9.4, 9.8), 140, RED, -8)
        hud(ctx, lt, 1, LEVEL[2], LEVEL[1], 8.9, 9.8)

    def sfx(self):
        return [(0.0, S.coins(5), 0.5), (5.3, S.pop(), 0.4), (8.9, S.riser(0.6), 0.4), (9.4, S.boom(1.2), 0.9)]


# =============================================================================
# VEREDICTO (52.4 s)
# =============================================================================
class V_Recuento(Scene):
    """Recuento de los diez trabajos y: la próxima vez que te quejes de tu trabajo, acuérdate de esta lista."""
    t0, t1, trans = 0.0, 24.73, "open"
    B = Pose(x=360, ground=900, scale=1.7)
    JOBS = ("SANGUIJUELAS", "CACA DE PERRO", "RATAS", "LAVAR CON PIS", "RETRETE DEL REY", "CLOACAS", "CATAR ORINA",
            "ROBAR TUMBAS", "CEREBRO POR LA NARIZ", "POZO NEGRO")

    def jager(self, lt):
        return pose("contar" if lt < 20.4 else "senalar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 720, 60, 1120, 900, 30); ctx.set_source_rgba(0.97, 0.95, 0.88, 0.95); ctx.fill()
        for i, s in enumerate(self.JOBS):
            u = win(lt, 1.4 + i * 1.65, 1.8 + i * 1.65)
            if u <= 0:
                continue
            n = 10 - i
            y = 120 + i * 84
            ctx.arc(800, y, 30, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
            text_center(ctx, str(n), 800, y + 12, 34, INK, "Inter Display", outline=0, alpha=min(1, u))
            text_center(ctx, s, 1300, y + 14, 40, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿TU TRABAJO ES MALO?", 1280, 1000, win(lt, 20.4, 20.8), 60, GOLD, 8, -3)
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(1.4 + i * 1.65, S.pop(500 + i * 60, 1300), 0.4) for i in range(10)] + [(20.4, S.boom(0.5), 0.4)]


class V_Elige(Scene):
    """¿Cuál elegirías? Yo, el mozo del retrete del rey: asqueroso, pero acabas rico."""
    t0, t1, trans = 24.73, 35.87, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.7:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("celebrar", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.palacio_tudor(ctx, lt) if lt > 4.7 else F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt > 4.7:
            V.close_stool(ctx, 1300, 900, 1.2 * back(win(lt, 4.8, 5.2)))
            V.rank_badge(ctx, 1300, 380, 6, win(lt, 5.0, 5.4), 0.7)
            for k in range(6):
                u = ease_out(win(lt, 8.1 + k * 0.12, 8.9 + k * 0.12))
                V.coin(ctx, 1000 + k * 120, lerp(-60, 640 + (k % 2) * 50, u), 36, "$")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CUÁL ELEGIRÍAS?", 1250, 200, win(lt, 1.5, 1.9) * (lt < 4.7), 90, GOLD, 10, -4)
        pop_text(ctx, "ACABAS RICO", 1300, 700, win(lt, 8.1, 8.5), 80, GOLD, 10, -3)
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(1.5, S.pop(), 0.4), (4.8, S.boom(0.6), 0.5), (8.1, S.coins(6), 0.5)]


class V_CTA(Scene):
    """Like (no huele), suscríbete (trabajos sucios), ¿Titanic, Egipto o Lejano Oeste? Me voy a duchar. Tres veces."""
    t0, t1, trans = 35.87, 52.45, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.5:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.3, 0.9))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 5.8:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 2.7, 3.3))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 12.7:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("saludo", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def front(self, ctx, lt, jp):
        if lt > 14.0:
            for k in range(30):
                u = (lt * 1.2 + k / 30) % 1
                x = 380 + (k * 37) % 200
                ctx.move_to(x, 200 + 700 * u); ctx.line_to(x, 230 + 700 * u)
                ctx.set_source_rgba(0.6, 0.85, 1.0, 0.8); ctx.set_line_width(5); ctx.stroke()

    def mid(self, ctx, lt, jp):
        if lt < 2.5:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.8, 1.0))
        elif lt < 5.8:
            P.sub_button(ctx, 1280, 560, win(lt, 2.5, 2.8), win(lt, 3.2, 3.4))
        elif lt < 12.7:
            for i, s in enumerate(("TITANIC", "EGIPTO", "LEJANO OESTE")):
                u = back(win(lt, 10.2 + i * 0.6, 10.6 + i * 0.6))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(960 + i * 380, 560); ctx.scale(u, u)
                rounded(ctx, -175, -60, 350, 120, 24); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 40, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO HUELE", 1200, 300, win(lt, 1.0, 1.4) * (lt < 2.5), 70, GOLD, 8, -3)
        pop_text(ctx, "TRABAJOS SUCIOS POR TI", 1280, 340, win(lt, 3.6, 4.0) * (lt < 5.8), 56, GOLD, 8, -3)
        pop_text(ctx, "PRÓXIMO «¿SOBREVIVIRÍAS…?»", 1300, 300, win(lt, 5.9, 6.3) * (lt < 12.7), 60, WHITE, 8, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 12.8, 13.1), 110, GOLD, 12, -4)
        pop_text(ctx, "DUCHA × 3", 1350, 380, win(lt, 15.7, 16.0), 90, (0.6, 0.85, 1.0), 10, -4)
        if lt > 15.9:
            ctx.set_source_rgba(0, 0, 0, win(lt, 15.9, 16.5)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (0.8, S.pop(900, 1600), 0.6), (2.5, S.pop(), 0.4), (3.2, S.pop(900, 1600), 0.6)] + \
            [(10.2 + i * 0.6, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(14.0, S.whoosh(1.5, False), 0.3)]


BLOQUES = {
    "gancho": ("salida/voz10/b00_gancho.mp3", "salida/v10_gancho.mp4", [G_Trabajo(), G_Top(), G_Avance(), G_Medidor(), G_Guantes()]),
    "n10": ("salida/voz10/n10.mp3", "salida/v10_n10.mp4", [intro(10, "RECOLECTOR DE SANGUIJUELAS", V.charca, 3.4), S10a(), S10b(), S10c()]),
    "n09": ("salida/voz10/n09.mp3", "salida/v10_n09.mp4", [intro(9, "RECOLECTOR DE CACA DE PERRO", V.calle_victoriana, 3.53), S09a(), S09b(), S09c()]),
    "n08": ("salida/voz10/n08.mp3", "salida/v10_n08.mp4", [intro(8, "CAZADOR DE RATAS", lambda c, lt: V.calle_victoriana(c, lt, True), 3.0), S08a(), S08b(), S08c()]),
    "n07": ("salida/voz10/n07.mp3", "salida/v10_n07.mp4", [intro(7, "LAVANDERO ROMANO", V.fullonica, 3.0), S07a(), S07b(), S07c()]),
    "n06": ("salida/voz10/n06.mp3", "salida/v10_n06.mp4", [intro(6, "MOZO DEL RETRETE DEL REY", V.palacio_tudor, 3.53), S06a(), S06b(), S06c()]),
    "n05": ("salida/voz10/n05.mp3", "salida/v10_n05.mp4", [intro(5, "BUSCADOR DE LAS CLOACAS", lambda c, lt: V.cloaca(c, lt, 960), 3.2), S05a(), S05b(), S05c()]),
    "n04": ("salida/voz10/n04.mp3", "salida/v10_n04.mp4", [intro(4, "MÉDICO CATADOR DE ORINA", V.consulta, 3.37), S04a(), S04b(), S04c()]),
    "n03": ("salida/voz10/n03.mp3", "salida/v10_n03.mp4", [intro(3, "LADRÓN DE CADÁVERES", V.cementerio, 2.47), S03a(), S03b(), S03c()]),
    "n02": ("salida/voz10/n02.mp3", "salida/v10_n02.mp4", [intro(2, "EMBALSAMADOR EGIPCIO", V.taller_egipcio, 3.13), S02a(), S02b(), S02c()]),
    "n01": ("salida/voz10/n01.mp3", "salida/v10_n01.mp4", [intro(1, "LIMPIADOR DE POZOS NEGROS", V.calle_tudor_noche, 3.53), S01a(), S01b(), S01c(), S01d()]),
    "b99": ("salida/voz10/b99_veredicto.mp3", "salida/v10_b99.mp4", [V_Recuento(), V_Elige(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
