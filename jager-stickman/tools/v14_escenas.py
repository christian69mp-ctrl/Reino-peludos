"""Vídeo 14 · Los 10 inventos más absurdos de la historia (serie de rankings de Jager stickman).

Uso: python3 tools/v14_escenas.py gancho|n10..n01|b99 [--stills t1,t2 out.png]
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
from jager import v3, v10 as V10, v12 as V12, v14 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, coin, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)
from jager.poses import walk  # noqa: E402

M.MUSIC = "ragtime_inventos"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
LEVEL = {None: 0.0, 10: 0.1, 9: 0.2, 8: 0.3, 7: 0.4, 6: 0.5, 5: 0.6, 4: 0.7, 3: 0.8, 2: 0.9, 1: 1.0}
PREV = {10: None, 9: 10, 8: 9, 7: 8, 6: 7, 5: 6, 4: 5, 3: 4, 2: 3, 1: 2}


def hud(ctx, lt, n, v, v_to=None, t0=0.0, t1=0.8):
    V10.rank_chip(ctx, 190, 80, n)
    u = v if v_to is None else lerp(v, v_to, ease(win(lt, t0, t1)))
    V10.asco_meter(ctx, 140, 990, 380, u, lt, "ABSURDÓMETRO", V.ABSURD)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=34, col=(0.97, 0.95, 0.88), tcol=INK):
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


def lady(ctx, x, ground, lt, s=1.5, facing=0, expr="feliz", name=None, dress=(0.75, 0.30, 0.40), hair=(0.55, 0.30, 0.15)):
    return V12.lady(ctx, x, ground, lt, s, facing, expr, name, dress, 1.0, hair=hair)


def intro(n, titulo, year, bg, t1, icon=None):
    class I(Scene):
        t0, trans = 0.0, "flash"
        B = Pose(x=380, ground=900, scale=1.7)

        def jager(self, lt):
            return pose("sorpresa" if lt < 1.2 else "presentar", self.B, expr="sorprendido" if lt < 1.2 else "feliz"), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def cam(self, lt):
            return 960, 540, lerp(1.15, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 10 * (1 - win(lt, 0, 0.4)))

        def mid(self, ctx, lt, jp):
            V10.rank_badge(ctx, 1000, 420, n, win(lt, 0.0, 0.45), 0.9)
            V.patent(ctx, 1500, 500, 0.75, win(lt, 0.6, 1.0), titulo[:16], year, icon)

        def ui(self, ctx, lt, jp):
            pop_text(ctx, titulo, 1150, 930, win(lt, 0.9, 1.3), 64 if len(titulo) < 24 else 52, WHITE, 10, -2)
            hud(ctx, lt, n, LEVEL[PREV[n]])

        def sfx(self):
            return [(0.0, S.boom(1.0), 0.8), (0.6, S.stamp_hit(), 0.5), (0.9, S.pop(), 0.4)]
    I.t1 = t1
    return I()


# =============================================================================
# GANCHO (39.9 s)
# =============================================================================
class G_Mundo(Scene):
    """Inventos que cambiaron el mundo: rueda, imprenta, internet. Y luego están estos."""
    t0, t1, trans = 0.0, 6.87, "open"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 5.33 else "facepalm", self.B, expr="feliz" if lt < 5.33 else "aburrido"), ()

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def mid(self, ctx, lt, jp):
        def rueda(c):
            c.arc(0, 10, 70, 0, 2 * math.pi); c.set_source_rgb(0.5, 0.35, 0.2); c.set_line_width(18); c.stroke()
            for k in range(6):
                a = k * math.pi / 3
                c.move_to(0, 10); c.line_to(math.cos(a) * 70, 10 + math.sin(a) * 70)
            c.set_line_width(8); c.stroke()

        def imprenta(c):
            rounded(c, -70, -40, 140, 110, 8); c.set_source_rgb(0.35, 0.35, 0.40); c.fill()
            c.rectangle(-50, -80, 100, 40); c.set_source_rgb(0.95, 0.93, 0.85); c.fill()

        def internet(c):
            for k in range(3):
                c.arc(0, 50, 30 + k * 30, -2.4, -0.75); c.set_source_rgb(0.25, 0.55, 0.95); c.set_line_width(12); c.stroke()
            c.arc(0, 50, 10, 0, 2 * math.pi); c.fill()
        for i, (t, s, ic) in enumerate(((1.6, "LA RUEDA", rueda), (2.6, "LA IMPRENTA", imprenta), (3.4, "INTERNET", internet))):
            card(ctx, 900 + i * 360, 460, win(lt, t, t + 0.3), s, ic, 320, 300, 36)
            check(ctx, 1030 + i * 360, 330, 0.8, win(lt, t + 0.3, t + 0.6))
        if lt > 5.33:
            ctx.set_source_rgba(0.3, 0.05, 0.4, 0.55 * win(lt, 5.33, 5.6)); ctx.paint()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CAMBIARON EL MUNDO", 1260, 160, win(lt, 0.2, 0.6) * (lt < 5.33), 70, GOLD, 10, -3)
        stamp(ctx, "Y LUEGO ESTÁN ESTOS…", 1260, 500, win(lt, 5.4, 5.8), 80, V.ABSURD, -6)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(1.6, S.pop(), 0.4), (2.6, S.pop(), 0.4), (3.4, S.pop(), 0.4), (5.33, S.glitch_sfx(0.4), 0.6), (5.4, S.stamp_hit(), 0.6)]


class G_Montaje(Scene):
    """Sombrero que saluda, gafas para gallinas, piedra mascota, casco de buzo… y bebés en una jaula por la ventana."""
    t0, t1, trans = 6.87, 23.87, "glitch"
    show_jager = False

    def bg(self, ctx, lt):
        if lt < 8.73:
            V.taller_inventos(ctx, lt)
        else:
            V.london_building(ctx, lt, cage=lt > 11.66)

    def mid(self, ctx, lt, jp):
        if lt < 8.73:
            items = [(0.0, lambda: V.tipping_hat(ctx, 960, 700, 1.8, (lt * 0.8) % 1, gears=True, lt=lt)),
                     (2.33, lambda: V.chicken(ctx, 960, 900, 1.9, lt, 1, 1.0)),
                     (4.63, lambda: V.rock_box(ctx, 960, 900, 1.8, 1.0, True, lt)),
                     (8.73, None)]
            for i in range(3):
                t, f = items[i]
                if t <= lt < items[i + 1][0]:
                    ctx.save(); k = back(win(lt, t, t + 0.3)); ctx.translate(960, 600); ctx.scale(k, k); ctx.translate(-960, -600)
                    f(); ctx.restore()

    def fg(self, ctx, lt):
        if 8.73 <= lt < 11.66:
            V.taller_inventos(ctx, lt)
            p = pose("chulo", Pose(x=960, ground=1000, scale=2.2), expr="neutral")
            draw_jager(ctx, p)
            V.isolator(ctx, p, lt, (1300, 1000))
            V.oxygen_tank(ctx, 1300, 1000, 0.8)

    def ui(self, ctx, lt, jp):
        labels = [(0.0, "SOMBRERO QUE SALUDA SOLO"), (2.33, "GAFAS… PARA GALLINAS"), (4.63, "UNA PIEDRA COMO MASCOTA"),
                  (8.73, "CASCO PARA CONCENTRARTE"), (11.66, "BEBÉS POR LA VENTANA")]
        for i, (t, s) in enumerate(labels):
            nxt = labels[i + 1][0] if i + 1 < len(labels) else 99
            if t <= lt < nxt:
                pop_text(ctx, s, 960 if i < 4 else 1450, 150, win(lt, t, t + 0.3), 68 if i < 4 else 54, WHITE, 10, -3)
        if lt > 4.63 and lt < 8.73:
            pop_text(ctx, "+1.000.000 VENDIDAS", 960, 300, win(lt, 5.5, 5.9), 56, GOLD, 8, -3)
        stamp(ctx, "EN UNA JAULA", 1500, 320, win(lt, 14.86, 15.2), 70, RED, -6)
        stamp(ctx, "A PROPÓSITO", 1500, 460, win(lt, 16.03, 16.4), 70, RED, 5)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.5), (0.4, S.clink(2400, 0.3), 0.4), (2.33, S.pop(600, 1200), 0.5), (4.63, S.pop(), 0.5),
                (5.5, S.coins(5), 0.4), (8.73, S.whoosh(0.4), 0.5), (11.66, S.boom(0.6), 0.5),
                (14.86, S.stamp_hit(), 0.7), (16.03, S.stamp_hit(), 0.7)]


class G_Top(Scene):
    """Los 10 inventos más absurdos de la historia. Todos reales: patentados o vendidos. Algunos, usados años."""
    t0, t1, trans = 23.87, 35.0, "zoom"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 3.76 else "contar", self.B, expr="feliz" if lt < 3.76 else "hablando"), ()

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def mid(self, ctx, lt, jp):
        for i in range(10):
            u = win(lt, 0.4 + i * 0.12, 0.7 + i * 0.12)
            if u > 0:
                V.patent(ctx, 800 + (i % 5) * 230, 420 + (i // 5) * 330, 0.34, u, "", 1896 + i * 13)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOP 10", 1260, 120, win(lt, 0.0, 0.3), 110, GOLD, 12, -4)
        stamp(ctx, "REALES", 1100, 900, win(lt, 3.76, 4.1), 70, (0.2, 0.6, 0.3), -6)
        stamp(ctx, "PATENTADOS", 1500, 900, win(lt, 5.09, 5.4), 70, V.BLUEPRINT, 4)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6)] + [(0.4 + i * 0.12, S.pop(500 + i * 60, 1300), 0.25) for i in range(10)] + \
            [(3.76, S.stamp_hit(), 0.6), (5.09, S.stamp_hit(), 0.6)]


class G_Medidor(Scene):
    """No hay barra de vida: hay absurdómetro. Empieza en cero. Agárrate, que empezamos."""
    t0, t1, trans = 35.0, 39.89, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 2.9 else "chulo", self.B, expr="feliz" if lt < 2.9 else "chulo"), ()

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 1.5, 1.9))
        if u > 0:
            ctx.save(); ctx.translate(1300, 520); ctx.scale(2.0 * u, 2.0 * u)
            V10.asco_meter(ctx, -190, -28, 380, 0.0, lt, "ABSURDÓMETRO", V.ABSURD)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ABSURDÓMETRO", 1300, 300, win(lt, 1.6, 2.0), 90, V.ABSURD, 12, -4)
        stamp(ctx, "EMPEZAMOS", 1300, 780, win(lt, 3.9, 4.3), 100, GOLD, -6)
        hud(ctx, lt, 0, 0.0)

    def sfx(self):
        return [(1.5, S.pop(), 0.5), (3.9, S.stamp_hit(), 0.7)]


# =============================================================================
# Nº 10 · SOMBRERO QUE SALUDA SOLO (42.0 s)
# =============================================================================
class S10a(Scene):
    """1896: un caballero se levantaba el sombrero ante cada dama. Agotador: levantar el brazo una y otra vez."""
    t0, t1, trans = 3.3, 17.64, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.calle_1896(ctx, lt)

    def mid(self, ctx, lt, jp):
        tired = win(lt, 11.1, 14.0)
        tip = ((lt - 3.4) * 0.9) % 1 if lt > 3.4 else 0
        tip *= (1 - 0.5 * tired)
        p = Pose(x=700, ground=900, scale=1.8, facing=1, expr="aburrido" if lt > 11.1 else "feliz")
        hx, hy = world_joints(p)["head"]
        up = math.sin(min(1, tip) * math.pi)
        p = reach(p, "r", (hx + 30, hy - 60 - 70 * 0.75 * up))
        draw_jager(ctx, p)
        V.tipping_hat(ctx, hx, hy - 58, 0.75, tip)
        for k in range(3):
            x = (1850 - ((lt * 160 + k * 300) % 900))
            lady(ctx, x, 900, lt, 1.5, -1, "feliz", None, ((0.75, 0.3, 0.4), (0.35, 0.45, 0.75), (0.5, 0.65, 0.35))[k])
        if lt > 11.1:
            ctx.save(); ctx.translate(560, 380)
            for k in range(3):
                u = (lt * 0.8 + k / 3) % 1
                ctx.arc(0, -80 * u, 10, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.85, 1, 1 - u); ctx.fill()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1896 · ESTADOS UNIDOS", 1250, 140, win(lt, 0.0, 0.4) * (lt < 3.4), 70, GOLD, 10, -3)
        for i in range(4):
            t = 3.6 + i * 1.11
            pop_text(ctx, "¡SALUDO!", 1100 + (i % 2) * 300, 260 + i * 40, win(lt, t, t + 0.2) * (lt < t + 0.9) * (lt < 11.1), 50, WHITE, 8, -6)
        stamp(ctx, "AGOTADOR", 1250, 200, win(lt, 11.13, 11.5), 100, RED, -6)
        hud(ctx, lt, 10, 0.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(3.6 + i * 1.11, S.whoosh(0.3), 0.3) for i in range(7)] + [(11.13, S.stamp_hit(), 0.7)]


class S10b(Scene):
    """James Boyle patentó un sombrero con mecanismo: inclinabas la cabeza y se levantaba, giraba y volvía. Manos libres."""
    t0, t1, trans = 17.64, 32.8, "zoom"
    B = Pose(x=700, ground=900, scale=2.0)

    def jager(self, lt):
        nod = math.sin(max(0, lt - 6.2) * 2.2) * (lt > 6.2)
        return pose("chulo" if lt > 12.3 else "presentar", self.B, expr="chulo" if lt > 12.3 else "feliz").copy(head=10 * max(0, nod)), ()

    def bg(self, ctx, lt):
        V.calle_1896(ctx, lt) if lt > 3.86 else V.taller_inventos(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt > 3.86:
            hx, hy = world_joints(jp)["head"]
            tip = ((lt - 8.0) * 0.55) % 1 if lt > 8.0 else 0
            V.tipping_hat(ctx, hx, hy - 62, 0.85, tip, gears=4.0 < lt < 8.0, lt=lt)

    def mid(self, ctx, lt, jp):
        if lt < 3.86:
            V.patent(ctx, 1350, 520, 1.1, win(lt, 0.0, 0.4), "JAMES BOYLE", 1896, V.hat_patent)
        if lt > 12.3:
            for d in (-1, 1):
                hx, hy = world_joints(jp)[f"hand_{'l' if d < 0 else 'r'}"]
                glow(ctx, hx, hy, 60, GOLD, 0.6 * (0.5 + 0.5 * math.sin(lt * 6)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MECANISMO DENTRO", 1350, 180, win(lt, 3.9, 4.3) * (lt < 8.0), 70, WHITE, 10, -3)
        pop_text(ctx, "INCLINAS LA CABEZA…", 1350, 180, win(lt, 6.2, 6.6) * (lt < 12.3), 66, WHITE, 10, -3)
        pop_text(ctx, "…Y SALUDA SOLO", 1350, 300, win(lt, 8.1, 8.5) * (lt < 12.3), 70, GOLD, 10, -3)
        pop_text(ctx, "¡MANOS LIBRES!", 1350, 200, win(lt, 12.3, 12.7), 90, GOLD, 12, -4)
        hud(ctx, lt, 10, 0.0)

    def sfx(self):
        return [(0.0, S.stamp_hit(), 0.5), (3.9, S.clink(2400, 0.3), 0.4)] + \
            [(8.0 + k / 0.55, S.whoosh(0.3), 0.3) for k in range(4)] + [(12.3, S.pop(900, 1600), 0.5)]


class S10c(Scene):
    """¿Triunfó? No. Pero la patente existe. Absurdómetro: 10 %. Y ahora, a la granja."""
    t0, t1, trans = 32.8, 42.03, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("encogerse" if lt < 4.93 else "senalar", self.B, expr="aburrido" if lt < 4.93 else "feliz"), ()

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.patent(ctx, 1300, 520, 1.0, 1.0, "JAMES BOYLE", 1896, V.hat_patent)
        ban(ctx, 1300, 520, 200, win(lt, 1.2, 1.6) * (lt < 2.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿TRIUNFÓ?", 1300, 140, win(lt, 0.0, 0.3) * (lt < 2.0), 80, WHITE, 10, -3)
        pop_text(ctx, "LA PATENTE EXISTE", 1300, 140, win(lt, 2.0, 2.4) * (lt < 4.93), 70, GOLD, 10, -3)
        pop_text(ctx, "A LA GRANJA →", 1300, 140, win(lt, 7.3, 7.6), 70, WHITE, 10, -3)
        hud(ctx, lt, 10, 0.0, LEVEL[10], 4.93, 5.9)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.2, S.stamp_hit(), 0.6), (2.0, S.pop(), 0.4), (4.93, S.riser(0.9), 0.4), (7.3, S.whoosh(0.4), 0.4)]


# =============================================================================
# Nº 9 · GAFAS PARA GALLINAS (39.7 s)
# =============================================================================
class S09a(Scene):
    """Gallinas apretadas se picotean; si ven sangre, no paran. 1903: protector de ojos para gallinas."""
    t0, t1, trans = 2.83, 15.47, "whip"
    B = Pose(x=300, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 7.74 else "sorpresa", self.B, expr="hablando" if lt < 7.74 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.granja(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(5):
            x = 700 + k * 230
            peck = abs(math.sin(lt * (3 + k) + k)) if lt > 1.8 else 0
            V.chicken(ctx, x, 900 + (k % 2) * 30, 0.85, lt, -1 if k % 2 else 1, 0.0, peck)
        if lt > 5.65:
            for k in range(4):
                ctx.arc(820 + k * 230, 700, 9, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.1, 0.1); ctx.fill()
        if lt > 7.74:
            V.patent(ctx, 1450, 460, 0.75, win(lt, 7.74, 8.1), "GALLINAS", 1903, V.chicken_glasses_patent)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GALLINAS APRETADAS", 1200, 140, win(lt, 1.8, 2.2) * (lt < 5.65), 70, WHITE, 10, -3)
        pop_text(ctx, "VEN SANGRE → NO PARAN", 1200, 140, win(lt, 5.65, 6.0) * (lt < 7.74), 64, RED, 10, -3)
        hud(ctx, lt, 9, LEVEL[10])

    def sfx(self):
        return [(1.8 + k * 0.4, S.tick(), 0.4) for k in range(8)] + [(5.65, S.pop(300, 500), 0.4), (7.74, S.stamp_hit(), 0.6)]


class S09b(Scene):
    """Gafas de verdad con cristales rojos: si lo ve todo rojo, no distingue la sangre. Pasador por el pico."""
    t0, t1, trans = 15.47, 28.87, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.granja(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.chicken(ctx, 960, 1000, 2.6, lt, 1, ease(win(lt, 0.3, 1.2)))
        if 5.93 < lt < 10.63:
            ctx.set_source_rgba(0.95, 0.25, 0.35, 0.45 * win(lt, 5.93, 6.4)); ctx.paint()
        if lt > 10.63:
            ctx.arc(1310, 520, 130, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.set_line_width(12); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GAFAS DE VERDAD", 960, 140, win(lt, 0.3, 0.7) * (lt < 5.93), 80, WHITE, 10, -3)
        pop_text(ctx, "TODO ROJO = NO VE SANGRE", 960, 140, win(lt, 5.93, 6.3) * (lt < 10.63), 64, WHITE, 10, -3)
        pop_text(ctx, "PASADOR POR EL PICO", 960, 140, win(lt, 10.63, 11.0), 66, GOLD, 10, -3)
        hud(ctx, lt, 9, LEVEL[10])

    def sfx(self):
        return [(0.3, S.whoosh(0.4), 0.4), (1.2, S.clink(2600, 0.3), 0.5), (5.93, S.riser(0.5), 0.3), (10.63, S.pop(), 0.4)]


class S09c(Scene):
    """Se vendieron un montón, durante décadas. Gallinas viendo la vida de color de rosa. Literalmente."""
    t0, t1, trans = 28.87, 39.73, "whip"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("contar" if lt < 6.9 else "celebrar", self.B, expr="hablando" if lt < 6.9 else "riendo"), ()

    def bg(self, ctx, lt):
        V.granja(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(10):
            u = win(lt, 0.2 + k * 0.12, 0.5 + k * 0.12)
            if u > 0:
                V.chicken(ctx, 800 + (k % 5) * 230, 640 + (k // 5) * 280, 0.55 * back(u), lt, 1 if k % 2 else -1, 1.0)
        if lt > 6.9:
            ctx.set_source_rgba(1.0, 0.55, 0.75, 0.35 * win(lt, 6.9, 7.4)); ctx.paint()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡UN MONTÓN!", 1250, 140, win(lt, 0.0, 0.3) * (lt < 6.9), 90, GOLD, 12, -3)
        pop_text(ctx, "DURANTE DÉCADAS", 1250, 250, win(lt, 2.0, 2.4) * (lt < 6.9), 60, WHITE, 8, -3)
        stamp(ctx, "LA VIDA DE COLOR DE ROSA", 1250, 180, win(lt, 6.9, 7.3), 60, (0.95, 0.35, 0.6), -5)
        hud(ctx, lt, 9, LEVEL[10], LEVEL[9], 6.9, 7.9)

    def sfx(self):
        return [(0.2 + k * 0.12, S.pop(500 + k * 60, 1300), 0.3) for k in range(10)] + [(6.9, S.stamp_hit(), 0.7)]


# =============================================================================
# Nº 8 · LA PIEDRA MASCOTA (41.0 s)
# =============================================================================
class S08a(Scene):
    """1975: Gary Dahl oye quejarse de las mascotas: comer, pasear, limpiar. Idea: una mascota sin trabajo. Una piedra."""
    t0, t1, trans = 2.83, 19.37, "whip"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 11.04 else "pensando", self.B, expr="hablando" if lt < 11.04 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.salon_70s(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = kid(ctx, 1050, 900, lt, 1.6, -1, "feliz" if lt < 11.04 else "estrella", "explicar_uno" if lt < 11.04 else "senalar_arriba", "jersey")
        if lt < 11.04:
            for i, (t, s) in enumerate(((7.07, "DARLE DE COMER"), (8.41, "SACARLA A PASEAR"), (9.93, "LIMPIARLA"))):
                card(ctx, 1550, 300 + i * 150, win(lt, t, t + 0.3), s, None, 420, 110, 34, (1.0, 0.88, 0.82))
        else:
            hx, hy = world_joints(p)["head"]
            u = back(win(lt, 11.04, 11.4))
            ctx.arc(hx, hy - 160, 46 * u, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.92, 0.5); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            glow(ctx, hx, hy - 160, 160, GOLD, 0.6 * u)
            if lt > 15.37:
                V.pet_rock(ctx, 1550, 700, 1.8 * back(win(lt, 15.37, 15.7)), False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1975 · GARY DAHL", 1250, 140, win(lt, 0.0, 0.4) * (lt < 7.0), 70, GOLD, 10, -3)
        pop_text(ctx, "UNA MASCOTA SIN TRABAJO", 1250, 140, win(lt, 12.67, 13.0) * (lt < 15.37), 60, WHITE, 8, -3)
        stamp(ctx, "UNA PIEDRA", 1550, 400, win(lt, 15.37, 15.7), 90, V.ABSURD, -6)
        hud(ctx, lt, 8, LEVEL[9])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (7.07, S.pop(), 0.4), (8.41, S.pop(), 0.4), (9.93, S.pop(), 0.4), (11.04, S.clink(3000, 0.4), 0.6),
                (15.37, S.stamp_hit(), 0.8)]


class S08b(Scene):
    """Caja con agujeros para que respirara, paja y manual: sabía hacer «quieta» y «hazte el muerto» a la perfección."""
    t0, t1, trans = 19.37, 31.07, "zoom"
    B = Pose(x=360, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.86:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("senalar", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.salon_70s(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.rock_box(ctx, 1100, 900, 1.6, ease(win(lt, 0.2, 1.0)), True, lt)
        if lt > 5.6:
            V.manual(ctx, 1600, 520, 1.0 * back(win(lt, 5.6, 6.0)), ("QUIETA", "HAZTE EL MUERTO", "SIÉNTATE"))
        if lt > 7.86:
            for i, t in enumerate((8.4, 9.6)):
                check(ctx, 1450, 520 + i * 70 - 60, 0.6, win(lt, t, t + 0.3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AGUJEROS PARA RESPIRAR", 1200, 140, win(lt, 1.0, 1.4) * (lt < 5.6), 60, WHITE, 8, -3)
        pop_text(ctx, "«¡QUIETA!»", 1200, 140, win(lt, 8.4, 8.7) * (lt < 9.6), 80, GOLD, 10, -3)
        pop_text(ctx, "«¡HAZTE EL MUERTO!»", 1200, 140, win(lt, 9.6, 9.9), 70, GOLD, 10, -3)
        hud(ctx, lt, 8, LEVEL[9])

    def sfx(self):
        return [(0.2, S.whoosh(0.4), 0.4), (1.0, S.pop(), 0.4), (5.6, S.pop(), 0.4), (8.4, S.clink(2400, 0.3), 0.5), (9.6, S.clink(2600, 0.3), 0.5)]


class S08c(Scene):
    """Unos 4 dólares: más de un millón de piedras en pocos meses. Se hizo millonario. Con una piedra que no hacía nada."""
    t0, t1, trans = 31.07, 41.0, "whip"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("flipando" if lt < 7.6 else "facepalm", self.B, expr="flipando" if lt < 7.6 else "aburrido"), ()

    def bg(self, ctx, lt):
        V.salon_70s(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.pet_rock(ctx, 1150, 700, 1.6, True, lt)
        V.price_tag(ctx, 1500, 420, 1.0 * back(win(lt, 0.0, 0.3)), "4 $")
        if 5.3 < lt < 9.0:
            for k in range(10):
                u = (lt * 1.2 + k / 10) % 1
                coin(ctx, 900 + k * 100, lerp(-60, 950, u), 26, lt * 6 + k)

    def ui(self, ctx, lt, jp):
        n = int(lerp(0, 1000000, ease(win(lt, 1.8, 4.5))))
        if lt > 1.8:
            pop_text(ctx, f"{n:,}".replace(",", ".") + " VENDIDAS", 1300, 140, win(lt, 1.8, 2.1), 70, GOLD, 10, -3)
        stamp(ctx, "MILLONARIO", 1350, 880, win(lt, 5.3, 5.7), 80, (0.2, 0.6, 0.3), -6)
        hud(ctx, lt, 8, LEVEL[9], LEVEL[8], 7.6, 8.6)

    def sfx(self):
        return [(0.0, S.pop(), 0.5), (1.8, S.riser(2.6), 0.3), (5.3, S.stamp_hit(), 0.7), (5.4, S.coins(10), 0.5)]


# =============================================================================
# Nº 7 · MÁQUINA DE HOYUELOS (38.7 s)
# =============================================================================
class S07a(Scene):
    """1936: las estrellas de cine tenían hoyuelos. Isabella Gilbert patentó una máquina para fabricarlos."""
    t0, t1, trans = 3.43, 15.5, "whip"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("enamorado" if lt < 6.97 else "explicar", self.B, expr="enamorado" if lt < 6.97 else "hablando"), ()

    def bg(self, ctx, lt):
        V.camerino(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = lady(ctx, 950, 900, lt, 1.6, 1, "feliz", None, (0.85, 0.75, 0.40), (0.95, 0.85, 0.45))
        hx, hy = world_joints(p)["head"]
        R = 40 * 1.6
        if lt > 2.2:
            for d in (-1, 1):
                ctx.arc(hx + d * R * 0.45 + R * 0.3, hy + R * 0.35, R * 0.08, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            for d in (-1, 1):
                glow(ctx, hx + d * R * 0.45 + R * 0.3, hy + R * 0.35, 40, GOLD, 0.7 * win(lt, 2.2, 2.6))
        if lt > 6.97:
            V.patent(ctx, 1500, 500, 0.85, win(lt, 6.97, 7.3), "ISABELLA GILBERT", 1936, V.dimple_patent)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1936 · HOLLYWOOD", 1400, 140, win(lt, 0.0, 0.4) * (lt < 6.97), 70, GOLD, 10, -3)
        pop_text(ctx, "¡HOYUELOS!", 1400, 260, win(lt, 2.2, 2.6) * (lt < 6.97), 90, WHITE, 12, -3)
        hud(ctx, lt, 7, LEVEL[8])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.2, S.clink(3000, 0.3), 0.5), (6.97, S.stamp_hit(), 0.6)]


class S07b(Scene):
    """Gafas sin cristales con muelle y dos bolitas contra las mejillas. Un rato al día y, en teoría, la piel se hundía."""
    t0, t1, trans = 15.5, 27.2, "zoom"
    B = Pose(x=880, ground=1100, scale=2.6)

    def jager(self, lt):
        return pose("reposo", self.B, expr="nervioso" if lt > 3.0 else "neutral"), ()

    def bg(self, ctx, lt):
        V.camerino(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt > 0.3:
            press = 0.5 + 0.5 * math.sin(lt * 4) if lt > 3.0 else ease(win(lt, 0.3, 1.0))
            ctx.save(); k = back(win(lt, 0.0, 0.4)); hx, hy = world_joints(jp)["head"]
            ctx.translate(hx, hy); ctx.scale(k, k); ctx.translate(-hx, -hy)
            V.dimple_machine(ctx, jp, press)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MUELLE + 2 BOLITAS", 1500, 200, win(lt, 2.9, 3.3) * (lt < 7.27), 64, WHITE, 10, -3)
        pop_text(ctx, "UN RATO CADA DÍA", 1500, 200, win(lt, 7.27, 7.6) * (lt < 9.6), 64, WHITE, 10, -3)
        pop_text(ctx, "(EN TEORÍA)", 1500, 200, win(lt, 9.6, 9.9), 80, GOLD, 10, -3)
        hud(ctx, lt, 7, LEVEL[8])

    def sfx(self):
        return [(0.3, S.clink(2000, 0.3), 0.5)] + [(3.0 + k * 1.57, S.pop(300, 600, 0.08), 0.4) for k in range(5)]


class S07c(Scene):
    """¿Funcionaba? Sin pruebas. Conseguías una cara rara y mucha paciencia. Y ahora, un invento que marea de verdad."""
    t0, t1, trans = 27.2, 38.67, "whip"
    B = Pose(x=700, ground=900, scale=2.0)

    def jager(self, lt):
        if lt < 8.0:
            return pose("encogerse", self.B, expr="aburrido"), ()
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.camerino(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt < 8.0:
            V.dimple_machine(ctx, jp, 1.0)

    def cam(self, lt):
        if lt > 8.0:
            return 960, 540, 1.0 + 0.05 * win(lt, 8.0, 11.4), (0, 0)
        return 960, 540, 1.0, (0, 0)

    def mid(self, ctx, lt, jp):
        if 0.9 < lt < 3.0:
            ban(ctx, 1350, 500, 200, win(lt, 0.9, 1.3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿FUNCIONABA?", 1350, 160, win(lt, 0.0, 0.3) * (lt < 2.94), 80, WHITE, 10, -3)
        pop_text(ctx, "CARA RARA ✓", 1350, 160, win(lt, 2.94, 3.3) * (lt < 6.43), 80, GOLD, 10, -3)
        pop_text(ctx, "PACIENCIA ✓", 1350, 280, win(lt, 6.43, 6.8) * (lt < 8.0), 70, GOLD, 10, -3)
        hud(ctx, lt, 7, LEVEL[8], LEVEL[7], 3.0, 4.0)
        if lt > 8.0:
            u = win(lt, 8.0, 11.4)
            ctx.save(); ctx.translate(960, 540); ctx.rotate(u * 6.28)
            for k in range(3):
                ctx.arc(0, 0, 200 + k * 120, k, k + 2.0); ctx.set_source_rgba(*V.ABSURD, 0.5 * u); ctx.set_line_width(20); ctx.stroke()
            ctx.restore()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (0.9, S.stamp_hit(), 0.6), (2.94, S.pop(), 0.4), (6.43, S.pop(), 0.4), (8.0, S.whoosh(1.0), 0.5)]


# =============================================================================
# Nº 6 · DYNASPHERE (40.6 s)
# =============================================================================
def jager_in_wheel(spin=0.0, expr="feliz", name="chulo"):
    def f(ctx, x, cy):
        ctx.save(); ctx.translate(x, cy); ctx.rotate(spin); ctx.translate(-x, -cy)
        p = pose(name, Pose(x=x, ground=cy + 250, scale=1.6), expr=expr)
        ctx.rectangle(x - 90, cy + 60, 180, 34); ctx.set_source_rgb(*V.WOOD); ctx.fill()
        draw_jager(ctx, p)
        ctx.restore()
    return f


class S06a(Scene):
    """1932, Inglaterra. John Purves presenta su vehículo del futuro: una rueda de unos tres metros con el conductor dentro."""
    t0, t1, trans = 4.57, 17.53, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.carretera_1932(ctx, lt, lt * 60)

    def mid(self, ctx, lt, jp):
        x = lerp(2400, 1250, ease_out(win(lt, 2.6, 6.0)))
        V.dynasphere(ctx, x, 960, 400, -(x - 2400) / 400, jager_in_wheel(0, "chulo", "doble_pulgar"))
        kid(ctx, 420, 940, lt, 1.6, 1, "feliz", "presentar", "inventor")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1932 · INGLATERRA", 960, 140, win(lt, 0.0, 0.4) * (lt < 6.9), 70, GOLD, 10, -3)
        pop_text(ctx, "¡3 METROS!", 960, 140, win(lt, 6.9, 7.3) * (lt < 9.5), 90, WHITE, 12, -3)
        pop_text(ctx, "EL CONDUCTOR, DENTRO", 960, 140, win(lt, 9.5, 9.9), 70, WHITE, 10, -3)
        hud(ctx, lt, 6, LEVEL[7])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.6, S.drone(3.4, 60), 0.5), (6.9, S.boom(0.5), 0.4), (9.5, S.pop(), 0.4)]


class S06b(Scene):
    """40 km/h. El problema: frenar. El conductor daba vueltas dentro como un hámster. Girar, complicadísimo."""
    t0, t1, trans = 17.53, 32.67, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.carretera_1932(ctx, lt, lt * (700 if lt < 3.54 else 120))

    def mid(self, ctx, lt, jp):
        spin = 0.0
        expr, nm = "flipando", "celebrar"
        if 4.4 < lt < 10.5:
            spin = (lt - 4.4) * 7.0
            expr, nm = "mareado", "miedo"
        elif lt >= 10.5:
            expr, nm = "mareado", "mareado"
        V.dynasphere(ctx, 1050, 960, 400, -lt * (4.0 if lt < 3.54 else 0.6), jager_in_wheel(spin, expr, nm))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "40 KM/H", 1550, 200, win(lt, 0.2, 0.5) * (lt < 3.54), 100, GOLD, 12, -3)
        stamp(ctx, "¡FRENAR!", 1550, 200, win(lt, 3.54, 3.9) * (lt < 10.5), 100, RED, -6)
        pop_text(ctx, "COMO UN HÁMSTER", 1550, 360, win(lt, 9.7, 10.0) * (lt < 10.5), 56, WHITE, 8, -3)
        pop_text(ctx, "GIRAR: IMPOSIBLE", 1550, 200, win(lt, 10.54, 10.9), 66, WHITE, 10, -3)
        hud(ctx, lt, 6, LEVEL[7])

    def sfx(self):
        return [(0.2, S.whoosh(0.6), 0.5), (3.54, S.stamp_hit(), 0.7), (4.4, S.riser(1.0), 0.3)] + \
            [(4.6 + k * 0.9, S.whoosh(0.3), 0.3) for k in range(6)] + [(10.54, S.pop(), 0.4)]


class S06c(Scene):
    """Salió en noticieros y revistas. Nadie lo compró. El futuro siguió teniendo cuatro ruedas."""
    t0, t1, trans = 32.67, 40.6, "whip"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 2.56 else "encogerse", self.B, expr="hablando" if lt < 2.56 else "aburrido"), ()

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 900, 220, 760, 480, 14); ctx.set_source_rgb(0.12, 0.12, 0.12); ctx.fill()
        ctx.save(); rounded(ctx, 920, 240, 720, 440, 8); ctx.clip()
        ctx.set_source_rgb(0.75, 0.75, 0.72); ctx.paint()
        V.dynasphere(ctx, 1280, 650, 180, -lt * 2, jager_in_wheel(0, "feliz", "chulo"))
        ctx.set_source_rgba(0.4, 0.38, 0.33, 0.45); ctx.paint()
        for k in range(5):
            x = 920 + ((lt * 300 + k * 160) % 720)
            ctx.move_to(x, 240); ctx.line_to(x + 4, 680); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()
        ban(ctx, 1280, 460, 200, win(lt, 2.56, 2.9) * (lt < 4.26))
        if lt > 4.26:
            ctx.save(); ctx.translate(1280, 860); k = back(win(lt, 4.26, 4.6)); ctx.scale(k, k)
            rounded(ctx, -180, -80, 360, 80, 30); ctx.set_source_rgb(0.85, 0.2, 0.2); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            for dx in (-110, -40, 40, 110):
                ctx.arc(dx, 0, 32, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NOTICIEROS DE CINE", 1280, 140, win(lt, 0.0, 0.3) * (lt < 2.56), 70, WHITE, 10, -3)
        pop_text(ctx, "NADIE LO COMPRÓ", 1280, 140, win(lt, 2.56, 2.9), 80, RED, 10, -3)
        hud(ctx, lt, 6, LEVEL[7], LEVEL[6], 2.6, 3.6)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.56, S.stamp_hit(), 0.7), (4.26, S.pop(400, 800), 0.4)]


# =============================================================================
# Nº 5 · SMELL-O-VISION (40.8 s)
# =============================================================================
class S05a(Scene):
    """1960: si el cine tenía imagen y sonido, ¿por qué no olores? Tubos bajo cada butaca: perfume, café, pan…"""
    t0, t1, trans = 3.93, 19.6, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.cinema(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = pose("sorpresa" if lt > 12.9 else "reposo", Pose(x=960, ground=1120, scale=1.8), expr="enamorado" if lt > 12.9 else "feliz")
        draw_jager(ctx, p)
        for k, (t, nm) in enumerate(((12.9, "PERFUME"), (13.67, "CAFÉ"), (14.4, "PAN"))):
            u = win(lt, t, t + 1.2)
            V.scent_cloud(ctx, 520 + k * 600, 900, u, V.SCENTS[nm], k, 1.4)
            if u > 0:
                text_center(ctx, nm, 520 + k * 600, 700, 46, WHITE, "Inter Display", outline=6, alpha=min(1, u * 3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1960", 960, 260, win(lt, 0.0, 0.3) * (lt < 1.87), 140, GOLD, 14, -3)
        pop_text(ctx, "IMAGEN + SONIDO + …", 960, 260, win(lt, 1.87, 2.2) * (lt < 5.57), 70, WHITE, 10, -3)
        stamp(ctx, "¡OLORES!", 960, 300, win(lt, 4.7, 5.1) * (lt < 12.9), 110, (0.95, 0.55, 0.85), -6)
        hud(ctx, lt, 5, LEVEL[6])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.87, S.pop(), 0.4), (4.7, S.stamp_hit(), 0.7), (5.6, S.whoosh(1.0), 0.3)] + \
            [(t, S.whoosh(0.5), 0.4) for t in (12.9, 13.67, 14.4)]


class S05b(Scene):
    """Un desastre: los olores llegaban tarde o mezclados; la máquina silbaba; los de atrás olían café en otra escena."""
    t0, t1, trans = 19.6, 33.93, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.cinema(ctx, lt, (0.70, 0.35, 0.30))

    def mid(self, ctx, lt, jp):
        p = pose("facepalm" if lt > 2.27 else "sorpresa", Pose(x=960, ground=1120, scale=1.8), expr="asco" if lt > 2.27 else "sorprendido")
        draw_jager(ctx, p)
        for k, nm in enumerate(("PERFUME", "CAFÉ", "PAN")):
            V.scent_cloud(ctx, 960 + (k - 1) * 170, 760, 0.8 + 0.2 * math.sin(lt * 2 + k), V.SCENTS[nm], k + 3, 1.2)
        if 6.0 < lt < 9.73:
            for k in range(6):
                x = 140 + k * 320
                text_center(ctx, "SSSS", x, 860 - 20 * math.sin(lt * 9 + k), 40, WHITE, "Inter Display", outline=6)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "DESASTRE", 960, 230, win(lt, 0.0, 0.4) * (lt < 2.27), 120, RED, -6)
        pop_text(ctx, "TARDE · MEZCLADOS · NADA", 960, 220, win(lt, 2.27, 2.6) * (lt < 6.0), 64, WHITE, 10, -3)
        pop_text(ctx, "SILBIDO INSOPORTABLE", 960, 220, win(lt, 6.0, 6.3) * (lt < 9.73), 64, WHITE, 10, -3)
        pop_text(ctx, "ÚLTIMA FILA: CAFÉ… TARDE", 960, 220, win(lt, 9.73, 10.1), 60, GOLD, 10, -3)
        hud(ctx, lt, 5, LEVEL[6])

    def sfx(self):
        return [(0.0, S.stamp_hit(), 0.8), (2.27, S.glitch_sfx(0.4), 0.4), (6.0, S.riser(3.5), 0.15), (9.73, S.pop(), 0.4)]


class S05c(Scene):
    """Los críticos se rieron muchísimo. Pasó a la historia… como ejemplo de fracaso."""
    t0, t1, trans = 33.93, 40.77, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        from jager.poses import laugh
        return laugh(pose("encogerse", self.B, expr="riendo"), lt), ()

    def bg(self, ctx, lt):
        V.cinema(ctx, lt, (0.25, 0.25, 0.30), False)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            kid(ctx, 1000 + k * 260, 900, lt, 1.4, -1, "riendo", "encogerse", "empleado")

    def ui(self, ctx, lt, jp):
        for k in range(5):
            u = win(lt, 0.2 + k * 0.25, 0.5 + k * 0.25)
            pop_text(ctx, "JA", 1000 + k * 180, 340 - (k % 2) * 60, u * (lt < 2.7), 70, GOLD, 8, (-1) ** k * 10)
        stamp(ctx, "FRACASO", 1250, 300, win(lt, 4.84, 5.2), 120, RED, -6)
        hud(ctx, lt, 5, LEVEL[6], LEVEL[5], 4.84, 5.8)

    def sfx(self):
        return [(0.2 + k * 0.25, S.pop(400 + k * 80, 900), 0.4) for k in range(5)] + [(4.84, S.stamp_hit(), 0.8)]


# =============================================================================
# Nº 4 · JUICERO (40.2 s)
# =============================================================================
class S04a(Scene):
    """2016, Silicon Valley: máquina de zumos con internet. 700 $, luego 400. Más de 100 millones de inversores."""
    t0, t1, trans = 4.8, 18.03, "whip"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("presentar" if lt < 5.83 else "flipando", self.B, expr="feliz" if lt < 5.83 else "flipando"), ()

    def bg(self, ctx, lt):
        V.cocina_startup(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.juicero(ctx, 1050, 860, 1.0 * back(win(lt, 1.57, 1.9)), 0.0, lt, lt > 3.0)
        if lt > 5.83:
            V.price_tag(ctx, 1500, 380, back(win(lt, 5.83, 6.1)), "700 $" if lt < 7.6 else "400 $")
        if lt > 7.73:
            for k in range(12):
                u = (lt * 0.9 + k / 12) % 1
                x = 1300 + (k * 137) % 520
                ctx.save(); ctx.translate(x, lerp(-80, 880, u)); ctx.rotate(u * 6 + k)
                rounded(ctx, -50, -24, 100, 48, 6); ctx.set_source_rgb(0.45, 0.75, 0.40); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
                text_center(ctx, "$", 0, 0, 30, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "2016 · SILICON VALLEY", 1250, 140, win(lt, 0.0, 0.4) * (lt < 5.83), 66, GOLD, 10, -3)
        pop_text(ctx, "CON INTERNET", 1250, 250, win(lt, 4.3, 4.6) * (lt < 5.83), 60, (0.4, 0.7, 1.0), 8, -3)
        pop_text(ctx, "+100 MILLONES $", 1250, 140, win(lt, 7.73, 8.1), 80, (0.3, 0.8, 0.4), 12, -3)
        hud(ctx, lt, 4, LEVEL[5])

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.57, S.pop(), 0.4), (4.3, S.clink(2800, 0.3), 0.4), (5.83, S.pop(900, 1500), 0.5),
                (7.6, S.glitch_sfx(0.2), 0.3), (7.73, S.coins(12), 0.5)]


class S04b(Scene):
    """Comprabas bolsas de fruta troceada; la máquina las apretaba con una fuerza enorme."""
    t0, t1, trans = 18.03, 26.67, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.cocina_startup(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 2.0:
            V.juice_bag(ctx, 960, 620, 1.6 * back(win(lt, 0.2, 0.5)))
        V.juicero(ctx, 960, 980, 1.5, ease(win(lt, 2.2, 7.5)), lt) if lt >= 2.0 else None

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BOLSAS DE FRUTA", 960, 140, win(lt, 0.2, 0.5) * (lt < 2.0), 80, WHITE, 10, -3)
        pop_text(ctx, "FUERZA ENORME", 960, 140, win(lt, 4.5, 4.9), 80, GOLD, 10, -3)
        hud(ctx, lt, 4, LEVEL[5])

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (2.2, S.drone(5.3, 70), 0.4), (4.5, S.pop(), 0.4)]


class S04c(Scene):
    """Unos periodistas apretaron las bolsas con las manos: el mismo zumo, en el mismo tiempo."""
    t0, t1, trans = 26.67, 34.8, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.cocina_startup(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.juicero(ctx, 620, 980, 1.2, 0.5 + 0.5 * math.sin(lt * 3), lt)
        p = pose("reposo", Pose(x=1350, ground=980, scale=1.9), expr="chulo")
        sq = 0.5 + 0.5 * math.sin(lt * 5) if lt > 3.3 else 0
        bx, by = 1350, 620
        p = reach(reach(p, "l", (bx - 90 + 30 * sq, by)), "r", (bx + 90 - 30 * sq, by))
        draw_jager(ctx, p)
        V.juice_bag(ctx, bx, by + 80, 1.0, sq)
        if lt > 3.3:
            ctx.rectangle(bx - 6, by + 90, 12, 260 * win(lt, 3.3, 4.0)); ctx.set_source_rgb(0.45, 0.80, 0.25); ctx.fill()
        if lt > 4.4:
            text_center(ctx, "=", 990, 600, 140, WHITE, "Inter Display", outline=10, alpha=win(lt, 4.4, 4.7))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y CON LAS MANOS?", 960, 140, win(lt, 0.0, 0.4) * (lt < 4.4), 80, WHITE, 10, -3)
        stamp(ctx, "MISMO ZUMO", 960, 160, win(lt, 4.4, 4.8), 100, RED, -6)
        hud(ctx, lt, 4, LEVEL[5])

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(3.3 + k * 0.63, S.pop(250, 400, 0.08), 0.4) for k in range(5)] + [(4.4, S.stamp_hit(), 0.8)]


class S04d(Scene):
    """Un año después, la empresa cerró. Cien millones para hacer lo que hacen dos manos."""
    t0, t1, trans = 34.8, 40.2, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("facepalm", self.B, expr="aburrido"), ()

    def bg(self, ctx, lt):
        V.cocina_startup(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.juicero(ctx, 1250, 860, 1.0, 0.0, lt, False)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "CERRADA", 1250, 450, win(lt, 0.2, 0.6), 120, RED, -10)
        pop_text(ctx, "100 MILLONES = 2 MANOS", 1250, 150, win(lt, 2.43, 2.8), 62, GOLD, 10, -3)
        hud(ctx, lt, 4, LEVEL[5], LEVEL[4], 2.43, 3.4)

    def sfx(self):
        return [(0.2, S.stamp_hit(), 0.9), (2.43, S.pop(), 0.4)]


# =============================================================================
# Nº 3 · ATAÚD CON CAMPANA (40.8 s)
# =============================================================================
class S03a(Scene):
    """Siglos XVIII y XIX: miedo terrible a ser enterrado vivo. La medicina no siempre distinguía muerto de inconsciente."""
    t0, t1, trans = 3.13, 14.17, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        sh = 5 * math.sin(lt * 30) if lt > 4.6 else 0
        return pose("miedo", self.B.copy(x=420 + sh), expr="asustado"), ()

    def bg(self, ctx, lt):
        V.cementerio_noche(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 6.3:
            kid(ctx, 1300, 900, lt, 1.6, -1, "pensativo", "rascarse", "dickens")
            ctx.save(); ctx.translate(1600, 860); ctx.rotate(-math.pi / 2)
            draw_jager(ctx, pose("dormido", Pose(x=0, ground=0, scale=1.3), expr="dormido"))
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIGLOS XVIII-XIX", 1250, 140, win(lt, 0.0, 0.4) * (lt < 4.6), 70, GOLD, 10, -3)
        stamp(ctx, "¿ENTERRADO VIVO?", 1250, 200, win(lt, 4.6, 5.0) * (lt < 6.3), 90, RED, -6)
        pop_text(ctx, "¿MUERTO… O DORMIDO?", 1250, 160, win(lt, 6.3, 6.7), 70, WHITE, 10, -3)
        hud(ctx, lt, 3, LEVEL[4])

    def sfx(self):
        return [(0.0, S.drone(4.0, 45), 0.5), (4.6, S.stamp_hit(), 0.8), (6.3, S.pop(), 0.4)]


class S03b(Scene):
    """Ataúdes de seguridad: un cordel en la mano del difunto sube por un tubo hasta una campana. Despiertas, tiras… y suena."""
    t0, t1, trans = 14.17, 28.43, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.cementerio_noche(ctx, lt)

    def mid(self, ctx, lt, jp):
        pull = abs(math.sin((lt - 12.66) * 6)) if lt > 12.66 else 0

        def person(c):
            awake = lt > 9.63
            p = pose("sorpresa" if awake else "dormido", Pose(x=0, ground=0, scale=1.05), expr="asustado" if awake else "dormido")
            c.save(); c.translate(185, 380); c.rotate(-math.pi / 2)
            draw_jager(c, p)
            c.restore()
        V.safety_grave(ctx, 960, 620, 0.92, pull, lt, person)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ATAÚD DE SEGURIDAD", 960, 120, win(lt, 0.0, 0.4) * (lt < 3.98), 70, GOLD, 10, -3)
        pop_text(ctx, "CORDEL → TUBO → CAMPANA", 960, 120, win(lt, 3.98, 4.3) * (lt < 9.63), 60, WHITE, 10, -3)
        pop_text(ctx, "TE DESPIERTAS BAJO TIERRA…", 960, 120, win(lt, 9.63, 10.0) * (lt < 12.66), 56, WHITE, 8, -3)
        stamp(ctx, "¡DING DONG!", 1500, 260, win(lt, 12.66, 13.0), 90, GOLD, -8)
        hud(ctx, lt, 3, LEVEL[4])

    def sfx(self):
        from jager import audio as A
        return [(0.0, S.pop(), 0.4), (3.98, S.whoosh(0.4), 0.4), (9.63, S.boom(0.5), 0.5)] + \
            [(12.66 + k * 0.52, A._bell(880, 0.8) * 0.5, 0.6) for k in range(3)]


class S03c(Scene):
    """¿Salvaron a alguien? Ningún caso documentado. Y «salvado por la campana» viene del boxeo. Ahora, el casco."""
    t0, t1, trans = 28.43, 40.83, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.17:
            return pose("encogerse", self.B, expr="aburrido"), ()
        if lt < 9.37:
            return pose("biceps", self.B, expr="chulo"), ()
        return pose("senalar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.cementerio_noche(ctx, lt) if lt < 4.17 else F.plato(ctx, lt, number=3, show_meter=False)

    def mid(self, ctx, lt, jp):
        if 1.24 < lt < 4.17:
            ban(ctx, 1300, 500, 200, win(lt, 1.24, 1.6))
        if 4.17 < lt < 9.37:
            ctx.save(); ctx.translate(1350, 520); k = back(win(lt, 4.75, 5.1)); ctx.scale(k, k)
            for j in range(3):
                ctx.rectangle(-300, -150 + j * 90, 600, 10); ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.fill()
            for x in (-300, 300):
                ctx.rectangle(x - 10, -180, 20, 380); ctx.set_source_rgb(0.9, 0.9, 0.9); ctx.fill()
            ctx.move_to(-40, 120); ctx.curve_to(-40, 40, 40, 40, 40, 120); ctx.close_path()
            ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SALVÓ A ALGUIEN?", 1300, 140, win(lt, 0.0, 0.3) * (lt < 4.17), 70, WHITE, 10, -3)
        pop_text(ctx, "«SALVADO POR LA CAMPANA»", 1350, 140, win(lt, 4.75, 5.1) * (lt < 9.37), 56, GOLD, 8, -3)
        pop_text(ctx, "= BOXEO", 1350, 840, win(lt, 7.6, 7.9) * (lt < 9.37), 70, WHITE, 10, -3)
        pop_text(ctx, "PONTE EL CASCO →", 1300, 140, win(lt, 11.44, 11.8), 66, WHITE, 10, -3)
        hud(ctx, lt, 3, LEVEL[4], LEVEL[3], 1.3, 2.3)

    def sfx(self):
        from jager import audio as A
        return [(0.0, S.pop(), 0.4), (1.24, S.stamp_hit(), 0.6), (4.75, A._bell(1200, 0.8) * 0.5, 0.6), (7.6, S.boom(0.4), 0.4), (11.44, S.whoosh(0.4), 0.4)]


# =============================================================================
# Nº 2 · EL AISLADOR (45.5 s)
# =============================================================================
class S02a(Scene):
    """1925: Hugo Gernsback tiene un problema: en la oficina hay demasiadas distracciones. Inventa el aislador."""
    t0, t1, trans = 4.3, 15.87, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.oficina_1925(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.desk(ctx, 960, 900, 760)
        p = kid(ctx, 960, 900, lt, 1.6, 0, "enfadado" if lt > 6.3 else "neutral", "facepalm" if lt > 6.3 else "explicar_uno", "empleado")
        if lt > 6.3:
            for k, (x, y, s) in enumerate(((450, 380, "¡RING!"), (1450, 330, "BLA BLA"), (1550, 560, "¡TOC TOC!"), (380, 640, "¡CLAC CLAC!"))):
                u = win(lt, 6.33 + k * 0.4, 6.6 + k * 0.4)
                pop_text(ctx, s, x + 6 * math.sin(lt * 30 + k), y, u, 54, WHITE, 8, (-1) ** k * 8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1925 · HUGO GERNSBACK", 960, 130, win(lt, 2.13, 2.5) * (lt < 6.3), 64, GOLD, 10, -3)
        pop_text(ctx, "DEMASIADAS DISTRACCIONES", 960, 130, win(lt, 6.33, 6.7) * (lt < 9.27), 60, RED, 10, -3)
        stamp(ctx, "EL AISLADOR", 960, 160, win(lt, 9.27, 9.6), 100, V.ABSURD, -6)
        hud(ctx, lt, 2, LEVEL[3])

    def sfx(self):
        return [(2.13, S.pop(), 0.4)] + [(6.33 + k * 0.4, S.clink(1500 + k * 400, 0.2), 0.4) for k in range(4)] + [(9.27, S.stamp_hit(), 0.8)]


class S02b(Scene):
    """Casco de madera y corcho: bloquea el ruido, dos rendijas para mirar… y como te ahogabas, tubo de oxígeno."""
    t0, t1, trans = 15.87, 29.27, "zoom"
    B = Pose(x=880, ground=1050, scale=2.4)

    def jager(self, lt):
        return pose("reposo" if lt < 8.2 else "pulgar_arriba", self.B, expr="neutral"), ()

    def bg(self, ctx, lt):
        V.oficina_1925(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt > 0.0:
            hx, hy = world_joints(jp)["head"]
            drop = lerp(-700, 0, ease_out(win(lt, 0.0, 0.6)))
            ctx.save(); ctx.translate(0, drop)
            V.isolator(ctx, jp, lt, (1500, 1000) if lt > 10.3 else None)
            ctx.restore()
            if lt > 8.2 and lt < 10.3:
                for k in range(3):
                    u = (lt * 1.5 + k / 3) % 1
                    ctx.arc(hx + 150 + 30 * k, hy - 100 - 60 * u, 12, 0, 2 * math.pi); ctx.set_source_rgba(0.7, 0.85, 1, 1 - u); ctx.fill()
        if lt > 10.3:
            V.oxygen_tank(ctx, 1500, 1050, 1.0 * back(win(lt, 10.3, 10.7)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MADERA + CORCHO", 1500, 200, win(lt, 0.6, 1.0) * (lt < 4.0), 66, WHITE, 10, -3)
        pop_text(ctx, "0 RUIDO", 1500, 200, win(lt, 4.0, 4.4) * (lt < 6.0), 90, GOLD, 12, -3)
        pop_text(ctx, "2 RENDIJAS", 1500, 200, win(lt, 6.0, 6.3) * (lt < 8.2), 80, WHITE, 10, -3)
        stamp(ctx, "…TE AHOGABAS", 1450, 200, win(lt, 8.2, 8.6) * (lt < 10.3), 80, RED, -6)
        pop_text(ctx, "+ OXÍGENO", 1450, 200, win(lt, 10.3, 10.7), 90, (0.4, 0.85, 0.5), 12, -3)
        hud(ctx, lt, 2, LEVEL[3])

    def sfx(self):
        return [(0.0, S.whoosh(0.5), 0.5), (0.6, S.boom(0.5), 0.5), (4.0, S.drone(2.0, 40), 0.3), (8.2, S.stamp_hit(), 0.6),
                (10.3, S.pop(), 0.4), (10.6, S.whoosh(0.8, False), 0.3)]


class S02c(Scene):
    """Aislado del mundo, concentrado y respirando de una botella. Salió en su revista, con fotos. Productivo y muy buzo."""
    t0, t1, trans = 29.27, 43.47, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.oficina_1925(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 5.73:
            V.desk(ctx, 900, 900, 760)
            p = pose("explicar_uno", Pose(x=900, ground=900, scale=1.8), expr="neutral")
            p = reach(p, "r", (1000 + 30 * math.sin(lt * 10), 600))
            draw_jager(ctx, p)
            V.isolator(ctx, p, lt, (1400, 900))
            V.oxygen_tank(ctx, 1400, 900, 0.9)
        else:
            ctx.save(); ctx.translate(1100, 520); ctx.rotate(0.05); k = back(win(lt, 5.73, 6.1)); ctx.scale(k, k)
            rounded(ctx, -300, -400, 600, 800, 10); ctx.set_source_rgb(0.95, 0.88, 0.60); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.rectangle(-300, -400, 600, 110); ctx.set_source_rgb(0.80, 0.15, 0.15); ctx.fill()
            text_center(ctx, "SCIENCE", 0, -360, 56, WHITE, "Inter Display", outline=0)
            text_center(ctx, "& INVENTION", 0, -310, 36, WHITE, "Inter Display", outline=0)
            p = pose("explicar_uno", Pose(x=0, ground=320, scale=1.2), expr="neutral")
            draw_jager(ctx, p)
            V.isolator(ctx, p, lt, (200, 320))
            V.oxygen_tank(ctx, 200, 320, 0.6)
            text_center(ctx, "1925", 0, 370, 40, INK, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "100 % CONCENTRADO", 1450, 160, win(lt, 0.2, 0.6) * (lt < 3.73), 64, GOLD, 10, -3)
        pop_text(ctx, "(RESPIRANDO DE UNA BOTELLA)", 1450, 160, win(lt, 3.73, 4.1) * (lt < 5.73), 46, WHITE, 6, -3)
        pop_text(ctx, "SALIÓ EN SU REVISTA", 400, 160, win(lt, 5.8, 6.2), 58, WHITE, 8, -3)
        pop_text(ctx, "MUY PRODUCTIVO", 400, 760, win(lt, 11.6, 12.0), 56, GOLD, 8, -3)
        pop_text(ctx, "MUY BUZO", 400, 880, win(lt, 12.83, 13.2), 70, (0.4, 0.75, 1.0), 10, -3)
        hud(ctx, lt, 2, LEVEL[3])

    def sfx(self):
        return [(0.2, S.pop(), 0.4)] + [(0.4 + k * 0.6, S.tick(), 0.3) for k in range(8)] + \
            [(5.73, S.whoosh(0.5), 0.5), (11.6, S.pop(), 0.4), (12.83, S.pop(500, 900), 0.4)]


class S02d(Scene):
    """Queda uno. Y es el peor."""
    t0, t1, trans = 43.47, 45.5, "flash"
    show_jager = False

    def bg(self, ctx, lt):
        ctx.set_source_rgb(0.06, 0.03, 0.08); ctx.paint()
        glow(ctx, 960, 540, 500, V.ABSURD, 0.4 * win(lt, 0.2, 1.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "QUEDA UNO", 960, 440, win(lt, 0.0, 0.3), 130, WHITE, 12, -3)
        pop_text(ctx, "EL PEOR", 960, 640, win(lt, 0.96, 1.3), 120, RED, 12, -3)
        hud(ctx, lt, 2, LEVEL[2], LEVEL[2])

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.5), (0.96, S.drone(1.0, 40), 0.5)]


# =============================================================================
# Nº 1 · JAULA PARA BEBÉS (40.2 s)
# =============================================================================
class S01a(Scene):
    """1922: Emma Read patenta una jaula de metal colgada por fuera de la ventana para que el bebé tome aire. Con el bebé dentro."""
    t0, t1, trans = 2.77, 16.43, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt) if lt < 8.96 else V.london_building(ctx, lt, cage=True, baby_in=lt > 12.26)

    def mid(self, ctx, lt, jp):
        if lt < 8.96:
            def cage_icon(c):
                c.rectangle(-120, -80, 200, 150); blueprint = (0.92, 0.96, 1.0)
                c.set_source_rgb(*blueprint); c.set_line_width(4); c.stroke()
                for k in range(6):
                    c.move_to(-120 + k * 40, -80); c.line_to(-120 + k * 40, 70)
                c.stroke()
                c.move_to(80, -120); c.line_to(80, 160); c.set_line_width(8); c.stroke()
            V.patent(ctx, 1300, 520, 1.1, win(lt, 0.0, 0.4), "EMMA READ", 1922, cage_icon)
            p = pose("presentar", Pose(x=500, ground=900, scale=1.7), expr="feliz" if lt < 5.0 else "sorprendido")
            draw_jager(ctx, p)

    def fg(self, ctx, lt):
        if lt > 8.96:
            p = pose("miedo", Pose(x=1650, ground=1100, scale=1.6), expr="asustado")
            draw_jager(ctx, p)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1922 · EE. UU.", 500, 150, win(lt, 0.0, 0.4) * (lt < 3.03), 70, GOLD, 10, -3)
        pop_text(ctx, "PARA TOMAR AIRE FRESCO", 500, 150, win(lt, 5.2, 5.6) * (lt < 8.96), 52, WHITE, 8, -3)
        pop_text(ctx, "POR FUERA DE LA VENTANA", 1550, 140, win(lt, 8.96, 9.3) * (lt < 12.26), 50, WHITE, 8, -3)
        stamp(ctx, "CON EL BEBÉ DENTRO", 1550, 180, win(lt, 12.26, 12.6), 60, RED, -6)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(0.0, S.stamp_hit(), 0.6), (5.2, S.pop(), 0.4), (8.96, S.whoosh(0.5), 0.5), (12.26, S.stamp_hit(), 0.9), (12.3, S.boom(0.6), 0.4)]


class S01b(Scene):
    """No se quedó en un dibujo: en los años 30 en Londres, un club de madres las repartía. Hay fotos, a varios pisos de altura."""
    t0, t1, trans = 16.43, 30.5, "zoom"
    show_jager = False

    def cam(self, lt):
        z = lerp(1.6, 1.0, ease(win(lt, 8.0, 13.0)))
        return lerp(1300, 960, ease(win(lt, 8.0, 13.0))), lerp(700, 540, ease(win(lt, 8.0, 13.0))), z, (0, 0)

    def bg(self, ctx, lt):
        V.london_building(ctx, lt, cage_floor=1, cage=True)
        for fl in (0, 2):
            V.baby_cage(ctx, 1180, 120 + fl * 260 + 215, 1.0, lt + fl, True, -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LONDRES · AÑOS 30", 1550, 160, win(lt, 1.8, 2.2) * (lt < 8.5), 56, GOLD, 8, -3)
        pop_text(ctx, "CLUB DE MADRES", 1550, 260, win(lt, 3.7, 4.1) * (lt < 8.5), 56, WHITE, 8, -3)
        pop_text(ctx, "HAY FOTOS", 1550, 160, win(lt, 8.57, 8.9), 80, WHITE, 10, -3)
        stamp(ctx, "VARIOS PISOS", 1550, 330, win(lt, 12.37, 12.7), 70, RED, -6)
        hud(ctx, lt, 1, LEVEL[2])

    def sfx(self):
        return [(1.8, S.pop(), 0.4), (3.7, S.pop(), 0.4), (8.0, S.whoosh(1.2, False), 0.4), (8.57, S.clink(2400, 0.4), 0.4), (12.37, S.stamp_hit(), 0.8)]


class S01c(Scene):
    """La idea era buena: aire fresco y sol. La forma, no tanto. Por suerte desaparecieron. Absurdómetro: 100 %."""
    t0, t1, trans = 30.5, 40.2, "whip"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.0:
            return pose("pulgar_arriba", self.B, expr="feliz"), ()
        if lt < 8.55:
            return pose("facepalm", self.B, expr="aburrido"), ()
        return pose("sorpresa", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 8.55:
            card(ctx, 1000, 480, win(lt, 0.0, 0.3), "AIRE Y SOL", lambda c: (c.arc(0, 10, 60, 0, 6.3), c.set_source_rgb(1, 0.85, 0.3), c.fill()), 320, 260, 36)
            check(ctx, 1130, 370, 0.8, win(lt, 1.3, 1.6))
            card(ctx, 1450, 480, win(lt, 3.0, 3.3), "LA FORMA", lambda c: V.baby_cage(c, -100, 70, 0.4, lt, True, -1), 320, 260, 36)
            check(ctx, 1580, 370, 0.8, win(lt, 4.5, 4.8), False)
        else:
            u = back(win(lt, 8.55, 8.9))
            ctx.save(); ctx.translate(1250, 480); ctx.scale(2.0 * u, 2.0 * u)
            V10.asco_meter(ctx, -190, -28, 380, 1.0, lt, "ABSURDÓMETRO", V.ABSURD)
            ctx.restore()
            glow(ctx, 1250, 480, 500, V.ABSURD, 0.4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "POR SUERTE, DESAPARECIERON", 1250, 150, win(lt, 5.5, 5.9) * (lt < 8.55), 56, WHITE, 8, -3)
        stamp(ctx, "100 % ABSURDO", 1250, 760, win(lt, 9.0, 9.4), 100, V.ABSURD, -6)
        hud(ctx, lt, 1, LEVEL[2], LEVEL[1], 8.55, 9.3)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.3, S.pop(900, 1600), 0.4), (3.0, S.pop(), 0.4), (4.5, S.glitch_sfx(0.3), 0.4),
                (8.55, S.riser(0.6), 0.4), (9.0, S.boom(1.2), 0.9)]


# =============================================================================
# VEREDICTO (56.9 s)
# =============================================================================
class V_Recuento(Scene):
    """Repaso de los diez inventos."""
    t0, t1, trans = 0.0, 16.63, "open"
    B = Pose(x=340, ground=900, scale=1.6)
    ITEMS = ("SOMBRERO QUE SALUDA", "GAFAS PARA GALLINAS", "PIEDRA MASCOTA", "MÁQUINA DE HOYUELOS", "COCHE-RUEDA",
             "CINE CON OLORES", "EXPRIMIDOR DE 700 $", "ATAÚD CON CAMPANA", "CASCO CON OXÍGENO", "JAULA PARA BEBÉS")

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 700, 60, 1140, 900, 30); ctx.set_source_rgba(0.97, 0.95, 0.88, 0.95); ctx.fill()
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.1 + i * 1.4, 1.5 + i * 1.4)
            if u <= 0:
                continue
            y = 120 + i * 84
            ctx.arc(780, y, 30, 0, 2 * math.pi); ctx.set_source_rgb(*V.ABSURD); ctx.fill()
            text_center(ctx, str(10 - i), 780, y + 2, 32, WHITE, "Inter Display", outline=0, alpha=min(1, u))
            text_center(ctx, s, 1290, y + 2, 40, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(1.1 + i * 1.4, S.pop(500 + i * 60, 1300), 0.4) for i in range(10)]


class V_Problema(Scene):
    """Casi todos nacieron de un problema real: cansancio, miedo, distracciones, aire. La idea no era tonta; la solución, a veces sí."""
    t0, t1, trans = 16.63, 30.23, "zoom"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 9.84 else "encogerse", self.B, expr="hablando" if lt < 9.84 else "picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((5.7, "CANSANCIO"), (6.9, "MIEDO"), (7.9, "DISTRACCIONES"), (8.9, "AIRE DE LA CIUDAD"))):
            card(ctx, 1000 + (i % 2) * 440, 380 + (i // 2) * 180, win(lt, t, t + 0.3), s, None, 400, 130, 38)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN PROBLEMA REAL", 1220, 150, win(lt, 2.5, 2.9) * (lt < 9.84), 70, GOLD, 10, -3)
        pop_text(ctx, "IDEA: ✓", 1100, 850, win(lt, 9.84, 10.2), 70, (0.4, 1, 0.5), 10, -3)
        pop_text(ctx, "SOLUCIÓN: ✗", 1500, 850, win(lt, 11.44, 11.8), 70, RED, 10, -3)
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(2.5, S.pop(), 0.4)] + [(t, S.pop(), 0.4) for t in (5.7, 6.9, 7.9, 8.9)] + [(9.84, S.pop(900, 1600), 0.4), (11.44, S.glitch_sfx(0.3), 0.4)]


class V_Futuro(Scene):
    """Dentro de cien años alguien hará un vídeo como este… con lo que usamos hoy."""
    t0, t1, trans = 30.23, 38.1, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="sorprendido" if lt > 5.0 else "picaro")
        return reach(p, "r", (680, 520)), ARM_R

    def bg(self, ctx, lt):
        V.taller_inventos(ctx, lt)

    def front(self, ctx, lt, jp):
        hx, hy = world_joints(jp)["hand_r"]
        rounded(ctx, hx - 4, hy - 110, 80, 150, 14); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()
        rounded(ctx, hx + 4, hy - 100, 64, 124, 8); ctx.set_source_rgb(0.35, 0.6, 0.95); ctx.fill()

    def mid(self, ctx, lt, jp):
        V.patent(ctx, 1350, 520, 1.0, win(lt, 5.0, 5.4), "SMARTPHONE", 2126, None)
        if lt > 5.0:
            text_center(ctx, "?", 1350, 540, 200, WHITE, "Inter Display", outline=10, alpha=win(lt, 5.4, 5.8))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DENTRO DE 100 AÑOS…", 1350, 140, win(lt, 2.0, 2.4), 70, GOLD, 10, -3)
        hud(ctx, lt, 0, 1.0)

    def sfx(self):
        return [(2.0, S.whoosh(0.6), 0.4), (5.0, S.stamp_hit(), 0.6)]


class V_CTA(Scene):
    """¿Cuál comprarías? Yo, la piedra. Like, suscríbete, comenta qué ranking. Me voy a entrenar a mi piedra."""
    t0, t1, trans = 38.1, 56.87, "zoom"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 6.67:
            p = self.B.copy(expr="enamorado" if lt > 1.43 else "pensativo")
            return reach(p, "r", (760, 600)), ARM_R
        if lt < 9.87:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 6.9, 7.5))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 12.77:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 10.1, 10.7))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 15.8:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("senalar_abajo", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=10, show_meter=False)

    def front(self, ctx, lt, jp):
        if lt < 6.67:
            hx, hy = world_joints(jp)["hand_r"]
            V.pet_rock(ctx, hx + 30, hy - 20, 0.8 * back(win(lt, 1.43, 1.8)), True, lt)

    def mid(self, ctx, lt, jp):
        if 6.67 <= lt < 9.87:
            P.like_button(ctx, 1200, 520, win(lt, 6.67, 7.0), win(lt, 7.5, 7.7))
        elif 9.87 <= lt < 12.77:
            P.sub_button(ctx, 1280, 560, win(lt, 9.87, 10.2), win(lt, 10.6, 10.8))
        elif lt >= 15.8:
            V.pet_rock(ctx, 950, 860, 1.4, True, lt)
            if lt > 17.1:
                text_center(ctx, "¡QUIETA!", 1000, 720, 50, GOLD, "Inter Display", outline=8, alpha=win(lt, 17.1, 17.4))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CUÁL COMPRARÍAS TÚ?", 1300, 200, win(lt, 0.0, 0.3) * (lt < 1.43), 70, GOLD, 10, -3)
        pop_text(ctx, "LA PIEDRA", 1300, 200, win(lt, 1.43, 1.8) * (lt < 3.83), 90, WHITE, 12, -3)
        pop_text(ctx, "NO COME · NO LADRA · NO HUYE", 1300, 200, win(lt, 3.83, 4.2) * (lt < 6.67), 52, WHITE, 8, -3)
        pop_text(ctx, "NO NECESITA PATENTE", 1200, 300, win(lt, 7.6, 8.0) * (lt < 9.87), 56, GOLD, 8, -3)
        pop_text(ctx, "GRATIS Y SIN JAULA", 1280, 340, win(lt, 10.9, 11.3) * (lt < 12.77), 56, GOLD, 8, -3)
        pop_text(ctx, "¿QUÉ RANKING QUIERES?", 1300, 300, win(lt, 12.77, 13.1) * (lt < 15.8), 64, WHITE, 8, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 15.8, 16.1), 110, GOLD, 12, -4)
        if lt > 18.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 18.2, 18.75)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.43, S.pop(900, 1600), 0.5), (3.83, S.pop(), 0.3), (6.67, S.pop(), 0.4), (7.5, S.pop(900, 1600), 0.6),
                (9.87, S.pop(), 0.4), (10.6, S.pop(900, 1600), 0.6), (12.77, S.pop(), 0.4), (15.8, S.boom(0.5), 0.4), (17.1, S.clink(2400, 0.3), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz14/b00_gancho.mp3", "salida/v14_gancho.mp4", [G_Mundo(), G_Montaje(), G_Top(), G_Medidor()]),
    "n10": ("salida/voz14/n10.mp3", "salida/v14_n10.mp4", [intro(10, "SOMBRERO QUE SALUDA SOLO", 1896, V.calle_1896, 3.3, V.hat_patent), S10a(), S10b(), S10c()]),
    "n09": ("salida/voz14/n09.mp3", "salida/v14_n09.mp4", [intro(9, "GAFAS PARA GALLINAS", 1903, V.granja, 2.83, V.chicken_glasses_patent), S09a(), S09b(), S09c()]),
    "n08": ("salida/voz14/n08.mp3", "salida/v14_n08.mp4", [intro(8, "LA PIEDRA MASCOTA", 1975, V.salon_70s, 2.83, lambda c: V.pet_rock(c, 0, 0, 1.4)), S08a(), S08b(), S08c()]),
    "n07": ("salida/voz14/n07.mp3", "salida/v14_n07.mp4", [intro(7, "MÁQUINA DE HOYUELOS", 1936, V.camerino, 3.43, V.dimple_patent), S07a(), S07b(), S07c()]),
    "n06": ("salida/voz14/n06.mp3", "salida/v14_n06.mp4", [intro(6, "EL COCHE DE UNA RUEDA", 1932, lambda c, lt: V.carretera_1932(c, lt), 4.57, V.dyna_patent), S06a(), S06b(), S06c()]),
    "n05": ("salida/voz14/n05.mp3", "salida/v14_n05.mp4", [intro(5, "CINE CON OLORES", 1960, lambda c, lt: V.cinema(c, lt), 3.93, None), S05a(), S05b(), S05c()]),
    "n04": ("salida/voz14/n04.mp3", "salida/v14_n04.mp4", [intro(4, "EL EXPRIMIDOR DE 700 $", 2016, V.cocina_startup, 4.8, None), S04a(), S04b(), S04c(), S04d()]),
    "n03": ("salida/voz14/n03.mp3", "salida/v14_n03.mp4", [intro(3, "EL ATAÚD CON CAMPANA", 1800, V.cementerio_noche, 3.13, None), S03a(), S03b(), S03c()]),
    "n02": ("salida/voz14/n02.mp3", "salida/v14_n02.mp4", [intro(2, "EL CASCO AISLADOR", 1925, V.oficina_1925, 4.3, None), S02a(), S02b(), S02c(), S02d()]),
    "n01": ("salida/voz14/n01.mp3", "salida/v14_n01.mp4", [intro(1, "LA JAULA PARA BEBÉS", 1922, lambda c, lt: V.london_building(c, lt, cage=False), 2.77, None), S01a(), S01b(), S01c()]),
    "b99": ("salida/voz14/b99_veredicto.mp3", "salida/v14_b99.mp4", [V_Recuento(), V_Problema(), V_Futuro(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
