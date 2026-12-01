"""Vídeo 13 · ¿Sobrevivirías un día en el antiguo Egipto? (serie «¿Sobrevivirías…?», cap. 7)

Uso: python3 tools/v13_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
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
from jager import v3, v4 as V4, v8 as V8, v10 as V10, v12 as V12, v13 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)
from jager.poses import walk  # noqa: E402

M.MUSIC = "arena_egipto"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
SANDC = (1.0, 0.85, 0.45)
KILTS = (V.LINEN, (0.95, 0.92, 0.80), (0.92, 0.88, 0.75))


def hud(ctx, lt, label, life, life_to=None, t0=0.0, t1=0.6, night=False):
    V8.sun_chip(ctx, 230, 80, label, night)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def dress(ctx, jp, eyes=True, wig=False, collar=True):
    V.jager_kilt(ctx, jp, collar)
    if eyes:
        V.jager_kohl(ctx, jp)
    if wig:
        V._wig(ctx, world_joints(jp), jp)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=36, col=(0.97, 0.92, 0.80), tcol=INK):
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


def crew(ctx, lt, xs, ground=900, s=1.4, expr="feliz", name=None, facing=-1, wig_every=0):
    ps = []
    for k, x in enumerate(xs):
        ps.append(V.egyptian(ctx, x, ground, lt, s, facing, expr, name, KILTS[k % 3], wig=bool(wig_every) and k % wig_every == 0))
    return ps


def lying(ctx, x, ground, s=1.6, expr="dormido"):
    p = pose("dormido", Pose(x=0, ground=0, scale=s), expr=expr)
    ctx.save(); ctx.translate(x, ground - 24 * s); ctx.rotate(-math.pi / 2)
    draw_jager(ctx, p)
    ctx.restore()


def zzz(ctx, x, y, lt):
    for k in range(3):
        u = (lt * 0.6 + k / 3) % 1
        text_center(ctx, "Z", x + 40 * u + k * 10, y - 120 * u, 40 + 30 * u, WHITE, "Inter Display", outline=6, alpha=1 - u)


# =============================================================================
# GANCHO (38.8 s)
# =============================================================================
class G_Despierta(Scene):
    """Año 29 del reinado de Ramsés III. Hace más de tres mil años."""
    t0, t1, trans = 0.0, 6.3, "open"
    B = Pose(x=560, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("bostezar" if lt < 3.6 else "mirar_lejos", self.B, expr="bostezo" if lt < 3.6 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt, sun_y=lerp(620, 420, ease(win(lt, 0, 6))), dusk=0.35)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AÑO 29 DE RAMSÉS III", 1300, 180, win(lt, 0.2, 0.6), 74, GOLD, 10, -3)
        pop_text(ctx, "HACE +3.000 AÑOS", 1300, 310, win(lt, 3.7, 4.1), 90, WHITE, 12, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.2, S.boom(0.8), 0.5), (3.7, S.whoosh(0.5), 0.4)]


class G_Casa(Scene):
    """Te despiertas en una casa de barro, en un pueblo entre montañas de roca, al lado del Nilo."""
    t0, t1, trans = 6.3, 12.5, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 2.4:
            lying(ctx, 1100, 900, 1.6)
            zzz(ctx, 760, 720, lt)
        else:
            p = pose("sorpresa", Pose(x=900, ground=900, scale=1.8), expr="sorprendido")
            M.shadow(ctx, 900, 904, 120)
            draw_jager(ctx, p); dress(ctx, p, eyes=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CASA DE BARRO", 1250, 200, win(lt, 0.3, 0.7), 84, WHITE, 10, -3)
        pop_text(ctx, "AL LADO DEL NILO", 1250, 330, win(lt, 3.6, 4.0), 74, (0.5, 0.85, 1.0), 10, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.4, S.boom(0.5), 0.4), (3.6, S.pop(), 0.4)]


class G_Obrero(Scene):
    """Eres obrero: tu trabajo es excavar y decorar la tumba del faraón. Un trabajo secreto."""
    t0, t1, trans = 12.5, 20.4, "zoom"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 2.4:
            return pose("senalarse", self.B, expr="sorprendido"), ()
        p = self.B.copy(expr="chulo")
        hit = abs(math.sin(lt * 7))
        return reach(p, "r", (lerp(860, 900, hit), lerp(560, 520, hit))), ARM_R

    def bg(self, ctx, lt):
        V.valley_kings(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)
        if lt >= 2.4:
            hx, hy = world_joints(jp)["hand_r"]
            V.chisel(ctx, hx + 10, hy, 0.9, 0.9)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "OBRERO", 1350, 200, win(lt, 0.0, 0.3), 110, WHITE, 12, -3)
        pop_text(ctx, "TUMBA DEL FARAÓN", 1350, 340, win(lt, 2.5, 2.9), 80, GOLD, 10, -3)
        stamp(ctx, "SECRETO", 1350, 520, win(lt, 6.2, 6.6), 100, RED, -6)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.5, S.boom(0.5), 0.4)] + [(2.6 + k * 0.45, S.clink(1500, 0.15), 0.25) for k in range(8)] + \
            [(6.2, S.stamp_hit(), 0.8)]


class G_Avance(Scene):
    """Pan con arena, ojos pintados, escorpiones, cobrar en cerveza… y algo que nadie había hecho nunca."""
    t0, t1, trans = 20.4, 31.97, "whip"
    B = Pose(x=300, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("contar" if lt < 7.3 else "flipando", self.B, expr="hablando" if lt < 7.3 else "flipando"), ()

    def bg(self, ctx, lt):
        V.tomb_interior(ctx, lt, 1.0, 1.0)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)

    def mid(self, ctx, lt, jp):
        card(ctx, 760, 330, win(lt, 0.3, 0.7), "PAN CON ARENA", lambda c: V.bread(c, 0, 10, 0.9, True, lt), 330, 260, 30)
        card(ctx, 1130, 330, win(lt, 2.1, 2.5), "OJOS PINTADOS", lambda c: V.kohl_pot(c, 0, 60, 0.9), 330, 260, 30)
        card(ctx, 1500, 330, win(lt, 3.8, 4.2), "ESCORPIONES", lambda c: V.scorpion(c, 0, 20, 0.9, lt), 330, 260, 30)
        card(ctx, 940, 680, win(lt, 5.5, 5.9), "COBRAR EN CERVEZA", lambda c: V.beer_jar(c, 0, 80, 0.55), 360, 260, 30)

        def q(c):
            text_center(c, "?", 0, 20, 170, GOLD, "Inter Display", outline=8)
        card(ctx, 1340, 680, win(lt, 7.3, 7.7), "ALGO NUNCA VISTO", q, 360, 260, 30, (0.25, 0.12, 0.10), WHITE)

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.1, S.pop(600, 1200), 0.4), (3.8, S.pop(), 0.4), (5.5, S.coins(4), 0.4),
                (7.3, S.boom(0.8), 0.6)]


class G_Pregunta(Scene):
    """Bienvenido al antiguo Egipto. ¿Sobrevivirías un día aquí? Vamos a comprobarlo."""
    t0, t1, trans = 31.97, 38.84, "glitch"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("presentar" if lt < 3.6 else "chulo", self.B, expr="feliz" if lt < 3.6 else "chulo"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)

    def mid(self, ctx, lt, jp):
        V.cat(ctx, 1700, 900, 0.7, lt, -1)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "ANTIGUO EGIPTO", 1280, 230, win(lt, 0.1, 0.5), 96, GOLD, -5)
        pop_text(ctx, "¿SOBREVIVIRÍAS?", 1280, 470, win(lt, 3.6, 4.0), 110, WHITE, 14, -3)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(0.1, S.stamp_hit(), 0.8), (3.6, S.boom(0.8), 0.6), (5.6, S.riser(0.8), 0.4)]


# =============================================================================
# B01 · EL PUEBLO Y EL DESAYUNO (44.5 s)
# =============================================================================
class S01a(Scene):
    """Deir el-Medina: unas setenta casas dentro de una muralla. Aquí vive la cuadrilla de las tumbas reales."""
    t0, t1, trans = 0.0, 13.43, "open"
    B = Pose(x=980, ground=1000, scale=1.6)

    def jager(self, lt):
        return pose("presentar" if lt < 8.5 else "explicar", self.B, expr="feliz" if lt < 8.5 else "hablando"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            x = (200 + lt * 40 * (1 if k % 2 else -1) + k * 600) % 1920
            V.egyptian(ctx, x, 900, lt, 0.8, 1 if k % 2 else -1, "feliz", None, female=k == 1)
        if lt > 2.67:
            for k in range(14):
                u = win(lt, 2.8 + k * 0.08, 3.1 + k * 0.08)
                if u > 0:
                    ctx.arc(120 + k * 130, 600, 12 * back(u), 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill_preserve()
                    ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DEIR EL-MEDINA", 960, 170, win(lt, 0.1, 0.5) * (lt < 8.5), 96, GOLD, 12, -3)
        pop_text(ctx, "~70 CASAS + MURALLA", 960, 300, win(lt, 2.7, 3.1) * (lt < 8.5), 70, WHITE, 10, -3)
        pop_text(ctx, "LOS OBREROS DE LAS TUMBAS REALES", 960, 200, win(lt, 8.5, 8.9), 58, WHITE, 8, -3)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(0.1, S.boom(0.6), 0.5)] + [(2.8 + k * 0.08, S.pop(500 + k * 40, 1100), 0.15) for k in range(14)] + [(8.5, S.pop(), 0.4)]


class S01b(Scene):
    """Casa de adobe: ladrillos de barro secados al sol. Pocas ventanas, para que no entre el calor."""
    t0, t1, trans = 13.43, 19.9, "whip"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar_uno" if lt < 3.8 else "presentar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 1.2, 1.6))
        if u > 0:
            ctx.save(); ctx.translate(1180, 560); ctx.scale(u, u)
            rounded(ctx, -150, -60, 300, 120, 8); ctx.set_source_rgb(*V.MUD_L); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
            V._sun(ctx, 1180 + 250, 380, 50 * u)
        if lt > 3.8:
            glow(ctx, 1500, 155, 300, (1.0, 0.5, 0.2), 0.3 * (0.5 + 0.5 * math.sin(lt * 4)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ADOBE = BARRO + SOL", 1180, 380 + 0 * lt, win(lt, 1.5, 1.9) * (lt < 3.8), 64, WHITE, 10, -3)
        pop_text(ctx, "POCAS VENTANAS", 1180, 320, win(lt, 3.8, 4.2), 80, WHITE, 10, -3)
        pop_text(ctx, "(EL CALOR, FUERA)", 1180, 430, win(lt, 4.6, 5.0), 54, (1.0, 0.7, 0.4), 8, -3)
        hud(ctx, lt, "MAÑANA", 1.0)

    def sfx(self):
        return [(1.2, S.stamp_hit(), 0.5), (3.8, S.pop(), 0.4), (4.6, S.pop(), 0.3)]


class S01c(Scene):
    """En verano hace tanto calor que mucha gente sube a dormir a la azotea."""
    t0, t1, trans = 19.9, 25.4, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.rooftop_night(ctx, lt)

    def mid(self, ctx, lt, jp):
        lying(ctx, 1100, 880, 1.7)
        zzz(ctx, 720, 700, lt)
        crew_x = (400, 1650)
        for x in crew_x:
            ctx.save(); ctx.translate(x, 880 - 30); ctx.rotate(-math.pi / 2)
            V.egyptian(ctx, 0, 0, lt, 1.1, 0, "dormido", "dormido", eyes=False)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "A DORMIR A LA AZOTEA", 960, 240, win(lt, 0.3, 0.7), 80, WHITE, 10, -3)
        hud(ctx, lt, "NOCHE", 1.0, night=True)

    def sfx(self):
        return [(0.3, S.whoosh(0.6), 0.4)]


class S01d(Scene):
    """Desayuno: pan, cebolla y ajo. Pero el pan tenía un ingrediente secreto: arena."""
    t0, t1, trans = 25.4, 37.17, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.2:
            return pose("presentar", self.B, expr="feliz"), ()
        p = self.B.copy(expr="sorprendido" if lt > 7.1 else "feliz")
        m = abs(math.sin(lt * 5)) if lt < 7.1 else 0
        return reach(p, "r", (lerp(560, 470, m), lerp(560, 470, m))), ARM_R

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)
        if lt >= 6.2:
            hx, hy = world_joints(jp)["hand_r"]
            V.bread(ctx, hx + 40, hy, 0.6, lt > 6.2, lt, True)

    def mid(self, ctx, lt, jp):
        if lt < 6.2:
            V.bread(ctx, 900, 640, 1.2 * back(win(lt, 0.2, 0.5)), False, lt)
            V.onion(ctx, 1200, 640, 1.2 * back(win(lt, 2.1, 2.4)))
            V.onion(ctx, 1450, 640, 1.0 * back(win(lt, 2.6, 2.9)), True)
        else:
            V.bread(ctx, 1250, 560, 2.6, True, lt)
            u = win(lt, 7.1, 10.0)
            for k in range(6):
                x = 1000 + (k * 97 % 500)
                y = lerp(200, 520, (u * 1.6 + k / 6) % 1)
                ctx.arc(x, y, 6, 0, 2 * math.pi); ctx.set_source_rgb(*SANDC); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PAN · CEBOLLA · AJO", 1180, 380, win(lt, 2.1, 2.5) * (lt < 6.2), 70, WHITE, 10, -3)
        pop_text(ctx, "INGREDIENTE SECRETO…", 1250, 200, win(lt, 3.1, 3.5) * (lt < 6.2), 64, GOLD, 8, -3)
        stamp(ctx, "ARENA", 1250, 250, win(lt, 6.2, 6.6), 130, RED, -6)
        pop_text(ctx, "AL MOLER + EL VIENTO", 1250, 860, win(lt, 7.3, 7.7), 60, WHITE, 8, -3)
        hud(ctx, lt, "MAÑANA", 1.0, 0.95, 6.3, 7.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (2.1, S.pop(), 0.3), (2.6, S.pop(), 0.3), (6.2, S.stamp_hit(), 0.8)] + \
            [(6.4 + k * 0.4, S.glitch_sfx(0.12), 0.35) for k in range(3)] + [(7.3, S.whoosh(0.6), 0.4)]


class S01e(Scene):
    """Muchas momias tienen los dientes desgastados hasta la raíz. Como masticar papel de lija."""
    t0, t1, trans = 37.17, 44.51, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("facepalm" if lt < 4.6 else "llorar", self.B, expr="asco" if lt < 4.6 else "llorando"), ()

    def bg(self, ctx, lt):
        V.tomb_interior(ctx, lt, 0.8, 0.6)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)

    def mid(self, ctx, lt, jp):
        V.mummy(ctx, 1500, 900, 1.3, lt)
        V.tooth(ctx, 1000, 500, 2.2 * back(win(lt, 0.8, 1.2)), ease(win(lt, 1.4, 4.0)))
        if lt > 4.6:
            V.sandpaper(ctx, 1000, 800, 1.3 * back(win(lt, 4.7, 5.0)))
            text_center(ctx, "=", 1000, 680, 80, WHITE, "Inter Display", outline=8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DIENTES DE MOMIA", 1250, 170, win(lt, 0.8, 1.2) * (lt < 4.6), 74, WHITE, 10, -3)
        pop_text(ctx, "PAPEL DE LIJA", 1250, 170, win(lt, 4.7, 5.1), 90, RED, 12, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.8, S.pop(), 0.4), (1.4, S.riser(2.4), 0.3), (4.7, S.glitch_sfx(0.6), 0.5)]


# =============================================================================
# B02 · ARREGLARSE (45.0 s)
# =============================================================================
class S02a(Scene):
    """Muchos egipcios se rapaban el pelo: fresquito y defensa contra los piojos. Los ricos, peluca."""
    t0, t1, trans = 0.0, 13.57, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.0:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 10.8:
            return pose("stop" if lt < 6.3 else "rascarse", self.B, expr="asustado" if lt < 6.3 else "nervioso"), ()
        return pose("pensando", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=False)
        if 6.3 < lt < 10.8:
            hx, hy = world_joints(jp)["head"]
            for k in range(5):
                V.louse(ctx, hx - 50 + k * 25, hy - 60 + 10 * math.sin(lt * 3 + k), 0.9, lt + k)

    def mid(self, ctx, lt, jp):
        if lt < 10.8:
            p = V.egyptian(ctx, 1250, 900, lt, 1.7, -1, "feliz", "presentar" if lt > 4 else None)
            if 4.0 < lt < 6.3:
                hx, hy = world_joints(p)["hand_r"]
                V.razor(ctx, hx, hy, 1.0, -0.4 + 0.3 * math.sin(lt * 10))
            if lt > 4.0:
                hx, hy = world_joints(p)["head"]
                for k in range(3):
                    ctx.arc(hx - 30 + k * 20, hy - 50, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
        else:
            V.egyptian(ctx, 1250, 900, lt, 1.7, -1, "chulo", "chulo", wig=True, collar=True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CABEZA RAPADA", 1250, 180, win(lt, 4.0, 4.4) * (lt < 6.3), 84, WHITE, 10, -3)
        pop_text(ctx, "ADIÓS, PIOJOS", 1250, 180, win(lt, 6.3, 6.7) * (lt < 10.8), 84, GOLD, 10, -3)
        pop_text(ctx, "LOS RICOS: PELUCA", 1250, 180, win(lt, 10.8, 11.2), 80, GOLD, 10, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(4.0, S.whoosh(0.4), 0.4)] + [(4.2 + k * 0.25, S.glitch_sfx(0.1), 0.2) for k in range(6)] + \
            [(6.3, S.pop(), 0.4), (10.8, S.pop(900, 1600), 0.4)]


class S02b(Scene):
    """Hombres y mujeres se pintaban los ojos con kohl: protegía del sol y quizá de infecciones."""
    t0, t1, trans = 13.57, 26.9, "zoom"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.6:
            p = self.B.copy(expr="neutral")
            return reach(p, "r", (lerp(620, 540, ease(win(lt, 0.5, 1.4))), 330)), ARM_R
        return pose("chulo" if lt < 5.5 else "explicar", self.B, expr="chulo" if lt < 5.5 else "hablando"), ()

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, eyes=lt > 2.0)
        if lt < 3.6:
            hx, hy = world_joints(jp)["hand_r"]
            ctx.move_to(hx, hy); ctx.line_to(hx + 10, hy - 40); ctx.set_source_rgb(0.3, 0.25, 0.2); ctx.set_line_width(5); ctx.stroke()

    def mid(self, ctx, lt, jp):
        V.kohl_pot(ctx, 900, 880, 1.2 * back(win(lt, 0.1, 0.4)))
        if lt > 3.6:
            V.egyptian(ctx, 1300, 900, lt, 1.6, -1, "feliz", None)
            V.egyptian(ctx, 1600, 900, lt, 1.6, -1, "feliz", None, female=True)
        if lt > 5.5:
            V._sun(ctx, 1700, 120, 50)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "KOHL", 1300, 170, win(lt, 1.8, 2.2) * (lt < 3.6), 120, INK, 0, -3)
        pop_text(ctx, "KOHL", 1300, 170, win(lt, 1.8, 2.2) * (lt < 3.6), 116, WHITE, 0, -3)
        pop_text(ctx, "HOMBRES Y MUJERES", 1300, 180, win(lt, 3.6, 4.0) * (lt < 5.5), 74, WHITE, 10, -3)
        pop_text(ctx, "PROTEGE DEL SOL", 1300, 180, win(lt, 5.5, 5.9) * (lt < 8.5), 80, GOLD, 10, -3)
        pop_text(ctx, "¿Y DE INFECCIONES?", 1300, 180, win(lt, 8.5, 8.9), 74, (0.5, 1, 0.6), 10, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (1.8, S.clink(2400, 0.3), 0.5), (3.6, S.pop(), 0.4), (5.5, S.pop(), 0.4), (8.5, S.pop(900, 1600), 0.4)]


class S02c(Scene):
    """En fiestas: un cono de grasa perfumada en la cabeza. ¿Invento de los pintores? En 2019 aparecieron conos reales."""
    t0, t1, trans = 26.9, 38.57, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("pensando" if lt < 7.4 else "flipando", self.B, expr="pensativo" if lt < 7.4 else "flipando"), ()

    def bg(self, ctx, lt):
        V.temple(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.egyptian(ctx, 1150, 900, lt, 1.7, -1, "feliz", None, female=True, collar=True, cone=True)
        V.egyptian(ctx, 1500, 900, lt, 1.7, -1, "feliz", "saludo", wig=True, collar=True, cone=True)
        if 4.4 < lt < 7.4:
            ctx.save(); ctx.translate(1700, 400); ctx.rotate(0.1)
            rounded(ctx, -90, -60, 180, 120, 6); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.move_to(-60, 30); ctx.line_to(60, -30); ctx.set_source_rgb(0.8, 0.3, 0.3); ctx.set_line_width(8); ctx.stroke()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CONO DE GRASA PERFUMADA", 1300, 160, win(lt, 0.3, 0.7) * (lt < 4.4), 64, GOLD, 8, -3)
        pop_text(ctx, "¿INVENTO DE LOS PINTORES?", 1300, 160, win(lt, 4.4, 4.8) * (lt < 7.4), 60, WHITE, 8, -3)
        stamp(ctx, "2019: ¡ERAN REALES!", 1300, 200, win(lt, 7.4, 7.8), 80, RED, -5)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (4.4, S.pop(), 0.4), (7.4, S.stamp_hit(), 0.8)]


class S02d(Scene):
    """Hoy sales de casa calvo, con los ojos pintados y oliendo a perfume. Muy egipcio."""
    t0, t1, trans = 38.57, 45.0, "zoom"
    B = Pose(x=760, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("chulo", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp, wig=True)
        hx, hy = world_joints(jp)["head"]
        V.fat_cone(ctx, hx, hy - 76, 1.0, win(lt, 2.0, 6.0))

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((0.9, "CALVO (CON PELUCA)"), (2.4, "OJOS PINTADOS"), (3.6, "PERFUME"))):
            pop_text(ctx, s, 1420, 300 + i * 120, win(lt, t, t + 0.3), 60, WHITE, 8, -2)
            check(ctx, 1830, 300 + i * 120, 0.8, win(lt, t + 0.2, t + 0.5))
        stamp(ctx, "MUY EGIPCIO", 1400, 760, win(lt, 5.3, 5.7), 90, GOLD, -5)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(t, S.pop(), 0.4) for t in (0.9, 2.4, 3.6)] + [(5.3, S.stamp_hit(), 0.7)]


# =============================================================================
# B03 · AL TRABAJO (42.5 s)
# =============================================================================
class S03a(Scene):
    """Subes por un camino de montaña. La cuadrilla: lado derecho y lado izquierdo, como un barco."""
    t0, t1, trans = 0.0, 11.43, "whip"
    B = Pose(x=600, ground=960, scale=1.5)

    def jager(self, lt):
        if lt < 5.7:
            x = lerp(300, 1100, lt / 5.7)
            return walk(self.B.copy(x=x, ground=lerp(1000, 820, lt / 5.7)), lt * 1.2, 1), ()
        return pose("explicar", self.B.copy(x=960, ground=980, scale=1.6), expr="hablando"), ()

    def bg(self, ctx, lt):
        V.mountain_path(ctx, lt) if lt < 5.7 else V.valley_kings(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 5.7:
            for k in range(3):
                x = lerp(100 - k * 120, 900 - k * 120, lt / 5.7)
                p = walk(Pose(x=x, ground=lerp(1040, 860, lt / 5.7) + k * 10, scale=1.3), lt * 1.2 + k * 0.3, 1)
                V.egyptian(ctx, x, p.ground, lt, 1.3, 1, "feliz", None)
        else:
            u = win(lt, 5.8, 6.3)
            crew(ctx, lt, [220, 380, 540], 900, 1.2, "feliz", None, 1)
            crew(ctx, lt, [1380, 1540, 1700], 900, 1.2, "feliz", None, -1)
            card(ctx, 380, 420, u, "LADO IZQUIERDO", None, 420, 100, 40)
            card(ctx, 1540, 420, win(lt, 6.6, 7.1), "LADO DERECHO", None, 420, 100, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AL VALLE DE LOS REYES", 1250, 160, win(lt, 1.5, 1.9) * (lt < 5.7), 70, GOLD, 10, -3)
        pop_text(ctx, "¡COMO UN BARCO!", 960, 200, win(lt, 8.1, 8.5), 80, WHITE, 10, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(1.5, S.pop(), 0.4), (5.8, S.pop(), 0.4), (6.6, S.pop(), 0.4), (8.1, S.boom(0.5), 0.4)]


class S03b(Scene):
    """La semana duraba diez días: ocho de trabajo y dos de descanso. Dormías en cabañas junto a la obra."""
    t0, t1, trans = 11.43, 23.07, "zoom"
    B = Pose(x=300, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("contar" if lt < 4.8 else "bostezar", self.B, expr="hablando" if lt < 4.8 else "bostezo"), ()

    def bg(self, ctx, lt):
        V.valley_kings(ctx, lt) if lt > 4.8 else F.plato(ctx, lt, number=10, show_meter=False)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 4.8:
            for i in range(10):
                u = back(win(lt, 0.3 + i * 0.12, 0.6 + i * 0.12))
                if u <= 0:
                    continue
                x, y = 620 + (i % 5) * 250, 380 + (i // 5) * 260
                rest = i >= 8 and lt > 2.5
                ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
                rounded(ctx, -110, -100, 220, 200, 20)
                ctx.set_source_rgb(*((1.0, 0.82, 0.3) if rest else (0.95, 0.92, 0.85))); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, str(i + 1), 0, -30, 70, INK, "Inter Display", outline=0)
                text_center(ctx, "DESCANSO" if rest else ("TRABAJO" if lt > 2.5 else ""), 0, 50, 30, INK, "Inter Display", outline=0)
                ctx.restore()
        else:
            u = back(win(lt, 5.0, 5.4))
            ctx.save(); ctx.translate(480, 760); ctx.scale(u, u)
            zzz(ctx, 0, 0, lt)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SEMANA DE 10 DÍAS", 1120, 150, win(lt, 0.0, 0.4) * (lt < 4.8), 80, GOLD, 10, -3)
        pop_text(ctx, "DORMIR EN LA OBRA", 1250, 200, win(lt, 5.0, 5.4), 80, WHITE, 10, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.3 + i * 0.12, S.pop(500 + i * 50, 1200), 0.25) for i in range(10)] + [(2.5, S.clink(2600, 0.3), 0.4), (5.0, S.whoosh(0.5), 0.4)]


class S03c(Scene):
    """Dentro no hay luz: lámparas de aceite, y según algunos estudios, con sal para que no echaran tanto humo."""
    t0, t1, trans = 23.07, 33.27, "whip"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 0.9:
            return pose("miedo", self.B, expr="asustado"), ()
        if 5.6 < lt < 7.6:
            p = self.B.copy(expr="concentrado" if False else "neutral")
            return reach(p, "r", (1010, 520)), ARM_R
        return pose("explicar_uno", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.tomb_interior(ctx, lt, lerp(0.05, 0.75, ease(win(lt, 0.9, 1.6))), 1.0)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt > 0.9:
            V.oil_lamp(ctx, 1080, 760, 1.6 * back(win(lt, 0.9, 1.2)), lt, smoky=1 - win(lt, 6.5, 8.0))
        if 5.6 < lt < 7.6:
            V.salt_pinch(ctx, 1150, 560, win(lt, 5.8, 7.0), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO HAY LUZ", 1250, 200, win(lt, 0.0, 0.3) * (lt < 2.0), 100, WHITE, 12, -3)
        pop_text(ctx, "LÁMPARAS DE ACEITE", 1300, 200, win(lt, 2.0, 2.4) * (lt < 5.6), 74, GOLD, 10, -3)
        pop_text(ctx, "+ SAL = MENOS HUMO", 1300, 200, win(lt, 6.4, 6.8), 74, WHITE, 10, -3)
        pop_text(ctx, "(SEGÚN ALGUNOS ESTUDIOS)", 1300, 300, win(lt, 7.0, 7.4), 42, WHITE, 6, -3)
        hud(ctx, lt, "MEDIODÍA", 0.95, 0.9, 3.0, 4.0)

    def sfx(self):
        return [(0.0, S.drone(1.0, 50), 0.4), (0.9, S.whoosh(0.4), 0.5), (2.0, S.pop(), 0.4), (6.4, S.clink(3000, 0.2), 0.4)]


class S03d(Scene):
    """Pican con cinceles de cobre, alisan con yeso, pintan dioses… y un escriba lo apunta todo. Todo."""
    t0, t1, trans = 33.27, 42.53, "zoom"
    B = Pose(x=380, ground=900, scale=1.6)

    def jager(self, lt):
        p = self.B.copy(expr="concentrado" if False else "feliz")
        hit = abs(math.sin(lt * 7))
        return reach(p, "r", (lerp(560, 600, hit), lerp(520, 490, hit))), ARM_R

    def bg(self, ctx, lt):
        V.tomb_interior(ctx, lt, 0.85, ease(win(lt, 0.3, 4.7)))

    def front(self, ctx, lt, jp):
        dress(ctx, jp)
        hx, hy = world_joints(jp)["hand_r"]
        V.chisel(ctx, hx + 10, hy, 0.8, 0.9)

    def mid(self, ctx, lt, jp):
        crew(ctx, lt, [800, 1050], 900, 1.4, "feliz", "explicar_uno", 1)
        if lt > 4.9:
            p = V.egyptian(ctx, 1550, 900, lt, 1.6, -1, "aburrido" if lt < 8.7 else "enfadado", "explicar_uno", wig=True)
            hx, hy = world_joints(p)["hand_r"]
            V.papyrus(ctx, hx - 60, hy - 30, 0.4, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CINCEL · YESO · PINTURA", 1250, 160, win(lt, 0.3, 0.7) * (lt < 4.9), 64, WHITE, 8, -3)
        pop_text(ctx, "EL ESCRIBA LO APUNTA TODO", 1150, 160, win(lt, 4.9, 5.3), 60, GOLD, 8, -3)
        stamp(ctx, "TODO.", 1550, 330, win(lt, 8.7, 9.0), 100, RED, -6)
        hud(ctx, lt, "MEDIODÍA", 0.9)

    def sfx(self):
        return [(0.3 + k * 0.45, S.clink(1500 + k * 60, 0.15), 0.25) for k in range(9)] + [(4.9, S.pop(), 0.4), (8.7, S.stamp_hit(), 0.8)]


# =============================================================================
# B04 · LAS EXCUSAS (45.2 s)
# =============================================================================
EXC = [(13.57, "PICADO POR UN ESCORPIÓN"), (16.37, "OJOS MALOS"), (18.63, "EMBALSAMANDO A SU HERMANO"),
       (23.4, "HACIENDO CERVEZA"), (27.33, "SU MUJER TENÍA LA REGLA"), (32.0, "OFRENDAS A SU DIOS")]


class S04a(Scene):
    """Los escribas apuntaban quién faltaba… y por qué. Se ha conservado una lista en un trozo de cerámica."""
    t0, t1, trans = 0.0, 13.57, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 6.9 else "senalar", self.B, expr="hablando" if lt < 6.9 else "picaro"), ()

    def bg(self, ctx, lt):
        V.valley_kings(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.9:
            p = V.egyptian(ctx, 1300, 900, lt, 1.7, -1, "aburrido", "explicar_uno", wig=True)
            hx, hy = world_joints(p)["hand_r"]
            V.papyrus(ctx, hx - 80, hy - 40, 0.5, 1.0)
        else:
            V.ostracon(ctx, 1250, 520, 2.0 * back(win(lt, 6.9, 7.3)), 6, win(lt, 7.3, 11.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿QUIÉN FALTÓ… Y POR QUÉ?", 1250, 170, win(lt, 2.7, 3.1) * (lt < 6.9), 66, GOLD, 8, -3)
        pop_text(ctx, "LISTA EN CERÁMICA", 1250, 140, win(lt, 7.3, 7.7), 70, WHITE, 10, -3)
        stamp(ctx, "REAL", 1700, 820, win(lt, 9.0, 9.4), 90, RED, -8)
        hud(ctx, lt, "MEDIODÍA", 0.9)

    def sfx(self):
        return [(2.7, S.pop(), 0.4), (6.9, S.boom(0.5), 0.4), (7.3, S.riser(3.6), 0.2), (9.0, S.stamp_hit(), 0.7)]


def excuse_list(ctx, lt_abs, upto=99, highlight=None):
    V.ostracon(ctx, 1250, 530, 2.4, 0, 1.0)
    for i, (t, s) in enumerate(EXC[:upto]):
        u = win(lt_abs, t, t + 0.3)
        if u <= 0:
            continue
        y = 320 + i * 82
        col = V.EGRED if highlight == i else INK
        ctx.save(); ctx.translate(1250, y); k = back(min(1, u)); ctx.scale(k, k)
        text_center(ctx, s, 0, 0, 42, col, "Inter Display", outline=0)
        ctx.restore()


class S04b(Scene):
    """Escorpión, ojos malos, embalsamando a su hermano… y varios: haciendo cerveza. Así, tal cual."""
    t0, t1, trans = 13.57, 26.53, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.8:
            return pose("contar", self.B, expr="hablando"), ()
        from jager.poses import laugh
        return laugh(pose("encogerse", self.B, expr="riendo"), lt), ()

    def bg(self, ctx, lt):
        V.valley_kings(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        excuse_list(ctx, lt + self.t0, 4, 3 if lt > 9.8 else None)
        if lt < 2.8:
            V.scorpion(ctx, 1700, 900, 0.9, lt, -1, abs(math.sin(lt * 3)))
        if lt > 9.8:
            V.beer_jar(ctx, 1750, 900, 0.9 * back(win(lt, 9.8, 10.1)))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "¡TAL CUAL!", 1650, 160, win(lt, 11.6, 12.0), 70, RED, -8)
        hud(ctx, lt, "MEDIODÍA", 0.9)

    def sfx(self):
        return [(t - self.t0, S.pop(500 + i * 80, 1300), 0.5) for i, (t, _) in enumerate(EXC[:4])] + \
            [(9.8, S.boom(0.5), 0.5), (11.6, S.stamp_hit(), 0.6)]


class S04c(Scene):
    """Uno, porque su mujer tenía la regla; otro, ofrendas a su dios. Muy oportuno."""
    t0, t1, trans = 26.53, 35.47, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 7.8 else "brazos_cruzados", self.B, expr="hablando" if lt < 7.8 else "picaro"), ()

    def bg(self, ctx, lt):
        V.valley_kings(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        excuse_list(ctx, lt + self.t0, 6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MUY OPORTUNO…", 1250, 900, win(lt, 7.8, 8.2), 70, GOLD, 10, -3)
        hud(ctx, lt, "MEDIODÍA", 0.9)

    def sfx(self):
        return [(EXC[4][0] - self.t0, S.pop(), 0.5), (EXC[5][0] - self.t0, S.pop(), 0.5), (7.8, S.glitch_sfx(0.3), 0.4)]


class S04d(Scene):
    """Más de 3.000 años después, las excusas casi no han cambiado. Pero nadie dice ya que hace cerveza."""
    t0, t1, trans = 35.47, 45.17, "zoom"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.3:
            return pose("explicar_uno", self.B, expr="hablando"), ()
        return pose("shh", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=4, show_meter=False)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 5.3:
            card(ctx, 1080, 520, win(lt, 0.3, 0.7), "HACE 3.000 AÑOS", lambda c: V.ostracon(c, 0, 10, 0.5), 400, 300, 34)
            card(ctx, 1560, 520, win(lt, 2.4, 2.8), "HOY", lambda c: (rounded(c, -50, -80, 100, 160, 14), c.set_source_rgb(0.15, 0.15, 0.18), c.fill()), 400, 300, 34)
            text_center(ctx, "=", 1320, 520, 100, WHITE, "Inter Display", outline=8, alpha=win(lt, 3.0, 3.3))
        else:
            V.beer_jar(ctx, 1300, 900, 1.3 * back(win(lt, 5.3, 5.6)))
            ban(ctx, 1300, 650, 230, win(lt, 6.0, 6.4))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LAS EXCUSAS NO HAN CAMBIADO", 1280, 170, win(lt, 2.8, 3.2) * (lt < 5.3), 60, GOLD, 8, -3)
        pop_text(ctx, "(MENOS LA DE LA CERVEZA)", 1300, 200, win(lt, 6.2, 6.6), 56, WHITE, 8, -3)
        hud(ctx, lt, "MEDIODÍA", 0.9)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.4, S.pop(), 0.4), (3.0, S.boom(0.4), 0.4), (6.0, S.stamp_hit(), 0.6)]


# =============================================================================
# B05 · EL SUELDO (43.2 s)
# =============================================================================
class S05a(Scene):
    """En Egipto no había monedas: se pagaba con comida, sacos de trigo y cebada, una vez al mes."""
    t0, t1, trans = 0.0, 11.37, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 6.3 else "celebrar", self.B, expr="hablando" if lt < 6.3 else "feliz"), ()

    def bg(self, ctx, lt):
        V.storehouse(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 4.0:
            from jager.fx import coin
            coin(ctx, 1250, 520, 120 * back(win(lt, 1.5, 1.9)), lt * 3)
            ban(ctx, 1250, 520, 200, win(lt, 2.2, 2.6))
        else:
            for i in range(4):
                u = win(lt, 6.3 + i * 0.3, 6.8 + i * 0.3)
                y = lerp(-200, 900, ease_out(u)) if u > 0 else -400
                V.grain_sack(ctx, 900 + i * 260, y, 1.2, label=("TRIGO", "CEBADA", "TRIGO", "CEBADA")[i])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN MONEDAS", 1250, 200, win(lt, 1.5, 1.9) * (lt < 4.0), 90, WHITE, 12, -3)
        pop_text(ctx, "SUELDO = COMIDA", 1250, 200, win(lt, 4.0, 4.4), 90, GOLD, 12, -3)
        pop_text(ctx, "1 VEZ AL MES", 1250, 320, win(lt, 8.5, 8.9), 64, WHITE, 8, -3)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(1.5, S.coins(3), 0.4), (2.2, S.stamp_hit(), 0.6), (4.0, S.pop(), 0.4)] + \
            [(6.6 + i * 0.3, S.boom(0.3), 0.4) for i in range(4)] + [(8.5, S.pop(), 0.4)]


class S05b(Scene):
    """Trigo para el pan y cebada para… cerveza: espesa, turbia, poco alcohol, como sopa. Más segura que el agua."""
    t0, t1, trans = 11.37, 25.2, "zoom"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 4.65:
            return pose("explicar", self.B, expr="hablando"), ()
        p = self.B.copy(expr="feliz")
        return reach(p, "r", (lerp(620, 560, abs(math.sin(lt * 2))), 520)), ARM_R

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 4.1:
            V.grain_sack(ctx, 900, 900, 1.1, label="TRIGO")
            text_center(ctx, "→", 1120, 700, 100, WHITE, "Inter Display", outline=8, alpha=win(lt, 0.5, 0.8))
            V.bread(ctx, 1350, 700, 1.2 * back(win(lt, 0.8, 1.2)), False, lt)
            if lt > 3.2:
                V.grain_sack(ctx, 1650, 900, 1.1 * back(win(lt, 3.2, 3.5)), label="CEBADA")
        else:
            V.beer_jar(ctx, 1150, 900, 2.0 * back(win(lt, 4.1, 4.5)))
            if lt > 9.36:
                ctx.save(); ctx.translate(1600, 620)
                ctx.move_to(-60, -40); ctx.curve_to(-20, 20, 20, -60, 60, 0); ctx.set_source_rgb(0.4, 0.55, 0.3); ctx.set_line_width(14); ctx.stroke()
                ctx.restore()
                ban(ctx, 1600, 620, 130, win(lt, 9.5, 9.9))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "CERVEZA", 1250, 200, win(lt, 4.1, 4.5) * (lt < 9.36), 120, GOLD, -6)
        pop_text(ctx, "ESPESA COMO SOPA", 1250, 340, win(lt, 4.7, 5.1) * (lt < 9.36), 66, WHITE, 8, -3)
        pop_text(ctx, "MÁS SEGURA QUE EL AGUA", 1250, 200, win(lt, 9.4, 9.8), 66, (0.5, 0.85, 1.0), 8, -3)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(0.5, S.whoosh(0.3), 0.3), (0.8, S.pop(), 0.4), (3.2, S.pop(), 0.4), (4.1, S.stamp_hit(), 0.8),
                (4.7, S.pop(300, 500, 0.2), 0.4), (9.4, S.pop(), 0.4)]


class S05c(Scene):
    """Además pescado, verduras, aceite, leña y ropa: los obreros reales estaban bien pagados."""
    t0, t1, trans = 25.2, 34.1, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 4.87 else "doble_pulgar", self.B, expr="hablando" if lt < 4.87 else "feliz"), ()

    def bg(self, ctx, lt):
        V.storehouse(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        items = [("PESCADO", lambda c: V.fish(c, 0, 20, 1.0)), ("VERDURAS", lambda c: V.onion(c, 0, 30, 0.9)),
                 ("ACEITE", lambda c: V.beer_jar(c, 0, 70, 0.55, False, False)), ("LEÑA", lambda c: [V.mallet(c, -20 + k * 20, 40, 0.6, 1.5) for k in range(3)]),
                 ("ROPA", lambda c: (rounded(c, -60, -40, 120, 100, 10), c.set_source_rgb(*V.LINEN), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(3), c.stroke()))]
        for i, (s, ic) in enumerate(items):
            card(ctx, 760 + (i % 3) * 380, 330 + (i // 3) * 330, win(lt, 0.3 + i * 0.9, 0.7 + i * 0.9), s, ic, 320, 260, 34)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "BIEN PAGADOS", 1400, 900, win(lt, 4.9, 5.3), 80, (0.2, 0.6, 0.3), -5)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(0.3 + i * 0.9, S.pop(500 + i * 90, 1300), 0.4) for i in range(5)] + [(4.9, S.coins(5), 0.5)]


class S05d(Scene):
    """Pero este mes los sacos no han llegado. Ni la semana pasada. Ni la anterior. El pueblo pasa hambre."""
    t0, t1, trans = 34.1, 43.23, "glitch"
    B = Pose(x=600, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("triste" if lt < 6.7 else "encogerse", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        V.storehouse(ctx, lt, empty=ease(win(lt, 0.5, 3.0)))

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        crew(ctx, lt, [1150, 1400, 1650], 900, 1.4, "triste", "triste", -1)
        if lt > 6.7:
            for k in range(3):
                u = (lt * 0.8 + k / 3) % 1
                text_center(ctx, "GRRR", 700 + k * 40, 620 - 60 * u, 30 + 10 * u, WHITE, "Inter Display", outline=5, alpha=1 - u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LOS SACOS NO LLEGAN", 1250, 180, win(lt, 1.7, 2.1), 74, RED, 10, -3)
        V.hunger_chip(ctx, 1400, 330, 7 if lt < 4.2 else (14 if lt < 5.6 else 18), win(lt, 4.2, 4.5))
        hud(ctx, lt, "TARDE", 0.9, 0.85, 6.8, 7.6)

    def sfx(self):
        return [(0.5, S.drone(2.5, 45), 0.4), (1.7, S.stamp_hit(), 0.6), (4.2, S.pop(), 0.4), (5.6, S.pop(), 0.4), (6.7, S.boom(0.4), 0.3)]


# =============================================================================
# B06 · PELIGROS Y MEDICINA (44.8 s)
# =============================================================================
class S06a(Scene):
    """Escorpiones y cobras en el desierto; cocodrilos en el Nilo… y algo peor: hipopótamos."""
    t0, t1, trans = 0.0, 15.27, "whip"
    B = Pose(x=360, ground=920, scale=1.6)

    def jager(self, lt):
        if lt < 6.3:
            sh = 4 * math.sin(lt * 30) if lt > 3.5 else 0
            return pose("miedo" if lt > 3.5 else "explicar", self.B.copy(x=360 + sh), expr="asustado" if lt > 3.5 else "hablando"), ()
        return pose("sorpresa" if lt < 9.9 else "miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt) if lt < 6.3 else V.nile(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.3:
            V.scorpion(ctx, lerp(1900, 1000, ease(win(lt, 3.5, 4.5))), 940, 1.2, lt, -1, abs(math.sin(lt * 4)))
            V.cobra(ctx, 1500, 960, 1.2 * back(win(lt, 4.8, 5.2)), lt, -1)
        else:
            V.crocodile(ctx, 1200, 780, 1.0, lt, -1, abs(math.sin(lt * 3)) if lt < 9.9 else 0.2)
            if lt > 9.9:
                rise = ease(win(lt, 9.9, 10.6))
                V.hippo(ctx, 1450, lerp(1000, 780, rise), 1.1, lt, -1, abs(math.sin(lt * 2.5)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ESCORPIONES Y COBRAS", 1250, 180, win(lt, 3.5, 3.9) * (lt < 6.3), 70, WHITE, 10, -3)
        pop_text(ctx, "COCODRILOS", 1250, 180, win(lt, 6.3, 6.7) * (lt < 9.9), 90, (0.5, 0.85, 0.4), 12, -3)
        stamp(ctx, "HIPOPÓTAMOS", 1250, 220, win(lt, 10.0, 10.4), 100, RED, -6)
        pop_text(ctx, "MUCHO MÁS PELIGROSOS", 1250, 380, win(lt, 12.0, 12.4), 60, WHITE, 8, -3)
        hud(ctx, lt, "TARDE", 0.85, 0.78, 10.0, 10.8)

    def sfx(self):
        return [(3.5, S.glitch_sfx(0.3), 0.4), (4.8, S.whoosh(0.3), 0.3), (6.3, S.boom(0.5), 0.4), (10.0, S.stamp_hit(), 0.8), (10.0, S.boom(1.0), 0.6)]


class S06b(Scene):
    """El pueblo tenía médico del Estado: médicos de ojos, dientes, barriga… y curaban heridas con miel."""
    t0, t1, trans = 15.27, 31.1, "zoom"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("pulgar_arriba" if lt > 13.2 else "explicar", self.B, expr="feliz" if lt > 13.2 else "hablando"), ()

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.egyptian(ctx, 1600, 900, lt, 1.7, -1, "feliz", "presentar", wig=True, collar=True)
        if 8.1 < lt < 13.2:
            for i, (t, s) in enumerate(((8.1, "OJOS"), (9.5, "DIENTES"), (11.0, "BARRIGA"))):
                card(ctx, 800 + i * 280, 480, win(lt, t, t + 0.3), s, None, 240, 110, 40)
        if lt > 13.2:
            V.honey_pot(ctx, 1100, 860, 1.6 * back(win(lt, 13.2, 13.6)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÉDICO DEL ESTADO", 1150, 180, win(lt, 1.7, 2.1) * (lt < 8.1), 76, GOLD, 10, -3)
        pop_text(ctx, "DE LO MÁS AVANZADO", 1150, 300, win(lt, 4.5, 4.9) * (lt < 8.1), 60, WHITE, 8, -3)
        pop_text(ctx, "MIEL: MATA BACTERIAS", 1150, 200, win(lt, 13.6, 14.0), 70, (1.0, 0.75, 0.2), 10, -3)
        hud(ctx, lt, "TARDE", 0.78)

    def sfx(self):
        return [(1.7, S.pop(), 0.4), (4.5, S.pop(), 0.3)] + [(t, S.pop(600 + i * 120, 1400), 0.4) for i, t in enumerate((8.1, 9.5, 11.0))] + \
            [(13.2, S.clink(2200, 0.3), 0.5)]


class S06c(Scene):
    """También remedios con excrementos… incluso de cocodrilo. Y conjuros. ¿Miel… o caca de cocodrilo?"""
    t0, t1, trans = 31.1, 44.83, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.47:
            return pose("facepalm" if lt > 4.77 else "explicar", self.B, expr="asco" if lt > 4.77 else "hablando"), ()
        if lt < 12.5:
            return pose("pensando", self.B, expr="nervioso"), ()
        return pose("rezar" if False else "calma", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        V.house_interior(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)
        if lt > 12.5:
            hx, hy = world_joints(jp)["hand_r"]
            text_center(ctx, "🤞" if False else "X", hx + 10, hy - 30, 40, WHITE, "Inter Display", outline=6)

    def mid(self, ctx, lt, jp):
        if lt < 7.47:
            V10.poo(ctx, 1150, 760, 1.6 * back(win(lt, 0.3, 0.7)), lt)
            if lt > 4.77:
                V.crocodile(ctx, 1550, 900, 0.7 * back(win(lt, 4.77, 5.1)), lt, -1, 0.5)
            if lt > 5.9:
                V.papyrus(ctx, 1550, 450, 0.6 * back(win(lt, 5.9, 6.3)), 1.0, "CONJURO")
        else:
            card(ctx, 1000, 560, win(lt, 7.47, 7.8), "¿MIEL…", lambda c: V.honey_pot(c, 0, 60, 0.8), 380, 340, 40)
            card(ctx, 1500, 560, win(lt, 10.77, 11.1), "…O CACA DE COCODRILO?", lambda c: V10.poo(c, 0, 50, 1.0, lt), 460, 340, 34)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "REMEDIOS CON EXCREMENTOS", 1300, 180, win(lt, 0.3, 0.7) * (lt < 4.77), 60, WHITE, 8, -3)
        stamp(ctx, "¡DE COCODRILO!", 1300, 200, win(lt, 4.77, 5.2) * (lt < 7.47), 90, RED, -6)
        pop_text(ctx, "CRUZA LOS DEDOS", 1250, 900, win(lt, 12.6, 13.0), 70, GOLD, 10, -3)
        hud(ctx, lt, "TARDE", 0.78)

    def sfx(self):
        return [(0.3, S.pop(200, 400, 0.15), 0.5), (4.77, S.stamp_hit(), 0.7), (5.9, S.whoosh(0.4), 0.4),
                (7.47, S.pop(), 0.4), (10.77, S.pop(200, 400, 0.15), 0.5), (12.6, S.pop(900, 1600), 0.4)]


# =============================================================================
# B07 · LA HUELGA (42.1 s)
# =============================================================================
class S07a(Scene):
    """18 días sin cobrar. Los obreros dejan las herramientas, salen del pueblo y se sientan tras los templos."""
    t0, t1, trans = 0.0, 12.97, "glitch"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.1:
            return pose("enfadado" if False else "jarras", self.B, expr="enfadado"), ()
        if lt < 10.0:
            x = lerp(420, 700, win(lt, 7.1, 10.0))
            return walk(self.B.copy(x=x), lt * 1.3, 1), ()
        return pose("brazos_cruzados", self.B.copy(x=700), expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.valley_kings(ctx, lt) if lt < 10.0 else V.temple(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 10.0:
            crew(ctx, lt, [1100, 1350, 1600], 900, 1.5, "enfadado", "jarras" if lt < 7.1 else "brazos_cruzados", -1)
            if lt > 7.1:
                V.tools_down(ctx, 1350, 900, 1.0)
        else:
            for k, x in enumerate((1050, 1250, 1450, 1650)):
                V.egyptian(ctx, x, 900, lt, 1.4, -1, "enfadado", "brazos_cruzados", KILTS[k % 3])

    def ui(self, ctx, lt, jp):
        V.hunger_chip(ctx, 1300, 200, 18, win(lt, 0.2, 0.5))
        pop_text(ctx, "HERRAMIENTAS AL SUELO", 1300, 340, win(lt, 7.1, 7.5) * (lt < 10.0), 64, WHITE, 8, -3)
        pop_text(ctx, "SENTADOS TRAS LOS TEMPLOS", 1300, 340, win(lt, 10.1, 10.5), 60, GOLD, 8, -3)
        hud(ctx, lt, "TARDE", 0.78)

    def sfx(self):
        return [(0.2, S.drone(2.0, 45), 0.4), (7.1, S.clink(900, 0.3), 0.6), (7.3, S.clink(700, 0.3), 0.5), (10.1, S.boom(0.5), 0.4)]


class S07b(Scene):
    """Un papiro de Turín cuenta lo que gritaban: «¡Tenemos hambre! ¡Han pasado 18 días!». No volverían sin paga."""
    t0, t1, trans = 12.97, 22.97, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.temple(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 3.0:
            V.papyrus(ctx, 960, 520, 1.6, ease(win(lt, 0.2, 0.9)), "PAPIRO DE TURÍN")
        else:
            up = abs(math.sin(lt * 4))
            for k, x in enumerate((360, 620, 880, 1140, 1400, 1660)):
                nm = "celebrar" if (k + int(lt * 4)) % 2 == 0 else "stop"
                V.egyptian(ctx, x, 900 - 10 * up * (k % 2), lt, 1.3, 1 if k < 3 else -1, "gritando", nm, KILTS[k % 3])
            p = pose("stop", Pose(x=960, ground=1000, scale=1.4), expr="gritando")
            draw_jager(ctx, p); dress(ctx, p)

    def ui(self, ctx, lt, jp):
        V.protest_bubble(ctx, 960, 220, win(lt, 3.06, 3.4))
        pop_text(ctx, "¡18 DÍAS!", 960, 400, win(lt, 4.3, 4.6) * (lt < 7.0), 90, RED, 12, -3)
        pop_text(ctx, "SIN PAGA, NO VOLVEMOS", 960, 400, win(lt, 7.0, 7.4), 64, WHITE, 10, -3)
        hud(ctx, lt, "TARDE", 0.78)

    def sfx(self):
        return [(0.2, S.whoosh(0.6), 0.4), (3.06, S.boom(0.8), 0.6), (3.2, S.drone(1.5, 110), 0.3), (4.3, S.stamp_hit(), 0.6), (7.0, S.pop(), 0.4)]


class S07c(Scene):
    """Los escribas intentaron calmarlos, pero volvieron a salir una y otra vez. Y al final… las raciones."""
    t0, t1, trans = 22.97, 32.07, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.33:
            return pose("brazos_cruzados", self.B, expr="enfadado"), ()
        return pose("celebrar", self.B.copy(hip_lift=abs(math.sin(lt * 7)) * 18), expr="estrella"), ()

    def bg(self, ctx, lt):
        V.temple(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 7.33:
            V.egyptian(ctx, 1500, 900, lt, 1.6, -1, "nervioso", "calma", wig=True, collar=True)
            for k in range(3):
                x = 800 + k * 150 + 30 * math.sin(lt * 2 + k)
                V.egyptian(ctx, x, 900, lt, 1.3, 1, "enfadado", "stop", KILTS[k])
        else:
            for i in range(4):
                u = win(lt, 7.4 + i * 0.2, 7.9 + i * 0.2)
                y = lerp(-200, 900, ease_out(u)) if u > 0 else -400
                V.grain_sack(ctx, 900 + i * 250, y, 1.1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡CALMA, CALMA!", 1500, 300, win(lt, 0.3, 0.7) * (lt < 3.0), 60, WHITE, 8, -3)
        pop_text(ctx, "…UNA Y OTRA VEZ", 1250, 200, win(lt, 3.0, 3.4) * (lt < 6.26), 70, GOLD, 10, -3)
        pop_text(ctx, "Y AL FINAL…", 1250, 200, win(lt, 6.26, 6.6) * (lt < 7.33), 80, WHITE, 10, -3)
        stamp(ctx, "¡RACIONES!", 1300, 260, win(lt, 7.4, 7.8), 110, (0.2, 0.6, 0.3), -6)
        hud(ctx, lt, "OCASO", 0.78, 0.85, 7.4, 8.2)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (3.0, S.pop(), 0.4), (6.26, S.riser(1.0), 0.4)] + \
            [(7.6 + i * 0.2, S.boom(0.3), 0.4) for i in range(4)] + [(7.4, S.coins(6), 0.5)]


class S07d(Scene):
    """Es la primera huelga registrada de la historia. Hace más de 3.000 años: sin sueldo, no hay trabajo."""
    t0, t1, trans = 32.07, 42.11, "zoom"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("victoria" if lt < 4.0 else "stop", self.B, expr="guino" if lt < 4.0 else "chulo"), ()

    def bg(self, ctx, lt):
        V.temple(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.papyrus(ctx, 1350, 620, 1.1, 1.0, "¡TENEMOS HAMBRE!")

    def ui(self, ctx, lt, jp):
        V.strike_chip(ctx, 1300, 200, win(lt, 0.2, 0.6))
        pop_text(ctx, "HACE +3.000 AÑOS", 1300, 340, win(lt, 4.0, 4.4) * (lt < 8.0), 70, WHITE, 10, -3)
        stamp(ctx, "SIN SUELDO, NO HAY TRABAJO", 1250, 900, win(lt, 8.0, 8.4), 60, RED, -4)
        hud(ctx, lt, "OCASO", 0.85)

    def sfx(self):
        return [(0.2, S.boom(1.0), 0.7), (0.2, S.coins(5), 0.4), (4.0, S.pop(), 0.4), (8.0, S.stamp_hit(), 0.8)]


# =============================================================================
# B08 · EL GATO Y LA MOMIA (47.4 s)
# =============================================================================
class S08a(Scene):
    """En la puerta te espera el gato. Eran sagrados, de la diosa Bastet. Matar uno podía costarte la vida."""
    t0, t1, trans = 0.0, 15.3, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 10.77:
            return pose("saludo" if lt < 3.7 else "enamorado", self.B, expr="feliz" if lt < 3.7 else "enamorado"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt, sun_y=560, dusk=0.8)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.cat(ctx, 1100, 900, 1.1, lt, -1)
        if 6.3 < lt < 10.77:
            ctx.save(); ctx.translate(1500, 500); k = back(win(lt, 6.3, 6.7)); ctx.scale(k, k)
            V.cat(ctx, 0, 200, 1.5, lt, -1, (0.15, 0.13, 0.12))
            ctx.restore()
        if lt > 10.77:
            V12.skull(ctx, 1500, 420, 1.6 * back(win(lt, 10.9, 11.3)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GATOS SAGRADOS", 1300, 180, win(lt, 3.7, 4.1) * (lt < 10.77), 84, GOLD, 10, -3)
        pop_text(ctx, "DIOSA BASTET", 1500, 300, win(lt, 6.3, 6.7) * (lt < 10.77), 60, WHITE, 8, -3)
        pop_text(ctx, "MATAR UN GATO = …", 1300, 180, win(lt, 10.8, 11.2), 80, RED, 10, -3)
        hud(ctx, lt, "OCASO", 0.85)

    def sfx(self):
        return [(1.4, S.pop(900, 1600), 0.4), (3.7, S.pop(), 0.4), (6.3, S.clink(2600, 0.4), 0.4), (10.9, S.boom(0.8), 0.6)]


class S08b(Scene):
    """¿Y si mueres hoy? Momificación: fuera órganos, natrón durante semanas y vendas. Unos setenta días."""
    t0, t1, trans = 15.3, 33.2, "zoom"
    B = Pose(x=300, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("miedo" if lt < 1.5 else "explicar", self.B, expr="asustado" if lt < 1.5 else "hablando"), ()

    def bg(self, ctx, lt):
        V.embalming(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.mummy(ctx, 960, 640, 1.0, lt, ease(win(lt, 8.0, 14.0)), lying=True)
        if lt > 7.7:
            for i, h in enumerate(("humano", "babuino", "chacal", "halcon")):
                V.canopic_jar(ctx, 1450 + i * 120, 900, 0.7 * back(win(lt, 7.7 + i * 0.2, 8.0 + i * 0.2)), h)
        if 11.0 < lt < 14.0:
            V.salt_pinch(ctx, 960, 400, win(lt, 11.0, 13.0), lt)
        V.egyptian(ctx, 760, 900, lt, 1.4, 1, "neutral", "explicar_uno", wig=True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y SI MUERES HOY?", 1100, 180, win(lt, 0.0, 0.4) * (lt < 6.2), 84, WHITE, 10, -3)
        pop_text(ctx, "MOMIFICACIÓN", 1100, 180, win(lt, 6.2, 6.6) * (lt < 11.0), 90, GOLD, 12, -3)
        pop_text(ctx, "NATRÓN (UNA ESPECIE DE SAL)", 1100, 180, win(lt, 11.0, 11.4) * (lt < 15.1), 56, WHITE, 8, -3)
        stamp(ctx, "70 DÍAS", 1100, 200, win(lt, 15.1, 15.5), 110, RED, -6)
        hud(ctx, lt, "NOCHE", 0.85, night=True)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (6.2, S.pop(), 0.4)] + [(7.7 + i * 0.2, S.pop(400 + i * 100, 1000), 0.3) for i in range(4)] + \
            [(8.0, S.whoosh(1.0), 0.3), (11.0, S.clink(3000, 0.2), 0.4), (15.1, S.stamp_hit(), 0.8)]


class S08c(Scene):
    """El cerebro, según los griegos, por la nariz con un gancho. El corazón se queda: se pesará contra una pluma."""
    t0, t1, trans = 33.2, 42.87, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.1:
            return pose("asco" if False else "facepalm", self.B, expr="asco"), ()
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.embalming(ctx, lt) if lt < 6.07 else V.judgement_hall(ctx, lt)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)
        if lt < 4.1:
            hx, hy = world_joints(jp)["head"]
            V.hook(ctx, hx + 60, hy + 40 + 20 * math.sin(lt * 5), 0.9, -0.4)

    def mid(self, ctx, lt, jp):
        if 4.1 < lt < 6.07:
            V.heart(ctx, 1250, 520, 2.0 * back(win(lt, 4.1, 4.5)) * (1 + 0.08 * math.sin(lt * 8)))
        elif lt >= 6.07:
            V.scale_balance(ctx, 1300, 900, 1.0, 0.0, lambda c, x, y: V.heart(c, x, y - 30, 0.9),
                            lambda c, x, y: V.feather(c, x, y - 40, 1.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CEREBRO: POR LA NARIZ", 1300, 180, win(lt, 0.2, 0.6) * (lt < 4.1), 70, WHITE, 10, -3)
        pop_text(ctx, "(SEGÚN LOS GRIEGOS)", 1300, 290, win(lt, 1.0, 1.4) * (lt < 4.1), 46, WHITE, 6, -3)
        pop_text(ctx, "EL CORAZÓN SE QUEDA", 1300, 180, win(lt, 4.1, 4.5) * (lt < 6.07), 70, (1, 0.5, 0.5), 10, -3)
        pop_text(ctx, "CORAZÓN VS. PLUMA", 1300, 160, win(lt, 6.1, 6.5), 70, GOLD, 10, -3)
        hud(ctx, lt, "NOCHE", 0.85, night=True)

    def sfx(self):
        return [(0.2, S.glitch_sfx(0.4), 0.4), (4.1, S.boom(0.4), 0.4), (6.07, S.whoosh(0.6), 0.4), (6.3, S.clink(1800, 0.5), 0.5)]


class S08d(Scene):
    """Si pesaba más que la pluma, un monstruo con cabeza de cocodrilo se lo comía."""
    t0, t1, trans = 42.87, 47.39, "glitch"
    show_jager = False

    def bg(self, ctx, lt):
        V.judgement_hall(ctx, lt)

    def mid(self, ctx, lt, jp):
        tilt = -0.25 * ease(win(lt, 0.3, 1.2))
        eaten = lt > 3.0
        V.scale_balance(ctx, 800, 900, 1.0, tilt, None if eaten else (lambda c, x, y: V.heart(c, x, y - 30, 0.9 * (1 + 0.6 * ease(win(lt, 0.2, 1.2)))))
                        , lambda c, x, y: V.feather(c, x, y - 40, 1.0))
        V.ammit(ctx, lerp(2100, 1450, ease(win(lt, 1.2, 2.2))), 1000, 1.1, lt, -1, abs(math.sin(lt * 6)) if lt < 3.2 else 0.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿PESA MÁS?", 960, 180, win(lt, 0.2, 0.5) * (lt < 2.2), 90, WHITE, 12, -3)
        stamp(ctx, "¡ÑAM!", 1350, 300, win(lt, 3.0, 3.3), 130, RED, -8)
        hud(ctx, lt, "NOCHE", 0.85, night=True)

    def sfx(self):
        return [(0.3, S.clink(900, 0.6), 0.5), (1.2, S.drone(1.5, 40), 0.5), (3.0, S.stamp_hit(), 0.9), (3.0, S.boom(0.8), 0.6)]


# =============================================================================
# VEREDICTO (52.4 s)
# =============================================================================
class V_Recuento(Scene):
    """Pan con arena, cabeza rapada, ojos pintados, roca a la luz de una lámpara, escorpiones… y la primera huelga."""
    t0, t1, trans = 0.0, 13.1, "open"
    B = Pose(x=360, ground=900, scale=1.7)
    ITEMS = [(1.3, "PAN CON ARENA", lambda c, lt: V.bread(c, 0, 10, 0.6, True, lt)),
             (3.4, "CABEZA RAPADA", lambda c, lt: V.razor(c, 0, -10, 0.6)),
             (5.0, "OJOS PINTADOS", lambda c, lt: V.kohl_pot(c, 0, 50, 0.6)),
             (6.6, "ROCA Y LÁMPARA", lambda c, lt: V.oil_lamp(c, -10, 30, 0.7, lt)),
             (8.6, "ESCORPIONES", lambda c, lt: V.scorpion(c, 0, 10, 0.6, lt)),
             (10.2, "1.ª HUELGA", lambda c, lt: V.papyrus(c, 0, 10, 0.3, 1.0, None, False))]

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.deir_el_medina(ctx, lt, sun_y=600, dusk=0.9)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i, (t, s, ic) in enumerate(self.ITEMS):
            card(ctx, 820 + (i % 3) * 370, 340 + (i // 3) * 330, win(lt, t, t + 0.3), s, lambda c, ic=ic: ic(c, lt), 330, 270, 32)
            check(ctx, 940 + (i % 3) * 370, 230 + (i // 3) * 330, 0.7, win(lt, t + 0.3, t + 0.6))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "NOCHE", 0.85, night=True)

    def sfx(self):
        return [(t, S.pop(500 + i * 90, 1300), 0.4) for i, (t, _, _) in enumerate(self.ITEMS)]


class V_Veredicto(Scene):
    """¿Sobrevivirías? Siendo obrero real, probablemente sí: bien pagado, con médico, sabías leer. Pero sin dientes y con hambre."""
    t0, t1, trans = 13.1, 28.73, "zoom"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 1.3:
            return pose("pensando", self.B, expr="pensativo"), ()
        if lt < 11.9:
            return pose("celebrar" if lt < 5.1 else "contar", self.B, expr="estrella" if lt < 5.1 else "hablando"), ()
        return pose("encogerse", self.B, expr="aburrido"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=7, show_meter=False)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if 5.1 < lt < 11.9:
            for i, (t, s) in enumerate(((5.2, "BIEN PAGADO"), (7.0, "CON MÉDICO"), (8.8, "SABÍA LEER"))):
                card(ctx, 1300, 380 + i * 150, win(lt, t, t + 0.3), s, None, 520, 110, 46)
                check(ctx, 1620, 380 + i * 150, 0.8, win(lt, t + 0.2, t + 0.5))
        if lt > 11.9:
            V.tooth(ctx, 1150, 560, 1.8 * back(win(lt, 12.0, 12.4)), 1.0)
            V.hunger_chip(ctx, 1550, 560, 18, win(lt, 13.0, 13.3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS?", 1300, 180, win(lt, 0.0, 0.3) * (lt < 1.3), 100, WHITE, 12, -3)
        stamp(ctx, "PROBABLEMENTE SÍ", 1300, 200, win(lt, 1.3, 1.7) * (lt < 11.9), 90, (0.2, 0.6, 0.3), -5)
        pop_text(ctx, "ESO SÍ…", 1300, 200, win(lt, 11.2, 11.5), 90, GOLD, 12, -3)
        hud(ctx, lt, "NOCHE", 0.85, night=True)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.3, S.stamp_hit(), 0.8), (1.4, S.coins(6), 0.4)] + \
            [(t, S.pop(), 0.4) for t in (5.2, 7.0, 8.8)] + [(11.2, S.pop(), 0.4), (12.0, S.glitch_sfx(0.4), 0.4)]


class V_Legado(Scene):
    """Gracias a esos obreros y sus trozos de cerámica sabemos cómo vivía la gente normal, no solo los faraones."""
    t0, t1, trans = 28.73, 37.9, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.tomb_interior(ctx, lt, 0.9, 1.0)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i in range(7):
            u = back(win(lt, 0.4 + i * 0.25, 0.7 + i * 0.25))
            if u > 0:
                V.ostracon(ctx, 900 + (i % 4) * 260, 420 + (i // 4) * 300, 0.6 * u, 4, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MILES DE APUNTES", 1300, 160, win(lt, 0.6, 1.0) * (lt < 5.0), 80, GOLD, 10, -3)
        pop_text(ctx, "LA GENTE NORMAL", 1300, 160, win(lt, 5.0, 5.4), 80, WHITE, 10, -3)
        pop_text(ctx, "(NO SOLO FARAONES)", 1300, 270, win(lt, 6.4, 6.8), 56, GOLD, 8, -3)
        hud(ctx, lt, "NOCHE", 0.85, night=True)

    def sfx(self):
        return [(0.4 + i * 0.25, S.clink(1200 + i * 150, 0.2), 0.3) for i in range(7)] + [(5.0, S.pop(), 0.4)]


class V_CTA(Scene):
    """Like (pesa menos que una pluma), suscríbete (aquí no hay huelga) y elige: Oeste, samuráis o Grecia. Me pido gato."""
    t0, t1, trans = 37.9, 52.35, "zoom"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.3:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.3, 0.9))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 6.9:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.5, 4.1))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 11.8:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("senalarse", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=7, show_meter=False)

    def front(self, ctx, lt, jp):
        dress(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 3.3:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
            V.feather(ctx, 1450, 420 + 20 * math.sin(lt * 3), 1.4 * back(win(lt, 1.2, 1.6)))
        elif lt < 6.9:
            P.sub_button(ctx, 1280, 560, win(lt, 3.3, 3.6), win(lt, 4.0, 4.2))
        elif lt < 11.8:
            for i, s in enumerate(("LEJANO OESTE", "JAPÓN SAMURÁI", "ANTIGUA GRECIA")):
                u = back(win(lt, 7.1 + i * 0.8, 7.5 + i * 0.8))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(960 + i * 380, 560); ctx.scale(u, u)
                rounded(ctx, -175, -60, 350, 120, 24); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 36, INK, "Inter Display", outline=0)
                ctx.restore()
        else:
            V.cat(ctx, 1400, 900, 1.2 * back(win(lt, 13.1, 13.4)), lt, -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PESA MENOS QUE UNA PLUMA", 1250, 300, win(lt, 1.2, 1.6) * (lt < 3.3), 56, GOLD, 8, -3)
        pop_text(ctx, "AQUÍ NO HACEMOS HUELGA", 1280, 340, win(lt, 4.3, 4.7) * (lt < 6.9), 56, GOLD, 8, -3)
        pop_text(ctx, "PRÓXIMO «¿SOBREVIVIRÍAS…?»", 1300, 300, win(lt, 6.9, 7.3) * (lt < 11.8), 60, WHITE, 8, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 11.8, 12.1), 110, GOLD, 12, -4)
        pop_text(ctx, "…ME PIDO GATO", 1350, 340, win(lt, 13.1, 13.5), 70, WHITE, 10, -3)
        if lt > 14.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 14.0, 14.45)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.3, S.pop(), 0.4), (4.0, S.pop(900, 1600), 0.6)] + \
            [(7.1 + i * 0.8, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(11.8, S.boom(0.5), 0.4), (13.1, S.pop(900, 1600), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz13/b00_gancho.mp3", "salida/v13_gancho.mp4", [G_Despierta(), G_Casa(), G_Obrero(), G_Avance(), G_Pregunta()]),
    "b01": ("salida/voz13/b01.mp3", "salida/v13_b01.mp4", [S01a(), S01b(), S01c(), S01d(), S01e()]),
    "b02": ("salida/voz13/b02.mp3", "salida/v13_b02.mp4", [S02a(), S02b(), S02c(), S02d()]),
    "b03": ("salida/voz13/b03.mp3", "salida/v13_b03.mp4", [S03a(), S03b(), S03c(), S03d()]),
    "b04": ("salida/voz13/b04.mp3", "salida/v13_b04.mp4", [S04a(), S04b(), S04c(), S04d()]),
    "b05": ("salida/voz13/b05.mp3", "salida/v13_b05.mp4", [S05a(), S05b(), S05c(), S05d()]),
    "b06": ("salida/voz13/b06.mp3", "salida/v13_b06.mp4", [S06a(), S06b(), S06c()]),
    "b07": ("salida/voz13/b07.mp3", "salida/v13_b07.mp4", [S07a(), S07b(), S07c(), S07d()]),
    "b08": ("salida/voz13/b08.mp3", "salida/v13_b08.mp4", [S08a(), S08b(), S08c(), S08d()]),
    "b99": ("salida/voz13/b99_veredicto.mp3", "salida/v13_b99.mp4", [V_Recuento(), V_Veredicto(), V_Legado(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
