"""Vídeo 4 · ¿Sobrevivirías un día en la Edad Media? · Gancho + bloques 1 a 4.

Uso: python3 tools/v4_parte1.py gancho|b01|b02|b03|b04 [--stills t1,t2 out.png]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v4_comun import ARM_L, ARM_R, ARMS, S, Scene, check, flies, hop, hud, main, peasant, stink  # noqa: E402
from jager import Pose, Trayecto, pose, reach, run, world_joints  # noqa: E402
from jager import props as P  # noqa: E402
from jager import v4 as V  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, shake_offset,  # noqa: E402
                      stamp, text_center, vignette, win, coins_arc)

WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
GREEN = (0.4, 0.95, 0.5)


def family_bed(ctx, lt, x=560, ground=900):
    V.straw_bed(ctx, x, ground, 760, 70)
    for k, (dx, col) in enumerate(((-260, (0.55, 0.45, 0.35)), (-120, (0.45, 0.40, 0.55)), (30, (0.50, 0.55, 0.35)),
                                   (170, (0.60, 0.40, 0.30)))):
        V.sleeper(ctx, x + dx + 60, ground - 50, 0.9, lt + k, col)


# =============================================================================
# GANCHO (32.0 s)
# =============================================================================
class G_Despierta(Scene):
    """Abres los ojos: paja, tu abuela, cuatro hermanos... y una vaca. Pulgas. Muchas."""
    t0, t1, trans = 0.0, 11.2, "open"
    B = Pose(x=1000, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 1.1:
            return pose("agachado", self.B, expr="dormido"), ()
        if lt < 7.4:
            return pose("bostezar" if lt < 3.0 else "explicar", self.B, expr="bostezo" if lt < 3.0 else "sorprendido"), ()
        return pose("rascarse", self.B, expr="nervioso").copy(hip_lift=abs(math.sin(lt * 9)) * 10 * (lt > 9.2)), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.55 - 0.25 * win(lt, 0.5, 2.0), 0.5)

    def mid(self, ctx, lt, jp):
        family_bed(ctx, lt, 480)
        V.cow(ctx, 1620, 900, 1.0, lt, -1, True, sleep=lt < 6.0)
        if lt > 7.4:
            V.fleas(ctx, jp.x, 760, lt, int(lerp(4, 30, win(lt, 7.4, 10.5))), 120)

    def ui(self, ctx, lt, jp):
        for t, s, x in ((2.0, "TU ABUELA", 260), (3.4, "4 HERMANOS", 620), (6.1, "UNA VACA", 1600)):
            pop_text(ctx, s, x, 560 if x < 1000 else 520, win(lt, t, t + 0.3) * (lt < 7.4), 54, GOLD, 8, -3)
        pop_text(ctx, "PULGAS", 1000, 300, win(lt, 9.2, 9.5), 110, RED, 12, -4)
        pop_text(ctx, "MUCHAS", 1000, 420, win(lt, 10.1, 10.4), 80, WHITE, 10, 4)
        hud(ctx, lt, "05:00", 1.0)

    def sfx(self):
        return [(0.2, S.pop(200, 400, 0.1), 0.3), (6.1, S.pop(150, 100, 0.3), 0.5)] + \
            [(9.2 + k * 0.12, S.tick(), 0.2) for k in range(14)]


class G_Anyo(Scene):
    """Año 1300, una aldea de Europa. Te quedan 18 horas."""
    t0, t1, trans = 11.2, 17.3, "whip"
    B = Pose(x=820, ground=880, scale=1.8)

    def jager(self, lt):
        return pose("mirar_lejos", self.B, expr="sorprendido", look_x=1), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "AÑO 1300", 1250, 160, win(lt, 0.1, 0.5), 120, GOLD, 12, -4)
        pop_text(ctx, "UNA ALDEA DE EUROPA", 1250, 280, win(lt, 1.0, 1.4), 60, WHITE, 8, -3)
        secs = 18 * 3600 - int(lt * 997)
        txt = f"{secs // 3600:02d}:{secs % 3600 // 60:02d}:{secs % 60:02d}"
        text_center(ctx, txt, 1250, 980, 110, RED, "Inter Display", outline=12, alpha=win(lt, 3.6, 4.0))
        hud(ctx, lt, "05:00", 1.0)

    def sfx(self):
        return [(0.1, S.boom(0.8), 0.6), (1.0, S.pop(), 0.4)] + [(3.6 + k * 0.5, S.tick(), 0.4) for k in range(5)]


class G_Lista(Scene):
    """Pan con piedras, trabajar gratis, ir al médico... y ver juzgar a un cerdo."""
    t0, t1, trans = 17.3, 26.5, "zoom"
    B = Pose(x=330, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 6.6 else "flipando", self.B, expr="hablando" if lt < 6.6 else "flipando"), ()

    def bg(self, ctx, lt):
        V.salon_castillo(ctx, lt)

    def mid(self, ctx, lt, jp):
        items = ((0.2, "PAN CON PIEDRAS"), (2.0, "TRABAJO GRATIS"), (4.2, "EL MÉDICO"), (6.6, "JUICIO A UN CERDO"))
        for k, (t, s) in enumerate(items):
            u = back(win(lt, t, t + 0.4))
            if u <= 0:
                continue
            x, y = 900 + (k % 2) * 560, 330 + (k // 2) * 380
            ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
            ctx.rectangle(-230, -150, 460, 300); ctx.set_source_rgb(0.95, 0.88, 0.70); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            if k == 0:
                V.bread(ctx, 0, -20, 1.6, 1.0, True)
            elif k == 1:
                V.contract(ctx, 0, -20, 0.3, 1.0)
            elif k == 2:
                V.flask(ctx, 0, 0, 0.9, lt)
            else:
                V.pig(ctx, -20, 60, 0.9, lt, 1, 1.0)
                P.gavel(ctx, 130, -60, -30, 0.8)
            ctx.restore()
            text_center(ctx, s, x, y + 140, 40, WHITE, "Inter Display", outline=6, alpha=min(1, u))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "05:00", 1.0)

    def sfx(self):
        return [(t, S.pop(400 + k * 100, 1100), 0.5) for k, t in enumerate((0.2, 2.0, 4.2, 6.6))] + [(6.6, S.stamp_hit(), 0.5)]


class G_Titulo(Scene):
    """¿Sobrevivirías un día en la Edad Media? Vamos a comprobarlo."""
    t0, t1, trans = 26.5, 32.05, "flash"
    B = Pose(x=520, ground=880, scale=1.9)

    def jager(self, lt):
        return pose("pensando" if lt < 1.8 else "chulo", self.B, expr="pensativo" if lt < 1.8 else "chulo"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)
        ctx.set_source_rgba(0.6, 0.25, 0.1, 0.3); ctx.paint()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS", 1250, 240, win(lt, 1.8, 2.2), 100, WHITE, 12, -4)
        pop_text(ctx, "UN DÍA EN LA", 1250, 360, win(lt, 2.2, 2.6), 80, WHITE, 10, -4)
        pop_text(ctx, "EDAD MEDIA?", 1250, 490, win(lt, 2.6, 3.0), 120, GOLD, 14, -4)
        hud(ctx, lt, "05:00", 1.0)
        if lt > 5.2:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.2, 5.55)); ctx.paint()

    def sfx(self):
        return [(1.8, S.boom(0.8), 0.6), (2.2, S.pop(), 0.4), (2.6, S.boom(1.0), 0.7)]


# =============================================================================
# BLOQUE 1 · EL DESPERTAR (47.6 s)
# =============================================================================
class D_Gallo(Scene):
    """Las 5 de la mañana. No hay botón de posponer: te despierta el gallo, el hambre o el pie de tu hermano."""
    t0, t1, trans = 0.0, 10.7, "open"
    B = Pose(x=980, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 5.9:
            return pose("bostezar", self.B, expr="bostezo"), ()
        if lt < 8.8:
            return pose("sorpresa", self.B, expr="sorprendido").copy(hip_lift=hop(lt, 5.9, 60)), ()
        return pose("miedo", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.5, 0.5)

    def mid(self, ctx, lt, jp):
        family_bed(ctx, lt, 480)
        V.rooster(ctx, 1450, 900, 1.3, lt, win(lt, 5.9, 6.2) * (lt < 7.5))
        if lt > 8.8:
            ctx.save(); ctx.translate(jp.x + 40, 520); ctx.rotate(-0.6)
            ctx.move_to(0, 0); ctx.line_to(80, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
            ctx.arc(95, 0, 18, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke(); ctx.restore()

    def ui(self, ctx, lt, jp):
        u = win(lt, 1.7, 2.1) * (lt < 5.9)
        if u > 0:
            ctx.save(); ctx.translate(1300, 320); ctx.scale(back(u), back(u))
            from jager.fx import rounded
            rounded(ctx, -200, -60, 400, 120, 40); ctx.set_source_rgb(0.2, 0.2, 0.22); ctx.fill()
            text_center(ctx, "POSPONER", 0, 18, 54, WHITE, "Inter Display", outline=0)
            ctx.move_to(-200, -60); ctx.line_to(200, 60); ctx.set_source_rgb(*RED); ctx.set_line_width(14); ctx.stroke()
            ctx.restore()
        pop_text(ctx, "¡KIKIRIKÍ!", 1450, 420, win(lt, 5.9, 6.2) * (lt < 7.6), 90, GOLD, 12, 5)
        pop_text(ctx, "EL PIE DE TU HERMANO", 1250, 220, win(lt, 8.8, 9.2), 66, WHITE, 10, -3)
        hud(ctx, lt, "05:00", 1.0)

    def sfx(self):
        return [(1.7, S.stamp_hit(), 0.5), (5.9, S.riser(0.6), 0.6), (6.0, S.pop(900, 1500, 0.3), 0.6), (8.8, S.pop(200, 120, 0.2), 0.5)]


class D_Casa(Scene):
    """Una sola habitación: barro, paja, suelo de tierra, fuego sin chimenea. Todo huele a humo... y tú."""
    t0, t1, trans = 10.7, 26.8, "whip"
    B = Pose(x=520, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 10.5:
            return pose("presentar", self.B, expr="hablando"), ()
        return pose("facepalm", self.B, expr="asco").copy(hip_lift=abs(math.sin(lt * 7)) * 6), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.1, 0.4 + 0.8 * win(lt, 7.5, 10.5))

    def mid(self, ctx, lt, jp):
        V.cow(ctx, 1620, 900, 1.0, lt, -1)
        if lt > 7.5:                                       # flecha al agujero del techo
            u = win(lt, 7.5, 8.0)
            ctx.move_to(1250, 560); ctx.line_to(1250, lerp(560, 120, u)); ctx.set_source_rgb(*GOLD); ctx.set_line_width(10)
            ctx.stroke()
        if lt > 12.5:
            stink(ctx, jp.x, 380, lt, 3, (0.55, 0.55, 0.55))

    def ui(self, ctx, lt, jp):
        for i, (t, s, x, y) in enumerate(((0.3, "1 HABITACIÓN", 1250, 180), (2.5, "BARRO Y PAJA", 1500, 300),
                                          (4.0, "SUELO DE TIERRA", 1300, 1000), (5.8, "SIN CHIMENEA", 1250, 420))):
            pop_text(ctx, s, x, y, win(lt, t, t + 0.3) * (lt < 10.5), 60, GOLD if i % 2 else WHITE, 8, -3)
        for i, s in enumerate(("TU ROPA", "TU PELO", "TU COMIDA")):
            pop_text(ctx, s, 1250, 200 + i * 90, win(lt, 12.5 + i * 0.75, 12.8 + i * 0.75), 60, WHITE, 8, -3)
        pop_text(ctx, "...Y TÚ", 1250, 500, win(lt, 15.1, 15.4), 100, RED, 12, -6)
        hud(ctx, lt, "05:15", 1.0, 0.95, 10.5, 11.0)

    def sfx(self):
        return [(t, S.pop(), 0.35) for t in (0.3, 2.5, 4.0, 5.8)] + [(7.5, S.whoosh(0.6), 0.4)] + \
            [(12.5 + i * 0.75, S.pop(700, 1100), 0.35) for i in range(3)] + [(15.1, S.stamp_hit(), 0.6)]


class D_Vaca(Scene):
    """¿Y la vaca? Dormía dentro: daba calor, y nadie te roba la vaca si duerme a dos metros de tu cara."""
    t0, t1, trans = 26.8, 39.8, "whip"

    def jager(self, lt):
        x = lerp(700, 1080, ease(win(lt, 8.0, 9.5)))
        B = Pose(x=x, ground=900, scale=1.8)
        if lt < 8.0:
            return pose("senalar", B, expr="sorprendido"), ()
        return pose("enamorado" if lt < 10.5 else "pulgar_arriba", B, expr="enamorado" if lt < 10.5 else "guino"), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.15, 0.3, fire_x=400)

    def mid(self, ctx, lt, jp):
        V.cow(ctx, 1450, 900, 1.15, lt, -1)
        if lt > 8.3:
            glow(ctx, 1300, 700, 360, (1, 0.6, 0.3), 0.25 * win(lt, 8.3, 9.0))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿Y LA VACA?", 1250, 200, win(lt, 0.0, 0.3) * (lt < 1.0), 100, GOLD, 12, -4)
        pop_text(ctx, "BAJO EL MISMO TECHO", 1150, 200, win(lt, 1.1, 1.5) * (lt < 8.3), 66, WHITE, 10, -3)
        pop_text(ctx, "CALEFACCIÓN", 1250, 200, win(lt, 8.3, 8.7) * (lt < 10.0), 80, (1, 0.6, 0.3), 10, -3)
        pop_text(ctx, "ALARMA ANTIRROBO", 1250, 200, win(lt, 10.0, 10.4), 76, GOLD, 10, -3)
        hud(ctx, lt, "05:30", 0.95)

    def sfx(self):
        return [(0.0, S.pop(150, 110, 0.4), 0.6), (8.3, S.whoosh(0.4), 0.4), (10.0, S.pop(), 0.5)]


class D_Reto(Scene):
    """Primer reto superado: has dormido. Mal, pero has dormido. Ahora a desayunar... cuidado con los dientes."""
    t0, t1, trans = 39.8, 47.6, "zoom"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.3:
            return pose("celebrar" if lt < 2.4 else "encogerse", self.B, expr="estrella" if lt < 2.4 else "picaro"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.05, 0.2)

    def mid(self, ctx, lt, jp):
        check(ctx, 1250, 450, 2.4, win(lt, 0.2, 0.6))
        if lt > 4.3:
            V.bread(ctx, 1250, 760, 2.0, 0)
            V.tooth(ctx, 1600, 520, 1.6 * back(win(lt, 6.0, 6.4)), 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "RETO 1 SUPERADO", 1250, 180, win(lt, 0.2, 0.6) * (lt < 4.3), 80, GREEN, 10, -3)
        pop_text(ctx, "MAL, PERO DORMIDO", 1250, 760, win(lt, 2.5, 2.9) * (lt < 4.3), 66, WHITE, 10, -3)
        pop_text(ctx, "CUIDADO CON LOS DIENTES", 1250, 180, win(lt, 6.0, 6.4), 66, RED, 10, -3)
        hud(ctx, lt, "05:45", 0.95)
        if lt > 7.4:
            ctx.set_source_rgba(0, 0, 0, win(lt, 7.4, 7.8)); ctx.paint()

    def sfx(self):
        return [(0.2, S.coins(4), 0.5), (0.3, S.pop(700, 1500), 0.5), (4.3, S.pop(), 0.4), (6.0, S.stamp_hit(), 0.5)]


# =============================================================================
# BLOQUE 2 · DESAYUNO (54.7 s)
# =============================================================================
def mesa_choza(ctx, x0=820, x1=1560, y=740):
    ctx.rectangle(x0, y, x1 - x0, 24); ctx.set_source_rgb(*V.WOOD); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for lx in (x0 + 30, x1 - 50):
        ctx.rectangle(lx, y + 24, 20, 900 - y - 24); ctx.set_source_rgb(0.42, 0.26, 0.14); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.stroke()


class B_Desayuno(Scene):
    """Pan negro y una jarra de cerveza... floja, casi como alimento."""
    t0, t1, trans = 0.0, 12.7, "open"
    B = Pose(x=640, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.0:
            return pose("presentar", self.B, expr="feliz"), ()
        p = self.B.copy(expr="feliz" if lt < 8 else "sonrisa")
        jj = world_joints(p)
        k = abs(math.sin((lt - 4.0) * 1.2))
        return reach(p, "r", (lerp(900, jj["head"][0] + 40, k), lerp(700, jj["head"][1] + 40, k))), ARM_R

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.0, 0.15, fire_x=300)
        mesa_choza(ctx)

    def mid(self, ctx, lt, jp):
        V.bread(ctx, 1200, 715, 1.3)
        if lt < 4.0:
            V.tankard(ctx, 1000, 700, 1.2)

    def front(self, ctx, lt, jp):
        if lt >= 4.0:
            jj = world_joints(jp)
            k = abs(math.sin((lt - 4.0) * 1.2))
            V.tankard(ctx, jj["hand_r"][0] + 10, jj["hand_r"][1], 1.1, -60 * k)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DESAYUNO", 1250, 170, win(lt, 0.0, 0.3) * (lt < 4.2), 100, GOLD, 12, -4)
        pop_text(ctx, "¿CERVEZA?", 1250, 300, win(lt, 4.2, 4.5) * (lt < 5.7), 80, WHITE, 10, 4)
        pop_text(ctx, "FLOJITA", 1250, 170, win(lt, 5.7, 6.1), 90, GOLD, 12, -4)
        pop_text(ctx, "CASI COMO COMIDA", 1250, 290, win(lt, 8.2, 8.6), 64, WHITE, 10, -3)
        hud(ctx, lt, "06:00", 0.95)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.2, S.pop(500, 900), 0.5), (5.7, S.clink(2200), 0.4), (8.2, S.pop(), 0.4)]


class B_MitoAgua(Scene):
    """Mito: «nadie bebía agua». Falso. Bebían agua; la cerveza floja daba energía para 12 horas de campo."""
    t0, t1, trans = 12.7, 27.8, "glitch"
    B = Pose(x=520, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 5.9:
            return pose("explicar", self.B, expr="pensativo"), ()
        if lt < 8.6:
            p = self.B.copy(expr="feliz")
            jj = world_joints(p)
            return reach(p, "r", (jj["head"][0] + 50, jj["head"][1] + 40)), ARM_R
        return pose("biceps", self.B, expr="chulo"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt, castle=False)

    def mid(self, ctx, lt, jp):
        P.bucket(ctx, 1150, 900, 1.6)

    def front(self, ctx, lt, jp):
        if 5.9 <= lt < 8.6:
            jj = world_joints(jp)
            P.spoon(ctx, jj["hand_r"][0], jj["hand_r"][1], -30, 1.2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MITO Nº 1", 1250, 160, win(lt, 0.0, 0.3), 90, GOLD, 12, -4)
        pop_text(ctx, "«NADIE BEBÍA AGUA»", 1250, 290, win(lt, 1.7, 2.1) * (lt < 5.9), 70, WHITE, 10, -3)
        stamp(ctx, "FALSO", 1250, 300, win(lt, 5.9, 6.3), 130, RED, -7)
        if lt > 8.6:
            u = win(lt, 8.8, 12.0)
            from jager.fx import rounded
            rounded(ctx, 1000, 820, 520, 60, 20); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
            rounded(ctx, 1010, 830, 500 * u + 1, 40, 14); ctx.set_source_rgb(1, 0.8, 0.2); ctx.fill()
            text_center(ctx, "ENERGÍA PARA 12 H", 1260, 800, 44, GOLD, "Inter Display", outline=6)
        hud(ctx, lt, "06:15", 0.95)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (1.7, S.pop(), 0.4), (5.9, S.stamp_hit(), 0.9), (8.8, S.riser(3.0), 0.3)]


class B_Pan(Scene):
    """El pan: las piedras del molino se desgastaban dentro de la harina. Arenilla. Dientes limados como con lija."""
    t0, t1, trans = 27.8, 44.0, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        if lt < 6.0:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 9.7:
            p = self.B.copy(expr="asco")
            jj = world_joints(p)
            return reach(p, "r", (jj["head"][0] + 50, jj["head"][1] + 40)).copy(hand_r="bola"), ARM_R
        return pose("senalar", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.choza(ctx, lt, 0.1, 0.1, fire_x=760) if lt < 9.7 else V.salon_castillo(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 6.0:
            V.millstone(ctx, 1250, 520, 260, lt, 1.2)
            for k in range(30):                             # arenilla cayendo
                u = (lt * 0.9 + k / 30) % 1
                ctx.arc(1050 + (k * 47) % 400, 780 + 200 * u, 4, 0, 2 * math.pi)
                ctx.set_source_rgba(0.45, 0.45, 0.47, 1 - u); ctx.fill()
        elif lt < 9.7:
            pass
        else:
            V.tooth(ctx, 1200, 560, 3.0, win(lt, 12.5, 15.5))
            if lt > 12.5:                                    # lija frotando
                x = 1200 + 200 * math.sin(lt * 9)
                from jager.fx import rounded
                rounded(ctx, x - 110, 330, 220, 70, 10); ctx.set_source_rgb(0.85, 0.70, 0.45); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
                text_center(ctx, "LIJA", x, 380, 36, INK, "Inter Display", outline=0)

    def front(self, ctx, lt, jp):
        if 6.0 <= lt < 9.7:
            jj = world_joints(jp)
            V.bread(ctx, jj["hand_r"][0] + 30, jj["hand_r"][1], 1.0, 1.0, True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PIEDRAS DE MOLINO", 1250, 140, win(lt, 1.4, 1.8) * (lt < 6.0), 70, WHITE, 10, -3)
        pop_text(ctx, "ARENILLA", 1300, 200, win(lt, 6.1, 6.5) * (lt < 9.7), 100, RED, 12, -4)
        pop_text(ctx, "ESQUELETOS DE LA ÉPOCA", 1200, 140, win(lt, 9.8, 10.2) * (lt < 12.5), 64, WHITE, 10, -3)
        pop_text(ctx, "DIENTES LIMADOS", 1200, 140, win(lt, 12.6, 13.0), 76, GOLD, 10, -3)
        hud(ctx, lt, "06:30", 0.95, 0.9, 6.5, 7.0)

    def sfx(self):
        return [(0.3, S.drone(5.0, 70), 0.3), (6.1, S.stamp_hit(), 0.6), (6.4, S.glitch_sfx(0.3), 0.4)] + \
            [(12.6 + k * 0.35, S.whoosh(0.15), 0.25) for k in range(8)]


class B_Ortodoncia(Scene):
    """El pan no te alimentaba. Te hacía una ortodoncia."""
    t0, t1, trans = 44.0, 49.0, "zoom"
    B = Pose(x=760, ground=900, scale=2.1)

    def jager(self, lt):
        return pose("chulo" if lt < 3.2 else "doble_pulgar", self.B, expr="riendo" if lt > 3.2 else "picaro"), ()

    def bg(self, ctx, lt):
        V.salon_castillo(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.bread(ctx, 1350, 700, 2.6, 0.6, True)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "ORTODONCIA", 1300, 280, win(lt, 3.2, 3.6), 110, RED, -6, "gratis con cada bocado")
        hud(ctx, lt, "06:45", 0.9)

    def sfx(self):
        return [(3.2, S.stamp_hit(), 0.8), (3.5, S.pop(600, 1200), 0.4)]


class B_Jefe(Scene):
    """Sales de casa. Fuera te espera tu jefe. Que no te paga."""
    t0, t1, trans = 49.0, 54.75, "whip"
    TR = Trayecto([(0.2, 300), (2.2, 760)])

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.8, expr="feliz" if lt < 2.4 else "asustado")
        return self.TR.pose(lt, B), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)
        P.door(ctx, 260, 900, 1.0)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1350, ground=900, scale=1.9, facing=-1, expr="chulo")
        draw_extra(ctx, pose("brazos_cruzados", p, expr="chulo"), "amo")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TU JEFE", 1350, 260, win(lt, 2.4, 2.8), 90, GOLD, 12, -4)
        stamp(ctx, "0 MONEDAS", 1350, 160, win(lt, 4.6, 5.0), 80, RED, -6)
        hud(ctx, lt, "07:00", 0.9)

    def sfx(self):
        return [(2.4, S.boom(0.7), 0.6), (4.6, S.stamp_hit(), 0.8)]


# =============================================================================
# BLOQUE 3 · EL TRABAJO (50.7 s)
# =============================================================================
class W_Siervo(Scene):
    """Eres un siervo: varios días a la semana trabajas sus campos. Gratis. Si llueve, si estás cansado, si nace tu hijo."""
    t0, t1, trans = 0.0, 17.9, "open"
    B = Pose(x=700, ground=920, scale=1.8)

    def jager(self, lt):
        p = self.B.copy(expr="enfadado" if lt < 10 else "triste", torso=18 + 10 * math.sin(lt * 4))
        k = math.sin(lt * 4)
        return reach(p, "r", (880 + 60 * k, 820 + 40 * k)).copy(hand_r="puno"), ARM_R

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)
        if 10.5 < lt < 14:                                  # lluvia
            ctx.set_source_rgba(0.2, 0.25, 0.35, 0.35 * win(lt, 10.5, 11.0)); ctx.paint()

    def mid(self, ctx, lt, jp):
        for k in range(40):
            x = 820 + k * 26
            cut = 1.0 if x < 820 + (lt / 17.9) * 1100 else 0.0
            V.wheat(ctx, x, 940, 130, lt, cut)
        p = Pose(x=1650, ground=900, scale=1.7, facing=-1, expr="chulo")
        draw_extra(ctx, pose("senalar_izq", p, expr="chulo"), "amo")
        if 10.5 < lt < 14:
            for k in range(60):
                u = (lt * 2 + k / 60) % 1
                x = (k * 71) % 1920
                ctx.move_to(x, u * 1080); ctx.line_to(x - 8, u * 1080 + 30)
                ctx.set_source_rgba(0.7, 0.8, 1, 0.7); ctx.set_line_width(3); ctx.stroke()
        if lt > 13.5:                                        # sudor
            for k in range(3):
                u = (lt * 1.5 + k / 3) % 1
                ctx.arc(jp.x - 40 + k * 40, 420 + 80 * u, 7, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.8, 1, 1 - u); ctx.fill()

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        x, y, a = P.hand_frame(jj, "r")
        V.sickle(ctx, x, y, 1.1, a)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "SIERVO", 1250, 180, win(lt, 0.1, 0.5) * (lt < 5.3), 120, RED, -6)
        pop_text(ctx, "VARIOS DÍAS A LA SEMANA", 1150, 180, win(lt, 5.3, 5.7) * (lt < 9.4), 64, WHITE, 10, -3)
        pop_text(ctx, "GRATIS", 1150, 180, win(lt, 9.4, 9.7) * (lt < 10.5), 130, GOLD, 14, -5)
        for i, (t, s) in enumerate(((10.5, "SI LLUEVE"), (12.4, "SI ESTÁS CANSADO"), (14.0, "SI NACE TU HIJO"))):
            pop_text(ctx, s + ": TRABAJAS", 1150, 180 + i * 90, win(lt, t, t + 0.3), 54, WHITE, 8, -3)
        hud(ctx, lt, "08:00", 0.9, 0.8, 9.4, 14.0)

    def sfx(self):
        return [(0.1, S.stamp_hit(), 0.8), (9.4, S.boom(0.6), 0.5), (10.5, S.drone(3.4, 90), 0.3)] + \
            [(k * 1.57, S.whoosh(0.25), 0.25) for k in range(11)]


class W_Reparto(Scene):
    """Lo que cultivas: una parte para el señor, la décima para la Iglesia (diezmo)."""
    t0, t1, trans = 17.9, 25.4, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("contar" if lt < 5 else "llorar", self.B, expr="triste"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = Pose(x=1300, ground=900, scale=1.6, facing=-1, expr="feliz")
        draw_extra(ctx, pose("celebrar", p, expr="feliz"), "amo")
        q = Pose(x=1700, ground=900, scale=1.6, facing=-1, expr="sonrisa")
        draw_extra(ctx, pose("saludo", q, expr="sonrisa"), "nicolas")
        n_total = 10
        for k in range(n_total):                             # sacos que vuelan
            to_lord = k < 5
            to_church = k == 5
            t0 = 1.2 + k * 0.25 if to_lord else (3.6 if to_church else 99)
            u = win(lt, t0, t0 + 0.6)
            sx, sy = 650 + (k % 5) * 60, 860 - (k // 5) * 60
            tx, ty = (1300, 860) if to_lord else ((1700, 860) if to_church else (sx, sy))
            x = lerp(sx, tx, u)
            y = lerp(sy, ty, u) - 200 * math.sin(math.pi * u)
            ctx.save(); ctx.translate(x, y)
            V._ell(ctx, 0, 0, 34, 40); ctx.set_source_rgb(0.85, 0.75, 0.55); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke(); ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PARA EL SEÑOR", 1300, 380, win(lt, 1.6, 2.0), 54, GOLD, 8, -3)
        pop_text(ctx, "DIEZMO: 10 %", 1700, 380, win(lt, 4.0, 4.4), 54, WHITE, 8, -3)
        hud(ctx, lt, "09:00", 0.8)

    def sfx(self):
        return [(1.2 + k * 0.25, S.whoosh(0.2), 0.25) for k in range(5)] + [(3.6, S.whoosh(0.3), 0.4), (4.0, S.coins(3), 0.4)]


class W_Molino(Scene):
    """¿Moler el trigo? En el molino del señor, pagando. ¿Hornear? En su horno, pagando."""
    t0, t1, trans = 25.4, 32.7, "whip"
    B = Pose(x=420, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("facepalm" if lt > 5.5 else "explicar", self.B, expr="aburrido"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt, castle=False)

    def mid(self, ctx, lt, jp):
        V.molino(ctx, 1050, 880, lt, 1.3)
        u = back(win(lt, 3.8, 4.3))
        if u > 0:                                            # horno de pan
            ctx.save(); ctx.translate(1600, 880); ctx.scale(u, u)
            ctx.arc(0, -10, 140, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(0.75, 0.45, 0.30); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(0, -10, 55, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(0.15, 0.08, 0.05); ctx.fill()
            ctx.restore()
            glow(ctx, 1600, 850, 60, (1, 0.5, 0.1), 0.6)

    def front(self, ctx, lt, jp):
        coins_arc(ctx, lt, 1.5, (500, 560), (1050, 600), 4)
        coins_arc(ctx, lt, 5.0, (500, 560), (1600, 760), 4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "PAGANDO", 1050, 160, win(lt, 1.5, 1.9) * (lt < 3.9), 90, GOLD, 12, -4)
        pop_text(ctx, "PAGANDO", 1600, 450, win(lt, 6.4, 6.8), 80, GOLD, 12, 4)
        hud(ctx, lt, "10:00", 0.8)

    def sfx(self):
        return [(1.5, S.coins(4), 0.5), (3.8, S.pop(), 0.4), (5.0, S.coins(4), 0.5)]


class W_Atado(Scene):
    """No puedes irte sin permiso. Un contrato que firmó tu tatarabuelo... sin fecha de fin."""
    t0, t1, trans = 32.7, 43.3, "glitch"
    TR = Trayecto([(0.3, 500), (2.0, 1100)], "run")

    def jager(self, lt):
        B = Pose(x=500, ground=900, scale=1.8, expr="feliz" if lt < 2.0 else "triste")
        if lt < 2.0:
            return self.TR.pose(lt, B), ()
        x = 1100 - 300 * ease_out(win(lt, 2.0, 2.4))
        return pose("triste", B.copy(x=x)), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.chains(ctx, 300, 900, jp.x, 890, lt, 12)
        ctx.rectangle(280, 850, 40, 60); ctx.set_source_rgb(0.4, 0.4, 0.42); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SIN PERMISO, NO TE MUEVES", 1200, 160, win(lt, 2.2, 2.6) * (lt < 5.7), 60, WHITE, 10, -3)
        V.contract(ctx, 1450, 520, 0.9, back(win(lt, 5.7, 6.2)), lt)
        if lt > 5.7:
            text_center(ctx, "Firma: tu tatarabuelo", 1450, 640, 30, (0.4, 0.2, 0.1), "Inter", outline=0, alpha=win(lt, 6.2, 6.6))
        hud(ctx, lt, "11:00", 0.8, 0.7, 2.0, 2.6)

    def sfx(self):
        return [(2.0, S.stamp_hit(), 0.6), (2.0, S.clink(800, 0.4), 0.5), (5.7, S.pop(300, 900, 0.15), 0.6),
                (8.4, S.stamp_hit(), 0.6)]


class W_Mediodia(Scene):
    """Mediodía: siete horas, barro y olor a vaca. Hora de lavarse... ¿o no?"""
    t0, t1, trans = 43.3, 50.75, "whip"
    B = Pose(x=760, ground=900, scale=1.9)

    def jager(self, lt):
        return pose("mareado" if lt < 5.4 else "pensando", self.B, expr="mareado" if lt < 5.4 else "picaro"), ()

    def bg(self, ctx, lt):
        V.aldea(ctx, lt)

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        for k, (dx, dy, r) in enumerate(((-30, 60, 22), (40, 120, 18), (-50, 220, 26), (30, 300, 20), (60, 20, 14))):
            V._ell(ctx, jj["hip"][0] + dx, jj["hip"][1] - 200 + dy, r, r * 0.7)
            ctx.set_source_rgba(0.42, 0.30, 0.18, 0.9); ctx.fill()
        flies(ctx, jj["head"][0], jj["head"][1] - 60, lt, 5, 90)
        stink(ctx, jj["hip"][0], jj["hip"][1] - 220, lt, 3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "7 HORAS", 1350, 200, win(lt, 1.0, 1.4) * (lt < 5.4), 100, GOLD, 12, -4)
        pop_text(ctx, "HUELES A VACA", 1350, 320, win(lt, 3.0, 3.4) * (lt < 5.4), 70, (0.5, 0.8, 0.3), 10, -3)
        pop_text(ctx, "¿HORA DE LAVARSE?", 1300, 220, win(lt, 5.5, 5.9), 80, WHITE, 10, -3)
        hud(ctx, lt, "12:00", 0.7)

    def sfx(self):
        return [(0.0, S.clink(1800, 0.6), 0.5), (1.0, S.pop(), 0.4), (3.0, S.pop(200, 120, 0.2), 0.4), (5.5, S.riser(1.0), 0.4)]


# =============================================================================
# BLOQUE 4 · HIGIENE Y CIUDAD (52.5 s)
# =============================================================================
class H_Mito(Scene):
    """Mito 2: «nadie se lavaba». Falso: cara y manos a diario, y baños públicos con agua caliente."""
    t0, t1, trans = 0.0, 11.9, "open"
    B = Pose(x=560, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 4.2:
            return pose("pensando", self.B, expr="pensativo"), ()
        p = self.B.copy(expr="feliz", torso=12)
        jj = world_joints(p)
        k = abs(math.sin(lt * 5))
        p = reach(p, "r", (jj["head"][0] + 20, jj["head"][1] + 10 + 40 * k)).copy(hand_r="abierta")
        return reach(p, "l", (jj["head"][0] - 20, jj["head"][1] + 10 + 40 * (1 - k))).copy(hand_l="abierta"), ARMS

    def bg(self, ctx, lt):
        V.banos(ctx, lt)

    def mid(self, ctx, lt, jp):
        P.bucket(ctx, 800, 900, 1.4)
        if lt > 5.7:
            for k in range(2):
                V.tub(ctx, 1250 + k * 420, 900, 0.9, lt)
                p = Pose(x=1250 + k * 420, ground=1010, scale=1.1, expr="feliz")
                ctx.save(); ctx.rectangle(0, 0, 1920, 800); ctx.clip()
                draw_extra(ctx, pose("calma", p, expr="feliz"), ("harapos", "abuela")[k])
                ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MITO Nº 2", 1250, 140, win(lt, 0.0, 0.3), 90, GOLD, 12, -4)
        pop_text(ctx, "«NADIE SE LAVABA»", 1250, 260, win(lt, 1.6, 2.0) * (lt < 4.2), 72, WHITE, 10, -3)
        stamp(ctx, "FALSO", 1250, 270, win(lt, 4.2, 4.6) * (lt < 5.7), 130, RED, -7)
        pop_text(ctx, "BAÑOS PÚBLICOS", 1450, 260, win(lt, 6.8, 7.2), 76, (0.6, 0.85, 1), 10, -3)
        hud(ctx, lt, "12:30", 0.7)

    def sfx(self):
        return [(0.0, S.boom(0.6), 0.5), (4.2, S.stamp_hit(), 0.9), (5.7, S.whoosh(0.5), 0.4)] + \
            [(4.6 + k * 0.35, S.whoosh(0.12), 0.2) for k in range(3)]


class H_Banos(Scene):
    """Sitios para charlar, comer... y otras cosas que a la Iglesia no le hacían ninguna gracia."""
    t0, t1, trans = 11.9, 19.8, "whip"
    B = Pose(x=380, ground=900, scale=1.7)

    def jager(self, lt):
        return pose("encogerse" if lt > 3.9 else "presentar", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        V.banos(ctx, lt)

    def mid(self, ctx, lt, jp):
        for k in range(3):
            x = 820 + k * 380
            V.tub(ctx, x, 900, 0.85, lt + k)
            ctx.save(); ctx.rectangle(0, 0, 1920, 805); ctx.clip()
            for j in range(2):
                p = Pose(x=x - 60 + j * 120, ground=1000, scale=1.0, facing=1 - 2 * j,
                         expr=("riendo", "feliz", "enamorado")[(k + j) % 3])
                from jager import laugh
                draw_extra(ctx, laugh(p, lt + k) if (k + j) % 2 else pose("explicar", p), ("harapos", "abuela", "jersey")[(k + j) % 3])
            ctx.restore()
        if lt > 3.9:
            p = Pose(x=lerp(2100, 1720, ease_out(win(lt, 3.9, 4.6))), ground=900, scale=1.6, facing=-1, expr="enfadado")
            draw_extra(ctx, pose("stop", p, expr="enfadado"), "nicolas")

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CHARLAR", 900, 300, win(lt, 0.3, 0.6), 60, WHITE, 8, -3)
        pop_text(ctx, "COMER", 1280, 300, win(lt, 1.6, 1.9), 60, WHITE, 8, 3)
        pop_text(ctx, "Y OTRAS COSAS...", 1250, 180, win(lt, 3.9, 4.3), 76, GOLD, 10, -3)
        pop_text(ctx, "¡ESCÁNDALO!", 1700, 380, win(lt, 4.8, 5.1), 60, RED, 10, 4)
        hud(ctx, lt, "13:00", 0.7)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (1.6, S.pop(), 0.4), (3.9, S.whoosh(0.5, False), 0.5), (4.8, S.stamp_hit(), 0.6)]


class H_Ciudad(Scene):
    """La ciudad no era un perfume: sin alcantarillas, basura en la calle y cerdos que se la comían. Servicio de limpieza: «oink»."""
    t0, t1, trans = 19.8, 34.7, "whip"
    TR = Trayecto([(0.5, 260), (6.0, 600)])

    def jager(self, lt):
        B = Pose(x=260, ground=960, scale=1.6, expr="asco")
        if lt < 6.0:
            return self.TR.pose(lt, B), ()
        return pose("facepalm" if lt < 11 else "pulgar_arriba", B.copy(x=600), expr="asco" if lt < 11 else "riendo"), ()

    def bg(self, ctx, lt):
        V.ciudad(ctx, lt)

    def mid(self, ctx, lt, jp):
        stink(ctx, 1000, 900, lt, 4)
        flies(ctx, 1300, 860, lt, 6, 80)
        for k in range(3):
            x = lerp(2200 + k * 260, 900 + k * 300, ease_out(win(lt, 6.8 + k * 0.4, 9.0 + k * 0.4)))
            moving = 6.8 + k * 0.4 < lt < 9.0 + k * 0.4
            V.pig(ctx, x, 1000 - (k % 2) * 30, 1.0, lt + k, -1, 0, "feliz", 1.0 if moving else 0.2)
        if lt > 11.2:                                       # placa de «servicio de limpieza»
            from jager.fx import rounded
            u = back(win(lt, 11.2, 11.7))
            ctx.save(); ctx.translate(1200, 760); ctx.scale(u, u); ctx.rotate(-0.06)
            rounded(ctx, -170, -40, 340, 80, 14); ctx.set_source_rgb(0.2, 0.45, 0.75); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            text_center(ctx, "LIMPIEZA MUNICIPAL", 0, 12, 30, WHITE, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "NO ERA UN PERFUME", 1250, 140, win(lt, 0.2, 0.6) * (lt < 3.3), 72, WHITE, 10, -3)
        pop_text(ctx, "SIN ALCANTARILLAS", 1250, 140, win(lt, 3.3, 3.7) * (lt < 7.0), 72, GOLD, 10, -3)
        pop_text(ctx, "¡OINK!", 1500, 560, win(lt, 13.0, 13.3), 110, (1, 0.6, 0.65), 12, 5)
        hud(ctx, lt, "13:30", 0.7, 0.65, 0.5, 1.5)

    def sfx(self):
        return [(0.2, S.pop(), 0.4), (6.8, S.pop(180, 120, 0.2), 0.5), (7.6, S.pop(160, 110, 0.2), 0.5),
                (11.2, S.coins(3), 0.4), (13.0, S.pop(220, 140, 0.3), 0.7)]


class H_Puente(Scene):
    """Letrinas colgando sobre el río: lo que caía, caía al agua... donde alguien lavaba la ropa."""
    t0, t1, trans = 34.7, 47.1, "whip"
    B = Pose(x=600, ground=520, scale=1.4)

    def jager(self, lt):
        if lt < 5.9:
            return pose("senalar", self.B, expr="sorprendido"), ()
        return pose("miedo" if lt < 7.9 else "facepalm", self.B, expr="asco"), ()

    def bg(self, ctx, lt):
        V.ciudad(ctx, lt, river=True)
        V.bridge_latrine(ctx, lt, win(lt, 5.9, 6.8))

    def mid(self, ctx, lt, jp):
        if lt > 7.9:
            p = Pose(x=1650, ground=1000, scale=1.3, facing=-1, expr="feliz")
            draw_extra(ctx, reach(p, "l", (1520, 1010)), "abuela")
            for k in range(4):
                ctx.arc(1520 + k * 20, 1010 + 4 * math.sin(lt * 6 + k), 10, 0, 2 * math.pi)
                ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
            ctx.rectangle(1480, 990, 80, 30); ctx.set_source_rgb(0.85, 0.75, 0.6); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LETRINAS COLGANTES", 1250, 160, win(lt, 3.1, 3.5) * (lt < 5.9), 70, WHITE, 10, -3)
        pop_text(ctx, "¡PLOF!", 1220, 780, win(lt, 6.8, 7.0) * (lt < 7.9), 100, (0.6, 0.45, 0.25), 12, 6)
        pop_text(ctx, "RÍO ABAJO...", 1250, 160, win(lt, 8.0, 8.4), 76, GOLD, 10, -3)
        hud(ctx, lt, "14:00", 0.65)

    def sfx(self):
        return [(3.1, S.pop(), 0.4), (6.7, S.pop(300, 80, 0.3), 0.7), (6.8, S.whoosh(0.3, False), 0.4), (8.0, S.pop(), 0.4)]


class H_Clavo(Scene):
    """Hasta aquí sobrevives. Pero pisas un clavo oxidado. Toca ir al médico."""
    t0, t1, trans = 47.1, 52.55, "whip"
    TR = Trayecto([(0.0, 300), (1.7, 900)])

    def jager(self, lt):
        B = Pose(x=300, ground=900, scale=1.9, expr="feliz")
        if lt < 1.7:
            return self.TR.pose(lt, B), ()
        p = B.copy(x=900, expr="gritando", leg_r_up=-70, leg_r_lo=60, hip_lift=abs(math.sin(lt * 9)) * 40)
        return pose("sorpresa", p, expr="gritando").copy(leg_r_up=-70, leg_r_lo=60), ()

    def bg(self, ctx, lt):
        V.ciudad(ctx, lt)

    def mid(self, ctx, lt, jp):
        V.rusty_nail(ctx, 930, 905, 1.2)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "SOBREVIVES", 1300, 180, win(lt, 0.0, 0.3) * (lt < 1.7), 80, GREEN, 10, -3)
        pop_text(ctx, "¡AY!", 1250, 300, win(lt, 1.7, 1.9), 150, RED, 14, 6)
        pop_text(ctx, "AL MÉDICO", 1350, 520, win(lt, 3.8, 4.2), 80, GOLD, 10, -3)
        hud(ctx, lt, "14:30", 0.65, 0.4, 1.7, 2.3)

    def cam(self, lt):
        return 960, 540, 1.0, shake_offset(lt, 14 * win(lt, 1.7, 1.8) * (1 - win(lt, 1.8, 2.3)))

    def sfx(self):
        return [(1.7, S.stamp_hit(), 0.9), (1.75, S.pop(900, 300, 0.25), 0.6), (3.8, S.pop(), 0.4)]


BLOQUES = {
    "gancho": ("salida/voz4/b00_gancho.mp3", "salida/v4_gancho.mp4", [G_Despierta(), G_Anyo(), G_Lista(), G_Titulo()]),
    "b01": ("salida/voz4/b01.mp3", "salida/v4_b01.mp4", [D_Gallo(), D_Casa(), D_Vaca(), D_Reto()]),
    "b02": ("salida/voz4/b02.mp3", "salida/v4_b02.mp4", [B_Desayuno(), B_MitoAgua(), B_Pan(), B_Ortodoncia(), B_Jefe()]),
    "b03": ("salida/voz4/b03.mp3", "salida/v4_b03.mp4", [W_Siervo(), W_Reparto(), W_Molino(), W_Atado(), W_Mediodia()]),
    "b04": ("salida/voz4/b04.mp3", "salida/v4_b04.mp4", [H_Mito(), H_Banos(), H_Ciudad(), H_Puente(), H_Clavo()]),
}

if __name__ == "__main__":
    main(BLOQUES)
