"""Vídeo 15 · ¿Sobrevivirías un día en el Lejano Oeste? (serie «¿Sobrevivirías…?», cap. 8)

Running gag: Tostada, el caballo de Jager, le odia (cejas de enfado, coces, bufidos).
Uso: python3 tools/v15_escenas.py gancho|b01..b08|b99 [--stills t1,t2 out.png]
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
from jager import v3, v4 as V4, v8 as V8, v12 as V12, v15 as V  # noqa: E402
from jager.fx import (GOLD, RED, back, ease, ease_out, glow, lerp, pop_text, rounded, shake_offset,  # noqa: E402
                      stamp, text_center, win)
from jager.poses import walk  # noqa: E402

M.MUSIC = "western_banjo"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
SKINS = (None, (0.85, 0.65, 0.45), (0.45, 0.30, 0.20), None, (0.75, 0.55, 0.38))


def hud(ctx, lt, label, life, life_to=None, t0=0.0, t1=0.6, night=False):
    V8.sun_chip(ctx, 230, 80, label, night)
    v = life if life_to is None else lerp(life, life_to, win(lt, t0, t1))
    V4.life_bar(ctx, 110, 990, 380, v)


def cw(ctx, jp, lift=0.0):
    V.jager_cowboy(ctx, jp, lift)


def card(ctx, x, y, u, text, icon=None, w=300, h=230, size=34, col=(0.96, 0.90, 0.75), tcol=INK):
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


def crew(ctx, lt, xs, ground=900, s=1.3, expr="feliz", name=None, facing=-1):
    for k, x in enumerate(xs):
        V.cowboy(ctx, x, ground, lt, s, facing, expr, name, skin=SKINS[k % len(SKINS)], mustache=k % 3 == 0,
                 chaps=k % 2 == 1, sombrero_mex=k % 4 == 1, bandana_col=((0.8, 0.15, 0.15), (0.2, 0.35, 0.7), (0.9, 0.7, 0.2))[k % 3])


def riding(ctx, x, ground, lt, s=1.0, facing=1, expr="feliz", name="chulo", mood="odio", walk_u=1.0, kick=0.0, bounce=True):
    """Jager montado en Tostada (se dibuja primero Jager y el caballo le tapa las piernas)."""
    by = abs(math.sin(lt * 7)) * 10 * walk_u if bounce else 0
    p = pose(name, Pose(x=x + facing * -10 * s, ground=0, scale=1.45 * s, facing=facing), expr=expr)
    hip_y = world_joints(p)["hip"][1]
    p = p.copy(ground=(ground - 268 * s - by) - hip_y)
    draw_jager(ctx, p); cw(ctx, p)
    V.tostada(ctx, x, ground, s, lt, facing, walk_u, mood, True, kick)
    return p


def lying(ctx, x, ground, s=1.6, expr="dormido", hat=True):
    p = pose("dormido", Pose(x=0, ground=0, scale=s), expr=expr)
    ctx.save(); ctx.translate(x, ground - 24 * s); ctx.rotate(-math.pi / 2)
    draw_jager(ctx, p)
    ctx.restore()


def zzz(ctx, x, y, lt):
    for k in range(3):
        u = (lt * 0.6 + k / 3) % 1
        text_center(ctx, "Z", x + 40 * u + k * 10, y - 120 * u, 40 + 30 * u, WHITE, "Inter Display", outline=6, alpha=1 - u)


def snort(ctx, x, y, lt, u=1.0):
    """Bufido de Tostada: dos nubecitas desde el hocico."""
    for k in range(2):
        a = (lt * 2 + k / 2) % 1
        V12._ell(ctx, x + 40 * a, y + k * 14, 18 + 20 * a, 12 + 10 * a) if hasattr(V12, "_ell") else None
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - a) * u); ctx.fill()


# =============================================================================
# GANCHO (42.9 s)
# =============================================================================
class G_Despierta(Scene):
    """1878, Kansas. Te despiertas en el suelo, con la silla de montar de almohada… y 2.500 vacas mirándote."""
    t0, t1, trans = 0.0, 11.77, "open"
    show_jager = False

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, lerp(0.18, 0.3, win(lt, 0, 11)))

    def mid(self, ctx, lt, jp):
        V.blanket(ctx, 700, 960, 520, 70)
        V.saddle_pillow(ctx, 470, 940, 0.9)
        lying(ctx, 820, 950, 1.5, "dormido" if lt < 3.4 else "sorprendido")
        if lt < 3.4:
            zzz(ctx, 520, 800, lt)
        if lt > 8.5:
            u = ease(win(lt, 8.5, 9.5))
            V.herd(ctx, lt, 1100, 1900, 860, 9, 0.7, 0.0, -1, 2, 0.0, lerp(500, 0, u))
            for k in range(3):
                V.longhorn(ctx, lerp(2300, 1250 + k * 220, u), 1010 + k * 20, 1.1, lt, -1, 0, None, 0.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "1878 · KANSAS", 1250, 170, win(lt, 0.0, 0.4), 90, GOLD, 12, -3)
        pop_text(ctx, "ALMOHADA: UNA SILLA DE MONTAR", 1250, 300, win(lt, 4.5, 4.9) * (lt < 8.5), 52, WHITE, 8, -3)
        stamp(ctx, "2.500 VACAS", 1300, 320, win(lt, 8.6, 9.0), 90, RED, -6)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.0, S.boom(0.7), 0.5), (4.5, S.pop(), 0.4), (8.5, S.whoosh(0.8), 0.5), (8.6, S.stamp_hit(), 0.7),
                (9.6, S.pop(150, 120, 0.4), 0.6)]


class G_Vaquero(Scene):
    """Eres vaquero. Como en las películas… pero casi nada de las películas es verdad."""
    t0, t1, trans = 11.77, 18.53, "whip"
    B = Pose(x=700, ground=920, scale=2.0)

    def jager(self, lt):
        if lt < 2.9:
            return pose("chulo", self.B, expr="chulo"), ()
        return pose("encogerse", self.B, expr="aburrido"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.35)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 1080, 260, 640, 420, 14); ctx.set_source_rgb(0.15, 0.12, 0.10); ctx.fill()
        ctx.save(); rounded(ctx, 1100, 280, 600, 380, 8); ctx.clip()
        ctx.set_source_rgb(0.75, 0.72, 0.65); ctx.paint()
        V.cowboy(ctx, 1400, 640, lt, 1.0, 0, "chulo", "chulo", mustache=True)
        ctx.set_source_rgba(0.35, 0.30, 0.22, 0.4); ctx.paint()
        ctx.restore()
        if lt > 3.86:
            ban(ctx, 1400, 470, 200, win(lt, 3.86, 4.2))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ERES VAQUERO", 1400, 180, win(lt, 0.0, 0.3) * (lt < 3.86), 90, GOLD, 12, -3)
        pop_text(ctx, "CASI NADA ERA VERDAD", 1400, 180, win(lt, 3.86, 4.2), 70, WHITE, 10, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.86, S.stamp_hit(), 0.7)]


class G_Avance(Scene):
    """Nanas a una vaca, judías, polvo, pueblo sin pistolas… y un dentista pistolero."""
    t0, t1, trans = 18.53, 33.57, "zoom"
    B = Pose(x=300, ground=920, scale=1.6)

    def jager(self, lt):
        return pose("contar" if lt < 10.5 else "flipando", self.B, expr="hablando" if lt < 10.5 else "flipando"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.5)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        items = [(0.4, "NANAS A UNA VACA", lambda c: (V.longhorn(c, -30, 90, 0.5, lt, 1), V.music_notes(c, 40, -20, lt, 2))),
                 (2.3, "JUDÍAS. SIEMPRE.", lambda c: V.bean_plate(c, 0, 40, 1.0, lt)),
                 (4.3, "POLVO", lambda c: [V._ell(c, -40 + k * 40, 30, 60, 40) for k in range(3)] and (c.set_source_rgba(*V.DUST, 0.8), c.fill())),
                 (6.4, "PROHIBIDO PISTOLAS", lambda c: V.revolver(c, -40, 20, 0.9))]
        for i, (t, s, ic) in enumerate(items):
            card(ctx, 760 + (i % 2) * 400 + (i // 2) * 0, 330 + (i // 2) * 300, win(lt, t, t + 0.3), s, ic, 360, 250, 32)
        if lt > 10.5:
            card(ctx, 1600, 480, win(lt, 10.5, 10.9), "DENTISTA PISTOLERO", lambda c: (V.pliers(c, -20, 10, 0.8, 0.3), V.revolver(c, 40, 40, 0.6, -0.3)), 400, 300, 32, (0.25, 0.10, 0.08), WHITE)
        if 6.4 < lt:
            ban(ctx, 1160, 610, 90, win(lt, 6.8, 7.1))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(t, S.pop(500 + i * 100, 1300), 0.4) for i, t in enumerate((0.4, 2.3, 4.3, 6.4))] + [(6.8, S.stamp_hit(), 0.5), (10.5, S.boom(0.7), 0.6)]


class G_Tostada(Scene):
    """Yo soy Jager y este es mi caballo, Tostada. Me odia. ¿Sobrevivirías un día en el Lejano Oeste?"""
    t0, t1, trans = 33.57, 42.93, "glitch"
    B = Pose(x=560, ground=920, scale=1.9)

    def jager(self, lt):
        if lt < 3.1:
            return pose("presentar", self.B, expr="feliz"), ()
        return pose("miedo", self.B.copy(x=lerp(560, 420, ease(win(lt, 3.1, 3.5)))), expr="asustado"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.4)

    def front(self, ctx, lt, jp):
        cw(ctx, jp, 40 * win(lt, 3.1, 3.3) * (1 - win(lt, 3.4, 3.7)))

    def mid(self, ctx, lt, jp):
        V.tostada(ctx, 1250, 920, 1.3, lt, -1, 0.0, "odio", True, win(lt, 3.0, 3.25) * (1 - win(lt, 3.35, 3.7)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOSTADA", 1250, 200, win(lt, 1.6, 2.0) * (lt < 3.1), 100, GOLD, 12, -3)
        stamp(ctx, "ME ODIA", 1250, 200, win(lt, 3.1, 3.4) * (lt < 4.0), 100, RED, -8)
        pop_text(ctx, "¿SOBREVIVIRÍAS?", 1280, 200, win(lt, 5.46, 5.8), 110, WHITE, 14, -3)
        hud(ctx, lt, "AMANECER", 1.0)

    def sfx(self):
        return [(1.6, S.pop(), 0.4), (3.0, S.boom(0.4), 0.6), (3.1, S.stamp_hit(), 0.8), (5.46, S.boom(0.8), 0.6), (7.6, S.riser(0.8), 0.3)]


# =============================================================================
# B01 · LA NOCHE Y LAS NANAS (43.9 s)
# =============================================================================
class S01a(Scene):
    """4 de la mañana: te despierta el cocinero gritando. Espalda hecha un nudo. Bienvenido al lujo del Oeste."""
    t0, t1, trans = 0.0, 14.83, "open"
    show_jager = False

    def bg(self, ctx, lt):
        V.campamento(ctx, lt, 0.2)

    def mid(self, ctx, lt, jp):
        V.chuckwagon(ctx, 1500, 900, 0.8)
        cook = V.cowboy(ctx, 1150, 920, lt, 1.5, -1, "gritando" if 2.0 < lt < 6.0 else "feliz", "llamar" if lt < 6.0 else "chulo", hat=(0.92, 0.92, 0.9), mustache=True)
        V.blanket(ctx, 520, 960, 460, 60)
        V.saddle_pillow(ctx, 320, 940, 0.8)
        if lt < 6.07:
            lying(ctx, 620, 950, 1.4, "dormido" if lt < 4.0 else "sorprendido")
        else:
            p = pose("facepalm" if lt < 12.67 else "doble_pulgar", Pose(x=520, ground=930, scale=1.7), expr="mareado" if lt < 12.67 else "feliz")
            p = p.copy(torso=12)
            draw_jager(ctx, p); cw(ctx, p)
            if lt < 12.67:
                for k in range(3):
                    u = (lt * 1.5 + k / 3) % 1
                    text_center(ctx, "CRAC", 640 + k * 40, 520 - 60 * u, 34, WHITE, "Inter Display", outline=5, alpha=1 - u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "4:00 AM", 960, 170, win(lt, 0.0, 0.3) * (lt < 4.0), 110, GOLD, 12, -3)
        if 4.0 < lt < 6.0:
            stamp(ctx, "¡ARRIBA, VAGOS!", 1150, 300, win(lt, 4.0, 4.3), 70, RED, -6)
        pop_text(ctx, "LUJO DEL OESTE", 960, 170, win(lt, 12.67, 13.0), 80, GOLD, 10, -3)
        hud(ctx, lt, "AMANECER", 1.0, 0.95, 6.1, 7.0)

    def sfx(self):
        return [(0.0, S.drone(3.0, 50), 0.3), (4.0, S.stamp_hit(), 0.8), (4.1, S.boom(0.4), 0.4)] + \
            [(6.2 + k * 1.5, S.clink(400, 0.1), 0.5) for k in range(4)] + [(12.67, S.pop(), 0.4)]


class S01b(Scene):
    """Guardia nocturna: los vaqueros cantaban a las vacas para calmarlas. Si no, estampida. La vaca, ni un aplauso."""
    t0, t1, trans = 14.83, 43.9, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.0)

    def mid(self, ctx, lt, jp):
        scared = win(lt, 16.8, 17.3) * (1 - win(lt, 21.5, 22.3))
        stampede = lt > 20.8 and lt < 22.3
        V.herd(ctx, lt, 900, 1900, 850, 9, 0.6, 1.0 if stampede else 0.0, -1, 3, scared, -400 * win(lt, 20.8, 22.3) if stampede else 0)
        sing = 5.8 < lt < 20.0 or lt > 22.3
        riding(ctx, 520, 960, lt, 1.0, 1, "enamorado" if sing else "asustado", "llamar" if sing else "miedo", "odio", 0.0, bounce=False)
        if sing:
            V.music_notes(ctx, 640, 540, lt, 4)
        if lt > 27.0:
            V.longhorn(ctx, 1250, 1000, 1.5, lt, -1, 0, (0.92, 0.86, 0.75), 0, 0)
            if lt > 28.5:
                text_center(ctx, "…", 1500, 700, 120, WHITE, "Inter Display", outline=8)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "GUARDIA NOCTURNA", 1200, 170, win(lt, 0.0, 0.3) * (lt < 5.77), 80, WHITE, 10, -3)
        pop_text(ctx, "CANTAR A LAS VACAS", 1200, 170, win(lt, 5.77, 6.1) * (lt < 13.3), 64, GOLD, 10, -3)
        pop_text(ctx, "(PARA QUE ESTÉN TRANQUILAS)", 1200, 270, win(lt, 8.5, 8.8) * (lt < 13.3), 46, WHITE, 6, -3)
        if 16.8 < lt < 22.3:
            stamp(ctx, "¡ESTAMPIDA!", 1200, 230, win(lt, 20.8, 21.1), 110, RED, -6)
        pop_text(ctx, "3:00 AM · BALADAS", 1200, 170, win(lt, 23.0, 23.3) * (lt < 27.0), 70, WHITE, 10, -3)
        pop_text(ctx, "NI UN APLAUSO", 1200, 170, win(lt, 27.0, 27.3), 90, GOLD, 12, -3)
        hud(ctx, lt, "NOCHE", 0.95, night=True)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (5.77, S.pop(900, 1600), 0.4), (16.8, S.pop(150, 120, 0.4), 0.6), (20.8, S.stamp_hit(), 0.8),
                (20.8, S.drone(1.5, 40), 0.8), (27.0, S.tick(), 0.5), (27.3, S.tick(), 0.5)]


# =============================================================================
# B02 · EL COCINERO (48.4 s)
# =============================================================================
class S02a(Scene):
    """El cocinero era casi el jefe: cobraba más, y si le caías mal, lo pagabas en el plato. El chuckwagon: la primera food truck."""
    t0, t1, trans = 0.0, 24.87, "whip"
    B = Pose(x=360, ground=920, scale=1.7)

    def jager(self, lt):
        return pose("explicar" if lt < 7.53 else ("miedo" if lt < 12.3 else "presentar"), self.B,
                    expr="hablando" if lt < 7.53 else ("asustado" if lt < 12.3 else "feliz")), ()

    def bg(self, ctx, lt):
        V.campamento(ctx, lt, 0.3)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.chuckwagon(ctx, 1350, 900, 1.0 * (1 if lt > 12.3 else 0.85), ease(win(lt, 13.0, 14.5)))
        if lt < 12.3:
            V.cowboy(ctx, 900, 920, lt, 1.7, -1, "enfadado" if lt > 9.5 else "chulo", "brazos_cruzados", hat=(0.92, 0.92, 0.9), mustache=True)
            if lt > 4.0:
                rounded(ctx, 700, 260, 400, 90, 20); ctx.set_source_rgb(*GOLD); ctx.fill()
                text_center(ctx, "★ JEFE REAL ★", 900, 305, 44, INK, "Inter Display", outline=0, alpha=win(lt, 4.0, 4.3))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL COCINERO MANDA", 1250, 140, win(lt, 1.2, 1.6) * (lt < 7.53), 70, GOLD, 10, -3)
        pop_text(ctx, "COBRABA MÁS QUE TÚ", 1250, 140, win(lt, 7.53, 7.9) * (lt < 12.3), 66, WHITE, 10, -3)
        pop_text(ctx, "CHUCKWAGON · 1866", 1250, 140, win(lt, 12.3, 12.7) * (lt < 20.93), 70, WHITE, 10, -3)
        stamp(ctx, "1.ª FOOD TRUCK", 1350, 240, win(lt, 20.93, 21.3), 80, RED, -6)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(1.2, S.pop(), 0.4), (4.0, S.clink(2600, 0.3), 0.4), (7.53, S.coins(4), 0.4), (12.3, S.pop(), 0.4), (13.0, S.whoosh(0.5), 0.4), (20.93, S.stamp_hit(), 0.8)]


class S02b(Scene):
    """Judías, tocino, galletas duras y café tan fuerte que flotaba una herradura. A mediodía judías. Por la noche… judías."""
    t0, t1, trans = 24.87, 40.43, "zoom"
    B = Pose(x=360, ground=920, scale=1.7)

    def jager(self, lt):
        if lt < 8.7:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("facepalm" if lt > 13.3 else "pensando", self.B, expr="aburrido" if lt > 13.3 else "pensativo"), ()

    def bg(self, ctx, lt):
        V.campamento(ctx, lt, 0.4)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 8.7:
            for i, (t, s, ic) in enumerate(((0.5, "JUDÍAS", lambda c: V.bean_plate(c, 0, 30, 0.9, lt)),
                                            (1.3, "TOCINO", lambda c: [(rounded(c, -70, -10 + k * 26, 140, 20, 8), c.set_source_rgb(0.85, 0.40, 0.35), c.fill()) for k in range(3)]),
                                            (2.2, "GALLETAS DURAS", lambda c: [(c.arc(-40 + k * 40, 30, 26, 0, 6.3), c.set_source_rgb(0.85, 0.70, 0.45), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(3), c.stroke()) for k in range(3)]))):
                card(ctx, 800 + i * 340, 400, win(lt, t, t + 0.3), s, ic, 300, 240, 32)
            if lt > 3.26:
                V.coffee_pot(ctx, 1150, 900, 1.3 * back(win(lt, 3.26, 3.6)), lt > 4.5, lt)
        else:
            for i, (t, s) in enumerate(((8.7, "MEDIODÍA"), (10.5, "NOCHE"))):
                card(ctx, 900 + i * 420, 420, win(lt, t, t + 0.3), s, lambda c: V.bean_plate(c, 0, 30, 0.9, lt), 360, 260, 36)
            stamp(ctx, "JUDÍAS", 1110, 820, win(lt, 14.2, 14.6), 120, RED, -6) if lt > 14.2 else None

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "CAFÉ CON HERRADURA FLOTANTE", 1150, 150, win(lt, 4.5, 4.9) * (lt < 8.7), 56, GOLD, 8, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.5, S.pop(), 0.4), (1.3, S.pop(), 0.4), (2.2, S.pop(), 0.4), (3.26, S.clink(1800, 0.3), 0.4), (4.5, S.clink(2400, 0.4), 0.5),
                (8.7, S.pop(), 0.4), (10.5, S.pop(), 0.4), (14.2, S.stamp_hit(), 0.9)]


class S02c(Scene):
    """Regla de oro: nunca pases a caballo cerca de la comida. Te dejaba sin postre. Que tampoco había."""
    t0, t1, trans = 40.43, 48.43, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.campamento(ctx, lt, 0.4)

    def mid(self, ctx, lt, jp):
        V.chuckwagon(ctx, 1450, 900, 0.85)
        V.bean_plate(ctx, 1150, 860, 1.0, lt)
        x = lerp(200, 900, ease(win(lt, 0.0, 2.5)))
        riding(ctx, x, 1000, lt, 0.85, 1, "feliz" if lt < 2.5 else "asustado", "chulo" if lt < 2.5 else "miedo", "feliz" if lt < 2.5 else "odio", 1.0 if lt < 2.5 else 0.0)
        if lt < 4.0:
            for k in range(6):
                u = (lt * 0.8 + k / 6) % 1
                V._ell(ctx, x - 150 - 80 * u, 980 - 60 * u, 60 + 40 * u, 30 + 20 * u)
                ctx.set_source_rgba(*V.DUST, 0.6 * (1 - u)); ctx.fill()
        if lt > 2.5:
            V.cowboy(ctx, 1150, 1000, lt, 1.6, -1, "gritando", "stop", hat=(0.92, 0.92, 0.9), mustache=True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "REGLA DE ORO", 960, 160, win(lt, 0.0, 0.3) * (lt < 3.74), 80, GOLD, 10, -3)
        stamp(ctx, "SIN POSTRE", 960, 200, win(lt, 3.74, 4.1), 100, RED, -6)
        pop_text(ctx, "(NO HABÍA POSTRE)", 960, 330, win(lt, 6.84, 7.1), 60, WHITE, 8, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.0, S.whoosh(0.8), 0.4), (2.5, S.boom(0.4), 0.4), (3.74, S.stamp_hit(), 0.8), (6.84, S.pop(300, 500), 0.4)]


# =============================================================================
# B03 · LOS COMPAÑEROS Y EL ESPAÑOL (47.8 s)
# =============================================================================
class S03a(Scene):
    """¿Vaquero de película alto y rubio? No: chavales de 18-20 años, hasta 1 de cada 4 negro, muchísimos mexicanos."""
    t0, t1, trans = 0.0, 16.23, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.45)

    def mid(self, ctx, lt, jp):
        if lt < 6.97:
            V.cowboy(ctx, 960, 980, lt, 2.4, 0, "chulo", "chulo", mustache=True, hat=(0.95, 0.95, 0.92))
            ban(ctx, 960, 500, 260, win(lt, 6.97, 7.2))
        else:
            crew(ctx, lt, [300, 560, 820, 1080, 1340, 1600], 960, 1.5, "feliz", "saludo", 1)
            if lt > 11.07:
                for k, x in enumerate((560, 1340)):
                    glow(ctx, x, 500, 140, GOLD, 0.5 * win(lt, 11.07, 11.5))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿ALTO, RUBIO, DURO?", 960, 160, win(lt, 1.63, 2.0) * (lt < 6.97), 80, WHITE, 10, -3)
        pop_text(ctx, "18-20 AÑOS", 960, 160, win(lt, 7.73, 8.1) * (lt < 11.07), 90, GOLD, 12, -3)
        pop_text(ctx, "HASTA 1 DE CADA 4: NEGRO", 960, 140, win(lt, 11.07, 11.4), 60, WHITE, 8, -3)
        pop_text(ctx, "MUCHÍSIMOS MEXICANOS", 960, 240, win(lt, 13.5, 13.8), 60, GOLD, 8, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(1.63, S.pop(), 0.4), (6.97, S.stamp_hit(), 0.6), (7.73, S.pop(), 0.4), (11.07, S.pop(), 0.4), (13.5, S.pop(), 0.4)]


class S03b(Scene):
    """El oficio lo inventaron los vaqueros mexicanos. Rodeo, rancho, bronco, mustang… lariat = la reata, buckaroo = vaquero."""
    t0, t1, trans = 16.23, 37.23, "zoom"
    B = Pose(x=300, ground=920, scale=1.6)

    def jager(self, lt):
        return pose("explicar" if lt < 8.7 else "contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.5)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 8.7:
            V.cowboy(ctx, 1200, 960, lt, 2.0, -1, "chulo", "presentar", sombrero_mex=True, skin=(0.85, 0.65, 0.45), mustache=True)
            pop_text(ctx, "VAQUEROS MEXICANOS", 1200, 160, win(lt, 0.3, 0.7), 70, GOLD, 10, -3)
            pop_text(ctx, "LOS ORIGINALES", 1200, 280, win(lt, 2.5, 2.9), 60, WHITE, 8, -3)
        else:
            pairs = [("RODEO", "RODEO"), ("RANCHO", "RANCH"), ("MESTEÑO", "MUSTANG"), ("LA REATA", "LARIAT"), ("VAQUERO", "BUCKAROO")]
            V.words_board(ctx, 1150, 200, win(lt, 8.74, 19.5), pairs)

    def ui(self, ctx, lt, jp):
        if lt > 19.5:
            stamp(ctx, "PRONUNCIADO FATAL", 1150, 900, win(lt, 19.5, 19.8), 70, RED, -6)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(0.3, S.pop(), 0.4), (2.5, S.pop(), 0.4)] + [(8.74 + i * 2.15, S.pop(500 + i * 100, 1300), 0.4) for i in range(5)] + [(19.5, S.stamp_hit(), 0.7)]


class S03c(Scene):
    """El vaquero más famoso hablaba un poco de español. Yo me siento en casa. Tostada no: sigue odiándome."""
    t0, t1, trans = 37.23, 47.8, "whip"
    B = Pose(x=560, ground=920, scale=1.9)

    def jager(self, lt):
        if lt < 7.3:
            return pose("celebrar" if lt > 5.44 else "presentar", self.B, expr="feliz"), ()
        return pose("miedo", self.B, expr="asustado"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.55)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.tostada(ctx, 1300, 920, 1.3, lt, -1, 0, "odio", True, win(lt, 8.6, 8.85) * (1 - win(lt, 9.0, 9.3)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¡OLÉ!", 560, 300, win(lt, 5.44, 5.7) * (lt < 7.3), 90, GOLD, 12, -6)
        pop_text(ctx, "TOSTADA: NO", 1300, 200, win(lt, 7.3, 7.6), 90, RED, 12, -3)
        hud(ctx, lt, "MAÑANA", 0.95)

    def sfx(self):
        return [(5.44, S.pop(900, 1600), 0.5), (7.3, S.glitch_sfx(0.3), 0.4), (8.6, S.boom(0.4), 0.5)]


# =============================================================================
# B04 · LA CARAVANA (47.2 s)
# =============================================================================
class S04a(Scene):
    """2.500 vacas de Texas a Kansas, 20-25 km al día, 2-3 meses. Sin wifi, sin podcast. Solo vacas."""
    t0, t1, trans = 0.0, 14.78, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.5, 0.3)

    def mid(self, ctx, lt, jp):
        V.herd(ctx, lt, -200, 2100, 880, 14, 0.55, 1.0, 1, 5, 0.0, (lt * 30) % 160)
        riding(ctx, 1500, 1060, lt, 0.8, 1, "aburrido" if lt > 10.0 else "feliz", "chulo", "odio", 1.0)
        if lt > 1.8:
            ctx.save(); k = back(win(lt, 1.8, 2.3)); ctx.translate(960, 330); ctx.scale(k, k)
            rounded(ctx, -420, -110, 840, 220, 20); ctx.set_source_rgba(0.96, 0.90, 0.75, 0.95); ctx.fill()
            ctx.move_to(-330, 30); ctx.curve_to(-100, -40, 100, 60, 330, -10)
            ctx.set_source_rgb(*RED); ctx.set_line_width(8); ctx.set_dash([24, 14]); ctx.stroke(); ctx.set_dash([])
            text_center(ctx, "TEXAS", -330, 80, 40, INK, "Inter Display", outline=0)
            text_center(ctx, "KANSAS", 330, 50, 40, INK, "Inter Display", outline=0)
            px = lerp(-330, 330, (lt * 0.08) % 1)
            ctx.arc(px, 30 + 10 * math.sin(px / 100), 14, 0, 6.3); ctx.set_source_rgb(*GOLD); ctx.fill()
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "2-3 MESES", 960, 130, win(lt, 9.83, 10.1) * (lt < 12.3), 80, GOLD, 10, -3)
        for i, (t, s) in enumerate(((12.3, "SIN WIFI"), (14.47 - 1.6, "SIN PODCAST"))):
            pass
        pop_text(ctx, "SIN WIFI · SIN PODCAST · SOLO VACAS", 960, 130, win(lt, 12.3, 12.6), 56, WHITE, 8, -3)
        hud(ctx, lt, "MEDIODÍA", 0.95)

    def sfx(self):
        return [(1.8, S.pop(), 0.4), (9.83, S.pop(), 0.4), (12.3, S.glitch_sfx(0.3), 0.4)]


class S04b(Scene):
    """El peor puesto: detrás de 2.500 vacas, todo el día, tragando su polvo. Y lo que no es polvo."""
    t0, t1, trans = 14.78, 26.4, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.55, 1.0)

    def mid(self, ctx, lt, jp):
        for k in range(5):
            V.longhorn(ctx, 1000 + k * 200, 900 + (k % 2) * 30, 0.9, lt, 1, 1.0)
        p = riding(ctx, 600, 1040, lt, 1.0, 1, "asco", "facepalm", "odio", 1.0)
        for k in range(8):
            u = (lt * 0.7 + k / 8) % 1
            V._ell(ctx, 1000 - 500 * u, 860 + 40 * math.sin(k), 90 + 70 * u, 50 + 30 * u)
            ctx.set_source_rgba(*V.DUST, 0.6 * (1 - u * 0.6)); ctx.fill()
        if lt > 10.2:
            from jager import v10 as V10
            V10.poo(ctx, 830, 1000, 1.0, lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "EL PEOR PUESTO", 960, 150, win(lt, 0.0, 0.3) * (lt < 4.82), 80, RED, 10, -3)
        pop_text(ctx, "TODO EL DÍA", 960, 150, win(lt, 7.9, 8.2) * (lt < 10.2), 80, WHITE, 10, -3)
        stamp(ctx, "…Y LO QUE NO ES POLVO", 960, 200, win(lt, 10.22, 10.6), 64, RED, -6)
        hud(ctx, lt, "MEDIODÍA", 0.95, 0.88, 10.3, 11.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (2.0, S.whoosh(1.5), 0.3), (7.9, S.pop(), 0.4), (10.22, S.pop(200, 400, 0.15), 0.6), (10.3, S.stamp_hit(), 0.6)]


class S04c(Scene):
    """Lo más peligroso no eran los forajidos: estampidas por un trueno y ríos crecidos. Muchos no sabían nadar."""
    t0, t1, trans = 26.4, 37.43, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        if lt < 3.23:
            V.pradera(ctx, lt, 0.55)
        elif lt < 7.0:
            V.pradera(ctx, lt, 0.0)
        else:
            V.rio(ctx, lt)

    def mid(self, ctx, lt, jp):
        if lt < 3.23:
            kid(ctx, 1300, 920, lt, 1.7, -1, "enfadado", "chulo", "dickens")
            ban(ctx, 1300, 520, 200, win(lt, 1.67, 2.0))
            riding(ctx, 500, 1000, lt, 0.9, 1, "chulo", "chulo", "odio", 0.0, bounce=False)
        elif lt < 7.0:
            if 3.3 < lt < 3.6:
                ctx.set_source_rgba(1, 1, 1, 0.8); ctx.paint()
                ctx.move_to(1300, 0); ctx.line_to(1250, 200); ctx.line_to(1320, 220); ctx.line_to(1240, 480)
                ctx.set_source_rgb(1, 0.95, 0.5); ctx.set_line_width(14); ctx.stroke()
            V.herd(ctx, lt, 600, 2200, 880, 10, 0.7, 1.0, -1, 6, 1.0, -700 * win(lt, 3.5, 7.0))
        else:
            for k in range(4):
                V.longhorn(ctx, 500 + k * 300, 930, 0.8, lt, 1, 0.3, None, 0.6)
            ctx.rectangle(0, 900, 1920, 180); ctx.set_source_rgba(0.40, 0.55, 0.62, 0.85); ctx.fill()
            p = pose("miedo", Pose(x=1500, ground=1050, scale=1.4), expr="asustado")
            draw_jager(ctx, p); cw(ctx, p)
            ctx.rectangle(1300, 930, 400, 150); ctx.set_source_rgba(0.40, 0.55, 0.62, 0.85); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿FORAJIDOS?", 1300, 160, win(lt, 0.0, 0.3) * (lt < 3.23), 80, WHITE, 10, -3)
        stamp(ctx, "¡ESTAMPIDA!", 960, 200, win(lt, 3.6, 3.9) * (lt < 7.0), 110, RED, -6)
        pop_text(ctx, "POR UN TRUENO", 960, 340, win(lt, 4.5, 4.8) * (lt < 7.0), 60, WHITE, 8, -3)
        pop_text(ctx, "RÍOS CRECIDOS", 960, 160, win(lt, 7.0, 7.3), 80, (0.5, 0.85, 1.0), 10, -3)
        pop_text(ctx, "(MUCHOS NO SABÍAN NADAR)", 960, 270, win(lt, 8.2, 8.5), 50, WHITE, 6, -3)
        hud(ctx, lt, "TARDE", 0.88, 0.8, 3.6, 4.4)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.67, S.stamp_hit(), 0.6), (3.3, S.boom(1.4), 0.9), (3.6, S.drone(3.0, 40), 0.7), (7.0, S.whoosh(0.8), 0.5)]


class S04d(Scene):
    """La mayoría no murió de un tiro, sino cayéndose del caballo o ahogados. Tostada, mírame. No me hagas esto."""
    t0, t1, trans = 37.43, 47.17, "zoom"
    B = Pose(x=560, ground=920, scale=1.9)

    def jager(self, lt):
        return pose("explicar" if lt < 6.2 else "miedo", self.B, expr="hablando" if lt < 6.2 else "asustado"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.65)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt < 6.2:
            card(ctx, 1150, 450, win(lt, 0.4, 0.7), "TIROTEO", lambda c: V.revolver(c, -40, 20, 0.9), 300, 240, 34)
            ban(ctx, 1150, 430, 120, win(lt, 1.5, 1.8))
            card(ctx, 1550, 450, win(lt, 2.4, 2.7), "CABALLO / RÍO", lambda c: V.tostada(c, -70, 80, 0.4, 0, 1), 360, 240, 34)
            check(ctx, 1700, 340, 0.8, win(lt, 3.6, 3.9))
        else:
            V.tostada(ctx, 1300, 920, 1.4, lt, -1, 0, "odio", True, 0)
            glow(ctx, 1380, 380, 200, RED, 0.3 * (0.5 + 0.5 * math.sin(lt * 6)))

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TOSTADA, MÍRAME", 1300, 160, win(lt, 6.2, 6.5), 80, WHITE, 10, -3)
        hud(ctx, lt, "TARDE", 0.8)

    def sfx(self):
        return [(0.4, S.pop(), 0.4), (1.5, S.stamp_hit(), 0.5), (2.4, S.pop(), 0.4), (3.6, S.pop(900, 1600), 0.4), (6.2, S.drone(2.5, 55), 0.4)]


# =============================================================================
# B05 · DODGE CITY (43.7 s)
# =============================================================================
class S05a(Scene):
    """Dodge City: cartel «Prohibido llevar armas». Dejas el revólver en el sheriff. Como el abrigo en el ropero, con balas."""
    t0, t1, trans = 0.0, 16.57, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.dodge_city(ctx, lt, 0.1, lt > 2.1) if lt < 8.07 else V.interior(ctx, lt, "sheriff")

    def mid(self, ctx, lt, jp):
        if lt < 8.07:
            x = lerp(-200, 500, ease(win(lt, 0.0, 2.0)))
            riding(ctx, x, 1060, lt, 0.85, 1, "feliz" if lt < 2.1 else "sorprendido", "chulo" if lt < 2.1 else "sorpresa", "odio", 1.0 if lt < 2.0 else 0.0)
        else:
            V.gun_rack(ctx, 700, 420, 1.2, 5 + (lt > 11.0))
            kid(ctx, 1100, 920, lt, 1.6, -1, "chulo", "jarras", "dickens")
            p = pose("presentar" if lt < 11.0 else "triste", Pose(x=420, ground=920, scale=1.7), expr="aburrido")
            draw_jager(ctx, p); cw(ctx, p)
            if lt < 11.0:
                hx, hy = world_joints(p)["hand_r"]
                V.revolver(ctx, hx, hy, 0.9, -0.3)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DODGE CITY", 960, 150, win(lt, 0.0, 0.3) * (lt < 2.1), 100, GOLD, 12, -3)
        pop_text(ctx, "SÍ, EN PLENO OESTE", 800, 150, win(lt, 6.2, 6.5) * (lt < 8.07), 70, WHITE, 10, -3)
        pop_text(ctx, "REVÓLVER AL SHERIFF", 960, 150, win(lt, 8.1, 8.4) * (lt < 13.6), 70, WHITE, 10, -3)
        pop_text(ctx, "ROPERO… CON BALAS", 960, 150, win(lt, 13.6, 13.9), 80, GOLD, 10, -3)
        hud(ctx, lt, "TARDE", 0.8)

    def sfx(self):
        return [(0.0, S.whoosh(0.6), 0.4), (2.1, S.stamp_hit(), 0.6), (6.2, S.pop(), 0.4), (8.1, S.pop(), 0.4), (11.0, S.clink(900, 0.3), 0.5), (13.6, S.pop(900, 1600), 0.4)]


class S05b(Scene):
    """¿Duelos al mediodía? Casi un invento del cine. Un historiador contó: unas 45 muertes en 5 pueblos en 15 años."""
    t0, t1, trans = 16.57, 36.27, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.dodge_city(ctx, lt, 0.0)

    def mid(self, ctx, lt, jp):
        if lt < 6.7:
            for k, (x, f) in enumerate(((500, 1), (1420, -1))):
                if k == 0:
                    p = pose("chulo", Pose(x=x, ground=980, scale=1.8, facing=f), expr="chulo"); draw_jager(ctx, p); cw(ctx, p)
                else:
                    V.cowboy(ctx, x, 980, lt, 1.8, f, "enfadado", "chulo", hat=(0.12, 0.12, 0.14), mustache=True)
            for k in range(3):
                x = (lt * 300 + k * 700) % 2100 - 100
                ctx.save(); ctx.translate(x, 960); ctx.rotate(lt * 4)
                ctx.arc(0, 0, 40, 0, 6.3); ctx.set_source_rgb(0.72, 0.58, 0.36); ctx.set_line_width(6); ctx.stroke()
                ctx.restore()
            if lt > 2.56:
                ban(ctx, 960, 560, 200, win(lt, 2.56, 2.9))
        else:
            ctx.save(); ctx.translate(960, 520); k = back(win(lt, 6.7, 7.1)); ctx.scale(k, k)
            rounded(ctx, -500, -280, 1000, 560, 20); ctx.set_source_rgba(0.96, 0.92, 0.80, 0.96); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            text_center(ctx, "5 PUEBLOS · 15 AÑOS", 0, -200, 50, INK, "Inter Display", outline=0)
            n = int(lerp(0, 45, ease(win(lt, 13.5, 14.8))))
            text_center(ctx, str(n) if lt > 13.5 else "?", 0, 0, 220, RED, "Inter Display", outline=0)
            text_center(ctx, "MUERTES VIOLENTAS", 0, 170, 50, INK, "Inter Display", outline=0)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿DUELO AL MEDIODÍA?", 960, 150, win(lt, 0.0, 0.3) * (lt < 2.56), 80, WHITE, 10, -3)
        pop_text(ctx, "UN INVENTO DEL CINE", 960, 150, win(lt, 2.56, 2.9) * (lt < 6.7), 80, GOLD, 10, -3)
        if lt > 17.6:
            stamp(ctx, "< 1 AL AÑO POR PUEBLO", 960, 900, win(lt, 17.6, 18.0), 64, (0.2, 0.6, 0.3), -4)
        hud(ctx, lt, "TARDE", 0.8, 0.9, 17.6, 18.4)

    def sfx(self):
        return [(0.0, S.whoosh(1.0, False), 0.4), (2.56, S.stamp_hit(), 0.6), (6.7, S.pop(), 0.4), (13.5, S.riser(1.3), 0.4), (14.8, S.boom(0.6), 0.6),
                (17.6, S.stamp_hit(), 0.7)]


class S05c(Scene):
    """No te vas a batir en duelo. Lo más peligroso de hoy está por llegar… y tiene un torno."""
    t0, t1, trans = 36.27, 43.73, "whip"
    B = Pose(x=560, ground=920, scale=1.9)

    def jager(self, lt):
        return pose("chulo" if lt < 2.7 else "miedo", self.B, expr="chulo" if lt < 2.7 else "asustado"), ()

    def bg(self, ctx, lt):
        V.dodge_city(ctx, lt, 0.2) if lt < 5.0 else V.interior(ctx, lt, "dentista")

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        if lt > 5.0:
            V.drill(ctx, 1350, 360, 1.5 * back(win(lt, 5.0, 5.4)), lt)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "…ESTÁ POR LLEGAR", 1350, 180, win(lt, 2.7, 3.0) * (lt < 5.0), 80, WHITE, 10, -3)
        stamp(ctx, "TIENE UN TORNO", 1350, 200, win(lt, 6.26, 6.6), 80, RED, -6)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(2.7, S.drone(2.0, 45), 0.4), (5.0, S.boom(0.6), 0.6), (5.2, S.riser(1.0), 0.3), (6.26, S.stamp_hit(), 0.8)]


# =============================================================================
# B06 · BAÑO Y SOMBRERO (47.6 s)
# =============================================================================
class S06a(Scene):
    """Un baño: hueles a vaca, caballo y judías. La misma bañera para varios: el primero salía limpio. El quinto… distinto."""
    t0, t1, trans = 0.0, 22.07, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.interior(ctx, lt, "barberia")

    def mid(self, ctx, lt, jp):
        if lt < 7.63:
            p = pose("facepalm", Pose(x=900, ground=920, scale=1.9), expr="asco")
            draw_jager(ctx, p); cw(ctx, p)
            for i, (t, s) in enumerate(((2.8, "VACA"), (4.0, "CABALLO"), (5.2, "JUDÍAS"))):
                pop_text(ctx, s, 1350, 300 + i * 110, win(lt, t, t + 0.3), 60, (0.5, 0.85, 0.3), 8, -3)
            for k in range(3):
                u = (lt * 0.6 + k / 3) % 1
                ctx.move_to(900 + (k - 1) * 70, 400 - 160 * u); ctx.curve_to(870 + (k - 1) * 70, 360 - 160 * u, 930 + (k - 1) * 70, 330 - 160 * u, 900 + (k - 1) * 70, 290 - 160 * u)
                ctx.set_source_rgba(0.45, 0.75, 0.2, 0.9 * (1 - u)); ctx.set_line_width(10); ctx.stroke()
        else:
            dirt = ease(win(lt, 11.4, 13.0)) if lt > 11.4 else 0
            V.bathtub(ctx, 1100, 980, 1.5, dirt, lt)
            n = 1 if lt < 11.4 else int(1 + 4 * ease(win(lt, 11.4, 12.6)))
            text_center(ctx, f"CLIENTE Nº {n}", 1100, 520, 60, WHITE, "Inter Display", outline=8)
            p = pose("feliz" if dirt < 0.5 else "asco", Pose(x=1100, ground=950, scale=1.3), expr="feliz" if dirt < 0.5 else "asco") if False else None
            ctx.save(); ctx.rectangle(0, 0, 1920, 760); ctx.clip()
            pj = pose("celebrar" if dirt < 0.5 else "miedo", Pose(x=1100, ground=1080, scale=1.5), expr="feliz" if dirt < 0.5 else "asco")
            draw_jager(ctx, pj)
            ctx.restore()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MESES SIN LAVARTE", 960, 150, win(lt, 1.63, 2.0) * (lt < 7.63), 70, WHITE, 10, -3)
        pop_text(ctx, "LA MISMA BAÑERA…", 960, 150, win(lt, 7.63, 8.0) * (lt < 9.87), 70, WHITE, 10, -3)
        pop_text(ctx, "…PARA VARIOS", 960, 150, win(lt, 9.87, 10.2) * (lt < 11.4), 80, GOLD, 10, -3)
        stamp(ctx, "SALÍA DISTINTO", 960, 200, win(lt, 13.7, 14.0), 90, RED, -6)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(1.63, S.pop(), 0.4)] + [(t, S.pop(300, 500, 0.12), 0.4) for t in (2.8, 4.0, 5.2)] + \
            [(7.63, S.whoosh(0.4), 0.4), (11.4, S.tick(), 0.4), (12.0, S.tick(), 0.4), (13.7, S.stamp_hit(), 0.8)]


class S06b(Scene):
    """Ropa y sombrero: el Stetson, de 1865. Sombra, lluvia y hasta para dar de beber al caballo. A Tostada no le gusta."""
    t0, t1, trans = 22.07, 34.1, "zoom"
    B = Pose(x=500, ground=920, scale=1.9)

    def jager(self, lt):
        if lt < 6.76:
            return pose("chulo", self.B, expr="chulo"), ()
        p = self.B.copy(expr="feliz")
        return reach(p, "r", (820, 760)), ARM_R

    def bg(self, ctx, lt):
        V.dodge_city(ctx, lt, 0.3)

    def front(self, ctx, lt, jp):
        if lt < 6.76:
            cw(ctx, jp, 160 * (1 - ease_out(win(lt, 0.2, 0.8))))
        else:
            V.jager_cowboy(ctx, jp, 0, belt=True) if False else V.bandana(ctx, world_joints(jp), jp.scale)
            hx, hy = world_joints(jp)["hand_r"]
            ctx.save(); ctx.translate(hx + 60, hy + 40); ctx.rotate(math.pi)
            V.cowboy_hat(ctx, 0, 0, 70, (0.85, 0.75, 0.55))
            ctx.restore()
            rounded(ctx, hx + 0, hy + 40, 120, 30, 10); ctx.set_source_rgb(0.4, 0.6, 0.85); ctx.fill()

    def mid(self, ctx, lt, jp):
        if lt > 6.76:
            V.tostada(ctx, 1250, 920, 1.3, lt, -1, 0, "odio", True, 0)
            if lt > 8.8:
                for k in range(5):
                    u = (lt * 2 + k / 5) % 1
                    ctx.arc(1080 - 200 * u, 650 - 80 * u + 40 * u * u, 10, 0, 6.3); ctx.set_source_rgba(0.4, 0.6, 0.85, 1 - u); ctx.fill()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "STETSON · 1865", 1300, 150, win(lt, 2.5, 2.9) * (lt < 6.76), 80, GOLD, 10, -3)
        for i, (t, s) in enumerate(((6.76, "SOMBRA ✓"), (7.6, "LLUVIA ✓"), (8.8, "BEBEDERO ✓"))):
            pop_text(ctx, s, 1500, 140 + i * 0, win(lt, t, t + 0.3) * (lt < t + 0.85 if i < 2 else 1), 64, WHITE, 8, -3)
        stamp(ctx, "TOSTADA ESCUPE", 1300, 280, win(lt, 9.8, 10.2), 60, RED, -6)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(0.2, S.whoosh(0.4), 0.4), (2.5, S.pop(), 0.4), (6.76, S.pop(), 0.4), (7.6, S.pop(), 0.4), (8.8, S.pop(), 0.4), (9.8, S.glitch_sfx(0.3), 0.5)]


class S06c(Scene):
    """En el «sombrero de diez galones» no cabían diez galones. Quizá viene del español «galón». Otra vez el español."""
    t0, t1, trans = 34.1, 47.57, "whip"
    B = Pose(x=420, ground=920, scale=1.8)

    def jager(self, lt):
        return pose("explicar" if lt < 11.0 else "doble_pulgar", self.B, expr="hablando" if lt < 11.0 else "chulo"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=8, show_meter=False)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        V.cowboy_hat(ctx, 1250, 560, 200, (0.85, 0.75, 0.55))
        if lt < 5.5:
            for k in range(10):
                u = win(lt, 0.8 + k * 0.15, 1.1 + k * 0.15)
                if u > 0:
                    x = 1000 + (k % 5) * 120; y = 860 - (k // 5) * 120
                    rounded(ctx, x - 40, y - 50, 80, 100, 10); ctx.set_source_rgb(0.5, 0.75, 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            ban(ctx, 1250, 560, 240, win(lt, 3.0, 3.3))
        else:
            ctx.rectangle(1050, 500, 400, 30); ctx.set_source_rgb(*GOLD); ctx.fill()
            ctx.arc(1250, 515, 120, 0, 6.3); ctx.set_source_rgb(*RED); ctx.set_line_width(10); ctx.stroke()

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«DIEZ GALONES»", 1250, 140, win(lt, 0.0, 0.3) * (lt < 5.5), 80, GOLD, 10, -3)
        pop_text(ctx, "GALÓN = CINTA (ESPAÑOL)", 1250, 140, win(lt, 5.5, 5.8), 64, WHITE, 10, -3)
        pop_text(ctx, "(UNA DE LAS TEORÍAS)", 1250, 240, win(lt, 6.0, 6.3), 46, WHITE, 6, -3)
        pop_text(ctx, "OTRA VEZ EL ESPAÑOL", 1250, 900, win(lt, 11.0, 11.3), 66, GOLD, 10, -3)
        hud(ctx, lt, "TARDE", 0.9)

    def sfx(self):
        return [(0.0, S.pop(), 0.4)] + [(0.8 + k * 0.15, S.pop(400 + k * 50, 900, 0.06), 0.25) for k in range(10)] + \
            [(3.0, S.stamp_hit(), 0.6), (5.5, S.pop(), 0.4), (11.0, S.pop(900, 1600), 0.5)]


# =============================================================================
# B07 · EL DENTISTA (44.6 s)
# =============================================================================
class S07a(Scene):
    """Dolor de muelas y un dentista famoso en Dodge City, 1878: John Henry «Doc» Holliday. El pistolero del O.K. Corral."""
    t0, t1, trans = 0.0, 22.53, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.interior(ctx, lt, "dentista")

    def mid(self, ctx, lt, jp):
        V.dentist_chair(ctx, 1000, 860, 1.2)
        V.drill(ctx, 1350, 360, 1.2, lt)
        doc = V.cowboy(ctx, 1500, 920, lt, 1.8, -1, "chulo" if lt < 12.3 else "picaro", "explicar_uno", "nast", hat=(0.12, 0.12, 0.14), mustache=True)
        if lt > 12.3:
            hx, hy = world_joints(doc)["hand_r"]
            V.revolver(ctx, hx, hy, 0.8, 3.0)
        p = pose("miedo" if lt > 9.0 else "facepalm", Pose(x=520, ground=920, scale=1.7), expr="asustado" if lt > 9.0 else "triste")
        draw_jager(ctx, p); cw(ctx, p)
        if lt < 9.0:
            hx, hy = world_joints(p)["head"]
            for k in range(3):
                pop_text(ctx, "AY", hx + 120 + k * 40, hy - 60 - k * 40, win(lt, 2.3 + k * 0.6, 2.6 + k * 0.6), 40, RED, 6, 10)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "DOC HOLLIDAY", 1300, 150, win(lt, 9.33, 9.7) * (lt < 12.3), 90, GOLD, 12, -3)
        pop_text(ctx, "PISTOLERO DEL O.K. CORRAL", 1150, 150, win(lt, 12.83, 13.2) * (lt < 18.4), 60, RED, 8, -3)
        stamp(ctx, "DENTISTA DE VERDAD", 1150, 230, win(lt, 18.4, 18.8), 70, (0.2, 0.6, 0.3), -5)
        hud(ctx, lt, "OCASO", 0.9)

    def sfx(self):
        return [(2.3 + k * 0.6, S.pop(300, 200), 0.4) for k in range(3)] + [(9.33, S.boom(0.6), 0.6), (12.83, S.clink(900, 0.3), 0.5), (18.4, S.stamp_hit(), 0.7)]


class S07b(Scene):
    """Anestesia básica: te sientas, abres la boca y rezas por que tenga buen día… y no lleve el revólver."""
    t0, t1, trans = 22.53, 32.1, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.interior(ctx, lt, "dentista")

    def mid(self, ctx, lt, jp):
        V.dentist_chair(ctx, 900, 860, 1.3)
        ctx.save(); ctx.translate(720, 640); ctx.rotate(-0.55)
        p = pose("miedo", Pose(x=0, ground=0, scale=1.4), expr="gritando" if lt > 3.1 else "asustado")
        draw_jager(ctx, p)
        ctx.restore()
        doc = V.cowboy(ctx, 1350, 920, lt, 1.8, -1, "picaro", "explicar_uno", "nast", hat=(0.12, 0.12, 0.14), mustache=True)
        hx, hy = world_joints(doc)["hand_r"]
        V.pliers(ctx, hx - 40, hy, 1.2, 0.2 + 0.2 * math.sin(lt * 8), 0.4)
        if lt > 7.6:
            V.revolver(ctx, 1450, 760, 0.9 * back(win(lt, 7.6, 7.9)), 0.4)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "ANESTESIA: BÁSICA", 960, 150, win(lt, 0.0, 0.3) * (lt < 3.1), 80, WHITE, 10, -3)
        pop_text(ctx, "ABRE · REZA", 960, 150, win(lt, 3.1, 3.4) * (lt < 7.6), 90, GOLD, 12, -3)
        stamp(ctx, "SIN REVÓLVER, POR FAVOR", 960, 200, win(lt, 7.64, 8.0), 60, RED, -6)
        hud(ctx, lt, "OCASO", 0.9, 0.82, 3.2, 4.0)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (3.1, S.glitch_sfx(0.5), 0.5), (3.3, S.riser(1.5), 0.3), (7.64, S.stamp_hit(), 0.7)]


class S07c(Scene):
    """O los tónicos milagrosos de los carros: curaban «todo»… porque llevaban alcohol y a veces opio. No curaban nada."""
    t0, t1, trans = 32.1, 44.6, "whip"
    B = Pose(x=420, ground=920, scale=1.8)

    def jager(self, lt):
        if lt < 8.5:
            return pose("explicar", self.B, expr="hablando"), ()
        return pose("mareado", self.B, expr="mareado"), ()

    def bg(self, ctx, lt):
        V.dodge_city(ctx, lt, 0.5)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        rounded(ctx, 1000, 560, 640, 300, 16); ctx.set_source_rgb(0.75, 0.20, 0.18); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        text_center(ctx, "DR. MILAGROS", 1320, 620, 50, GOLD, "Inter Display", outline=4)
        for k in range(5):
            V.tonic(ctx, 1080 + k * 120, 840, 0.9)
        V.cowboy(ctx, 1750, 920, lt, 1.6, -1, "picaro", "presentar", "nast", hat=(0.30, 0.20, 0.35), mustache=True)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "«CURA TODO»", 1320, 180, win(lt, 4.9, 5.2) * (lt < 6.3), 80, GOLD, 10, -3)
        pop_text(ctx, "ALCOHOL + OPIO", 1320, 180, win(lt, 6.3, 6.6) * (lt < 10.3), 80, RED, 10, -3)
        pop_text(ctx, "NO CURABA NADA", 1320, 180, win(lt, 10.3, 10.6), 80, WHITE, 10, -3)
        hud(ctx, lt, "OCASO", 0.82)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.9, S.pop(900, 1600), 0.4), (6.3, S.stamp_hit(), 0.6), (8.5, S.whoosh(1.0), 0.3), (10.3, S.pop(), 0.4)]


# =============================================================================
# B08 · CAMELLOS Y PAGA (46.5 s)
# =============================================================================
class S08a(Scene):
    """En el Oeste hubo camellos: el ejército los trajo a Texas en 1856. Asustaban caballos, olían fatal y escupían."""
    t0, t1, trans = 0.0, 26.78, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        V.desierto_arizona(ctx, lt)

    def mid(self, ctx, lt, jp):
        x = lerp(2300, 1250, ease_out(win(lt, 3.0, 6.0)))
        spit = win(lt, 18.5, 19.4) if lt < 20.9 else 0
        V.camel(ctx, x, 960, 1.3, lt, -1, 1.0 if lt < 6.0 else 0.0, spit)
        tost_x = lerp(500, -400, ease(win(lt, 16.5, 18.0))) if lt > 16.5 else 500
        riding(ctx, tost_x, 1000, lt, 0.95, 1, "flipando" if lt < 16.5 else "asustado", "sorpresa" if lt < 16.5 else "miedo", "odio", 0.0 if lt < 16.5 else 1.0, bounce=lt > 16.5)
        if lt > 20.9:
            for k in range(3):
                V.camel(ctx, 400 + k * 500, 760, 0.35, lt + k, 1 if k % 2 else -1, 1.0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿CAMELLOS?", 960, 150, win(lt, 3.1, 3.4) * (lt < 6.1), 100, GOLD, 12, -3)
        pop_text(ctx, "1856 · EJÉRCITO DE EE. UU.", 960, 150, win(lt, 6.1, 6.5) * (lt < 15.63), 60, WHITE, 8, -3)
        pop_text(ctx, "SIN AGUA · MUCHA CARGA", 960, 260, win(lt, 12.44, 12.8) * (lt < 15.63), 54, WHITE, 8, -3)
        stamp(ctx, "¡ESCUPÍAN!", 1300, 260, win(lt, 18.6, 19.0) * (lt < 20.9), 90, RED, -6)
        pop_text(ctx, "SUELTOS POR EL DESIERTO", 960, 150, win(lt, 20.9, 21.3), 64, GOLD, 10, -3)
        hud(ctx, lt, "OCASO", 0.82)

    def sfx(self):
        return [(3.0, S.whoosh(0.8), 0.4), (3.1, S.boom(0.5), 0.5), (6.1, S.pop(), 0.4), (12.44, S.pop(), 0.4), (16.5, S.whoosh(0.6), 0.5),
                (18.6, S.pop(200, 120, 0.2), 0.6), (18.6, S.stamp_hit(), 0.6), (20.9, S.pop(), 0.4)]


class S08b(Scene):
    """Si un vaquero decía que vio un camello en Arizona… probablemente no estaba borracho."""
    t0, t1, trans = 26.78, 33.57, "zoom"
    show_jager = False

    def bg(self, ctx, lt):
        V.interior(ctx, lt, "saloon")

    def mid(self, ctx, lt, jp):
        V.cowboy(ctx, 700, 920, lt, 1.8, 1, "flipando", "explicar", hat=(0.3, 0.25, 0.2), mustache=True)
        kid(ctx, 1150, 920, lt, 1.7, -1, "riendo", "encogerse", "dickens")
        if lt < 4.25:
            ctx.save(); ctx.translate(700, 260)
            rounded(ctx, -160, -110, 320, 200, 60); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()
            V.camel(ctx, 640, 330, 0.35, lt, 1)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "NO ESTABA BORRACHO", 960, 160, win(lt, 4.25, 4.6), 80, (0.2, 0.6, 0.3), -5)
        hud(ctx, lt, "OCASO", 0.82)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (4.25, S.stamp_hit(), 0.8)]


class S08c(Scene):
    """Cae la noche: paga de 30 dólares al mes. Hotel con chinches… o tu manta, tus vacas y Tostada, que sigue odiándote."""
    t0, t1, trans = 33.57, 46.52, "whip"
    show_jager = False

    def bg(self, ctx, lt):
        if lt < 4.6:
            V.dodge_city(ctx, lt, 1.0)
        elif lt < 7.23:
            V.interior(ctx, lt, "hotel")
        else:
            V.campamento(ctx, lt, 0.0)

    def mid(self, ctx, lt, jp):
        if lt < 4.6:
            V.money(ctx, 960, 520, 1.6 * back(win(lt, 1.2, 1.6)), "30 $/MES")
            p = pose("celebrar", Pose(x=500, ground=920, scale=1.8), expr="estrella")
            draw_jager(ctx, p); cw(ctx, p)
        elif lt < 7.23:
            for k in range(12):
                V.bedbug(ctx, 950 + (k * 97) % 660, 650 + (k * 53) % 140, 1.4, lt + k)
            p = pose("rascarse", Pose(x=600, ground=920, scale=1.8), expr="asco")
            draw_jager(ctx, p); cw(ctx, p)
        else:
            V.blanket(ctx, 700, 970, 460, 60)
            p = pose("triste", Pose(x=700, ground=930, scale=1.8), expr="triste")
            draw_jager(ctx, p); cw(ctx, p)
            V.tostada(ctx, 1350, 960, 1.2, lt, -1, 0, "odio", True, 0)
            V.herd(ctx, lt, 1500, 1950, 820, 4, 0.5, 0.0, -1, 9)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "TU PAGA", 960, 170, win(lt, 1.2, 1.5) * (lt < 4.6), 90, GOLD, 12, -3)
        pop_text(ctx, "HOTEL CON CHINCHES", 960, 150, win(lt, 4.6, 4.9) * (lt < 7.23), 70, RED, 10, -3)
        pop_text(ctx, "TOSTADA SIGUE ODIÁNDOTE", 960, 150, win(lt, 11.5, 11.8), 64, WHITE, 10, -3)
        hud(ctx, lt, "NOCHE", 0.82, night=True)

    def sfx(self):
        return [(1.2, S.coins(5), 0.5), (4.6, S.glitch_sfx(0.3), 0.4), (7.23, S.whoosh(0.5), 0.4), (11.5, S.pop(300, 200), 0.4)]


# =============================================================================
# VEREDICTO (47.0 s)
# =============================================================================
class V_Recuento(Scene):
    """Suelo, nanas, judías ×3, polvo, pistola en el ropero y el sillón de Doc Holliday."""
    t0, t1, trans = 0.0, 13.4, "open"
    B = Pose(x=340, ground=920, scale=1.7)
    ITEMS = [(1.4, "DORMIR EN EL SUELO", lambda c, lt: V.saddle_pillow(c, 0, 30, 0.7)),
             (3.2, "NANAS A UNA VACA", lambda c, lt: V.music_notes(c, -20, 80, lt, 2)),
             (5.0, "JUDÍAS ×3", lambda c, lt: V.bean_plate(c, 0, 30, 0.8, lt, False)),
             (6.6, "POLVO", lambda c, lt: (V._ell(c, 0, 20, 80, 50), c.set_source_rgba(*V.DUST, 0.9), c.fill())),
             (8.4, "PISTOLA AL ROPERO", lambda c, lt: V.revolver(c, -30, 20, 0.8)),
             (10.4, "DOC HOLLIDAY", lambda c, lt: V.pliers(c, 0, 20, 0.7, 0.3))]

    def jager(self, lt):
        return pose("contar", self.B, expr="hablando"), ()

    def bg(self, ctx, lt):
        V.pradera(ctx, lt, 0.9)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        for i, (t, s, ic) in enumerate(self.ITEMS):
            card(ctx, 820 + (i % 3) * 370, 340 + (i // 3) * 330, win(lt, t, t + 0.3), s, lambda c, ic=ic: ic(c, lt), 340, 270, 30)
            check(ctx, 950 + (i % 3) * 370, 230 + (i // 3) * 330, 0.7, win(lt, t + 0.3, t + 0.6))

    def ui(self, ctx, lt, jp):
        hud(ctx, lt, "NOCHE", 0.82, night=True)

    def sfx(self):
        return [(t, S.pop(500 + i * 90, 1300), 0.4) for i, (t, _, _) in enumerate(self.ITEMS)]


class V_Veredicto(Scene):
    """¿Sobrevivirías? Probablemente sí: no por desenfundar rápido, sino por no caerte del caballo y saber nadar. Menos tiroteo, más vaca."""
    t0, t1, trans = 13.4, 26.9, "zoom"
    B = Pose(x=480, ground=920, scale=1.9)

    def jager(self, lt):
        if lt < 1.2:
            return pose("pensando", self.B, expr="pensativo"), ()
        return pose("celebrar" if lt < 2.6 else "explicar", self.B, expr="estrella" if lt < 2.6 else "hablando"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=8, show_meter=False)

    def front(self, ctx, lt, jp):
        cw(ctx, jp)

    def mid(self, ctx, lt, jp):
        if 2.6 < lt < 8.4:
            card(ctx, 1150, 450, win(lt, 2.6, 2.9), "DESENFUNDAR", lambda c: V.revolver(c, -30, 20, 0.8), 330, 240, 32)
            ban(ctx, 1150, 430, 110, win(lt, 3.6, 3.9))
            card(ctx, 1560, 450, win(lt, 4.6, 4.9), "NO CAERTE + NADAR", lambda c: V.tostada(c, -70, 80, 0.4, 0, 1, 0, "feliz"), 400, 240, 30)
            check(ctx, 1720, 340, 0.8, win(lt, 5.6, 5.9))
        elif lt >= 8.4:
            for k in range(6):
                V.longhorn(ctx, 900 + (k % 3) * 330, 700 + (k // 3) * 260, 0.8, lt, -1, 0)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "¿SOBREVIVIRÍAS?", 1300, 170, win(lt, 0.0, 0.3) * (lt < 1.2), 100, WHITE, 12, -3)
        stamp(ctx, "PROBABLEMENTE SÍ", 1300, 200, win(lt, 1.23, 1.6) * (lt < 8.4), 90, (0.2, 0.6, 0.3), -5)
        pop_text(ctx, "MENOS TIROTEO…", 1300, 160, win(lt, 8.4, 8.7), 70, WHITE, 10, -3)
        stamp(ctx, "…MÁS VACA", 1300, 280, win(lt, 11.43, 11.8), 100, GOLD, -6)
        hud(ctx, lt, "NOCHE", 0.82, night=True)

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.23, S.stamp_hit(), 0.8), (2.6, S.pop(), 0.4), (3.6, S.stamp_hit(), 0.5), (4.6, S.pop(), 0.4), (5.6, S.pop(900, 1600), 0.4),
                (8.4, S.pop(), 0.4), (11.43, S.stamp_hit(), 0.8), (11.6, S.pop(150, 120, 0.4), 0.5)]


class V_CTA(Scene):
    """Like más rápido que un pistolero, suscríbete sin dejar el revólver, elige capítulo. ¿Le caigo bien a Tostada? No."""
    t0, t1, trans = 26.9, 47.0, "whip"
    B = Pose(x=480, ground=920, scale=1.9)

    def jager(self, lt):
        if lt < 4.27:
            p = self.B.copy(expr="feliz")
            return reach(p, "r", (lerp(760, 1100, ease(win(lt, 0.3, 0.9))), 520)).copy(hand_r="dedo"), ARM_R
        if lt < 7.7:
            p = self.B.copy(expr="picaro")
            return reach(p, "r", (lerp(760, 1180, ease(win(lt, 4.5, 5.1))), 560)).copy(hand_r="dedo"), ARM_R
        if lt < 14.27:
            return pose("pensando", self.B, expr="picaro"), ()
        if lt < 18.27:
            return pose("enamorado", self.B, expr="enamorado"), ()
        return pose("miedo", self.B.copy(x=lerp(480, 380, ease(win(lt, 18.3, 18.6)))), expr="asustado"), ()

    def bg(self, ctx, lt):
        F.plato(ctx, lt, number=8, show_meter=False) if lt < 14.27 else V.pradera(ctx, lt, 0.9)

    def front(self, ctx, lt, jp):
        cw(ctx, jp, 30 * win(lt, 18.27, 18.4) * (1 - win(lt, 18.5, 18.8)))

    def mid(self, ctx, lt, jp):
        if lt < 4.27:
            P.like_button(ctx, 1200, 520, win(lt, 0.0, 0.3), win(lt, 0.9, 1.1))
        elif lt < 7.7:
            P.sub_button(ctx, 1280, 560, win(lt, 4.27, 4.6), win(lt, 5.0, 5.2))
        elif lt < 14.27:
            for i, s in enumerate(("JAPÓN SAMURÁI", "ANTIGUA GRECIA", "REVOLUCIÓN FRANCESA")):
                u = back(win(lt, 9.2 + i * 0.9, 9.6 + i * 0.9))
                if u <= 0:
                    continue
                ctx.save(); ctx.translate(980 + i * 330, 560); ctx.scale(u, u)
                rounded(ctx, -160, -60, 320, 120, 24); ctx.set_source_rgb(0.96, 0.92, 0.80); ctx.fill_preserve()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                text_center(ctx, s, 0, 14, 28, INK, "Inter Display", outline=0)
                ctx.restore()
        else:
            mood = "feliz" if lt < 18.27 else "odio"
            V.tostada(ctx, 1250, 920, 1.3, lt, -1, 0, mood, True, win(lt, 18.27, 18.45) * (1 - win(lt, 18.6, 18.9)))
            if lt < 18.27:
                for k in range(3):
                    u = (lt * 0.8 + k / 3) % 1
                    from jager.fx import heart
                    heart(ctx, 900 + k * 60, 500 - 100 * u, 0.6, alpha=1 - u)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "MÁS RÁPIDO QUE UN PISTOLERO", 1250, 300, win(lt, 1.0, 1.4) * (lt < 4.27), 50, GOLD, 8, -3)
        pop_text(ctx, "SIN DEJAR EL REVÓLVER", 1280, 340, win(lt, 5.2, 5.6) * (lt < 7.7), 54, GOLD, 8, -3)
        pop_text(ctx, "PRÓXIMO «¿SOBREVIVIRÍAS…?»", 1300, 300, win(lt, 7.7, 8.1) * (lt < 14.27), 60, WHITE, 8, -3)
        pop_text(ctx, "JAGER", 1300, 200, win(lt, 14.27, 14.6), 110, GOLD, 12, -4)
        stamp(ctx, "NO.", 1250, 300, win(lt, 18.27, 18.5), 140, RED, -8)
        if lt > 19.5:
            ctx.set_source_rgba(0, 0, 0, win(lt, 19.5, 20.1)); ctx.paint()

    def sfx(self):
        return [(0.0, S.pop(), 0.4), (1.0, S.pop(900, 1600), 0.6), (4.27, S.pop(), 0.4), (5.0, S.pop(900, 1600), 0.6)] + \
            [(9.2 + i * 0.9, S.pop(500 + i * 100, 1200), 0.4) for i in range(3)] + [(14.27, S.boom(0.5), 0.4), (18.27, S.boom(0.5), 0.6), (18.3, S.stamp_hit(), 0.9)]


BLOQUES = {
    "gancho": ("salida/voz15/b00_gancho.mp3", "salida/v15_gancho.mp4", [G_Despierta(), G_Vaquero(), G_Avance(), G_Tostada()]),
    "b01": ("salida/voz15/b01.mp3", "salida/v15_b01.mp4", [S01a(), S01b()]),
    "b02": ("salida/voz15/b02.mp3", "salida/v15_b02.mp4", [S02a(), S02b(), S02c()]),
    "b03": ("salida/voz15/b03.mp3", "salida/v15_b03.mp4", [S03a(), S03b(), S03c()]),
    "b04": ("salida/voz15/b04.mp3", "salida/v15_b04.mp4", [S04a(), S04b(), S04c(), S04d()]),
    "b05": ("salida/voz15/b05.mp3", "salida/v15_b05.mp4", [S05a(), S05b(), S05c()]),
    "b06": ("salida/voz15/b06.mp3", "salida/v15_b06.mp4", [S06a(), S06b(), S06c()]),
    "b07": ("salida/voz15/b07.mp3", "salida/v15_b07.mp4", [S07a(), S07b(), S07c()]),
    "b08": ("salida/voz15/b08.mp3", "salida/v15_b08.mp4", [S08a(), S08b(), S08c()]),
    "b99": ("salida/voz15/b99_veredicto.mp3", "salida/v15_b99.mp4", [V_Recuento(), V_Veredicto(), V_CTA()]),
}

if __name__ == "__main__":
    main(BLOQUES)
