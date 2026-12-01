"""Vídeo 8 · ¿Sobrevivirías un día en la Prehistoria?

Uso: python3 tools/v8_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v4_comun import ARM_R, S, Scene, check, main, stink  # noqa: E402
from jager import Pose, pose, reach, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3, v4 as V4, v8 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)

M.MUSIC = "tribal_hielo"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
HAIRS = ((0.25, 0.16, 0.10), (0.55, 0.30, 0.15), (0.15, 0.12, 0.10), (0.70, 0.50, 0.25))
FURS = (V.FUR, V.FUR_L, (0.50, 0.42, 0.36), V.FUR_D)


def hud(ctx, lt, label, life, life_to=None, t0=0.0, t1=0.6, night=False):
    V.sun_chip(ctx, 230, 80, label, night)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def cape(ctx, jp):
    V.fur_cape(ctx, jp)


def tribe(ctx, lt, xs, ground=900, s=1.4, expr="feliz", name=None, facing=-1):
    for k, x in enumerate(xs):
        V.caveman(ctx, x, ground, lt, s, facing, expr, name, FURS[k % 4], HAIRS[k % 4],
                  beard=(0.30, 0.20, 0.10) if k % 3 == 0 else None, female=k % 2 == 1, necklace=k % 2 == 1)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=36, col=(0.96, 0.92, 0.82)):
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


def cave_icon(c):
    c.move_to(-90, 60); c.curve_to(-90, -60, 90, -60, 90, 60); c.close_path(); c.set_source_rgb(*V.ROCK); c.fill_preserve(); V._o(c, 4)
    c.move_to(-40, 60); c.curve_to(-40, -10, 40, -10, 40, 60); c.close_path(); c.set_source_rgb(0.08, 0.06, 0.05); c.fill()


# =============================================================================
# GANCHO (37.4 s)
# =============================================================================
class G_Despierta(Scene):
    """Abres los ojos. Frío, mucho frío. Humo, pieles sin lavar y algo asado anoche."""
    t0, t1, trans = 0.0, 7.9, "open"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.4:
            return pose("bostezar", self.B, expr="bostezo"), ()
        if lt < 3.7:
            sh = 6 * math.sin(lt * 50)
            return pose("miedo", self.B.copy(x=700 + sh), expr="asustado"), ()
        return pose("facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1350)
        V._snowfall(ctx, lt, 40, 0.8)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt > 3.8:
            stink(ctx, 980, 600, lt, 4, (0.5, 0.55, 0.3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FRÍO", 1250, 260, win(lt, 1.5, 1.8) * (lt < 3.8), 120, (0.7, 0.9, 1.0), 12, -4)
        pop_text(ctx, "MUCHO FRÍO", 1250, 420, win(lt, 2.4, 2.7) * (lt < 3.8), 100, (0.7, 0.9, 1.0), 12, 3)
        for i, (t, s) in enumerate(((3.8, "HUMO"), (4.9, "PIELES SIN LAVAR"), (6.2, "¿LA CENA?"))):
            pop_text(ctx, s, 1300, 220 + i * 120, win(lt, t, t + 0.3), 64, WHITE, 8, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.2, S.whoosh(0.5), 0.3), (1.5, S.pop(300, 500), 0.4), (2.4, S.pop(250, 450), 0.4)] + \
            [(t, S.pop(), 0.3) for t in (3.8, 4.9, 6.2)]


class G_Lugar(Scene):
    """Norte de España, hace 18.000 años, en plena Edad de Hielo. Eres un humano de la prehistoria."""
    t0, t1, trans = 7.9, 15.2, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.2:
            return pose("mirar_lejos", self.B, expr="sorprendido"), ()
        return pose("celebrar", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.8)
        V.mammoth(ctx, 1500, 760, 0.45, lt, -1, 0.3)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NORTE DE ESPAÑA", 1250, 170, win(lt, 0.1, 0.5), 80, WHITE, 10, -3)
        pop_text(ctx, "HACE 18.000 AÑOS", 1250, 290, win(lt, 1.6, 2.0), 90, GOLD, 12, -3)
        pop_text(ctx, "EDAD DE HIELO", 1250, 410, win(lt, 3.4, 3.8), 80, (0.7, 0.9, 1.0), 10, -3)
        stamp(ctx, "PREHISTORIA", 1250, 560, win(lt, 5.3, 5.7), 100, RED, -6)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (1.6, S.boom(0.6), 0.5), (3.4, S.whoosh(0.5), 0.4), (5.3, S.stamp_hit(), 0.8)]


class G_Mitos(Scene):
    """No vives dentro de una cueva, no verás dinosaurios y nadie arrastra a nadie del pelo."""
    t0, t1, trans = 15.2, 21.4, "glitch"
    B = Pose(x=420, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("stop", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.3)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        items = ((0.0, cave_icon), (2.3, lambda c: V.trex(c, -20, 120, 0.4, lt)), (3.9, lambda c: V.club(c, -85, 0, -0.3, 1.0)))
        for k, (t, f) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x = 980 + k * 340
            ctx.save(); ctx.translate(x, 500); ctx.scale(u, u); f(ctx); ctx.restore()
            ban(ctx, x, 480, 150, win(lt, t + 0.6, t + 1.0))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(t + 0.6, S.stamp_hit(), 0.6) for t in (0.0, 2.3, 3.9)]


class G_Lista(Scene):
    """Tuétano para desayunar, el invento más moderno, pintar en Altamira y un cerebro más grande."""
    t0, t1, trans = 21.4, 32.2, "zoom"
    B = Pose(x=330, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 7.1 else "flipando", self.B, expr="hablando" if lt < 7.1 else "flipando"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1700, huts=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        items = ((0.3, "TUÉTANO", lambda c: V.marrow_bone(c, 0, 0, 0.6, 0, 0.6)),
                 (2.4, "EL ÚLTIMO INVENTO", lambda c: V.atlatl(c, -80, 10, -0.1, 0.6)),
                 (5.0, "ALTAMIRA", lambda c: V.bison_painting(c, -10, 0, 0.4)),
                 (7.1, "CEREBRO XL", lambda c: V.brain(c, 0, 0, 0.6)))
        for k, (t, s, f) in enumerate(items):
            card(ctx, 920 + (k % 2) * 560, 300 + (k // 2) * 360, win(lt, t, t + 0.4), s, f, 460, 300, 44)

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(t, S.pop(600 + i * 100, 1400), 0.5) for i, t in enumerate((0.3, 2.4, 5.0, 7.1))]


class G_Titulo(Scene):
    """¿Sobrevivirías un día en la prehistoria? Vamos a comprobarlo."""
    t0, t1, trans = 32.2, 37.45, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 1.5 else "chulo", self.B, expr="pensativo" if lt < 1.5 else "chulo"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.6)
        V.mammoth(ctx, 1400, 960, 0.75, lt, -1)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS", 1250, 160, win(lt, 1.5, 1.9), 100, WHITE, 12, -4)
        pop_text(ctx, "UN DÍA EN LA", 1250, 280, win(lt, 1.9, 2.3), 80, WHITE, 10, -4)
        pop_text(ctx, "PREHISTORIA?", 1250, 410, win(lt, 2.3, 2.7), 130, GOLD, 14, -4)
        hud(ctx, lt, "AMANECER", 1.0)
        if lt > 4.7:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.7, 5.2)); ctx.paint()

    def sfx(self):
        return [(1.5, S.boom(0.8), 0.6), (1.9, S.pop(), 0.4), (2.3, S.boom(1.0), 0.7)]


# =============================================================================
# BLOQUE 1 · LA CUEVA, LOS DINOSAURIOS Y LOS GRUÑIDOS (55.8 s)
# =============================================================================
class H_Cueva(Scene):
    """Mito: el hombre de las cavernas. Se vivía en la entrada, en abrigos o cabañas; en Ucrania, chozas de hueso de mamut."""
    t0, t1, trans = 0.0, 21.1, "open"
    B = Pose(x=640, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 2.9:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        if lt < 8.6:
            return pose("senalar_izq", self.B, expr="asco" if lt > 6.3 else "hablando"), ()
        if lt < 18.4:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1050, huts=False)

    def mid(self, ctx, lt, jp):
        if 8.6 < lt < 13.4:
            for i, x in enumerate((1350, 1700)):
                u = back(win(lt, 9.0 + i * 0.6, 9.4 + i * 0.6))
                if u > 0:
                    ctx.save(); ctx.translate(x, 900); ctx.scale(u, u); V.skin_hut(ctx, 0, 0, 0.9); ctx.restore()
        if lt > 13.4:
            u = back(win(lt, 13.5, 14.0))
            ctx.save(); ctx.translate(1450, 900); ctx.scale(u, u); V.mammoth_hut(ctx, 0, 0, 1.2); ctx.restore()

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PRIMER MITO", 1250, 150, win(lt, 0.0, 0.3) * (lt < 3.0), 80, GOLD, 10, -3)
        pop_text(ctx, "«EL HOMBRE DE LAS CAVERNAS»", 1250, 260, win(lt, 1.0, 1.4) * (lt < 3.0), 60, WHITE, 8, -3)
        for i, s in enumerate(("OSCURA", "HÚMEDA", "FRÍA")):
            pop_text(ctx, s, 1300, 200 + i * 100, win(lt, 6.3 + i * 0.6, 6.6 + i * 0.6) * (lt < 8.6), 64, (0.7, 0.9, 1.0), 8, -3)
        pop_text(ctx, "SE VIVÍA EN LA ENTRADA", 1300, 200, win(lt, 8.7, 9.1) * (lt < 13.4), 64, WHITE, 8, -3)
        pop_text(ctx, "UCRANIA", 1450, 160, win(lt, 13.5, 13.9), 70, GOLD, 10, -3)
        pop_text(ctx, "CASA DE HUESOS DE MAMUT", 1450, 270, win(lt, 15.0, 15.4), 54, WHITE, 8, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (1.0, S.pop(), 0.4), (6.3, S.pop(), 0.3), (6.9, S.pop(), 0.3), (7.5, S.pop(), 0.3),
                (9.0, S.pop(400, 900), 0.4), (9.6, S.pop(400, 900), 0.4), (13.5, S.boom(0.5), 0.5), (18.4, S.glitch_sfx(0.3), 0.3)]


class H_Sagrada(Scene):
    """Las cuevas profundas eran otra cosa: lugares especiales, casi sagrados. Ya llegaremos."""
    t0, t1, trans = 21.1, 27.4, "zoom"
    B = Pose(x=600, ground=920, scale=1.7)

    def jager(self, lt):
        return pose("shh" if lt > 4.8 else "mirar_lejos", self.B, expr="picaro" if lt > 4.8 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.cueva_interior(ctx, lt, 0.55, 1300, 420, 0.25)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LUGARES ESPECIALES", 1300, 760, win(lt, 2.3, 2.7), 64, GOLD, 8, -3)
        pop_text(ctx, "YA LLEGAREMOS…", 1300, 870, win(lt, 5.0, 5.3), 54, WHITE, 8, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.0, S.riser(1.2), 0.3), (2.3, S.pop(), 0.4), (5.0, S.pop(300, 600), 0.4)]


class H_Dinos(Scene):
    """Los dinosaurios se extinguieron hace 66 millones de años; el T. rex vivió más cerca de ti que del estegosaurio."""
    t0, t1, trans = 27.4, 46.0, "whip"
    B = Pose(x=240, ground=900, scale=1.5)

    def jager(self, lt):
        if lt < 6.1:
            return pose("senalar", self.B, expr="hablando"), ()
        if lt < 12.6:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("sorpresa", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.3)

    def mid(self, ctx, lt, jp):
        if lt < 6.1:
            u = ease_out(win(lt, 0.2, 0.8))
            V.trex(ctx, lerp(2200, 1300, u), 920, 1.0, lt, -1)
            if lt > 2.7:
                ctx.set_source_rgba(1, 1, 1, 0.6 * win(lt, 2.7, 3.4)); ctx.paint()
        elif lt < 12.6:
            self.timeline(ctx, lt - 6.1)
        else:
            V.mammoth(ctx, lerp(2300, 1350, ease_out(win(lt, 12.6, 13.6))), 920, 0.75, lt, -1, 0.5)
            V.bison(ctx, lerp(2400, 1750, ease_out(win(lt, 13.4, 14.4))), 940, 0.8, lt, -1, 0.5)

    def timeline(self, ctx, t):
        x0, x1, y = 760, 1800, 540
        ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        marks = ((x0, "ESTEGOSAURIO", "-150 M", lambda c: V.stego(c, 0, 0, 0.45)),
                 (x0 + (150 - 68) / 150 * (x1 - x0), "T. REX", "-68 M", lambda c: V.trex(c, 0, 0, 0.35, 0, -1)),
                 (x1, "TÚ", "HOY", None))
        for i, (x, name, when, f) in enumerate(marks):
            u = back(win(t, 0.3 + i * 1.2, 0.7 + i * 1.2))
            if u <= 0:
                continue
            ctx.arc(x, y, 18 * u, 0, 2 * math.pi); ctx.set_source_rgb(*RED if i < 2 else GOLD); ctx.fill()
            if f:
                ctx.save(); ctx.translate(x, y - 40); ctx.scale(u, u); f(ctx); ctx.restore()
            else:
                jp2 = pose("saludo", Pose(x=x, ground=y - 30, scale=0.7 * u))
                from jager import draw_jager
                draw_jager(ctx, jp2)
            text_center(ctx, name, x, y + 70, 40, INK, "Inter Display", outline=0, alpha=min(1, u))
            text_center(ctx, when, x, y + 120, 36, RED, "Inter Display", outline=0, alpha=min(1, u))
        u = win(t, 4.0, 4.6)
        if u > 0:
            xm = x0 + (150 - 68) / 150 * (x1 - x0)
            for a, b, col in ((x0, xm, (0.85, 0.3, 0.2)), (xm, x1, (0.2, 0.6, 0.3))):
                ctx.move_to(a + 20, y - 210); ctx.curve_to(a + 20, y - 260, b - 20, y - 260, b - 20, y - 210)
                ctx.set_source_rgba(*col, u); ctx.set_line_width(8); ctx.stroke()
            text_center(ctx, "82 M", (x0 + xm) / 2, y - 280, 44, (0.85, 0.3, 0.2), "Inter Display", outline=6, alpha=u)
            text_center(ctx, "66 M", (xm + x1) / 2, y - 280, 44, (0.2, 0.6, 0.3), "Inter Display", outline=6, alpha=u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SEGUNDO MITO: DINOSAURIOS", 1150, 150, win(lt, 0.0, 0.4) * (lt < 6.1), 64, GOLD, 8, -3)
        stamp(ctx, "-66 MILLONES", 1200, 330, win(lt, 2.7, 3.1) * (lt < 6.1), 90, RED, -6)
        pop_text(ctx, "MAMUT · BISONTE · OSO", 1250, 180, win(lt, 13.0, 13.4), 64, WHITE, 8, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.2, S.cat_growl(1.0), 0.5), (2.7, S.stamp_hit(), 0.7), (6.4, S.pop(), 0.4), (7.6, S.pop(), 0.4), (8.8, S.pop(), 0.4),
                (10.1, S.whoosh(0.5), 0.4), (12.6, S.boom(0.8), 0.5)]


class H_Sapiens(Scene):
    """Tú no gruñes: eres Homo sapiens. Mismo cuerpo, mismo idioma, mismo cerebro... bueno, no exactamente."""
    t0, t1, trans = 46.0, 55.85, "whip_left"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 7.4:
            return pose("senalarse" if lt > 3.7 else "stop", self.B, expr="chulo" if lt > 3.7 else "hablando"), ()
        return pose("pensando", self.B, expr="pensativo"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1700)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt > 3.9:
            for i, s in enumerate(("MISMO CUERPO", "MISMO IDIOMA", "MISMO CEREBRO")):
                u = win(lt, 4.1 + i * 1.0, 4.5 + i * 1.0)
                if u <= 0:
                    continue
                y = 360 + i * 120
                ok = not (i == 2 and lt > 7.4)
                check(ctx, 1000, y, 0.9, u, ok)
                text_center(ctx, s, 1360, y + 16, 54, WHITE, "Inter Display", outline=8, alpha=min(1, u))
        if lt > 7.6:
            u = back(win(lt, 7.6, 8.1))
            ctx.save(); ctx.translate(1500, 820); ctx.scale(u, u); V.brain(ctx, 0, 0, 0.7)
            text_center(ctx, "?", 120, -60, 120, GOLD, "Inter Display", outline=10); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TERCERO: NO GRUÑES", 1250, 160, win(lt, 0.0, 0.4), 70, GOLD, 10, -3)
        pop_text(ctx, "HOMO SAPIENS", 1250, 260, win(lt, 3.7, 4.1), 80, WHITE, 10, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.7, S.boom(0.6), 0.5)] + [(4.1 + i, S.pop(700 + 100 * i, 1400), 0.4) for i in range(3)] + \
            [(7.4, S.glitch_sfx(0.3), 0.4)]


# =============================================================================
# BLOQUE 2 · CEREBRO, DIENTES Y ESPERANZA DE VIDA (48.3 s)
# =============================================================================
class C_Cerebro(Scene):
    """Tu cerebro era algo más grande; ha encogido y no se sabe por qué. Más grande no es más listo... pero queda bonito."""
    t0, t1, trans = 0.0, 16.0, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 10.2:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 14.9:
            return pose("calma", self.B, expr="hablando"), ()
        return pose("chulo", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=5, show_meter=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 0.2, 0.6))
        shrink = lerp(1.0, 0.9, ease(win(lt, 3.8, 6.5)))
        if u > 0:
            ctx.save(); ctx.translate(1000, 480); ctx.scale(u, u); V.brain(ctx, 0, 0, 1.15); ctx.restore()
            text_center(ctx, "HACE 18.000 AÑOS", 1000, 700, 40, WHITE, "Inter Display", outline=6, alpha=min(1, u))
        u2 = back(win(lt, 3.8, 4.2))
        if u2 > 0:
            ctx.save(); ctx.translate(1550, 480); ctx.scale(u2, u2); V.brain(ctx, 0, 0, 1.15 * shrink); ctx.restore()
            text_center(ctx, "HOY", 1550, 700, 40, WHITE, "Inter Display", outline=6, alpha=min(1, u2))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿POR QUÉ?", 1280, 180, win(lt, 7.9, 8.3) * (lt < 10.2), 90, GOLD, 10, -3)
        pop_text(ctx, "MÁS GRANDE ≠ MÁS LISTO", 1280, 180, win(lt, 10.3, 10.7) * (lt < 14.9), 64, WHITE, 8, -3)
        pop_text(ctx, "PERO QUEDA BONITO", 1280, 180, win(lt, 15.0, 15.3), 70, GOLD, 10, -3)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.8, S.pop(500, 900), 0.4), (4.5, S.whoosh(0.8, False), 0.3), (7.9, S.boom(0.5), 0.4),
                (10.3, S.pop(), 0.4), (15.0, S.pop(900, 1600), 0.4)]


class C_Dientes(Scene):
    """Dientes: los cazadores tenían muchas menos caries que los primeros agricultores. Eso sí: dentista, cero."""
    t0, t1, trans = 16.0, 29.1, "whip"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.3:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        return pose("encogerse", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1750, huts=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        card(ctx, 1000, 460, win(lt, 0.4, 0.8), "CAZADOR", lambda c: V.tooth(c, 0, 0, 1.0), 360, 380, 44)
        card(ctx, 1500, 460, win(lt, 2.4, 2.8), "AGRICULTOR", lambda c: V.tooth(c, 0, 0, 1.0, True), 360, 380, 44)
        check(ctx, 1000, 240, 1.0, win(lt, 4.5, 4.9))
        check(ctx, 1500, 240, 1.0, win(lt, 5.5, 5.9), False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN AZÚCAR NI PAN BLANDO", 1250, 760, win(lt, 2.3, 2.7) * (lt < 9.3), 50, WHITE, 8, -3)
        stamp(ctx, "DENTISTA: 0", 1250, 780, win(lt, 10.6, 11.0), 90, RED, -6)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(0.4, S.pop(), 0.4), (2.4, S.pop(), 0.4), (4.5, S.clink(), 0.4), (5.5, S.glitch_sfx(0.2), 0.4), (10.6, S.stamp_hit(), 0.7)]


class C_Edad(Scene):
    """Mito: morían a los treinta. La media era baja por la mortalidad infantil; superada la infancia, 50 o 60 años."""
    t0, t1, trans = 29.1, 41.2, "glitch"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 4.1:
            return pose("stop", self.B, expr="chulo"), ()
        if lt < 10.4:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("encogerse", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=5, show_meter=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 4.1:
            card(ctx, 1250, 480, win(lt, 2.5, 2.9), "«MORÍAN A LOS 30»", None, 700, 160, 60)
            ban(ctx, 1250, 480, 200, win(lt, 3.3, 3.7))
            return
        x0, y0 = 800, 820
        ctx.move_to(x0, y0); ctx.line_to(1820, y0); ctx.set_source_rgb(*WHITE); ctx.set_line_width(6); ctx.stroke()
        for i in range(7):
            text_center(ctx, str(i * 10), x0 + i * 160, y0 + 50, 34, WHITE, "Inter Display", outline=0)
        u = win(lt, 4.3, 5.3)
        for k in range(int(10 * u)):                         # muchos bebés que no llegaban
            ctx.arc(x0 + 40 + (k % 5) * 28, y0 - 40 - (k // 5) * 40, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.8, 0.3, 0.3); ctx.fill()
        u2 = win(lt, 6.5, 7.8)
        for k in range(int(8 * u2)):
            ctx.arc(x0 + 800 + (k % 4) * 40, y0 - 40 - (k // 4) * 40, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.8, 0.45); ctx.fill()
        if lt > 4.6:
            ux = win(lt, 4.6, 5.4)
            ctx.move_to(x0 + 480, y0 - 260 * ux); ctx.line_to(x0 + 480, y0); ctx.set_source_rgb(*GOLD); ctx.set_line_width(6); ctx.stroke()
            text_center(ctx, "MEDIA ≈ 30", x0 + 480, y0 - 290, 44, GOLD, "Inter Display", outline=6, alpha=ux)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MUCHÍSIMOS NIÑOS", 1100, 300, win(lt, 4.8, 5.2) * (lt < 6.5), 54, (1, 0.6, 0.6), 8, -3)
        pop_text(ctx, "SUPERADA LA INFANCIA: 50-60", 1350, 300, win(lt, 6.6, 7.0), 54, (0.6, 1, 0.7), 8, -3)
        stamp(ctx, "EL PROBLEMA ERA LLEGAR", 1300, 180, win(lt, 10.4, 10.8), 70, RED, -5)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(2.5, S.pop(), 0.4), (3.3, S.stamp_hit(), 0.6), (4.3, S.tick(), 0.3), (6.5, S.pop(800, 1500), 0.4), (10.4, S.stamp_hit(), 0.6)]


class C_Peligros(Scene):
    """Cualquier cosa podía matarte: una infección, una caída, un mal invierno... o tu propio desayuno."""
    t0, t1, trans = 41.2, 48.35, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.5:
            return pose("miedo", self.B, expr="asustado"), ()
        return pose("sorpresa", self.B, expr="flipando"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.9)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((2.3, "INFECCIÓN"), (3.3, "CAÍDA"), (4.3, "MAL INVIERNO"))):
            card(ctx, 900 + i * 360, 360, win(lt, t, t + 0.3), s, None, 320, 120, 40, (1.0, 0.85, 0.80))
        if lt > 5.5:
            u = back(win(lt, 5.5, 6.0))
            ctx.save(); ctx.translate(1260, 700); ctx.scale(u, u); V.marrow_bone(ctx, 0, 0, 1.2, 0.2); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "…O TU DESAYUNO", 1260, 560, win(lt, 5.6, 6.0), 70, GOLD, 10, -3)
        hud(ctx, lt, "MAÑANA", 1.0, 0.9, 2.3, 4.8)

    def sfx(self):
        return [(t, S.stamp_hit(), 0.5) for t in (2.3, 3.3, 4.3)] + [(5.5, S.boom(0.6), 0.5)]


# =============================================================================
# BLOQUE 3 · DESAYUNO Y DIETA (53.2 s)
# =============================================================================
class D_Tuetano(Scene):
    """Desayuno: tuétano. Partes el hueso con una piedra: grasa pura. Para ellos, un manjar; para ti, un reto."""
    t0, t1, trans = 0.0, 12.1, "open"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.9:
            p = self.B.copy(expr="hablando")
            hit = abs(math.sin(lt * 6)) if 1.9 < lt < 3.5 else 0
            return reach(p, "r", (880, lerp(620, 520, hit))).copy(hand_r="puno"), ARM_R
        if lt < 10.5:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1700)

    def mid(self, ctx, lt, jp):
        V.stone(ctx, 1000, 760, 2.4)
        V.marrow_bone(ctx, 1000, 650, 1.1, 0, ease_out(win(lt, 3.2, 3.6)))
        if lt > 8.8:
            tribe(ctx, lt, [1450], 900, 1.6, "estrella", "celebrar")

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        if lt < 4.9:
            jj = world_joints(jp)
            V.stone(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.7)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DESAYUNO: TUÉTANO", 1250, 160, win(lt, 0.0, 0.4), 80, GOLD, 10, -3)
        pop_text(ctx, "GRASA PURA", 1250, 290, win(lt, 5.2, 5.6) * (lt < 8.8), 70, WHITE, 8, -3)
        pop_text(ctx, "¡MANJAR!", 1450, 330, win(lt, 8.9, 9.2), 80, GOLD, 10, 4)
        pop_text(ctx, "UN RETO", 600, 330, win(lt, 10.6, 10.9), 80, RED, 10, -4)
        hud(ctx, lt, "MAÑANA", 0.9)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(1.9 + i * 0.52, S.clink(900, 0.15), 0.4) for i in range(3)] + \
            [(3.2, S.stamp_hit(), 0.6), (8.9, S.pop(900, 1600), 0.4), (10.6, S.glitch_sfx(0.2), 0.4)]


class D_Menu(Scene):
    """No solo carne: pescado, marisco, frutos secos, raíces, setas... e insectos. Y harina de avena hace 32.000 años."""
    t0, t1, trans = 12.1, 29.2, "whip"
    B = Pose(x=300, ground=900, scale=1.6)
    ITEMS = ((0.0, "CARNE", lambda c: V.marrow_bone(c, 0, 0, 0.4)), (1.6, "PESCADO", lambda c: V.fish(c, 0, 0, 1.0)),
             (2.4, "MARISCO", lambda c: V.shell(c, 0, 0, 0.9)), (3.3, "FRUTOS SECOS", None),
             (4.4, "RAÍCES", None), (5.2, "SETAS", lambda c: V.mushroom(c, 0, 40, 1.2)), (6.4, "INSECTOS", None))

    def jager(self, lt):
        if lt < 6.4:
            return pose("contar", self.B, expr="hablando"), ()
        if lt < 7.6:
            return pose("facepalm", self.B, expr="asco"), ()
        return pose("presentar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1800, huts=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 7.6:
            for i, (t, s, f) in enumerate(self.ITEMS):
                x, y = 760 + (i % 4) * 300, 330 + (i // 4) * 300
                if s == "INSECTOS":
                    def f(c, lt=lt):
                        for k in range(3):
                            V.bug(c, -50 + k * 50, (k % 2) * 20, 1.2, lt + k)
                card(ctx, x, y, win(lt, t, t + 0.3), s, f, 260, 230, 32)
        else:
            u = back(win(lt, 7.7, 8.2))
            ctx.save(); ctx.translate(1250, 560); ctx.scale(u, u); V.oats(ctx, 0, 0, 1.8); ctx.restore()

    def ui(self, ctx, lt, jp):
        if lt > 7.6:
            pop_text(ctx, "ITALIA · HACE 32.000 AÑOS", 1250, 160, win(lt, 7.8, 8.2), 60, WHITE, 8, -3)
            pop_text(ctx, "HARINA DE AVENA", 1250, 280, win(lt, 10.0, 10.4), 80, GOLD, 10, -3)
            stamp(ctx, "ANTES DE LA AGRICULTURA", 1250, 840, win(lt, 13.8, 14.2), 64, RED, -5)
        hud(ctx, lt, "MAÑANA", 0.9)

    def sfx(self):
        return [(t, S.pop(500 + i * 80, 1300), 0.4) for i, (t, _, _) in enumerate(self.ITEMS)] + \
            [(6.4, S.glitch_sfx(0.2), 0.4), (7.7, S.boom(0.6), 0.5), (13.8, S.stamp_hit(), 0.6)]


class D_Paleo(Scene):
    """La «dieta paleo» que venden hoy no se parece mucho: comían lo que había, cuando lo había."""
    t0, t1, trans = 29.2, 36.0, "glitch"
    B = Pose(x=400, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("stop" if lt < 4.0 else "encogerse", self.B, expr="chulo" if lt < 4.0 else "hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=5, show_meter=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 0.2, 0.6))
        if u > 0:
            ctx.save(); ctx.translate(1250, 500); ctx.scale(u, u); ctx.rotate(-0.06)
            rounded(ctx, -220, -280, 440, 560, 30); ctx.set_source_rgb(0.30, 0.75, 0.45); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            text_center(ctx, "DIETA", 0, -160, 70, WHITE, "Inter Display", outline=6)
            text_center(ctx, "PALEO™", 0, -70, 90, GOLD, "Inter Display", outline=8)
            text_center(ctx, "49,99 €", 0, 200, 60, WHITE, "Inter Display", outline=6)
            ctx.restore()
        ban(ctx, 1250, 500, 300, win(lt, 4.0, 4.4))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LO QUE HABÍA, CUANDO LO HABÍA", 1250, 950, win(lt, 5.6, 6.0), 54, WHITE, 8, -3)
        hud(ctx, lt, "MAÑANA", 0.9)

    def sfx(self):
        return [(0.2, S.coins(4), 0.4), (4.0, S.stamp_hit(), 0.7), (5.6, S.pop(), 0.4)]


class D_Horas(Scene):
    """Según estudios de cazadores actuales, dedican a la comida menos horas que un oficinista a su trabajo. Pero hoy toca cazar."""
    t0, t1, trans = 36.0, 53.25, "whip"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.1:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        if lt < 15.6:
            return pose("dormido" if lt > 14.6 else "chulo", self.B, expr="dormido" if lt > 14.6 else "feliz"), ()
        return pose("biceps", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1800, huts=False) if lt < 15.6 else V.tundra(ctx, lt, 0.4)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 9.1:
            rows = (("OFICINISTA", 1.0, (0.55, 0.60, 0.70)), ("CAZADOR", 0.6, (0.80, 0.55, 0.30)))
            for i, (s, frac, col) in enumerate(rows):
                u = win(lt, 2.0 + i * 1.5, 3.2 + i * 1.5)
                y = 420 + i * 200
                text_center(ctx, s, 960, y - 40, 44, WHITE, "Inter Display", outline=6, alpha=min(1, u * 3))
                rounded(ctx, 820, y, 900 * frac * ease(u) + 1, 90, 20); ctx.set_source_rgb(*col); ctx.fill()
        elif lt < 15.6:
            for i, (t, s) in enumerate(((13.2, "HABLAR"), (14.0, "FABRICAR"), (14.8, "DESCANSAR"))):
                card(ctx, 900 + i * 340, 420, win(lt, t, t + 0.3), s, None, 300, 120, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HORAS PARA CONSEGUIR COMIDA", 1250, 180, win(lt, 1.8, 2.2) * (lt < 9.1), 54, GOLD, 8, -3)
        text_center(ctx, "según estudios de pueblos cazadores actuales", 1250, 860, 32, WHITE, "Inter Display", outline=4,
                    alpha=win(lt, 2.0, 2.5) * (lt < 9.1))
        pop_text(ctx, "EL RESTO DEL TIEMPO…", 1250, 220, win(lt, 9.2, 9.6) * (lt < 15.6), 64, WHITE, 8, -3)
        stamp(ctx, "HOY TOCA CAZAR", 1250, 400, win(lt, 15.7, 16.1), 110, RED, -6)
        hud(ctx, lt, "MAÑANA", 0.9)

    def sfx(self):
        return [(2.0, S.riser(1.2), 0.3), (3.5, S.riser(1.0), 0.3), (9.2, S.pop(), 0.4)] + \
            [(t, S.pop(), 0.4) for t in (13.2, 14.0, 14.8)] + [(15.7, S.boom(1.0), 0.8)]


# =============================================================================
# BLOQUE 4 · LA CAZA (52.0 s)
# =============================================================================
class E_NoMamut(Scene):
    """Nada de diez tipos contra un mamut: renos, ciervos, caballos y cabras. El mamut era peligroso."""
    t0, t1, trans = 0.0, 11.9, "open"
    B = Pose(x=320, ground=920, scale=1.6)

    def jager(self, lt):
        if lt < 3.4:
            return pose("stop", self.B, expr="chulo"), ()
        if lt < 8.6:
            return pose("presentar", self.B, expr="hablando"), ()
        return pose("miedo", self.B.copy(x=320 + 5 * math.sin(lt * 40)), expr="asustado"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.3)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 10 * win(lt, 8.6, 8.8) * (1 - win(lt, 9.6, 10.2)))

    def mid(self, ctx, lt, jp):
        if lt < 3.4:
            V.mammoth(ctx, 1350, 940, 0.9, lt, -1)
            tribe(ctx, lt, [800, 920, 1040], 940, 1.0, "gritando", "celebrar", 1)
            ban(ctx, 1150, 520, 330, win(lt, 1.6, 2.0))
        elif lt < 8.6:
            anim = ((3.4, lambda: V.reindeer(ctx, 820, 930, 0.8, lt, -1, 0.3)),
                    (4.4, lambda: V.reindeer(ctx, 1160, 930, 0.9, lt, -1, 0.3, (0.55, 0.38, 0.25))),
                    (5.5, lambda: V.horse(ctx, 1480, 930, 0.8, lt, -1, 0.3)),
                    (6.7, lambda: V.reindeer(ctx, 1780, 930, 0.6, lt, -1, 0.3, (0.75, 0.72, 0.68))))
            for t, f in anim:
                if lt > t:
                    f()
            for i, (t, s) in enumerate(((3.4, "RENOS"), (4.4, "CIERVOS"), (5.5, "CABALLOS"), (6.7, "CABRAS"))):
                pop_text(ctx, s, 820 + i * 320, 560, win(lt, t, t + 0.3), 44, WHITE, 8, -3)
        else:
            V.mammoth(ctx, lerp(1700, 1250, ease_out(win(lt, 8.6, 9.4))), 940, 1.0, lt, -1, 0.6, 1.0)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "ASÍ NO", 1150, 870, win(lt, 1.6, 2.0) * (lt < 3.4), 100, RED, -6)
        pop_text(ctx, "PELIGROSO", 1250, 200, win(lt, 8.7, 9.0), 100, RED, 12, -4)
        hud(ctx, lt, "MEDIODÍA", 0.9, 0.8, 8.7, 9.5)

    def sfx(self):
        return [(1.6, S.stamp_hit(), 0.7)] + [(t, S.pop(), 0.4) for t in (3.4, 4.4, 5.5, 6.7)] + \
            [(8.6, S.boom(1.2), 0.9), (8.8, S.cat_growl(1.0), 0.5)]


class E_Propulsor(Scene):
    """El invento estrella: el propulsor. Multiplica la fuerza del brazo y ataca desde lejos. Tecnología punta."""
    t0, t1, trans = 11.9, 25.1, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="chulo" if lt < 3.6 else "gritando")
        if lt < 3.6 or lt > 6.5:
            return reach(p, "r", (620, 560)), ARM_R
        u = ease(win(lt, 3.7, 4.2))
        a = lerp(-2.4, 0.3, u)
        hx, hy = 420 + 200 * math.cos(a) * 0.9, 560 - 40 + 200 * math.sin(a) * 0.6
        return reach(p, "r", (hx, hy)), ARM_R

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.2)
        V.reindeer(ctx, 1750, 900, 0.6, lt, -1)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        jj = world_joints(jp)
        hx, hy = jj["hand_r"]
        thrown = lt > 4.1
        V.atlatl(ctx, hx - 10, hy, -0.05 if not (3.6 < lt < 6.5) else -0.6 + ease(win(lt, 3.7, 4.2)) * 0.6, 0.9, not thrown)
        if thrown and lt < 6.5:
            u = ease_out(win(lt, 4.1, 5.0))
            x = lerp(hx + 100, 1690, u)
            y = lerp(hy - 20, 800, u) - 260 * math.sin(math.pi * u)
            V.dart(ctx, x, y, -0.4 + 0.8 * u, 0.9)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PROPULSOR", 1200, 160, win(lt, 2.4, 2.8), 100, GOLD, 12, -4)
        pop_text(ctx, "FUERZA ×", 1200, 300, win(lt, 4.2, 4.6) * (lt < 9.8), 70, WHITE, 8, -3)
        pop_text(ctx, "DESDE LEJOS", 1200, 400, win(lt, 6.6, 7.0) * (lt < 9.8), 70, WHITE, 8, -3)
        stamp(ctx, "TECNOLOGÍA PUNTA", 1200, 330, win(lt, 9.9, 10.3), 90, RED, -6)
        text_center(ctx, "(hace 18.000 años)", 1200, 440, 44, WHITE, "Inter Display", outline=6, alpha=win(lt, 10.6, 11.0))
        hud(ctx, lt, "MEDIODÍA", 0.8)

    def sfx(self):
        return [(2.4, S.pop(), 0.4), (3.7, S.whoosh(0.5), 0.6), (5.0, S.stamp_hit(), 0.4), (9.9, S.stamp_hit(), 0.7)]


class E_Grupo(Scene):
    """En grupo, con trampas, emboscadas y barrancos. Todo el grupo participaba: rastrear, ojear, despiezar, transportar."""
    t0, t1, trans = 25.1, 36.3, "zoom"
    B = Pose(x=360, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 7.7 else "contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.2)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        tribe(ctx, lt, [700, 860, 1020], 900, 1.25, "feliz", None, 1)
        if lt < 4.9:
            for i, (t, s) in enumerate(((1.0, "TRAMPAS"), (2.0, "EMBOSCADAS"), (3.2, "BARRANCOS"))):
                card(ctx, 1250 + i * 230, 360, win(lt, t, t + 0.3), s, None, 220, 110, 30)
        else:
            for i, (t, s) in enumerate(((7.7, "RASTREAR"), (8.5, "OJEAR"), (9.3, "DESPIEZAR"), (10.1, "TRANSPORTAR"))):
                card(ctx, 1450, 230 + i * 130, win(lt, t, t + 0.3), s, None, 380, 100, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TODO EL GRUPO", 1200, 140, win(lt, 4.9, 5.3) * (lt < 7.7), 90, GOLD, 10, -3)
        hud(ctx, lt, "MEDIODÍA", 0.8)

    def sfx(self):
        return [(t, S.pop(), 0.4) for t in (1.0, 2.0, 3.2, 7.7, 8.5, 9.3, 10.1)] + [(4.9, S.boom(0.6), 0.5)]


class E_Porra(Scene):
    """¿Arrastrar a las mujeres del pelo con una porra? Caricatura de cómic, sin pruebas. Sin el grupo no sobrevivías."""
    t0, t1, trans = 36.3, 47.7, "glitch"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 6.5:
            return pose("facepalm" if lt < 2.9 else "stop", self.B, expr="aburrido" if lt < 2.9 else "chulo"), ()
        return pose("celebrar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        if lt < 6.5:
            F.plato(ctx, lt, number=5, show_meter=False)
        else:
            V.refugio(ctx, lt, fire_x=1300)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.5:
            u = back(win(lt, 0.1, 0.5))
            ctx.save(); ctx.translate(1250, 520); ctx.scale(u, u); ctx.rotate(-0.03)
            rounded(ctx, -420, -330, 840, 660, 12); ctx.set_source_rgb(1.0, 0.95, 0.70); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
            for k in range(30):
                ctx.arc(-400 + (k % 10) * 90, -300 + (k // 10) * 300, 10, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.5, 0.4, 0.4); ctx.fill()
            V.caveman(ctx, -80, 280, lt, 1.3, 1, "enfadado", None, V.FUR_D, beard=(0.2, 0.15, 0.1))
            V.club(ctx, 0, -40, -0.9, 1.2)
            text_center(ctx, "¡UGH!", 200, -200, 90, RED, "Inter Display", outline=10)
            ctx.restore()
        else:
            tribe(ctx, lt, [900, 1080, 1500, 1680], 900, 1.4, "feliz", "celebrar", -1)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "CARICATURA", 1250, 200, win(lt, 2.9, 3.3) * (lt < 6.5), 90, RED, -7)
        stamp(ctx, "0 PRUEBAS", 1250, 860, win(lt, 4.6, 5.0) * (lt < 6.5), 90, RED, 5)
        pop_text(ctx, "COLABORAR", 1300, 220, win(lt, 6.6, 7.0), 100, GOLD, 12, -4)
        pop_text(ctx, "SIN GRUPO, NO SOBREVIVÍAS", 1300, 360, win(lt, 9.1, 9.5), 60, WHITE, 8, -3)
        hud(ctx, lt, "MEDIODÍA", 0.8)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.9, S.stamp_hit(), 0.7), (4.6, S.stamp_hit(), 0.7), (6.6, S.boom(0.6), 0.5)]


class E_Vecinos(Scene):
    """Y hablando de grupos... hay unos vecinos de los que tienes que saber algo."""
    t0, t1, trans = 47.7, 52.0, "flash"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("mirar_lejos", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.4, 0.5)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        u = ease_out(win(lt, 1.0, 2.2))
        ctx.push_group()
        V.caveman(ctx, 1450, lerp(1250, 900, u), lt, 1.7, -1, "neutral", neander=True, hair=(0.7, 0.35, 0.15))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35 + 0.4 * u)
        V.stone(ctx, 1450, 940, 4.5)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿VECINOS?", 1300, 220, win(lt, 1.5, 1.9), 110, GOLD, 12, -4)
        hud(ctx, lt, "MEDIODÍA", 0.8)
        if lt > 3.8:
            ctx.set_source_rgba(0, 0, 0, win(lt, 3.8, 4.3)); ctx.paint()

    def sfx(self):
        return [(0.5, S.riser(1.2), 0.4), (1.5, S.boom(0.8), 0.6)]


# =============================================================================
# BLOQUE 5 · NEANDERTALES (50.0 s)
# =============================================================================
class F_Neander(Scene):
    """Neandertales: ya extinguidos hace unos 40.000 años, pero compartieron Europa con nosotros. Y se mezclaron."""
    t0, t1, trans = 0.0, 12.1, "open"
    B = Pose(x=700, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 6.4:
            return pose("presentar", self.B, expr="hablando"), ()
        return pose("enamorado" if lt > 10.8 else "saludo", self.B, expr="enamorado" if lt > 10.8 else "feliz"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.3)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        a = 1.0 if lt < 1.6 or lt > 6.4 else 0.4
        ctx.push_group()
        V.caveman(ctx, 1250, 900, lt, 1.7, -1, "feliz" if lt > 6.4 else "neutral", "saludo" if lt > 6.4 else None, V.FUR_D,
                  (0.7, 0.35, 0.15), beard=(0.7, 0.35, 0.15), neander=True)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        if lt > 10.8:
            u = back(win(lt, 10.8, 11.2))
            ctx.save(); ctx.translate(980, 380 - 30 * math.sin(lt * 3)); ctx.scale(u, u)
            ctx.move_to(0, 30); ctx.curve_to(-60, -20, -30, -70, 0, -35); ctx.curve_to(30, -70, 60, -20, 0, 30)
            ctx.set_source_rgb(0.95, 0.3, 0.4); ctx.fill(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NEANDERTALES", 1250, 150, win(lt, 0.0, 0.4), 100, GOLD, 12, -4)
        stamp(ctx, "EXTINGUIDOS HACE ~40.000 AÑOS", 1250, 300, win(lt, 4.0, 4.4) * (lt < 6.4), 54, RED, -5)
        pop_text(ctx, "COMPARTIERON EUROPA", 1250, 300, win(lt, 6.5, 6.9) * (lt < 10.8), 64, WHITE, 8, -3)
        pop_text(ctx, "SE MEZCLARON", 1250, 300, win(lt, 10.8, 11.1), 80, (1, 0.6, 0.7), 10, -3)
        hud(ctx, lt, "MEDIODÍA", 0.8)

    def sfx(self):
        return [(0.0, S.boom(0.7), 0.6), (4.0, S.stamp_hit(), 0.6), (6.5, S.pop(), 0.4), (10.8, S.pop(900, 1700), 0.5)]


class F_ADN(Scene):
    """Fuera de África, entre un 1 y un 2 % de tu ADN es neandertal. Llevas un neandertal dentro."""
    t0, t1, trans = 12.1, 21.6, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar_uno" if lt < 6.5 else "flipando", self.B, expr="hablando" if lt < 6.5 else "flipando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=5, show_meter=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        if lt > 6.5:
            jj = world_joints(jp)
            ctx.save(); ctx.translate(jj["neck"][0], jj["neck"][1] + 140); ctx.scale(0.3, 0.3)
            V.caveman(ctx, 0, 300, lt, 1.5, 1, "feliz", "saludo", V.FUR_D, (0.7, 0.35, 0.15), neander=True)
            ctx.restore()

    def mid(self, ctx, lt, jp):
        V.dna(ctx, 1300, 520, 620, win(lt, 0.2, 1.6), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1-2 %", 1650, 450, win(lt, 2.6, 3.0), 140, RED, 14, -4)
        pop_text(ctx, "NEANDERTAL", 1650, 580, win(lt, 3.0, 3.4), 60, WHITE, 8, -3)
        pop_text(ctx, "LLEVAS UNO DENTRO", 1250, 950, win(lt, 6.6, 7.0), 70, GOLD, 10, -3)
        hud(ctx, lt, "MEDIODÍA", 0.8)

    def sfx(self):
        return [(0.2, S.riser(1.4), 0.3), (2.6, S.boom(0.7), 0.6), (6.6, S.pop(900, 1600), 0.5)]


class F_Listos(Scene):
    """No eran brutos: pegamento de brea de abedul, palillos para los dientes y cuidaban de sus heridos (Irak)."""
    t0, t1, trans = 21.6, 41.3, "whip"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        if lt < 9.7:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("presentar", self.B, expr="sonrisa" if lt > 17.4 else "hablando"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1750, huts=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 9.7:
            card(ctx, 950, 440, win(lt, 1.3, 1.7), "PEGAMENTO DE ABEDUL", lambda c: V.glue_pot(c, 0, 0, 1.4, lt), 520, 330, 38)

            def pick(c):
                V.tooth(c, 0, 0, 0.9)
                c.move_to(-40, -40); c.line_to(60, -120); c.set_source_rgb(0.6, 0.45, 0.28); c.set_line_width(8); c.stroke()
            card(ctx, 1550, 440, win(lt, 5.7, 6.1), "PALILLOS", pick, 420, 330, 40)
        else:
            V.caveman(ctx, 1100, 900, lt, 1.5, 1, "triste", None, V.FUR_D, (0.7, 0.35, 0.15), beard=(0.7, 0.35, 0.15), neander=True)
            v3.bandage(ctx, 1160, 650, 0.8, 60)
            v3.bandage(ctx, 1085, 448, 0.6, -15)
            if lt > 17.4:
                V.caveman(ctx, 1400, 900, lt, 1.5, -1, "feliz", "presentar", V.FUR, (0.7, 0.35, 0.15), neander=True)
                V.marrow_bone(ctx, 1290, 640, 0.35, 0.3)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "NO ERAN BRUTOS", 1250, 170, win(lt, 0.0, 0.4) * (lt < 9.7), 80, RED, -5)
        pop_text(ctx, "CUIDABAN DE SUS HERIDOS", 1250, 170, win(lt, 9.8, 10.2), 64, GOLD, 8, -3)
        pop_text(ctx, "IRAK", 1700, 300, win(lt, 11.4, 11.8), 70, WHITE, 8, -3)
        for i, s in enumerate(("BRAZO INÚTIL", "OJO DAÑADO", "SORDERA")):
            pop_text(ctx, s, 1700, 420 + i * 80, win(lt, 13.0 + i * 1.3, 13.3 + i * 1.3) * (lt < 17.4), 44, (1, 0.7, 0.7), 6, -3)
        pop_text(ctx, "ALGUIEN LO PROTEGIÓ", 1250, 300, win(lt, 17.5, 17.9), 60, WHITE, 8, -3)
        hud(ctx, lt, "MEDIODÍA", 0.8)

    def sfx(self):
        return [(0.0, S.stamp_hit(), 0.6), (1.3, S.pop(), 0.4), (5.7, S.pop(), 0.4), (9.8, S.boom(0.5), 0.4)] + \
            [(13.0 + i * 1.3, S.pop(400, 800), 0.3) for i in range(3)] + [(17.5, S.pop(900, 1600), 0.4)]


class F_Cumplido(Scene):
    """Llamar «neandertal» a alguien igual es un cumplido. Volvamos a tu grupo: hoy toca trabajo manual."""
    t0, t1, trans = 41.3, 50.05, "glitch"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.6:
            return pose("senalar", self.B, expr="picaro"), ()
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=5, show_meter=False) if lt < 5.6 else V.refugio(ctx, lt, fire_x=1300)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 5.6:
            card(ctx, 1300, 420, win(lt, 0.3, 0.7), "«¡NEANDERTAL!»", None, 640, 150, 60, (1.0, 0.85, 0.8))
            if lt > 3.7:
                card(ctx, 1300, 650, win(lt, 3.7, 4.1), "= CUMPLIDO", None, 520, 150, 60, (0.85, 1.0, 0.85))
        else:
            tribe(ctx, lt, [1150, 1500], 900, 1.5, "feliz", "saludo", -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HOY: TRABAJO MANUAL", 1250, 200, win(lt, 7.0, 7.4), 70, GOLD, 10, -3)
        hud(ctx, lt, "TARDE", 0.8)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (3.7, S.pop(900, 1600), 0.5), (5.6, S.whoosh(0.5), 0.4), (7.0, S.pop(), 0.4)]


# =============================================================================
# BLOQUE 6 · ROPA, ADORNOS Y EL PRIMER PERRO (51.1 s)
# =============================================================================
class G_Ropa(Scene):
    """Frío brutal: agujas de hueso con ojo, tendones, pieles a medida. Nada de taparrabos: eso es de las películas."""
    t0, t1, trans = 0.0, 16.9, "open"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 3.6:
            return pose("miedo", self.B.copy(x=360 + 5 * math.sin(lt * 45)), expr="asustado"), ()
        if lt < 12.8:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("facepalm" if lt < 15 else "stop", self.B, expr="aburrido" if lt < 15 else "chulo"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 1.0)
        V._snowfall(ctx, lt, 80, 0.9)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if 3.6 < lt < 12.8:
            u = back(win(lt, 3.7, 4.1))
            ctx.save(); ctx.translate(1150, 420); ctx.scale(u * 1.8, u * 1.8); V.bone_needle(ctx, 0, 0, 1.0); ctx.restore()
            for i, (t, s) in enumerate(((7.8, "TENDONES"), (9.7, "PIELES A MEDIDA"), (10.6, "CAPUCHAS"), (11.6, "BOTAS FORRADAS"))):
                card(ctx, 900 + (i % 2) * 520, 680 + (i // 2) * 130, win(lt, t, t + 0.3), s, None, 460, 100, 36)
        elif lt >= 12.8:
            V.caveman(ctx, 1300, 900, lt, 1.6, -1, "llorando", None, (0.6, 0.45, 0.3))
            V._snowfall(ctx, lt + 3, 30, 1.0)
            ban(ctx, 1300, 560, 260, win(lt, 14.4, 14.8))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FRÍO BRUTAL", 1250, 200, win(lt, 1.0, 1.4) * (lt < 3.6), 100, (0.7, 0.9, 1.0), 12, -4)
        pop_text(ctx, "AGUJA DE HUESO", 1250, 190, win(lt, 4.0, 4.4) * (lt < 12.8), 80, GOLD, 10, -3)
        pop_text(ctx, "¿TAPARRABOS?", 1300, 190, win(lt, 12.9, 13.3), 90, WHITE, 10, -3)
        stamp(ctx, "COSA DE PELÍCULAS", 1300, 330, win(lt, 15.1, 15.5), 64, RED, -5)
        hud(ctx, lt, "TARDE", 0.8, 0.75, 0.5, 2.0)

    def sfx(self):
        return [(1.0, S.whoosh(0.8), 0.4), (3.7, S.clink(), 0.5)] + [(t, S.pop(), 0.4) for t in (7.8, 9.7, 10.6, 11.6)] + \
            [(12.9, S.pop(), 0.4), (14.4, S.stamp_hit(), 0.6), (15.1, S.stamp_hit(), 0.6)]


class G_Adornos(Scene):
    """Collares de conchas, dientes y marfil. Conchas del Mediterráneo a cientos de km: intercambio, comercio sin dinero."""
    t0, t1, trans = 16.9, 32.3, "whip"
    B = Pose(x=340, ground=900, scale=1.6)

    def jager(self, lt):
        if lt < 6.5:
            return pose("senalarse", self.B, expr="estrella"), ()
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1800, huts=False) if lt < 6.5 else F.plato(ctx, lt, number=5, show_meter=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        jj = world_joints(jp)
        nx, ny = jj["neck"]
        for i in range(7):
            a = math.pi * (0.15 + 0.7 * i / 6)
            V.shell(ctx, nx + math.cos(a) * 50, ny + 30 + math.sin(a) * 30, 0.22) if i % 2 else V.tooth(ctx, nx + math.cos(a) * 50, ny + 30 + math.sin(a) * 30, 0.15)

    def mid(self, ctx, lt, jp):
        if lt < 6.5:
            for i, (t, s, f) in enumerate(((1.4, "CONCHAS", lambda c: V.shell(c, 0, 0, 1.2)), (2.6, "DIENTES", lambda c: V.tooth(c, 0, 0, 0.8)),
                                           (3.8, "MARFIL", lambda c: V.flute(c, 0, 0, 0.6)))):
                card(ctx, 900 + i * 360, 450, win(lt, t, t + 0.3), s, f, 320, 260, 40)
        else:
            u = ease(win(lt, 6.6, 9.5))
            ctx.move_to(1700, 800); ctx.curve_to(1500, 300, 1100, 250, 900, 400)
            ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
            px = (1 - u) ** 3 * 1700 + 3 * (1 - u) ** 2 * u * 1500 + 3 * (1 - u) * u ** 2 * 1100 + u ** 3 * 900
            py = (1 - u) ** 3 * 800 + 3 * (1 - u) ** 2 * u * 300 + 3 * (1 - u) * u ** 2 * 250 + u ** 3 * 400
            V.shell(ctx, px, py, 1.2)
            if lt > 10.4:
                tribe(ctx, lt, [1050], 980, 1.1, "feliz", "presentar", 1)
                tribe(ctx, lt, [1550], 980, 1.1, "feliz", "presentar", -1)
                for k in range(2):
                    uu = (lt * 0.8 + k * 0.5) % 1
                    V.shell(ctx, lerp(1150, 1450, uu if k else 1 - uu), 700 - 60 * math.sin(math.pi * uu), 0.5)
            text_center(ctx, "MEDITERRÁNEO", 1720, 870, 44, (0.5, 0.8, 1.0), "Inter Display", outline=6)
            text_center(ctx, "INTERIOR", 900, 480, 44, (0.9, 0.8, 0.5), "Inter Display", outline=6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "A CIENTOS DE KM", 1250, 160, win(lt, 7.5, 7.9) * (lt < 10.4), 70, GOLD, 10, -3)
        pop_text(ctx, "COMERCIO SIN DINERO", 1300, 160, win(lt, 13.0, 13.4), 70, GOLD, 10, -3)
        hud(ctx, lt, "TARDE", 0.75)

    def sfx(self):
        return [(t, S.pop(), 0.4) for t in (1.4, 2.6, 3.8)] + [(6.6, S.whoosh(1.2), 0.4), (10.4, S.coins(3), 0.4), (13.0, S.pop(), 0.4)]


class G_Lobo(Scene):
    """Un lobo que no se va: sobras a cambio de compañía y vigilancia. Así empezó la historia del perro."""
    t0, t1, trans = 32.3, 47.0, "zoom"
    B = Pose(x=640, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.8:
            p = self.B.copy(expr="feliz" if lt > 3.6 else "sorprendido")
            if lt > 9.0 or lt < 3.6:
                return pose("presentar", self.B, expr=p.expr), ()
            return reach(p, "r", (900, 740)).copy(hand_r="abierta"), ARM_R
        return pose("enamorado", self.B, expr="enamorado"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=300, huts=True)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        if 3.6 < lt < 9.8:
            V.marrow_bone(ctx, 900, 740, 0.25, 0.2)

    def mid(self, ctx, lt, jp):
        x = lerp(2200, 1150, ease_out(win(lt, 0.5, 3.4)))
        V.wolf(ctx, x, 920, 1.1, lt, -1, 0.6 * (lt < 3.4), 0.3 if lt < 12.3 else 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN LOBO QUE NO SE VA", 1250, 170, win(lt, 3.6, 4.0) * (lt < 9.8), 70, WHITE, 8, -3)
        pop_text(ctx, "SOBRAS ⇄ COMPAÑÍA", 1250, 170, win(lt, 9.8, 10.2) * (lt < 12.4), 70, GOLD, 8, -3)
        stamp(ctx, "EL PRIMER PERRO", 1300, 260, win(lt, 12.4, 12.8), 90, RED, -6)
        hud(ctx, lt, "TARDE", 0.75)

    def sfx(self):
        return [(0.5, S.whoosh(0.8), 0.3), (3.6, S.pop(), 0.4), (9.8, S.pop(), 0.4), (12.4, S.stamp_hit(), 0.7)]


class G_Lampara(Scene):
    """Y ahora, coge una lámpara. Vamos a entrar donde nadie vive."""
    t0, t1, trans = 47.0, 51.15, "whip"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="picaro")
        return reach(p, "r", (900, 560)), ARM_R

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1500, huts=False)

    def cam(self, lt):
        u = ease(win(lt, 1.8, 4.1))
        return lerp(960, 230, u), lerp(540, 660, u), lerp(1.0, 2.6, u), (0, 0)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        jj = world_joints(jp)
        V.stone_lamp(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1] - 10, 0.7, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DONDE NADIE VIVE…", 1250, 960, win(lt, 1.9, 2.3) * (lt < 3.4), 70, GOLD, 10, -3)
        hud(ctx, lt, "TARDE", 0.75)
        if lt > 3.5:
            ctx.set_source_rgba(0, 0, 0, win(lt, 3.5, 4.1)); ctx.paint()

    def sfx(self):
        return [(0.2, S.pop(300, 600), 0.4), (1.8, S.riser(2.0), 0.4)]


# =============================================================================
# BLOQUE 7 · ALTAMIRA (55.1 s)
# =============================================================================
class K_Oscuridad(Scene):
    """Oscuridad total. Lámpara de piedra con grasa y mecha. La luz tiembla... y aparecen los bisontes."""
    t0, t1, trans = 0.0, 10.97, "open"
    B = Pose(x=560, ground=930, scale=1.6)

    def jager(self, lt):
        p = self.B.copy(expr="asustado" if lt < 8.1 else "sorprendido")
        return reach(p, "r", (780, 640)), ARM_R

    def bg(self, ctx, lt):
        light = 0 if lt < 2.9 else min(1, 0.4 + 0.6 * win(lt, 2.9, 3.6))
        V.cueva_interior(ctx, lt, light * (0.55 if lt < 8.1 else lerp(0.55, 0.9, win(lt, 8.1, 9.5))), 800, 600, win(lt, 8.1, 10.0) * 0.4)

    def front(self, ctx, lt, jp):
        if lt > 2.9:
            cape(ctx, jp)
            jj = world_joints(jp)
            V.stone_lamp(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1] - 10, 0.7, lt)
        else:
            ctx.set_source_rgba(0, 0, 0, 0.92); ctx.paint()
            for dx in (-14, 14):
                ctx.arc(560 + dx, 560, 8, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GRASA + MECHA", 1300, 200, win(lt, 4.0, 4.4) * (lt < 8.1), 64, GOLD, 8, -3)
        hud(ctx, lt, "TARDE", 0.75)

    def sfx(self):
        return [(0.0, S.drone(3.0, 45), 0.3), (2.9, S.whoosh(0.4), 0.5), (8.1, S.riser(1.5), 0.4)]


class K_Altamira(Scene):
    """Altamira: carbón y ocre, aprovechando los bultos de la roca. Con la luz moviéndose parecen vivos. La Capilla Sixtina."""
    t0, t1, trans = 10.97, 24.4, "flash"
    B = Pose(x=360, ground=940, scale=1.5)

    def jager(self, lt):
        p = self.B.copy(expr="estrella" if lt > 8.9 else "sorprendido")
        return reach(p, "r", (560 + 120 * math.sin(lt * 0.9) * (lt > 6.4), 640)), ARM_R

    def bg(self, ctx, lt):
        jx = 580 + 120 * math.sin(lt * 0.9) * (lt > 6.4)
        V.cueva_interior(ctx, lt, 1.0, jx, 600, 1.0)
        if lt > 6.4:
            for (x, y, s) in ((620, 260, 1.0), (1240, 200, 0.8), (1550, 420, 0.7)):
                V.bison_painting(ctx, x + 6 * math.sin(lt * 6 + x), y, s, 0.25)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        jj = world_joints(jp)
        V.stone_lamp(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1] - 10, 0.7, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ALTAMIRA", 1250, 720, win(lt, 0.1, 0.5), 130, GOLD, 14, -4)
        pop_text(ctx, "CARBÓN + OCRE", 1250, 850, win(lt, 1.7, 2.1) * (lt < 8.9), 64, WHITE, 8, -3)
        pop_text(ctx, "«LA CAPILLA SIXTINA»", 1250, 850, win(lt, 9.0, 9.4), 64, WHITE, 8, -3)
        hud(ctx, lt, "TARDE", 0.75)

    def sfx(self):
        return [(0.1, S.boom(1.0), 0.7), (1.7, S.pop(), 0.4), (9.0, S.pop(900, 1600), 0.4)]


class K_Manos(Scene):
    """Manos en negativo, soplando pintura. Un estudio sugiere que muchas serían de mujeres: las primeras artistas."""
    t0, t1, trans = 24.4, 40.0, "whip"
    B = Pose(x=980, ground=940, scale=1.5)

    def jager(self, lt):
        if lt < 4.9:
            p = self.B.copy(expr="hablando")
            return reach(p, "l", (900, 480)).copy(hand_l="abierta"), ("arm_l_up", "arm_l_lo")
        return pose("sorpresa" if lt > 8.7 else "explicar", self.B, expr="sorprendido" if lt > 8.7 else "hablando"), ()

    def bg(self, ctx, lt):
        V.cueva_interior(ctx, lt, 1.0, 960, 560, 0.0, win(lt, 0.3, 4.5))
        if lt > 2.0:
            uu = win(lt, 2.0, 4.6)
            for k in range(14):
                a = k * 0.45 + lt * 3
                r = 40 + 60 * ((k * 0.37 + lt) % 1)
                ctx.arc(900 + math.cos(a) * r, 480 + math.sin(a) * r, 6, 0, 2 * math.pi)
                ctx.set_source_rgba(0.72, 0.18, 0.12, 0.5 * uu * (lt < 4.9)); ctx.fill()

    def mid(self, ctx, lt, jp):
        if lt > 10.8:
            V.caveman(ctx, 1450, 940, lt, 1.5, -1, "feliz", "senalarse", V.FUR_L, (0.55, 0.30, 0.15), female=True, necklace=True)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MANOS EN NEGATIVO", 1300, 160, win(lt, 0.2, 0.6) * (lt < 5.1), 70, GOLD, 10, -3)
        pop_text(ctx, "UN ESTUDIO SUGIERE…", 1300, 160, win(lt, 5.2, 5.6) * (lt < 8.7), 64, WHITE, 8, -3)
        stamp(ctx, "MUCHAS: DE MUJERES", 1300, 180, win(lt, 8.8, 9.2), 80, RED, -5)
        pop_text(ctx, "¿LAS PRIMERAS ARTISTAS?", 1300, 330, win(lt, 11.0, 11.4), 60, GOLD, 8, -3)
        hud(ctx, lt, "TARDE", 0.75)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.0, S.whoosh(0.8), 0.4), (5.2, S.pop(), 0.4), (8.8, S.stamp_hit(), 0.7), (11.0, S.pop(900, 1600), 0.4)]


class K_Porque(Scene):
    """¿Para qué pintaban? Magia, rituales, historias... o arte. Alguien, hace 18.000 años, quiso dejar huella."""
    t0, t1, trans = 40.0, 52.5, "zoom"
    B = Pose(x=420, ground=940, scale=1.6)

    def jager(self, lt):
        if lt < 8.8:
            return pose("pensando", self.B, expr="pensativo"), ()
        p = self.B.copy(expr="sonrisa")
        return reach(p, "r", (700, 520)).copy(hand_r="abierta"), ARM_R

    def bg(self, ctx, lt):
        V.cueva_interior(ctx, lt, 0.9, 900, 560, 1.0, 1.0)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        if lt > 8.8:
            V.hand_stencil(ctx, 720, 480, 1.0, win(lt, 9.3, 10.0), 0.2, (0.85, 0.75, 0.30))

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((3.2, "MAGIA"), (4.4, "RITUALES"), (5.6, "HISTORIAS"), (7.5, "ARTE"))):
            card(ctx, 1000 + (i % 2) * 450, 640 + (i // 2) * 140, win(lt, t, t + 0.3) * (lt < 8.8), s, None, 380, 110, 44)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿PARA QUÉ?", 1250, 220, win(lt, 0.0, 0.4) * (lt < 8.8), 100, GOLD, 12, -4)
        pop_text(ctx, "NADIE LO SABE", 1250, 350, win(lt, 2.6, 3.0) * (lt < 8.8), 60, WHITE, 8, -3)
        pop_text(ctx, "DEJAR HUELLA", 1250, 260, win(lt, 9.4, 9.8), 110, GOLD, 12, -4)
        hud(ctx, lt, "TARDE", 0.75)

    def sfx(self):
        return [(0.0, S.boom(0.5), 0.4), (2.6, S.pop(), 0.3)] + [(t, S.pop(), 0.4) for t in (3.2, 4.4, 5.6, 7.5)] + [(9.4, S.boom(0.8), 0.5)]


class K_Sale(Scene):
    """Y cuando sales, ya está anocheciendo."""
    t0, t1, trans = 52.5, 55.1, "flash"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("mirar_lejos", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.2, 1.0)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "ANOCHECER", 0.75)
        if lt > 2.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 2.0, 2.6)); ctx.paint()

    def sfx(self):
        return [(0.0, S.whoosh(0.5), 0.4)]


# =============================================================================
# BLOQUE 8 · LA NOCHE (50.8 s)
# =============================================================================
class I_Fuego(Scene):
    """El fuego: calor, luz, protección y cocina. Fuera, lobos, osos o hienas. Nadie se aleja."""
    t0, t1, trans = 0.0, 12.6, "open"
    B = Pose(x=560, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.1:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, True, 1150, True, False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((2.9, "CALOR"), (3.6, "LUZ"), (4.3, "PROTECCIÓN"), (5.6, "COCINA"))):
            a = -math.pi / 2 + (i - 1.5) * 0.6
            pop_text(ctx, s, 1150 + math.cos(a) * 380, 700 + math.sin(a) * 300, win(lt, t, t + 0.3) * (lt < 7.1), 48, GOLD, 8, -3)
        if lt > 7.1:
            for k, (ex, ey) in enumerate(((1550, 760), (1720, 700), (1850, 800), (1650, 840))):
                bl = 0 if (lt * 1.3 + k) % 3 < 0.15 else 1
                for dx in (-14, 14):
                    ctx.arc(ex + dx, ey, 7 * bl, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.9, 0.3, win(lt, 7.2 + k * 0.4, 7.6 + k * 0.4)); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LOBOS · OSOS · HIENAS", 1250, 200, win(lt, 7.3, 7.7), 64, (1, 0.6, 0.5), 8, -3)
        stamp(ctx, "NADIE SE ALEJA", 1250, 330, win(lt, 10.8, 11.2), 80, RED, -5)
        hud(ctx, lt, "NOCHE", 0.75, 0.6, 7.2, 8.4, True)

    def sfx(self):
        return [(0.0, S.whoosh(0.5), 0.3)] + [(t, S.pop(), 0.3) for t in (2.9, 3.6, 4.3, 5.6)] + \
            [(7.2, S.cat_growl(1.3), 0.6), (10.8, S.stamp_hit(), 0.6)]


class I_Musica(Scene):
    """Música: flautas de hueso de buitre y marfil de mamut de hace más de 35.000 años, con agujeros para los dedos."""
    t0, t1, trans = 12.6, 28.3, "whip"
    B = Pose(x=600, ground=900, scale=1.7)

    def jager(self, lt):
        p = self.B.copy(expr="feliz")
        if lt < 12.8:
            p = reach(p, "r", (720, 470))
            return reach(p, "l", (560, 480)), ("arm_r_up", "arm_r_lo", "arm_l_up", "arm_l_lo")
        return pose("celebrar", self.B.copy(hip_lift=abs(math.sin(lt * 6)) * 14), expr="estrella"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, True, 1200, True, False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        if lt < 12.8:
            V.flute(ctx, 660, 470, 0.55, 0.05)
            P.notes(ctx, 760, 400, lt, 3)

    def mid(self, ctx, lt, jp):
        if lt > 12.8:
            tribe(ctx, lt, [900, 1500, 1700], 900, 1.4, "estrella", "celebrar", -1)
        if 2.9 < lt < 12.8:
            u = back(win(lt, 3.0, 3.4))
            ctx.save(); ctx.translate(1350, 420); ctx.scale(u * 1.6, u * 1.6); V.flute(ctx, 0, 0, 1.0)
            if lt > 9.6:
                for i in range(5):
                    ctx.arc(-80 + i * 40, 0, 14, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.8, 0.2, 0.6 + 0.4 * math.sin(lt * 8 + i)); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÚSICA", 1300, 180, win(lt, 1.8, 2.2) * (lt < 2.9), 110, GOLD, 12, -4)
        pop_text(ctx, "HUESO DE BUITRE", 1350, 220, win(lt, 3.2, 3.6) * (lt < 12.8), 64, WHITE, 8, -3)
        pop_text(ctx, "+35.000 AÑOS", 1350, 620, win(lt, 6.5, 6.9) * (lt < 12.8), 70, GOLD, 10, -3)
        pop_text(ctx, "CONCIERTO PREHISTÓRICO", 1250, 200, win(lt, 12.9, 13.3), 70, GOLD, 10, -3)
        hud(ctx, lt, "NOCHE", 0.6, night=True)

    def sfx(self):
        return [(1.8, S.boom(0.5), 0.4), (3.2, S.pop(), 0.4), (6.5, S.pop(), 0.4), (12.9, S.boom(0.8), 0.5)]


class I_Historias(Scene):
    """Historias junto al fuego. El mar estaba unos 100 m más bajo: se podía ir andando de Francia a Gran Bretaña."""
    t0, t1, trans = 28.3, 43.6, "zoom"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 6.7:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("senalar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, True, 900, True, False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.7:
            tribe(ctx, lt, [1150, 1350], 900, 1.4, "sorprendido", None, -1)
            for i, (t, s, f) in enumerate(((1.8, "CAZA", lambda c: V.reindeer(c, 0, 90, 0.35)),
                                           (2.8, "ANTEPASADOS", None), (3.6, "ANIMALES", lambda c: V.mammoth(c, -20, 90, 0.25)))):
                card(ctx, 900 + i * 340, 340, win(lt, t, t + 0.3), s, f, 300, 230, 32, (0.95, 0.88, 0.70))
        else:
            V.map_canal(ctx, 1250, 500, back(win(lt, 6.8, 7.3)), win(lt, 8.4, 9.6))
            if lt > 11.9:
                V.footprint_trail(ctx, 1150, 440, 1330, 690, win(lt, 11.9, 14.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MAR -100 M", 1250, 120, win(lt, 8.4, 8.8), 70, GOLD, 10, -3)
        pop_text(ctx, "¡A PIE!", 1650, 900, win(lt, 12.0, 12.4), 80, GOLD, 10, -4)
        hud(ctx, lt, "NOCHE", 0.6, night=True)

    def sfx(self):
        return [(t, S.pop(), 0.4) for t in (1.8, 2.8, 3.6)] + [(6.8, S.whoosh(0.5), 0.4), (8.4, S.riser(1.2), 0.4), (12.0, S.pop(900, 1600), 0.4)]


class I_Dormir(Scene):
    """A dormir todos juntos, entre pieles, con el fuego encendido. Mañana, otra vez a buscar comida."""
    t0, t1, trans = 43.6, 50.85, "flash"
    B = Pose(x=600, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("dormido", self.B, expr="dormido"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, True, 1100, True, False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        ctx.rectangle(300, 840, 1400, 80); ctx.set_source_rgb(*V.FUR_L); ctx.fill_preserve(); V._o(ctx, 4)

    def mid(self, ctx, lt, jp):
        tribe(ctx, lt, [850, 1400, 1600], 900, 1.4, "dormido", "dormido", -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MAÑANA, OTRA VEZ", 1250, 200, win(lt, 4.9, 5.3), 80, GOLD, 10, -3)
        hud(ctx, lt, "NOCHE", 0.6, night=True)
        if lt > 6.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 6.6, 7.2)); ctx.paint()

    def sfx(self):
        return [(0.2, S.whoosh(0.4), 0.3), (4.9, S.pop(), 0.4)]


# =============================================================================
# VEREDICTO (58.5 s)
# =============================================================================
class V_Cuentas(Scene):
    """Cueva, tuétano, propulsor, Altamira y flauta de hueso de buitre junto al fuego."""
    t0, t1, trans = 0.0, 12.8, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("DORMIR EN LA ENTRADA", "DESAYUNAR TUÉTANO", "CAZAR CON PROPULSOR", "PINTAR EN ALTAMIRA", "FLAUTA DE BUITRE")

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1750, huts=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 820, 130, 1000, 620, 30); ctx.set_source_rgba(0.95, 0.90, 0.78, 0.95); ctx.fill()
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.6 + i * 2.1, 2.0 + i * 2.1)
            if u <= 0:
                continue
            y = 220 + i * 110
            check(ctx, 900, y, 0.8, u)
            text_center(ctx, s, 1340, y + 16, 44, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "AMANECER", 0.6)

    def sfx(self):
        return [(1.6 + i * 2.1, S.pop(700 + i * 80, 1400), 0.5) for i in range(5)]


class V_Mito(Scene):
    """Último mito: primitivos y torpes. Eran como tú: leían el paisaje, cosían, curaban, comerciaban y creaban arte."""
    t0, t1, trans = 12.8, 31.9, "whip"
    B = Pose(x=380, ground=900, scale=1.7)
    SKILLS = ("LEER EL PAISAJE", "ROPA A MEDIDA", "CURAR HERIDAS", "COMERCIAR", "CREAR ARTE")

    def jager(self, lt):
        return pose("explicar" if lt < 8.7 else "presentar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.refugio(ctx, lt, fire_x=1800, huts=False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def mid(self, ctx, lt, jp):
        if 4.9 < lt < 8.7:
            V.caveman(ctx, 860, 900, lt, 1.7, -1, "feliz", "saludo", V.FUR, HAIRS[0])
            text_center(ctx, "=", 630, 520, 140, GOLD, "Inter Display", outline=10)
        if lt > 8.7:
            for i, s in enumerate(self.SKILLS):
                card(ctx, 1250, 200 + i * 140, win(lt, 9.0 + i * 1.8, 9.3 + i * 1.8), s, None, 560, 110, 44)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ÚLTIMO MITO", 1250, 150, win(lt, 0.0, 0.3) * (lt < 1.2), 86, GOLD, 12, -4)
        pop_text(ctx, "«PRIMITIVOS Y TORPES»", 1250, 150, win(lt, 1.3, 1.7) * (lt < 4.9), 70, WHITE, 10, -3)
        pop_text(ctx, "COMO TÚ", 1250, 200, win(lt, 5.0, 5.4) * (lt < 8.7), 100, GOLD, 12, -4)
        pop_text(ctx, "SIN INTERNET NI SÚPER", 1250, 330, win(lt, 6.8, 7.2) * (lt < 8.7), 60, WHITE, 8, -3)
        hud(ctx, lt, "AMANECER", 0.6)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (1.3, S.pop(), 0.4), (5.0, S.pop(900, 1600), 0.5), (6.8, S.pop(), 0.4)] + \
            [(9.0 + i * 1.8, S.pop(700 + i * 80, 1400), 0.4) for i in range(5)]


class V_Sobrevives(Scene):
    """¿Sobrevivirías? Si aguantas el frío, el tuétano y que no haya ni una farmacia... puede que sí. Pero tendrías que aprender."""
    t0, t1, trans = 31.9, 42.7, "flash"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 7.2:
            return pose("pensando", self.B, expr="nervioso"), ()
        return pose("encogerse", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.tundra(ctx, lt, 0.6)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS?", 1250, 180, win(lt, 0.1, 0.5), 110, GOLD, 12, -4)
        for i, (t, s) in enumerate(((1.6, "FRÍO"), (2.6, "TUÉTANO"), (4.0, "0 FARMACIAS"))):
            pop_text(ctx, "✗ " + s, 1300, 340 + i * 90, win(lt, t, t + 0.3), 64, RED, 8, -3)
        pop_text(ctx, "PUEDE QUE SÍ", 1300, 680, win(lt, 7.3, 7.7), 90, (0.5, 1, 0.6), 10, -3)
        pop_text(ctx, "…SI APRENDES MUCHO", 1300, 800, win(lt, 8.3, 8.7), 60, WHITE, 8, -3)
        hud(ctx, lt, "AMANECER", 0.6)

    def sfx(self):
        return [(0.1, S.boom(0.8), 0.6)] + [(t, S.stamp_hit(), 0.4) for t in (1.6, 2.6, 4.0)] + [(7.3, S.pop(900, 1600), 0.5)]


class V_CTA(Scene):
    """Like (no cuesta ni un mamut), suscríbete (no se arrastra a nadie del pelo), ¿Titanic, Egipto o Lejano Oeste? Apago el fuego."""
    t0, t1, trans = 42.7, 58.55, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.4:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 6.5:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.6, 4.2))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 12.4:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("saludo", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        if lt < 12.4:
            F.plato(ctx, lt, number=5, show_meter=False)
        else:
            V.refugio(ctx, lt, True, 1300, lt < 13.9, False)

    def front(self, ctx, lt, jp):
        cape(ctx, jp)
        if 13.9 < lt < 15.0:
            P.smoke(ctx, 1300, 800, lt, 1.0)

    def mid(self, ctx, lt, jp):
        if lt < 3.4:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 6.5:
            P.sub_button(ctx, 1280, 560, win(lt, 3.4, 3.7), win(lt, 4.1, 4.3))
        elif lt < 12.4:
            for i, s in enumerate(("TITANIC", "EGIPTO", "LEJANO OESTE")):
                u = back(win(lt, 7.9 + i * 0.9, 8.3 + i * 0.9))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(960 + i * 380, 560); ctx.scale(u, u)
                rounded(ctx, -175, -60, 350, 120, 24); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 40, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO CUESTA NI UN MAMUT", 1200, 300, win(lt, 1.2, 1.6) * (lt < 3.4), 60, GOLD, 8, -3)
        pop_text(ctx, "AQUÍ NO SE ARRASTRA A NADIE", 1280, 340, win(lt, 4.4, 4.8) * (lt < 6.5), 54, GOLD, 8, -3)
        pop_text(ctx, "¿CAPÍTULO 6?", 1300, 300, win(lt, 6.6, 7.0) * (lt < 12.4), 90, WHITE, 10, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 12.4, 12.7), 110, GOLD, 12, -4)
        if lt > 15.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 15.2, 15.8)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.4, S.pop(), 0.4), (4.2, S.pop(900, 1600), 0.6)] + \
            [(7.9 + i * 0.9, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(13.9, S.whoosh(0.3, False), 0.5), (15.2, S.boom(0.6), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz8/b00_gancho.mp3", "salida/v8_gancho.mp4", [G_Despierta(), G_Lugar(), G_Mitos(), G_Lista(), G_Titulo()]),
    "b01": ("salida/voz8/b01.mp3", "salida/v8_b01.mp4", [H_Cueva(), H_Sagrada(), H_Dinos(), H_Sapiens()]),
    "b02": ("salida/voz8/b02.mp3", "salida/v8_b02.mp4", [C_Cerebro(), C_Dientes(), C_Edad(), C_Peligros()]),
    "b03": ("salida/voz8/b03.mp3", "salida/v8_b03.mp4", [D_Tuetano(), D_Menu(), D_Paleo(), D_Horas()]),
    "b04": ("salida/voz8/b04.mp3", "salida/v8_b04.mp4", [E_NoMamut(), E_Propulsor(), E_Grupo(), E_Porra(), E_Vecinos()]),
    "b05": ("salida/voz8/b05.mp3", "salida/v8_b05.mp4", [F_Neander(), F_ADN(), F_Listos(), F_Cumplido()]),
    "b06": ("salida/voz8/b06.mp3", "salida/v8_b06.mp4", [G_Ropa(), G_Adornos(), G_Lobo(), G_Lampara()]),
    "b07": ("salida/voz8/b07.mp3", "salida/v8_b07.mp4", [K_Oscuridad(), K_Altamira(), K_Manos(), K_Porque(), K_Sale()]),
    "b08": ("salida/voz8/b08.mp3", "salida/v8_b08.mp4", [I_Fuego(), I_Musica(), I_Historias(), I_Dormir()]),
    "b99": ("salida/voz8/b99_veredicto.mp3", "salida/v8_b99.mp4", [V_Cuentas(), V_Mito(), V_Sobrevives(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
