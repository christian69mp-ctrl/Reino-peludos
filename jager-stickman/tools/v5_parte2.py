"""Vídeo 5 · ¿Sobrevivirías un día en la Antigua Roma? · Bloques 5 a 8 + veredicto.

Uso: python3 tools/v5_parte2.py b05|b06|b07|b08|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v5_parte1 import (ARM_L, ARM_R, ARMS, GREEN, INK, WHITE, S, Scene, check, flies, hop, hud, main,  # noqa: E402
                       roman, stink)
from jager import Pose, Trayecto, dance, laugh, pose, reach, run, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v3  # noqa: E402
from jager import v4 as V4  # noqa: E402
from jager import v5 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win, coins_arc)


def bather(ctx, x, lt, kind="harapos", expr="feliz", s=1.2, water_y=860, k=0):
    p = Pose(x=x, ground=water_y + 150, scale=s, facing=1 if k % 2 else -1, expr=expr)
    ctx.save(); ctx.rectangle(0, 0, 1920, water_y); ctx.clip()
    draw_extra(ctx, pose("calma" if k % 3 else "explicar", p, expr=expr), kind)
    ctx.restore()


# =============================================================================
# BLOQUE 5 · TERMAS (62.6 s)
# =============================================================================
class T_Termas(Scene):
    """Piscinas caliente, templada y fría, gimnasio, jardines, bibliotecas. Casi gratis: ricos y pobres."""
    t0, t1, trans = 0.0, 14.1, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("presentar" if lt < 9.3 else "pulgar_arriba", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.termas(ctx, lt)

    def mid(self, ctx, lt, jp):
        n = int(lerp(1, 6, win(lt, 9.3, 12.0)))
        for k in range(n):
            bather(ctx, 760 + k * 190, lt, ("romano", "harapos", "jersey", "abuela")[k % 4], "feliz", k=k)

    def ui(self, ctx, lt, jp):
        for i, (t, s, c) in enumerate(((1.5, "CALIENTE", (1, 0.5, 0.3)), (2.6, "TEMPLADA", GOLD), (3.6, "FRÍA", (0.5, 0.8, 1)))):
            pop_text(ctx, s, 1000 + i * 330, 160, win(lt, t, t + 0.3) * (lt < 9.3), 60, c, 8, -3)
        for i, (t, s) in enumerate(((5.2, "GIMNASIO"), (6.2, "JARDINES"), (7.4, "BIBLIOTECAS"))):
            pop_text(ctx, s, 1000 + i * 330, 260, win(lt, t, t + 0.3) * (lt < 9.3), 50, WHITE, 8, -3)
        pop_text(ctx, "CASI GRATIS", 1250, 180, win(lt, 9.4, 9.8), 90, GOLD, 12, -3)
        hud(ctx, lt, 6, 0.6)

    def sfx(self):
        return [(t, S.pop(), 0.35) for t in (1.5, 2.6, 3.6, 5.2, 6.2, 7.4)] + [(9.4, S.coins(3), 0.5)]


class T_Aceite(Scene):
    """Sin jabón: aceite, sudor y raspar con el estrígil. La mezcla acababa en el suelo... o en el agua."""
    t0, t1, trans = 14.1, 30.0, "whip"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="feliz" if lt < 10 else "asco")
        if lt < 2.5:
            return pose("encogerse", p, expr="pensativo"), ()
        jj = world_joints(p)
        k = (lt * 1.2) % 1
        return reach(p, "r", (jj["shoulder_l"][0] + 20, lerp(jj["shoulder_l"][1] + 20, jj["hip"][1] - 40, k))), ARM_R

    def bg(self, ctx, lt):
        V.termas(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 2.5:                                            # brillo de aceite y sudor
            for k in range(8):
                a = k * 0.8 + lt
                glow(ctx, jp.x + math.cos(a) * 60, 520 + math.sin(a * 1.3) * 160, 22, (1, 0.95, 0.6), 0.5)
        if lt > 10.0:                                           # goterones al suelo y al agua
            for k in range(12):
                u = (lt * 0.8 + k / 12) % 1
                x = jp.x - 40 + (k % 4) * 25 + u * 260 * (k % 2)
                ctx.arc(x, 700 + u * 180, 9, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.45, 0.25, 1 - u * 0.5); ctx.fill()

    def front(self, ctx, lt, jp):
        if lt > 2.5:
            jj = world_joints(jp)
            x, y, a = P.hand_frame(jj, "r")
            V.strigil(ctx, x, y, 1.0, a - 60)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN JABÓN", 1300, 160, win(lt, 0.0, 0.4) * (lt < 2.5), 96, RED, 12, -4)
        pop_text(ctx, "ACEITE + SUDOR", 1300, 160, win(lt, 2.6, 3.0) * (lt < 6.0), 76, GOLD, 10, -3)
        pop_text(ctx, "ESTRÍGIL", 1300, 160, win(lt, 6.2, 6.6) * (lt < 10.0), 96, WHITE, 12, -3)
        pop_text(ctx, "¿Y LA MEZCLA?", 1300, 160, win(lt, 10.1, 10.5) * (lt < 13.9), 76, WHITE, 10, -3)
        stamp(ctx, "AL SUELO... O AL AGUA", 1300, 200, win(lt, 13.9, 14.3), 70, RED, -6)
        hud(ctx, lt, 6, 0.6)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(6.2 + k * 0.83, S.whoosh(0.2), 0.2) for k in range(9)] + [(13.9, S.stamp_hit(), 0.7)]


class T_Agua(Scene):
    """El agua no se cambiaba mucho. Y los médicos mandaban a los enfermos a las termas: tú, cien vecinos y una herida abierta."""
    t0, t1, trans = 30.0, 44.6, "glitch"

    def jager(self, lt):
        B = Pose(x=1000, ground=1010, scale=1.4, expr="sonrisa" if lt < 3.3 else "asco")
        return pose("calma" if lt < 7.9 else "miedo", B, expr=B.expr), ()

    def bg(self, ctx, lt):
        V.termas(ctx, lt, "sucia" if lt > 1.5 else "caliente")

    def mid(self, ctx, lt, jp):
        for k in range(6):
            x = 720 + k * 190
            if abs(x - 1000) < 100:
                continue
            bather(ctx, x, lt, ("romano", "harapos", "jersey", "abuela")[k % 4], "feliz", k=k)
        if lt > 3.4:
            p = Pose(x=lerp(2100, 1500, ease_out(win(lt, 3.4, 4.6))), ground=900, scale=1.6, facing=-1, expr="feliz")
            draw_extra(ctx, pose("saludo", p, expr="feliz"), "harapos")
            v3.bandage(ctx, p.x - 10, 640, 1.2)
            ctx.arc(p.x + 20, 700, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.8, 0.15, 0.15); ctx.fill()

    def front(self, ctx, lt, jp):
        if lt > 1.5:
            flies(ctx, 1200, 780, lt, 4, 120)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CAMBIAR EL AGUA?", 1250, 160, win(lt, 0.2, 0.6) * (lt < 3.4), 76, WHITE, 10, -3)
        pop_text(ctx, "LOS MÉDICOS: «¡A LAS TERMAS!»", 1150, 160, win(lt, 3.5, 3.9) * (lt < 7.9), 60, GOLD, 8, -3)
        for i, (t, s) in enumerate(((7.9, "TÚ"), (9.3, "100 VECINOS"), (11.0, "UNA HERIDA ABIERTA"))):
            pop_text(ctx, s, 1250, 140 + i * 90, win(lt, t, t + 0.3), 60, RED if i == 2 else WHITE, 8, -3)
        hud(ctx, lt, 7, 0.6, 0.5, 7.9, 12.0)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (1.5, S.glitch_sfx(0.3), 0.4), (3.5, S.whoosh(0.6, False), 0.4)] + \
            [(t, S.pop(), 0.4) for t in (7.9, 9.3)] + [(11.0, S.stamp_hit(), 0.7)]


class T_Seneca(Scene):
    """Séneca vivía encima de unas termas: gritos, masajes a golpes, cantantes... y vendedores de salchichas."""
    t0, t1, trans = 44.6, 56.6, "whip"
    B = Pose(x=420, ground=900, scale=1.7)

    def jager(self, lt):
        p = self.B.copy(expr="enfadado")
        jj = world_joints(p)
        p = reach(p, "r", (jj["head"][0] + 50, jj["head"][1])).copy(hand_r="abierta")
        return reach(p, "l", (jj["head"][0] - 50, jj["head"][1])).copy(hand_l="abierta"), ARMS

    def bg(self, ctx, lt):
        V.termas(ctx, lt)
        rounded(ctx, 1450, 60, 360, 200, 10); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill()

    def mid(self, ctx, lt, jp):
        s = Pose(x=1630, ground=420, scale=1.2, facing=-1, expr="enfadado")
        ctx.save(); ctx.rectangle(1450, 60, 360, 200); ctx.clip()
        draw_extra(ctx, pose("facepalm", s, expr="enfadado"), "dickens")
        ctx.restore()
        text_center(ctx, "SÉNECA", 1630, 300, 40, GOLD, "Inter Display", outline=6)
        m = Pose(x=900, ground=900, scale=1.5, expr="riendo")
        jj = world_joints(m)
        k = abs(math.sin(lt * 9))
        draw_extra(ctx, reach(m, "r", (1020, lerp(640, 720, k))), "herrero")
        ctx.rectangle(980, 740, 260, 40); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        c = Pose(x=1450, ground=900, scale=1.4, facing=-1, expr="riendo")
        draw_extra(ctx, laugh(c, lt), "jersey")
        P.notes(ctx, 1450, 520, lt, 3, 2)
        v = Pose(x=lerp(2100, 1760, ease_out(win(lt, 8.4, 9.2))), ground=900, scale=1.5, facing=-1, expr="gritando")
        draw_extra(ctx, pose("llamar", v, expr="gritando"), "carnicero")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡PLAF! ¡PLAF!", 1100, 560, win(lt, 2.8, 3.1) * (lt < 8.4), 56, WHITE, 8, 5)
        pop_text(ctx, "¡SALCHICHAS!", 1720, 560, win(lt, 8.5, 8.8), 60, GOLD, 8, -4)
        hud(ctx, lt, 7, 0.5)

    def sfx(self):
        return [(2.8 + k * 0.35, S.stamp_hit(), 0.25) for k in range(14)] + [(5.0, S.pop(900, 1400, 0.2), 0.3), (8.5, S.pop(700, 1100), 0.5)]


class T_Comer(Scene):
    """Limpio, más o menos, toca comer. Prepárate para la salsa favorita de Roma."""
    t0, t1, trans = 56.6, 62.65, "zoom"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("doble_pulgar" if lt < 2.9 else "miedo", self.B, expr="sonrisa" if lt < 2.9 else "asco"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        if lt > 2.9:
            V.amphora(ctx, 1300, 860, 1.8 * back(win(lt, 2.9, 3.4)) + 0.01, 0, label="GARUM")
            stink(ctx, 1300, 560, lt, 4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LIMPIO... MÁS O MENOS", 1300, 200, win(lt, 0.1, 0.5) * (lt < 2.9), 64, WHITE, 10, -3)
        hud(ctx, lt, 7, 0.5)

    def sfx(self):
        return [(0.1, S.pop(), 0.4), (2.9, S.boom(0.7), 0.5)]


# =============================================================================
# BLOQUE 6 · COMIDA (59.5 s)
# =============================================================================
class C_Puls(Scene):
    """Si eres pobre: puls (gachas) o comida rápida en un termopolio."""
    t0, t1, trans = 0.0, 11.6, "open"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 4.5:
            p = self.B.copy(expr="aburrido")
            jj = world_joints(p)
            k = abs(math.sin(lt * 1.8))
            return reach(p, "r", (lerp(620, jj["head"][0] + 40, k), lerp(720, jj["head"][1] + 40, k))), ARM_R
        return pose("presentar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        V.insula_int(ctx, lt) if lt < 4.5 else V.termopolio(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 4.5:
            V.bowl(ctx, 700, 760, 1.2)
        else:
            p = Pose(x=1200, ground=640, scale=1.3, facing=-1, expr="feliz")
            ctx.save(); ctx.rectangle(0, 0, 1920, 640); ctx.clip()
            draw_extra(ctx, pose("saludo", p, expr="feliz"), "carnicero")
            ctx.restore()

    def front(self, ctx, lt, jp):
        if lt < 4.5:
            jj = world_joints(jp)
            P.spoon(ctx, jj["hand_r"][0], jj["hand_r"][1], -40, 1.1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PULS", 1250, 200, win(lt, 0.2, 0.6) * (lt < 4.5), 110, GOLD, 12, -4)
        pop_text(ctx, "(GACHAS)", 1250, 320, win(lt, 2.3, 2.7) * (lt < 4.5), 60, WHITE, 8, -3)
        pop_text(ctx, "TERMOPOLIO", 1250, 180, win(lt, 4.6, 5.0), 96, GOLD, 12, -4)
        pop_text(ctx, "COMIDA RÁPIDA ROMANA", 1250, 300, win(lt, 9.3, 9.7), 60, WHITE, 8, -3)
        hud(ctx, lt, 7, 0.5)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (4.5, S.whoosh(0.5), 0.4), (4.6, S.pop(), 0.4), (9.3, S.coins(2), 0.4)]


class C_Garum(Scene):
    """Garum: tripas de pescado con sal al sol durante semanas. Olor tan fuerte que las fábricas iban lejos. Hasta en postres."""
    t0, t1, trans = 11.6, 30.7, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.8:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 15.9:
            return pose("facepalm", self.B, expr="asco"), ()
        return pose("flipando", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt) if lt < 8.8 else F.villa(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 8.8:
            for k in range(6):                                      # tripas en tinas al sol
                rounded(ctx, 800 + k * 170, 820, 140, 60, 12); ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
                V._ell(ctx, 870 + k * 170, 825, 60, 12); ctx.set_source_rgb(0.65, 0.45, 0.35); ctx.fill()
            ctx.arc(1700, 180, 80 + 10 * math.sin(lt * 3), 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.3); ctx.fill()
            flies(ctx, 1100, 760, lt, 8, 260)
            days = int(lerp(1, 40, win(lt, 2.5, 8.0)))
            text_center(ctx, f"DÍA {days}", 1300, 680, 60, WHITE, "Inter Display", outline=8)
        elif lt < 15.9:
            ctx.rectangle(1500, 560, 300, 320); ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            text_center(ctx, "FÁBRICA", 1650, 640, 40, INK, "Inter Display", outline=0)
            stink(ctx, 1650, 520, lt, 5)
            ctx.move_to(1450, 900); ctx.line_to(650, 900); ctx.set_source_rgb(*RED); ctx.set_line_width(6); ctx.stroke()
            text_center(ctx, "MUY LEJOS", 1050, 960, 50, RED, "Inter Display", outline=6)
        else:
            u = back(win(lt, 15.9, 16.4))
            ctx.save(); ctx.translate(1250, 720); ctx.scale(u, u)
            V.bowl(ctx, 0, 0, 1.5, (0.95, 0.85, 0.9))
            for k in range(3):
                ctx.arc(-40 + k * 40, -20, 22, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.7, 0.8); ctx.fill()
            ctx.restore()
            V.amphora(ctx, 1500, 560, 0.7, -110, label=None)
            for k in range(5):
                ctx.arc(1380, 600 + k * 22, 8, 0, 2 * math.pi); ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GARUM", 1250, 160, win(lt, 0.0, 0.4) * (lt < 8.8), 120, GOLD, 12, -4)
        pop_text(ctx, "TRIPAS + SAL + SOL", 1250, 290, win(lt, 2.5, 2.9) * (lt < 8.8), 66, WHITE, 10, -3)
        pop_text(ctx, "¡Y LES ENCANTABA!", 1250, 160, win(lt, 13.1, 13.5) * (lt < 15.9), 76, GOLD, 10, -3)
        stamp(ctx, "HASTA EN POSTRES", 1250, 200, win(lt, 16.0, 16.4), 90, RED, -6)
        hud(ctx, lt, 7, 0.5, 0.45, 15.9, 16.6)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (2.5, S.riser(5.0), 0.3), (8.8, S.whoosh(0.5), 0.4), (13.1, S.pop(), 0.4), (16.0, S.stamp_hit(), 0.8)]


class C_Rico(Scene):
    """Si eres rico: cenas tumbado en un diván. Lirones rellenos... y lenguas de flamenco."""
    t0, t1, trans = 30.7, 42.0, "whip"
    B = Pose(x=300, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("flipando" if lt > 3.7 else "presentar", self.B, expr="sorprendido"), ()

    def bg(self, ctx, lt):
        V.triclinio(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.divan(ctx, 800, 1700, 700)
        ctx.save(); ctx.translate(1250, 640); ctx.rotate(-math.pi / 2 + 0.25)
        p = Pose(x=0, ground=160, scale=1.5, expr="feliz")
        draw_extra(ctx, pose("calma", p, expr="feliz"), "romano")
        ctx.restore()
        P.tray(ctx, 1250, 860, 1.6)
        if lt > 3.7:
            V.dormouse(ctx, 1150, 830, 1.0 * back(win(lt, 3.7, 4.2)) + 0.01)
        if lt > 7.0:
            for k in range(3):
                ctx.save(); ctx.translate(1330 + k * 40, 840); ctx.scale(back(win(lt, 7.0, 7.4)), 1)
                V._ell(ctx, 0, 0, 16, 8); ctx.set_source_rgb(0.95, 0.55, 0.60); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SI ERES RICO", 1250, 160, win(lt, 0.0, 0.4) * (lt < 3.7), 90, GOLD, 12, -4)
        pop_text(ctx, "LIRONES RELLENOS", 1250, 160, win(lt, 3.8, 4.2) * (lt < 7.0), 76, WHITE, 10, -3)
        pop_text(ctx, "LENGUAS DE FLAMENCO", 1250, 160, win(lt, 7.1, 7.5), 72, (1, 0.6, 0.7), 10, -3)
        hud(ctx, lt, 8, 0.45)

    def sfx(self):
        return [(0.0, S.coins(4), 0.4), (3.7, S.pop(), 0.5), (7.0, S.pop(700, 1300), 0.5)]


class C_Vomitorio(Scene):
    """Mito: el vomitorio no era para vomitar y seguir comiendo. Era el pasillo por el que «vomitaba» al público."""
    t0, t1, trans = 42.0, 55.9, "glitch"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        if lt < 5.7:
            return pose("pensando" if lt < 2.5 else "stop", self.B, expr="asco" if lt < 2.5 else "enfadado"), ()
        return pose("presentar", self.B, expr="feliz"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt) if lt < 5.7 else V.vomitorio(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 5.7:
            for k in range(14):
                u = (lt * 0.35 + k / 14) % 1
                x = 960 + (k % 5 - 2) * 70 * (0.4 + u)
                s = 0.6 + 0.9 * u
                p = Pose(x=x, ground=lerp(700, 1080, u), scale=s, expr=("feliz", "riendo", "hablando")[k % 3])
                draw_extra(ctx, run(p, lt * 3 + k, 1), ("romano", "harapos", "jersey", "abuela")[k % 4])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL VOMITORIO", 1250, 180, win(lt, 0.0, 0.4) * (lt < 5.7), 96, GOLD, 12, -4)
        pop_text(ctx, "«SALA PARA VOMITAR»", 1250, 320, win(lt, 2.5, 2.9) * (lt < 5.7), 64, WHITE, 10, -3)
        stamp(ctx, "FALSO", 1250, 330, win(lt, 4.0, 4.4) * (lt < 5.7), 130, RED, -7)
        pop_text(ctx, "UN PASILLO DE SALIDA", 1350, 230, win(lt, 5.8, 6.2), 64, GOLD, 10, -3)
        hud(ctx, lt, 8, 0.45)

    def sfx(self):
        return [(0.0, S.pop(200, 120, 0.3), 0.5), (4.0, S.stamp_hit(), 0.9), (5.7, S.whoosh(0.6), 0.5)]


class C_Show(Scene):
    """Y hablando de anfiteatros: esta tarde hay espectáculo."""
    t0, t1, trans = 55.9, 59.55, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("celebrar", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.coliseo_ext(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ESPECTÁCULO", 1250, 140, win(lt, 1.6, 2.0), 110, GOLD, 12, -4)
        hud(ctx, lt, 9, 0.45)

    def sfx(self):
        return [(1.6, S.boom(0.8), 0.6)]


# =============================================================================
# BLOQUE 7 · COLISEO Y CIRCO (66.3 s)
# =============================================================================
class A_Coliseo(Scene):
    """50.000 personas, entrada pagada por emperadores y políticos: pan y circo."""
    t0, t1, trans = 0.0, 11.1, "open"
    B = Pose(x=420, ground=1000, scale=1.7)

    def jager(self, lt):
        return pose("celebrar" if lt > 9.6 else "flipando", self.B, expr="estrella"), ()

    def bg(self, ctx, lt):
        V.arena(ctx, lt, 1.0, win(lt, 9.6, 10.0))

    def ui(self, ctx, lt, jp):
        n = int(lerp(0, 50000, ease_out(win(lt, 0.2, 3.5))))
        text_center(ctx, f"{n:,}".replace(",", "."), 1250, 520, 130, GOLD, "Inter Display", outline=12, alpha=win(lt, 0.2, 0.5))
        pop_text(ctx, "ENTRADA GRATIS", 1250, 760, win(lt, 3.8, 4.2) * (lt < 9.6), 80, GREEN, 10, -3)
        pop_text(ctx, "PAN Y CIRCO", 1250, 760, win(lt, 9.7, 10.1), 100, WHITE, 12, -3)
        hud(ctx, lt, 9, 0.45)

    def sfx(self):
        return [(0.2, S.riser(3.3), 0.4), (3.8, S.coins(5), 0.4), (9.6, S.boom(1.0), 0.6)]


class A_Programa(Scene):
    """Por la mañana, cacerías; a mediodía, ejecuciones; por la tarde, gladiadores."""
    t0, t1, trans = 11.1, 20.3, "whip"
    B = Pose(x=360, ground=1000, scale=1.6)

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando" if lt < 7.6 else "estrella"), ()

    def bg(self, ctx, lt):
        V.arena(ctx, lt, 1.0, 0.3)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 760, 680, 1080, 300, 20); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
        for i, (t, h, s, c) in enumerate(((0.0, "MAÑANA", "CACERÍAS", WHITE), (3.0, "MEDIODÍA", "EJECUCIONES", RED),
                                          (4.9, "TARDE", "GLADIADORES", GOLD))):
            u = win(lt, t, t + 0.4)
            text_center(ctx, h, 940 + i * 360, 760, 38, (0.8, 0.8, 0.8), "Inter Display", outline=0, alpha=u)
            text_center(ctx, s, 940 + i * 360, 860, 50, c, "Inter Display", outline=6, alpha=u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL PROGRAMA", 1300, 140, win(lt, 0.0, 0.4), 90, GOLD, 12, -4)
        hud(ctx, lt, 9, 0.45)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.0, S.stamp_hit(), 0.5), (4.9, S.boom(0.8), 0.6)]


class A_Mito(Scene):
    """No siempre a muerte: caros como futbolistas; muchos perdonados; en Éfeso, heridas curadas. ¿Pulgar abajo? Nadie lo sabe."""
    t0, t1, trans = 20.3, 45.2, "flash"
    B = Pose(x=300, ground=1000, scale=1.5)

    def jager(self, lt):
        if lt < 18.4:
            return pose("explicar" if lt < 8.6 else "senalar", self.B, expr="hablando"), ()
        return pose("encogerse", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.arena(ctx, lt, 1.0, 0.6)

    def mid(self, ctx, lt, jp):
        if lt < 11.7:
            atk = abs(math.sin(lt * 3)) if lt < 8.6 else 0
            V.gladiator(ctx, 1050, 960, 1.6, lt, 1, atk)
            if lt < 8.6:
                V.gladiator(ctx, 1500, 960, 1.6, lt + 1, -1, abs(math.sin(lt * 3 + 1.5)))
            else:
                p = Pose(x=1500, ground=960, scale=1.6, facing=-1, expr="asustado")
                draw_extra(ctx, pose("stop", p, expr="asustado"), "romano")
                check(ctx, 1280, 560, 1.4, win(lt, 9.0, 9.4))
                text_center(ctx, "PERDONADO", 1280, 680, 50, GREEN, "Inter Display", outline=6, alpha=win(lt, 9.0, 9.4))
        elif lt < 18.4:
            rounded(ctx, 820, 400, 900, 500, 30); ctx.set_source_rgba(0.95, 0.92, 0.85, 0.95); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            for ex in (1000, 1540):
                for dy in (-26, 26):
                    ctx.arc(ex, 650 + dy, 34, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.move_to(1000, 650); ctx.line_to(1540, 650); ctx.set_source_rgb(*INK); ctx.set_line_width(54); ctx.stroke()
            for ex in (1000, 1540):
                for dy in (-26, 26):
                    ctx.arc(ex, 650 + dy, 28, 0, 2 * math.pi); ctx.set_source_rgb(0.90, 0.85, 0.72); ctx.fill()
            ctx.move_to(1000, 650); ctx.line_to(1540, 650); ctx.set_source_rgb(0.90, 0.85, 0.72); ctx.set_line_width(44); ctx.stroke()
            ctx.move_to(1260, 630); ctx.line_to(1280, 670); ctx.set_source_rgb(0.6, 0.5, 0.4); ctx.set_line_width(6); ctx.stroke()
            glow(ctx, 1270, 650, 70, GREEN, 0.5 * win(lt, 13.0, 14.0))
            text_center(ctx, "ÉFESO: HUESO CURADO", 1270, 800, 44, INK, "Inter Display", outline=0, alpha=win(lt, 12.0, 12.5))
        else:
            for k, (ang, c) in enumerate(((0, GREEN), (180, RED))):
                u = back(win(lt, 18.6 + k * 0.4, 19.0 + k * 0.4))
                ctx.save(); ctx.translate(1050 + k * 460, 620); ctx.rotate(math.radians(ang)); ctx.scale(u, u)
                rounded(ctx, -50, -20, 100, 120, 30); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
                rounded(ctx, -22, -110, 44, 100, 22); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.stroke()
                ctx.restore()
            text_center(ctx, "?", 1280, 680, 200, GOLD, "Inter Display", outline=12, alpha=win(lt, 20.2, 20.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "OTRO MITO", 1300, 140, win(lt, 0.0, 0.3) * (lt < 2.2), 90, GOLD, 12, -4)
        pop_text(ctx, "NO SIEMPRE A MUERTE", 1300, 140, win(lt, 2.2, 2.6) * (lt < 4.9), 72, WHITE, 10, -3)
        pop_text(ctx, "CAROS COMO UN FUTBOLISTA", 1300, 140, win(lt, 4.9, 5.3) * (lt < 8.6), 62, GOLD, 10, -3)
        pop_text(ctx, "LOS MÉDICOS LOS CUIDABAN", 1300, 140, win(lt, 16.5, 16.9) * (lt < 18.4), 60, GREEN, 10, -3)
        pop_text(ctx, "¿PULGAR ABAJO?", 1300, 140, win(lt, 18.5, 18.9), 80, WHITE, 10, -3)
        hud(ctx, lt, 10, 0.45)

    def sfx(self):
        clangs = [(0.5 + k * 1.05, S.clink(1800 + (k % 3) * 300, 0.25), 0.4) for k in range(8)]
        return clangs + [(0.0, S.pop(), 0.4), (9.0, S.coins(3), 0.4), (11.7, S.whoosh(0.5), 0.4), (18.6, S.pop(), 0.4), (19.0, S.pop(), 0.4)]


class A_Circo(Scene):
    """El Circo Máximo: unas 150.000 personas. Equipos de colores... y peleas de hinchas como las de hoy."""
    t0, t1, trans = 45.2, 60.8, "whip"

    def jager(self, lt):
        B = Pose(x=300, ground=1020, scale=1.5, expr="estrella")
        return pose("celebrar" if lt < 9 else "flipando", B, expr="estrella" if lt < 9 else "flipando").copy(
            hip_lift=abs(math.sin(lt * 6)) * 12), ()

    def bg(self, ctx, lt):
        V.circo(ctx, lt)

    def mid(self, ctx, lt, jp):
        cols = ((0.85, 0.2, 0.2), (0.95, 0.95, 0.95), (0.2, 0.6, 0.3), (0.2, 0.35, 0.75))
        for k in range(4):
            x = (lt * (520 + k * 45) + k * 420) % 2600 - 400
            V.chariot(ctx, x, 700 + k * 90, 0.7 + k * 0.08, lt, cols[k])
        if lt > 9.1:
            for k in range(4):
                p = Pose(x=1300 + (k % 2) * 160, ground=1060, scale=1.2, facing=1 - 2 * (k % 2), expr="enfadado")
                draw_extra(ctx, pose("biceps", p, expr="enfadado"), ("jersey", "empleado")[k % 2])

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CIRCO MÁXIMO", 1250, 120, win(lt, 0.0, 0.4) * (lt < 9.1), 90, GOLD, 12, -4)
        n = int(lerp(0, 150000, ease_out(win(lt, 2.0, 6.0))))
        if lt > 2.0 and lt < 9.1:
            text_center(ctx, f"{n:,}".replace(",", ".") + " PERSONAS", 1250, 260, 64, WHITE, "Inter Display", outline=8)
        pop_text(ctx, "ROJOS · BLANCOS · VERDES · AZULES", 1100, 120, win(lt, 9.2, 9.6) * (lt < 12.3), 50, WHITE, 8, -3)
        stamp(ctx, "HINCHAS", 1300, 160, win(lt, 12.3, 12.7), 100, RED, -6)
        hud(ctx, lt, 11, 0.45)

    def sfx(self):
        return [(0.0, S.boom(0.7), 0.5), (2.0, S.riser(4.0), 0.4)] + [(k * 1.3, S.whoosh(0.4), 0.3) for k in range(12)] + [(12.3, S.stamp_hit(), 0.7)]


class A_Ocaso(Scene):
    """El sol se pone. A casa. Y la noche en Roma... es ruidosa."""
    t0, t1, trans = 60.8, 66.35, "whip"
    TR = Trayecto([(0.5, 300), (3.5, 900)])

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.8, expr="aburrido")
        return self.TR.pose(lt, B), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt, dusk=0.4 + 0.5 * win(lt, 0, 4))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "...RUIDOSA", 1300, 260, win(lt, 4.3, 4.6), 110, RED, 12, -5)
        hud(ctx, lt, 12, 0.45)
        if lt > 5.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.0, 5.5)); ctx.paint()

    def sfx(self):
        return [(4.3, S.boom(0.8), 0.6), (4.4, S.stamp_hit(), 0.5)]


# =============================================================================
# BLOQUE 8 · LA NOCHE (57.0 s)
# =============================================================================
class N_Carros(Scene):
    """César prohibió los carros de día: entraban todos de noche. Juvenal: en Roma solo duermen los ricos."""
    t0, t1, trans = 0.0, 17.5, "open"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 8.3:
            return pose("explicar", self.B, expr="hablando"), ()
        p = self.B.copy(expr="enfadado")
        jj = world_joints(p)
        p = reach(p, "r", (jj["head"][0] + 45, jj["head"][1])).copy(hand_r="abierta")
        return reach(p, "l", (jj["head"][0] - 45, jj["head"][1])).copy(hand_l="abierta"), ARMS

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt, night=lt > 5.4) if lt > 5.4 else V.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 5.4:
            V.cart(ctx, 1300, 980, 1.0, lt, -1, False)
            v3.ban_sign(ctx, 1260, 880, 200, back(win(lt, 1.0, 1.5)))
        else:
            for k in range(3):
                x = (lt * 260 + k * 800) % 2600 - 300
                V.cart(ctx, 2200 - x, 1000, 0.9, lt, -1)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "JULIO CÉSAR: ¡DE DÍA NO!", 1250, 160, win(lt, 0.3, 0.7) * (lt < 5.4), 64, GOLD, 10, -3)
        pop_text(ctx, "¡TODOS DE NOCHE!", 1250, 160, win(lt, 8.3, 8.7) * (lt < 11.8), 80, RED, 10, -3)
        pop_text(ctx, "JUVENAL: «SOLO DUERMEN LOS RICOS»", 1150, 160, win(lt, 11.9, 12.3), 54, WHITE, 8, -3)
        hud(ctx, lt, 12, 0.45, night=lt > 5.4)

    def sfx(self):
        rumbles = [(5.4 + k * 1.2, S.drone(1.0, 45 + k % 3 * 10), 0.3) for k in range(10)]
        return rumbles + [(0.3, S.pop(), 0.4), (1.0, S.stamp_hit(), 0.6), (8.3, S.boom(0.6), 0.5)]


class N_Ventanas(Scene):
    """Mira hacia arriba: orinales por la ventana. Juvenal: sal a cenar con testamento hecho. Y había multas."""
    t0, t1, trans = 17.5, 38.6, "whip"
    TR = Trayecto([(0.2, 300), (2.8, 900)])

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.7, expr="feliz")
        if lt < 2.8:
            return self.TR.pose(lt, B), ()
        if lt < 5.0:
            return pose("senalar_arriba", B.copy(x=900), expr="asustado", look_y=-1), ()
        return pose("miedo" if lt < 9.6 else "explicar", B.copy(x=900), expr="asco" if lt < 9.6 else "hablando"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt, night=True)

    def mid(self, ctx, lt, jp):
        V.chamber_pot(ctx, 980, 260, 1.0, -70 * win(lt, 4.0, 4.5), win(lt, 4.4, 5.6) * (lt < 6.5))
        if lt > 9.6 and lt < 13.9:
            F.scroll(ctx, 1450, 420, win(lt, 9.6, 10.4), lt, [("Antes de salir", 34, (0.2, 0.1, 0.05)), ("a cenar en Roma...", 34, (0.2, 0.1, 0.05))], "TESTAMENTO", 420, 300)
        if lt > 13.9:
            P.gavel(ctx, 1450, 560, -30 + 30 * abs(math.sin(lt * 6)), 1.5)
            V.coin(ctx, 1650, 700, 50)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MIRA ARRIBA", 1300, 160, win(lt, 0.0, 0.3) * (lt < 4.0), 80, WHITE, 10, -3)
        pop_text(ctx, "¡SPLASH!", 1100, 600, win(lt, 5.3, 5.5) * (lt < 7), 100, (0.8, 0.75, 0.3), 12, 6)
        pop_text(ctx, "MULTA AL QUE TIRE", 1300, 160, win(lt, 14.0, 14.4), 70, GOLD, 10, -3)
        hud(ctx, lt, 12, 0.45, 0.3, 5.3, 6.0, night=True)

    def sfx(self):
        return [(4.4, S.whoosh(0.5, False), 0.5), (5.3, S.pop(300, 80, 0.3), 0.7), (9.6, S.pop(), 0.4),
                (13.9, S.stamp_hit(), 0.6), (14.2, S.stamp_hit(), 0.6)]


class N_Vigiles(Scene):
    """Augusto creó los vigiles: 7.000 bomberos y vigilantes nocturnos con cubos, hachas y mantas mojadas."""
    t0, t1, trans = 38.6, 50.4, "whip"
    B = Pose(x=320, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("pulgar_arriba" if lt > 6 else "senalar", self.B, expr="sonrisa" if lt > 6 else "asustado"), ()

    def bg(self, ctx, lt):
        V.insula_ext(ctx, lt, 1250, 4, fire_u=win(lt, 0.0, 1.0) * (1 - win(lt, 8.0, 10.0)), night=True)

    def mid(self, ctx, lt, jp):
        for k in range(4):
            p = Pose(x=lerp(2200, 900 + k * 260, ease_out(win(lt, 1.6 + k * 0.2, 3.0 + k * 0.2))), ground=920, scale=1.4,
                     facing=-1, expr="enfadado")
            draw_extra(ctx, pose("jarras" if k % 2 else "stop", p, expr="enfadado"), "herrero")
            if k == 0:
                P.bucket(ctx, p.x - 50, 860, 0.8)
            elif k == 1:
                P.hammer(ctx, p.x - 60, 760, -40, 1.0)
            elif k == 2:
                V.wet_blanket(ctx, p.x - 60, 780, 0.8)
        if 8.0 < lt < 10.5:
            P.splash(ctx, 1000, 760, 1300, 300, win(lt, 8.0, 9.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "VIGILES", 1250, 140, win(lt, 1.6, 2.0), 110, GOLD, 12, -4)
        n = int(lerp(0, 7000, ease_out(win(lt, 5.6, 8.0))))
        if lt > 5.6:
            text_center(ctx, f"{n:,}".replace(",", ".") + " HOMBRES", 1250, 270, 64, WHITE, "Inter Display", outline=8)
        for i, (t, s) in enumerate(((9.6, "CUBOS"), (10.2, "HACHAS"), (10.9, "MANTAS MOJADAS"))):
            pop_text(ctx, s, 1000 + i * 320, 980, win(lt, t, t + 0.3), 50, WHITE, 8, -3)
        hud(ctx, lt, 12, 0.3, 0.45, 8.0, 9.0, night=True)

    def sfx(self):
        return [(1.6, S.whoosh(0.8, False), 0.5), (1.7, S.boom(0.6), 0.4), (5.6, S.riser(2.4), 0.3), (8.0, S.whoosh(0.6), 0.6)] + \
            [(t, S.pop(), 0.35) for t in (9.6, 10.2, 10.9)]


class N_Dormir(Scene):
    """Subes cinco pisos a oscuras, te tumbas, escuchas los carros... y cierras los ojos. Hora del veredicto."""
    t0, t1, trans = 50.4, 57.05, "zoom"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("bostezar" if lt < 3.5 else "dormido", self.B, expr="bostezo" if lt < 3.5 else "dormido"), ()

    def bg(self, ctx, lt):
        V.insula_int(ctx, lt, 0.85)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "5 PISOS A OSCURAS", 1250, 180, win(lt, 0.1, 0.5) * (lt < 3.5), 70, WHITE, 10, -3)
        pop_text(ctx, "zzz", 760, 360, win(lt, 3.6, 4.0) * (lt < 5.3), 80, WHITE, 10, 4)
        pop_text(ctx, "EL VEREDICTO", 1250, 450, win(lt, 5.4, 5.8), 110, GOLD, 12, -4)
        hud(ctx, lt, 12, 0.45, night=True)

    def sfx(self):
        return [(0.1, S.stamp_hit(), 0.2), (0.6, S.stamp_hit(), 0.2), (1.1, S.stamp_hit(), 0.2), (3.6, S.drone(1.5, 45), 0.3), (5.4, S.boom(1.0), 0.6)]


# =============================================================================
# VEREDICTO (55.2 s)
# =============================================================================
class V_Cuentas(Scene):
    """Edificio que podía caerse, esponja compartida, agua de otros, pescado podrido, gladiadores. Y sigues vivo."""
    t0, t1, trans = 0.0, 13.7, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("UN EDIFICIO QUE SE CAE", "ESPONJA COMPARTIDA", "AGUA DE OTROS", "PESCADO PODRIDO", "GLADIADORES")

    def jager(self, lt):
        return pose("contar" if lt < 12.1 else "celebrar", self.B, expr="hablando" if lt < 12.1 else "estrella"), ()

    def bg(self, ctx, lt):
        V.domus(ctx, lt)

    def mid(self, ctx, lt, jp):
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.3 + i * 2.0, 1.7 + i * 2.0)
            if u <= 0:
                continue
            y = 200 + i * 120
            check(ctx, 900, y, 0.9, u)
            text_center(ctx, s, 1330, y + 18, 48, INK, "Inter Display", outline=0, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIGUES VIVO", 1300, 900, win(lt, 12.1, 12.5), 100, GREEN, 12, -4)
        hud(ctx, lt, 1, 0.45, 0.6, 12.1, 12.8)

    def sfx(self):
        return [(1.3 + i * 2.0, S.pop(700 + i * 80, 1400), 0.5) for i in range(5)] + [(12.1, S.coins(6), 0.5)]


class V_Toga(Scene):
    """Mito: «todos en toga y en palacios». La mayoría eran gente corriente en pisos pequeños. Y la toga pesaba."""
    t0, t1, trans = 13.7, 29.8, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 10.7:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.domus(ctx, lt) if lt < 5.1 else V.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 5.1:
            for k in range(3):
                roman(ctx, 1050 + k * 230, 900, lt, 1.5, -1, "chulo")
        elif lt < 10.7:
            for k in range(5):
                roman(ctx, 900 + k * 200, 920, lt, 1.4, -1 if k % 2 else 1, ("feliz", "aburrido", "hablando")[k % 3],
                      kind=("harapos", "jersey", "basico", "abuela", "carnicero")[k])
        else:
            u = win(lt, 10.7, 11.5)
            ctx.save(); ctx.translate(1300, 700)
            rounded(ctx, -220, -40, 440, 120, 20); ctx.set_source_rgb(0.6, 0.6, 0.62); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.move_to(-200, -40); ctx.curve_to(-100, -200 * u, 100, -200 * u, 200, -40)
            ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.set_line_width(60); ctx.stroke()
            text_center(ctx, "TOGA: MUCHOS KILOS", 0, 40, 40, WHITE, "Inter Display", outline=5)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ÚLTIMO MITO", 1300, 140, win(lt, 0.0, 0.3) * (lt < 1.1), 86, GOLD, 12, -4)
        pop_text(ctx, "«TODOS EN TOGA Y PALACIOS»", 1300, 140, win(lt, 1.1, 1.5) * (lt < 5.1), 60, WHITE, 10, -3)
        stamp(ctx, "FALSO", 1300, 280, win(lt, 3.4, 3.8) * (lt < 5.1), 120, RED, -7)
        pop_text(ctx, "GENTE CORRIENTE", 1300, 140, win(lt, 5.2, 5.6) * (lt < 10.7), 76, GOLD, 10, -3)
        pop_text(ctx, "SOLO CUANDO ERA OBLIGATORIO", 1300, 140, win(lt, 13.5, 13.9), 56, WHITE, 8, -3)
        hud(ctx, lt, 1, 0.6)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (3.4, S.stamp_hit(), 0.9), (5.2, S.pop(), 0.4), (10.7, S.stamp_hit(), 0.4), (13.5, S.pop(), 0.4)]


class V_Mejor(Scene):
    """Sobrevivirías. Y Roma tenía cosas mejores que la Edad Media: termas, comida callejera, espectáculos gratis, fuentes."""
    t0, t1, trans = 29.8, 41.2, "flash"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("celebrar" if lt < 2.0 else "contar", self.B, expr="estrella" if lt < 2.0 else "feliz"), ()

    def bg(self, ctx, lt):
        V.calle_roma(ctx, lt)

    def mid(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((5.9, "TERMAS"), (6.9, "COMIDA CALLEJERA"), (8.0, "ESPECTÁCULOS GRATIS"), (8.6, "AGUA EN FUENTES"))):
            u = win(lt, t, t + 0.3)
            if u > 0:
                check(ctx, 980, 300 + i * 130, 0.8, u)
                text_center(ctx, s, 1360, 318 + i * 130, 50, INK, "Inter Display", outline=0, alpha=u)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "SOBREVIVES", 1300, 160, win(lt, 0.9, 1.3), 110, (0.2, 0.7, 0.35), -6)
        pop_text(ctx, "ROMA > EDAD MEDIA", 1300, 920, win(lt, 2.0, 2.4), 76, GOLD, 10, -3)
        hud(ctx, lt, 1, 0.6, 0.85, 0.9, 2.0)

    def sfx(self):
        return [(0.9, S.stamp_hit(), 0.8), (1.0, S.coins(6), 0.4), (2.0, S.pop(), 0.4)] + [(t, S.pop(700, 1400), 0.4) for t in (5.9, 6.9, 8.0, 8.6)]


class V_CTA(Scene):
    """Like (sin impuesto de Vespasiano), suscríbete (sin colas) y ¿vikingos, piratas o Titanic?"""
    t0, t1, trans = 41.2, 51.8, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.5:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 6.8:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.7, 4.3))), 560)).copy(hand_r="dedo"), ARM_R
        return pose("pensando", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=2, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 3.5:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 6.8:
            P.sub_button(ctx, 1280, 560, win(lt, 3.5, 3.8), win(lt, 4.2, 4.4))
        else:
            for i, s in enumerate(("VIKINGOS", "PIRATAS", "TITANIC")):
                u = back(win(lt, 8.1 + i * 0.5, 8.5 + i * 0.5))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(1000 + i * 330, 560); ctx.scale(u, u)
                rounded(ctx, -150, -60, 300, 120, 24); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 44, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN IMPUESTO DE VESPASIANO", 1200, 300, win(lt, 1.2, 1.6) * (lt < 3.5), 50, GOLD, 8, -3)
        pop_text(ctx, "SIN HACER COLA", 1280, 340, win(lt, 4.6, 5.0) * (lt < 6.8), 56, GOLD, 8, -3)
        pop_text(ctx, "¿CAPÍTULO 3?", 1300, 300, win(lt, 6.9, 7.3), 90, WHITE, 10, -3)
        hud(ctx, lt, 1, 0.85)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.5, S.pop(), 0.4), (4.3, S.pop(900, 1600), 0.6)] + \
            [(8.1 + i * 0.5, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)]


class V_Casco(Scene):
    """Yo soy Jager... y esta noche, duermo con casco."""
    t0, t1, trans = 51.8, 55.2, "whip"
    B = Pose(x=760, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("saludo" if lt < 1.2 else "chulo", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        V.insula_int(ctx, lt, 0.5)

    def front(self, ctx, lt, jp):
        if lt > 1.2:
            jj = world_joints(jp)
            hx, hy = jj["head"]
            u = back(win(lt, 1.2, 1.6))
            ctx.save(); ctx.translate(hx, hy - 30); ctx.scale(u, u)
            ctx.arc(0, 0, 100, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(0.75, 0.72, 0.62); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.move_to(-80, -60); ctx.curve_to(-20, -170, 50, -160, 80, -60); ctx.set_source_rgb(*RED); ctx.set_line_width(30); ctx.stroke()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 0.0, 0.3), 110, GOLD, 12, -4)
        pop_text(ctx, "DUERMO CON CASCO", 1350, 340, win(lt, 1.3, 1.6), 70, WHITE, 10, 4)
        if lt > 2.9:
            ctx.set_source_rgba(0, 0, 0, win(lt, 2.9, 3.35)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.2, S.clink(1200, 0.4), 0.6), (2.9, S.boom(0.8), 0.5)]


BLOQUES = {
    "b05": ("salida/voz5/b05.mp3", "salida/v5_b05.mp4", [T_Termas(), T_Aceite(), T_Agua(), T_Seneca(), T_Comer()]),
    "b06": ("salida/voz5/b06.mp3", "salida/v5_b06.mp4", [C_Puls(), C_Garum(), C_Rico(), C_Vomitorio(), C_Show()]),
    "b07": ("salida/voz5/b07.mp3", "salida/v5_b07.mp4", [A_Coliseo(), A_Programa(), A_Mito(), A_Circo(), A_Ocaso()]),
    "b08": ("salida/voz5/b08.mp3", "salida/v5_b08.mp4", [N_Carros(), N_Ventanas(), N_Vigiles(), N_Dormir()]),
    "b99": ("salida/voz5/b99_veredicto.mp3", "salida/v5_b99.mp4", [V_Cuentas(), V_Toga(), V_Mejor(), V_CTA(), V_Casco()]),
}

if __name__ == "__main__":
    main(BLOQUES)
