"""Vídeo 6 · ¿Sobrevivirías un día con los vikingos?

Uso: python3 tools/v6_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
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
from jager import v3, v4 as V4, v5 as V5, v6 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import heart  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win)

M.MUSIC = "saga_nordica"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
GREEN = (0.4, 0.95, 0.5)


def hud(ctx, lt, hour, life, life_to=None, t0=0.0, t1=0.6, night=False):
    V.rune_chip(ctx, 210, 80, hour, night)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def sleepers_bench(ctx, lt, x0=60, n=4):
    for k in range(n):
        V4.sleeper(ctx, x0 + 90 + k * 120, 760, 0.8, lt + k, ((0.55, 0.45, 0.35), (0.45, 0.4, 0.55), (0.5, 0.55, 0.35))[k % 3])


# =============================================================================
# GANCHO (36.3 s)
# =============================================================================
class G_Casa(Scene):
    """Casa de madera y turba, veinte personas durmiendo, vacas al fondo, nieve fuera. Noruega, año 900."""
    t0, t1, trans = 0.0, 12.3, "open"
    B = Pose(x=820, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 3.6:
            return pose("bostezar", self.B, expr="bostezo"), ()
        return pose("presentar" if lt < 7.9 else "miedo", self.B, expr="sorprendido" if lt < 7.9 else "asustado"), ()

    def bg(self, ctx, lt):
        if lt < 7.9:
            V.casa_larga(ctx, lt, 0.5 - 0.3 * win(lt, 0.3, 2.0), fire_x=1250)
        else:
            V.fiordo(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.9:
            sleepers_bench(ctx, lt, 0, 4)
            if lt > 5.9:
                V4.cow(ctx, 1700, 900, 0.9, lt, -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "20 PERSONAS", 400, 600, win(lt, 3.6, 3.9) * (lt < 7.9), 60, GOLD, 8, -3)
        pop_text(ctx, "LAS VACAS", 1650, 560, win(lt, 5.9, 6.2) * (lt < 7.9), 60, GOLD, 8, 3)
        pop_text(ctx, "NORUEGA · AÑO 900", 1300, 180, win(lt, 9.4, 9.8), 76, WHITE, 10, -3)
        hud(ctx, lt, "06:00", 1.0)

    def sfx(self):
        return [(0.2, S.pop(200, 400, 0.1), 0.3), (5.9, S.pop(150, 100, 0.3), 0.4), (7.9, S.whoosh(0.6), 0.5), (9.4, S.boom(0.7), 0.5)]


class G_Cuernos(Scene):
    """No: no llevas un casco con cuernos. Es un invento. Y no el único."""
    t0, t1, trans = 12.3, 19.3, "glitch"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("stop" if lt > 1.2 else "pensando", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.horned_helmet(ctx, 1300, 620, 1.6, back(win(lt, 3.9, 4.4)))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "UN INVENTO", 1300, 220, win(lt, 4.1, 4.5), 100, RED, -6)
        pop_text(ctx, "...Y NO EL ÚNICO", 1300, 900, win(lt, 5.7, 6.1), 70, WHITE, 10, -3)
        hud(ctx, lt, "06:00", 1.0)

    def sfx(self):
        return [(1.2, S.pop(), 0.4), (3.9, S.stamp_hit(), 0.8), (4.1, S.glitch_sfx(0.3), 0.4)]


class G_Lista(Scene):
    """Peinarte, comer tiburón enterrado, un duelo... y quizá América antes que Colón."""
    t0, t1, trans = 19.3, 30.7, "zoom"
    B = Pose(x=330, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 7.5 else "flipando", self.B, expr="hablando" if lt < 7.5 else "flipando"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.6)

    def mid(self, ctx, lt, jp):
        items = ((0.2, "PEINARTE"), (2.2, "TIBURÓN ENTERRADO"), (4.6, "UN DUELO"), (7.5, "AMÉRICA"))
        for k, (t, s) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x, y = 900 + (k % 2) * 560, 300 + (k // 2) * 360
            ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
            rounded(ctx, -230, -140, 460, 280, 20); ctx.set_source_rgb(0.93, 0.90, 0.82); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            if k == 0:
                V.comb(ctx, 0, -10, 1.8, -10)
            elif k == 1:
                V.shark(ctx, 0, 0, 0.6, 0.4)
            elif k == 2:
                V.round_shield(ctx, -70, 0, 60); V.axe(ctx, 60, -60, 0.8, 20)
            else:
                V.drakkar(ctx, 0, 60, 0.35, lt)
            ctx.restore()
            text_center(ctx, s, x, y + 135, 38, WHITE, "Inter Display", outline=6, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "06:00", 1.0)

    def sfx(self):
        return [(t, S.pop(400 + k * 100, 1100), 0.5) for k, t in enumerate((0.2, 2.2, 4.6, 7.5))]


class G_Titulo(Scene):
    """¿Sobrevivirías un día con los vikingos?"""
    t0, t1, trans = 30.7, 36.3, "flash"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 1.6 else "chulo", self.B, expr="pensativo" if lt < 1.6 else "chulo"), ()

    def bg(self, ctx, lt):
        V.mar(ctx, lt)
        V.drakkar(ctx, 1350, 760, 0.9, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS", 1250, 160, win(lt, 1.6, 2.0), 100, WHITE, 12, -4)
        pop_text(ctx, "UN DÍA CON LOS", 1250, 280, win(lt, 2.0, 2.4), 80, WHITE, 10, -4)
        pop_text(ctx, "VIKINGOS?", 1250, 410, win(lt, 2.4, 2.8), 130, GOLD, 14, -4)
        hud(ctx, lt, "06:00", 1.0)
        if lt > 5.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.2, 5.55)); ctx.paint()

    def sfx(self):
        return [(1.6, S.boom(0.8), 0.6), (2.0, S.pop(), 0.4), (2.4, S.boom(1.0), 0.7)]


# =============================================================================
# BLOQUE 1 · GRANJEROS Y CASA LARGA (57.3 s)
# =============================================================================
class C_Granjero(Scene):
    """No eres guerrero: granjeros. «Vikingo» era una actividad: irse de expedición... y volver a la cosecha."""
    t0, t1, trans = 0.0, 22.9, "open"
    B = Pose(x=460, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 10.8:
            p = self.B.copy(expr="feliz", torso=16 + 8 * math.sin(lt * 4))
            return reach(p, "r", (640 + 50 * math.sin(lt * 4), 820)).copy(hand_r="puno"), ARM_R
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.0) if (lt < 14.9 or lt > 19.9) else V.mar(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 10.8:
            for k in range(3):
                P.sheep(ctx, 1000 + k * 200, 900, 0.8, lt + k)
            V4.cow(ctx, 1600, 900, 0.8, lt, -1)
        elif 14.9 < lt < 19.9:
            V.drakkar(ctx, lerp(2300, 1350, ease_out(win(lt, 14.9, 16.5))), 780, 0.8, lt)
        elif lt > 19.9:
            for k in range(30):
                V4.wheat(ctx, 900 + k * 30, 940, 130, lt, 0.0)

    def front(self, ctx, lt, jp):
        if lt < 10.8:
            jj = world_joints(jp)
            x, y, a = P.hand_frame(jj, "r")
            V4.sickle(ctx, x, y, 1.0, a)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ERES GUERRERO", 1250, 150, win(lt, 1.5, 1.9) * (lt < 3.3), 76, WHITE, 10, -3)
        stamp(ctx, "GRANJERO", 1250, 180, win(lt, 3.3, 3.7) * (lt < 10.8), 110, (0.2, 0.6, 0.3), -6)
        pop_text(ctx, "«VIKINGO» = UNA ACTIVIDAD", 1200, 150, win(lt, 10.9, 11.3) * (lt < 14.9), 64, GOLD, 10, -3)
        pop_text(ctx, "COMERCIAR... O SAQUEAR", 1250, 150, win(lt, 15.0, 15.4) * (lt < 19.9), 66, RED, 10, -3)
        pop_text(ctx, "Y A CASA, A LA COSECHA", 1250, 150, win(lt, 20.0, 20.4), 66, GREEN, 10, -3)
        hud(ctx, lt, "06:30", 1.0)

    def sfx(self):
        return [(1.5, S.pop(), 0.4), (3.3, S.stamp_hit(), 0.7), (10.9, S.pop(), 0.4), (14.9, S.whoosh(1.0, False), 0.5), (20.0, S.pop(), 0.4)]


class C_CasaLarga(Scene):
    """Casa larga: 30 m, fuego eterno, bancos que son camas, animales al fondo. Oscuro, caliente, ahumado y con olor a vaca."""
    t0, t1, trans = 22.9, 51.3, "whip"
    TR = Trayecto([(0.5, 250), (6.0, 900)])

    def jager(self, lt):
        B = Pose(x=250, ground=900, scale=1.7, expr="sorprendido")
        if lt < 6.0:
            return self.TR.pose(lt, B), ()
        if lt < 24.0:
            return pose("presentar" if lt < 15 else "explicar", B.copy(x=900), expr="hablando"), ()
        return pose("facepalm", B.copy(x=900), expr="asco"), ()

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.25, 0.4 + 0.6 * win(lt, 24, 27), fire_x=1250)

    def mid(self, ctx, lt, jp):
        if lt > 12.0:
            ctx.rectangle(1760, 300, 20, 580); ctx.set_source_rgb(*V.WOOD_D); ctx.fill()
            V4.cow(ctx, 1860, 900, 0.8, lt, -1)
        if lt > 15.6:
            glow(ctx, 1800, 700, 260, (1, 0.6, 0.3), 0.25)
        if lt > 24.0:
            stink(ctx, jp.x, 420, lt, 3, (0.5, 0.5, 0.5))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CASA LARGA", 1250, 140, win(lt, 0.2, 0.6) * (lt < 7.3), 96, GOLD, 12, -4)
        pop_text(ctx, "≈ 30 METROS", 1250, 140, win(lt, 2.2, 2.6) * (lt < 3.6), 64, WHITE, 10, 4)
        pop_text(ctx, "FUEGO QUE NUNCA SE APAGA", 1250, 140, win(lt, 3.6, 4.0) * (lt < 7.3), 60, (1, 0.6, 0.2), 10, -3)
        pop_text(ctx, "BANCOS = CAMAS", 1250, 140, win(lt, 7.4, 7.8) * (lt < 12.0), 76, WHITE, 10, -3)
        pop_text(ctx, "LOS ANIMALES", 1600, 260, win(lt, 12.1, 12.5) * (lt < 18.9), 64, GOLD, 10, -3)
        pop_text(ctx, "CALEFACCIÓN", 1600, 340, win(lt, 15.7, 16.1) * (lt < 18.9), 56, (1, 0.6, 0.3), 8, -3)
        pop_text(ctx, "TURBA Y MADERA", 1250, 140, win(lt, 19.0, 19.4) * (lt < 24.0), 70, WHITE, 10, -3)
        for i, (t, s) in enumerate(((27.0, "OSCURO"), (27.5, "CALIENTE"), (28.0, "AHUMADO"))):
            pop_text(ctx, s, 1250, 140 + i * 80, win(lt, t, t + 0.3), 56, WHITE, 8, -3)
        hud(ctx, lt, "07:00", 1.0, 0.95, 27.5, 28.5)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (3.6, S.whoosh(0.5, False), 0.3), (7.4, S.pop(), 0.4), (12.1, S.pop(150, 100, 0.3), 0.5),
                (19.0, S.pop(), 0.4)] + [(27.0 + i * 0.5, S.pop(), 0.3) for i in range(3)]


class C_Nieve(Scene):
    """Te levantas, sales a la nieve a lavarte. Primer mito que se cae."""
    t0, t1, trans = 51.3, 57.35, "whip"
    TR = Trayecto([(0.2, 300), (3.0, 900)])

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.8, expr="nervioso")
        if lt < 3.0:
            return self.TR.pose(lt, B), ()
        return pose("miedo", B.copy(x=900), expr="asustado").copy(hip_lift=abs(math.sin(lt * 14)) * 6), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡QUÉ FRÍO!", 1300, 200, win(lt, 3.1, 3.4), 90, (0.6, 0.85, 1), 12, 5)
        pop_text(ctx, "MITO Nº 1...", 1300, 340, win(lt, 3.8, 4.2), 76, GOLD, 10, -3)
        hud(ctx, lt, "07:30", 0.95)

    def sfx(self):
        return [(0.2, S.whoosh(0.6), 0.4), (3.1, S.pop(900, 400, 0.2), 0.4), (3.8, S.boom(0.6), 0.5)]


# =============================================================================
# BLOQUE 2 · HIGIENE (54.9 s)
# =============================================================================
class L_Kit(Scene):
    """Bastante limpios: peines, pinzas, cucharillas para las orejas, palillos."""
    t0, t1, trans = 0.0, 13.0, "open"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="feliz")
        jj = world_joints(p)
        k = (lt * 1.3) % 1
        return reach(p, "r", (jj["head"][0] + 40, jj["head"][1] - 50 + 70 * k)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.4)

    def mid(self, ctx, lt, jp):
        items = ((5.0, lambda c, x, y: V.comb(c, x, y, 1.3)), (6.3, lambda c, x, y: V.tweezers(c, x, y, 1.2)),
                 (7.5, lambda c, x, y: V.ear_spoon(c, x, y, 1.2)), (9.2, lambda c, x, y: V.ear_spoon(c, x, y - 10, 0.8)))
        for k, (t, f) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u > 0:
                ctx.save(); ctx.translate(950 + k * 240, 600); ctx.scale(u, u); f(ctx, 0, 0); ctx.restore()

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        V.comb(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.7, 80)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÁS LIMPIOS DE LO QUE CREES", 1250, 150, win(lt, 0.2, 0.6) * (lt < 4.7), 60, GREEN, 10, -3)
        for i, (t, s) in enumerate(((5.0, "PEINES"), (6.3, "PINZAS"), (7.5, "OREJAS"), (9.2, "DIENTES"))):
            pop_text(ctx, s, 950 + i * 240, 780, win(lt, t, t + 0.3), 44, WHITE, 6, -3)
        hud(ctx, lt, "07:30", 0.95)

    def sfx(self):
        return [(0.2, S.coins(2), 0.4)] + [(t, S.pop(700, 1300), 0.4) for t in (5.0, 6.3, 7.5, 9.2)]


class L_Cronista(Scene):
    """Un cronista inglés se quejaba: se peinaban a diario, se bañaban los sábados... y conquistaban a las inglesas."""
    t0, t1, trans = 13.0, 28.8, "whip"

    def jager(self, lt):
        B = Pose(x=1450, ground=900, scale=1.8, facing=-1, expr="chulo")
        if lt < 12.9:
            return pose("chulo", B, expr="guino"), ()
        return pose("enamorado", B, expr="enamorado"), ()

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=480, ground=900, scale=1.8, expr="enfadado")
        draw_extra(ctx, pose("senalar", p, expr="enfadado"), "nicolas")
        text_center(ctx, "CRONISTA INGLÉS", 480, 310, 36, GOLD, "Inter Display", outline=6)
        if lt > 12.9:
            for k in range(2):
                q = Pose(x=lerp(2200, 1150 + k * 120, ease_out(win(lt, 12.9, 13.8))), ground=900, scale=1.4, facing=1, expr="enamorado")
                draw_extra(ctx, pose("celebrar", q, expr="enamorado"), "abuela" if k else "jersey")
            for k in range(3):
                heart(ctx, 1300 + k * 60, 380 - (lt * 40 + k * 30) % 120, 18)

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((5.2, "SE PEINAN A DIARIO"), (7.0, "BAÑO LOS SÁBADOS"), (8.8, "SE CAMBIAN DE ROPA"))):
            pop_text(ctx, s, 960, 160 + i * 80, win(lt, t, t + 0.3) * (lt < 11.1), 54, WHITE, 8, -3)
        pop_text(ctx, "¿EL PROBLEMA?", 960, 160, win(lt, 11.1, 11.5) * (lt < 12.9), 76, GOLD, 10, -3)
        stamp(ctx, "LIGABAN", 960, 200, win(lt, 13.0, 13.4), 110, RED, -6)
        hud(ctx, lt, "08:00", 0.95)

    def sfx(self):
        return [(5.2 + i * 1.8, S.pop(), 0.4) for i in range(3)] + [(11.1, S.pop(), 0.4), (13.0, S.stamp_hit(), 0.8), (13.2, S.coins(4), 0.3)]


class L_Sabado(Scene):
    """En islandés el sábado sigue siendo laugardagur: el día del baño."""
    t0, t1, trans = 28.8, 34.9, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("doble_pulgar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 0.3, 0.8))
        ctx.save(); ctx.translate(1300, 520); ctx.scale(u, u)
        rounded(ctx, -330, -220, 660, 440, 30); ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.rectangle(-330, -220, 660, 110); ctx.set_source_rgb(*RED); ctx.fill()
        text_center(ctx, "SÁBADO", 0, -145, 60, WHITE, "Inter Display", outline=0)
        text_center(ctx, "laugardagur", 0, 20, 70, INK, "Inter Display", outline=0)
        text_center(ctx, "= «DÍA DEL BAÑO»", 0, 130, 50, (0.2, 0.5, 0.8), "Inter Display", outline=0, alpha=win(lt, 2.5, 3.0))
        ctx.restore()

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "08:00", 0.95)

    def sfx(self):
        return [(0.3, S.pop(300, 1300, 0.15), 0.6), (2.5, S.whoosh(0.4), 0.4)]


class L_Dientes(Scene):
    """En Suecia: dientes limados con surcos. Un tatuaje... en los dientes."""
    t0, t1, trans = 34.9, 51.8, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("sorpresa" if lt < 10.8 else "doble_pulgar", self.B, expr="sorprendido" if lt < 10.8 else "riendo"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.1)

    def mid(self, ctx, lt, jp):
        V.filed_teeth(ctx, 1250, 560, 1.3 * back(win(lt, 2.5, 3.0)) + 0.01, win(lt, 4.0, 8.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SUECIA", 1250, 160, win(lt, 2.5, 2.9) * (lt < 10.8), 90, GOLD, 12, -4)
        pop_text(ctx, "SURCOS LIMADOS", 1250, 880, win(lt, 4.5, 4.9) * (lt < 10.8), 70, WHITE, 10, -3)
        stamp(ctx, "TATUAJE DENTAL", 1250, 880, win(lt, 12.7, 13.1), 90, RED, -6)
        hud(ctx, lt, "08:30", 0.95)

    def sfx(self):
        return [(2.5, S.pop(), 0.4)] + [(4.0 + k * 0.6, S.whoosh(0.15), 0.25) for k in range(6)] + [(12.7, S.stamp_hit(), 0.8)]


class L_Vestir(Scene):
    """Peinado y limpio, a vestirse. Y cae el mito más famoso."""
    t0, t1, trans = 51.8, 54.9, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("chulo", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.2, 0.2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL MITO MÁS FAMOSO", 1300, 260, win(lt, 2.6, 2.9), 76, GOLD, 10, -3)
        hud(ctx, lt, "08:30", 0.95)

    def sfx(self):
        return [(2.6, S.riser(0.6), 0.4)]


# =============================================================================
# BLOQUE 3 · CASCOS Y ARMAS (58.5 s)
# =============================================================================
class K_Cuernos(Scene):
    """El casco con cuernos no existía. En batalla, cualquiera te agarra de los cuernos."""
    t0, t1, trans = 0.0, 11.2, "open"

    def jager(self, lt):
        B = Pose(x=420, ground=900, scale=1.8)
        return pose("stop" if lt < 6 else "senalar", B, expr="chulo" if lt < 6 else "riendo"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.3)

    def mid(self, ctx, lt, jp):
        if lt < 6.0:
            V.horned_helmet(ctx, 1250, 620, 1.5, back(win(lt, 1.7, 2.2)))
        else:
            tug = win(lt, 8.1, 9.0)
            vx = 1250 - 120 * tug
            V.viking(ctx, vx, 900, lt, 1.7, -1, "asustado" if tug > 0 else "chulo", horns=True,
                     name="miedo" if tug > 0 else "chulo")
            e = Pose(x=1650, ground=900, scale=1.7, facing=-1, expr="riendo")
            draw_extra(ctx, reach(e, "r", (vx + 60, 420)), "herrero")

    def ui(self, ctx, lt, jp):
        stamp(ctx, "NO EXISTÍA", 1250, 200, win(lt, 1.8, 2.2) * (lt < 6.0), 110, RED, -6)
        pop_text(ctx, "0 ENCONTRADOS", 1250, 960, win(lt, 2.9, 3.3) * (lt < 6.0), 70, WHITE, 10, -3)
        pop_text(ctx, "¡TE AGARRAN!", 1300, 200, win(lt, 8.2, 8.5), 90, GOLD, 12, 5)
        hud(ctx, lt, "09:00", 0.95)

    def sfx(self):
        return [(1.8, S.stamp_hit(), 0.8), (2.9, S.pop(), 0.4), (8.1, S.whoosh(0.4), 0.5), (8.3, S.boom(0.6), 0.5)]


class K_Opera(Scene):
    """¿De dónde sale? De una ópera: 1876, el vestuario de una obra de Wagner. Y se quedó para siempre."""
    t0, t1, trans = 11.2, 27.2, "flash"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 11 else "facepalm", self.B, expr="hablando" if lt < 11 else "riendo"), ()

    def bg(self, ctx, lt):
        V.opera(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 3.4:
            for k in range(3):
                x = 950 + k * 300
                V.viking(ctx, x, 880, lt, 1.6, -1 if k else 1, "riendo", "celebrar" if k % 2 else "saludo", horns=True,
                         kind=("herrero", "harapos", "jersey")[k])
            P.notes(ctx, 1250, 380, lt, 4, 3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DE UNA ÓPERA", 1250, 160, win(lt, 2.0, 2.4) * (lt < 3.4), 96, GOLD, 12, -4)
        pop_text(ctx, "1876 · WAGNER", 1250, 160, win(lt, 3.5, 3.9) * (lt < 11), 80, WHITE, 10, -3)
        pop_text(ctx, "¡ESPECTACULAR!", 1250, 160, win(lt, 11.0, 11.4) * (lt < 13.5), 80, GOLD, 10, -3)
        pop_text(ctx, "PARA SIEMPRE", 1250, 160, win(lt, 13.5, 13.9), 90, RED, 12, -3)
        hud(ctx, lt, "09:00", 0.95)

    def sfx(self):
        return [(2.0, S.boom(0.6), 0.5), (3.5, S.pop(), 0.4), (11.0, S.coins(3), 0.4), (13.5, S.stamp_hit(), 0.6)]


class K_Armas(Scene):
    """Un solo casco casi completo, en Noruega: redondo y sin cuernos. Escudo, lanza o hacha. Espadas carísimas."""
    t0, t1, trans = 27.2, 44.0, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.5:
            return pose("presentar", self.B, expr="hablando"), ()
        p = self.B.copy(expr="chulo")
        return reach(p, "r", (620, 560)), ARM_R

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.3) if lt < 9.5 else V.casa_larga(ctx, lt, 0.2, 0.2, fire_x=1500)

    def mid(self, ctx, lt, jp):
        if lt < 9.5:
            u = back(win(lt, 4.0, 4.5))
            ctx.save(); ctx.translate(1250, 640); ctx.scale(2.4 * u + 0.01, 2.4 * u + 0.01)
            ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(*V.IRON); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            ctx.move_to(-60, -10); ctx.curve_to(-40, 10, -10, 10, -2, -10); ctx.move_to(60, -10); ctx.curve_to(40, 10, 10, 10, 2, -10)
            ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
            glow(ctx, 1250, 560, 300, (1, 1, 1), 0.15)
        else:
            V.round_shield(ctx, 950, 640, 110)
            ctx.move_to(1200, 900); ctx.line_to(1240, 300); ctx.set_source_rgb(*V.WOOD); ctx.set_line_width(12); ctx.stroke()
            ctx.move_to(1225, 300); ctx.line_to(1245, 220); ctx.line_to(1262, 300); ctx.close_path(); ctx.set_source_rgb(*V.IRON); ctx.fill()
            V.axe(ctx, 1450, 480, 1.6, 10)
            if lt > 13.5:
                ctx.move_to(1680, 820); ctx.line_to(1680, 380); ctx.set_source_rgb(0.85, 0.87, 0.9); ctx.set_line_width(22); ctx.stroke()
                ctx.move_to(1620, 820); ctx.line_to(1740, 820); ctx.set_source_rgb(*GOLD); ctx.set_line_width(16); ctx.stroke()
                glow(ctx, 1680, 600, 160, GOLD, 0.5)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1 CASCO CASI COMPLETO", 1250, 160, win(lt, 4.0, 4.4) * (lt < 9.5), 64, WHITE, 10, -3)
        pop_text(ctx, "REDONDO · SIN CUERNOS", 1250, 960, win(lt, 6.8, 7.2) * (lt < 9.5), 64, GOLD, 10, -3)
        pop_text(ctx, "ESCUDO · LANZA · HACHA", 1250, 160, win(lt, 9.6, 10.0) * (lt < 13.5), 64, WHITE, 10, -3)
        pop_text(ctx, "ESPADA = UNA JOYA", 1250, 160, win(lt, 13.6, 14.0), 76, GOLD, 10, -3)
        hud(ctx, lt, "09:30", 0.95)

    def sfx(self):
        return [(4.0, S.pop(300, 1300, 0.15), 0.6), (9.6, S.clink(1500, 0.3), 0.5), (13.6, S.coins(5), 0.5)]


class K_Berserker(Scene):
    """Berserkers: en trance, mordiendo el escudo, sin dolor. Nadie sabe cómo. Pero tú solo quieres desayunar."""
    t0, t1, trans = 44.0, 58.5, "glitch"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 11.6:
            return pose("miedo", self.B, expr="asustado").copy(hip_lift=abs(math.sin(lt * 6)) * 8), ()
        return pose("rascarse", self.B, expr="pensativo"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.6 if lt < 11.6 else 0.0)

    def mid(self, ctx, lt, jp):
        if lt < 11.6:
            sh = math.sin(lt * 30) * 8
            V.viking(ctx, 1300 + sh, 900, lt, 2.0, -1, "gritando", "biceps", beard=(0.55, 0.30, 0.15), shield=True,
                     kind="harapos")
            for k in range(6):
                a = lt * 3 + k
                ctx.move_to(1300 + math.cos(a) * 260, 520 + math.sin(a) * 200)
                ctx.line_to(1300 + math.cos(a) * 320, 520 + math.sin(a) * 250)
                ctx.set_source_rgba(1, 0.3, 0.2, 0.8); ctx.set_line_width(8); ctx.stroke()
        else:
            V.stockfish(ctx, 1300, 600, 1.5 * back(win(lt, 11.7, 12.2)) + 0.01, 10)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BERSERKERS", 1250, 140, win(lt, 0.2, 0.6) * (lt < 11.6), 100, RED, 12, -4)
        pop_text(ctx, "¿CÓMO LO HACÍAN?", 1250, 960, win(lt, 7.2, 7.6) * (lt < 11.6), 70, WHITE, 10, -3)
        pop_text(ctx, "¿DESAYUNAMOS?", 1300, 220, win(lt, 11.8, 12.2), 90, GOLD, 12, -3)
        hud(ctx, lt, "10:00", 0.95, 0.85, 0.5, 2.0)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 8 * (lt < 11.6) * win(lt, 1.5, 2.0))

    def sfx(self):
        return [(0.2, S.boom(1.0), 0.6), (2.0, S.drone(5.0, 40), 0.4), (11.6, S.pop(), 0.5)]


# =============================================================================
# BLOQUE 4 · COMIDA (61.5 s)
# =============================================================================
class F_Dos(Scene):
    """Dos comidas al día. Gachas, pan de cebada, queso, mantequilla, skyr... y mucho pescado."""
    t0, t1, trans = 0.0, 15.9, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="feliz")
        jj = world_joints(p)
        k = abs(math.sin(lt * 1.6))
        return reach(p, "r", (lerp(720, jj["head"][0] + 40, k), lerp(720, jj["head"][1] + 40, k))), ARM_R

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.15, 0.2, fire_x=1650)

    def mid(self, ctx, lt, jp):
        ctx.rectangle(720, 740, 900, 26); ctx.set_source_rgb(*V.WOOD); ctx.fill_preserve(); ctx.set_source_rgb(*INK)
        ctx.set_line_width(4); ctx.stroke()
        foods = ((7.3, lambda c, x: V5.bowl(c, x, 730, 0.8)), (8.4, lambda c, x: V4.bread(c, x, 720, 0.8)),
                 (9.4, lambda c, x: V5.bowl(c, x, 730, 0.7, (1, 0.95, 0.6))), (11.1, lambda c, x: V5.bowl(c, x, 730, 0.7, (1, 1, 0.98))),
                 (13.6, lambda c, x: V.stockfish(c, x, 690, 0.6, 90)))
        for k, (t, f) in enumerate(foods):
            if lt > t:
                f(ctx, 820 + k * 180)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        P.spoon(ctx, jj["hand_r"][0], jj["hand_r"][1], -40, 1.1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "2 COMIDAS AL DÍA", 1250, 160, win(lt, 0.2, 0.6) * (lt < 7.3), 80, GOLD, 10, -3)
        for k, (t, s) in enumerate(((7.3, "GACHAS"), (8.4, "PAN"), (9.4, "MANTEQUILLA"), (11.1, "SKYR"), (13.6, "PESCADO"))):
            pop_text(ctx, s, 820 + k * 180, 600, win(lt, t, t + 0.3), 36, WHITE, 6, -3)
        hud(ctx, lt, "10:00", 0.85)

    def sfx(self):
        return [(0.2, S.pop(), 0.4)] + [(t, S.pop(600, 1000), 0.3) for t in (7.3, 8.4, 9.4, 11.1, 13.6)]


class F_Bacalao(Scene):
    """Bacalao seco: colgado al frío hasta quedar duro como un palo. Dura años; perfecto para los barcos."""
    t0, t1, trans = 15.9, 25.1, "whip"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="sorprendido")
        k = abs(math.sin(lt * 5))
        return reach(p, "r", (650, 520 + 50 * k)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.0)
        V.drying_rack(ctx, 1150, 900, 6, lt)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        V.stockfish(ctx, jj["hand_r"][0] + 10, jj["hand_r"][1] - 60, 0.9, -20)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BACALAO SECO", 1250, 160, win(lt, 0.0, 0.4), 90, GOLD, 12, -4)
        pop_text(ctx, "¡TOC, TOC!", 800, 380, win(lt, 2.0, 2.3) * (lt < 5.2), 60, WHITE, 8, 5)
        pop_text(ctx, "DURA AÑOS", 1250, 280, win(lt, 5.2, 5.6), 76, WHITE, 10, -3)
        hud(ctx, lt, "10:30", 0.85)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(2.0 + k * 0.6, S.stamp_hit(), 0.3) for k in range(5)]


class F_Hakarl(Scene):
    """Hákarl: el tiburón de Groenlandia es tóxico fresco; se entierra semanas, se seca meses. Huele a amoníaco... o a orina."""
    t0, t1, trans = 25.1, 49.5, "glitch"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 17.8:
            return pose("explicar" if lt < 10 else "senalar", self.B, expr="hablando" if lt < 10 else "sorprendido"), ()
        if lt < 21.4:
            return pose("miedo", self.B, expr="asco").copy(hip_lift=hop(lt, 17.8, 50)), ()
        return pose("pulgar_arriba", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.2)

    def mid(self, ctx, lt, jp):
        if lt < 10.3:
            V.shark(ctx, 1250, 760, 1.2, 0)
            if lt > 6.7:
                stamp(ctx, "TÓXICO FRESCO", 1250, 560, win(lt, 6.8, 7.2), 70, RED, -6)
        elif lt < 15.0:
            V.shark(ctx, 1250, 860, 1.2, win(lt, 10.3, 12.0))
            days = int(lerp(1, 42, win(lt, 11.0, 15.0)))
            text_center(ctx, f"{days} DÍAS BAJO GRAVA", 1250, 560, 56, WHITE, "Inter Display", outline=8)
        elif lt < 17.8:
            V.drying_rack(ctx, 1250, 900, 0, lt)
            for k in range(5):
                rounded(ctx, 1050 + k * 90, 640 + 6 * math.sin(lt * 2 + k), 60, 120, 8); ctx.set_source_rgb(0.85, 0.80, 0.62)
                ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            months = int(lerp(1, 5, win(lt, 15.0, 17.5)))
            text_center(ctx, f"{months} MESES AL AIRE", 1250, 520, 56, WHITE, "Inter Display", outline=8)
        else:
            V.hakarl_cubes(ctx, 1250, 760, 1.6)
            stink(ctx, 1250, 680, lt, 5, (0.85, 0.80, 0.25))
            flies(ctx, 1250, 620, lt, 5, 160)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HÁKARL", 1250, 160, win(lt, 2.0, 2.4) * (lt < 10.3), 110, GOLD, 12, -4)
        pop_text(ctx, "TIBURÓN FERMENTADO", 1250, 280, win(lt, 5.1, 5.5) * (lt < 6.7), 60, WHITE, 8, -3)
        pop_text(ctx, "AMONÍACO", 1350, 170, win(lt, 17.9, 18.2) * (lt < 19.8), 90, (0.85, 0.8, 0.25), 12, -4)
        pop_text(ctx, "...U ORINA", 1350, 290, win(lt, 19.8, 20.1), 76, (0.85, 0.8, 0.25), 10, 4)
        pop_text(ctx, "UN MANJAR", 1350, 400, win(lt, 21.5, 21.9), 70, GOLD, 10, -3)
        hud(ctx, lt, "11:00", 0.85, 0.7, 17.8, 18.6)

    def sfx(self):
        return [(2.0, S.boom(0.6), 0.5), (6.8, S.stamp_hit(), 0.7), (10.3, S.whoosh(0.6, False), 0.4), (15.0, S.whoosh(0.4), 0.3),
                (17.8, S.glitch_sfx(0.4), 0.6), (19.8, S.pop(200, 120, 0.3), 0.5), (21.5, S.coins(2), 0.3)]


class F_Cuerno(Scene):
    """Cerveza o hidromiel, en cuernos: los cuernos en la mesa, no en la cabeza. A la asamblea: hoy hay juicio."""
    t0, t1, trans = 49.5, 61.5, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 7.7:
            p = self.B.copy(expr="feliz")
            jj = world_joints(p)
            k = abs(math.sin(lt * 1.3))
            return reach(p, "r", (lerp(760, jj["head"][0] + 50, k), lerp(640, jj["head"][1] + 30, k))), ARM_R
        return pose("senalar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.2, 0.2, fire_x=1500) if lt < 7.7 else V.thing_field(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt < 7.7:
            jj = world_joints(jp)
            V.drinking_horn(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.8, -30 - 40 * abs(math.sin(lt * 1.3)))

    def mid(self, ctx, lt, jp):
        if 4.7 < lt < 7.7:
            V.horned_helmet(ctx, 1350, 520, 1.0, 1.0)
            V.drinking_horn(ctx, 1350, 760, 1.4, 0)
            check(ctx, 1600, 760, 1.2, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HIDROMIEL", 1300, 160, win(lt, 0.0, 0.4) * (lt < 4.7), 90, GOLD, 12, -4)
        pop_text(ctx, "CUERNOS: EN LA MESA", 1300, 160, win(lt, 4.8, 5.2) * (lt < 7.7), 70, WHITE, 10, -3)
        pop_text(ctx, "HOY HAY JUICIO", 1300, 200, win(lt, 10.3, 10.7), 90, RED, 12, -4)
        hud(ctx, lt, "12:00", 0.7)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.8, S.stamp_hit(), 0.5), (7.7, S.whoosh(0.5), 0.4), (10.3, S.boom(0.7), 0.5)]


# =============================================================================
# BLOQUE 5 · EL THING (60.5 s)
# =============================================================================
class T_Thing(Scene):
    """El thing: leyes, disputas, juicios. Hablaban todos los hombres libres. Althing, 930. El recitador de la ley."""
    t0, t1, trans = 0.0, 28.7, "open"
    B = Pose(x=300, ground=960, scale=1.5)

    def jager(self, lt):
        return pose("explicar" if lt < 18.9 else "flipando", self.B, expr="hablando" if lt < 18.9 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.thing_field(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(7):
            a = math.pi * (0.15 + k * 0.12)
            x = 1000 + math.cos(a) * 500
            V.viking(ctx, x, 1000, lt, 1.1, 1 if x < 1100 else -1, ("feliz", "hablando", "aburrido")[k % 3],
                     "explicar" if (k + int(lt)) % 4 == 0 else None, kind=("harapos", "herrero", "jersey")[k % 3],
                     beard=((0.85, 0.55, 0.2), (0.4, 0.25, 0.12), (0.9, 0.85, 0.7))[k % 3])
        if lt > 18.9:
            p = V.viking(ctx, 1500, 700, lt, 1.4, -1, "hablando", "explicar_uno", beard=(0.95, 0.95, 0.92), kind="dickens")
            text_center(ctx, "RECITADOR DE LA LEY", 1500, 230, 36, GOLD, "Inter Display", outline=6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL THING", 1250, 140, win(lt, 0.0, 0.4) * (lt < 11.1), 100, GOLD, 12, -4)
        for i, (t, s) in enumerate(((3.8, "LEYES"), (5.3, "DISPUTAS"), (6.8, "JUICIOS"))):
            pop_text(ctx, s, 1000 + i * 250, 260, win(lt, t, t + 0.3) * (lt < 11.1), 50, WHITE, 8, -3)
        pop_text(ctx, "ALTHING · ISLANDIA · 930", 1250, 140, win(lt, 11.2, 11.6) * (lt < 18.9), 70, GOLD, 10, -3)
        pop_text(ctx, "DE LOS PARLAMENTOS MÁS ANTIGUOS", 1250, 240, win(lt, 13.0, 13.4) * (lt < 18.9), 50, WHITE, 8, -3)
        pop_text(ctx, "TODO DE MEMORIA", 1150, 140, win(lt, 21.0, 21.4), 76, WHITE, 10, -3)
        hud(ctx, lt, "12:30", 0.7)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5)] + [(t, S.pop(), 0.35) for t in (3.8, 5.3, 6.8)] + [(11.2, S.pop(), 0.4), (18.9, S.whoosh(0.5), 0.4)]


class T_Holmgang(Scene):
    """Holmgang: un duelo con reglas sobre una zona marcada; quien sale o se rinde, pierde. Un juicio a hachazos."""
    t0, t1, trans = 28.7, 42.1, "flash"
    B = Pose(x=250, ground=1000, scale=1.4)

    def jager(self, lt):
        return pose("flipando", self.B, expr="flipando").copy(hip_lift=abs(math.sin(lt * 6)) * 8), ()

    def bg(self, ctx, lt):
        V.thing_field(ctx, lt)
        V.holmgang_cloth(ctx, 1050, 780, 640, 150)

    def mid(self, ctx, lt, jp):
        push = win(lt, 9.0, 10.5)
        a = abs(math.sin(lt * 4))
        V.viking(ctx, 880 + 40 * a, 880, lt, 1.5, 1, "enfadado", "stop", shield=True, kind="herrero")
        V.viking(ctx, 1250 + 300 * push, 880, lt, 1.5, -1, "gritando" if push > 0 else "enfadado", "stop", shield=True,
                 beard=(0.4, 0.25, 0.12))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HOLMGANG", 1250, 140, win(lt, 1.5, 1.9), 110, RED, 12, -4)
        pop_text(ctx, "UN DUELO CON REGLAS", 1250, 260, win(lt, 3.6, 4.0) * (lt < 9.0), 60, WHITE, 8, -3)
        pop_text(ctx, "¡FUERA! PIERDE", 1500, 260, win(lt, 10.0, 10.3), 70, GOLD, 10, 4)
        hud(ctx, lt, "13:00", 0.7)

    def sfx(self):
        clangs = [(5.2 + k * 0.8, S.clink(1500 + (k % 3) * 300, 0.25), 0.4) for k in range(5)]
        return clangs + [(1.5, S.boom(0.8), 0.6), (9.0, S.whoosh(0.6), 0.5), (10.0, S.stamp_hit(), 0.6)]


class T_Proscrito(Scene):
    """Peor que morir: proscrito. Sin derechos, cualquiera podía matarte. Solo, en una tierra helada."""
    t0, t1, trans = 42.1, 56.4, "glitch"
    TR = Trayecto([(5.5, 960), (12.0, 1500)])

    def jager(self, lt):
        B = Pose(x=960, ground=900, scale=1.7, expr="triste")
        if lt < 5.5:
            return pose("llorar", B, expr="llorando"), ()
        return self.TR.pose(lt, B), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=1.0, house=False)
        ctx.set_source_rgba(0.1, 0.12, 0.2, 0.35); ctx.paint()

    def ui(self, ctx, lt, jp):
        stamp(ctx, "PROSCRITO", 960, 200, win(lt, 2.2, 2.6), 120, RED, -6, "fuera de la ley")
        pop_text(ctx, "SIN DERECHOS", 960, 960, win(lt, 5.6, 6.0) * (lt < 9.7), 70, WHITE, 10, -3)
        pop_text(ctx, "SOLO · HIELO", 960, 960, win(lt, 9.8, 10.2), 70, (0.6, 0.85, 1), 10, -3)
        hud(ctx, lt, "13:30", 0.7, 0.5, 2.2, 4.0)

    def sfx(self):
        return [(2.2, S.stamp_hit(), 0.9), (2.3, S.boom(1.0), 0.5), (5.6, S.drone(6.0, 45), 0.5)]


class T_Mujeres(Scene):
    """Y en esta sociedad, las mujeres tenían más poder del que imaginas."""
    t0, t1, trans = 56.4, 60.5, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("presentar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.1, 0.1, fire_x=1500)

    def mid(self, ctx, lt, jp):
        p = Pose(x=lerp(2100, 1300, ease_out(win(lt, 0.5, 1.6))), ground=900, scale=1.9, facing=-1, expr="chulo")
        draw_extra(ctx, pose("jarras", p, expr="chulo"), "abuela")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÁS PODER", 1300, 200, win(lt, 2.0, 2.4), 100, GOLD, 12, -4)
        hud(ctx, lt, "14:00", 0.7)

    def sfx(self):
        return [(0.5, S.whoosh(0.6, False), 0.4), (2.0, S.boom(0.6), 0.5)]


# =============================================================================
# BLOQUE 6 · MUJERES (44.4 s)
# =============================================================================
class W_Llaves(Scene):
    """Podían heredar y tener tierras. Las llaves al cinturón. Y dirigían la granja cuando los hombres se iban."""
    t0, t1, trans = 0.0, 15.9, "open"
    B = Pose(x=360, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 10.5 else "saludo", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.0) if lt > 10.5 else V.casa_larga(ctx, lt, 0.1, 0.1, fire_x=1650)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1150, ground=900, scale=1.9, facing=-1, expr="chulo")
        draw_extra(ctx, pose("senalar_izq" if lt > 10.5 else "jarras", p, expr="chulo"), "abuela")
        jj = world_joints(p)
        V.keys_belt(ctx, jj["hip"][0] - 20, jj["hip"][1] - 10, 0.9, lt)
        if lt < 3.9:
            F.scroll(ctx, 1550, 400, win(lt, 0.4, 1.2), lt, [("TIERRAS", 34, INK), ("a su nombre", 30, INK)], "HERENCIA", 380, 260)
        if lt > 10.5:
            V.drakkar(ctx, lerp(1500, 2600, ease(win(lt, 10.5, 15.0))), 760, 0.5, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LAS LLAVES DE LA CASA", 1300, 160, win(lt, 3.9, 4.3) * (lt < 10.5), 64, GOLD, 10, -3)
        pop_text(ctx, "ELLA DIRIGE LA GRANJA", 1250, 160, win(lt, 11.0, 11.4), 66, GOLD, 10, -3)
        hud(ctx, lt, "14:00", 0.7)

    def sfx(self):
        return [(0.4, S.pop(), 0.4), (3.9, S.clink(2400, 0.4), 0.5), (10.5, S.whoosh(0.8), 0.4), (11.0, S.pop(), 0.4)]


class W_Divorcio(Scene):
    """Podían divorciarse: declararlo ante testigos en la puerta y junto a la cama. Y recuperaban su dote."""
    t0, t1, trans = 15.9, 29.0, "whip"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("flipando" if lt < 3 else "explicar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.15, 0.1, fire_x=1700)

    def mid(self, ctx, lt, jp):
        P.door(ctx, 1450, 900, 1.0)
        p = Pose(x=1250, ground=900, scale=1.8, facing=1, expr="enfadado")
        draw_extra(ctx, pose("senalar", p, expr="enfadado"), "abuela")
        V.viking(ctx, 900, 900, lt, 1.6, 1, "asustado", "miedo", kind="harapos")
        for k in range(2):
            draw_extra(ctx, Pose(x=650 + k * 120, ground=920, scale=1.1, expr="sorprendido"), "jersey")

    def ui(self, ctx, lt, jp):
        stamp(ctx, "DIVORCIO", 1250, 200, win(lt, 1.4, 1.8), 110, RED, -6)
        pop_text(ctx, "ANTE TESTIGOS", 700, 560, win(lt, 3.1, 3.4), 44, WHITE, 6, -3)
        pop_text(ctx, "EN LA PUERTA... Y LA CAMA", 1250, 960, win(lt, 4.0, 4.4), 54, WHITE, 8, -3)
        hud(ctx, lt, "14:30", 0.7)

    def sfx(self):
        return [(1.4, S.stamp_hit(), 0.9), (3.1, S.pop(), 0.4), (9.1, S.coins(4), 0.4)]


class W_Thralls(Scene):
    """No todo era idílico: había esclavos, los thralls. Ahora, súbete al barco."""
    t0, t1, trans = 29.0, 44.45, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("triste" if lt < 10.9 else "celebrar", self.B, expr="triste" if lt < 10.9 else "estrella"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.3) if lt < 10.9 else V.mar(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 10.9:
            for k in range(3):
                draw_extra(ctx, pose("triste", Pose(x=1050 + k * 200, ground=900, scale=1.4, expr="triste"), expr="triste"), "harapos")
            P.chains(ctx, 1000, 860, 1500, 860, lt, 12)
        else:
            V.drakkar(ctx, 1300, 780, 0.9, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO TODO ERA IDÍLICO", 1250, 150, win(lt, 0.0, 0.4) * (lt < 1.7), 70, WHITE, 10, -3)
        pop_text(ctx, "THRALLS: ESCLAVOS", 1250, 150, win(lt, 1.8, 2.2) * (lt < 10.9), 76, RED, 10, -3)
        pop_text(ctx, "¡AL BARCO!", 1300, 200, win(lt, 11.0, 11.4), 110, GOLD, 12, -4)
        hud(ctx, lt, "15:00", 0.7)

    def sfx(self):
        return [(1.8, S.drone(6.0, 45), 0.4), (10.9, S.whoosh(0.6), 0.5), (11.0, S.boom(0.8), 0.6)]


# =============================================================================
# BLOQUE 7 · BARCOS Y VIAJES (66.5 s)
# =============================================================================
class B_Drakkar(Scene):
    """El drakkar: ligero, flexible, poco fondo para ríos y playas. Vela y remos."""
    t0, t1, trans = 0.0, 13.5, "open"

    def jager(self, lt):
        return pose("celebrar" if lt < 6 else "senalar", Pose(x=1520, ground=700 + 7 * math.sin(lt * 1.6), scale=1.15), expr="estrella"), ()

    def bg(self, ctx, lt):
        V.mar(ctx, lt, 0.1)

    def mid(self, ctx, lt, jp):
        pass

    def front(self, ctx, lt, jp):
        V.drakkar(ctx, 1150, 740, 1.2, lt, True, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DRAKKAR", 960, 140, win(lt, 0.0, 0.4), 110, GOLD, 12, -4)
        for i, (t, s) in enumerate(((4.4, "LIGERO"), (5.8, "FLEXIBLE"), (7.6, "POCO FONDO"))):
            pop_text(ctx, s, 400, 300 + i * 90, win(lt, t, t + 0.3), 56, WHITE, 8, -3)
        hud(ctx, lt, "15:30", 0.7)

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6)] + [(t, S.pop(), 0.35) for t in (4.4, 5.8, 7.6)] + [(k * 1.3, S.whoosh(0.4), 0.2) for k in range(10)]


class B_Sofia(Scene):
    """Ríos hasta Constantinopla, guardia del emperador. En Santa Sofía, runas: «Halfdan estuvo aquí». Grafitis como en Pompeya."""
    t0, t1, trans = 13.5, 35.5, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 9.0:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("senalar" if lt < 18.4 else "doble_pulgar", self.B, expr="sorprendido" if lt < 18.4 else "riendo"), ()

    def bg(self, ctx, lt):
        V.mapa_atlantico(ctx, lt, 0) if lt < 9.0 else V.santa_sofia(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 9.0:
            u = win(lt, 3.0, 8.0)
            ctx.move_to(1560, 420); ctx.line_to(1560 + 250 * u, 420 + 500 * u)
            ctx.set_source_rgb(*RED); ctx.set_line_width(8); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
            if u >= 1:
                text_center(ctx, "CONSTANTINOPLA", 1700, 960, 40, WHITE, "Inter Display", outline=6)
        else:
            V.runes(ctx, 740, 650, 0.6, win(lt, 9.5, 14.0), (0.25, 0.2, 0.15))
            if lt > 14.6:
                glow(ctx, 900, 668, 220, (1, 0.95, 0.5), 0.35)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GUARDIA DEL EMPERADOR", 1150, 150, win(lt, 5.0, 5.4) * (lt < 9.0), 60, GOLD, 10, -3)
        pop_text(ctx, "SANTA SOFÍA", 1250, 150, win(lt, 9.1, 9.5) * (lt < 14.6), 90, GOLD, 12, -4)
        pop_text(ctx, "«HALFDAN ESTUVO AQUÍ»", 1150, 150, win(lt, 14.7, 15.1), 70, WHITE, 10, -3)
        pop_text(ctx, "COMO EN POMPEYA", 1150, 260, win(lt, 20.7, 21.1), 66, GOLD, 10, -3)
        hud(ctx, lt, "16:00", 0.7)

    def sfx(self):
        return [(3.0, S.whoosh(1.0), 0.4), (9.1, S.boom(0.6), 0.5)] + [(9.5 + k * 0.6, S.stamp_hit(), 0.25) for k in range(7)] + [(14.7, S.coins(3), 0.4)]


class B_America(Scene):
    """Hacia el año 1000, a América: Terranova. Estudio de 2021: la madera se cortó en 1021. Casi 500 años antes que Colón."""
    t0, t1, trans = 35.5, 53.6, "zoom"
    B = Pose(x=1650, ground=900, scale=1.5, facing=-1)

    def jager(self, lt):
        return pose("celebrar" if lt > 15.6 else "senalar_izq", self.B, expr="estrella" if lt > 15.6 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.mapa_atlantico(ctx, lt, win(lt, 1.5, 6.0))

    def mid(self, ctx, lt, jp):
        if lt > 8.7:
            u = back(win(lt, 8.7, 9.2))
            ctx.save(); ctx.translate(700, 760); ctx.scale(u, u)
            ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.set_source_rgb(0.72, 0.52, 0.30); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            for r in range(20, 110, 18):
                ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(0.4, 0.25, 0.12, 0.5); ctx.set_line_width(3); ctx.stroke()
            ctx.restore()
            text_center(ctx, "AÑO 1021", 700, 930, 60, GOLD, "Inter Display", outline=8, alpha=win(lt, 11.0, 11.4))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡AMÉRICA!", 960, 120, win(lt, 2.0, 2.4) * (lt < 8.7), 110, GOLD, 12, -4)
        pop_text(ctx, "ESTUDIO DE 2021", 960, 120, win(lt, 8.8, 9.2) * (lt < 15.6), 76, WHITE, 10, -3)
        stamp(ctx, "500 AÑOS ANTES QUE COLÓN", 960, 160, win(lt, 15.7, 16.1), 70, RED, -5)
        hud(ctx, lt, "16:30", 0.7, 0.8, 15.6, 16.4)

    def sfx(self):
        return [(1.5, S.riser(4.5), 0.4), (6.0, S.boom(0.8), 0.6), (8.8, S.pop(), 0.4), (11.0, S.coins(3), 0.4), (15.7, S.stamp_hit(), 0.8)]


class B_Cristal(Scene):
    """Sin brújula: sol, estrellas, aves... y quizá un cristal para ver el sol entre nubes. Vuelves a casa. Cae la noche."""
    t0, t1, trans = 53.6, 66.5, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 10.6:
            p = self.B.copy(expr="pensativo")
            return reach(p, "r", (760, 420)), ARM_R
        return pose("bostezar", self.B, expr="bostezo"), ()

    def bg(self, ctx, lt):
        V.mar(ctx, lt, 0.6 if lt < 10.6 else 0.2)
        if lt > 10.6:
            ctx.set_source_rgba(0.05, 0.05, 0.2, 0.5 * win(lt, 10.6, 12.5)); ctx.paint()

    def mid(self, ctx, lt, jp):
        if lt < 10.6:
            for k in range(3):
                x = (lt * 80 + k * 300) % 2200 - 100
                ctx.move_to(x, 260 + k * 30); ctx.curve_to(x + 20, 240 + k * 30, x + 40, 240 + k * 30, x + 60, 260 + k * 30)
                ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            for k in range(4):
                rounded(ctx, 900 + k * 260 + 30 * math.sin(lt * 0.5 + k), 120, 300, 110, 55); ctx.set_source_rgba(0.6, 0.6, 0.65, 0.9)
                ctx.fill()
            if lt > 4.8:
                glow(ctx, 1500, 180, 160, (1, 0.9, 0.5), 0.4 * win(lt, 4.8, 6.0))

    def front(self, ctx, lt, jp):
        if lt < 10.6:
            jj = world_joints(jp)
            V.sunstone(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1] - 20, 0.8, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SIN BRÚJULA?", 1300, 360, win(lt, 0.0, 0.4) * (lt < 2.0), 80, WHITE, 10, -3)
        for i, (t, s) in enumerate(((2.0, "SOL"), (2.8, "ESTRELLAS"), (3.6, "AVES"))):
            pop_text(ctx, s, 1000 + i * 260, 360, win(lt, t, t + 0.3) * (lt < 4.8), 56, WHITE, 8, -3)
        pop_text(ctx, "PIEDRA SOLAR (TEORÍA)", 1300, 360, win(lt, 4.9, 5.3) * (lt < 10.6), 60, GOLD, 10, -3)
        pop_text(ctx, "CAE LA NOCHE", 1300, 300, win(lt, 12.0, 12.4), 90, WHITE, 12, -3)
        hud(ctx, lt, "17:00" if lt < 10.6 else "18:00", 0.8, night=lt > 11)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(t, S.pop(), 0.3) for t in (2.0, 2.8, 3.6)] + [(4.9, S.clink(3400, 0.6), 0.5), (12.0, S.boom(0.7), 0.5)]


# =============================================================================
# BLOQUE 8 · LA NOCHE (54.4 s)
# =============================================================================
class N_Tablero(Scene):
    """Noches de invierno casi eternas: la casa larga es el centro del mundo. Hnefatafl: un rey escapa de sus atacantes."""
    t0, t1, trans = 0.0, 15.1, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="pensativo" if lt < 12 else "estrella")
        return reach(p, "r", (760, 640)).copy(hand_r="dedo"), ARM_R

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.6, 0.2, fire_x=1650) if lt > 3 else V.fiordo(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        if lt > 7.1:
            V.hnefatafl(ctx, 1050, 680, 0.9 * back(win(lt, 7.1, 7.6)) + 0.01, lt)
            V.viking(ctx, 1450, 900, lt, 1.6, -1, "pensativo", "pensando", kind="herrero")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NOCHES ETERNAS", 1250, 150, win(lt, 0.2, 0.6) * (lt < 7.1), 80, (0.6, 0.85, 1), 10, -3)
        pop_text(ctx, "HNEFATAFL", 1250, 150, win(lt, 7.2, 7.6), 96, GOLD, 12, -4)
        pop_text(ctx, "¡EL REY ESCAPA!", 1250, 260, win(lt, 11.0, 11.4), 60, WHITE, 8, -3)
        hud(ctx, lt, "19:00", 0.8, night=True)

    def sfx(self):
        return [(0.2, S.drone(3.0, 50), 0.3), (7.1, S.pop(300, 1100, 0.15), 0.5)] + [(8.0 + k * 0.9, S.stamp_hit(), 0.2) for k in range(5)]


class N_Dioses(Scene):
    """Los escaldos: Odín dio un ojo por sabiduría, Thor y su martillo, Loki el embaucador. Amuletos de Thor."""
    t0, t1, trans = 15.1, 32.3, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        items = ((6.7, "ODÍN", lambda c: V.odin_eye(c, 0, 0, 1.0)), (10.2, "THOR", lambda c: V.thor_hammer(c, 0, 0, 1.6)),
                 (11.8, "LOKI", lambda c: (c.arc(0, 0, 70, 0, 6.3), c.set_source_rgb(0.3, 0.6, 0.3), c.fill(),
                                           text_center(c, "?", 0, 30, 90, (1, 1, 1), "Inter Display", outline=6))))
        for k, (t, s, f) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            ctx.save(); ctx.translate(950 + k * 330, 560); ctx.scale(u, u); f(ctx); ctx.restore()
            text_center(ctx, s, 950 + k * 330, 720, 50, GOLD, "Inter Display", outline=6, alpha=min(1, u))
        if lt > 13.1:
            V.thor_hammer(ctx, jp.x + 10, 520, 0.6)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LOS ESCALDOS", 1250, 150, win(lt, 1.9, 2.3) * (lt < 6.7), 90, GOLD, 12, -4)
        pop_text(ctx, "AMULETO DE THOR", 1250, 900, win(lt, 13.2, 13.6), 60, WHITE, 8, -3)
        hud(ctx, lt, "20:00", 0.8, night=True)

    def sfx(self):
        return [(1.9, S.pop(), 0.4)] + [(t, S.boom(0.5), 0.4) for t in (6.7, 10.2, 11.8)] + [(13.2, S.clink(2000, 0.4), 0.4)]


class N_Semana(Scene):
    """En inglés: wednesday (Odín), thursday (Thor), friday (Frigg)."""
    t0, t1, trans = 32.3, 46.5, "zoom"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        days = ((4.3, "WEDNESDAY", "ODÍN"), (9.1, "THURSDAY", "THOR"), (10.9, "FRIDAY", "FRIGG"))
        for k, (t, d, g) in enumerate(days):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            ctx.save(); ctx.translate(1000 + k * 330, 560); ctx.scale(u, u)
            rounded(ctx, -150, -200, 300, 400, 24); ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.rectangle(-150, -200, 300, 90); ctx.set_source_rgb(*RED); ctx.fill()
            text_center(ctx, d, 0, -140, 34, WHITE, "Inter Display", outline=0)
            text_center(ctx, g, 0, 60, 60, INK, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CADA SEMANA", 1250, 150, win(lt, 0.0, 0.4), 80, GOLD, 10, -3)
        hud(ctx, lt, "21:00", 0.8, night=True)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(t, S.pop(500 + k * 150, 1300), 0.5) for k, t in enumerate((4.3, 9.1, 10.9))]


class N_Dormir(Scene):
    """Te tumbas en tu banco junto al fuego, con veinte personas roncando y las vacas al fondo. Hora del veredicto."""
    t0, t1, trans = 46.5, 54.4, "whip"
    B = Pose(x=760, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("bostezar" if lt < 4.9 else "dormido", self.B, expr="bostezo" if lt < 4.9 else "dormido"), ()

    def bg(self, ctx, lt):
        V.casa_larga(ctx, lt, 0.7, 0.1, fire_x=1150)

    def mid(self, ctx, lt, jp):
        sleepers_bench(ctx, lt, 0, 4)
        V4.cow(ctx, 1750, 900, 0.8, lt, -1, True, sleep=True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ZZZ... ZZZ...", 500, 560, win(lt, 1.0, 1.4) * (lt < 6.6), 56, WHITE, 8, 4)
        pop_text(ctx, "EL VEREDICTO", 1250, 380, win(lt, 6.6, 7.0), 110, GOLD, 12, -4)
        hud(ctx, lt, "22:00", 0.8, night=True)

    def sfx(self):
        return [(1.0 + k * 1.0, S.drone(0.8, 50 + (k % 2) * 15), 0.25) for k in range(5)] + [(6.6, S.boom(1.0), 0.6)]


# =============================================================================
# VEREDICTO (54.5 s)
# =============================================================================
class V_Cuentas(Scene):
    """Veinte personas y vacas, peinado de modelo, tiburón que huele a orina, un duelo y el océano en barco abierto."""
    t0, t1, trans = 0.0, 13.1, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("DORMIR CON VACAS", "PEINADO DE MODELO", "TIBURÓN PODRIDO", "UN DUELO", "EL OCÉANO")

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.5)

    def mid(self, ctx, lt, jp):
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.3 + i * 2.0, 1.7 + i * 2.0)
            if u <= 0:
                continue
            y = 200 + i * 110
            check(ctx, 920, y, 0.8, u)
            text_center(ctx, s, 1330, y + 16, 46, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "06:00", 0.8)

    def sfx(self):
        return [(1.3 + i * 2.0, S.pop(700 + i * 80, 1400), 0.5) for i in range(5)]


class V_Mito(Scene):
    """Último mito: salvajes sucios. Saqueaban y eran temibles, pero también granjeros, comerciantes, exploradores, poetas y legisladores."""
    t0, t1, trans = 13.1, 30.1, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 7.9 else "presentar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt, snow=0.2)

    def mid(self, ctx, lt, jp):
        if lt > 7.9:
            roles = ("GRANJERO", "COMERCIANTE", "EXPLORADOR", "POETA", "LEGISLADOR")
            for k, s in enumerate(roles):
                u = back(win(lt, 7.9 + k * 0.6, 8.3 + k * 0.6))
                if u <= 0:
                    continue
                x = 820 + k * 230
                ctx.save(); ctx.translate(x, 0); ctx.scale(u, u); ctx.translate(-x, 0)
                V.viking(ctx, x, 900, lt, 1.2, 1, "feliz", "saludo", kind=("harapos", "jersey", "herrero", "dickens", "amo")[k])
                ctx.restore()
                text_center(ctx, s, x, 520, 30, GOLD, "Inter Display", outline=5, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ÚLTIMO MITO", 1250, 140, win(lt, 0.0, 0.3) * (lt < 1.1), 86, GOLD, 12, -4)
        pop_text(ctx, "«SALVAJES SUCIOS»", 1250, 140, win(lt, 1.1, 1.5) * (lt < 5.3), 76, WHITE, 10, -3)
        stamp(ctx, "FALSO", 1250, 300, win(lt, 2.9, 3.3) * (lt < 7.9), 120, RED, -7)
        pop_text(ctx, "MÁS ASEADOS QUE SUS CRONISTAS", 1250, 960, win(lt, 13.4, 13.8), 52, GREEN, 8, -3)
        hud(ctx, lt, "06:00", 0.8)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (2.9, S.stamp_hit(), 0.9)] + [(7.9 + k * 0.6, S.pop(), 0.35) for k in range(5)] + [(13.4, S.coins(3), 0.3)]


class V_Sobrevives(Scene):
    """¿Sobrevivirías? Invierno durísimo, mar sin piedad, disputas a hachazos... pero si te cuidas el pelo, este es tu sitio."""
    t0, t1, trans = 30.1, 40.5, "flash"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.9:
            return pose("pensando", self.B, expr="nervioso"), ()
        p = self.B.copy(expr="guino")
        jj = world_joints(p)
        return reach(p, "r", (jj["head"][0] + 40, jj["head"][1] - 50)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.fiordo(ctx, lt)

    def front(self, ctx, lt, jp):
        if lt > 5.9:
            jj = world_joints(jp)
            V.comb(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.7, 80)

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((1.1, "INVIERNO DURÍSIMO"), (2.6, "MAR SIN PIEDAD"), (4.0, "DISPUTAS A HACHAZOS"))):
            pop_text(ctx, "✗ " + s, 1300, 200 + i * 90, win(lt, t, t + 0.3) * (lt < 5.9), 54, RED, 8, -3)
        stamp(ctx, "SOBREVIVES", 1300, 220, win(lt, 6.0, 6.4), 110, (0.2, 0.7, 0.35), -6, "si te cuidas el pelo")
        hud(ctx, lt, "06:00", 0.8, 0.9, 6.0, 6.8)

    def sfx(self):
        return [(t, S.stamp_hit(), 0.4) for t in (1.1, 2.6, 4.0)] + [(6.0, S.stamp_hit(), 0.8), (6.1, S.coins(5), 0.4)]


class V_CTA(Scene):
    """Like (sin cuernos), suscríbete (no te declaramos proscrito) y ¿piratas o Titanic? Hoy es sábado: día del baño."""
    t0, t1, trans = 40.5, 54.55, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 2.6:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 5.9:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 2.8, 3.4))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 10.1:
            return pose("pensando", self.B, expr="picaro"), ()
        return pose("saludo" if lt < 11.5 else "celebrar", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=3, show_meter=False) if lt < 10.1 else V4.banos(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 2.6:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 5.9:
            P.sub_button(ctx, 1280, 560, win(lt, 2.6, 2.9), win(lt, 3.3, 3.5))
        elif lt < 10.1:
            for i, s in enumerate(("PIRATAS", "TITANIC")):
                u = back(win(lt, 7.2 + i * 0.5, 7.6 + i * 0.5))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(1100 + i * 380, 560); ctx.scale(u, u)
                rounded(ctx, -160, -60, 320, 120, 24); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 48, INK, "Inter Display", outline=0)
                ctx.restore()
        else:
            V4.tub(ctx, 1350, 900, 1.2, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN CUERNOS", 1200, 300, win(lt, 1.2, 1.6) * (lt < 2.6), 60, GOLD, 8, -3)
        pop_text(ctx, "NO ERES PROSCRITO", 1280, 340, win(lt, 3.8, 4.2) * (lt < 5.9), 56, GOLD, 8, -3)
        pop_text(ctx, "¿CAPÍTULO 4?", 1300, 300, win(lt, 6.0, 6.4) * (lt < 10.1), 90, WHITE, 10, -3)
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 10.1, 10.4), 110, GOLD, 12, -4)
        pop_text(ctx, "SÁBADO = DÍA DEL BAÑO", 1350, 340, win(lt, 11.5, 11.8), 64, WHITE, 10, 4)
        if lt > 13.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 13.6, 14.0)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (2.6, S.pop(), 0.4), (3.4, S.pop(900, 1600), 0.6),
                (7.2, S.pop(), 0.4), (7.7, S.pop(), 0.4), (10.1, S.whoosh(0.5), 0.4), (11.5, S.whoosh(0.3, False), 0.4), (13.6, S.boom(0.8), 0.5)]


BLOQUES = {
    "gancho": ("salida/voz6/b00_gancho.mp3", "salida/v6_gancho.mp4", [G_Casa(), G_Cuernos(), G_Lista(), G_Titulo()]),
    "b01": ("salida/voz6/b01.mp3", "salida/v6_b01.mp4", [C_Granjero(), C_CasaLarga(), C_Nieve()]),
    "b02": ("salida/voz6/b02.mp3", "salida/v6_b02.mp4", [L_Kit(), L_Cronista(), L_Sabado(), L_Dientes(), L_Vestir()]),
    "b03": ("salida/voz6/b03.mp3", "salida/v6_b03.mp4", [K_Cuernos(), K_Opera(), K_Armas(), K_Berserker()]),
    "b04": ("salida/voz6/b04.mp3", "salida/v6_b04.mp4", [F_Dos(), F_Bacalao(), F_Hakarl(), F_Cuerno()]),
    "b05": ("salida/voz6/b05.mp3", "salida/v6_b05.mp4", [T_Thing(), T_Holmgang(), T_Proscrito(), T_Mujeres()]),
    "b06": ("salida/voz6/b06.mp3", "salida/v6_b06.mp4", [W_Llaves(), W_Divorcio(), W_Thralls()]),
    "b07": ("salida/voz6/b07.mp3", "salida/v6_b07.mp4", [B_Drakkar(), B_Sofia(), B_America(), B_Cristal()]),
    "b08": ("salida/voz6/b08.mp3", "salida/v6_b08.mp4", [N_Tablero(), N_Dioses(), N_Semana(), N_Dormir()]),
    "b99": ("salida/voz6/b99_veredicto.mp3", "salida/v6_b99.mp4", [V_Cuentas(), V_Mito(), V_Sobrevives(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
