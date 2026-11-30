"""Vídeo 4 · ¿Sobrevivirías un día en la Edad Media? · Bloques 5 a 8 + veredicto.

Uso: python3 tools/v4_parte2.py b05|b06|b07|b08|b99 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v4_comun import ARM_L, ARM_R, ARMS, S, Scene, check, flies, hop, hud, main, peasant, stink  # noqa: E402
from jager import Pose, Trayecto, laugh, pose, reach, run, world_joints  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win)

WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
GREEN = (0.4, 0.95, 0.5)


def stool(ctx, x, ground):
    ctx.rectangle(x - 70, ground - 150, 140, 20); ctx.set_source_rgb(*V.WOOD); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    for lx in (-55, 45):
        ctx.rectangle(x + lx, ground - 130, 12, 130); ctx.fill_preserve(); ctx.stroke()


def seated(B, expr="nervioso"):
    """Jager sentado (taburete a la altura de la cadera)."""
    return B.copy(expr=expr)


# =============================================================================
# BLOQUE 5 · EL MÉDICO (60.9 s)
# =============================================================================
class M_Barbero(Scene):
    """El médico es el barbero: te corta el pelo, te saca una muela, te cose... y te hace una sangría."""
    t0, t1, trans = 0.0, 8.6, "open"
    B = Pose(x=480, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("sorpresa" if lt < 2.8 else "miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.barberia(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1100, ground=900, scale=1.8, facing=-1, expr="picaro")
        p = reach(p, "r", (950, 560 + 20 * math.sin(lt * 3)))
        draw_extra(ctx, p, "carnicero")
        jj = world_joints(p)
        k = min(3, int(lt / 1.6))
        x, y = jj["hand_r"]
        if k == 0:
            V.razor(ctx, x, y, 1.3, -150)
        elif k == 1:
            V.pliers(ctx, x, y, 1.2, 180)
        else:
            V.leech(ctx, x, y, 1.4, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL BARBERO", 1350, 160, win(lt, 0.3, 0.7), 100, GOLD, 12, -4)
        for i, (t, s) in enumerate(((3.0, "PELO"), (4.2, "MUELAS"), (5.6, "HERIDAS"), (7.1, "SANGRÍAS"))):
            pop_text(ctx, s, 1500, 300 + i * 90, win(lt, t, t + 0.3), 64, RED if i == 3 else WHITE, 8, -3)
        hud(ctx, lt, "15:00", 0.4)

    def sfx(self):
        return [(0.3, S.boom(0.6), 0.5)] + [(t, S.clink(2400 + i * 300, 0.2), 0.4) for i, t in enumerate((3.0, 4.2, 5.6, 7.1))]


class M_Humores(Scene):
    """Cuatro humores: enfermabas si se desequilibraban."""
    t0, t1, trans = 8.6, 16.8, "zoom"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("explicar", self.B, expr="pensativo"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        tilt = 0.3 * math.sin(lt * 2) * win(lt, 4.5, 5.5)
        ctx.save(); ctx.translate(1250, 560); ctx.rotate(tilt); ctx.translate(-1250, -560)
        V.humors(ctx, 1250, 560, 1.4, win(lt, 0.3, 1.0), lt)
        ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "4 HUMORES", 1250, 140, win(lt, 0.3, 0.7), 96, GOLD, 12, -4)
        pop_text(ctx, "DESEQUILIBRIO = ENFERMO", 1250, 1000, win(lt, 4.5, 4.9), 60, RED, 10, -3)
        hud(ctx, lt, "15:15", 0.4)

    def sfx(self):
        return [(0.3, S.riser(0.8), 0.4), (4.5, S.glitch_sfx(0.3), 0.5)]


class M_Sangria(Scene):
    """¿La solución? Quitarte sangre: corte o sanguijuelas. Fiebre: sangría. Cabeza: sangría. Triste: adivina."""
    t0, t1, trans = 16.8, 28.2, "whip"
    B = Pose(x=700, ground=900, scale=1.8)

    def jager(self, lt):
        p = seated(self.B, "asustado" if lt < 9.5 else "llorando")
        jj = world_joints(p)
        if lt > 9.8:
            return pose("facepalm", p, expr="llorando"), ()
        return reach(p, "r", (jj["shoulder_r"][0] + 200, jj["shoulder_r"][1] + 40)).copy(hand_r="abierta"), ARM_R

    def bg(self, ctx, lt):
        V.barberia(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1250, ground=900, scale=1.8, facing=-1, expr="feliz")
        draw_extra(ctx, pose("presentar", p, expr="feliz"), "carnicero")

    def front(self, ctx, lt, jp):
        if lt < 9.8:
            jj = world_joints(jp)
            ex, ey = jj["elbow_r"]
            hx, hy = jj["hand_r"]
            n = int(min(4, max(0, (lt - 2.2) * 1.5)))
            for k in range(n):
                f = 0.25 + k * 0.18
                V.leech(ctx, ex + (hx - ex) * f, ey + (hy - ey) * f + 12, 0.9, lt + k, 10)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "QUITARTE SANGRE", 1300, 160, win(lt, 1.0, 1.4) * (lt < 5.2), 76, RED, 10, -3)
        for i, (t, s) in enumerate(((5.2, "FIEBRE"), (9.1, "DOLOR DE CABEZA"), (11.3, "TRISTEZA"))):
            pop_text(ctx, s + " → SANGRÍA" if i < 2 else s + " → ¿?", 1300, 160 + i * 100, win(lt, t, t + 0.3), 60, WHITE, 8, -3)
        hud(ctx, lt, "15:30", 0.4, 0.3, 5.2, 11.0)

    def sfx(self):
        return [(2.2 + k * 0.67, S.pop(300, 150, 0.1), 0.4) for k in range(4)] + \
            [(t, S.stamp_hit(), 0.6) for t in (7.0, 10.4)] + [(11.3, S.pop(), 0.5)]


class M_Orina(Scene):
    """Un médico de verdad te pedía la orina: a contraluz, olerla, compararla... y algunos tratados explicaban cómo sabía."""
    t0, t1, trans = 28.2, 42.9, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        if lt < 11.5:
            return pose("explicar" if lt < 5 else "pensando", self.B, expr="hablando" if lt < 5 else "asco"), ()
        return pose("miedo", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1050, ground=900, scale=1.8, facing=1, expr="pensativo")
        jj = world_joints(p)
        if lt < 8.0:
            p = reach(p, "r", (1180, 420))
        else:
            p = reach(p, "r", (jj["head"][0] + 50, jj["head"][1] + 10))
        draw_extra(ctx, p, "dickens")
        jj = world_joints(p)
        if lt < 2.0 or lt > 4.6:
            V.flask(ctx, jj["hand_r"][0] + 10, jj["hand_r"][1] - 30, 0.9, lt)
        if lt < 8.0:
            glow(ctx, 1200, 360, 160, (1, 0.95, 0.7), 0.4)
        if 5.7 < lt < 11.5:
            V.urine_chart(ctx, 1600, 420, 0.75, win(lt, 5.7, 7.5))
        if 8.0 < lt < 11.5:
            stink(ctx, jj["head"][0] + 60, jj["head"][1] - 20, lt, 3, (0.85, 0.75, 0.2))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "A CONTRALUZ", 1350, 160, win(lt, 5.8, 6.2) * (lt < 8.0), 70, WHITE, 10, -3)
        pop_text(ctx, "LA OLÍAN", 1350, 160, win(lt, 8.0, 8.3) * (lt < 11.5), 80, (0.85, 0.75, 0.2), 10, -3)
        stamp(ctx, "¿Y CÓMO SABÍA?", 1300, 200, win(lt, 11.6, 12.0), 90, RED, -6)
        hud(ctx, lt, "16:00", 0.3)

    def sfx(self):
        return [(0.3, S.clink(2600), 0.4), (5.7, S.pop(), 0.4), (8.0, S.pop(200, 120, 0.2), 0.4),
                (11.6, S.stamp_hit(), 0.8), (11.7, S.glitch_sfx(0.3), 0.4)]


class M_Pie(Scene):
    """Para tu pie: vendaje con hierbas, una oración y suerte. Sin antibióticos, una herida podía matarte."""
    t0, t1, trans = 42.9, 54.8, "whip"
    B = Pose(x=640, ground=900, scale=1.8)

    def jager(self, lt):
        p = seated(self.B, "nervioso" if lt < 6 else "asustado")
        return pose("calma" if lt < 3.5 else "llorar" if lt < 9.4 else "miedo", p, expr=p.expr), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.3 + 0.4 * win(lt, 6.0, 7.0), 0.2, fire_x=1500)

    def mid(self, ctx, lt, jp):
        pass

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        fx, fy = jj["ankle_r"]
        if lt > 0.6:
            rounded(ctx, fx - 40, fy - 30, 80, 50, 14); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            for k in range(3):
                ctx.move_to(fx - 30 + k * 25, fy - 36); ctx.line_to(fx - 20 + k * 25, fy - 56)
                ctx.set_source_rgb(0.3, 0.6, 0.3); ctx.set_line_width(5); ctx.stroke()
        if 1.8 < lt < 5.9:
            for k in range(3):                                 # oración: destellos
                a = lt * 2 + k * 2.1
                glow(ctx, jp.x + math.cos(a) * 160, 420 + math.sin(a) * 50, 30, GOLD, 0.6)

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((0.5, "VENDAJE"), (1.4, "HIERBAS"), (2.2, "UNA ORACIÓN"), (3.8, "...Y SUERTE"))):
            pop_text(ctx, s, 1350, 180 + i * 90, win(lt, t, t + 0.3) * (lt < 5.9), 60, GOLD if i == 3 else WHITE, 8, -3)
        stamp(ctx, "SIN ANTIBIÓTICOS", 1300, 200, win(lt, 5.9, 6.3), 84, RED, -6)
        pop_text(ctx, "EL MOMENTO MÁS PELIGROSO", 1250, 900, win(lt, 9.4, 9.8), 60, RED, 10, -3)
        hud(ctx, lt, "16:30", 0.3, 0.12, 5.9, 9.8)

    def sfx(self):
        return [(t, S.pop(), 0.35) for t in (0.5, 1.4, 2.2, 3.8)] + [(5.9, S.stamp_hit(), 0.8), (6.0, S.drone(5.0, 45), 0.5),
                                                                     (9.4, S.boom(0.8), 0.5)]


class M_Cerdo(Scene):
    """En la plaza hay un juicio. Y el acusado... es un cerdo."""
    t0, t1, trans = 54.8, 60.9, "glitch"
    B = Pose(x=420, ground=960, scale=1.7)

    def jager(self, lt):
        return pose("flipando" if lt > 4.9 else "senalar", self.B, expr="flipando" if lt > 4.9 else "sorprendido"), ()

    def bg(self, ctx, lt):
        V.plaza(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.gallows_stage(ctx, 1250, 900, 620)
        if lt > 4.9:
            V.pig(ctx, 1150, 780, 1.4 * back(win(lt, 4.9, 5.4)) + 0.01, lt, 1, 0, "triste")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "UN JUICIO", 1250, 160, win(lt, 1.6, 2.0) * (lt < 4.9), 90, GOLD, 12, -4)
        stamp(ctx, "EL ACUSADO", 1250, 180, win(lt, 4.9, 5.3), 90, RED, -6)
        hud(ctx, lt, "17:00", 0.12)

    def sfx(self):
        return [(1.6, S.stamp_hit(), 0.5), (4.9, S.boom(1.0), 0.7), (5.0, S.pop(180, 120, 0.3), 0.6)]


# =============================================================================
# BLOQUE 6 · EL JUICIO (60.8 s)
# =============================================================================
def court(ctx, lt, pig_clothes=0.0, pig_expr="triste", crowd=True):
    V.gallows_stage(ctx, 1250, 900, 620)
    j = Pose(x=1450, ground=780, scale=1.4, facing=-1, expr="enfadado")
    draw_extra(ctx, pose("explicar_uno", j, expr="enfadado"), "amo")
    V.pig(ctx, 1080, 780, 1.2, lt, 1, pig_clothes, pig_expr)
    if crowd:
        for k in range(6):
            p = Pose(x=700 + k * 210, ground=1060, scale=1.2, facing=1 if k < 3 else -1,
                     expr=("sorprendido", "feliz", "flipando")[k % 3])
            draw_extra(ctx, pose("senalar" if k % 2 else "jarras", p), ("harapos", "abuela", "jersey")[k % 3])


class J_Animales(Scene):
    """Se juzgaba a animales: con abogado, testigos y sentencia."""
    t0, t1, trans = 0.0, 6.9, "open"
    B = Pose(x=360, ground=960, scale=1.7)

    def jager(self, lt):
        return pose("explicar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.plaza(ctx, lt)

    def mid(self, ctx, lt, jp):
        court(ctx, lt, crowd=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ES BROMA", 1250, 150, win(lt, 0.0, 0.3) * (lt < 3.7), 90, GOLD, 12, -4)
        for i, (t, s) in enumerate(((3.7, "ABOGADO"), (4.6, "TESTIGOS"), (5.5, "SENTENCIA"))):
            pop_text(ctx, s, 950 + i * 320, 200, win(lt, t, t + 0.3), 56, WHITE, 8, -3)
        hud(ctx, lt, "17:00", 0.12)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5)] + [(t, S.stamp_hit(), 0.4) for t in (3.7, 4.6, 5.5)]


class J_Falaise(Scene):
    """Falaise, 1386: el cerdo detenido, juzgado, condenado... y vestido de persona para la ejecución."""
    t0, t1, trans = 6.9, 26.4, "whip"
    B = Pose(x=320, ground=960, scale=1.6)

    def jager(self, lt):
        if lt < 7.8:
            return pose("explicar", self.B, expr="triste"), ()
        if lt < 11.4:
            return pose("sorpresa", self.B, expr="sorprendido"), ()
        return pose("facepalm", self.B, expr="flipando"), ()

    def bg(self, ctx, lt):
        V.plaza(ctx, lt)

    def mid(self, ctx, lt, jp):
        court(ctx, lt, win(lt, 11.4, 16.4), "triste", crowd=lt > 16.0)
        if 7.8 < lt < 11.4:
            for k, s in enumerate(("DETENIDO", "JUZGADO", "CONDENADO")):
                u = win(lt, 7.8 + k * 1.1, 8.1 + k * 1.1)
                stamp(ctx, s, 1100, 420 - k * 0 + k * 0, u * (lt < 8.9 + k * 1.1 or k == 2), 70, RED, -6 + k * 4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "FALAISE (FRANCIA) · 1386", 1250, 140, win(lt, 0.2, 0.6) * (lt < 7.8), 66, GOLD, 10, -3)
        pop_text(ctx, "VESTIDO DE PERSONA", 1250, 140, win(lt, 11.5, 11.9), 72, GOLD, 10, -3)
        pop_text(ctx, "CHAQUETA", 1350, 300, win(lt, 16.4, 16.7), 56, WHITE, 8, -3)
        pop_text(ctx, "PANTALONES", 1350, 380, win(lt, 17.4, 17.7), 56, WHITE, 8, -3)
        hud(ctx, lt, "17:15", 0.12)

    def sfx(self):
        return [(0.2, S.pop(), 0.4)] + [(7.8 + k * 1.1, S.stamp_hit(), 0.6) for k in range(3)] + \
            [(11.5, S.whoosh(0.6), 0.4), (16.4, S.pop(), 0.4), (17.4, S.pop(), 0.4)]


class J_Insectos(Scene):
    """Juicios contra toros, ratas y saltamontes. A los insectos no los podían arrestar: los excomulgaban."""
    t0, t1, trans = 26.4, 40.1, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 6.8 else "encogerse" if lt < 12.3 else "flipando", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt, castle=False)

    def mid(self, ctx, lt, jp):
        for k in range(30):
            V.wheat(ctx, 760 + k * 34, 930, 130, lt, 1.0 if (k * 37) % 10 < 10 * win(lt, 2.0, 7.0) else 0.0)
        for k in range(18):                                    # saltamontes y ratas
            u = (lt * 0.7 + k / 18) % 1
            x = 760 + (k * 97) % 1000 + 40 * math.sin(lt * 3 + k)
            y = 860 - 80 * abs(math.sin(lt * 4 + k)) if k % 2 else 905
            col = (0.45, 0.7, 0.25) if k % 2 else (0.45, 0.42, 0.40)
            V._ell(ctx, x, y, 16 if k % 2 else 22, 7 if k % 2 else 12); ctx.set_source_rgb(*col); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
        if lt > 9.0:
            p = Pose(x=lerp(2100, 1600, ease_out(win(lt, 9.0, 10.0))), ground=900, scale=1.8, facing=-1, expr="enfadado")
            draw_extra(ctx, pose("senalar_izq" if lt > 12.3 else "stop", p, expr="enfadado"), "nicolas")

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((0.2, "CERDOS"), (1.4, "TOROS"), (2.6, "RATAS"), (4.2, "SALTAMONTES"))):
            pop_text(ctx, s, 1250, 140 + i * 80, win(lt, t, t + 0.3) * (lt < 6.8), 58, WHITE, 8, -3)
        pop_text(ctx, "NO SE PUEDEN ARRESTAR", 1200, 160, win(lt, 6.9, 7.3) * (lt < 12.3), 66, GOLD, 10, -3)
        stamp(ctx, "EXCOMULGADOS", 1200, 200, win(lt, 12.3, 12.7), 100, RED, -6)
        hud(ctx, lt, "17:45", 0.12)

    def sfx(self):
        return [(t, S.pop(), 0.35) for t in (0.2, 1.4, 2.6, 4.2)] + [(9.0, S.whoosh(0.6, False), 0.5),
                                                                     (12.3, S.stamp_hit(), 0.9), (12.3, S.boom(0.9), 0.5)]


class J_Ordalia(Scene):
    """¿Y si el acusado eras tú? Ordalía: hierro al rojo, mano vendada; si cura, inocente; si se infecta, culpable."""
    t0, t1, trans = 40.1, 54.6, "flash"
    B = Pose(x=760, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.0:
            return pose("senalarse", self.B, expr="asustado"), ()
        p = self.B.copy(expr="gritando" if lt < 8 else "nervioso")
        return reach(p, "r", (1000, 560)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.4)

    def mid(self, ctx, lt, jp):
        if lt < 5.0:
            V.hot_iron(ctx, 1250, 760, 1.6, 1.0, lt)
            P.fire(ctx, 1250, 900, 260, 160, lt, 1.0, 2)

    def front(self, ctx, lt, jp):
        if lt >= 5.0:
            jj = world_joints(jp)
            x, y = jj["hand_r"]
            if lt < 7.0:
                V.hot_iron(ctx, x + 40, y, 1.0, 1.0, lt)
            else:
                rounded(ctx, x - 34, y - 34, 68, 68, 20); ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ORDALÍA", 1300, 160, win(lt, 0.4, 0.8) * (lt < 5.0), 110, GOLD, 12, -4)
        pop_text(ctx, "«JUICIO DE DIOS»", 1300, 280, win(lt, 3.5, 3.9) * (lt < 5.0), 66, WHITE, 10, -3)
        if lt > 8.5:
            for k in range(3):
                u = win(lt, 8.5 + k * 0.4, 8.9 + k * 0.4)
                text_center(ctx, f"DÍA {k + 1}", 1250 + k * 200, 300, 44, WHITE, "Inter Display", outline=6, alpha=u)
        if lt > 10.0:
            check(ctx, 1300, 600, 1.6, win(lt, 10.0, 10.4), True)
            text_center(ctx, "CURA → INOCENTE", 1300, 720, 44, GREEN, "Inter Display", outline=6, alpha=win(lt, 10.0, 10.4))
        if lt > 12.5:
            check(ctx, 1650, 600, 1.6, win(lt, 12.5, 12.9), False)
            text_center(ctx, "INFECTA → CULPABLE", 1650, 820, 44, RED, "Inter Display", outline=6, alpha=win(lt, 12.5, 12.9))
        hud(ctx, lt, "18:00", 0.12)

    def sfx(self):
        return [(0.4, S.boom(0.7), 0.5), (5.0, S.whoosh(0.3), 0.4), (5.2, S.pop(900, 300, 0.3), 0.6)] + \
            [(8.5 + k * 0.4, S.tick(), 0.4) for k in range(3)] + [(10.0, S.coins(2), 0.4), (12.5, S.stamp_hit(), 0.8)]


class J_Banquete(Scene):
    """Necesitas una comida de verdad. Y esta noche el señor da un banquete."""
    t0, t1, trans = 54.6, 60.8, "whip"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("enamorado" if lt > 3.2 else "jarras", self.B, expr="enamorado" if lt > 3.2 else "hablando"), ()

    def bg(self, ctx, lt):
        V.salon_castillo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.table_long(ctx, 900, 1800, 720)
        V.swan(ctx, 1150, 720, 1.0)
        V.peacock(ctx, 1550, 720, 0.8, lt, 1.0, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "BANQUETE", 1350, 220, win(lt, 3.2, 3.6), 110, GOLD, 12, -4)
        hud(ctx, lt, "19:00", 0.15)

    def sfx(self):
        return [(0.3, S.whoosh(0.5), 0.4), (3.2, S.coins(5), 0.5), (3.3, S.boom(0.6), 0.4)]


# =============================================================================
# BLOQUE 7 · LA CENA (65.5 s)
# =============================================================================
class C_Potaje(Scene):
    """Cena de campesino: potaje. Todos los días. Del caldero que nunca se vacía del todo."""
    t0, t1, trans = 0.0, 12.3, "open"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        p = self.B.copy(expr="aburrido")
        jj = world_joints(p)
        k = abs(math.sin(lt * 1.6))
        return reach(p, "r", (lerp(900, jj["head"][0] + 40, k), lerp(720, jj["head"][1] + 40, k))), ARM_R

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.4, 0.2, fire_x=1600)

    def mid(self, ctx, lt, jp):
        P.cauldron(ctx, 1050, 900, lt, 1.2)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        P.spoon(ctx, jj["hand_r"][0], jj["hand_r"][1], -40, 1.2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "POTAJE", 1350, 180, win(lt, 0.2, 0.6), 110, GOLD, 12, -4)
        n = int(min(365, lerp(1, 365, win(lt, 7.9, 11.0))))
        if lt > 7.9:
            text_center(ctx, f"DÍA {n}", 1400, 360, 80, WHITE, "Inter Display", outline=10)
        hud(ctx, lt, "19:00", 0.15)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (7.9, S.riser(3.0), 0.3)] + [(k * 1.96, S.clink(1200, 0.15), 0.2) for k in range(6)]


class C_Castillo(Scene):
    """En el castillo: cisne, garza y pavo real... cocinado y vuelto a vestir con sus plumas."""
    t0, t1, trans = 12.3, 31.9, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 8.0:
            return pose("flipando", self.B, expr="enamorado"), ()
        return pose("explicar" if lt < 15.5 else "facepalm", self.B, expr="sorprendido" if lt < 15.5 else "asco"), ()

    def bg(self, ctx, lt):
        V.salon_castillo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.table_long(ctx, 760, 1840, 720)
        V.swan(ctx, 920, 720, 0.9)
        V.goose(ctx, 1150, 720, 0.8, lt)
        cooked = win(lt, 8.0, 9.5)
        feathers = 1.0 - win(lt, 8.0, 8.8) + win(lt, 10.5, 13.0) if lt > 8.0 else 1.0
        V.peacock(ctx, 1500, 720, 0.9, lt, cooked, max(0.0, min(1.0, feathers)))
        p = Pose(x=1760, ground=900, scale=1.5, facing=-1, expr="feliz")
        draw_extra(ctx, laugh(p, lt) if lt > 13 else pose("jarras", p), "amo")

    def ui(self, ctx, lt, jp):
        for i, (t, s) in enumerate(((2.4, "CISNE"), (4.0, "GARZA"), (5.6, "PAVO REAL"))):
            pop_text(ctx, s, 1100 + i * 280, 300, win(lt, t, t + 0.3) * (lt < 8.0), 56, GOLD, 8, -3)
        pop_text(ctx, "COCINADO...", 1300, 160, win(lt, 8.2, 8.6) * (lt < 10.5), 76, WHITE, 10, -3)
        pop_text(ctx, "...Y VUELTO A VESTIR", 1300, 160, win(lt, 10.5, 10.9), 76, GOLD, 10, -3)
        hud(ctx, lt, "20:00", 0.15)

    def sfx(self):
        return [(t, S.pop(), 0.4) for t in (2.4, 4.0, 5.6)] + [(8.2, S.whoosh(0.5), 0.4), (10.5, S.coins(4), 0.4)]


class C_Ayuno(Scene):
    """Más de cien días al año de ayuno sin carne. Pero el pescado sí estaba permitido."""
    t0, t1, trans = 31.9, 42.5, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("triste" if lt < 6.7 else "encogerse", self.B, expr="triste" if lt < 6.7 else "picaro"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        n = int(lerp(0, 104, win(lt, 0.6, 5.5)))
        for k in range(120):                                   # calendario
            x, y = 820 + (k % 15) * 66, 200 + (k // 15) * 66
            rounded(ctx, x, y, 56, 56, 8); ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill()
            if k < n:
                ctx.move_to(x + 8, y + 8); ctx.line_to(x + 48, y + 48); ctx.move_to(x + 48, y + 8); ctx.line_to(x + 8, y + 48)
                ctx.set_source_rgb(*RED); ctx.set_line_width(6); ctx.stroke()
        if lt > 8.2:                                            # pez permitido
            u = back(win(lt, 8.2, 8.7))
            ctx.save(); ctx.translate(1300, 820); ctx.scale(u, u)
            V._ell(ctx, 0, 0, 120, 50); ctx.set_source_rgb(0.45, 0.70, 0.85); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.move_to(-110, 0); ctx.line_to(-180, -50); ctx.line_to(-180, 50); ctx.close_path()
            ctx.set_source_rgb(0.45, 0.70, 0.85); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
            ctx.arc(70, -10, 9, 0, 2 * math.pi); ctx.fill(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "+100 DÍAS SIN CARNE", 1300, 120, win(lt, 0.6, 1.0), 76, RED, 10, -3)
        pop_text(ctx, "PESCADO: SÍ", 1300, 960, win(lt, 8.3, 8.7), 80, GREEN, 10, -3)
        hud(ctx, lt, "20:30", 0.15)

    def sfx(self):
        return [(0.6, S.riser(4.8), 0.3), (6.7, S.pop(), 0.4), (8.2, S.pop(500, 1300), 0.6)]


class C_Castor(Scene):
    """El castor vive en el agua... así que era pescado. Y un ganso que «nacía de los percebes», también."""
    t0, t1, trans = 42.5, 52.4, "zoom"
    B = Pose(x=380, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("senalar" if lt < 4.4 else "facepalm", self.B, expr="sorprendido" if lt < 4.4 else "riendo"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt, castle=False, fields=0.0)
        ctx.rectangle(0, 860, 1920, 220); ctx.set_source_rgb(0.35, 0.55, 0.65); ctx.fill()

    def mid(self, ctx, lt, jp):
        V.beaver(ctx, 1100, 880, 1.6, lt, win(lt, 1.6, 2.0))
        if lt > 4.4:
            V.goose(ctx, 1600, 880, 1.6 * back(win(lt, 4.4, 4.9)) + 0.01, lt, win(lt, 6.0, 7.0))

    def ui(self, ctx, lt, jp):
        stamp(ctx, "= PESCADO", 1100, 420, win(lt, 2.0, 2.4), 80, RED, -6)
        pop_text(ctx, "¿NACÍA DE PERCEBES?", 1500, 200, win(lt, 6.0, 6.4), 66, GOLD, 10, -3)
        stamp(ctx, "= PESCADO", 1600, 420, win(lt, 8.4, 8.8), 80, RED, 6)
        hud(ctx, lt, "20:45", 0.15)

    def sfx(self):
        return [(1.6, S.pop(600, 1200), 0.5), (2.0, S.stamp_hit(), 0.8), (4.4, S.pop(), 0.4), (8.4, S.stamp_hit(), 0.8)]


class C_Papa(Scene):
    """Tan popular en Cuaresma que un papa lo prohibió. Hecha la ley, hecha la trampa."""
    t0, t1, trans = 52.4, 60.8, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("encogerse" if lt > 4.4 else "explicar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.goose(ctx, 1150, 880, 1.6, lt, 1.0)
        from jager import v3
        v3.ban_sign(ctx, 1170, 780, 190, back(win(lt, 2.0, 2.5)))
        p = Pose(x=1650, ground=900, scale=1.9, facing=-1, expr="enfadado")
        draw_extra(ctx, pose("stop", p, expr="enfadado"), "nicolas")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL PAPA LO PROHIBIÓ", 1300, 160, win(lt, 2.0, 2.4) * (lt < 4.4), 70, WHITE, 10, -3)
        pop_text(ctx, "HECHA LA LEY...", 1300, 160, win(lt, 4.4, 4.8), 80, GOLD, 10, -3)
        pop_text(ctx, "...HECHA LA TRAMPA", 1300, 280, win(lt, 7.0, 7.4), 80, RED, 10, -3)
        hud(ctx, lt, "21:00", 0.15)

    def sfx(self):
        return [(2.0, S.stamp_hit(), 0.8), (4.4, S.pop(), 0.4), (7.0, S.boom(0.6), 0.5)]


class C_Campana(Scene):
    """El sol se pone. Suena una campana. Y ahora sí, ten cuidado."""
    t0, t1, trans = 60.8, 65.55, "whip"
    B = Pose(x=520, ground=880, scale=1.8)

    def jager(self, lt):
        return pose("miedo" if lt > 1.4 else "mirar_lejos", self.B, expr="asustado" if lt > 1.4 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)
        ctx.set_source_rgba(0.35, 0.10, 0.15, 0.3 + 0.4 * win(lt, 0, 3)); ctx.paint()

    def mid(self, ctx, lt, jp):
        V.bell(ctx, 1300, 320, 1.4, 0.5 * math.sin(lt * 6) * win(lt, 1.3, 1.6))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡DONG!", 1550, 480, win(lt, 1.4, 1.7), 100, GOLD, 12, 5)
        hud(ctx, lt, "21:30", 0.15)
        if lt > 4.3:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.3, 4.7)); ctx.paint()

    def sfx(self):
        return [(1.3, S.clink(400, 2.0), 0.9), (2.3, S.clink(400, 2.0), 0.7)]


# =============================================================================
# BLOQUE 8 · LA NOCHE (59.7 s)
# =============================================================================
class N_Toque(Scene):
    """Toque de queda: cubrir fuegos, a casa. Se cierran las puertas; de noche en la calle eras sospechoso."""
    t0, t1, trans = 0.0, 17.5, "open"
    TR = Trayecto([(11.0, 760), (13.0, 300)], "run")

    def jager(self, lt):
        B = Pose(x=760, ground=900, scale=1.7, expr="asustado")
        if lt < 10.6:
            return pose("explicar", B, expr="hablando"), ()
        if lt < 11.0:
            return pose("sorpresa", B, expr="asustado"), ()
        return self.TR.pose(lt, B.copy(facing=-1, expr="gritando")), ()

    def bg(self, ctx, lt):
        V.noche(ctx, lt, win(lt, 10.6, 12.0))

    def mid(self, ctx, lt, jp):
        V.bell(ctx, 1600, 330, 1.0, 0.5 * math.sin(lt * 5) * (lt < 4))
        for k in range(3):
            x = lerp(1100 + k * 160, 2200, ease(win(lt, 3.6 + k * 0.6, 6.5 + k * 0.6)))
            peasant(ctx, x, 900, lt, 1.2, 1, "nervioso")
        if lt > 13.5:
            g = Pose(x=1300, ground=900, scale=1.7, facing=-1, expr="enfadado")
            draw_extra(ctx, pose("senalar_izq", g, expr="enfadado"), "herrero")
            glow(ctx, 1200, 520, 200, (1, 0.8, 0.4), 0.3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOQUE DE QUEDA", 1150, 160, win(lt, 0.0, 0.4), 96, GOLD, 12, -4)
        pop_text(ctx, "CUBRE EL FUEGO", 1150, 280, win(lt, 5.0, 5.4) * (lt < 10.6), 64, WHITE, 8, -3)
        pop_text(ctx, "SE CIERRAN LAS PUERTAS", 1150, 280, win(lt, 10.6, 11.0) * (lt < 13.5), 64, WHITE, 8, -3)
        stamp(ctx, "SOSPECHOSO", 1250, 300, win(lt, 13.6, 14.0), 90, RED, -6)
        hud(ctx, lt, "22:00", 0.15)

    def sfx(self):
        return [(0.0, S.clink(400, 2.0), 0.8), (1.5, S.clink(400, 2.0), 0.6), (10.6, S.drone(1.5, 50), 0.5),
                (12.0, S.boom(0.6), 0.6), (13.6, S.stamp_hit(), 0.8)]


class N_Oscura(Scene):
    """La noche era oscura de verdad: sin farolas, solo velas caras. A la cama pronto. Muy pronto."""
    t0, t1, trans = 17.5, 29.6, "whip"
    B = Pose(x=700, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 8.4:
            p = self.B.copy(expr="nervioso")
            return reach(p, "r", (900, 600)), ARM_R
        return pose("bostezar", self.B, expr="bostezo"), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.92, 0.0, fire_x=2400)

    def mid(self, ctx, lt, jp):
        V.straw_bed(ctx, 1350, 900, 520, 70)

    def front(self, ctx, lt, jp):
        if lt < 8.4:
            jj = world_joints(jp)
            V.candle(ctx, jj["hand_r"][0], jj["hand_r"][1], 0.9, lt, True)
        else:
            V.candle(ctx, 1050, 900, 0.9, lt, lt < 10.5)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN FAROLAS", 1350, 160, win(lt, 3.0, 3.4) * (lt < 6.0), 76, WHITE, 10, -3)
        P.price_tag(ctx, 1450, 340, win(lt, 6.0, 6.4) * (lt < 8.4), "VELAS CARAS", "cera de abeja")
        pop_text(ctx, "A LA CAMA", 1350, 160, win(lt, 8.4, 8.8), 90, GOLD, 12, -3)
        pop_text(ctx, "MUY PRONTO", 1350, 280, win(lt, 10.8, 11.1), 70, WHITE, 10, 4)
        hud(ctx, lt, "21:00", 0.15)

    def sfx(self):
        return [(3.0, S.pop(), 0.4), (6.0, S.coins(3), 0.4), (8.4, S.pop(200, 400, 0.15), 0.4), (10.5, S.whoosh(0.3), 0.4)]


class N_DosSuenos(Scene):
    """Mucha gente dormía en dos turnos: primer sueño, despertar a medianoche (rezar, charlar, atizar el fuego), segundo sueño."""
    t0, t1, trans = 29.6, 48.4, "zoom"
    B = Pose(x=760, ground=900, scale=1.8)

    def jager(self, lt):
        if 9.8 < lt < 14.7:
            return pose("explicar" if lt < 12.5 else "agachado", self.B, expr="hablando"), ()
        return pose("dormido", self.B.copy(x=760), expr="dormido"), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.85 - 0.25 * (9.8 < lt < 14.7), 0.0, fire_x=1200)

    def mid(self, ctx, lt, jp):
        V.straw_bed(ctx, 400, 900, 520, 60)
        for k in range(3):
            V.sleeper(ctx, 280 + k * 140, 850, 0.9, lt + k)
        if 9.8 < lt < 14.7:
            peasant(ctx, 1500, 900, lt, 1.5, -1, "feliz", "explicar")

    def ui(self, ctx, lt, jp):
        u1 = win(lt, 2.0, 9.6)
        u2 = win(lt, 14.8, 18.5)
        rounded(ctx, 700, 940, 1000, 60, 20); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
        rounded(ctx, 710, 950, 420 * u1 + 1, 40, 14); ctx.set_source_rgb(0.4, 0.5, 0.9); ctx.fill()
        rounded(ctx, 1250, 950, 440 * u2 + 1, 40, 14); ctx.set_source_rgb(0.5, 0.4, 0.9); ctx.fill()
        text_center(ctx, "1.er SUEÑO", 920, 920, 36, WHITE, "Inter Display", outline=6, alpha=win(lt, 2.0, 2.4))
        text_center(ctx, "MEDIANOCHE", 1190, 920, 30, GOLD, "Inter Display", outline=6, alpha=win(lt, 9.8, 10.2))
        text_center(ctx, "2.º SUEÑO", 1470, 920, 36, WHITE, "Inter Display", outline=6, alpha=win(lt, 14.8, 15.2))
        pop_text(ctx, "DOS TURNOS", 1300, 180, win(lt, 5.9, 6.3) * (lt < 9.8), 90, GOLD, 12, -4)
        for i, (t, s) in enumerate(((10.0, "REZAR"), (11.0, "CHARLAR"), (12.6, "ATIZAR EL FUEGO"))):
            pop_text(ctx, s, 1250, 180 + i * 80, win(lt, t, t + 0.3) * (lt < 14.7), 56, WHITE, 8, -3)
        hud(ctx, lt, "00:00" if 9.8 < lt < 14.7 else ("22:30" if lt < 9.8 else "03:00"), 0.15)

    def sfx(self):
        return [(5.9, S.pop(), 0.4), (9.8, S.clink(600, 1.0), 0.4)] + [(t, S.pop(), 0.35) for t in (10.0, 11.0, 12.6)]


class N_Insomnio(Scene):
    """Si te despiertas a las 3 sin motivo... a lo mejor no es insomnio. Es tu lado medieval."""
    t0, t1, trans = 48.4, 56.8, "whip"
    B = Pose(x=760, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 5.9 else "chulo", self.B, expr="pensativo" if lt < 5.9 else "guino"), ()

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 1.0)

    def mid(self, ctx, lt, jp):
        if lt > 5.9:
            u = back(win(lt, 5.9, 6.3))
            ctx.save(); ctx.translate(jp.x, 280); ctx.scale(u, u)
            ctx.move_to(-60, 0); ctx.line_to(-60, -50); ctx.line_to(-30, -20); ctx.line_to(0, -60); ctx.line_to(30, -20)
            ctx.line_to(60, -50); ctx.line_to(60, 0); ctx.close_path(); ctx.set_source_rgb(*GOLD); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke(); ctx.restore()

    def ui(self, ctx, lt, jp):
        text_center(ctx, "03:00", 1350, 420, 200, (0.4, 1.0, 0.5), "Inter Display", outline=10, alpha=win(lt, 0.2, 0.6))
        pop_text(ctx, "¿INSOMNIO?", 1350, 640, win(lt, 3.4, 3.8) * (lt < 5.9), 80, WHITE, 10, -3)
        pop_text(ctx, "TU LADO MEDIEVAL", 1350, 640, win(lt, 6.0, 6.4), 80, GOLD, 12, -3)
        hud(ctx, lt, "03:00", 0.15)

    def sfx(self):
        return [(0.2, S.tick(), 0.5), (3.4, S.pop(), 0.4), (6.0, S.coins(3), 0.4)]


class N_Veredicto(Scene):
    """Y ahora, el veredicto. ¿Has sobrevivido?"""
    t0, t1, trans = 56.8, 59.75, "flash"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("pensando", self.B, expr="nervioso"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL VEREDICTO", 1300, 380, win(lt, 0.0, 0.4), 110, GOLD, 12, -4)
        hud(ctx, lt, "05:00", 0.15)
        if lt > 2.6:
            ctx.set_source_rgba(0, 0, 0, win(lt, 2.6, 2.95)); ctx.paint()

    def sfx(self):
        return [(0.0, S.boom(1.0), 0.7), (1.8, S.riser(1.0), 0.4)]


# =============================================================================
# VEREDICTO (48.8 s)
# =============================================================================
class V_Cuentas(Scene):
    """Hagamos cuentas: vaca, pan con arena, trabajo gratis, barbero, cerdo vestido... pero sigues vivo."""
    t0, t1, trans = 0.0, 12.2, "open"
    B = Pose(x=420, ground=900, scale=1.8)
    ITEMS = ("DORMIR CON UNA VACA", "PAN CON ARENA", "TRABAJO GRATIS", "CURADO POR UN BARBERO", "UN CERDO VESTIDO")

    def jager(self, lt):
        return pose("contar" if lt < 10.7 else "celebrar", self.B, expr="hablando" if lt < 10.7 else "estrella"), ()

    def bg(self, ctx, lt):
        F.medieval(ctx, lt)

    def mid(self, ctx, lt, jp):
        for i, s in enumerate(self.ITEMS):
            u = win(lt, 1.3 + i * 1.7, 1.7 + i * 1.7)
            if u <= 0:
                continue
            y = 220 + i * 120
            check(ctx, 900, y, 0.9, u)
            text_center(ctx, s, 1300, y + 18, 50, WHITE, "Inter Display", outline=6, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIGUES VIVO", 1300, 920, win(lt, 10.7, 11.1), 100, GREEN, 12, -4)
        hud(ctx, lt, "05:00", 0.15, 0.35, 10.7, 11.5)

    def sfx(self):
        return [(1.3 + i * 1.7, S.pop(700 + i * 80, 1400), 0.5) for i in range(5)] + [(10.7, S.coins(6), 0.5)]


class V_Mito(Scene):
    """Último mito: «todos morían a los 30». La media era baja por la mortalidad infantil; superada la infancia, 50, 60 o más."""
    t0, t1, trans = 12.2, 29.0, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 10 else "pulgar_arriba", self.B, expr="hablando" if lt < 10 else "sonrisa"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt > 4.8:                                            # gráfico de barras
            bars = ((0.85, "0-5", RED), (0.18, "15-30", (0.6, 0.6, 0.65)), (0.25, "30-50", (0.6, 0.6, 0.65)),
                    (0.45, "50-70", GREEN), (0.15, "70+", GREEN))
            for i, (h, lab, col) in enumerate(bars):
                u = win(lt, 4.8 + i * 0.3, 6.0 + i * 0.3) if i == 0 else win(lt, 10.1 + i * 0.4, 11.3 + i * 0.4)
                hh = 480 * h * ease_out(u)
                x = 900 + i * 190
                rounded(ctx, x, 860 - hh, 140, hh + 1, 10); ctx.set_source_rgb(*col); ctx.fill()
                text_center(ctx, lab, x + 70, 910, 36, WHITE, "Inter Display", outline=5)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MITO Nº 3", 1300, 130, win(lt, 0.0, 0.3), 86, GOLD, 12, -4)
        pop_text(ctx, "«MORÍAN A LOS 30»", 1300, 240, win(lt, 1.8, 2.2) * (lt < 4.8), 70, WHITE, 10, -3)
        stamp(ctx, "FALSO", 1300, 250, win(lt, 4.8, 5.2) * (lt < 6.4), 110, RED, -7)
        pop_text(ctx, "MUCHOS NIÑOS MORÍAN", 1300, 240, win(lt, 6.4, 6.8) * (lt < 10.1), 60, RED, 8, -3)
        pop_text(ctx, "SI SUPERABAS LA INFANCIA...", 1300, 240, win(lt, 10.1, 10.5), 60, GREEN, 8, -3)
        hud(ctx, lt, "05:00", 0.35)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (4.8, S.stamp_hit(), 0.9), (6.4, S.pop(), 0.4), (10.1, S.riser(2.0), 0.4)]


class V_Sobrevives(Scene):
    """Probablemente sobrevivirías. Lo que no sé es si querrías repetir."""
    t0, t1, trans = 29.0, 33.6, "flash"
    B = Pose(x=760, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("celebrar" if lt < 1.8 else "encogerse", self.B, expr="estrella" if lt < 1.8 else "picaro"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "SOBREVIVES", 1350, 260, win(lt, 0.2, 0.6), 110, (0.2, 0.7, 0.35), -6)
        pop_text(ctx, "¿REPETIRÍAS?", 1350, 450, win(lt, 1.8, 2.2), 80, WHITE, 10, 4)
        hud(ctx, lt, "05:00", 0.35)

    def sfx(self):
        return [(0.2, S.stamp_hit(), 0.8), (0.3, S.coins(6), 0.4), (1.8, S.pop(), 0.4)]


class V_CTA(Scene):
    """Like (más barato que un diezmo), suscríbete (no se trabaja gratis), y ¿a qué época viaja Jager después?"""
    t0, t1, trans = 33.6, 46.5, "whip"
    B = Pose(x=480, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 3.4:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.4, 1.0))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 7.1:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 3.6, 4.2))), 560)).copy(hand_r="dedo"), ARM_R
        return pose("pensando", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=1, show_meter=False)

    def mid(self, ctx, lt, jp):
        if lt < 3.4:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 7.1:
            P.sub_button(ctx, 1280, 560, win(lt, 3.4, 3.7), win(lt, 4.1, 4.3))
        else:
            opts = ("ANTIGUA ROMA", "VIKINGOS", "PIRATAS", "TITANIC")
            for i, s in enumerate(opts):
                u = back(win(lt, 8.6 + i * 0.5, 9.0 + i * 0.5))
                if u <= 0:
                    continue
                x, y = 1050 + (i % 2) * 460, 400 + (i // 2) * 200
                ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
                rounded(ctx, -200, -60, 400, 120, 24); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 16, 44, INK, "Inter Display", outline=0)
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÁS BARATO QUE UN DIEZMO", 1200, 300, win(lt, 1.2, 1.6) * (lt < 3.4), 56, GOLD, 8, -3)
        pop_text(ctx, "SIN TRABAJAR GRATIS", 1280, 340, win(lt, 4.6, 5.0) * (lt < 7.1), 56, GOLD, 8, -3)
        pop_text(ctx, "¿A QUÉ ÉPOCA VIAJO?", 1280, 190, win(lt, 7.2, 7.6), 76, WHITE, 10, -3)
        hud(ctx, lt, "05:00", 0.35)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (3.4, S.pop(), 0.4), (4.2, S.pop(900, 1600), 0.6)] + \
            [(8.6 + i * 0.5, S.pop(500 + i * 100, 1200), 0.4) for i in range(4)]


class V_Bano(Scene):
    """Yo soy Jager... y mañana, si eso, me baño."""
    t0, t1, trans = 46.5, 48.85, "whip"
    B = Pose(x=760, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("saludo" if lt < 0.9 else "chulo", self.B, expr="guino"), ()

    def bg(self, ctx, lt):
        V.banos(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.tub(ctx, 1350, 900, 1.2, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "JAGER", 1350, 200, win(lt, 0.0, 0.3), 110, GOLD, 12, -4)
        pop_text(ctx, "MAÑANA... SI ESO", 1350, 340, win(lt, 0.9, 1.2), 70, WHITE, 10, 4)
        if lt > 1.9:
            ctx.set_source_rgba(0, 0, 0, win(lt, 1.9, 2.3)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (0.9, S.whoosh(0.3), 0.4), (1.9, S.boom(0.8), 0.5)]


BLOQUES = {
    "b05": ("salida/voz4/b05.mp3", "salida/v4_b05.mp4", [M_Barbero(), M_Humores(), M_Sangria(), M_Orina(), M_Pie(), M_Cerdo()]),
    "b06": ("salida/voz4/b06.mp3", "salida/v4_b06.mp4", [J_Animales(), J_Falaise(), J_Insectos(), J_Ordalia(), J_Banquete()]),
    "b07": ("salida/voz4/b07.mp3", "salida/v4_b07.mp4", [C_Potaje(), C_Castillo(), C_Ayuno(), C_Castor(), C_Papa(), C_Campana()]),
    "b08": ("salida/voz4/b08.mp3", "salida/v4_b08.mp4", [N_Toque(), N_Oscura(), N_DosSuenos(), N_Insomnio(), N_Veredicto()]),
    "b99": ("salida/voz4/b99_veredicto.mp3", "salida/v4_b99.mp4", [V_Cuentas(), V_Mito(), V_Sobrevives(), V_CTA(), V_Bano()]),
}

if __name__ == "__main__":
    main(BLOQUES)
