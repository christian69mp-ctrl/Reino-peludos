"""Vídeo 12 · Las 10 modas más peligrosas de la historia (serie de rankings de Jager stickman).

Uso: python3 tools/v12_escenas.py gancho|n10..n01|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import kid  # noqa: E402
from v4_comun import ARM_R, S, Scene, check, main  # noqa: E402
from jager import Pose, pose, reach, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3, v4 as V4, v10 as V10, v12 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)

M.MUSIC = "minueto_moda"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
DANGER = (0.9, 0.15, 0.15)
LEVEL = {None: 0.0, 10: 0.1, 9: 0.2, 8: 0.3, 7: 0.4, 6: 0.5, 5: 0.6, 4: 0.7, 3: 0.8, 2: 0.9, 1: 1.0}
PREV = {10: None, 9: 10, 8: 9, 7: 8, 6: 7, 5: 6, 4: 5, 3: 4, 2: 3, 1: 2}


def hud(ctx, lt, n, v, v_to=None, t0=0.0, t1=0.8):
    V10.rank_chip(ctx, 190, 80, n)
    u = v if v_to is None else lerp(v, v_to, ease(win(lt, t0, t1)))
    V10.asco_meter(ctx, 140, 990, 380, u, lt, "PELIGRÓMETRO", DANGER)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=36, col=(0.97, 0.95, 0.88), tcol=INK):
    if u <= 0:
        return
    k = back(min(1, u))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rounded(ctx, -w / 2, -h / 2, w, h, 22); ctx.set_source_rgb(*col); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if icon:
        ctx.save(); ctx.translate(0, -24); icon(ctx); ctx.restore()
    text_center(ctx, text, 0, h / 2 - 26, size, tcol, "Inter Display", outline=0)
    ctx.restore()


def ban(ctx, x, y, r, u):
    v3.ban_sign(ctx, x, y, r, u)


def intro(n, titulo, bg, t1):
    class I(Scene):
        t0, trans = 0.0, "flash"
        B = Pose(x=420, ground=900, scale=1.8)

        def jager(self, lt):
            return pose("sorpresa" if lt < 1.2 else "chulo", self.B, expr="sorprendido" if lt < 1.2 else "chulo"), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def cam(self, lt):
            return 960, 540, lerp(1.15, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 10 * (1 - win(lt, 0, 0.4)))

        def mid(self, ctx, lt, jp):
            V10.rank_badge(ctx, 1280, 400, n, win(lt, 0.0, 0.45))

        def ui(self, ctx, lt, jp):
            pop_text(ctx, titulo, 1280, 720, win(lt, 1.0, 1.4), 74 if len(titulo) < 26 else 60, WHITE, 12, -3)
            hud(ctx, lt, n, LEVEL[PREV[n]])

        def sfx(self):
            return [(0.0, S.boom(1.0), 0.8), (1.0, S.pop(), 0.5)]
    I.t1 = t1
    return I()


# =============================================================================
# GANCHO (35.9 s)
# =============================================================================
class G_Incomodo(Scene):
    """¿Tacones o vaqueros ajustados incómodos? Espera a ver lo que se ponía la gente antes."""
    t0, t1, trans = 0.0, 6.77, "open"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("encogerse" if lt < 4.2 else "stop", self.B, expr="aburrido" if lt < 4.2 else "picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿TACONES?", 1250, 220, win(lt, 0.2, 0.5) * (lt < 4.2), 80, WHITE, 10, -3)
        pop_text(ctx, "¿VAQUEROS AJUSTADOS?", 1250, 340, win(lt, 1.6, 1.9) * (lt < 4.2), 64, WHITE, 8, -3)
        pop_text(ctx, "ESPERA A VER ESTO", 1250, 280, win(lt, 4.3, 4.7), 90, GOLD, 12, -4)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (1.6, S.pop(), 0.4), (4.3, S.whoosh(0.6), 0.6)]


class G_Top(Scene):
    """Las 10 modas más peligrosas: reales, seguidas por millones... y que costaron la salud. O algo peor."""
    t0, t1, trans = 6.77, 19.9, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 9.4 else "miedo", self.B, expr="feliz" if lt < 9.4 else "asustado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt > 10.4:
            V.skull(ctx, 1250, 760, 1.4 * back(win(lt, 10.4, 10.8)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOP 10", 1250, 190, win(lt, 0.0, 0.4), 160, GOLD, 16, -5)
        pop_text(ctx, "MODAS MÁS PELIGROSAS", 1250, 340, win(lt, 0.6, 1.0), 74, WHITE, 10, -3)
        pop_text(ctx, "DE LA HISTORIA", 1250, 440, win(lt, 1.1, 1.5), 70, WHITE, 10, -3)
        pop_text(ctx, "MILLONES LAS SIGUIERON", 1250, 580, win(lt, 4.0, 4.4) * (lt < 9.4), 60, GOLD, 8, -3)
        pop_text(ctx, "…O ALGO PEOR", 1250, 580, win(lt, 10.5, 10.9), 70, RED, 10, -3)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.0, S.boom(1.0), 0.7), (0.6, S.pop(), 0.4), (4.0, S.pop(), 0.4), (10.4, S.boom(0.8), 0.6)]


class G_Avance(Scene):
    """Zapatos atados a la rodilla, veneno en los ojos, un vestido que arde... y el Nº 1 brillaba en la oscuridad."""
    t0, t1, trans = 19.9, 29.6, "whip"
    B = Pose(x=320, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 5.7 else "flipando", self.B, expr="hablando" if lt < 5.7 else "flipando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        def shoe(c):
            c.move_to(-110, 30); c.curve_to(-40, 0, 60, 20, 120, -30); c.curve_to(80, 40, -40, 50, -110, 50); c.close_path()
            c.set_source_rgb(0.55, 0.15, 0.15); c.fill()
        card(ctx, 790, 420, win(lt, 0.3, 0.7), "ZAPATOS A LA RODILLA", shoe, 380, 300, 26)
        card(ctx, 1190, 420, win(lt, 2.0, 2.4), "VENENO EN LOS OJOS", lambda c: V.big_eye(c, 0, 10, 0.5, 0.85), 380, 300, 26)
        card(ctx, 1590, 420, win(lt, 3.6, 4.0), "UN VESTIDO QUE ARDE", lambda c: P.fire(c, 0, 70, 120, 140, lt), 380, 300, 26)

        def q(c):
            glow(c, 0, 40, 140, V.RADIUM, 0.6)
            text_center(c, "?", 0, 80, 170, (0.3, 0.8, 0.3), "Inter Display", outline=0)
        card(ctx, 1190, 800, win(lt, 5.7, 6.1), "Nº 1 BRILLA", q, 320, 280, 36, (0.12, 0.14, 0.12), V.RADIUM)

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.0, S.pop(600, 1200), 0.4), (3.6, S.whoosh(0.4), 0.4), (5.7, S.boom(0.8), 0.6)]


class G_Medidor(Scene):
    """Hoy no hay barra de vida: hay peligrómetro. Empieza en cero. Ponte guapo. Empezamos."""
    t0, t1, trans = 29.6, 35.9, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 4.4 else "chulo", self.B, expr="feliz" if lt < 4.4 else "chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 1.8:
            ctx.save(); ctx.translate(1250, 500); ctx.scale(1.8, 1.8); V4.life_bar(ctx, -190, -23, 380, 1.0); ctx.restore()
            ban(ctx, 1250, 520, 260, win(lt, 0.6, 1.0))
        else:
            u = back(win(lt, 1.8, 2.2))
            ctx.save(); ctx.translate(1300, 520); ctx.scale(2.0 * u, 2.0 * u)
            V10.asco_meter(ctx, -190, -28, 380, 0.0, lt, "PELIGRÓMETRO", DANGER)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PELIGRÓMETRO", 1300, 300, win(lt, 1.9, 2.3), 90, DANGER, 12, -4)
        stamp(ctx, "EMPEZAMOS", 1300, 780, win(lt, 5.4, 5.8), 100, GOLD, -6)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.6, S.stamp_hit(), 0.6), (1.8, S.pop(), 0.4), (5.4, S.stamp_hit(), 0.7)]


# =============================================================================
# Nº 10 · ZAPATOS DE PUNTA (46.4 s)
# =============================================================================
class S10a(Scene):
    """Siglos XIV-XV: los «poulaines». Su gracia, la punta: cuanto más larga, más elegante."""
    t0, t1, trans = 3.07, 13.2, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("chulo" if lt < 5.5 else "presentar", self.B, expr="chulo" if lt < 5.5 else "feliz"), ()

    def bg(self, ctx, lt):
        V.salon_medieval(ctx, lt)

    def front(self, ctx, lt, jp):
        V.poulaines(ctx, jp, lerp(0.3, 1.2, ease(win(lt, 7.5, 10.0))), False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIGLOS XIV-XV", 1250, 160, win(lt, 0.2, 0.6) * (lt < 3.4), 80, WHITE, 10, -3)
        pop_text(ctx, "«POULAINES»", 1250, 160, win(lt, 3.5, 3.9), 100, GOLD, 12, -4)
        pop_text(ctx, "+ LARGA = + ELEGANTE", 1250, 300, win(lt, 7.6, 8.0), 70, WHITE, 10, -3)
        hud(ctx, lt, 10, 0.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.5, S.boom(0.5), 0.4), (7.5, S.riser(2.4), 0.4)]


class S10b(Scene):
    """Puntas rellenas o atadas a la rodilla con cadenita. En Inglaterra, la ley limitaba la punta según tu rango."""
    t0, t1, trans = 13.2, 32.33, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("senalar_abajo" if lt < 9.1 else "explicar", self.B, expr="sorprendido" if lt < 9.1 else "hablando"), ()

    def bg(self, ctx, lt):
        V.salon_medieval(ctx, lt)

    def front(self, ctx, lt, jp):
        V.poulaines(ctx, jp, 1.2, lt > 4.6)

    def mid(self, ctx, lt, jp):
        if lt > 9.1:
            rows = (("REY / PRÍNCIPE", 1.0), ("NOBLE", 0.7), ("PLEBEYO", 0.25))
            for i, (s, f) in enumerate(rows):
                u = ease(win(lt, 10.0 + i * 1.2, 11.0 + i * 1.2))
                y = 300 + i * 160
                text_center(ctx, s, 1300, y - 24, 44, WHITE, "Inter Display", outline=6, alpha=min(1, u * 3))
                ctx.move_to(900, y + 40); ctx.curve_to(1000, y + 10, 900 + 800 * f * u - 80, y + 30, 900 + 800 * f * u, y)
                ctx.set_source_rgb(0.55, 0.15, 0.15); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RELLENAS…", 1250, 160, win(lt, 0.2, 0.6) * (lt < 4.6), 80, WHITE, 10, -3)
        pop_text(ctx, "…Y ATADAS A LA RODILLA", 1250, 160, win(lt, 4.6, 5.0) * (lt < 9.1), 66, GOLD, 10, -3)
        pop_text(ctx, "LEY: TU RANGO = TU PUNTA", 1250, 140, win(lt, 9.2, 9.6), 60, GOLD, 8, -3)
        hud(ctx, lt, 10, 0.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.6, S.clink(2200, 0.3), 0.4), (9.2, S.stamp_hit(), 0.5)] + \
            [(10.0 + i * 1.2, S.whoosh(0.4), 0.3) for i in range(3)]


class S10c(Scene):
    """¿Peligro? Escaleras, correr o huir con medio metro de zapato. Hubo caballeros que se cortaron las puntas."""
    t0, t1, trans = 32.33, 46.4, "whip"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.9:
            tr = win(lt, 2.0, 2.6)
            p = pose("miedo", self.B, expr="asustado")
            return p.copy(torso=40 * tr, head=20 * tr), ()
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.salon_medieval(ctx, lt)
        for st in range(6):
            ctx.rectangle(1200 + st * 100, 880 - (st + 1) * 60, 720, 60); ctx.set_source_rgb(0.55, 0.50, 0.45); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def front(self, ctx, lt, jp):
        V.poulaines(ctx, jp, 1.2 if lt < 6.4 else 0.15, lt < 6.4)
        if 5.9 < lt < 6.6:
            P.sparks(ctx, 1000, 880, win(lt, 5.9, 6.6), 10, 2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿PELIGRO?", 1250, 160, win(lt, 0.0, 0.3) * (lt < 5.9), 90, DANGER, 10, -3)
        pop_text(ctx, "CABALLEROS: ¡CHAS!", 1250, 160, win(lt, 6.0, 6.4) * (lt < 11.1), 70, GOLD, 10, -3)
        pop_text(ctx, "PELIGRÓMETRO: BAJITO", 1250, 160, win(lt, 11.2, 11.6), 60, WHITE, 8, -3)
        hud(ctx, lt, 10, 0.0, LEVEL[10], 11.2, 12.2)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.0, S.boom(0.6), 0.5), (5.9, S.clink(1800, 0.3), 0.6), (11.2, S.pop(), 0.4)]


# =============================================================================
# Nº 9 · PEINADOS GIGANTES (47.6 s)
# =============================================================================
class S09a(Scene):
    """Francia, s. XVIII: peinados altísimos sobre armazón, con pomada y polvos; decorados con plumas, flores... y barcos."""
    t0, t1, trans = 3.33, 23.2, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("flipando" if lt > 16.0 else "explicar", self.B, expr="flipando" if lt > 16.0 else "hablando"), ()

    def bg(self, ctx, lt):
        V.versalles(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = V.lady(ctx, 1020, 900, lt, 1.35, 0, "chulo", None, (0.6, 0.75, 0.95), 1.4)
        jj = world_joints(p)
        hx, hy = jj["head"]
        g = ease(win(lt, 1.0, 6.0))
        if g > 0:
            V.pouf(ctx, hx, hy - 34, 0.4 + 0.42 * g, lt, ship=lt > 16.7)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FRANCIA · S. XVIII", 1520, 300, win(lt, 0.2, 0.6) * (lt < 5.2), 70, GOLD, 10, -3)
        pop_text(ctx, "ARMAZÓN + POMADA + POLVOS", 1520, 300, win(lt, 5.3, 5.7) * (lt < 12.6), 48, WHITE, 8, -3)
        pop_text(ctx, "PLUMAS · FLORES · FRUTAS", 1520, 300, win(lt, 12.7, 13.1) * (lt < 16.7), 54, WHITE, 8, -3)
        pop_text(ctx, "¡UN BARCO!", 1520, 300, win(lt, 16.8, 17.2), 90, GOLD, 12, -4)
        hud(ctx, lt, 9, LEVEL[10])

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (1.0, S.riser(4.5), 0.3), (5.3, S.pop(), 0.4), (12.7, S.pop(), 0.4), (16.8, S.boom(0.6), 0.6)]


class S09b(Scene):
    """Llevaba horas: no se deshacía en semanas. Grasa y polvo: un hotel para piojos. Dormir sentada y rascarse con varilla."""
    t0, t1, trans = 23.2, 43.73, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("facepalm" if lt > 6.8 else "explicar_uno", self.B, expr="asco" if lt > 6.8 else "hablando"), ()

    def bg(self, ctx, lt):
        V.versalles(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = V.lady(ctx, 1020, 900, lt, 1.35, 0, "nervioso" if lt > 12.5 else "chulo", "rascarse" if lt > 12.5 else None,
                   (0.6, 0.75, 0.95), 1.4)
        jj = world_joints(p)
        hx, hy = jj["head"]
        V.pouf(ctx, hx, hy - 34, 0.82, lt, True, win(lt, 6.8, 9.0))
        if lt > 12.5:
            ctx.move_to(jj["hand_r"][0], jj["hand_r"][1]); ctx.line_to(hx + 20, hy - 200)
            ctx.set_source_rgb(0.85, 0.75, 0.4); ctx.set_line_width(6); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SEMANAS SIN DESHACER", 1520, 300, win(lt, 4.6, 5.0) * (lt < 6.8), 64, WHITE, 8, -3)
        pop_text(ctx, "HOTEL 5★ PARA PIOJOS", 1520, 300, win(lt, 6.9, 7.3) * (lt < 12.5), 60, GOLD, 8, -3)
        pop_text(ctx, "VARILLA PARA RASCARSE", 1520, 300, win(lt, 13.0, 13.4), 54, WHITE, 8, -3)
        hud(ctx, lt, 9, LEVEL[10], LEVEL[9], 18.5, 19.6)

    def sfx(self):
        return [(4.6, S.pop(), 0.4), (6.8, S.glitch_sfx(0.3), 0.4), (13.0, S.pop(), 0.4)]


class S09c(Scene):
    """Y ahora, aprieta el estómago."""
    t0, t1, trans = 43.73, 47.6, "whip"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.salon_victoriano(ctx, lt, False)

    def mid(self, ctx, lt, jp):
        V.corset(ctx, 1300, 520, 1.3 * back(win(lt, 1.8, 2.2)), ease(win(lt, 2.4, 3.6)))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, 9, LEVEL[9])

    def sfx(self):
        return [(1.8, S.pop(), 0.4)]


# =============================================================================
# Nº 8 · EL CORSÉ (41.9 s)
# =============================================================================
class S08a(Scene):
    """Cintura de avispa: varillas, a veces de barba de ballena, y cordones apretados. Costaba respirar: desmayos."""
    t0, t1, trans = 2.4, 21.1, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 11.3 else "sorpresa", self.B, expr="hablando" if lt < 11.3 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.salon_victoriano(ctx, lt, False)

    def mid(self, ctx, lt, jp):
        if lt < 11.3:
            V.corset(ctx, 1250, 520, 1.4, ease(win(lt, 5.2, 10.0)))
        else:
            faint = ease(win(lt, 13.8, 15.5))
            ctx.save(); ctx.translate(1250, 900); ctx.rotate(-1.3 * faint); ctx.translate(-1250, -900)
            V.lady(ctx, 1250, 900, lt, 1.6, 0, "mareado", None, (0.55, 0.3, 0.45), 1.3)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CINTURA DE AVISPA", 1250, 150, win(lt, 0.2, 0.6) * (lt < 5.2), 80, GOLD, 10, -3)
        pop_text(ctx, "VARILLAS + CORDONES", 1250, 150, win(lt, 5.3, 5.7) * (lt < 10.3), 70, WHITE, 10, -3)
        pop_text(ctx, "MUCHO", 1600, 520, win(lt, 10.3, 10.6) * (lt < 11.3), 100, RED, 12, -5)
        pop_text(ctx, "NO PUEDES RESPIRAR", 1250, 150, win(lt, 11.4, 11.8), 70, WHITE, 10, -3)
        hud(ctx, lt, 8, LEVEL[9])

    def sfx(self):
        return [(0.2, S.pop(), 0.4)] + [(5.3 + i * 1.1, S.pop(200, 300, 0.08), 0.4) for i in range(4)] + \
            [(10.3, S.stamp_hit(), 0.5), (13.8, S.whoosh(0.8, False), 0.5)]


class S08b(Scene):
    """Llevarlo apretado desde joven podía deformar las costillas; se ve en esqueletos. Y no llevarlo estaba mal visto."""
    t0, t1, trans = 21.1, 41.9, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 10.6:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        return pose("encogerse" if lt < 17.4 else "miedo", self.B, expr="aburrido" if lt < 17.4 else "asustado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=8, show_meter=False)

    def mid(self, ctx, lt, jp):
        V.ribcage(ctx, 1000, 480, 1.3, 0.0)
        V.ribcage(ctx, 1500, 480, 1.3, ease(win(lt, 2.0, 5.5)))
        text_center(ctx, "NORMAL", 1000, 760, 40, WHITE, "Inter Display", outline=6)
        text_center(ctx, "CON CORSÉ", 1500, 760, 40, RED, "Inter Display", outline=6)
        if 17.4 < lt:
            V.big_eye(ctx, 1250, 450, 0.8 * back(win(lt, 17.6, 18.0)), 0.8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "COSTILLAS DEFORMADAS", 1250, 150, win(lt, 1.0, 1.4) * (lt < 10.6), 64, RED, 8, -3)
        pop_text(ctx, "¿SIN CORSÉ? ¡QUÉ ESCÁNDALO!", 1250, 150, win(lt, 10.7, 11.1) * (lt < 17.4), 56, GOLD, 8, -3)
        hud(ctx, lt, 8, LEVEL[9], LEVEL[8], 14.9, 16.0)

    def sfx(self):
        return [(1.0, S.pop(), 0.4), (2.0, S.riser(3.0), 0.3), (10.7, S.pop(), 0.4), (17.6, S.boom(0.5), 0.4)]


# =============================================================================
# Nº 7 · BELLADONA (50.9 s)
# =============================================================================
class S07a(Scene):
    """Renacimiento: pupilas grandes = atractivo. Unas gotas de belladona: «bella donna», mujer hermosa."""
    t0, t1, trans = 3.3, 16.37, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 9.6 else "presentar", self.B, expr="hablando" if lt < 9.6 else "enamorado"), ()

    def bg(self, ctx, lt):
        V.palazzo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.belladonna(ctx, 860, 880, 1.2 * back(win(lt, 6.7, 7.1)))
        V.lady(ctx, 1350, 900, lt, 1.6, -1, "enamorado" if lt > 9.6 else "feliz", None, (0.45, 0.25, 0.55), 1.2, hair=(0.25, 0.15, 0.1))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ITALIA · RENACIMIENTO", 1250, 150, win(lt, 0.0, 0.4) * (lt < 6.7), 70, GOLD, 10, -3)
        pop_text(ctx, "BELLADONA", 1250, 150, win(lt, 6.8, 7.2) * (lt < 9.6), 100, (0.5, 0.25, 0.6), 12, -4)
        pop_text(ctx, "«BELLA DONNA»", 1250, 150, win(lt, 9.7, 10.1), 90, GOLD, 12, -4)
        pop_text(ctx, "= MUJER HERMOSA", 1250, 270, win(lt, 11.7, 12.1), 60, WHITE, 8, -3)
        hud(ctx, lt, 7, LEVEL[8])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (6.8, S.pop(), 0.4), (9.7, S.boom(0.5), 0.4), (11.7, S.pop(900, 1600), 0.4)]


class S07b(Scene):
    """Las pupilas se dilataban... pero la belladona es venenosa: veías borroso y te molestaba la luz. Mirada preciosa, ciega."""
    t0, t1, trans = 16.37, 37.9, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 18.0:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=7, show_meter=False)

    def mid(self, ctx, lt, jp):
        V.big_eye(ctx, 1250, 460, 1.4, lerp(0.3, 0.9, ease(win(lt, 1.5, 3.5))), win(lt, 9.0, 11.0))
        if lt > 5.2:
            V.skull(ctx, 1650, 820, 0.9 * back(win(lt, 5.2, 5.6)), (0.85, 0.7, 1.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VENENOSA", 1250, 830, win(lt, 5.3, 5.7) * (lt < 9.0), 90, RED, 12, -4)
        pop_text(ctx, "BORROSO · LUZ · SIN ENFOQUE", 1250, 830, win(lt, 9.1, 9.5) * (lt < 18.0), 56, WHITE, 8, -3)
        pop_text(ctx, "PRECIOSA… Y CIEGA", 1250, 830, win(lt, 18.1, 18.5), 70, GOLD, 10, -3)
        hud(ctx, lt, 7, LEVEL[8])

    def sfx(self):
        return [(1.5, S.riser(2.0), 0.3), (5.2, S.stamp_hit(), 0.6), (9.0, S.glitch_sfx(0.5), 0.4), (18.1, S.pop(), 0.4)]


class S07c(Scene):
    """Hoy los oftalmólogos usan sustancias de esa familia para dilatar pupilas, en dosis controladas."""
    t0, t1, trans = 37.9, 50.95, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("doble_pulgar" if lt > 6.9 else "explicar", self.B, expr="feliz" if lt > 6.9 else "hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=7, show_meter=False)

    def mid(self, ctx, lt, jp):
        kid(ctx, 1300, 900, lt, 1.6, -1, "feliz", "presentar", "inventor")
        check(ctx, 1600, 400, 1.2, win(lt, 6.9, 7.3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "OFTALMÓLOGOS HOY", 1250, 160, win(lt, 0.0, 0.4), 70, WHITE, 10, -3)
        pop_text(ctx, "DOSIS CONTROLADAS", 1250, 280, win(lt, 6.9, 7.3), 70, (0.4, 1, 0.5), 10, -3)
        hud(ctx, lt, 7, LEVEL[8], LEVEL[7], 9.1, 10.2)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (6.9, S.pop(900, 1600), 0.5)]


# =============================================================================
# Nº 6 · MAQUILLAJE DE PLOMO (46.0 s)
# =============================================================================
class S06a(Scene):
    """Piel blanca = riqueza (no trabajabas al sol). La cerusa: pasta blanca de plomo. Se dice que Isabel I la usaba."""
    t0, t1, trans = 3.1, 22.03, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 12.9 else "presentar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.salon_medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 12.9:
            V.ceruse_jar(ctx, 1250, 560, 1.6 * back(win(lt, 7.0, 7.4)))
        else:
            V.lady(ctx, 1300, 900, lt, 1.7, -1, "chulo", None, (0.25, 0.3, 0.55), 1.2, white_face=True, ruff=True, hair=(0.85, 0.35, 0.15))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PIEL BLANCA = RIQUEZA", 1250, 150, win(lt, 0.2, 0.6) * (lt < 7.0), 70, GOLD, 10, -3)
        pop_text(ctx, "CERUSA = PLOMO", 1250, 150, win(lt, 7.1, 7.5) * (lt < 12.9), 90, (0.6, 0.6, 0.7), 12, -4)
        pop_text(ctx, "¿ISABEL I?", 1300, 150, win(lt, 13.0, 13.4), 90, GOLD, 12, -4)
        hud(ctx, lt, 6, LEVEL[7])

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (7.0, S.boom(0.5), 0.4), (13.0, S.pop(), 0.4)]


class S06b(Scene):
    """El plomo es tóxico: estropeaba la piel y había que taparlo con más. Un círculo perfecto. Te envenenaba poco a poco."""
    t0, t1, trans = 22.03, 46.05, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 13.8 else "facepalm", self.B, expr="hablando" if lt < 13.8 else "triste"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=6, show_meter=False)

    def mid(self, ctx, lt, jp):
        steps = ("PLOMO", "PIEL DAÑADA", "MÁS MAQUILLAJE")
        cx, cy, R = 1280, 560, 250
        for i, s in enumerate(steps):
            a = -math.pi / 2 + i * 2 * math.pi / 3
            u = win(lt, 1.0 + i * 1.6, 1.4 + i * 1.6)
            card(ctx, cx + math.cos(a) * R, cy + math.sin(a) * R, u, s, None, 400, 100, 32)
        if lt > 8.9:
            rot = lt * 1.2
            for i in range(3):
                a = rot + i * 2 * math.pi / 3
                ctx.arc(cx, cy, R * 0.6, a, a + 1.4); ctx.set_source_rgb(*RED); ctx.set_line_width(10); ctx.stroke()
        if lt > 9.6:
            for i, s in enumerate(("CAÍDA DEL PELO", "DOLORES", "DAÑOS EN EL CUERPO")):
                pop_text(ctx, s, 1280, 930, win(lt, 9.6 + i * 1.3, 9.9 + i * 1.3) * (lt < 9.6 + (i + 1) * 1.3), 54, RED, 8, -3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN CÍRCULO PERFECTO", 1280, 150, win(lt, 8.9, 9.3), 64, GOLD, 8, -3)
        hud(ctx, lt, 6, LEVEL[7], LEVEL[6], 18.5, 19.6)

    def sfx(self):
        return [(1.0 + i * 1.6, S.pop(), 0.4) for i in range(3)] + [(8.9, S.whoosh(0.8), 0.4)]


# =============================================================================
# Nº 5 · CRINOLINA (46.5 s)
# =============================================================================
class S05a(Scene):
    """Mediados del s. XIX: faldas enormes sostenidas por una crinolina, una jaula de aros de acero."""
    t0, t1, trans = 2.73, 13.43, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("flipando" if lt > 4.1 else "explicar", self.B, expr="flipando" if lt > 4.1 else "hablando"), ()

    def bg(self, ctx, lt):
        V.versalles(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 4.1:
            V.lady(ctx, 1300, 900, lt, 1.6, 0, "feliz", None, (0.85, 0.55, 0.6), lerp(1.2, 2.4, ease(win(lt, 0.5, 3.5))))
        else:
            V.crinoline_cage(ctx, 1300, 900, 1.3 * back(win(lt, 4.1, 4.5)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FALDAS ENORMES", 1250, 150, win(lt, 0.2, 0.6) * (lt < 4.1), 80, GOLD, 10, -3)
        pop_text(ctx, "JAULA DE ACERO", 1250, 150, win(lt, 8.7, 9.1), 90, WHITE, 12, -4)
        hud(ctx, lt, 5, LEVEL[6])

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (0.5, S.riser(3.0), 0.3), (4.1, S.clink(1500, 0.4), 0.5), (8.7, S.pop(), 0.4)]


class S05b(Scene):
    """Velas y chimeneas: una falda gigante y ligera ardía como una antorcha. Miles de muertes; dos hermanastras de Oscar Wilde."""
    t0, t1, trans = 13.43, 35.37, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.9:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.salon_victoriano(ctx, lt, True)

    def mid(self, ctx, lt, jp):
        if lt < 11.2:
            x = lerp(1000, 1380, ease(win(lt, 3.0, 7.5)))
            V.lady(ctx, x, 900, lt, 1.5, 1, "feliz" if lt < 7.9 else "gritando", None, (0.85, 0.55, 0.6), 2.0, True)
            if lt > 7.9:
                P.fire(ctx, x + 100, 880, 260 * win(lt, 7.9, 9.0), 300 * win(lt, 7.9, 9.0), lt, 1.0)
        else:
            for k in range(12):
                u = win(lt, 11.2 + k * 0.1, 11.5 + k * 0.1)
                if u > 0:
                    V.skull(ctx, 900 + (k % 6) * 140, 300 + (k // 6) * 150, 0.6 * back(u))
            if lt > 15.7:
                card(ctx, 1250, 720, win(lt, 15.7, 16.1), "OSCAR WILDE: 2 HERMANASTRAS", None, 760, 110, 40, (1.0, 0.88, 0.82))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VELAS Y CHIMENEAS", 1250, 150, win(lt, 0.9, 1.3) * (lt < 7.9), 70, GOLD, 10, -3)
        stamp(ctx, "¡ANTORCHA!", 1250, 200, win(lt, 8.0, 8.4) * (lt < 11.2), 100, RED, -6)
        pop_text(ctx, "MILES DE MUERTES", 1250, 150, win(lt, 11.3, 11.7), 80, RED, 10, -3)
        hud(ctx, lt, 5, LEVEL[6])

    def sfx(self):
        return [(0.9, S.pop(), 0.4), (7.9, S.whoosh(1.0), 0.6), (8.0, S.stamp_hit(), 0.7), (11.2, S.drone(2.0, 45), 0.5), (15.7, S.pop(), 0.4)]


class S05c(Scene):
    """Además se enganchaban en ruedas de carruajes y máquinas. Y ahora, un sombrero que te volvía loco."""
    t0, t1, trans = 35.37, 46.55, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("facepalm" if lt < 8.3 else "sorpresa", self.B, expr="aburrido" if lt < 8.3 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.salon_victoriano(ctx, lt, False) if lt < 8.3 else V.sombrereria(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 8.3:
            ctx.save(); ctx.translate(1350, 640); ctx.rotate(lt * 2)
            ctx.arc(0, 0, 200, 0, 2 * math.pi); ctx.set_source_rgb(*V.WOOD); ctx.set_line_width(22); ctx.stroke()
            for k in range(8):
                a = k * math.pi / 4
                ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 200, math.sin(a) * 200); ctx.set_line_width(12); ctx.stroke()
            ctx.restore()
            V.lady(ctx, 1000, 900, lt, 1.4, 1, "asustado", "miedo", (0.85, 0.55, 0.6), 2.0, True)
        else:
            V.top_hat(ctx, 1300, 650, 1.6 * back(win(lt, 8.4, 8.8)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ENGANCHADA EN LAS RUEDAS", 1250, 150, win(lt, 0.2, 0.6) * (lt < 6.4), 60, WHITE, 8, -3)
        pop_text(ctx, "PELIGRÓMETRO 60 %", 1250, 150, win(lt, 6.5, 6.9) * (lt < 8.3), 60, RED, 8, -3)
        hud(ctx, lt, 5, LEVEL[6], LEVEL[5], 6.5, 7.6)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (6.5, S.riser(1.0), 0.3), (8.4, S.pop(), 0.4)]


# =============================================================================
# Nº 4 · SOMBREROS DE MERCURIO (45.1 s)
# =============================================================================
class S04a(Scene):
    """«Loco como un sombrerero»: para hacer fieltro se trataba el pelo con mercurio, y respiraban sus vapores cada día."""
    t0, t1, trans = 3.17, 21.2, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt > 3.2 else "pensando", self.B, expr="hablando" if lt > 3.2 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.sombrereria(ctx, lt)

    def mid(self, ctx, lt, jp):
        kid(ctx, 1150, 900, lt, 1.6, -1, "neutral", "explicar_uno", "herrero")
        if lt > 5.2:
            V.mercury_drops(ctx, 1500, 500, lt)
            text_center(ctx, "Hg", 1500, 460, 80, (0.75, 0.78, 0.85), "Inter Display", outline=8, alpha=win(lt, 5.2, 5.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«LOCO COMO UN SOMBRERERO»", 1250, 150, win(lt, 0.0, 0.4) * (lt < 5.2), 60, GOLD, 8, -3)
        pop_text(ctx, "MERCURIO", 1250, 150, win(lt, 5.3, 5.7) * (lt < 13.2), 100, (0.75, 0.78, 0.85), 12, -4)
        pop_text(ctx, "VAPORES · CADA DÍA", 1250, 150, win(lt, 13.3, 13.7), 70, WHITE, 10, -3)
        hud(ctx, lt, 4, LEVEL[5])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (5.3, S.boom(0.6), 0.5), (13.3, S.whoosh(1.0), 0.4)]


class S04b(Scene):
    """Temblores, irritabilidad, timidez y confusión. Una moda peligrosa sobre todo para quien la fabricaba."""
    t0, t1, trans = 21.2, 45.15, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar_uno" if lt < 13.5 else "triste", self.B, expr="hablando" if lt < 13.5 else "triste"), ()

    def bg(self, ctx, lt):
        V.sombrereria(ctx, lt)

    def mid(self, ctx, lt, jp):
        sh = 6 * math.sin(lt * 40)
        kid(ctx, 1150 + sh, 900, lt, 1.6, -1, "nervioso", "miedo", "herrero")
        for i, (t, s) in enumerate(((2.7, "TEMBLORES"), (4.5, "IRRITABLES"), (6.1, "TIMIDEZ"), (7.3, "CONFUSIÓN"))):
            card(ctx, 1550, 250 + i * 120, win(lt, t, t + 0.3) * (lt < 13.5), s, None, 300, 90, 36, (1.0, 0.88, 0.82))
        if lt > 13.5:
            V.top_hat(ctx, 1550, 600, 1.2)
            ban(ctx, 1550, 500, 160, win(lt, 13.6, 14.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PELIGRO PARA EL FABRICANTE", 1250, 150, win(lt, 13.6, 14.0), 60, RED, 8, -3)
        hud(ctx, lt, 4, LEVEL[5], LEVEL[4], 18.5, 19.6)

    def sfx(self):
        return [(t, S.stamp_hit(), 0.4) for t in (2.7, 4.5, 6.1, 7.3)] + [(13.6, S.pop(), 0.4)]


# =============================================================================
# Nº 3 · RAYOS X EN LA ZAPATERÍA (48.3 s)
# =============================================================================
class S03a(Scene):
    """Años 20-50: el fluoroscopio de la zapatería. Metías los pies, mirabas por la mirilla... y veías tus huesos."""
    t0, t1, trans = 4.03, 24.6, "whip"
    B = Pose(x=1300, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.4:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("celebrar", self.B.copy(hip_lift=abs(math.sin(lt * 6)) * 12), expr="estrella"), ()

    def bg(self, ctx, lt):
        V.zapateria(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.fluoroscope(ctx, 700, 880, 1.1, win(lt, 10.0, 10.6), lt)
        if lt > 13.3:
            kid(ctx, 500, 900, lt, 1.2, 1, "estrella", "celebrar", "basico")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AÑOS 20-50", 1250, 150, win(lt, 0.0, 0.4) * (lt < 6.0), 80, WHITE, 10, -3)
        pop_text(ctx, "FLUOROSCOPIO", 1250, 150, win(lt, 6.0, 6.4) * (lt < 10.5), 90, GOLD, 12, -4)
        pop_text(ctx, "¡VEO MIS HUESOS!", 1250, 150, win(lt, 10.6, 11.0), 80, (0.5, 1, 0.5), 10, -4)
        hud(ctx, lt, 3, LEVEL[4])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (6.0, S.boom(0.5), 0.4), (10.0, S.riser(0.6), 0.4), (10.6, S.pop(900, 1600), 0.5)]


class S03b(Scene):
    """Soltaban mucha radiación, sin protección. Se fueron prohibiendo, pero millones se radiaron los pies por un zapato."""
    t0, t1, trans = 24.6, 45.23, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("miedo" if lt < 10.2 else "facepalm", self.B, expr="asustado" if lt < 10.2 else "asco"), ()

    def bg(self, ctx, lt):
        V.zapateria(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.fluoroscope(ctx, 1000, 880, 1.1, 1.0, lt)
        V.radiation_icon(ctx, 1500, 400, 1.2 * back(win(lt, 0.2, 0.6)))
        if lt > 10.2:
            ban(ctx, 1000, 600, 240, win(lt, 10.3, 10.7))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RADIACIÓN", 1250, 150, win(lt, 0.3, 0.7) * (lt < 4.8), 100, (1, 0.85, 0.1), 12, -4)
        pop_text(ctx, "SIN PROTECCIÓN", 1250, 150, win(lt, 4.8, 5.2) * (lt < 10.2), 80, RED, 10, -3)
        pop_text(ctx, "PROHIBIDAS", 1250, 150, win(lt, 10.3, 10.7) * (lt < 13.4), 90, WHITE, 10, -3)
        pop_text(ctx, "MILLONES DE PIES RADIADOS", 1250, 150, win(lt, 13.5, 13.9), 60, GOLD, 8, -3)
        hud(ctx, lt, 3, LEVEL[4], LEVEL[3], 17.4, 18.6)

    def sfx(self):
        return [(0.2, S.boom(0.6), 0.5), (4.8, S.stamp_hit(), 0.5), (10.3, S.stamp_hit(), 0.7), (13.5, S.pop(), 0.4)]


class S03c(Scene):
    """Quedan dos. Y los dos son de color... venenoso."""
    t0, t1, trans = 45.23, 48.35, "flash"
    show_jager = False

    def bg(self, ctx, lt):
        ctx.set_source_rgb(0.03, 0.06, 0.03); ctx.paint()
        glow(ctx, 960, 540, 600, V.RADIUM, 0.4 * win(lt, 1.8, 2.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "QUEDAN 2", 960, 400, win(lt, 0.0, 0.3), 140, WHITE, 12, -4)
        pop_text(ctx, "VENENOSO", 960, 620, win(lt, 2.1, 2.5), 120, V.ARSENIC, 12, -4)
        hud(ctx, lt, 3, LEVEL[3])

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (2.1, S.drone(1.0, 50), 0.4)]


# =============================================================================
# Nº 2 · VERDE DE ARSÉNICO (46.8 s)
# =============================================================================
class S02a(Scene):
    """Un verde precioso: el de Scheele y luego el de París. En vestidos, flores, papel pintado y dulces. Ingrediente: arsénico."""
    t0, t1, trans = 3.07, 22.5, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("presentar" if lt < 16.7 else "miedo", self.B, expr="enamorado" if lt < 16.7 else "asustado"), ()

    def bg(self, ctx, lt):
        V.cuarto_verde(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.lady(ctx, 1150, 900, lt, 1.6, -1, "feliz", None, V.ARSENIC, 1.4, hair=(0.3, 0.2, 0.1))
        if lt > 16.7:
            V.skull(ctx, 1500, 450, 1.4 * back(win(lt, 16.8, 17.2)), (0.6, 1.0, 0.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VERDE DE SCHEELE", 1250, 140, win(lt, 4.9, 5.3) * (lt < 7.8), 80, V.ARSENIC, 10, -3)
        pop_text(ctx, "VESTIDOS · FLORES · PAREDES · DULCES", 1250, 140, win(lt, 7.8, 8.2) * (lt < 16.7), 46, WHITE, 8, -3)
        stamp(ctx, "ARSÉNICO", 1250, 150, win(lt, 18.3, 18.7), 110, RED, -6)
        hud(ctx, lt, 2, LEVEL[3])

    def sfx(self):
        return [(4.9, S.pop(), 0.4), (7.8, S.pop(), 0.4), (16.8, S.boom(0.6), 0.5), (18.3, S.stamp_hit(), 0.8)]


class S02b(Scene):
    """Los obreros sufrían heridas y vómitos, algunos murieron. Las paredes soltaban veneno con la humedad. ¿Napoleón? Debate."""
    t0, t1, trans = 22.5, 43.8, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("triste" if lt < 7.6 else "pensando", self.B, expr="triste" if lt < 7.6 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.cuarto_verde(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 12.3:
            for k, x in enumerate((900, 1150)):
                kid(ctx, x, 900, lt, 1.4, -1, "mareado", "facepalm", "harapos")
            if lt > 7.6:
                for k in range(4):
                    u = (lt * 0.5 + k / 4) % 1
                    _ell = V._ell
                    _ell(ctx, 1500 + k * 40, 600 - 300 * u, 60 + 40 * u, 30 + 20 * u)
                    ctx.set_source_rgba(0.5, 0.9, 0.5, 0.35 * (1 - u)); ctx.fill()
        else:
            p = kid(ctx, 1200, 900, lt, 1.7, -1, "chulo", "jarras", "dickens")
            jj = world_joints(p)
            hx, hy = jj["head"]
            ctx.move_to(hx - 110, hy - 40); ctx.curve_to(hx - 60, hy - 120, hx + 60, hy - 120, hx + 110, hy - 40); ctx.close_path()
            ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.fill()
            pop_text(ctx, "?", 1450, 450, win(lt, 12.5, 12.9), 150, GOLD, 12, 8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "OBREROS ENVENENADOS", 1250, 140, win(lt, 0.2, 0.6) * (lt < 7.6), 70, RED, 10, -3)
        pop_text(ctx, "PAREDES + HUMEDAD = VENENO", 1250, 140, win(lt, 7.7, 8.1) * (lt < 12.3), 56, WHITE, 8, -3)
        pop_text(ctx, "¿NAPOLEÓN?", 1250, 140, win(lt, 12.4, 12.8), 90, GOLD, 12, -4)
        pop_text(ctx, "(SIGUE EN DEBATE)", 1250, 250, win(lt, 18.1, 18.5), 50, WHITE, 8, -3)
        hud(ctx, lt, 2, LEVEL[3], LEVEL[2], 18.1, 19.2)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (7.7, S.whoosh(1.0), 0.4), (12.4, S.boom(0.5), 0.4), (18.1, S.pop(), 0.3)]


class S02c(Scene):
    """Y ahora sí, el número uno. Brilla en la oscuridad."""
    t0, t1, trans = 43.8, 46.85, "flash"
    show_jager = False

    def bg(self, ctx, lt):
        ctx.set_source_rgb(0.02, 0.04, 0.02); ctx.paint()
        glow(ctx, 960, 540, 500, V.RADIUM, 0.5 * win(lt, 1.2, 2.2))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 1…", 960, 540, win(lt, 0.2, 0.6), 180, V.RADIUM, 14, -5)
        hud(ctx, lt, 2, LEVEL[2])

    def sfx(self):
        return [(0.2, S.drone(2.5, 40), 0.6)]


# =============================================================================
# Nº 1 · RADIO (48.2 s)
# =============================================================================
class S01a(Scene):
    """El radio brillaba en la oscuridad y lo pusieron en todo: cremas, polvos, pasta de dientes y bebidas «energéticas»."""
    t0, t1, trans = 2.23, 19.3, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("presentar" if lt < 8.0 else "doble_pulgar", self.B, expr="estrella" if lt > 5.5 else "feliz"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((10.5, "CREMA"), (11.6, "POLVOS"), (12.8, "PASTA"), (14.3, "BEBIDA"))):
            u = back(win(lt, t, t + 0.3))
            if u > 0:
                V.radium_jar(ctx, 850 + i * 300, 640, 1.2 * u, s, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RADIO", 1250, 180, win(lt, 0.0, 0.4), 140, V.RADIUM, 14, -5)
        pop_text(ctx, "«¡MARAVILLOSO!»", 1250, 330, win(lt, 5.5, 5.9) * (lt < 10.3), 70, GOLD, 10, -3)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6), (5.5, S.pop(900, 1600), 0.4)] + [(t, S.pop(), 0.4) for t in (10.5, 11.6, 12.8, 14.3)]


class S01b(Scene):
    """Las «chicas del radio» pintaban esferas de relojes y afinaban el pincel con los labios. Una y otra vez."""
    t0, t1, trans = 19.3, 32.87, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.fabrica_relojes(ctx, lt, win(lt, 2.0, 4.0))

    def mid(self, ctx, lt, jp):
        p = V.lady(ctx, 800, 900, lt, 1.6, 1, "feliz", None, (0.85, 0.85, 0.80), 1.1, hair=(0.4, 0.25, 0.15))
        jj = world_joints(p)
        hx, hy = jj["head"]
        lick = abs(math.sin(lt * 1.6)) if lt > 9.0 else 0
        bx, by = lerp(1100, hx + 30, lick), lerp(640, hy + 30, lick)
        ctx.move_to(bx - 60, by + 40); ctx.line_to(bx, by); ctx.set_source_rgb(0.6, 0.45, 0.28); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(bx, by, 7, 0, 2 * math.pi); ctx.set_source_rgb(*V.RADIUM); ctx.fill()
        V.watch_dial(ctx, 1300, 600, 0.9, win(lt, 3.0, 4.0), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«LAS CHICAS DEL RADIO»", 960, 150, win(lt, 0.0, 0.4) * (lt < 9.0), 70, V.RADIUM, 10, -3)
        pop_text(ctx, "EL PINCEL… A LOS LABIOS", 960, 150, win(lt, 9.1, 9.5), 70, RED, 10, -3)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.0, S.riser(1.0), 0.3), (9.1, S.stamp_hit(), 0.5)]


class S01c(Scene):
    """Enfermaron gravemente: se les deshacía la mandíbula. Fueron a juicio y cambiaron las leyes de seguridad laboral. 100 %."""
    t0, t1, trans = 32.87, 48.25, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 4.6:
            return pose("triste", self.B, expr="triste"), ()
        return pose("pulgar_arriba" if lt < 10.2 else "sorpresa", self.B, expr="feliz" if lt < 10.2 else "sorprendido"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 4.6:
            V.skull(ctx, 1250, 520, 1.8 * back(win(lt, 0.2, 0.6)), (0.75, 1.0, 0.7))
        elif lt < 10.2:
            for k, x in enumerate((1000, 1250, 1500)):
                V.lady(ctx, x, 900, lt, 1.3, 0, "enfadado", "stop" if k == 1 else "jarras", (0.85, 0.85, 0.80), 1.1, hair=(0.4, 0.25, 0.15))
        else:
            u = back(win(lt, 10.2, 10.6))
            ctx.save(); ctx.translate(1250, 480); ctx.scale(2.0 * u, 2.0 * u)
            V10.asco_meter(ctx, -190, -28, 380, 1.0, lt, "PELIGRÓMETRO", DANGER)
            ctx.restore()
            glow(ctx, 1250, 480, 500, V.RADIUM, 0.4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MANDÍBULAS DESHECHAS", 1250, 150, win(lt, 2.1, 2.5) * (lt < 4.6), 70, RED, 10, -3)
        pop_text(ctx, "A JUICIO", 1250, 150, win(lt, 4.7, 5.1) * (lt < 7.0), 90, GOLD, 12, -4)
        pop_text(ctx, "LEYES DE SEGURIDAD", 1250, 150, win(lt, 7.1, 7.5) * (lt < 10.2), 70, (0.4, 1, 0.5), 10, -3)
        stamp(ctx, "100 % · BRILLANTE", 1250, 720, win(lt, 10.7, 11.1), 100, RED, -6)
        hud(ctx, lt, 1, LEVEL[2], LEVEL[1], 10.2, 11.0)

    def sfx(self):
        return [(0.2, S.drone(1.5, 45), 0.5), (4.7, S.stamp_hit(), 0.6), (7.1, S.pop(900, 1600), 0.5), (10.2, S.riser(0.6), 0.4),
                (10.7, S.boom(1.2), 0.9)]


# =============================================================================
# VEREDICTO (54.6 s)
# =============================================================================
class V_Recuento(Scene):
    """Recuento de las diez modas y: la próxima vez que una moda de hoy te parezca horrible, acuérdate de esta lista."""
    t0, t1, trans = 0.0, 27.4, "open"
    B = Pose(x=360, ground=900, scale=1.7)
    MODAS = ("ZAPATOS DE PUNTA", "PEINADOS GIGANTES", "CORSÉ", "BELLADONA", "PLOMO EN LA CARA", "CRINOLINA",
             "SOMBREROS DE MERCURIO", "RAYOS X EN LA ZAPATERÍA", "VERDE ARSÉNICO", "RADIO")

    def jager(self, lt):
        return pose("contar" if lt < 21.1 else "senalar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 720, 60, 1120, 900, 30); ctx.set_source_rgba(0.97, 0.95, 0.88, 0.95); ctx.fill()
        for i, s in enumerate(self.MODAS):
            u = win(lt, 1.4 + i * 1.72, 1.8 + i * 1.72)
            if u <= 0:
                continue
            y = 120 + i * 84
            ctx.arc(800, y, 30, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
            text_center(ctx, str(10 - i), 800, y + 12, 34, INK, "Inter Display", outline=0, alpha=min(1, u))
            text_center(ctx, s, 1300, y + 14, 40, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿UNA MODA DE HOY ES HORRIBLE?", 1280, 1000, win(lt, 21.2, 21.6), 50, GOLD, 8, -3)
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(1.4 + i * 1.72, S.pop(500 + i * 60, 1300), 0.4) for i in range(10)] + [(21.2, S.boom(0.5), 0.4)]


class V_Elige(Scene):
    """¿Cuál te habrías atrevido a llevar? Yo, los zapatos de punta: peligrosos, pero con estilo."""
    t0, t1, trans = 27.4, 37.07, "zoom"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 4.1 else "chulo", self.B, expr="pensativo" if lt < 4.1 else "chulo"), ()

    def bg(self, ctx, lt):
        V.salon_medieval(ctx, lt) if lt > 4.1 else F.plato(ctx, lt, number=10, show_meter=False)

    def front(self, ctx, lt, jp):
        if lt > 4.1:
            V.poulaines(ctx, jp, 1.2, True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CUÁL TE ATREVERÍAS?", 1250, 200, win(lt, 1.5, 1.9) * (lt < 4.1), 80, GOLD, 10, -4)
        pop_text(ctx, "CON ESTILO", 1350, 300, win(lt, 8.3, 8.7), 100, GOLD, 12, -4)
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(1.5, S.pop(), 0.4), (4.1, S.whoosh(0.5), 0.4), (8.3, S.pop(900, 1600), 0.5)]


class V_CTA(Scene):
    """Like (no tiene plomo), suscríbete, ¿Egipto, Lejano Oeste o Japón samurái? Me quedo con mi camiseta del 69."""
    t0, t1, trans = 37.07, 54.65, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.9:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.3, 0.9))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 6.4:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.1, 3.7))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 13.7:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("senalarse", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 2.9:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 6.4:
            P.sub_button(ctx, 1280, 560, win(lt, 2.9, 3.2), win(lt, 3.6, 3.8))
        elif lt < 13.7:
            for i, s in enumerate(("EGIPTO", "LEJANO OESTE", "JAPÓN SAMURÁI")):
                u = back(win(lt, 10.0 + i * 0.9, 10.4 + i * 0.9))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(960 + i * 380, 560); ctx.scale(u, u)
                rounded(ctx, -175, -60, 350, 120, 24); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 40, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO TIENE PLOMO", 1200, 300, win(lt, 1.0, 1.4) * (lt < 2.9), 64, GOLD, 8, -3)
        pop_text(ctx, "MODAS PELIGROSAS POR TI", 1280, 340, win(lt, 3.9, 4.3) * (lt < 6.4), 54, GOLD, 8, -3)
        pop_text(ctx, "PRÓXIMO «¿SOBREVIVIRÍAS…?»", 1300, 300, win(lt, 6.5, 6.9) * (lt < 13.7), 60, WHITE, 8, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 13.8, 14.1), 110, GOLD, 12, -4)
        pop_text(ctx, "CAMISETA DEL 69", 1350, 340, win(lt, 14.6, 15.0), 70, WHITE, 10, -3)
        if lt > 16.9:
            ctx.set_source_rgba(0, 0, 0, win(lt, 16.9, 17.5)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (2.9, S.pop(), 0.4), (3.6, S.pop(900, 1600), 0.6)] + \
            [(10.0 + i * 0.9, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(13.8, S.boom(0.5), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz12/b00_gancho.mp3", "salida/v12_gancho.mp4", [G_Incomodo(), G_Top(), G_Avance(), G_Medidor()]),
    "n10": ("salida/voz12/n10.mp3", "salida/v12_n10.mp4", [intro(10, "ZAPATOS DE PUNTA", V.salon_medieval, 3.07), S10a(), S10b(), S10c()]),
    "n09": ("salida/voz12/n09.mp3", "salida/v12_n09.mp4", [intro(9, "PEINADOS GIGANTES", V.versalles, 3.33), S09a(), S09b(), S09c()]),
    "n08": ("salida/voz12/n08.mp3", "salida/v12_n08.mp4", [intro(8, "EL CORSÉ", lambda c, lt: V.salon_victoriano(c, lt, False), 2.4), S08a(), S08b()]),
    "n07": ("salida/voz12/n07.mp3", "salida/v12_n07.mp4", [intro(7, "BELLADONA EN LOS OJOS", V.palazzo, 3.3), S07a(), S07b(), S07c()]),
    "n06": ("salida/voz12/n06.mp3", "salida/v12_n06.mp4", [intro(6, "MAQUILLAJE DE PLOMO", V.salon_medieval, 3.1), S06a(), S06b()]),
    "n05": ("salida/voz12/n05.mp3", "salida/v12_n05.mp4", [intro(5, "LA CRINOLINA", V.versalles, 2.73), S05a(), S05b(), S05c()]),
    "n04": ("salida/voz12/n04.mp3", "salida/v12_n04.mp4", [intro(4, "SOMBREROS DE MERCURIO", V.sombrereria, 3.17), S04a(), S04b()]),
    "n03": ("salida/voz12/n03.mp3", "salida/v12_n03.mp4", [intro(3, "RAYOS X EN LA ZAPATERÍA", V.zapateria, 4.03), S03a(), S03b(), S03c()]),
    "n02": ("salida/voz12/n02.mp3", "salida/v12_n02.mp4", [intro(2, "VERDE DE ARSÉNICO", V.cuarto_verde, 3.07), S02a(), S02b(), S02c()]),
    "n01": ("salida/voz12/n01.mp3", "salida/v12_n01.mp4", [intro(1, "EL RADIO", lambda c, lt: V.fabrica_relojes(c, lt, 0.7), 2.23), S01a(), S01b(), S01c()]),
    "b99": ("salida/voz12/b99_veredicto.mp3", "salida/v12_b99.mp4", [V_Recuento(), V_Elige(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
