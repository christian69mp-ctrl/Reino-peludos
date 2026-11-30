"""Vídeo 5 · ¿Sobrevivirías un día en la Antigua Roma? · Gancho + bloques 1 a 4.

Uso: python3 tools/v5_parte1.py gancho|b01|b02|b03|b04 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v4_comun import ARM_L, ARM_R, ARMS, S, Scene, check, flies, hop, main, stink  # noqa: E402
from jager import Pose, Trayecto, laugh, pose, reach, run, world_joints  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v5 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win, coins_arc)

M.MUSIC = "marcha_romana"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
GREEN = (0.4, 0.95, 0.5)


def hud(ctx, lt, hora, life, life_to=None, t0=0.0, t1=0.6, night=False):
    V.sundial_chip(ctx, 200, 80, hora, night)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def roman(ctx, x, ground, lt, s=1.5, facing=1, expr="neutral", name=None, kind="romano", **kw):
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr, **kw)
    if name:
        p = pose(name, p, expr=expr)
    draw_extra(ctx, p, kind)
    return p


# =============================================================================
# GANCHO (36.4 s)
# =============================================================================
class G_Piso(Scene):
    """Un quinto piso de madera que cruje: sin agua, sin cocina, sin baño. En un incendio, eres el último en salir."""
    t0, t1, trans = 0.0, 11.7, "open"

    def jager(self, lt):
        B = Pose(x=720, ground=900, scale=1.8)
        if lt < 2.4:
            return pose("bostezar", B, expr="bostezo"), ()
        if lt < 8.8:
            return pose("miedo" if int(lt * 2) % 3 == 0 else "explicar", B, expr="asustado"), ()
        return pose("miedo", B, expr="gritando").copy(hip_lift=abs(math.sin(lt * 8)) * 12), ()

    def bg(self, ctx, lt):
        V.insula_int(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        if lt > 8.8:
            P.smoke(ctx, 1430, 300, lt, win(lt, 8.8, 10), 2)
            glow(ctx, 1430, 400, 300, (1, 0.5, 0.1), 0.3 * win(lt, 8.8, 10))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "5.º PISO", 1250, 160, win(lt, 0.3, 0.7) * (lt < 3.8), 100, GOLD, 12, -4)
        for i, (t, s) in enumerate(((3.8, "SIN AGUA"), (5.0, "SIN COCINA"), (6.2, "SIN BAÑO"))):
            pop_text(ctx, "✗ " + s, 1150, 600 + i * 90, win(lt, t, t + 0.3) * (lt < 8.8), 60, RED, 8, -3)
        stamp(ctx, "EL ÚLTIMO EN SALIR", 1150, 200, win(lt, 9.0, 9.4), 80, RED, -6)
        hud(ctx, lt, 1, 1.0)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 5 * (abs(math.sin(lt * 1.3)) > 0.95) * (2.4 < lt < 8.8))

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.5, S.stamp_hit(), 0.25), (4.5, S.stamp_hit(), 0.25)] + \
            [(3.8 + i * 1.2, S.pop(400, 250, 0.1), 0.4) for i in range(3)] + [(8.8, S.whoosh(0.8, False), 0.5), (9.0, S.stamp_hit(), 0.7)]


class G_Roma(Scene):
    """Roma, año 100: la ciudad más grande del mundo, casi un millón de personas."""
    t0, t1, trans = 11.7, 20.5, "whip"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 4 else "flipando", self.B, expr="feliz" if lt < 4 else "flipando"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        n = int(lerp(0, 14, win(lt, 3.5, 7.0)))
        for k in range(n):
            roman(ctx, 820 + (k % 7) * 160, 980 - (k // 7) * 60, lt, 1.1 - (k // 7) * 0.1, -1 if k % 2 else 1,
                  ("feliz", "neutral", "hablando")[k % 3], kind=("romano", "harapos", "jersey")[k % 3])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ROMA", 1250, 160, win(lt, 0.0, 0.4), 140, GOLD, 14, -4)
        pop_text(ctx, "AÑO 100 d. C.", 1250, 300, win(lt, 1.4, 1.8), 76, WHITE, 10, -3)
        n = int(lerp(0, 1_000_000, ease_out(win(lt, 3.5, 7.0))))
        text_center(ctx, f"{n:,}".replace(",", ".") + " PERSONAS", 1250, 430, 70, RED, "Inter Display", outline=10,
                    alpha=win(lt, 3.5, 3.8))
        hud(ctx, lt, 1, 1.0)

    def sfx(self):
        return [(0.0, S.boom(0.8), 0.6), (1.4, S.pop(), 0.4), (3.5, S.riser(3.5), 0.4)]


class G_Lista(Scene):
    """Baño sin paredes, esponja compartida, salsa de pescado fermentado... y gladiadores."""
    t0, t1, trans = 20.5, 30.2, "zoom"
    B = Pose(x=330, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 7.8 else "flipando", self.B, expr="hablando" if lt < 7.8 else "flipando"), ()

    def bg(self, ctx, lt):
        V.termas(ctx, lt)

    def mid(self, ctx, lt, jp):
        items = ((0.2, "BAÑO SIN PAREDES"), (2.6, "ESPONJA COMPARTIDA"), (5.0, "PESCADO FERMENTADO"), (7.8, "GLADIADORES"))
        for k, (t, s) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x, y = 900 + (k % 2) * 560, 300 + (k // 2) * 360
            ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
            rounded(ctx, -230, -140, 460, 280, 20); ctx.set_source_rgb(0.95, 0.90, 0.78); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            if k == 0:
                rounded(ctx, -170, -30, 340, 30, 6); ctx.set_source_rgb(0.95, 0.94, 0.9); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
                ctx.rectangle(-170, 0, 340, 70); ctx.set_source_rgb(0.85, 0.82, 0.75); ctx.fill_preserve(); ctx.stroke()
                for i in range(4):
                    V._ell(ctx, -128 + i * 85, -18, 22, 7); ctx.set_source_rgb(*INK); ctx.fill()
            elif k == 1:
                V.sponge_stick(ctx, 0, 90, 0.8, 20)
            elif k == 2:
                V.amphora(ctx, 0, 40, 0.8, 0, label="GARUM")
                stink(ctx, 0, -60, lt, 3)
            else:
                ctx.save(); ctx.scale(0.5, 0.5); V.gladiator(ctx, 0, 260, 1.5, lt, 1, 0.5); ctx.restore()
            ctx.restore()
            text_center(ctx, s, x, y + 135, 38, WHITE, "Inter Display", outline=6, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, 1, 1.0)

    def sfx(self):
        return [(t, S.pop(400 + k * 100, 1100), 0.5) for k, t in enumerate((0.2, 2.6, 5.0, 7.8))] + [(7.8, S.clink(1800), 0.5)]


class G_Titulo(Scene):
    """¿Sobrevivirías un día en la Antigua Roma? Vamos a comprobarlo."""
    t0, t1, trans = 30.2, 36.4, "flash"
    B = Pose(x=520, ground=880, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 2.3 else "chulo", self.B, expr="pensativo" if lt < 2.3 else "chulo"), ()

    def bg(self, ctx, lt):
        V.coliseo_ext(ctx, lt)
        ctx.set_source_rgba(0.6, 0.25, 0.1, 0.25); ctx.paint()

    def mid(self, ctx, lt, jp):
        P.laurel(ctx, 1250, 650, 2.2 * back(win(lt, 2.4, 2.9)) + 0.01)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS", 1250, 200, win(lt, 2.3, 2.7), 100, WHITE, 12, -4)
        pop_text(ctx, "UN DÍA EN LA", 1250, 320, win(lt, 2.7, 3.1), 80, WHITE, 10, -4)
        pop_text(ctx, "ANTIGUA ROMA?", 1250, 450, win(lt, 3.1, 3.5), 120, GOLD, 14, -4)
        hud(ctx, lt, 1, 1.0)
        if lt > 5.8:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.8, 6.2)); ctx.paint()

    def sfx(self):
        return [(2.3, S.boom(0.8), 0.6), (2.7, S.pop(), 0.4), (3.1, S.boom(1.0), 0.7)]


# =============================================================================
# BLOQUE 1 · LA ÍNSULA (65.1 s)
# =============================================================================
class I_Horas(Scene):
    """En Roma el día tenía 12 horas de sol a sol: cortas en invierno, largas en verano."""
    t0, t1, trans = 0.0, 17.1, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 13.7:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("facepalm", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 4.5, 5.2))
        if u > 0:                                              # reloj de sol gigante
            ctx.save(); ctx.translate(1250, 620); ctx.scale(u, u)
            ctx.arc(0, 0, 330, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(0.95, 0.92, 0.82); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            summer = 0.5 + 0.5 * math.sin((lt - 9.4) * 1.5) if lt > 9.4 else 0.5
            span = math.pi * (0.55 + 0.45 * summer)
            a0 = math.pi + (math.pi - span) / 2
            for k in range(13):
                a = a0 + span * k / 12
                ctx.move_to(math.cos(a) * 60, math.sin(a) * 60); ctx.line_to(math.cos(a) * 300, math.sin(a) * 300)
                ctx.set_line_width(4); ctx.stroke()
                if k < 12:
                    am = a0 + span * (k + 0.5) / 12
                    text_center(ctx, V.ROMAN[k], math.cos(am) * 260, math.sin(am) * 260 + 10, 26, INK, "Inter Display", outline=0)
            sa = a0 + span * ((lt * 0.3) % 1)
            ctx.move_to(0, 0); ctx.line_to(math.cos(sa) * 320, math.sin(sa) * 320); ctx.set_source_rgba(0.2, 0.2, 0.25, 0.5)
            ctx.set_line_width(14); ctx.stroke()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "HORA I", 1250, 160, win(lt, 0.0, 0.4) * (lt < 4.5), 120, GOLD, 12, -4)
        pop_text(ctx, "12 HORAS DE SOL A SOL", 1250, 150, win(lt, 4.9, 5.3) * (lt < 9.4), 70, WHITE, 10, -3)
        pop_text(ctx, "INVIERNO: CORTAS · VERANO: LARGAS", 1250, 150, win(lt, 9.5, 9.9) * (lt < 13.7), 54, WHITE, 8, -3)
        pop_text(ctx, "«A LA HORA III»... ¿CUÁNDO?", 1250, 150, win(lt, 13.8, 14.2), 64, RED, 10, -3)
        hud(ctx, lt, 1, 1.0)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (4.5, S.pop(300, 1300, 0.15), 0.6), (9.5, S.whoosh(0.6), 0.4), (13.8, S.glitch_sfx(0.3), 0.4)]


class I_Insula(Scene):
    """La ínsula: tiendas abajo, ricos en el primero, y cuanto más subes, más pobre. Arriba, tú."""
    t0, t1, trans = 17.1, 32.8, "whip"
    B = Pose(x=330, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("senalar_arriba" if lt > 8 else "presentar", self.B, expr="sorprendido" if lt > 8 else "hablando"), ()

    def bg(self, ctx, lt):
        hl = 0 if 4.3 < lt < 5.9 else (1 if 5.9 < lt < 8.2 else (4 if lt > 10.9 else None))
        V.insula_ext(ctx, lt, 1100, 5, highlight=hl)

    def mid(self, ctx, lt, jp):
        if lt > 8.2:                                            # flecha de «pobreza»
            u = win(lt, 8.2, 10.8)
            ctx.move_to(1460, 820); ctx.line_to(1460, lerp(820, 200, u)); ctx.set_source_rgb(*RED); ctx.set_line_width(14)
            ctx.stroke()
            ctx.move_to(1430, lerp(820, 200, u) + 30); ctx.line_to(1460, lerp(820, 200, u)); ctx.line_to(1490, lerp(820, 200, u) + 30)
            ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ÍNSULA", 1100, 120, win(lt, 0.0, 0.4), 100, GOLD, 12, -4)
        pop_text(ctx, "TIENDAS", 1700, 820, win(lt, 4.3, 4.6), 50, WHITE, 8, -3)
        pop_text(ctx, "RICOS", 1700, 680, win(lt, 5.9, 6.2), 50, GOLD, 8, -3)
        pop_text(ctx, "+ POBRE", 1600, 420, win(lt, 8.4, 8.7), 56, RED, 8, -3)
        pop_text(ctx, "TÚ", 1700, 230, win(lt, 10.9, 11.2), 80, RED, 10, -3)
        hud(ctx, lt, 1, 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.3, S.pop(), 0.3), (5.9, S.coins(3), 0.4), (8.2, S.riser(2.5), 0.4), (10.9, S.stamp_hit(), 0.6)]


class I_Peligro(Scene):
    """Se construían rápido y barato: se derrumbaban y ardían. Augusto limitó su altura por ley."""
    t0, t1, trans = 32.8, 44.7, "glitch"
    B = Pose(x=330, ground=900, scale=1.6)

    def jager(self, lt):
        if lt < 7.2:
            return pose("miedo", self.B, expr="asustado").copy(hip_lift=abs(math.sin(lt * 6)) * 10), ()
        return pose("stop", self.B, expr="enfadado"), ()

    def bg(self, ctx, lt):
        V.insula_ext(ctx, lt, 1100, 5 if lt < 7.2 else 4, crack=win(lt, 1.0, 3.0), fire_u=win(lt, 3.9, 5.0) * (lt < 7.2))

    def mid(self, ctx, lt, jp):
        if lt > 7.2:
            p = Pose(x=1650, ground=900, scale=1.8, facing=-1, expr="chulo")
            draw_extra(ctx, pose("stop", p, expr="chulo"), "romano")
            P.laurel(ctx, 1650, 520, 0.9)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RÁPIDO Y BARATO", 1250, 140, win(lt, 0.8, 1.2) * (lt < 3.9), 70, WHITE, 10, -3)
        stamp(ctx, "SE DERRUMBABAN", 1100, 200, win(lt, 2.6, 3.0) * (lt < 3.9), 80, RED, -6)
        stamp(ctx, "Y ARDÍAN", 1100, 200, win(lt, 3.9, 4.3) * (lt < 7.2), 90, RED, -6)
        pop_text(ctx, "AUGUSTO: ¡LÍMITE DE ALTURA!", 1150, 140, win(lt, 7.3, 7.7), 62, GOLD, 10, -3)
        hud(ctx, lt, 1, 1.0, 0.9, 2.6, 4.5)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 10 * win(lt, 2.6, 2.8) * (1 - win(lt, 2.8, 3.6)))

    def sfx(self):
        return [(1.0, S.stamp_hit(), 0.3), (2.6, S.boom(1.0), 0.8), (3.9, S.whoosh(0.8, False), 0.6), (7.3, S.stamp_hit(), 0.6)]


class I_Craso(Scene):
    """Craso tenía bomberos: si el dueño le vendía barato el edificio en llamas, apagaba el fuego. Si no, ardía."""
    t0, t1, trans = 44.7, 65.15, "whip"

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.6)
        if lt < 14.5:
            return pose("explicar" if lt < 7.7 else "senalar", B, expr="hablando" if lt < 7.7 else "enfadado"), ()
        if lt < 18.2:
            return pose("facepalm", B, expr="asco"), ()
        return pose("pulgar_arriba", B, expr="guino"), ()

    def bg(self, ctx, lt):
        out = win(lt, 14.6, 16.0) * (lt > 14.5)
        V.insula_ext(ctx, lt, 1100, 4, fire_u=max(0.0, win(lt, 7.6, 8.6) - out))

    def mid(self, ctx, lt, jp):
        if lt > 1.5:
            c = Pose(x=lerp(2100, 1600, ease_out(win(lt, 1.5, 2.5))), ground=900, scale=1.8, facing=-1, expr="picaro")
            draw_extra(ctx, pose("chulo" if lt < 9.5 else "explicar", c, expr="picaro"), "romano")
            text_center(ctx, "CRASO", c.x, 400, 40, GOLD, "Inter Display", outline=6, alpha=win(lt, 2.0, 2.4))
            for k in range(3):                                   # sus bomberos
                f = Pose(x=lerp(2200, 1750, ease_out(win(lt, 4.0, 5.0))) + k * 110, ground=920, scale=1.2, facing=-1, expr="neutral")
                draw_extra(ctx, pose("jarras", f), "herrero")
                P.bucket(ctx, f.x - 40, 860, 0.7, 0, True)
        if lt > 9.5 and lt < 14.5:
            P.price_tag(ctx, 1150, 560, win(lt, 9.5, 10.0), "BARATO", "¿trato hecho?")
        if lt > 14.6 and lt < 18:
            P.splash(ctx, 1700, 760, 1200, 300, win(lt, 14.6, 15.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UNO DE LOS MÁS RICOS", 1300, 150, win(lt, 2.0, 2.4) * (lt < 4.0), 60, GOLD, 10, -3)
        pop_text(ctx, "SUS PROPIOS BOMBEROS", 1300, 150, win(lt, 4.1, 4.5) * (lt < 9.5), 64, WHITE, 10, -3)
        pop_text(ctx, "¿ME LO VENDES BARATO?", 1250, 150, win(lt, 9.6, 10.0) * (lt < 14.5), 64, GOLD, 10, -3)
        pop_text(ctx, "SÍ → APAGA", 1300, 860, win(lt, 14.6, 14.9) * (lt < 18.2), 64, GREEN, 10, -3)
        pop_text(ctx, "NO → ARDE", 1300, 960, win(lt, 16.4, 16.7) * (lt < 18.2), 64, RED, 10, -3)
        pop_text(ctx, "ASÍ SE HACÍA RICO", 1250, 150, win(lt, 18.4, 18.8), 76, GOLD, 10, -3)
        hud(ctx, lt, 1, 0.9)

    def sfx(self):
        return [(1.5, S.whoosh(0.6, False), 0.5), (2.0, S.coins(5), 0.4), (4.0, S.whoosh(0.5, False), 0.4),
                (7.6, S.whoosh(0.8, False), 0.5), (9.6, S.pop(), 0.4), (14.6, S.whoosh(0.6), 0.6), (18.4, S.coins(8), 0.5)]


# =============================================================================
# BLOQUE 2 · DIENTES Y ORINA (49.6 s)
# =============================================================================
class O_Polvos(Scene):
    """Los dientes: polvos de huesos, conchas o ceniza. Hasta aquí, normal."""
    t0, t1, trans = 0.0, 9.3, "open"
    B = Pose(x=600, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="feliz")
        jj = world_joints(p)
        k = math.sin(lt * 9)
        return reach(p, "r", (jj["head"][0] + 50 + 20 * k, jj["head"][1] + 40)).copy(hand_r="dedo"), ARM_R

    def bg(self, ctx, lt):
        V.insula_int(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.tooth_powder(ctx, 1150, 760, 1.6)
        for k, s in enumerate(("HUESOS", "CONCHAS", "CENIZA")):
            u = win(lt, 2.3 + k * 1.2, 2.7 + k * 1.2)
            text_center(ctx, s, 1450, 400 + k * 90, 56, WHITE, "Inter Display", outline=8, alpha=u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LOS DIENTES", 1250, 160, win(lt, 0.0, 0.4), 96, GOLD, 12, -4)
        check(ctx, 1150, 560, 1.4, win(lt, 7.8, 8.2))
        hud(ctx, lt, 1, 0.9)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(2.3 + k * 1.2, S.pop(600, 900, 0.06), 0.3) for k in range(3)] + [(7.8, S.coins(2), 0.4)]


class O_Catulo(Scene):
    """Catulo se burlaba de un hispano que se lavaba los dientes con orina. Y la orina era un negocio: lavanderos y vasijas en la calle."""
    t0, t1, trans = 9.3, 27.0, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.7:
            return pose("miedo" if lt > 3.7 else "explicar", self.B, expr="asco" if lt > 3.7 else "hablando"), ()
        return pose("facepalm" if lt < 11.6 else "senalar", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.7:
            p = Pose(x=1300, ground=900, scale=1.7, facing=-1, expr="riendo")
            draw_extra(ctx, laugh(p, lt), "romano")
            text_center(ctx, "CATULO", 1300, 415, 40, GOLD, "Inter Display", outline=6)
            if lt > 3.7:
                h = Pose(x=1650, ground=900, scale=1.5, facing=-1, expr="sonrisa")
                draw_extra(ctx, pose("doble_pulgar", h, expr="sonrisa"), "harapos")
                V4.flask(ctx, 1560, 640, 0.5, lt)
        else:
            for k in range(3):                                   # vasijas en la calle
                V.amphora(ctx, 1000 + k * 180, 880, 0.9, 0, (0.85, 0.75, 0.40) if k == 1 else V.TERRA)
            V4.tub(ctx, 1600, 900, 1.0, lt, 0.0)
            f = Pose(x=1600, ground=840, scale=1.3, expr="aburrido")
            from jager import dance
            ctx.save(); ctx.rectangle(0, 0, 1920, 800); ctx.clip()
            draw_extra(ctx, dance(f, lt, 120), "harapos")
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL POETA CATULO", 1250, 140, win(lt, 0.2, 0.6) * (lt < 3.7), 76, GOLD, 10, -3)
        stamp(ctx, "DIENTES CON ORINA", 1200, 180, win(lt, 4.0, 4.4) * (lt < 7.7), 80, RED, -6)
        pop_text(ctx, "UN NEGOCIO", 1250, 150, win(lt, 9.2, 9.6) * (lt < 11.6), 96, GOLD, 12, -3)
        pop_text(ctx, "LAVANDEROS: BLANQUEAN TOGAS", 1200, 150, win(lt, 11.7, 12.1), 58, WHITE, 8, -3)
        hud(ctx, lt, 1, 0.9, 0.85, 4.0, 4.6)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.0, S.stamp_hit(), 0.8), (4.1, S.glitch_sfx(0.3), 0.4), (9.2, S.coins(4), 0.4)] + \
            [(11.7 + k * 0.5, S.pop(250, 180, 0.08), 0.2) for k in range(10)]


class O_Vespasiano(Scene):
    """Vespasiano le puso impuesto. Su hijo protestó; le acercó una moneda a la nariz: «el dinero no huele»."""
    t0, t1, trans = 27.0, 41.0, "whip"
    B = Pose(x=360, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 10.8 else "doble_pulgar", self.B, expr="hablando" if lt < 10.8 else "riendo"), ()

    def bg(self, ctx, lt):
        V.domus(ctx, lt)

    def mid(self, ctx, lt, jp):
        v = Pose(x=1150, ground=900, scale=1.9, facing=1, expr="picaro")
        h = Pose(x=1600, ground=900, scale=1.7, facing=-1, expr="asco" if lt < 9.0 else "pensativo")
        jj = world_joints(h)
        if lt > 6.0:
            v = reach(v, "r", (jj["head"][0] - 50, jj["head"][1] + 20))
        draw_extra(ctx, v, "romano")
        P.laurel(ctx, 1150, 530, 0.9)
        draw_extra(ctx, pose("stop" if lt < 6 else "pensando", h, expr=h.expr), "romano")
        text_center(ctx, "VESPASIANO", 1150, 385, 34, GOLD, "Inter Display", outline=6)
        text_center(ctx, "SU HIJO", 1600, 410, 34, WHITE, "Inter Display", outline=6)
        vj = world_joints(v)
        if lt > 6.0:
            V.coin(ctx, vj["hand_r"][0] + 10, vj["hand_r"][1] - 10, 26)
        else:
            V.coin(ctx, 1350, 640, 70 * back(win(lt, 0.2, 0.7)) + 1)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "IMPUESTO A LA ORINA", 1350, 200, win(lt, 0.3, 0.7) * (lt < 4.0), 76, RED, -6)
        pop_text(ctx, "«¡QUÉ ASCO!»", 1600, 300, win(lt, 4.0, 4.3) * (lt < 6.0), 64, WHITE, 10, 4)
        pop_text(ctx, "«¿HUELE MAL?»", 1150, 300, win(lt, 7.0, 7.3) * (lt < 10.8), 64, GOLD, 10, -4)
        pop_text(ctx, "PECVNIA NON OLET", 1250, 160, win(lt, 10.9, 11.3), 90, GOLD, 12, -3)
        pop_text(ctx, "«EL DINERO NO HUELE»", 1250, 280, win(lt, 11.4, 11.8), 60, WHITE, 8, -3)
        hud(ctx, lt, 2, 0.85)

    def sfx(self):
        return [(0.2, S.coins(3), 0.5), (0.3, S.stamp_hit(), 0.7), (4.0, S.pop(300, 200), 0.4), (7.0, S.pop(), 0.4), (10.9, S.boom(0.7), 0.5)]


class O_Salir(Scene):
    """Con la boca... limpia, sales a ver a tu jefe. No a trabajar: a pedirle cosas."""
    t0, t1, trans = 41.0, 49.65, "whip"
    TR = Trayecto([(2.5, 300), (5.0, 800)])

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.8, expr="sonrisa")
        if lt < 2.5:
            return pose("doble_pulgar", B, expr="riendo"), ()
        return self.TR.pose(lt, B.copy(expr="feliz")), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BOCA... LIMPIA", 1250, 180, win(lt, 0.2, 0.6) * (lt < 2.6), 80, WHITE, 10, -3)
        pop_text(ctx, "A PEDIRLE COSAS", 1250, 180, win(lt, 7.1, 7.5), 80, GOLD, 10, -3)
        hud(ctx, lt, 2, 0.85)

    def sfx(self):
        return [(0.2, S.clink(3600, 0.2), 0.4), (7.1, S.pop(), 0.4)]


# =============================================================================
# BLOQUE 3 · CLIENTE Y FORO (58.2 s)
# =============================================================================
class F_Cola(Scene):
    """Cliente y patrón: cola en su puerta cada mañana; a cambio, una cestita. Cuantos más clientes, más importante."""
    t0, t1, trans = 0.0, 23.8, "open"

    def jager(self, lt):
        x = lerp(560, 720, win(lt, 9, 12))
        B = Pose(x=x, ground=920, scale=1.5)
        if lt < 11.8:
            return pose("bostezar" if lt < 7 else "rascarse", B, expr="aburrido"), ()
        p = B.copy(expr="feliz")
        return reach(p, "r", (x + 120, 760)), ARM_R

    def bg(self, ctx, lt):
        V.domus(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 15.8:
            for k in range(7):                                     # la cola
                roman(ctx, 820 + k * 120 + 20 * win(lt, 9, 12), 920, lt, 1.35, 1, ("aburrido", "bostezo", "neutral")[k % 3],
                      kind=("harapos", "jersey", "basico")[k % 3])
            p = Pose(x=1650, ground=920, scale=1.8, facing=-1, expr="chulo")
            draw_extra(ctx, pose("saludo", p, expr="chulo"), "romano")
            text_center(ctx, "PATRÓN", 1650, 385, 36, GOLD, "Inter Display", outline=6)
        else:
            p = Pose(x=lerp(1500, 1000, ease(win(lt, 15.8, 20))), ground=920, scale=1.8, facing=-1, expr="estrella")
            draw_extra(ctx, p, "romano")
            n = int(lerp(3, 16, win(lt, 15.8, 20)))
            for k in range(n):
                a = k * 0.9
                roman(ctx, p.x + math.cos(a) * (160 + 30 * (k % 3)), 960 - (k % 2) * 30, lt, 1.1, 1 if math.cos(a) < 0 else -1, "feliz",
                      kind=("harapos", "jersey", "basico")[k % 3])

    def front(self, ctx, lt, jp):
        if 11.8 <= lt < 15.8:
            jj = world_joints(jp)
            V.basket(ctx, jj["hand_r"][0] + 20, jj["hand_r"][1], 0.9)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TÚ: CLIENTE", 1100, 150, win(lt, 2.2, 2.6) * (lt < 7.0), 70, WHITE, 10, -3)
        pop_text(ctx, "CADA MAÑANA, A LA COLA", 1100, 150, win(lt, 7.1, 7.5) * (lt < 11.8), 64, GOLD, 10, -3)
        pop_text(ctx, "UNA CESTITA", 1100, 150, win(lt, 11.9, 12.3) * (lt < 15.8), 76, GOLD, 10, -3)
        n = int(lerp(3, 999, win(lt, 15.8, 22)))
        if lt > 15.8:
            text_center(ctx, f"{n} CLIENTES", 1250, 180, 64, WHITE, "Inter Display", outline=8)
        hud(ctx, lt, 2, 0.85)

    def sfx(self):
        return [(2.2, S.pop(), 0.4), (7.1, S.pop(), 0.4), (11.9, S.coins(3), 0.5), (15.8, S.riser(4.0), 0.3)]


class F_Seguidores(Scene):
    """Los romanos inventaron los seguidores. Solo que había que ir en persona, y madrugar."""
    t0, t1, trans = 23.8, 29.5, "zoom"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("encogerse" if lt > 2.6 else "explicar_uno", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.domus(ctx, lt)

    def mid(self, ctx, lt, jp):
        u = back(win(lt, 2.4, 2.9))
        if u > 0:
            ctx.save(); ctx.translate(1300, 520); ctx.scale(u, u)
            rounded(ctx, -300, -120, 600, 240, 40); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            rounded(ctx, -260, -40, 230, 80, 40); ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.fill()
            text_center(ctx, "SEGUIR", -145, 15, 40, WHITE, "Inter Display", outline=0)
            text_center(ctx, "999 clientes", 130, 15, 40, INK, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EN PERSONA... Y MADRUGANDO", 1250, 900, win(lt, 4.5, 4.9), 56, GOLD, 8, -3)
        hud(ctx, lt, 2, 0.85)

    def sfx(self):
        return [(2.4, S.pop(500, 1500), 0.6), (4.5, S.pop(), 0.4)]


class F_Foro(Scene):
    """Al foro: calles estrechas, vendedores, cerdos, mulas... y grafitis por todas partes. En Pompeya, miles."""
    t0, t1, trans = 29.5, 50.2, "whip"
    TR = Trayecto([(0.5, 250), (4.5, 560)])

    def jager(self, lt):
        B = Pose(x=250, ground=960, scale=1.6, expr="sorprendido")
        if lt < 4.5:
            return self.TR.pose(lt, B), ()
        if lt < 9.0:
            return pose("flipando", B.copy(x=560), expr="flipando"), ()
        return pose("senalar_arriba", B.copy(x=560), expr="riendo"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt, wall_text=win(lt, 8.3, 16.0))

    def mid(self, ctx, lt, jp):
        if lt < 9.0:
            V4.pig(ctx, lerp(2100, 1100, ease_out(win(lt, 1.5, 4.0))), 1000, 0.9, lt, -1, 0, "feliz", 1.0)
            V.cart(ctx, lerp(2300, 1600, ease_out(win(lt, 3.0, 5.5))), 1000, 0.8, lt, -1)
            roman(ctx, 900, 960, lt, 1.3, 1, "gritando", "llamar", "carnicero")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL FORO", 1250, 140, win(lt, 0.0, 0.4) * (lt < 7.0), 100, GOLD, 12, -4)
        pop_text(ctx, "¡SALCHICHAS!", 900, 520, win(lt, 2.0, 2.3) * (lt < 7.0), 50, WHITE, 8, 5)
        pop_text(ctx, "MILES EN POMPEYA", 1250, 800, win(lt, 18.1, 18.5), 76, GOLD, 10, -3)
        hud(ctx, lt, 3, 0.85)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.0, S.pop(700, 1100), 0.4), (3.0, S.whoosh(0.8, False), 0.4)] + \
            [(8.3 + k * 1.8, S.whoosh(0.2), 0.3) for k in range(4)] + [(18.1, S.coins(4), 0.4)]


class F_Natura(Scene):
    """La naturaleza llama. Toca ir al baño. Y aquí la cosa se pone... social."""
    t0, t1, trans = 50.2, 58.25, "whip"
    B = Pose(x=760, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("encogerse" if lt > 4.8 else "miedo", self.B, expr="nervioso" if lt < 4.8 else "picaro").copy(
            hip_lift=abs(math.sin(lt * 10)) * 8 * (lt < 4.8)), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LA NATURALEZA LLAMA", 1250, 180, win(lt, 0.3, 0.7) * (lt < 4.8), 70, WHITE, 10, -3)
        pop_text(ctx, "...SOCIAL", 1350, 260, win(lt, 7.3, 7.6), 110, GOLD, 12, -6)
        hud(ctx, lt, 4, 0.85)

    def sfx(self):
        return [(0.3, S.pop(200, 120, 0.25), 0.5), (7.3, S.boom(0.6), 0.5)]


# =============================================================================
# BLOQUE 4 · LETRINAS (57.3 s)
# =============================================================================
class L_Banco(Scene):
    """Un banco de piedra con agujeros. Sin paredes, sin puertas. Charlar con un desconocido... y hacer lo tuyo."""
    t0, t1, trans = 0.0, 16.3, "open"

    def jager(self, lt):
        B = Pose(x=1150, ground=875, scale=1.55, expr="nervioso" if lt < 10.7 else "riendo")
        return pose("explicar" if 10.7 < lt < 14.9 else "calma", B, expr=B.expr), ()

    def bg(self, ctx, lt):
        V.letrinas(ctx, lt)

    def front(self, ctx, lt, jp):
        V.latrine_bench(ctx, 160, 1760, 760, 8)
        for k, x in enumerate((360, 760, 1550)):
            p = Pose(x=x, ground=990, scale=1.55, facing=1 if x < 1150 else -1, expr=("feliz", "aburrido", "hablando")[k])
            ctx.save(); ctx.rectangle(0, 0, 1920, 762); ctx.clip()
            draw_extra(ctx, laugh(p, lt + k) if (10.7 < lt < 14.9 and k == 1) else pose("explicar" if k == 2 else "calma", p, expr=p.expr),
                       ("romano", "harapos", "jersey")[k])
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LETRINAS PÚBLICAS", 1000, 160, win(lt, 0.2, 0.6) * (lt < 7.4), 80, GOLD, 10, -3)
        for i, (t, s) in enumerate(((7.4, "SIN PAREDES"), (8.5, "SIN PUERTAS"), (9.5, "SIN INTIMIDAD"))):
            pop_text(ctx, "✗ " + s, 960, 150 + i * 80, win(lt, t, t + 0.3) * (lt < 10.7), 56, RED, 8, -3)
        pop_text(ctx, "«¿QUÉ TAL EL SENADO?»", 1300, 300, win(lt, 11.0, 11.4) * (lt < 14.9), 54, WHITE, 8, 4)
        pop_text(ctx, "Y HACÍAS LO TUYO", 960, 180, win(lt, 14.9, 15.3), 76, GOLD, 10, -3)
        hud(ctx, lt, 4, 0.85)

    def sfx(self):
        return [(0.2, S.pop(), 0.4)] + [(t, S.stamp_hit(), 0.4) for t in (7.4, 8.5, 9.5)] + [(11.0, S.pop(), 0.4), (14.9, S.pop(200, 90, 0.3), 0.5)]


class L_Esponja(Scene):
    """Agua corriendo a las cloacas: avanzado. Pero para limpiarse... palo con esponja, aclarado... y para el siguiente."""
    t0, t1, trans = 16.3, 36.4, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.5:
            return pose("pulgar_arriba" if lt < 5.3 else "explicar", self.B, expr="sonrisa" if lt < 5.3 else "pensativo"), ()
        if lt < 17.2:
            return pose("senalar", self.B, expr="asco"), ()
        return pose("miedo", self.B, expr="asco").copy(hip_lift=hop(lt, 17.2, 60)), ()

    def bg(self, ctx, lt):
        V.letrinas(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 7.5:
            for k in range(8):                                    # corrientes de agua
                xx = (k * 260 + lt * 300) % 2100 - 100
                ctx.move_to(xx, 930); ctx.line_to(xx + 120, 930); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(6); ctx.stroke()
        else:
            u = back(win(lt, 7.5, 8.1))
            V.sponge_stick(ctx, 1200, 880, 2.2 * u + 0.01, -10 + 10 * math.sin(lt * 2) * (lt > 10.5))
            if lt > 10.5:
                rounded(ctx, 1000, 880, 440, 60, 20); ctx.set_source_rgb(0.75, 0.68, 0.40); ctx.fill()
                text_center(ctx, "VINAGRE", 1220, 925, 34, INK, "Inter Display", outline=0)
            if lt > 17.2:
                for k in range(3):
                    p = Pose(x=1550 + k * 130, ground=900, scale=1.2, facing=-1, expr=("asco", "flipando", "asustado")[k])
                    draw_extra(ctx, pose("miedo", p, expr=p.expr), ("romano", "harapos", "jersey")[k])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AGUA A LAS CLOACAS", 1250, 160, win(lt, 0.0, 0.4) * (lt < 3.4), 70, (0.6, 0.85, 1), 10, -3)
        pop_text(ctx, "AVANZADO", 1250, 160, win(lt, 3.4, 3.8) * (lt < 5.3), 96, GREEN, 12, -3)
        pop_text(ctx, "PERO... ¿Y LIMPIARSE?", 1250, 160, win(lt, 5.4, 5.8) * (lt < 7.5), 70, WHITE, 10, -3)
        pop_text(ctx, "TERSORIUM", 1250, 160, win(lt, 7.6, 8.0) * (lt < 17.2), 90, GOLD, 12, -4)
        stamp(ctx, "PARA EL SIGUIENTE", 1250, 200, win(lt, 17.3, 17.7), 84, RED, -6)
        hud(ctx, lt, 4, 0.85, 0.7, 17.2, 18.0)

    def sfx(self):
        return [(0.0, S.whoosh(1.0), 0.4), (3.4, S.coins(3), 0.4), (7.5, S.pop(300, 1300, 0.15), 0.6), (10.5, S.whoosh(0.3), 0.3),
                (17.3, S.stamp_hit(), 0.9), (18.7, S.stamp_hit(), 0.6)]


class L_Cloacas(Scene):
    """De las cloacas subían ratas, gases y hasta llamaradas. Altares a Fortuna: rezabas antes de sentarte."""
    t0, t1, trans = 36.4, 51.4, "glitch"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 7.9:
            return pose("miedo", self.B, expr="asustado").copy(hip_lift=hop(lt, 3.8, 70)), ()
        return pose("reverencia" if lt < 12 else "calma", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        V.letrinas(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.latrine_bench(ctx, 700, 1700, 760, 5)
        if 3.6 < lt < 7.9:
            for k in range(3):
                u = win(lt, 3.7 + k * 0.3, 4.4 + k * 0.3)
                V.rat(ctx, lerp(900 + k * 200, 700 + k * 300, u), lerp(780, 740, u), 1.2, lt, -1 if k % 2 else 1)
            if lt > 5.3:
                P.fire(ctx, 1100, 770, 120, 220 * win(lt, 5.3, 5.8) * (1 - win(lt, 6.5, 7.3)), lt, 1.0, 4)
        if lt > 7.9:
            V.fortuna_altar(ctx, 1450, 760, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "OTRO PELIGRO", 1250, 160, win(lt, 0.0, 0.4) * (lt < 3.6), 90, RED, 12, -4)
        pop_text(ctx, "RATAS", 1000, 300, win(lt, 3.7, 4.0) * (lt < 7.9), 66, WHITE, 8, -3)
        pop_text(ctx, "GASES", 1250, 380, win(lt, 4.6, 4.9) * (lt < 7.9), 66, (0.5, 0.8, 0.3), 8, 3)
        pop_text(ctx, "¡LLAMARADAS!", 1500, 300, win(lt, 5.3, 5.6) * (lt < 7.9), 70, (1, 0.5, 0.1), 8, -3)
        pop_text(ctx, "ALTAR A FORTUNA", 1250, 160, win(lt, 8.0, 8.4), 80, GOLD, 10, -3)
        pop_text(ctx, "REZA ANTES DE SENTARTE", 1250, 280, win(lt, 12.1, 12.5), 60, WHITE, 8, -3)
        hud(ctx, lt, 5, 0.7, 0.6, 3.6, 6.0)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (3.7, S.pop(1200, 1800, 0.1), 0.5), (4.6, S.whoosh(0.5, False), 0.4),
                (5.3, S.boom(0.8), 0.6), (8.0, S.clink(2400, 1.0), 0.4)]


class L_Termas(Scene):
    """Después de esto necesitas un baño. Y en Roma, bañarse era lo mejor del día."""
    t0, t1, trans = 51.4, 57.35, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("celebrar" if lt > 2.5 else "jarras", self.B, expr="estrella" if lt > 2.5 else "hablando"), ()

    def bg(self, ctx, lt):
        V.termas(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LAS TERMAS", 1300, 200, win(lt, 2.5, 2.9), 120, GOLD, 12, -4)
        hud(ctx, lt, 6, 0.6)

    def sfx(self):
        return [(2.5, S.boom(0.7), 0.5), (2.6, S.whoosh(0.6), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz5/b00_gancho.mp3", "salida/v5_gancho.mp4", [G_Piso(), G_Roma(), G_Lista(), G_Titulo()]),
    "b01": ("salida/voz5/b01.mp3", "salida/v5_b01.mp4", [I_Horas(), I_Insula(), I_Peligro(), I_Craso()]),
    "b02": ("salida/voz5/b02.mp3", "salida/v5_b02.mp4", [O_Polvos(), O_Catulo(), O_Vespasiano(), O_Salir()]),
    "b03": ("salida/voz5/b03.mp3", "salida/v5_b03.mp4", [F_Cola(), F_Seguidores(), F_Foro(), F_Natura()]),
    "b04": ("salida/voz5/b04.mp3", "salida/v5_b04.mp4", [L_Banco(), L_Esponja(), L_Cloacas(), L_Termas()]),
}

if __name__ == "__main__":
    main(BLOQUES)
