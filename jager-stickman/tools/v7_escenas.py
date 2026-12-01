"""Vídeo 7 · ¿Sobrevivirías un día como pirata?

Uso: python3 tools/v7_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v4_comun import ARM_L, ARM_R, ARMS, S, Scene, check, flies, hop, main, stink  # noqa: E402
from jager import Pose, Trayecto, dance, laugh, pose, reach, run, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3, v4 as V4, v5 as V5, v7 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win)

M.MUSIC = "jiga_pirata"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
GREEN = (0.4, 0.95, 0.5)
KINDS = ("harapos", "herrero", "jersey", "carnicero")


def hud(ctx, lt, hour, life, life_to=None, t0=0.0, t1=0.6, night=False):
    V.bell_chip(ctx, 210, 80, hour, night)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def crew(ctx, lt, xs, ground=900, s=1.3, expr="feliz", name=None, facing=-1):
    for k, x in enumerate(xs):
        V.pirate(ctx, x, ground, lt, s, facing, expr, name, KINDS[k % 4], hat=k % 2 == 0,
                 bandana=None if k % 2 == 0 else ((0.8, 0.1, 0.1), (0.15, 0.3, 0.7))[k % 4 // 2],
                 patch=k == 1, beard=(0.3, 0.2, 0.1) if k == 2 else None)


def jager_hat(ctx, jp):
    jj = world_joints(jp)
    hx, hy = jj["head"]
    r = 46 * jp.scale / 1.9 * 1.25
    V.tricorn(ctx, hx, hy - r * 0.8, r / 50)


# =============================================================================
# GANCHO (39.9 s)
# =============================================================================
class G_Hamaca(Scene):
    """Hamaca, brea, ron y sudor de cien hombres. Caribe, 1720. Eres un pirata."""
    t0, t1, trans = 0.0, 14.0, "open"
    B = Pose(x=760, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.6:
            return pose("bostezar" if lt < 2.9 else "facepalm", self.B, expr="bostezo" if lt < 2.9 else "asco"), ()
        return pose("celebrar" if lt > 12.2 else "sorpresa", self.B, expr="estrella" if lt > 12.2 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.4) if lt < 7.6 else V.cubierta(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.6:
            for k in range(4):
                V.hammock(ctx, 300 + k * 450 if k < 2 else 1300 + (k - 2) * 450, 300 + (k % 2) * 60, 320, lt + k, True)
            stink(ctx, 760, 420, lt, 4, (0.5, 0.55, 0.3))

    def front(self, ctx, lt, jp):
        if lt > 12.2:
            jager_hat(ctx, jp)

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((2.9, "BREA"), (3.8, "RON"), (4.6, "SUDOR ×100"))):
            pop_text(ctx, s, 1300 + i * 200, 600, win(lt, t, t + 0.3) * (lt < 7.6), 50, WHITE, 8, -3)
        pop_text(ctx, "CARIBE · 1720", 1300, 180, win(lt, 7.7, 8.1), 90, GOLD, 12, -4)
        stamp(ctx, "PIRATA", 1300, 330, win(lt, 12.3, 12.7), 110, RED, -6)
        hud(ctx, lt, "06:00", 1.0)

    def sfx(self):
        return [(0.2, S.pop(200, 400, 0.1), 0.3)] + [(t, S.pop(), 0.3) for t in (2.9, 3.8, 4.6)] + [(7.6, S.whoosh(0.6), 0.5),
                                                                                                    (12.3, S.stamp_hit(), 0.8)]


class G_Mitos(Scene):
    """No: no entierras tesoros, nadie camina por la tabla, y el «¡Arrr!»... tampoco."""
    t0, t1, trans = 14.0, 21.9, "glitch"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("stop", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.isla(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        items = ((0.0, lambda c: V.treasure_chest(c, 0, 80, 0.9, 0.5, lt)), (2.3, lambda c: V.plank(c, -160, 0, 320, 30)),
                 (4.5, lambda c: text_center(c, "¡ARRR!", 0, 30, 90, WHITE, "Inter Display", outline=8)))
        for k, (t, f) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x = 1000 + k * 330
            ctx.save(); ctx.translate(x, 500); ctx.scale(u, u); f(ctx); ctx.restore()
            v3.ban_sign(ctx, x, 480, 140, win(lt, t + 0.6, t + 1.0))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "06:00", 1.0)

    def sfx(self):
        return [(t + 0.6, S.stamp_hit(), 0.6) for t in (0.0, 2.3, 4.5)]


class G_Lista(Scene):
    """Votar al capitán, contrato con seguro, galletas con gusanos y el pirata más temido... que no mataba."""
    t0, t1, trans = 21.9, 34.7, "zoom"
    B = Pose(x=330, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 6.3 else "flipando", self.B, expr="hablando" if lt < 6.3 else "flipando"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        items = ((0.2, "VOTAR AL CAPITÁN"), (1.6, "SEGURO MÉDICO"), (3.8, "GALLETAS CON GUSANOS"), (6.3, "EL MÁS TEMIDO"))
        for k, (t, s) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x, y = 900 + (k % 2) * 560, 300 + (k // 2) * 360
            ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
            rounded(ctx, -230, -140, 460, 280, 20); ctx.set_source_rgb(0.95, 0.90, 0.78); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            if k == 0:
                V.ballot(ctx, 0, 60, 1.2, 12)
            elif k == 1:
                V.compensation_table(ctx, 0, 0, 0.35)
            elif k == 2:
                V.hardtack(ctx, 0, 0, 1.6, 1.0, lt)
            else:
                ctx.save(); ctx.scale(0.55, 0.55)
                V.pirate(ctx, 0, 220, lt, 1.3, 1, "enfadado", kind="herrero", beard=(0.08, 0.08, 0.09), braids=True)
                ctx.restore()
            ctx.restore()
            text_center(ctx, s, x, y + 135, 36, WHITE, "Inter Display", outline=6, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "06:00", 1.0)

    def sfx(self):
        return [(t, S.pop(400 + k * 100, 1100), 0.5) for k, t in enumerate((0.2, 1.6, 3.8, 6.3))]


class G_Titulo(Scene):
    """¿Sobrevivirías un día como pirata?"""
    t0, t1, trans = 34.7, 39.9, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 1.6 else "chulo", self.B, expr="pensativo" if lt < 1.6 else "chulo"), ()

    def bg(self, ctx, lt):
        V.caribe(ctx, lt)
        V.ship_side(ctx, 1350, 780, 0.9, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS", 1250, 160, win(lt, 1.6, 2.0), 100, WHITE, 12, -4)
        pop_text(ctx, "UN DÍA COMO", 1250, 280, win(lt, 2.0, 2.4), 80, WHITE, 10, -4)
        pop_text(ctx, "PIRATA?", 1250, 410, win(lt, 2.4, 2.8), 140, GOLD, 14, -4)
        hud(ctx, lt, "06:00", 1.0)
        if lt > 4.8:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.8, 5.15)); ctx.paint()

    def sfx(self):
        return [(1.6, S.boom(0.8), 0.6), (2.0, S.pop(), 0.4), (2.4, S.boom(1.0), 0.7)]


# =============================================================================
# BLOQUE 1 · DEMOCRACIA PIRATA (51.5 s)
# =============================================================================
class D_Voto(Scene):
    """Barco democrático: el capitán se elegía votando... y se le podía echar votando."""
    t0, t1, trans = 0.0, 14.8, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 5.7:
            return pose("explicar", self.B, expr="hablando"), ()
        p = self.B.copy(expr="feliz")
        return reach(p, "r", (620, 380)).copy(hand_r="abierta"), ARM_R

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        hands = lt > 5.7
        for k in range(5):
            x = 900 + k * 180
            p = Pose(x=x, ground=900, scale=1.3, facing=-1, expr="feliz")
            if hands and (k < 4 or lt > 11.5):
                jj = world_joints(p)
                p = reach(p, "l", (jj["shoulder_l"][0], jj["shoulder_l"][1] - 160))
            draw_extra(ctx, p, KINDS[k % 4])
        cap_x = 1750
        if lt > 11.5:
            cap_x = lerp(1750, 2300, ease(win(lt, 12.5, 14.0)))
        V.pirate(ctx, cap_x, 900, lt, 1.6, -1, "asustado" if lt > 11.5 else "chulo", "jarras" if lt < 11.5 else "miedo",
                 "amo", beard=(0.4, 0.25, 0.12))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DEMOCRACIA PIRATA", 1250, 140, win(lt, 1.4, 1.8) * (lt < 5.7), 76, GOLD, 10, -3)
        n = int(lerp(0, 12, win(lt, 6.0, 8.0)))
        if 5.7 < lt < 11.5:
            V.ballot(ctx, 1300, 560, 1.2, n)
        pop_text(ctx, "¡FUERA!", 1600, 300, win(lt, 11.6, 11.9), 100, RED, 12, 5)
        hud(ctx, lt, "06:30", 1.0)

    def sfx(self):
        return [(1.4, S.pop(), 0.4)] + [(6.0 + k * 0.17, S.pop(800, 1200, 0.04), 0.2) for k in range(12)] + \
            [(11.6, S.stamp_hit(), 0.8), (12.5, S.whoosh(0.8), 0.5)]


class D_Intendente(Scene):
    """El capitán manda en combate. El intendente reparte comida, botín y castigos: capitán y gerente."""
    t0, t1, trans = 14.8, 29.7, "whip"
    B = Pose(x=360, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("presentar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.pirate(ctx, 1000, 900, lt, 1.7, -1, "enfadado", "senalar_izq" if lt < 3.3 else "chulo", "amo", beard=(0.4, 0.25, 0.12))
        if lt > 3.3:
            V.pirate(ctx, 1500, 900, lt, 1.7, -1, "pensativo", "contar", "dickens", hat=False, bandana=(0.15, 0.3, 0.7))
            V.barrel(ctx, 1720, 900, 0.9, "BOTÍN")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CAPITÁN: EL COMBATE", 1000, 260, win(lt, 0.3, 0.7), 46, GOLD, 8, -3)
        pop_text(ctx, "INTENDENTE", 1500, 260, win(lt, 6.6, 7.0), 56, GOLD, 8, -3)
        for i, (t, s) in enumerate(((7.5, "COMIDA"), (8.5, "BOTÍN"), (9.5, "CASTIGOS"))):
            pop_text(ctx, s, 1500, 140 + i * 80, win(lt, t, t + 0.3) * (lt < 12.1), 54, WHITE, 8, -3)
        pop_text(ctx, "CAPITÁN + GERENTE", 1250, 160, win(lt, 12.1, 12.5), 76, GOLD, 10, -3)
        hud(ctx, lt, "07:00", 1.0)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (6.6, S.pop(), 0.4)] + [(t, S.pop(700, 1000), 0.3) for t in (7.5, 8.5, 9.5)] + [(12.1, S.coins(3), 0.4)]


class D_Articulos(Scene):
    """Los artículos: sin peleas, luces fuera a las ocho, armas limpias y reparto claro. Capitán 2 partes, resto 1."""
    t0, t1, trans = 29.7, 51.55, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.2:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (680, 640)).copy(hand_r="puno"), ARM_R
        return pose("contar" if lt < 18 else "flipando", self.B, expr="hablando" if lt < 18 else "estrella"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        if lt < 9.2:
            jj = world_joints(jp)
            ctx.move_to(jj["hand_r"][0], jj["hand_r"][1]); ctx.line_to(jj["hand_r"][0] + 50, jj["hand_r"][1] - 40)
            ctx.set_source_rgb(0.9, 0.9, 0.95); ctx.set_line_width(4); ctx.stroke()

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 0.3, 0.8))
        ctx.save(); ctx.translate(1200, 500); ctx.scale(u, u)
        ctx.rectangle(-280, -330, 560, 660); ctx.set_source_rgb(0.93, 0.85, 0.65); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        text_center(ctx, "ARTÍCULOS", 0, -260, 54, (0.4, 0.15, 0.05), "Inter Display", outline=0)
        rules = (("✗ PELEAS A BORDO", 4.5), ("LUCES FUERA: 20:00", 5.8), ("ARMAS LIMPIAS", 7.2), ("REPARTO DEL BOTÍN", 9.2))
        for i, (s, t) in enumerate(rules):
            text_center(ctx, s, 0, -150 + i * 70, 34, INK, "Inter Display", outline=0, alpha=win(lt, t, t + 0.3))
        if lt > 11.9:
            for i in range(7):
                w = 2 if i == 0 else 1
                h = 60 * w * win(lt, 11.9 + i * 0.2, 12.4 + i * 0.2)
                x = -220 + i * 70
                rounded(ctx, x, 260 - h, 50, h + 1, 6); ctx.set_source_rgb(*(GOLD if i == 0 else (0.5, 0.75, 0.4))); ctx.fill()
            text_center(ctx, "CAP.", -195, 300, 22, INK, "Inter Display", outline=0)
        for k in range(min(8, int(max(0, lt - 0.8) * 2))):                # firmas
            ctx.move_to(-230 + (k % 4) * 120, 120 + (k // 4) * 50); ctx.curve_to(-200 + (k % 4) * 120, 100 + (k // 4) * 50,
                                                                                -170 + (k % 4) * 120, 140 + (k // 4) * 50,
                                                                                -140 + (k % 4) * 120, 115 + (k // 4) * 50)
            ctx.set_source_rgb(0.2, 0.2, 0.4); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "+ JUSTO QUE LA MARINA", 1250, 960, win(lt, 15.9, 16.3) * (lt < 18.2), 60, GREEN, 8, -3)
        pop_text(ctx, "¡Y UN SEGURO!", 1250, 960, win(lt, 18.3, 18.7), 80, GOLD, 10, -3)
        hud(ctx, lt, "07:30", 1.0)

    def sfx(self):
        return [(0.3, S.pop(300, 1300, 0.15), 0.5)] + [(0.8 + k * 0.5, S.whoosh(0.15), 0.2) for k in range(8)] + \
            [(t, S.pop(), 0.35) for t in (4.5, 5.8, 7.2, 9.2)] + [(11.9, S.coins(6), 0.4), (18.3, S.boom(0.6), 0.5)]


# =============================================================================
# BLOQUE 2 · SEGURO, PARCHE Y PATA DE PALO (54.2 s)
# =============================================================================
class S_Seguro(Scene):
    """Indemnización: unos 800 por el brazo derecho, menos por el izquierdo, menos por un dedo o un ojo."""
    t0, t1, trans = 0.0, 17.8, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("senalar" if lt < 14.3 else "flipando", self.B, expr="sorprendido" if lt < 14.3 else "estrella"), ()

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.2)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.compensation_table(ctx, 1250, 520, 1.1 * back(win(lt, 0.3, 0.8)) + 0.01, win(lt, 4.7, 12.0))
        if lt > 7.0:
            V5.coin(ctx, 1700, 860, 40); V5.coin(ctx, 1760, 880, 40); V5.coin(ctx, 1730, 830, 40)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SEGURO DE ACCIDENTES", 1250, 960, win(lt, 14.3, 14.7), 64, GOLD, 10, -3)
        pop_text(ctx, "SIGLO XVIII", 1250, 1040, win(lt, 15.3, 15.7), 44, WHITE, 6, -3)
        hud(ctx, lt, "08:00", 1.0)

    def sfx(self):
        return [(0.3, S.pop(300, 1300, 0.15), 0.6)] + [(4.7 + k * 1.8, S.coins(2), 0.35) for k in range(4)] + [(14.3, S.boom(0.6), 0.5)]


class S_Parche(Scene):
    """El parche: teoría de un ojo acostumbrado a la oscuridad. Genial... sin pruebas. Probablemente, un ojo perdido."""
    t0, t1, trans = 17.8, 34.5, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 9.3:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("encogerse", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        dark = 0.85 if 3.7 < lt < 9.3 and (lt * 0.6) % 1 > 0.5 else 0.2
        V.bodega(ctx, lt, dark)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        jj = world_joints(jp)
        hx, hy = jj["head"]
        r = 46 * jp.scale / 1.9 * 1.25
        a = 1.0 if lt > 0.6 else win(lt, 0.0, 0.6)
        if a > 0:
            V4._ell(ctx, hx + r * 0.32, hy - r * 0.15, r * 0.28 * a, r * 0.24 * a)
            ctx.set_source_rgb(*INK); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿EL PARCHE?", 1300, 180, win(lt, 0.0, 0.4) * (lt < 3.7), 90, GOLD, 12, -4)
        pop_text(ctx, "TEORÍA: VISIÓN NOCTURNA", 1250, 180, win(lt, 3.8, 4.2) * (lt < 9.3), 60, WHITE, 8, -3)
        stamp(ctx, "SIN PRUEBAS", 1300, 200, win(lt, 9.4, 9.8) * (lt < 12.7), 100, RED, -6)
        pop_text(ctx, "UN OJO PERDIDO. SIN MÁS", 1300, 200, win(lt, 12.8, 13.2), 66, WHITE, 10, -3)
        hud(ctx, lt, "08:30", 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.8, S.whoosh(0.4), 0.4), (9.4, S.stamp_hit(), 0.9), (12.8, S.pop(), 0.4)]


class S_Pata(Scene):
    """¿Pata de palo? Existía: una herida infectada te mataba, así que amputaban... y lo hacía el carpintero, el que mejor usaba la sierra."""
    t0, t1, trans = 34.5, 51.2, "glitch"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 7.9:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=abs(math.sin(lt * 7)) * 10 * (lt > 9.8)), ()

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.3)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 7.9:
            V.peg_leg(ctx, 1200, 880, 1.8 * back(win(lt, 0.2, 0.7)) + 0.01)
        else:
            p = Pose(x=1250, ground=900, scale=1.8, facing=-1, expr="picaro")
            p = reach(p, "r", (1080, 560 + 30 * math.sin(lt * 8)))
            draw_extra(ctx, p, "herrero")
            jj = world_joints(p)
            V.saw(ctx, jj["hand_r"][0], jj["hand_r"][1], 1.0, 180)
            text_center(ctx, "EL CARPINTERO", 1250, 330, 38, GOLD, "Inter Display", outline=6, alpha=win(lt, 9.8, 10.2))
            V.barrel(ctx, 1600, 900, 0.9, "RON")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EXISTÍA", 1300, 180, win(lt, 1.2, 1.6) * (lt < 7.9), 96, GOLD, 12, -4)
        stamp(ctx, "AMPUTAR", 1300, 200, win(lt, 8.0, 8.4) * (lt < 9.8), 110, RED, -6)
        hud(ctx, lt, "09:00", 1.0, 0.85, 8.0, 9.0)

    def sfx(self):
        return [(1.2, S.pop(), 0.4), (8.0, S.stamp_hit(), 0.8)] + [(9.8 + k * 0.4, S.whoosh(0.15), 0.25) for k in range(10)]


class S_Nariz(Scene):
    """Ahora, a desayunar. Y tápate la nariz."""
    t0, t1, trans = 51.2, 54.25, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="asco")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 30, jj["head"][1] + 12)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.2)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.hardtack(ctx, 1250, 700, 2.0, 1.0, lt)
        stink(ctx, 1250, 600, lt, 4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DESAYUNO", 1300, 200, win(lt, 0.1, 0.4), 100, GOLD, 12, -4)
        hud(ctx, lt, "09:30", 0.85)

    def sfx(self):
        return [(0.1, S.pop(200, 120, 0.25), 0.5)]


# =============================================================================
# BLOQUE 3 · COMIDA (56.2 s)
# =============================================================================
class C_Galleta(Scene):
    """Galleta marinera dura como piedra; se llenaba de gorgojos: comían a oscuras para no verlos."""
    t0, t1, trans = 0.0, 20.2, "open"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="aburrido" if lt < 11 else "asco")
        jj = world_joints(p)
        k = abs(math.sin(lt * 1.4))
        return reach(p, "r", (lerp(760, jj["head"][0] + 40, k), lerp(660, jj["head"][1] + 40, k))), ARM_R

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.15 if lt < 13.4 else 0.92, lantern=lt < 13.4)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        jj = world_joints(jp)
        V.hardtack(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1], 0.7, win(lt, 11.0, 13.0), lt)

    def mid(self, ctx, lt, jp):
        if lt < 10:
            V.hardtack(ctx, 1300, 680, 2.2, 0, lt)
            if lt > 3.4:
                for k in range(3):
                    ctx.move_to(1200 + k * 100, 600); ctx.line_to(1230 + k * 100, 640); ctx.line_to(1210 + k * 100, 690)
                    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        elif lt < 13.4:
            V.hardtack(ctx, 1300, 680, 2.2, 1.0, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GALLETA MARINERA", 1300, 160, win(lt, 0.2, 0.6) * (lt < 3.4), 80, GOLD, 10, -3)
        pop_text(ctx, "¡CRACK!", 1300, 400, win(lt, 7.1, 7.3) * (lt < 10), 90, WHITE, 12, 5)
        pop_text(ctx, "GORGOJOS", 1300, 160, win(lt, 11.0, 11.4) * (lt < 13.4), 100, RED, 12, -4)
        pop_text(ctx, "COMER A OSCURAS", 1300, 400, win(lt, 13.5, 13.9), 76, WHITE, 10, -3)
        hud(ctx, lt, "10:00", 0.85, 0.75, 11.0, 12.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (7.1, S.stamp_hit(), 0.6), (11.0, S.glitch_sfx(0.3), 0.5), (13.4, S.whoosh(0.3, False), 0.4)]


class C_Grog(Scene):
    """El agua se ponía verde: la mezclaban con ron. Nace el grog: ron, agua, limón y azúcar."""
    t0, t1, trans = 20.2, 31.7, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.6:
            return pose("facepalm", self.B, expr="asco"), ()
        p = self.B.copy(expr="feliz")
        jj = world_joints(p)
        k = abs(math.sin(lt * 1.2))
        return reach(p, "r", (lerp(720, jj["head"][0] + 50, k), lerp(640, jj["head"][1] + 30, k))), ARM_R

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.2)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        if lt > 6.6:
            jj = world_joints(jp)
            V.tankard_grog(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8, -40 * abs(math.sin(lt * 1.2)))

    def mid(self, ctx, lt, jp):
        V.barrel(ctx, 1150, 900, 1.3, "AGUA")
        if lt < 6.6:
            stink(ctx, 1150, 660, lt, 3, (0.4, 0.7, 0.3))
        else:
            V.barrel(ctx, 1450, 900, 1.3, "RON")
            V.lemon(ctx, 1700, 860, 1.2 * back(win(lt, 9.4, 9.8)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AGUA VERDE", 1250, 180, win(lt, 1.0, 1.4) * (lt < 6.6), 90, (0.4, 0.8, 0.3), 12, -4)
        pop_text(ctx, "+ RON = GROG", 1250, 180, win(lt, 8.3, 8.7), 100, GOLD, 12, -4)
        hud(ctx, lt, "10:30", 0.75)

    def sfx(self):
        return [(1.0, S.pop(200, 120, 0.2), 0.4), (6.6, S.pop(), 0.4), (8.3, S.coins(3), 0.4), (9.4, S.pop(700, 1300), 0.4)]


class C_Escorbuto(Scene):
    """Sin fruta: escorbuto. Encías que sangran, dientes que caen, heridas que se reabren. Mató más que las batallas."""
    t0, t1, trans = 31.7, 49.7, "glitch"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 7.6:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("llorar", self.B, expr="llorando"), ()

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.35)
        ctx.set_source_rgba(0.2, 0.3, 0.1, 0.2 * win(lt, 7.6, 9)); ctx.paint()

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        if lt > 9.0:
            jj = world_joints(jp)
            hx, hy = jj["head"]
            for k in range(3):
                u = win(lt, 9.0 + k * 0.6, 10.2 + k * 0.6)
                if 0 < u:
                    V.tooth_drop(ctx, hx + 20 - k * 15, hy + 40 + 400 * u * u, 1.0)

    def mid(self, ctx, lt, jp):
        if lt < 7.6:
            V.lemon(ctx, 1300, 600, 2.4 * back(win(lt, 0.2, 0.7)) + 0.01)
        if lt > 12.8:
            for k in range(2):
                x = 1350 + k * 300
                h = 420 * win(lt, 12.8 + k * 0.6, 14.0 + k * 0.6) * (1.8 if k == 0 else 0.7)
                rounded(ctx, x - 80, 900 - min(h, 680), 160, min(h, 680) + 1, 12)
                ctx.set_source_rgb(*((0.6, 0.75, 0.35) if k == 0 else (0.7, 0.7, 0.72))); ctx.fill()
                text_center(ctx, ("ESCORBUTO", "BATALLAS")[k], x, 950, 40, WHITE, "Inter Display", outline=6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL LIMÓN IMPORTABA", 1300, 160, win(lt, 0.2, 0.6) * (lt < 2.8), 70, GOLD, 10, -3)
        stamp(ctx, "ESCORBUTO", 1300, 180, win(lt, 4.0, 4.4) * (lt < 12.8), 110, RED, -6)
        for i, (t, s) in enumerate(((7.6, "ENCÍAS QUE SANGRAN"), (9.0, "DIENTES QUE CAEN"), (10.5, "HERIDAS QUE SE ABREN"))):
            pop_text(ctx, s, 1350, 320 + i * 80, win(lt, t, t + 0.3) * (lt < 12.8), 50, WHITE, 8, -3)
        hud(ctx, lt, "11:00", 0.75, 0.55, 7.6, 11.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.0, S.stamp_hit(), 0.9)] + [(9.0 + k * 0.6, S.clink(3000, 0.15), 0.4) for k in range(3)] + \
            [(12.8, S.riser(1.6), 0.4)]


class C_Vista(Scene):
    """Grito desde el mástil: ¡barco a la vista!"""
    t0, t1, trans = 49.7, 56.25, "zoom"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.2:
            return pose("doble_pulgar", self.B, expr="sonrisa"), ()
        return pose("sorpresa", self.B, expr="sorprendido", look_y=-1).copy(hip_lift=hop(lt, 5.2, 60)), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.pirate(ctx, 1000, 430, lt, 1.0, 1, "gritando", "senalar", "harapos", hat=False, bandana=(0.8, 0.1, 0.1))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡BARCO A LA VISTA!", 1350, 180, win(lt, 5.2, 5.5), 90, GOLD, 12, 5)
        hud(ctx, lt, "11:30", 0.55)

    def sfx(self):
        return [(5.2, S.boom(0.8), 0.6), (5.3, S.pop(900, 1500, 0.2), 0.5)]


# =============================================================================
# BLOQUE 4 · NO QUERÍAN PELEAR (44.3 s)
# =============================================================================
class P_NoPelea(Scene):
    """Mito: no querían pelear. Peligroso, dañaba el barco y la carga. Mejor que se rindieran sin disparar."""
    t0, t1, trans = 0.0, 12.8, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("stop" if lt < 4.3 else "explicar", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.cannon(ctx, 1200, 880, 1.4, 1, 0, lt)
        if lt > 4.3:
            for i, s in enumerate(("PELIGROSO", "DAÑA EL BARCO", "ESTROPEA EL BOTÍN")):
                u = win(lt, 4.5 + i * 1.3, 4.8 + i * 1.3)
                text_center(ctx, "✗ " + s, 1350, 300 + i * 80, 46, RED, "Inter Display", outline=6, alpha=u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO QUERÍAN PELEAR", 1300, 160, win(lt, 2.0, 2.4) * (lt < 4.3), 80, GOLD, 10, -3)
        pop_text(ctx, "¡RÍNDETE!", 1300, 160, win(lt, 9.3, 9.7), 100, WHITE, 12, -4)
        hud(ctx, lt, "12:00", 0.55)

    def sfx(self):
        return [(2.0, S.pop(), 0.4)] + [(4.5 + i * 1.3, S.stamp_hit(), 0.3) for i in range(3)] + [(9.3, S.boom(0.6), 0.5)]


class P_Bandera(Scene):
    """Izar la bandera: calaveras, relojes de arena, corazones sangrando, espadas... cada capitán la suya. Si te rindes, vives."""
    t0, t1, trans = 12.8, 32.6, "flash"

    def jager(self, lt):
        return pose("senalar_arriba" if lt < 14 else "explicar", Pose(x=360, ground=900, scale=1.7), expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.caribe(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 3.6:
            ctx.move_to(1250, 900); ctx.line_to(1250, 100); ctx.set_source_rgb(*V.WOOD_D); ctx.set_line_width(14); ctx.stroke()
            V.jolly_roger(ctx, 1250, lerp(760, 120, ease(win(lt, 1.0, 3.0))), 360, 240, lt, "clasica")
        else:
            kinds = ("clasica", "reloj", "corazon", "espada")
            for i, k in enumerate(kinds):
                u = win(lt, 3.7 + i * 2.0, 4.1 + i * 2.0)
                if u > 0:
                    x = 780 + (i % 2) * 520
                    y = 160 + (i // 2) * 330
                    ctx.move_to(x, y + 280); ctx.line_to(x, y - 10); ctx.set_source_rgb(*V.WOOD_D); ctx.set_line_width(10); ctx.stroke()
                    V.jolly_roger(ctx, x, y, 300, 200, lt + i, k, u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "IZAR LA BANDERA", 1500, 960, win(lt, 1.6, 2.0) * (lt < 3.6), 70, GOLD, 10, -3)
        pop_text(ctx, "SI TE RINDES, VIVES", 1250, 960, win(lt, 16.2, 16.6) * (lt < 18.5), 70, GREEN, 10, -3)
        pop_text(ctx, "SI NO... SIN PIEDAD", 1250, 960, win(lt, 18.5, 18.9), 70, RED, 10, -3)
        hud(ctx, lt, "12:15", 0.55)

    def sfx(self):
        return [(1.0, S.whoosh(1.2), 0.5)] + [(3.7 + i * 2.0, S.whoosh(0.4), 0.4) for i in range(4)] + [(16.2, S.pop(), 0.4), (18.5, S.boom(0.7), 0.5)]


class P_Rendicion(Scene):
    """Funcionaba: la mayoría se rendía. Los marineros no iban a morir por la carga de otro."""
    t0, t1, trans = 32.6, 41.0, "whip"

    def jager(self, lt):
        return pose("celebrar" if lt > 1 else "pulgar_arriba", Pose(x=1500, ground=900, scale=1.4, facing=-1), expr="estrella"), ()

    def bg(self, ctx, lt):
        V.caribe(ctx, lt)
        V.ship_side(ctx, 600, 800, 0.8, lt, merchant=True)
        if lt > 1.0:
            ctx.rectangle(560, 140, 110, 70); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK)
            ctx.set_line_width(3); ctx.stroke()

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            p = Pose(x=480 + k * 110, ground=735, scale=0.75, expr="asustado")
            draw_extra(ctx, pose("stop", p, expr="asustado"), "empleado")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BANDERA BLANCA", 1300, 200, win(lt, 1.0, 1.4) * (lt < 4.2), 80, WHITE, 10, -3)
        pop_text(ctx, "SIN DISPARAR", 1300, 200, win(lt, 4.3, 4.7), 80, GOLD, 10, -3)
        hud(ctx, lt, "12:30", 0.55, 0.65, 1.0, 2.0)

    def sfx(self):
        return [(1.0, S.whoosh(0.5), 0.4), (4.3, S.coins(5), 0.4)]


class P_Nombre(Scene):
    """Y si hablamos de miedo, hay un nombre..."""
    t0, t1, trans = 41.0, 44.3, "glitch"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.6)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN NOMBRE...", 1250, 400, win(lt, 0.8, 1.2), 100, RED, 12, -4)
        hud(ctx, lt, "13:00", 0.65)

    def sfx(self):
        return [(0.5, S.drone(2.5, 40), 0.6)]


# =============================================================================
# BLOQUE 5 · BARBANEGRA (59.3 s)
# =============================================================================
def blackbeard(ctx, x, lt, smoke_u=1.0, expr="enfadado", name="jarras", s=2.0, facing=-1):
    p = V.pirate(ctx, x, 920, lt, s, facing, expr, name, "amo", beard=(0.06, 0.06, 0.07), braids=True)
    jj = world_joints(p)
    hx, hy = jj["head"]
    if smoke_u > 0:
        for k in range(3):
            P.smoke(ctx, hx - 60 + k * 60, hy - 120, lt + k, 0.5 * smoke_u, k)
            ctx.arc(hx - 50 + k * 50, hy - 80, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.1, smoke_u); ctx.fill()
    return p


class B_Barbanegra(Scene):
    """Barbanegra: Edward Teach (¿o Thatch?). Enorme, barba trenzada y mechas humeantes bajo el sombrero."""
    t0, t1, trans = 0.0, 19.3, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("miedo" if lt > 11 else "explicar", self.B, expr="asustado" if lt > 11 else "hablando"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.4)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        blackbeard(ctx, 1250, lt, win(lt, 11.2, 12.5))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BARBANEGRA", 1250, 140, win(lt, 0.0, 0.4), 110, RED, 12, -4)
        pop_text(ctx, "EDWARD TEACH... ¿O THATCH?", 1250, 960, win(lt, 1.2, 1.6) * (lt < 6.4), 54, WHITE, 8, -3)
        pop_text(ctx, "BARBA TRENZADA", 1250, 960, win(lt, 6.5, 6.9) * (lt < 11.2), 60, GOLD, 8, -3)
        pop_text(ctx, "MECHAS ENCENDIDAS", 1250, 960, win(lt, 11.3, 11.7), 64, (1, 0.5, 0.1), 8, -3)
        hud(ctx, lt, "13:00", 0.65)

    def sfx(self):
        return [(0.0, S.boom(1.0), 0.7), (1.2, S.pop(), 0.4), (6.5, S.pop(), 0.4), (11.2, S.whoosh(0.8, False), 0.6)]


class B_Marca(Scene):
    """Sorpresa: no hay pruebas de que matara a nadie antes de su última batalla. Su estrategia: el miedo. Una marca personal."""
    t0, t1, trans = 19.3, 34.4, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("flipando" if lt < 6.3 else "explicar_uno", self.B, expr="sorprendido" if lt < 6.3 else "picaro"), ()

    def bg(self, ctx, lt):
        V.caribe(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        blackbeard(ctx, 1150, lt, 1.0, "gritando", "biceps")
        if lt > 12.2:
            u = back(win(lt, 12.2, 12.7))
            ctx.save(); ctx.translate(1650, 400); ctx.scale(u, u)
            rounded(ctx, -170, -60, 340, 120, 30); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.fill()
            text_center(ctx, "BARBANEGRA™", 0, 16, 40, GOLD, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        stamp(ctx, "0 MUERTES PROBADAS", 1250, 160, win(lt, 2.0, 2.4) * (lt < 6.3), 76, (0.2, 0.6, 0.35), -6, "antes de su última batalla")
        pop_text(ctx, "ESTRATEGIA: EL MIEDO", 1250, 160, win(lt, 6.4, 6.8) * (lt < 12.2), 70, GOLD, 10, -3)
        hud(ctx, lt, "13:15", 0.65)

    def sfx(self):
        return [(2.0, S.stamp_hit(), 0.8), (6.4, S.boom(0.6), 0.5), (12.2, S.coins(4), 0.4)]


class B_Venganza(Scene):
    """La Venganza de la Reina Ana encalló en Carolina del Norte; sus restos aparecieron en 1996."""
    t0, t1, trans = 34.4, 43.1, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("senalar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        if lt < 4.8:
            V.caribe(ctx, lt, storm=0.4)
        else:
            from jager.fondos import _grad
            _grad(ctx, (0.1, 0.35, 0.5), (0.02, 0.08, 0.15))

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 4.8:
            tilt = 20 * win(lt, 1.5, 4.0)
            ctx.save(); ctx.translate(1300, 760); ctx.rotate(math.radians(tilt)); ctx.translate(-1300, -760)
            V.ship_side(ctx, 1300, 760 + 60 * win(lt, 1.5, 4.0), 0.8, lt)
            ctx.restore()
        else:
            for k in range(6):                                      # restos
                rounded(ctx, 900 + k * 140, 860 + (k % 2) * 30, 120, 26, 6); ctx.set_source_rgb(*V.WOOD_D); ctx.fill()
            V.cannon(ctx, 1300, 900, 1.2, 1, 0, lt)
            for k in range(8):
                u = (lt * 0.4 + k / 8) % 1
                ctx.arc(1000 + k * 100, 900 - 600 * u, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - u)); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«VENGANZA DE LA REINA ANA»", 1250, 160, win(lt, 0.2, 0.6) * (lt < 4.8), 56, GOLD, 8, -3)
        pop_text(ctx, "ENCONTRADO EN 1996", 1250, 160, win(lt, 4.9, 5.3), 76, WHITE, 10, -3)
        hud(ctx, lt, "13:30", 0.65)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (1.5, S.boom(1.2), 0.6), (4.8, S.whoosh(0.8), 0.4), (4.9, S.drone(3.5, 45), 0.4)]


class B_Final(Scene):
    """1718: murió combatiendo contra la marina británica con más de veinte heridas. Su cabeza, colgada del bauprés."""
    t0, t1, trans = 43.1, 56.4, "flash"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 6 else "miedo", self.B, expr="hablando" if lt < 6 else "asustado"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt, smoke_u=win(lt, 1.8, 3.0) * (1 - win(lt, 8.5, 9.5)))

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 8.7:
            blackbeard(ctx, 1150, lt, 1.0, "gritando", "stop")
            mx = Pose(x=1650, ground=920, scale=1.7, facing=-1, expr="enfadado")
            draw_extra(ctx, pose("senalar_izq", mx, expr="enfadado"), "marinero")
            if lt > 6.1:
                n = int(lerp(1, 20, win(lt, 6.1, 8.0)))
                text_center(ctx, f"{n} HERIDAS", 1150, 300, 60, RED, "Inter Display", outline=8)
        else:
            ctx.move_to(1900, 520); ctx.line_to(1350, 330); ctx.set_source_rgb(*V.WOOD_D); ctx.set_line_width(16); ctx.stroke()
            ctx.move_to(1500, 380); ctx.line_to(1500, 440); ctx.set_source_rgb(0.7, 0.6, 0.4); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(1500, 480, 40, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4)
            ctx.stroke()
            ctx.move_to(1462, 490); ctx.curve_to(1470, 560, 1530, 560, 1538, 490); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.fill()
            for sgn in (-1, 1):
                ctx.move_to(1500 + sgn * 18, 470); ctx.line_to(1500 + sgn * 8, 480); ctx.move_to(1500 + sgn * 8, 470); ctx.line_to(1500 + sgn * 18, 480)
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1718", 1250, 140, win(lt, 1.9, 2.3), 110, GOLD, 12, -4)
        pop_text(ctx, "COMO ADVERTENCIA", 1250, 900, win(lt, 9.0, 9.4), 66, RED, 10, -3)
        hud(ctx, lt, "14:00", 0.65, 0.5, 6.0, 8.0)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 6 * win(lt, 1.9, 2.4) * (lt < 8.7))

    def sfx(self):
        clangs = [(2.5 + k * 0.6, S.clink(1500 + (k % 3) * 300, 0.25), 0.4) for k in range(6)]
        return clangs + [(1.9, S.boom(1.0), 0.7), (8.7, S.whoosh(0.6), 0.4), (9.0, S.stamp_hit(), 0.6)]


class B_Mujeres(Scene):
    """Y como no todos los piratas eran hombres..."""
    t0, t1, trans = 56.4, 59.35, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        for k in range(2):
            V.pirate(ctx, lerp(2200, 1200 + k * 300, ease_out(win(lt, 0.3 + k * 0.3, 1.4 + k * 0.3))), 900, lt, 1.7, -1, "chulo", "jarras",
                     "abuela" if k else "jersey", hat=k == 0, bandana=None if k == 0 else (0.8, 0.1, 0.1))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "14:30", 0.5)

    def sfx(self):
        return [(0.3, S.whoosh(0.6, False), 0.5)]


# =============================================================================
# BLOQUE 6 · ANNE BONNY Y MARY READ (40.5 s)
# =============================================================================
class A_Bonny(Scene):
    """Anne Bonny y Mary Read, con Calicó Jack. Luchaban mejor que la mayoría."""
    t0, t1, trans = 0.0, 11.8, "open"
    B = Pose(x=340, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("presentar" if lt < 7.4 else "flipando", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        atk = abs(math.sin(lt * 4)) * (lt > 7.4)
        V.pirate(ctx, 900 + 30 * atk, 900, lt, 1.7, 1, "enfadado", "stop" if atk else "jarras", "jersey")
        V.pirate(ctx, 1200 - 30 * atk, 900, lt, 1.7, -1, "enfadado", "stop" if atk else "jarras", "abuela", hat=False, bandana=(0.8, 0.1, 0.1))
        V.pirate(ctx, 1650, 900, lt, 1.6, -1, "feliz", "saludo", "dickens", beard=(0.5, 0.3, 0.15))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ANNE BONNY", 900, 380, win(lt, 0.0, 0.3), 44, GOLD, 6, -3)
        pop_text(ctx, "MARY READ", 1200, 380, win(lt, 1.0, 1.3), 44, GOLD, 6, 3)
        pop_text(ctx, "CALICÓ JACK", 1650, 400, win(lt, 4.9, 5.2), 40, WHITE, 6, -3)
        hud(ctx, lt, "14:30", 0.5)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (1.0, S.pop(), 0.4), (4.9, S.pop(), 0.4)] + [(7.4 + k * 0.8, S.clink(1800, 0.2), 0.35) for k in range(5)]


class A_Bodega(Scene):
    """Capturados: los hombres, borrachos, escondidos en la bodega. Ellas dos, peleando en cubierta."""
    t0, t1, trans = 11.8, 21.1, "whip"

    def jager(self, lt):
        return pose("facepalm", Pose(x=300, ground=900, scale=1.5), expr="riendo"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)
        ctx.rectangle(0, 880, 1920, 200); ctx.set_source_rgb(*V.WOOD_D); ctx.fill()

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        atk = abs(math.sin(lt * 5))
        V.pirate(ctx, 1000, 880, lt, 1.5, 1, "enfadado", "biceps", "jersey")
        V.pirate(ctx, 1250, 880, lt, 1.5, -1, "gritando", "stop", "abuela", hat=False, bandana=(0.8, 0.1, 0.1))
        for k in range(3):
            ctx.arc(1550 + k * 100, 980, 24, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ELLOS: EN LA BODEGA, BORRACHOS", 1250, 160, win(lt, 2.0, 2.4) * (lt < 6.0), 54, WHITE, 8, -3)
        pop_text(ctx, "ELLAS: PELEANDO", 1250, 160, win(lt, 6.1, 6.5), 80, GOLD, 10, -3)
        hud(ctx, lt, "15:00", 0.5)

    def sfx(self):
        return [(2.0, S.pop(200, 120, 0.2), 0.4), (6.1, S.boom(0.6), 0.5)] + [(6.3 + k * 0.6, S.clink(2000, 0.2), 0.35) for k in range(4)]


class A_Horca(Scene):
    """Condenados a la horca. Ellas se libraron (de momento): embarazadas. «Si hubieras peleado como un hombre...»"""
    t0, t1, trans = 21.1, 38.2, "glitch"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 6.4 else "flipando", self.B, expr="hablando" if lt < 6.4 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.puerto(ctx, lt)
        V.gallows(ctx, 1500, 880, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.pirate(ctx, 1720, 880, lt, 1.5, -1, "triste", "triste", "dickens", beard=(0.5, 0.3, 0.15))
        V.pirate(ctx, 1000, 880, lt, 1.5, 1, "enfadado" if lt > 12.9 else "chulo", "senalar" if lt > 12.9 else "jarras", "abuela",
                 hat=False, bandana=(0.8, 0.1, 0.1))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "A LA HORCA", 1250, 160, win(lt, 0.2, 0.6) * (lt < 1.8), 100, RED, -6)
        pop_text(ctx, "ELLAS: EMBARAZADAS", 1150, 160, win(lt, 2.0, 2.4) * (lt < 6.4), 70, GOLD, 10, -3)
        if lt > 12.9:
            u = back(win(lt, 12.9, 13.4))
            ctx.save(); ctx.translate(1250, 260); ctx.scale(u, u)
            rounded(ctx, -460, -110, 920, 220, 40); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "«Si hubieras peleado como un hombre,", 0, -20, 38, INK, "Inter Display", outline=0)
            text_center(ctx, "no te colgarían como a un perro»", 0, 40, 38, RED, "Inter Display", outline=0)
            ctx.restore()
        hud(ctx, lt, "15:30", 0.5)

    def sfx(self):
        return [(0.2, S.stamp_hit(), 0.8), (2.0, S.pop(), 0.4), (12.9, S.boom(0.7), 0.5)]


class A_Tesoro(Scene):
    """¿Y el tesoro? Ahora vamos con eso."""
    t0, t1, trans = 38.2, 40.55, "whip"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("celebrar", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.isla(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.treasure_chest(ctx, 1250, 880, 1.4, 0.8, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y EL TESORO?", 1300, 200, win(lt, 0.0, 0.3), 100, GOLD, 12, -4)
        hud(ctx, lt, "16:00", 0.5)

    def sfx(self):
        return [(0.0, S.coins(6), 0.5)]


# =============================================================================
# BLOQUE 7 · TESOROS Y TABLA (55.6 s)
# =============================================================================
class T_Gastar(Scene):
    """Casi nadie enterraba tesoros: lo gastaban en ron y juego en Nassau o Port Royal. Y el botín: telas, azúcar, tabaco..."""
    t0, t1, trans = 0.0, 18.4, "open"
    B = Pose(x=380, ground=880, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 3.7 else "contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.puerto(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 10.0:
            for k in range(3):
                V.pirate(ctx, 1000 + k * 250, 880, lt + k, 1.4, -1 if k % 2 else 1, "riendo", None, KINDS[k], hat=k != 1)
            V.barrel(ctx, 1650, 880, 1.0, "RON")
            if lt > 3.7:
                P.dice(ctx, 1150, 700, 1.0, lt * 200)
        else:
            goods = (("TELAS", (0.7, 0.2, 0.3)), ("AZÚCAR", (0.95, 0.95, 0.92)), ("TABACO", (0.55, 0.35, 0.18)), ("MEDICINAS", (0.4, 0.6, 0.85)))
            for k, (s, c) in enumerate(goods):
                u = back(win(lt, 12.5 + k * 0.8, 12.9 + k * 0.8))
                if u <= 0:
                    continue
                x = 900 + k * 230
                ctx.save(); ctx.translate(x, 820); ctx.scale(u, u)
                rounded(ctx, -80, -120, 160, 120, 10); ctx.set_source_rgb(*c); ctx.fill_preserve(); ctx.set_source_rgb(*INK)
                ctx.set_line_width(4); ctx.stroke()
                ctx.restore()
                text_center(ctx, s, x, 860, 30, WHITE, "Inter Display", outline=5, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "NADA DE ENTERRAR", 1250, 160, win(lt, 0.3, 0.7) * (lt < 3.7), 80, RED, -6)
        pop_text(ctx, "RON · JUEGO · NASSAU", 1250, 160, win(lt, 3.8, 4.2) * (lt < 10.0), 70, GOLD, 10, -3)
        pop_text(ctx, "EL BOTÍN NO ERA ORO", 1250, 160, win(lt, 10.1, 10.5), 70, WHITE, 10, -3)
        hud(ctx, lt, "16:00", 0.5)

    def sfx(self):
        return [(0.3, S.stamp_hit(), 0.7), (3.8, S.coins(5), 0.4), (10.1, S.pop(), 0.4)] + [(12.5 + k * 0.8, S.pop(500 + k * 100, 1100), 0.35) for k in range(4)]


class T_Novela(Scene):
    """El mito viene de «La isla del tesoro» (1883): el mapa con la X, el loro y la pata de palo."""
    t0, t1, trans = 18.4, 31.1, "flash"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("senalar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.biblioteca(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 1.0, 1.5))
        ctx.save(); ctx.translate(1000, 560); ctx.scale(u, u)
        rounded(ctx, -150, -210, 300, 420, 10); ctx.set_source_rgb(0.55, 0.15, 0.12); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        text_center(ctx, "LA ISLA", 0, -100, 44, GOLD, "Inter Display", outline=0)
        text_center(ctx, "DEL TESORO", 0, -50, 40, GOLD, "Inter Display", outline=0)
        text_center(ctx, "1883", 0, 150, 40, (1, 0.9, 0.7), "Inter Display", outline=0)
        ctx.restore()
        if lt > 5.9:
            V.treasure_map(ctx, 1450, 400, 0.6, back(win(lt, 5.9, 6.4)), lt)
        if lt > 7.4:
            V.parrot(ctx, 1450, 760, 1.4 * back(win(lt, 7.4, 7.9)) + 0.01, lt, abs(math.sin(lt * 8)))
        if lt > 8.6:
            V.peg_leg(ctx, 1700, 900, 1.4 * back(win(lt, 8.6, 9.1)) + 0.01)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DE UNA NOVELA", 1300, 140, win(lt, 0.0, 0.4) * (lt < 5.8), 76, WHITE, 10, -3)
        pop_text(ctx, "¡CASI TODO!", 1300, 140, win(lt, 10.3, 10.7), 90, GOLD, 12, -3)
        hud(ctx, lt, "16:30", 0.5)

    def sfx(self):
        return [(1.0, S.pop(300, 1300, 0.15), 0.5), (5.9, S.whoosh(0.4), 0.4), (7.4, S.pop(900, 1500, 0.2), 0.5), (8.6, S.stamp_hit(), 0.4)]


class T_Kidd(Scene):
    """El capitán Kidd sí escondió botín en una isla de Nueva York para negociar. Lo ahorcaron igual."""
    t0, t1, trans = 31.1, 42.3, "whip"
    B = Pose(x=380, ground=880, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 8.1 else "facepalm", self.B, expr="hablando" if lt < 8.1 else "triste"), ()

    def bg(self, ctx, lt):
        V.isla(ctx, lt, x_mark=lt < 8.1) if lt < 8.1 else V.puerto(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 8.1:
            p = Pose(x=1150, ground=880, scale=1.6, facing=1, expr="picaro", torso=20)
            k = abs(math.sin(lt * 4))
            p = reach(p, "r", (1260, 820 + 40 * k))
            draw_extra(ctx, p, "amo")
            V.tricorn(ctx, world_joints(p)["head"][0], world_joints(p)["head"][1] - 40, 0.9)
            V.treasure_chest(ctx, 1350, 900, 0.8, 0.4, lt)
        else:
            V.gallows(ctx, 1400, 880, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CAPITÁN KIDD", 1250, 160, win(lt, 0.2, 0.6) * (lt < 8.1), 90, GOLD, 12, -4)
        pop_text(ctx, "UNA ISLA DE NUEVA YORK", 1250, 280, win(lt, 2.5, 2.9) * (lt < 8.1), 60, WHITE, 8, -3)
        stamp(ctx, "AHORCADO IGUAL", 1250, 200, win(lt, 9.3, 9.7), 90, RED, -6)
        hud(ctx, lt, "17:00", 0.5)

    def sfx(self):
        return [(0.2, S.pop(), 0.4)] + [(1.0 + k * 0.8, S.whoosh(0.2), 0.3) for k in range(6)] + [(9.3, S.stamp_hit(), 0.8)]


class T_Tabla(Scene):
    """¿Caminar por la tabla? Pocos casos, casi todos posteriores. Lo normal: por la borda, sin ceremonias. Cae la noche."""
    t0, t1, trans = 42.3, 55.6, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("pensando" if lt < 6.8 else "stop", self.B, expr="pensativo" if lt < 6.8 else "chulo"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt, night=lt > 12.0)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.8:
            V.plank(ctx, 1000, 560, 700, 34)
            draw_extra(ctx, pose("miedo", Pose(x=1450, ground=560, scale=1.3, expr="asustado"), expr="asustado"), "empleado")
            v3.ban_sign(ctx, 1450, 400, 170, win(lt, 3.0, 3.5))
        else:
            u = win(lt, 7.2, 8.4)
            x = lerp(1200, 1700, u)
            y = 880 - 300 * math.sin(math.pi * u) + 400 * u * u
            ctx.save(); ctx.translate(x, y); ctx.rotate(u * 5)
            draw_extra(ctx, Pose(x=0, ground=0, scale=1.2, expr="gritando"), "empleado")
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CAMINAR POR LA TABLA?", 1250, 160, win(lt, 0.0, 0.4) * (lt < 1.7), 70, WHITE, 10, -3)
        pop_text(ctx, "MUY POCOS CASOS", 1250, 160, win(lt, 1.8, 2.2) * (lt < 6.8), 76, GOLD, 10, -3)
        pop_text(ctx, "¡POR LA BORDA!", 1250, 160, win(lt, 7.2, 7.5) * (lt < 12.0), 90, RED, 12, 5)
        pop_text(ctx, "CAE LA NOCHE", 1250, 200, win(lt, 12.1, 12.5), 80, WHITE, 10, -3)
        hud(ctx, lt, "18:00" if lt < 12 else "20:00", 0.5, night=lt > 12)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.0, S.stamp_hit(), 0.6), (7.2, S.whoosh(0.6), 0.6), (8.4, S.pop(300, 80, 0.4), 0.7), (12.1, S.boom(0.6), 0.4)]


# =============================================================================
# BLOQUE 8 · LA NOCHE (49.7 s)
# =============================================================================
class N_Luces(Scene):
    """Luces apagadas a una hora fija: madera, pólvora y ron. Una vela olvidada podía volar el barco."""
    t0, t1, trans = 0.0, 14.9, "open"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 8.3:
            p = self.B.copy(expr="nervioso")
            return reach(p, "r", (880, 600)), ARM_R
        return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 11.7, 70)), ()

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.85 if lt < 11.7 else 0.3, lantern=False)
        if lt > 11.7:
            from jager.fx import flash
            flash(ctx, 1920, 1080, 0.8 * (1 - win(lt, 11.7, 12.6)), (1, 0.6, 0.2))

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        if lt < 8.3:
            jj = world_joints(jp)
            V4.candle(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8, lt, lt < 4.2 or lt > 5.0)

    def mid(self, ctx, lt, jp):
        if lt > 8.3:
            for k, lab in enumerate(("MADERA", "PÓLVORA", "RON")):
                V.barrel(ctx, 1100 + k * 230, 900, 1.0, lab)
            if lt < 11.7:
                V4.candle(ctx, 1330, 720, 0.6, lt, True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LUCES FUERA", 1300, 180, win(lt, 1.3, 1.7) * (lt < 8.3), 96, GOLD, 12, -4)
        pop_text(ctx, "¡BOOM!", 1300, 400, win(lt, 11.7, 11.9), 160, (1, 0.5, 0.1), 14, 5)
        hud(ctx, lt, "20:00", 0.5, 0.35, 11.7, 12.5, night=True)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 18 * win(lt, 11.7, 11.8) * (1 - win(lt, 11.8, 13.0)))

    def sfx(self):
        return [(1.3, S.pop(), 0.4), (4.2, S.whoosh(0.2), 0.3), (11.7, S.boom(1.6), 1.0)]


class N_Hamacas(Scene):
    """Cien hombres, ratas y cucarachas. El baño: agujeros en la proa sobre el mar. Si había olas... de abajo arriba."""
    t0, t1, trans = 14.9, 30.9, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.4:
            return pose("facepalm", self.B, expr="asco"), ()
        return pose("sorpresa", self.B, expr="gritando").copy(hip_lift=hop(lt, 13.1, 90, 0.5)), ()

    def bg(self, ctx, lt):
        if lt < 8.4:
            V.bodega(ctx, lt, 0.5)
        else:
            V.caribe(ctx, lt, night=True)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 8.4:
            for k in range(6):
                V.hammock(ctx, 700 + (k % 3) * 400, 250 + (k // 3) * 220, 300, lt + k, True)
            for k in range(4):
                V.rat(ctx, (lt * 200 + k * 500) % 2200 - 100, 900, 1.0, lt, 1)
        else:
            ctx.move_to(800, 700); ctx.line_to(1900, 700); ctx.line_to(1900, 760); ctx.line_to(900, 760); ctx.close_path()
            ctx.set_source_rgb(*V.WOOD); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            for k in range(3):
                ctx.arc(1100 + k * 200, 705, 22, 0, math.pi); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.fill()
            if lt > 13.1:
                P.splash(ctx, 1300, 900, 1300, 500, win(lt, 13.1, 14.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "100 HOMBRES", 1250, 160, win(lt, 0.0, 0.4) * (lt < 4.1), 90, GOLD, 12, -4)
        pop_text(ctx, "RATAS Y CUCARACHAS", 1250, 160, win(lt, 4.1, 4.5) * (lt < 8.4), 70, WHITE, 10, -3)
        pop_text(ctx, "EL BAÑO: LA PROA", 1250, 160, win(lt, 8.5, 8.9) * (lt < 13.1), 76, GOLD, 10, -3)
        pop_text(ctx, "¡DE ABAJO ARRIBA!", 1250, 160, win(lt, 13.2, 13.5), 90, (0.5, 0.8, 1), 12, 5)
        hud(ctx, lt, "21:00", 0.35, night=True)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.1, S.pop(1200, 1800, 0.1), 0.3), (8.4, S.whoosh(0.5), 0.4), (13.1, S.whoosh(0.4, False), 0.6), (13.2, S.pop(300, 900), 0.5)]


class N_Jovenes(Scene):
    """Muy jóvenes, 20-30 años. La edad de oro duró décadas: muchos ahorcados, otros aceptaron el perdón del rey."""
    t0, t1, trans = 30.9, 44.2, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt, night=True)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 8.2:
            crew(ctx, lt, [950, 1150, 1350, 1550], 900, 1.4, "feliz")
            text_center(ctx, "20 - 30 AÑOS", 1250, 400, 60, GOLD, "Inter Display", outline=8, alpha=win(lt, 1.0, 1.4))
        else:
            for k in range(2):
                u = back(win(lt, 8.2 + k * 1.5, 8.6 + k * 1.5))
                if u <= 0:
                    continue
                x = 1050 + k * 480
                ctx.save(); ctx.translate(x, 600); ctx.scale(u, u)
                rounded(ctx, -200, -200, 400, 400, 20); ctx.set_source_rgb(0.95, 0.90, 0.78); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                if k == 0:
                    V.noose(ctx, 0, -180, 0.8)
                else:
                    F.scroll(ctx, 0, -150, 1.0, lt, [("PERDÓN", 40, INK), ("DEL REY", 36, INK)], "REAL", 300, 280)
                ctx.restore()
                text_center(ctx, ("AHORCADOS", "PERDONADOS")[k], x, 860, 44, WHITE, "Inter Display", outline=6, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EDAD DE ORO: DÉCADAS", 1250, 160, win(lt, 4.8, 5.2) * (lt < 8.2), 70, GOLD, 10, -3)
        hud(ctx, lt, "22:00", 0.35, night=True)

    def sfx(self):
        return [(1.0, S.pop(), 0.4), (4.8, S.pop(), 0.4), (8.2, S.stamp_hit(), 0.6), (9.7, S.coins(3), 0.4)]


class N_Dormir(Scene):
    """A la hamaca: el barco cruje, el mar se mueve... Hora del veredicto."""
    t0, t1, trans = 44.2, 49.75, "zoom"
    B = Pose(x=760, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("bostezar" if lt < 2.5 else "dormido", self.B, expr="bostezo" if lt < 2.5 else "dormido"), ()

    def bg(self, ctx, lt):
        V.bodega(ctx, lt, 0.75)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            V.hammock(ctx, 500 + k * 500, 260, 300, lt + k, True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL VEREDICTO", 1250, 420, win(lt, 4.2, 4.6), 110, GOLD, 12, -4)
        hud(ctx, lt, "23:00", 0.35, night=True)

    def sfx(self):
        return [(0.3, S.drone(3.5, 45), 0.3), (4.2, S.boom(1.0), 0.6)]


# =============================================================================
# VEREDICTO (55.1 s)
# =============================================================================
class V_Cuentas(Scene):
    """Votar capitán, contrato con seguro, galletas con gusanos, rendición sin disparos y dormir sobre cien hombres."""
    t0, t1, trans = 0.0, 12.4, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("VOTAR AL CAPITÁN", "CONTRATO CON SEGURO", "GALLETAS CON GUSANOS", "RENDICIÓN SIN DISPAROS", "100 HOMBRES SIN DUCHA")

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 820, 130, 1000, 620, 30); ctx.set_source_rgba(0.95, 0.90, 0.78, 0.95); ctx.fill()
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.3 + i * 2.0, 1.7 + i * 2.0)
            if u <= 0:
                continue
            y = 220 + i * 110
            check(ctx, 900, y, 0.8, u)
            text_center(ctx, s, 1340, y + 16, 44, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "06:00", 0.35)

    def sfx(self):
        return [(1.3 + i * 2.0, S.pop(700 + i * 80, 1400), 0.5) for i in range(5)]


class V_Mito(Scene):
    """Último mito: locos sanguinarios. Ladrones y a veces crueles, sí; pero también marineros hartos que se organizaron: una empresa al margen de la ley."""
    t0, t1, trans = 12.4, 32.1, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 15 else "presentar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.cubierta(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt > 7.4:
            crew(ctx, lt, [950, 1150, 1350, 1550], 900, 1.4, "feliz", "saludo")
        if lt > 15.2:
            u = back(win(lt, 15.2, 15.7))
            ctx.save(); ctx.translate(1250, 380); ctx.scale(u, u)
            rounded(ctx, -300, -70, 600, 140, 30); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.fill()
            text_center(ctx, "PIRATAS S.A.", 0, 22, 64, GOLD, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ÚLTIMO MITO", 1250, 140, win(lt, 0.0, 0.3) * (lt < 1.2), 86, GOLD, 12, -4)
        pop_text(ctx, "«LOCOS SANGUINARIOS»", 1250, 140, win(lt, 1.2, 1.6) * (lt < 4.3), 70, WHITE, 10, -3)
        pop_text(ctx, "LADRONES, SÍ", 1250, 140, win(lt, 4.4, 4.8) * (lt < 7.4), 80, RED, 10, -3)
        pop_text(ctx, "MARINEROS HARTOS", 1250, 140, win(lt, 7.5, 7.9) * (lt < 15.2), 76, GOLD, 10, -3)
        pop_text(ctx, "AL MARGEN DE LA LEY", 1250, 960, win(lt, 18.7, 19.1), 60, RED, 8, -3)
        hud(ctx, lt, "06:00", 0.35)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (4.4, S.stamp_hit(), 0.5), (7.5, S.pop(), 0.4), (15.2, S.coins(5), 0.5)]


class V_Sobrevives(Scene):
    """¿Sobrevivirías? Si te libras del escorbuto, los cañonazos y la horca... pero tu jubilación no pinta bien."""
    t0, t1, trans = 32.1, 39.4, "flash"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 4.7 else "encogerse", self.B, expr="nervioso" if lt < 4.7 else "picaro"), ()

    def bg(self, ctx, lt):
        V.caribe(ctx, lt)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((0.5, "ESCORBUTO"), (1.5, "CAÑONAZOS"), (2.7, "LA HORCA"))):
            pop_text(ctx, "✗ " + s, 1300, 200 + i * 90, win(lt, t, t + 0.3) * (lt < 4.7), 60, RED, 8, -3)
        stamp(ctx, "SOBREVIVES... QUIZÁ", 1300, 220, win(lt, 4.7, 5.1), 84, (0.2, 0.7, 0.35), -6, "jubilación: dudosa")
        hud(ctx, lt, "06:00", 0.35, 0.6, 4.7, 5.5)

    def sfx(self):
        return [(t, S.stamp_hit(), 0.4) for t in (0.5, 1.5, 2.7)] + [(4.7, S.stamp_hit(), 0.8), (4.8, S.coins(4), 0.3)]


class V_CTA(Scene):
    """Like (sin botín), suscríbete (votamos a todos los capitanes) y ¿Titanic, Egipto o prehistoria? Apago la vela."""
    t0, t1, trans = 39.4, 55.15, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.6:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 8.1:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.8, 4.4))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 12.3:
            return pose("pensando", self.B, expr="picaro"), ()
        p = self.B.copy(expr="guino")
        return reach(p, "r", (760, 600)), ARM_R

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=4, show_meter=False) if lt < 12.3 else V.bodega(ctx, lt, 0.6 + 0.4 * win(lt, 14.0, 14.6), lantern=False)

    def front(self, ctx, lt, jp):
        jager_hat(ctx, jp)
        if lt > 12.3:
            jj = world_joints(jp)
            V4.candle(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8, lt, lt < 14.0)

    def mid(self, ctx, lt, jp):
        if lt < 3.6:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 8.1:
            P.sub_button(ctx, 1280, 560, win(lt, 3.6, 3.9), win(lt, 4.3, 4.5))
        elif lt < 12.3:
            for i, s in enumerate(("TITANIC", "EGIPTO", "PREHISTORIA")):
                u = back(win(lt, 8.8 + i * 0.6, 9.2 + i * 0.6))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(1000 + i * 340, 560); ctx.scale(u, u)
                rounded(ctx, -155, -60, 310, 120, 24); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 40, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GRATIS Y SIN BOTÍN", 1200, 300, win(lt, 1.2, 1.6) * (lt < 3.6), 60, GOLD, 8, -3)
        pop_text(ctx, "VOTAMOS A TODOS", 1280, 340, win(lt, 4.8, 5.2) * (lt < 8.1), 60, GOLD, 8, -3)
        pop_text(ctx, "¿CAPÍTULO 5?", 1300, 300, win(lt, 8.2, 8.6) * (lt < 12.3), 90, WHITE, 10, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 12.3, 12.6), 110, GOLD, 12, -4)
        if lt > 15.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 15.2, 15.7)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.6, S.pop(), 0.4), (4.4, S.pop(900, 1600), 0.6)] + \
            [(8.8 + i * 0.6, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(14.0, S.whoosh(0.2), 0.4), (15.2, S.boom(0.6), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz7/b00_gancho.mp3", "salida/v7_gancho.mp4", [G_Hamaca(), G_Mitos(), G_Lista(), G_Titulo()]),
    "b01": ("salida/voz7/b01.mp3", "salida/v7_b01.mp4", [D_Voto(), D_Intendente(), D_Articulos()]),
    "b02": ("salida/voz7/b02.mp3", "salida/v7_b02.mp4", [S_Seguro(), S_Parche(), S_Pata(), S_Nariz()]),
    "b03": ("salida/voz7/b03.mp3", "salida/v7_b03.mp4", [C_Galleta(), C_Grog(), C_Escorbuto(), C_Vista()]),
    "b04": ("salida/voz7/b04.mp3", "salida/v7_b04.mp4", [P_NoPelea(), P_Bandera(), P_Rendicion(), P_Nombre()]),
    "b05": ("salida/voz7/b05.mp3", "salida/v7_b05.mp4", [B_Barbanegra(), B_Marca(), B_Venganza(), B_Final(), B_Mujeres()]),
    "b06": ("salida/voz7/b06.mp3", "salida/v7_b06.mp4", [A_Bonny(), A_Bodega(), A_Horca(), A_Tesoro()]),
    "b07": ("salida/voz7/b07.mp3", "salida/v7_b07.mp4", [T_Gastar(), T_Novela(), T_Kidd(), T_Tabla()]),
    "b08": ("salida/voz7/b08.mp3", "salida/v7_b08.mp4", [N_Luces(), N_Hamacas(), N_Jovenes(), N_Dormir()]),
    "b99": ("salida/voz7/b99_veredicto.mp3", "salida/v7_b99.mp4", [V_Cuentas(), V_Mito(), V_Sobrevives(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
