"""Vídeo 11 · ¿Sobrevivirías un día en el Titanic? (serie «¿Sobrevivirías…?», cap. 6)

Uso: python3 tools/v11_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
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
from jager import v3, v4 as V4, v8 as V8, v10 as V10, v11 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)

M.MUSIC = "vals_titanic"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
CYAN = (0.6, 0.85, 1.0)
D14, D15 = "DOM 14 ABR", "LUN 15 ABR"


def hud(ctx, lt, day, hour, life, life_to=None, t0=0.0, t1=0.6):
    V.ship_clock(ctx, 250, 80, day, hour)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def cap(ctx, jp):
    V.flat_cap(ctx, jp)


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


def captain(ctx, x, ground, lt, s=1.6, facing=-1, expr="neutral", name=None):
    p = kid(ctx, x, ground, lt, s, facing, expr, name, "marinero2")
    jj = world_joints(p)
    hx, hy = jj["head"]
    r = 40 * s
    ctx.move_to(hx - r * 0.85, hy + r * 0.25)
    ctx.curve_to(hx - r * 0.8, hy + r * 1.3, hx + r * 0.8, hy + r * 1.3, hx + r * 0.85, hy + r * 0.25)
    ctx.curve_to(hx + r * 0.3, hy + r * 0.7, hx - r * 0.3, hy + r * 0.7, hx - r * 0.85, hy + r * 0.25)
    ctx.set_source_rgb(0.95, 0.95, 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2.5); ctx.stroke()
    return p


def lookout(ctx, x, ground, lt, s=1.4, facing=1, expr="neutral", name=None):
    return kid(ctx, x, ground, lt, s, facing, expr, name, "marinero")


# =============================================================================
# GANCHO (37.9 s)
# =============================================================================
class A_Camarote(Scene):
    """Domingo 14 de abril de 1912. Camarote pequeñito en el barco más grande del mundo. Rumbo a NY. Billete de tercera."""
    t0, t1, trans = 0.0, 13.87, "open"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.4:
            return pose("bostezar", self.B, expr="bostezo"), ()
        if lt < 11.9:
            return pose("mirar_lejos", self.B, expr="sorprendido"), ()
        p = self.B.copy(expr="feliz")
        return reach(p, "r", (820, 520)), ARM_R

    def bg(self, ctx, lt):
        V.camarote(ctx, lt)
        V.bunk_bed(ctx, 1250, 880, 1.2)
        V.washbasin(ctx, 1700, 880)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)
        if lt > 11.9:
            jj = world_joints(jp)
            ctx.save(); ctx.translate(jj["hand_r"][0] + 60, jj["hand_r"][1] - 30); ctx.rotate(-0.1)
            rounded(ctx, -90, -55, 180, 110, 8); ctx.set_source_rgb(0.97, 0.92, 0.75); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            text_center(ctx, "3.ª CLASE", 0, 0, 30, RED, "Inter Display", outline=0)
            text_center(ctx, "WHITE STAR", 0, 36, 20, INK, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "14 DE ABRIL DE 1912", 1250, 180, win(lt, 0.1, 0.5) * (lt < 8.5), 76, GOLD, 10, -3)
        pop_text(ctx, "RUMBO A NUEVA YORK", 1250, 180, win(lt, 8.6, 9.0) * (lt < 11.9), 70, WHITE, 10, -3)
        pop_text(ctx, "BILLETE DE TERCERA", 1250, 180, win(lt, 12.0, 12.4), 70, RED, 10, -3)
        hud(ctx, lt, D14, "07:00", 1.0)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (3.4, S.whoosh(0.5), 0.3), (8.6, S.pop(), 0.4), (12.0, S.pop(900, 1600), 0.4)]


class A_Titanic(Scene):
    """El barco se llama Titanic. Arenques, la piscina de los ricos, seis avisos de hielo... y a las 23:40 todo cambia."""
    t0, t1, trans = 13.87, 28.0, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_dia(ctx, lt)
        V.titanic(ctx, lerp(2500, 960, ease_out(win(lt, 0.0, 2.0))), 700, 1.5, lt)

    def mid(self, ctx, lt, jp):
        if lt > 2.2:
            card(ctx, 700, 920, win(lt, 2.2, 2.5) * (lt < 10.5), "ARENQUES", lambda c: V8.fish(c, 0, 20, 1.3), 300, 220, 36)
            card(ctx, 1100, 920, win(lt, 4.0, 4.3) * (lt < 10.5), "LA PISCINA", lambda c: V.pool(c, 0, 50, 0.3, lt), 300, 220, 36)
            card(ctx, 1500, 920, win(lt, 6.0, 6.3) * (lt < 10.5), "6 AVISOS", lambda c: V.ice_warning(c, 0, 10, 0.5), 300, 220, 36)
        if lt > 10.5:
            ctx.set_source_rgba(0, 0, 0.05, 0.7 * win(lt, 10.5, 11.2)); ctx.paint()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TITANIC", 960, 160, win(lt, 0.4, 0.8) * (lt < 2.2), 170, GOLD, 16, -4)
        pop_text(ctx, "23:40", 960, 420, win(lt, 10.6, 11.0), 220, RED, 16, -4)
        hud(ctx, lt, D14, "07:00", 1.0)

    def sfx(self):
        return [(0.0, S.whoosh(1.2), 0.5), (0.4, S.boom(1.2), 0.8), (2.2, S.pop(), 0.4), (4.0, S.pop(), 0.4), (6.0, S.pop(), 0.4),
                (10.6, S.drone(2.0, 45), 0.6)]


class A_Botes(Scene):
    """A bordo, unas 2.200 personas. Y botes para la mitad."""
    t0, t1, trans = 28.0, 32.93, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("miedo" if lt > 2.9 else "explicar_uno", self.B, expr="asustado" if lt > 2.9 else "hablando"), ()

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        n = int(lerp(0, 2200, ease(win(lt, 0.2, 2.0))))
        text_center(ctx, f"{n:,}".replace(",", ".") + " PERSONAS", 1250, 360, 90, WHITE, "Inter Display", outline=10)
        u = win(lt, 2.9, 3.3)
        if u > 0:
            for k in range(10):
                V.lifeboat(ctx, 900 + (k % 5) * 170, 620 + (k // 5) * 120, 0.45 * back(u), 0, 0, lt)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "BOTES PARA LA MITAD", 1250, 900, win(lt, 3.2, 3.6), 80, RED, -5)
        hud(ctx, lt, D14, "07:00", 1.0)

    def sfx(self):
        return [(0.2, S.riser(1.8), 0.4), (2.9, S.pop(), 0.4), (3.2, S.stamp_hit(), 0.8)]


class A_Titulo(Scene):
    """¿Sobrevivirías un día en el Titanic? Vamos a comprobarlo."""
    t0, t1, trans = 32.93, 37.9, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 1.4 else "chulo", self.B, expr="pensativo" if lt < 1.4 else "chulo"), ()

    def bg(self, ctx, lt):
        V.oceano_dia(ctx, lt)
        V.titanic(ctx, 1350, 760, 0.8, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS", 1250, 160, win(lt, 1.4, 1.8), 100, WHITE, 12, -4)
        pop_text(ctx, "UN DÍA EN EL", 1250, 280, win(lt, 1.8, 2.2), 80, WHITE, 10, -4)
        pop_text(ctx, "TITANIC?", 1250, 410, win(lt, 2.2, 2.6), 140, GOLD, 14, -4)
        hud(ctx, lt, D14, "07:00", 1.0)
        if lt > 4.4:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.4, 4.95)); ctx.paint()

    def sfx(self):
        return [(1.4, S.boom(0.8), 0.6), (1.8, S.pop(), 0.4), (2.2, S.boom(1.0), 0.7)]


# =============================================================================
# BLOQUE 1 · LA TERCERA CLASE (46.6 s)
# =============================================================================
class B_Tercera(Scene):
    """La tercera no era un agujero: litera con sábanas, lavabo, luz eléctrica y comida incluida. Mejor que en casa."""
    t0, t1, trans = 0.0, 16.27, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 7.3 else "contar", self.B, expr="feliz" if lt < 7.3 else "hablando"), ()

    def bg(self, ctx, lt):
        V.camarote(ctx, lt)
        V.bunk_bed(ctx, 1550, 880, 1.2)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((7.4, "LITERA CON SÁBANAS"), (8.8, "LAVABO"), (9.9, "LUZ ELÉCTRICA"), (11.2, "COMIDA INCLUIDA"))):
            u = win(lt, t, t + 0.3)
            if u <= 0:
                continue
            y = 300 + i * 110
            check(ctx, 820, y, 0.8, u)
            text_center(ctx, s, 1120, y + 16, 46, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PRIMERA SORPRESA", 1250, 150, win(lt, 0.0, 0.3) * (lt < 1.4), 80, GOLD, 10, -3)
        pop_text(ctx, "NO ERA UN AGUJERO", 1250, 150, win(lt, 1.4, 1.8) * (lt < 7.3), 80, WHITE, 10, -3)
        stamp(ctx, "MEJOR QUE EN CASA", 1100, 820, win(lt, 13.4, 13.8), 70, (0.2, 0.6, 0.3), -5)
        hud(ctx, lt, D14, "08:00", 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.4, S.pop(), 0.4)] + [(t, S.pop(700, 1400), 0.4) for t in (7.4, 8.8, 9.9, 11.2)] + \
            [(13.4, S.stamp_hit(), 0.6)]


class B_Banyeras(Scene):
    """Para más de 700 pasajeros de tercera, solo dos bañeras. Pedir cita... para el año siguiente."""
    t0, t1, trans = 16.27, 29.23, "whip"
    B = Pose(x=1640, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("facepalm" if lt > 8.1 else "jarras", self.B, expr="aburrido" if lt > 8.1 else "enfadado"), ()

    def bg(self, ctx, lt):
        V.camarote(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.bathtub(ctx, 380, 880, 0.9)
        V.bathtub(ctx, 760, 880, 0.9)
        for k in range(6):
            kid(ctx, 1000 + k * 100, 900, lt, 1.1, -1, "aburrido", None, ("basico", "harapos", "jersey", "abuela")[k % 4])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "+700 PASAJEROS", 960, 200, win(lt, 2.6, 3.0), 90, WHITE, 10, -3)
        pop_text(ctx, "2 BAÑERAS", 960, 330, win(lt, 7.3, 7.7), 110, RED, 12, -4)
        pop_text(ctx, "PIDE CITA… PARA 1913", 960, 460, win(lt, 8.2, 8.6), 60, GOLD, 8, -3)
        hud(ctx, lt, D14, "08:30", 1.0)

    def sfx(self):
        return [(2.6, S.pop(), 0.4), (7.3, S.boom(0.6), 0.6), (8.2, S.pop(900, 1600), 0.4)]


class B_Desayuno(Scene):
    """El menú de ese día se conserva: gachas, arenques ahumados, patatas, jamón con huevos, pan y mermelada, té o café."""
    t0, t1, trans = 29.23, 46.6, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 13.4:
            return pose("doble_pulgar" if lt > 11.0 else "presentar", self.B, expr="feliz"), ()
        return pose("senalar_arriba", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.comedor_tercera(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        lines = ("GACHAS DE AVENA", "ARENQUES AHUMADOS", "PATATAS ASADAS", "JAMÓN CON HUEVOS", "PAN Y MERMELADA", "TÉ O CAFÉ")
        vis = lines[: max(0, min(6, int((lt - 4.2) / 1.3) + 1))] if lt > 4.2 else ()
        V.menu_card(ctx, 1250, 520, 1.1, back(win(lt, 1.0, 1.4)), vis)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NADA MAL", 1250, 980, win(lt, 12.5, 12.9) * (lt < 13.4), 60, GOLD, 8, -3)
        pop_text(ctx, "PERO ARRIBA…", 1250, 140, win(lt, 13.5, 13.9), 80, GOLD, 10, -3)
        hud(ctx, lt, D14, "09:00", 1.0)

    def sfx(self):
        return [(1.0, S.pop(), 0.4)] + [(4.2 + i * 1.3, S.pop(600 + 60 * i, 1300), 0.3) for i in range(6)] + [(13.5, S.whoosh(0.5), 0.4)]


# =============================================================================
# BLOQUE 2 · LA PRIMERA CLASE (49.2 s)
# =============================================================================
class C_Primera(Scene):
    """Primera: un hotel de lujo flotante. Gimnasio, baño turco, squash y una piscina climatizada en 1912."""
    t0, t1, trans = 0.0, 17.67, "open"
    show_jager = False

    def bg(self, ctx, lt):
        V.cubierta_primera(ctx, lt)
        V.pool(ctx, 1100, 880, 1.0, lt)
        V.mech_horse(ctx, 420, 880, 1.0, lt)
        V.exercise_bike(ctx, 1650, 880, 1.1, lt)

    def mid(self, ctx, lt, jp):
        kid(ctx, 420, 760, lt, 1.0, 1, "feliz", "celebrar", "amo")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HOTEL DE LUJO FLOTANTE", 960, 180, win(lt, 0.1, 0.5) * (lt < 3.9), 74, GOLD, 10, -3)
        for i, (t, s) in enumerate(((3.9, "GIMNASIO"), (6.6, "BAÑO TURCO"), (8.0, "SQUASH"))):
            pop_text(ctx, s, 600 + i * 380, 300, win(lt, t, t + 0.3) * (lt < 10.0), 60, WHITE, 8, -3)
        pop_text(ctx, "PISCINA CLIMATIZADA", 1100, 300, win(lt, 10.0, 10.4), 80, CYAN, 10, -3)
        pop_text(ctx, "EN 1912", 1100, 420, win(lt, 15.6, 16.0), 70, GOLD, 10, -3)
        hud(ctx, lt, D14, "10:00", 1.0)

    def sfx(self):
        return [(0.1, S.boom(0.6), 0.5)] + [(t, S.pop(), 0.4) for t in (3.9, 6.6, 8.0)] + [(10.0, S.pop(900, 1600), 0.5)]


class C_Suite(Scene):
    """Las suites costaban una fortuna, decenas de miles de euros de hoy. A bordo, hombres como John Jacob Astor."""
    t0, t1, trans = 17.67, 29.53, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("flipando" if lt < 6.6 else "senalar", self.B, expr="flipando" if lt < 6.6 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.cubierta_primera(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.6:
            for k in range(10):
                u = ease_out(win(lt, 0.4 + k * 0.12, 1.2 + k * 0.12))
                V10.coin(ctx, 950 + (k % 5) * 160, lerp(-60, 500 + (k // 5) * 100, u), 42, "€")
        else:
            p = kid(ctx, 1300, 900, lt, 1.9, -1, "chulo", "jarras", "dickens")
            jj = world_joints(p)
            hx, hy = jj["head"]
            ctx.rectangle(hx - 45, hy - 150, 90, 100); ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.fill()
            ctx.rectangle(hx - 70, hy - 55, 140, 16); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DECENAS DE MILES DE €", 1250, 160, win(lt, 2.8, 3.2) * (lt < 6.6), 70, GOLD, 10, -3)
        pop_text(ctx, "JOHN JACOB ASTOR", 1250, 160, win(lt, 6.7, 7.1), 80, GOLD, 10, -3)
        pop_text(ctx, "DE LOS MÁS RICOS DEL MUNDO", 1250, 270, win(lt, 7.6, 8.0), 54, WHITE, 8, -3)
        hud(ctx, lt, D14, "10:30", 1.0)

    def sfx(self):
        return [(0.4, S.coins(8), 0.5), (6.7, S.boom(0.5), 0.4), (7.6, S.pop(), 0.4)]


class C_Separados(Scene):
    """Desde tercera solo mirabas de lejos: clases separadas. Tu lujo: pan con mantequilla. Y en la radio, mensajes preocupantes."""
    t0, t1, trans = 29.53, 49.25, "zoom"
    B = Pose(x=600, ground=1020, scale=1.2)

    def jager(self, lt):
        return pose("triste" if lt < 10.4 else "pensando", self.B, expr="triste" if lt < 10.4 else "pensativo"), ()

    def bg(self, ctx, lt):
        ctx.save(); ctx.rectangle(0, 0, 1920, 520); ctx.clip()
        ctx.translate(0, -360); V.cubierta_primera(ctx, lt); V.pool(ctx, 1100, 880, 1.0, lt)
        ctx.restore()
        ctx.save(); ctx.rectangle(0, 540, 1920, 540); ctx.clip()
        ctx.translate(0, 140); V.comedor_tercera(ctx, lt)
        ctx.restore()
        ctx.rectangle(0, 515, 1920, 30); ctx.set_source_rgb(*INK); ctx.fill()
        for k in range(0, 1920, 60):
            ctx.move_to(k, 520); ctx.line_to(k, 540); ctx.set_source_rgb(0.6, 0.6, 0.6); ctx.set_line_width(6); ctx.stroke()

    def front(self, ctx, lt, jp):
        cap(ctx, jp)
        if 10.4 < lt < 14.0:
            jj = world_joints(jp)
            rounded(ctx, jj["hand_r"][0] - 30, jj["hand_r"][1] - 20, 60, 30, 8); ctx.set_source_rgb(0.95, 0.85, 0.55); ctx.fill()

    def mid(self, ctx, lt, jp):
        kid(ctx, 1200, 470, lt, 1.0, -1, "chulo", "jarras", "amo")
        kid(ctx, 1500, 470, lt, 1.0, -1, "feliz", "presentar", "dickens")
        if lt > 14.0:
            V.telegraph(ctx, 1400, 860, 0.8, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1.ª CLASE", 300, 240, win(lt, 0.2, 0.6), 60, GOLD, 8, -3)
        pop_text(ctx, "3.ª CLASE", 300, 620, win(lt, 0.6, 1.0), 60, WHITE, 8, -3)
        stamp(ctx, "SEPARADOS", 960, 530, win(lt, 3.4, 3.8) * (lt < 10.4), 90, RED, -4)
        pop_text(ctx, "LUJO = PAN CON MANTEQUILLA", 1250, 680, win(lt, 10.5, 10.9) * (lt < 14.0), 50, GOLD, 8, -3)
        pop_text(ctx, "LA RADIO…", 1400, 680, win(lt, 14.1, 14.5), 70, CYAN, 8, -3)
        hud(ctx, lt, D14, "11:00", 1.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.4, S.stamp_hit(), 0.6), (10.5, S.pop(), 0.4), (14.1, S.riser(1.5), 0.4)]


# =============================================================================
# BLOQUE 3 · AVISOS DE HIELO (50.4 s)
# =============================================================================
class D_Misa(Scene):
    """El capitán Smith dirigió una misa. Estaba previsto un simulacro de botes. Nunca se hizo."""
    t0, t1, trans = 0.0, 11.73, "open"
    B = Pose(x=1550, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("reverencia" if lt < 5.4 else "pensando", self.B.copy(facing=-1), expr="neutral" if lt < 5.4 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.cubierta_primera(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        captain(ctx, 600, 900, lt, 1.8, 1, "neutral", "explicar")
        for k in range(3):
            kid(ctx, 1000 + k * 170, 900, lt, 1.3, -1, "neutral", None, ("abuela", "dickens", "basico")[k])
        if lt > 5.4:
            V.lifeboat(ctx, 1200, 380, 0.9 * back(win(lt, 5.5, 5.9)), 0, 0, lt)
            ban(ctx, 1200, 360, 200, win(lt, 10.3, 10.7))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MISA DEL CAPITÁN SMITH", 960, 140, win(lt, 0.3, 0.7) * (lt < 5.4), 70, GOLD, 10, -3)
        pop_text(ctx, "SIMULACRO DE BOTES", 1200, 140, win(lt, 5.5, 5.9), 70, WHITE, 10, -3)
        stamp(ctx, "NUNCA SE HIZO", 1200, 620, win(lt, 10.4, 10.8), 80, RED, -5)
        hud(ctx, lt, D14, "10:30", 1.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (5.5, S.pop(), 0.4), (10.4, S.stamp_hit(), 0.8)]


class D_Radio(Scene):
    """Los telegrafistas no paraban: llegaban avisos de hielo, pero trabajaban para una empresa privada y priorizaban mensajes de pasajeros."""
    t0, t1, trans = 11.73, 42.3, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 12.9:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 25.3:
            return pose("explicar_uno", self.B, expr="nervioso"), ()
        return pose("facepalm", self.B, expr="aburrido"), ()

    def bg(self, ctx, lt):
        V.sala_radio(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        kid(ctx, 1200, 900, lt, 1.5, -1, "nervioso", "explicar_uno", "empleado")
        V.telegraph(ctx, 1000, 600, 0.9, lt)
        for k, t in enumerate((4.3, 6.4, 8.4, 10.7)):
            if t < lt < 25.3:
                V.ice_warning(ctx, 700 + k * 180, 260 + (k % 2) * 60, 0.75, back(win(lt, t, t + 0.3)))
        if lt > 18.0:
            for i, (t, s) in enumerate(((18.0, "SALUDOS"), (19.6, "NEGOCIOS"), (21.0, "HOTELES"))):
                card(ctx, 1450 + (i - 1) * 260, 260, win(lt, t, t + 0.3) * (lt < 25.3), s, None, 240, 90, 34)
        if lt > 25.3:
            V.paper_pile(ctx, 1500, 620, int(min(10, (lt - 25.3) * 4)), 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡HIELO!", 1250, 130, win(lt, 8.4, 8.8) * (lt < 12.9), 100, RED, 12, -4)
        pop_text(ctx, "EMPRESA PRIVADA (MARCONI)", 1250, 130, win(lt, 12.9, 13.3) * (lt < 25.3), 56, WHITE, 8, -3)
        pop_text(ctx, "ALGUNOS AL PUENTE…", 1250, 130, win(lt, 25.3, 25.7) * (lt < 27.6), 64, WHITE, 8, -3)
        pop_text(ctx, "OTROS, AL MONTÓN", 1250, 130, win(lt, 27.7, 28.1), 70, RED, 10, -3)
        hud(ctx, lt, D14, "13:00" if lt < 15 else "19:00", 1.0)

    def sfx(self):
        return [(t, S.pop(400, 800), 0.4) for t in (4.3, 6.4, 8.4, 10.7)] + [(12.9, S.pop(), 0.4)] + \
            [(t, S.pop(), 0.3) for t in (18.0, 19.6, 21.0)] + [(27.7, S.stamp_hit(), 0.5)]


class D_Velocidad(Scene):
    """El barco siguió a toda velocidad, unos 40 km/h, para llegar cuanto antes. Y cayó la noche."""
    t0, t1, trans = 42.3, 50.4, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_dia(ctx, lt)
        ctx.set_source_rgba(0.02, 0.03, 0.10, 0.85 * win(lt, 6.0, 7.6)); ctx.paint()
        V.titanic(ctx, lerp(500, 1400, lt / 8.0), 700, 1.0, lt * 2, win(lt, 6.0, 7.0))
        for k in range(6):
            x = (k * 380 - lt * 600) % 2200 - 100
            ctx.move_to(x, 760 + (k % 3) * 40); ctx.line_to(x + 160, 760 + (k % 3) * 40)
            ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "≈ 40 KM/H", 960, 200, win(lt, 0.3, 0.7) * (lt < 6.0), 120, GOLD, 12, -4)
        pop_text(ctx, "Y CAYÓ LA NOCHE", 960, 200, win(lt, 6.8, 7.2), 90, WHITE, 10, -3)
        hud(ctx, lt, D14, "19:00" if lt < 6.8 else "22:00", 1.0)

    def sfx(self):
        return [(0.3, S.whoosh(1.0), 0.5), (6.8, S.drone(1.4, 45), 0.4)]


# =============================================================================
# BLOQUE 4 · LA NOCHE (48.8 s)
# =============================================================================
class E_Noche(Scene):
    """23:00. Frío terrible, mar plano como un espejo y sin luna: sin olas rompiendo, el iceberg es casi invisible."""
    t0, t1, trans = 0.0, 16.37, "open"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt)
        V.titanic(ctx, 700, 700, 0.9, lt, 1.0)
        a = 0.25 if lt < 11.7 else lerp(0.25, 0.8, win(lt, 11.7, 13.0))
        ctx.push_group(); V.iceberg(ctx, 1550, 700, 0.8, lt, False); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FRÍO TERRIBLE", 960, 160, win(lt, 2.1, 2.5) * (lt < 4.2), 90, CYAN, 10, -3)
        pop_text(ctx, "MAR COMO UN ESPEJO", 960, 160, win(lt, 4.2, 4.6) * (lt < 6.4), 80, WHITE, 10, -3)
        pop_text(ctx, "SIN LUNA", 960, 160, win(lt, 6.4, 6.8) * (lt < 11.7), 100, WHITE, 10, -3)
        pop_text(ctx, "SIN OLAS = INVISIBLE", 1500, 380, win(lt, 11.8, 12.2), 60, RED, 8, -3)
        hud(ctx, lt, D14, "23:00", 1.0)

    def sfx(self):
        return [(0.0, S.drone(3.0, 45), 0.4), (2.1, S.whoosh(0.6), 0.3), (6.4, S.pop(300, 600), 0.4), (11.8, S.stamp_hit(), 0.5)]


class E_Cofa(Scene):
    """En la cofa, dos vigías sin prismáticos: la llave se la llevó un oficial cambiado de barco antes de zarpar."""
    t0, t1, trans = 16.37, 27.3, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.cofa(ctx, lt)

    def mid(self, ctx, lt, jp):
        lookout(ctx, 820, 660, lt, 1.4, 1, "pensativo", "mirar_lejos")
        lookout(ctx, 1100, 660, lt, 1.4, 1, "nervioso", None)
        if lt > 3.4:
            u = back(win(lt, 3.4, 3.8))
            ctx.save(); ctx.translate(1500, 400); ctx.scale(u, u)
            for sgn in (-1, 1):
                ctx.arc(sgn * 40, 0, 36, 0, 2 * math.pi); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill()
            ctx.restore()
            ban(ctx, 1500, 400, 150, win(lt, 3.6, 4.0))
        if lt > 4.7:
            u = back(win(lt, 4.7, 5.1))
            ctx.save(); ctx.translate(1500, 680); ctx.scale(u, u)
            ctx.arc(-40, 0, 26, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.set_line_width(12); ctx.stroke()
            ctx.move_to(-14, 0); ctx.line_to(60, 0); ctx.line_to(60, 20); ctx.move_to(40, 0); ctx.line_to(40, 16); ctx.stroke()
            ctx.restore()
            pop_text(ctx, "?", 1620, 640, win(lt, 5.2, 5.5), 100, GOLD, 10, 8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DOS VIGÍAS", 960, 160, win(lt, 0.1, 0.5) * (lt < 3.4), 90, WHITE, 10, -3)
        pop_text(ctx, "SIN PRISMÁTICOS", 960, 160, win(lt, 3.5, 3.9), 90, RED, 10, -3)
        hud(ctx, lt, D14, "23:10", 1.0)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (3.5, S.stamp_hit(), 0.6), (4.7, S.clink(2200, 0.3), 0.4)]


class E_Californian(Scene):
    """El Californian, parado entre el hielo, avisa. Respuesta: «Cállate, estoy ocupado». Media hora después apaga la radio."""
    t0, t1, trans = 27.3, 48.85, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt)
        V.titanic(ctx, 600, 720, 0.7, lt, 1.0)
        V.small_ship(ctx, 1500, 640, 0.6, lt < 17.0, "CALIFORNIAN")
        for k in range(3):
            V.iceberg(ctx, 1250 + k * 220, 700, 0.18, lt + k, False)

    def mid(self, ctx, lt, jp):
        if 3.3 < lt < 17.0:
            for k in range(3):
                u = ((lt - 3.3) * 0.8 + k / 3) % 1
                ctx.arc(1500, 520, 40 + 400 * u, math.pi * 0.85, math.pi * 1.15)
                ctx.set_source_rgba(0.6, 0.9, 1.0, 0.8 * (1 - u)); ctx.set_line_width(6); ctx.stroke()
        if 10.6 < lt < 17.0:
            u = back(win(lt, 10.6, 11.0))
            ctx.save(); ctx.translate(620, 330); ctx.scale(u, u)
            rounded(ctx, -360, -80, 720, 160, 40); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.move_to(-40, 80); ctx.line_to(0, 150); ctx.line_to(40, 80); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            text_center(ctx, "«¡CÁLLATE, ESTOY OCUPADO!»", 0, 18, 46, RED, "Inter Display", outline=0)
            ctx.restore()
        if lt > 17.0:
            V9_zzz(ctx, 1560, 520, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RODEADOS DE ICEBERGS", 1450, 300, win(lt, 3.4, 3.8) * (lt < 10.6), 54, CYAN, 8, -3)
        pop_text(ctx, "LITERALMENTE", 620, 520, win(lt, 12.4, 12.8) * (lt < 17.0), 54, GOLD, 8, -3)
        pop_text(ctx, "RADIO APAGADA", 1500, 380, win(lt, 17.1, 17.5), 70, RED, 10, -3)
        hud(ctx, lt, D14, "23:00" if lt < 17 else "23:30", 1.0)

    def sfx(self):
        return [(3.3, S.tick(), 0.4), (4.2, S.tick(), 0.4), (10.6, S.stamp_hit(), 0.7), (17.1, S.glitch_sfx(0.4), 0.5)]


def V9_zzz(ctx, x, y, lt):
    from jager import v9
    v9.zzz(ctx, x, y, lt)


# =============================================================================
# BLOQUE 5 · EL ICEBERG (56.6 s)
# =============================================================================
class F_Iceberg(Scene):
    """23:40. Fleet toca la campana: «¡Iceberg justo delante!». El barco gira; 37 segundos... y el iceberg roza el costado."""
    t0, t1, trans = 0.0, 19.37, "flash"
    show_jager = False

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 14 * win(lt, 16.5, 16.8) * (1 - win(lt, 18.0, 19.0)))

    def bg(self, ctx, lt):
        if lt < 8.7:
            V.cofa(ctx, lt)
        else:
            V.oceano_noche(ctx, lt)
            u = ease(win(lt, 8.7, 16.6))
            V.iceberg(ctx, lerp(1900, 1250, u), 700, 0.8, lt, False)
            V.titanic(ctx, 700, 760, 0.9, lt, 1.0, True, -0.05 * win(lt, 9.0, 11.0))

    def mid(self, ctx, lt, jp):
        if lt < 8.7:
            lookout(ctx, 960, 660, lt, 1.5, 1, "gritando" if lt > 6.7 else "asustado", "senalar" if lt > 6.7 else "mirar_lejos")
            V.bell(ctx, 1300, 560, 1.2, lt, 1.0 if 1.9 < lt < 4.0 else 0.0)
            V.iceberg(ctx, 1700, 700, 0.3 * win(lt, 0.5, 4.0), lt, False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "23:40", 960, 160, win(lt, 0.0, 0.3) * (lt < 6.7), 130, RED, 12, -4)
        pop_text(ctx, "«¡ICEBERG JUSTO DELANTE!»", 960, 160, win(lt, 6.8, 7.2) * (lt < 8.7), 76, WHITE, 10, -3)
        pop_text(ctx, "269 M NO FRENAN COMO UNA BICI", 960, 160, win(lt, 9.9, 10.3) * (lt < 14.1), 56, WHITE, 8, -3)
        if 14.1 < lt < 16.6:
            n = max(1, 37 - int((lt - 14.1) / 2.5 * 37))
            text_center(ctx, f"{n} s", 960, 220, 130, RED, "Inter Display", outline=12)
        hud(ctx, lt, D14, "23:40", 1.0)

    def sfx(self):
        return [(1.9 + k * 0.6, S.clink(1500, 0.5), 0.7) for k in range(3)] + [(6.8, S.boom(0.6), 0.6), (14.1, S.riser(2.4), 0.5),
                                                                                (16.6, S.boom(1.6), 1.0)]


class F_Hielo(Scene):
    """No hubo gran choque: apenas una vibración. En tercera, algunos jugaban con los trozos de hielo como si fuera nieve."""
    t0, t1, trans = 19.37, 29.87, "whip"
    B = Pose(x=700, ground=900, scale=1.7)

    def jager(self, lt):
        p = self.B.copy(hip_lift=abs(math.sin(lt * 5)) * 16 if lt > 4.2 else 0)
        return pose("celebrar" if lt > 4.2 else "encogerse", p, expr="estrella" if lt > 4.2 else "neutral"), ()

    def bg(self, ctx, lt):
        V.cubierta_noche(ctx, lt, 0.0, 1.0)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt > 4.2:
            for k, x in enumerate((1100, 1400)):
                kid(ctx, x, 900, lt, 1.4, -1, "riendo", "celebrar", "harapos" if k else "jersey")
            u = (lt * 0.9) % 1
            ctx.arc(lerp(760, 1100, u), 820 - 200 * math.sin(math.pi * u), 16, 0, 2 * math.pi); ctx.set_source_rgb(*V.ICE); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿ESO HA SIDO TODO?", 1250, 200, win(lt, 0.2, 0.6) * (lt < 4.2), 74, WHITE, 10, -3)
        pop_text(ctx, "JUGANDO CON EL HIELO", 1250, 200, win(lt, 4.3, 4.7), 70, CYAN, 10, -3)
        hud(ctx, lt, D14, "23:45", 1.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.3, S.pop(900, 1600), 0.4)]


class F_Compartimentos(Scene):
    """El roce abrió varios compartimentos. Podía flotar con cuatro inundados. Se inundaban cinco."""
    t0, t1, trans = 29.87, 39.13, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt, flat=False)

    def mid(self, ctx, lt, jp):
        x0, x1, y0, y1 = 260, 1660, 480, 760
        ctx.move_to(x0, y0); ctx.line_to(x1 + 60, y0 - 20); ctx.line_to(x1, y1); ctx.line_to(x0 + 30, y1); ctx.close_path()
        ctx.set_source_rgb(0.85, 0.85, 0.88); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        n = 16
        w = (x1 - x0) / n
        flood = 4 if lt < 7.1 else 5
        for i in range(n):
            xx = x1 - (i + 1) * w
            if i < flood and lt > 1.0:
                u = win(lt, 1.0 + i * 0.4, 2.5 + i * 0.4) if i < 4 else win(lt, 7.1, 8.0)
                ctx.rectangle(xx, y1 - (y1 - y0) * u, w, (y1 - y0) * u); ctx.set_source_rgba(0.2, 0.45, 0.85, 0.85); ctx.fill()
            ctx.move_to(xx, y0); ctx.line_to(xx, y1); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "4 INUNDADOS = FLOTA", 960, 200, win(lt, 3.6, 4.0) * (lt < 7.1), 76, (0.5, 1, 0.6), 10, -3)
        stamp(ctx, "5 = SE HUNDE", 960, 220, win(lt, 7.2, 7.6), 110, RED, -5)
        hud(ctx, lt, D14, "23:50", 1.0, 0.7, 7.2, 8.2)

    def sfx(self):
        return [(1.0, S.whoosh(2.0, False), 0.4), (3.6, S.pop(), 0.4), (7.2, S.stamp_hit(), 0.9)]


class F_Insumergible(Scene):
    """¿«Insumergible»? Nadie lo dijo oficialmente: «prácticamente insumergible». El diseñador hizo cuentas: se iba a hundir."""
    t0, t1, trans = 39.13, 56.65, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("stop" if lt < 11.3 else "miedo", self.B, expr="chulo" if lt < 11.3 else "asustado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=6, show_meter=False)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 11.3:
            card(ctx, 1250, 480, win(lt, 0.2, 0.6), "«INSUMERGIBLE»", None, 700, 160, 66)
            if lt > 4.1:
                u = win(lt, 8.1, 10.5)
                text_center(ctx, "PRÁCTICAMENTE", 1250, 340 + 700 * ease(u), 50, GOLD, "Inter Display", outline=8,
                            alpha=min(1, win(lt, 4.1, 4.5)))
        else:
            kid(ctx, 1300, 900, lt, 1.7, -1, "triste", "pensando", "dickens")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NADIE LO DIJO OFICIALMENTE", 1250, 160, win(lt, 2.3, 2.7) * (lt < 11.3), 56, WHITE, 8, -3)
        pop_text(ctx, "EL DISEÑADOR HIZO CUENTAS", 1250, 160, win(lt, 11.4, 11.8), 60, WHITE, 8, -3)
        stamp(ctx, "SE HUNDE", 1250, 340, win(lt, 13.8, 14.2), 120, RED, -6)
        hud(ctx, lt, D14, "23:55", 0.7)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.1, S.pop(900, 1500), 0.4), (8.1, S.whoosh(1.0, False), 0.5), (13.8, S.boom(1.2), 0.9)]


# =============================================================================
# BLOQUE 6 · LOS BOTES (46.4 s)
# =============================================================================
class G_Botes(Scene):
    """Medianoche: 20 botes con sitio para unas 1.170 personas. A bordo, 2.200. Cumplía la ley... anticuada."""
    t0, t1, trans = 0.0, 17.97, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 14.7 else "facepalm", self.B, expr="hablando" if lt < 14.7 else "enfadado"), ()

    def bg(self, ctx, lt):
        V.cubierta_noche(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)
        V.life_vest(ctx, jp)

    def mid(self, ctx, lt, jp):
        for k in range(20):
            u = win(lt, 6.1 + k * 0.12, 6.4 + k * 0.12)
            if u > 0:
                V.lifeboat(ctx, 780 + (k % 5) * 250, 260 + (k // 5) * 110, 0.5 * back(u), 0, 0, lt)
        if lt > 9.0:
            for i, (s, frac, col) in enumerate((("PLAZAS ≈ 1.170", 0.53, (0.4, 0.8, 0.45)), ("PERSONAS ≈ 2.200", 1.0, (0.85, 0.3, 0.3)))):
                y = 760 + i * 90
                u = ease(win(lt, 9.2 + i * 2.6, 10.4 + i * 2.6))
                rounded(ctx, 760, y, 1000 * frac * u + 1, 60, 14); ctx.set_source_rgb(*col); ctx.fill()
                text_center(ctx, s, 1260, y + 44, 40, WHITE, "Inter Display", outline=6, alpha=min(1, u * 3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MEDIANOCHE", 1250, 150, win(lt, 0.0, 0.3) * (lt < 6.1), 100, GOLD, 10, -3)
        stamp(ctx, "LEY ANTICUADA", 1250, 140, win(lt, 15.0, 15.4), 90, RED, -5)
        hud(ctx, lt, D15, "00:00", 0.7)

    def sfx(self):
        return [(0.0, S.tick(), 0.5)] + [(6.1 + k * 0.6, S.pop(500, 900), 0.25) for k in range(5)] + \
            [(9.2, S.riser(1.0), 0.3), (11.8, S.riser(1.0), 0.3), (15.0, S.stamp_hit(), 0.8)]


class G_Vacios(Scene):
    """Los primeros botes bajaron medio vacíos: en uno de 40 plazas iban 12. Mucha gente no quería subirse."""
    t0, t1, trans = 17.97, 32.53, "whip"
    B = Pose(x=1500, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("flipando", self.B, expr="flipando"), ()

    def bg(self, ctx, lt):
        V.cubierta_noche(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)
        V.life_vest(ctx, jp)

    def mid(self, ctx, lt, jp):
        y = lerp(560, 840, ease(win(lt, 4.0, 10.0)))
        ctx.move_to(700, 400); ctx.line_to(700, y - 30); ctx.move_to(1100, 400); ctx.line_to(1100, y - 30)
        ctx.set_source_rgb(0.8, 0.75, 0.6); ctx.set_line_width(4); ctx.stroke()
        V.lifeboat(ctx, 900, y, 1.0, 12, 40, lt)
        if lt > 7.1:
            for k, x in enumerate((300, 480)):
                kid(ctx, x, 900, lt, 1.3, 1, "chulo", "stop", "dickens" if k else "amo")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MEDIO VACÍOS", 960, 160, win(lt, 0.2, 0.6) * (lt < 7.1), 100, RED, 12, -4)
        pop_text(ctx, "«AQUÍ SE ESTÁ MEJOR»", 400, 420, win(lt, 7.2, 7.6), 50, WHITE, 8, -3)
        hud(ctx, lt, D15, "00:45", 0.7)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.0, S.whoosh(2.0, False), 0.3), (7.2, S.pop(), 0.4)]


class G_Mujeres(Scene):
    """«Mujeres y niños primero». Tú: hombre de tercera, abajo, lejos de los botes, en un laberinto. Posibilidades en picado."""
    t0, t1, trans = 32.53, 46.45, "zoom"
    B = Pose(x=960, ground=980, scale=1.3)

    def jager(self, lt):
        x = 960 + 300 * math.sin(lt * 0.9) if lt > 2.7 else 960
        return pose("miedo", self.B.copy(x=x), expr="asustado"), ()

    def bg(self, ctx, lt):
        if lt < 2.7:
            V.cubierta_noche(ctx, lt)
        else:
            ctx.set_source_rgb(0.30, 0.28, 0.26); ctx.paint()
            for k in range(8):
                rounded(ctx, 80 + k * 230, 120 + (k % 3) * 60, 160, 700, 8); ctx.set_source_rgb(0.18, 0.17, 0.16); ctx.fill()
            for k in range(6):
                x0 = 150 + k * 300
                ctx.move_to(x0, 980)
                for st in range(6):
                    ctx.line_to(x0 + st * 30, 980 - st * 40); ctx.line_to(x0 + (st + 1) * 30, 980 - st * 40)
                ctx.set_source_rgb(0.6, 0.55, 0.5); ctx.set_line_width(6); ctx.stroke()
            ctx.rectangle(0, 980, 1920, 100); ctx.set_source_rgb(0.2, 0.3, 0.55); ctx.fill()
            ctx.set_source_rgba(0.05, 0.08, 0.25, 0.2); ctx.paint()

    def front(self, ctx, lt, jp):
        cap(ctx, jp)
        V.life_vest(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 2.7:
            for k in range(3):
                kid(ctx, 1200 + k * 180, 900, lt, 1.3 - 0.2 * (k == 2), -1, "asustado", None, ("abuela", "basico", "basico")[k])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«MUJERES Y NIÑOS PRIMERO»", 960, 160, win(lt, 0.1, 0.5) * (lt < 2.7), 64, WHITE, 10, -3)
        pop_text(ctx, "HOMBRE · 3.ª · ABAJO", 960, 160, win(lt, 2.8, 3.2), 70, RED, 10, -3)
        stamp(ctx, "POSIBILIDADES ↓↓↓", 960, 420, win(lt, 11.2, 11.6), 90, RED, -5)
        hud(ctx, lt, D15, "01:00", 0.7, 0.4, 11.2, 12.4)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.8, S.whoosh(0.5), 0.4), (11.2, S.boom(1.0), 0.8)]


# =============================================================================
# BLOQUE 7 · CIFRAS, ORQUESTA Y PERROS (45.8 s)
# =============================================================================
class H_Cifras(Scene):
    """Sobrevivió algo más de la mitad de primera, uno de cada cuatro de tercera y uno de cada seis hombres de tercera."""
    t0, t1, trans = 0.0, 12.9, "open"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 9.1 else "triste", self.B, expr="hablando" if lt < 9.1 else "triste"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=6, show_meter=False)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        rows = (("1.ª CLASE", 0.62, 2.2), ("3.ª CLASE", 0.25, 6.2), ("HOMBRES DE 3.ª", 0.16, 9.1))
        for i, (s, frac, t) in enumerate(rows):
            u = ease(win(lt, t, t + 1.2))
            y = 330 + i * 200
            text_center(ctx, s, 1250, y - 30, 44, WHITE, "Inter Display", outline=6, alpha=min(1, u * 3))
            rounded(ctx, 780, y, 940, 80, 20); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
            rounded(ctx, 780, y, 940 * frac * u + 1, 80, 20); ctx.set_source_rgb(*((0.4, 0.8, 0.45) if i == 0 else (0.85, 0.3, 0.3))); ctx.fill()
            text_center(ctx, ("> 1/2", "1 DE 4", "1 DE 6")[i], 800 + 940 * frac * u + 90, y + 56, 44, WHITE, "Inter Display", outline=6,
                        alpha=min(1, u * 2))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SUPERVIVIENTES", 1250, 140, win(lt, 0.0, 0.4), 80, GOLD, 10, -3)
        hud(ctx, lt, D15, "01:30", 0.4)

    def sfx(self):
        return [(0.0, S.boom(0.5), 0.4), (2.2, S.riser(1.0), 0.3), (6.2, S.riser(1.0), 0.3), (9.1, S.riser(1.0), 0.3)]


class H_Orquesta(Scene):
    """La orquesta siguió tocando en cubierta para calmar a la gente. Ninguno de los músicos sobrevivió."""
    t0, t1, trans = 12.9, 20.1, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.cubierta_noche(ctx, lt, 0.04)

    def mid(self, ctx, lt, jp):
        for k in range(4):
            V.violinist(ctx, 500 + k * 300, 900, lt + k * 0.3, 1.4)
        P.notes(ctx, 1000, 400, lt, 4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LA ORQUESTA SIGUIÓ TOCANDO", 960, 160, win(lt, 0.2, 0.6), 66, GOLD, 10, -3)
        pop_text(ctx, "NINGUNO SOBREVIVIÓ", 960, 280, win(lt, 4.9, 5.3), 70, WHITE, 10, -3)
        hud(ctx, lt, D15, "01:40", 0.4)

    def sfx(self):
        return [(0.2, S.pop(), 0.3), (4.9, S.drone(2.0, 50), 0.4)]


class H_Joughin(Scene):
    """Charles Joughin, jefe de panaderos: un trago de whisky, tiró hamacas al agua y aguantó horas en el mar helado. Sobrevivió."""
    t0, t1, trans = 20.1, 33.47, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.cubierta_noche(ctx, lt, 0.06) if lt < 7.4 else V.oceano_noche(ctx, lt, flat=False)

    def mid(self, ctx, lt, jp):
        if lt < 7.4:
            p = kid(ctx, 800, 900, lt, 1.7, 1, "picaro", "brazos_cruzados" if lt < 2.1 else "presentar", "carnicero")
            jj = world_joints(p)
            V.whisky(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1] - 20, 0.8)
            if lt > 4.4:
                for k in range(3):
                    u = ease_out(win(lt, 4.4 + k * 0.5, 5.4 + k * 0.5))
                    ctx.save(); ctx.translate(lerp(900, 1500 + k * 120, u), lerp(600, 820, u)); ctx.rotate(u * 3)
                    rounded(ctx, -60, -10, 120, 20, 6); ctx.set_source_rgb(*V.WOOD); ctx.fill(); ctx.restore()
        else:
            p = kid(ctx, 960, 760, lt, 1.6, 0, "nervioso", "reposo", "carnicero")
            ctx.move_to(0, 700)
            for k in range(25):
                ctx.line_to(k * 80, 700 + 10 * math.sin(lt * 2 + k))
            ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path(); ctx.set_source_rgba(0.02, 0.05, 0.14, 0.92); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CHARLES JOUGHIN", 1250, 150, win(lt, 2.1, 2.5) * (lt < 7.4), 80, GOLD, 10, -3)
        pop_text(ctx, "JEFE DE PANADEROS", 1250, 260, win(lt, 2.6, 3.0) * (lt < 7.4), 54, WHITE, 8, -3)
        pop_text(ctx, "HORAS EN EL MAR HELADO", 960, 200, win(lt, 9.5, 9.9), 70, CYAN, 10, -3)
        stamp(ctx, "SOBREVIVIÓ", 960, 380, win(lt, 12.3, 12.7), 110, (0.2, 0.7, 0.3), -6)
        hud(ctx, lt, D15, "01:50", 0.4)

    def sfx(self):
        return [(2.1, S.pop(), 0.4), (4.4, S.whoosh(0.4), 0.3), (7.4, S.whoosh(0.6), 0.4), (12.3, S.stamp_hit(), 0.8)]


class H_Perros(Scene):
    """Sobrevivieron también tres perros de primera; dos tan pequeños que sus dueñas los llevaron en brazos."""
    t0, t1, trans = 33.47, 41.73, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt, flat=False)

    def mid(self, ctx, lt, jp):
        V.lifeboat(ctx, 960, 760, 1.4, 14, 0, lt)
        for k in range(3):
            V.pomeranian(ctx, 760 + k * 200, 640, 0.9 * back(win(lt, 0.5 + k * 0.4, 0.9 + k * 0.4)), lt + k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "3 PERROS", 960, 200, win(lt, 0.4, 0.8), 120, GOLD, 12, -4)
        pop_text(ctx, "EN BRAZOS", 960, 340, win(lt, 4.0, 4.4), 70, WHITE, 10, -3)
        hud(ctx, lt, D15, "01:55", 0.4)

    def sfx(self):
        return [(0.5 + k * 0.4, S.pop(900, 1500), 0.4) for k in range(3)]


class H_Proa(Scene):
    """Las dos de la madrugada. La proa ya está bajo el agua."""
    t0, t1, trans = 41.73, 45.85, "flash"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt)
        V.titanic(ctx, 960, 740, 1.1, lt, 1.0, False, lerp(0.08, 0.14, lt / 4))
        ctx.rectangle(0, 760, 1920, 320); ctx.set_source_rgba(0.0, 0.02, 0.06, 0.95); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "02:00", 960, 200, win(lt, 0.0, 0.3), 140, RED, 12, -4)
        hud(ctx, lt, D15, "02:00", 0.4)

    def sfx(self):
        return [(0.0, S.drone(3.5, 40), 0.6)]


# =============================================================================
# BLOQUE 8 · EL HUNDIMIENTO (53.0 s)
# =============================================================================
class I_Hunde(Scene):
    """2:20. La popa se levanta, las luces se apagan y el Titanic se parte en dos y se hunde."""
    t0, t1, trans = 0.0, 9.07, "open"
    show_jager = False

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 6 * win(lt, 5.8, 6.2) * (1 - win(lt, 7.5, 8.5)))

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt)
        tilt = lerp(0.15, 0.75, ease(win(lt, 0.5, 6.0)))
        sink = 300 * ease(win(lt, 6.0, 9.0))
        lights = 1.0 if lt < 4.2 else 0.0
        V.titanic(ctx, 960, 700 + sink, 1.1, lt, lights, False, tilt)
        ctx.rectangle(0, 760, 1920, 320); ctx.set_source_rgba(0.0, 0.02, 0.06, 0.95); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "02:20", 960, 180, win(lt, 0.0, 0.3) * (lt < 5.8), 140, RED, 12, -4)
        pop_text(ctx, "SE PARTE EN DOS", 960, 180, win(lt, 5.9, 6.3), 100, WHITE, 12, -4)
        hud(ctx, lt, D15, "02:20", 0.4, 0.15, 5.9, 7.0)

    def sfx(self):
        return [(0.0, S.drone(4.0, 40), 0.6), (4.2, S.glitch_sfx(0.5), 0.4), (5.9, S.boom(2.0), 1.0)]


class I_Agua(Scene):
    """En el agua quedan cientos de personas. El mar, a unos -2 °C: la mayoría no aguanta ni media hora."""
    t0, t1, trans = 9.07, 18.07, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt, flat=False)

    def mid(self, ctx, lt, jp):
        V.thermometer(ctx, 960, 480, 1.4 * back(win(lt, 2.6, 3.0)), 0.12)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CIENTOS EN EL AGUA", 960, 160, win(lt, 0.1, 0.5) * (lt < 2.6), 80, WHITE, 10, -3)
        pop_text(ctx, "< 30 MINUTOS", 960, 900, win(lt, 5.4, 5.8), 100, RED, 12, -4)
        hud(ctx, lt, D15, "02:30", 0.15)

    def sfx(self):
        return [(0.1, S.pop(), 0.3), (2.6, S.whoosh(0.5), 0.4), (5.4, S.stamp_hit(), 0.6)]


class I_Carpathia(Scene):
    """El Carpathia, a más de 100 km, llega hacia las 4:00 y rescata a unas 700 personas. Murieron más de 1.500."""
    t0, t1, trans = 18.07, 31.57, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt, flat=False)
        ctx.set_source_rgba(0.95, 0.6, 0.4, 0.35 * win(lt, 4.3, 7.0)); ctx.paint()
        V.small_ship(ctx, lerp(2200, 1300, ease_out(win(lt, 0.5, 6.0))), 650, 0.9, True, "CARPATHIA")
        for k in range(4):
            V.lifeboat(ctx, 300 + k * 230, 760 + (k % 2) * 40, 0.55, 20, 0, lt + k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "+100 KM", 960, 160, win(lt, 1.0, 1.4) * (lt < 4.3), 100, GOLD, 12, -4)
        pop_text(ctx, "04:00", 960, 160, win(lt, 4.4, 4.8) * (lt < 9.0), 120, GOLD, 12, -4)
        pop_text(ctx, "≈ 700 SUPERVIVIENTES", 960, 160, win(lt, 9.1, 9.5), 80, (0.5, 1, 0.6), 10, -3)
        pop_text(ctx, "+1.500 MUERTOS", 960, 290, win(lt, 11.1, 11.5), 90, RED, 12, -4)
        hud(ctx, lt, D15, "04:00" if lt > 4.4 else "03:00", 0.15)

    def sfx(self):
        return [(0.5, S.whoosh(1.5), 0.3), (4.4, S.pop(), 0.4), (9.1, S.pop(900, 1600), 0.4), (11.1, S.boom(0.8), 0.6)]


class I_Californian(Scene):
    """Y el Californian, tan cerca... tenía la radio apagada."""
    t0, t1, trans = 31.57, 36.57, "glitch"
    show_jager = False

    def bg(self, ctx, lt):
        V.oceano_noche(ctx, lt)
        V.small_ship(ctx, 960, 680, 1.4, True, "CALIFORNIAN")

    def mid(self, ctx, lt, jp):
        V9_zzz(ctx, 1000, 480, lt)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "RADIO APAGADA", 960, 220, win(lt, 3.2, 3.6), 110, RED, -6)
        hud(ctx, lt, D15, "04:00", 0.15)

    def sfx(self):
        return [(3.2, S.stamp_hit(), 0.8)]


class I_Violet(Scene):
    """Violet Jessop sobrevivió al Titanic, a un choque del Olympic y al hundimiento del Britannic: «la señorita Insumergible»."""
    t0, t1, trans = 36.57, 53.05, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 13.9 else "flipando", self.B, expr="hablando" if lt < 13.9 else "flipando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=6, show_meter=False)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        kid(ctx, 800, 900, lt, 1.5, 1, "chulo", "jarras", "abuela")
        for i, (t, s) in enumerate(((1.8, "TITANIC 1912"), (5.2, "OLYMPIC 1911"), (9.3, "BRITANNIC 1916"))):
            u = win(lt, t, t + 0.4)
            if u <= 0:
                continue
            x = 1180 + i * 260
            ctx.save(); ctx.translate(x, 520); ctx.scale(0.22 * back(u), 0.22 * back(u)); V.titanic(ctx, 0, 0, 1.0, lt); ctx.restore()
            text_center(ctx, s, x, 600, 30, WHITE, "Inter Display", outline=6, alpha=min(1, u))
            check(ctx, x, 380, 0.8, win(lt, t + 0.6, t + 1.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VIOLET JESSOP", 1250, 160, win(lt, 0.0, 0.4), 90, GOLD, 10, -3)
        pop_text(ctx, "«LA SEÑORITA INSUMERGIBLE»", 1250, 820, win(lt, 13.9, 14.3), 60, GOLD, 10, -3)
        hud(ctx, lt, D15, "04:00", 0.15)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(t + 0.6, S.pop(900, 1600), 0.4) for t in (1.8, 5.2, 9.3)] + [(13.9, S.boom(0.6), 0.5)]


# =============================================================================
# VEREDICTO (56.3 s)
# =============================================================================
class V_Cuentas(Scene):
    """Arenques, cola para la bañera, piscina de lejos, jugar con hielo y un bote sin sitio para ti."""
    t0, t1, trans = 0.0, 13.03, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("DESAYUNAR ARENQUES", "COLA PARA LA BAÑERA", "VER LA PISCINA DE LEJOS", "JUGAR CON EL HIELO", "BOTE SIN SITIO")

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.camarote(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 820, 130, 1000, 620, 30); ctx.set_source_rgba(0.97, 0.95, 0.88, 0.95); ctx.fill()
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.4 + i * 1.9, 1.8 + i * 1.9)
            if u <= 0:
                continue
            y = 220 + i * 110
            check(ctx, 900, y, 0.8, u, i < 4)
            text_center(ctx, s, 1340, y + 16, 44, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, D15, "08:00", 0.15)

    def sfx(self):
        return [(1.4 + i * 1.9, S.pop(700 + i * 80, 1400), 0.5) for i in range(5)]


class V_Sobrevives(Scene):
    """¿Sobrevivirías? Siendo hombre de tercera, probablemente no. Necesitas billete de primera, llegar pronto... y suerte."""
    t0, t1, trans = 13.03, 26.97, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 2.3 else ("triste" if lt < 6.0 else "contar"), self.B,
                    expr="pensativo" if lt < 2.3 else ("triste" if lt < 6.0 else "hablando")), ()

    def bg(self, ctx, lt):
        V.oceano_dia(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((9.3, "BILLETE DE 1.ª"), (10.8, "LLEGAR PRONTO"), (12.3, "MUCHA SUERTE"))):
            card(ctx, 1000 + i * 330, 560, win(lt, t, t + 0.3), s, None, 300, 120, 38)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS?", 1250, 180, win(lt, 0.0, 0.4), 110, GOLD, 12, -4)
        stamp(ctx, "PROBABLEMENTE NO", 1250, 340, win(lt, 2.4, 2.8), 90, RED, -5)
        hud(ctx, lt, D15, "08:00", 0.15)

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6), (2.4, S.stamp_hit(), 0.8)] + [(t, S.pop(), 0.4) for t in (9.3, 10.8, 12.3)]


class V_Pecio(Scene):
    """Quedó a casi 4 km de profundidad; se encontró en 1985. Cambió las reglas: botes para todos y radio día y noche."""
    t0, t1, trans = 26.97, 41.67, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.fondo_mar(ctx, lt)
        ctx.push_group(); V.titanic(ctx, 900, 900, 0.9, 0.0, 0.0, False, 0.05); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.55)
        glow(ctx, 1500, 300, 300, (0.8, 0.9, 1.0), 0.25 * win(lt, 3.0, 4.0))

    def mid(self, ctx, lt, jp):
        if lt > 6.6:
            card(ctx, 700, 300, win(lt, 8.7, 9.1), "BOTES PARA TODOS", None, 480, 120, 44)
            card(ctx, 1250, 300, win(lt, 10.3, 10.7), "RADIO 24 H", None, 380, 120, 44)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "≈ 3.800 M", 960, 160, win(lt, 0.3, 0.7) * (lt < 6.6), 110, CYAN, 12, -4)
        pop_text(ctx, "ENCONTRADO EN 1985", 960, 290, win(lt, 3.5, 3.9) * (lt < 6.6), 70, WHITE, 10, -3)
        pop_text(ctx, "CAMBIÓ LAS REGLAS", 960, 160, win(lt, 6.7, 7.1), 90, GOLD, 10, -3)

    def sfx(self):
        return [(0.3, S.drone(3.0, 40), 0.5), (3.5, S.pop(), 0.4), (6.7, S.boom(0.6), 0.5), (8.7, S.pop(), 0.4), (10.3, S.pop(), 0.4)]


class V_CTA(Scene):
    """Like (flota más que el Titanic), suscríbete (sitio para todos), ¿Egipto, Lejano Oeste o Japón samurái? Me pido bote."""
    t0, t1, trans = 41.67, 56.35, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.4:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.3, 0.9))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 6.0:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.6, 4.2))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 11.9:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("saludo", self.B.copy(x=960, ground=700), expr="guino"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=6, show_meter=False) if lt < 11.9 else V.oceano_dia(ctx, lt)

    def front(self, ctx, lt, jp):
        cap(ctx, jp)
        if lt > 11.9:
            V.lifeboat(ctx, 960, 720, 1.4, 0, 0, lt)

    def mid(self, ctx, lt, jp):
        if lt < 3.4:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 6.0:
            P.sub_button(ctx, 1280, 560, win(lt, 3.4, 3.7), win(lt, 4.1, 4.3))
        elif lt < 11.9:
            for i, s in enumerate(("EGIPTO", "LEJANO OESTE", "JAPÓN SAMURÁI")):
                u = back(win(lt, 7.3 + i * 0.9, 7.7 + i * 0.9))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(960 + i * 380, 560); ctx.scale(u, u)
                rounded(ctx, -175, -60, 350, 120, 24); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 40, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FLOTA MÁS QUE EL TITANIC", 1200, 300, win(lt, 1.2, 1.6) * (lt < 3.4), 56, GOLD, 8, -3)
        pop_text(ctx, "SITIO PARA TODOS", 1280, 340, win(lt, 4.4, 4.8) * (lt < 6.0), 60, GOLD, 8, -3)
        pop_text(ctx, "¿CAPÍTULO 7?", 1300, 300, win(lt, 6.1, 6.5) * (lt < 11.9), 90, WHITE, 10, -3)
        pop_text(ctx, "JAGER", 1450, 260, win(lt, 11.9, 12.2), 110, GOLD, 12, -4)
        pop_text(ctx, "ME PIDO BOTE", 1450, 400, win(lt, 13.2, 13.6), 70, WHITE, 10, -3)
        if lt > 14.1:
            ctx.set_source_rgba(0, 0, 0, win(lt, 14.1, 14.7)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.4, S.pop(), 0.4), (4.2, S.pop(900, 1600), 0.6)] + \
            [(7.3 + i * 0.9, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(11.9, S.whoosh(0.4), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz11/b00_gancho.mp3", "salida/v11_gancho.mp4", [A_Camarote(), A_Titanic(), A_Botes(), A_Titulo()]),
    "b01": ("salida/voz11/b01.mp3", "salida/v11_b01.mp4", [B_Tercera(), B_Banyeras(), B_Desayuno()]),
    "b02": ("salida/voz11/b02.mp3", "salida/v11_b02.mp4", [C_Primera(), C_Suite(), C_Separados()]),
    "b03": ("salida/voz11/b03.mp3", "salida/v11_b03.mp4", [D_Misa(), D_Radio(), D_Velocidad()]),
    "b04": ("salida/voz11/b04.mp3", "salida/v11_b04.mp4", [E_Noche(), E_Cofa(), E_Californian()]),
    "b05": ("salida/voz11/b05.mp3", "salida/v11_b05.mp4", [F_Iceberg(), F_Hielo(), F_Compartimentos(), F_Insumergible()]),
    "b06": ("salida/voz11/b06.mp3", "salida/v11_b06.mp4", [G_Botes(), G_Vacios(), G_Mujeres()]),
    "b07": ("salida/voz11/b07.mp3", "salida/v11_b07.mp4", [H_Cifras(), H_Orquesta(), H_Joughin(), H_Perros(), H_Proa()]),
    "b08": ("salida/voz11/b08.mp3", "salida/v11_b08.mp4", [I_Hunde(), I_Agua(), I_Carpathia(), I_Californian(), I_Violet()]),
    "b99": ("salida/voz11/b99_veredicto.mp3", "salida/v11_b99.mp4", [V_Cuentas(), V_Sobrevives(), V_Pecio(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
