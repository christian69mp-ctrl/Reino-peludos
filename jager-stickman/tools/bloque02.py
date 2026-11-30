"""Bloque nº 2 · La tregua de 1914 (63 s). Tono sobrio."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, pose, reach, run, walk, walk_offset, world_joints  # noqa: E402
from jager import audio as S  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, Snow, back, chip, ease, ease_out, glow, lerp, pop_text,  # noqa: E402
                      shake_offset, stamp, text_center, vignette, win)
from jager.montaje import Scene, montar, stills  # noqa: E402

VOICE = "salida/voz/b02.mp3"
OUT = "salida/bloque02.mp4"
ARM_R = ("arm_r_up", "arm_r_lo")
SNOW = Snow(120, seed=77, speed=(25, 60), size=(2, 4), wind=10)
KHAKI = (0.42, 0.45, 0.30)
FELDGRAU = (0.40, 0.42, 0.45)


def soldier(ctx, p, side):
    draw_extra(ctx, p, "basico", body=(0.10, 0.10, 0.11))
    h = world_joints(p)["head"]
    P.helmet(ctx, h[0], h[1] - 30 * p.scale / 1.6, p.scale / 1.6, "brit" if side == "B" else "ger")


class Titulo(Scene):
    t0, t1, trans = 0.0, 3.6, "open"
    B = Pose(x=960, ground=900, scale=1.9)

    def jager(self, lt):
        return self.B.copy(expr="triste", look_y=0.4), ()

    def bg(self, ctx, lt):
        F.trincheras(ctx, lt, 1.0)

    def fg(self, ctx, lt):
        SNOW.draw(ctx, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 2", 960, 170, win(lt, 0.05, 0.5), 150, GOLD, 12, 0)
        pop_text(ctx, "LA TREGUA DE 1914", 960, 990, win(lt, 1.2, 1.6), 84, (1, 1, 1), 10, 0)

    def sfx(self):
        return [(0.05, S.boom(1.2), 0.5), (0.0, S.drone(3.6, 41), 1.0)]


class Frente(Scene):
    """«Diciembre de 1914. Primera Guerra Mundial... llevan meses matándose en trincheras...»"""
    t0, t1, trans = 3.6, 15.8, "cut"
    B = Pose(x=960, ground=1000, scale=1.2)

    def jager(self, lt):
        return pose("agachado", self.B, expr="asustado", look_x=math.sin(lt * 0.8)), ()

    def bg(self, ctx, lt):
        F.trincheras(ctx, lt, 0.2, snow=False)
        for k in range(3):                                    # explosiones lejanas
            u = (lt * 0.35 + k / 3) % 1
            if u < 0.25:
                x = 500 + k * 400
                glow(ctx, x, 690, 120 * (1 + u * 3), (1, 0.6, 0.2), 0.5 * (1 - u * 4))
                P.smoke(ctx, x, 690, lt, 1 - u * 4, k)

    def mid(self, ctx, lt, jp):
        for k in range(4):
            soldier(ctx, Pose(x=110 + k * 110, ground=760, scale=1.0, facing=1, expr="asustado"), "B")
            soldier(ctx, Pose(x=1810 - k * 110, ground=760, scale=1.0, facing=-1, expr="asustado"), "G")

    def cam(self, lt):
        hit = sum(win(lt, k / 0.35, k / 0.35 + 0.05) * (1 - win(lt, k / 0.35 + 0.05, k / 0.35 + 0.4)) for k in range(5))
        return 960, 540, 1.0, shake_offset(lt, 6 * hit)

    def ui(self, ctx, lt, jp):
        chip(ctx, "DICIEMBRE DE 1914", "Primera Guerra Mundial · frente occidental", 60, 60, win(lt, 0.2, 0.9), 760)
        pop_text(ctx, "BRITÁNICOS", 330, 300, win(lt, 5.8, 6.2), 56, (0.8, 0.85, 0.6), 8, 0)
        pop_text(ctx, "ALEMANES", 1590, 300, win(lt, 5.8, 6.2), 56, (0.8, 0.82, 0.88), 8, 0)
        pop_text(ctx, "TIERRA DE NADIE", 960, 620, win(lt, 7.0, 7.4), 48, (1, 1, 1), 8, 0)

    def sfx(self):
        return [(k / 0.35, S.boom(1.0), 0.5) for k in range(5)]


class Nochebuena(Scene):
    """«Y en Nochebuena... suenan villancicos. Aparecen arbolitos con velas. Los británicos responden cantando.»"""
    t0, t1, trans = 15.8, 27.9, "flash"
    B = Pose(x=960, ground=1000, scale=1.2)

    def jager(self, lt):
        return self.B.copy(expr="sorprendido" if lt < 5 else "feliz", look_x=0.6 * math.sin(lt * 0.6)), ()

    def bg(self, ctx, lt):
        F.trincheras(ctx, lt, 1.0)

    def mid(self, ctx, lt, jp):
        for k in range(4):
            g = Pose(x=1810 - k * 110, ground=760, scale=1.0, facing=-1, expr="feliz" if lt > 4.4 else "neutral")
            soldier(ctx, pose("explicar", g) if lt > 4.4 else g, "G")
            b = Pose(x=110 + k * 110, ground=760, scale=1.0, facing=1, expr="feliz" if lt > 9.5 else "sorprendido")
            soldier(ctx, pose("explicar", b) if lt > 9.5 else b, "B")
        if lt > 4.4:
            P.notes(ctx, 1600, 480, lt, 4, 1)
        if lt > 9.5:
            P.notes(ctx, 320, 480, lt, 4, 2)
        for k in range(3):                                     # arbolitos sobre el parapeto alemán
            u = win(lt, 7.9 + k * 0.5, 8.5 + k * 0.5)
            if u > 0:
                P.small_tree(ctx, 1450 + k * 160, 700, lt, 0.9 * back(u))

    def fg(self, ctx, lt):
        SNOW.draw(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "NOCHEBUENA", "pasa algo increíble", 60, 60, win(lt, 0.2, 0.9))
        pop_text(ctx, "STILLE NACHT...", 1500, 260, win(lt, 4.5, 4.9) * (lt < 9.5), 60, GOLD, 8, 0)
        pop_text(ctx, "SILENT NIGHT...", 420, 260, win(lt, 9.6, 10.0), 60, GOLD, 8, 0)

    def sfx(self):
        return [(4.4 + k * 0.8, S.clink(1320 + (k % 3) * 220, 0.6), 0.25) for k in range(9)] + \
            [(7.9 + k * 0.5, S.pop(800, 1200), 0.3) for k in range(3)]


class TierraNadie(Scene):
    """«...salen a la tierra de nadie. Se dan la mano. Intercambian... Entierran... fútbol.»"""
    t0, t1, trans = 27.9, 43.5, "zoom"
    B = Pose(x=960, ground=880, scale=1.5)
    MEET = (960, 600)

    def brit(self, lt):
        x = lerp(300, 880, ease(win(lt, 0.0, 3.5)))
        p = Pose(x=x, ground=880, scale=1.6, facing=1, expr="feliz")
        if lt < 3.5:
            return walk(p, lt * 0.9, 1).copy(expr="neutral")
        if lt < 6.0:
            return reach(p.copy(facing=0), "r", (x + 70, 640)).copy(hand_r="abierta")
        if lt < 11.4:
            return pose("explicar", p.copy(facing=0), expr="feliz")
        return run(p.copy(x=lerp(880, 700, win(lt, 11.4, 15.5))), lt * 1.5, 1).copy(expr="feliz")

    def ger(self, lt):
        x = lerp(1620, 1040, ease(win(lt, 0.0, 3.5)))
        p = Pose(x=x, ground=880, scale=1.6, facing=-1, expr="feliz")
        if lt < 3.5:
            return walk(p, lt * 0.9, -1).copy(expr="neutral")
        if lt < 6.0:
            return reach(p.copy(facing=0), "l", (x - 90, 640)).copy(hand_l="abierta")
        if lt < 11.4:
            return pose("explicar", p.copy(facing=0), expr="feliz")
        return run(p.copy(x=lerp(1040, 1300, win(lt, 11.4, 15.5))), lt * 1.5, -1).copy(expr="feliz")

    def jager(self, lt):
        return self.B.copy(x=380, ground=1040, expr="feliz" if lt > 4 else "sorprendido", scale=1.2, look_x=1), ()

    def bg(self, ctx, lt):
        F.trincheras(ctx, lt, 0.85)

    def mid(self, ctx, lt, jp):
        b, g = self.brit(lt), self.ger(lt)
        soldier(ctx, b, "B")
        soldier(ctx, g, "G")
        if 5.2 < lt < 9.0:                                     # intercambio: chocolate y tabaco
            for k, (col, d) in enumerate((((0.4, 0.22, 0.12), 1), ((0.95, 0.95, 0.9), -1))):
                u = win(lt, 5.4 + k * 0.6, 6.0 + k * 0.6)
                x = lerp(940 - 60 * d, 940 + 60 * d, u)
                ctx.rectangle(x - 18, 600 - math.sin(math.pi * u) * 60, 36, 22)
                ctx.set_source_rgb(*col); ctx.fill_preserve()
                ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(3); ctx.stroke()
        if 9.0 < lt < 11.4:                                    # cruces de madera
            for k in range(3):
                x = 700 + k * 260
                ctx.move_to(x, 880); ctx.line_to(x, 760); ctx.move_to(x - 30, 790); ctx.line_to(x + 30, 790)
                ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.set_line_width(10); ctx.stroke()
        if lt > 11.4:                                          # partido de fútbol
            u = (lt - 11.4) * 1.2
            bx = 960 + math.sin(u * 2.2) * 260
            by = 860 - abs(math.sin(u * 4.4)) * 160
            P.football(ctx, bx, by, 1.2, lt * 6)

    def fg(self, ctx, lt):
        SNOW.draw(ctx, lt)

    def ui(self, ctx, lt, jp):
        caps = [(3.5, "SE DAN LA MANO"), (5.2, "TABACO · CHOCOLATE · BOTONES"), (9.0, "ENTIERRAN A SUS MUERTOS"),
                (11.4, "Y JUEGAN AL FÚTBOL")]
        for k, (t, s) in enumerate(caps):
            nxt = caps[k + 1][0] if k + 1 < len(caps) else 99
            pop_text(ctx, s, 960, 170, win(lt, t, t + 0.3) * (lt < nxt), 70, (1, 1, 1), 10, 0)

    def sfx(self):
        return [(3.6, S.clink(1800, 0.5), 0.4), (5.4, S.pop(), 0.3), (6.0, S.pop(), 0.3)] + \
            [(11.6 + k * 0.72, S.pop(250, 150, 0.08), 0.4) for k in range(5)]


class Cifras(Scene):
    """«Se calcula que participaron decenas de miles de soldados.»"""
    t0, t1, trans = 43.5, 49.55, "whip"
    B = Pose(x=960, ground=900, scale=1.6)

    def jager(self, lt):
        return pose("presentar", self.B, expr="sonrisa"), ()

    def bg(self, ctx, lt):
        F.trincheras(ctx, lt, 0.9)

    def mid(self, ctx, lt, jp):
        n = int(lt * 14)
        for k in range(min(n, 40)):
            row, col = divmod(k, 20)
            x = 60 + col * 95 + (row % 2) * 45
            soldier(ctx, Pose(x=x, ground=760 - row * 60, scale=0.55, expr="feliz"), "B" if k % 2 else "G")

    def ui(self, ctx, lt, jp):
        v = int(lerp(0, 100000, ease(win(lt, 0.2, 4.0))))
        text_center(ctx, f"~{v:,}".replace(",", "."), 960, 200, 110, GOLD, "Inter Display", outline=12)
        pop_text(ctx, "SOLDADOS EN LA TREGUA", 960, 320, win(lt, 0.4, 0.8), 56, (1, 1, 1), 8, 0)

    def sfx(self):
        return [(0.2 + k * 0.18, S.tick(), 0.25) for k in range(20)]


class Fin(Scene):
    """«Los altos mandos no lo vieron con buenos ojos... La guerra duró casi cuatro años más.»"""
    t0, t1, trans = 49.55, 59.2, "flash"
    B = Pose(x=960, ground=900, scale=1.8)

    def jager(self, lt):
        return pose("triste", self.B), ()

    def bg(self, ctx, lt):
        F.trincheras(ctx, lt, 0.4, snow=False)
        ctx.set_source_rgba(0.1, 0.1, 0.12, 0.4 * win(lt, 6.5, 9.0)); ctx.paint()

    def mid(self, ctx, lt, jp):
        o = Pose(x=1500, ground=900, scale=1.9, facing=-1, expr="enfadado")
        draw_extra(ctx, pose("stop", o.copy(facing=0)), "basico")
        h = world_joints(o)["head"]
        P.helmet(ctx, h[0], h[1] - 30, 1.2, "ger")

    def ui(self, ctx, lt, jp):
        stamp(ctx, "PROHIBIDO CONFRATERNIZAR", 960, 300, win(lt, 4.0, 4.6), 64, RED, -4)
        if lt > 6.7:
            y = 1914 + int(4 * ease(win(lt, 6.8, 9.0)))
            text_center(ctx, f"1914 → {y}", 960, 980, 80, (1, 1, 1), "Inter Display", outline=10)

    def sfx(self):
        return [(4.0, S.stamp_hit(), 0.8), (6.8, S.boom(1.4), 0.5)]


class Uno(Scene):
    """«Y ahora sí. El número uno. El que te dije al principio.»"""
    t0, t1, trans = 59.2, 63.6, "glitch"
    B = Pose(x=700, ground=900, scale=2.0)

    def jager(self, lt):
        return pose("senalar" if lt > 1.0 else "reposo", self.B, expr="picaro"), ()

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, 0.6)
        F.calendar(ctx, 1350, lerp(-500, 470, back(win(lt, 1.6, 2.2), 1.3)), 0.6, lt, 0, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "Nº 1", 1350, 140, win(lt, 1.0, 1.4), 140, GOLD, 12, -4)
        vignette(ctx, 1920, 1080, 0.5 + 0.4 * win(lt, 2.5, 4.2))
        if lt > 4.0:
            ctx.set_source_rgba(0, 0, 0, win(lt, 4.0, 4.4)); ctx.paint()

    def sfx(self):
        return [(1.0, S.boom(0.8), 0.7), (1.6, S.whoosh(0.4, False), 0.5), (2.2, S.boom(1.0), 0.8)]


SCENES = [Titulo(), Frente(), Nochebuena(), TierraNadie(), Cifras(), Fin(), Uno()]

if __name__ == "__main__":
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(SCENES, VOICE, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(SCENES, VOICE, OUT))
