"""Gancho del vídeo 1 (33 s) con fondos, escenas, cámara, transiciones,
personajes secundarios, efectos y sonido.

Uso: python3 tools/gancho_v2.py [audio_voz] [salida.mp4] [--preview]
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Animador, Pose, draw_jager, pose, walk, walk_offset, world_joints  # noqa: E402
from jager import audio as sfx  # noqa: E402
from jager import fondos as F  # noqa: E402
from jager.anim import VideoWriter  # noqa: E402
from jager.extras import carry_box, draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, camera, chip, coins_arc, ease, ease_out, flash,  # noqa: E402
                      glitch, glow, lerp, pop_text, shake_offset, stamp, text_center, vignette,
                      whip, win, zoom_through)
from jager.voz import mouth_track  # noqa: E402

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
VOICE = ARGS[0] if ARGS else "salida/voz/gancho_manu_toma1.mp3"
OUT = ARGS[1] if len(ARGS) > 1 else "salida/gancho_v2.mp4"
PREVIEW = "--preview" in sys.argv
W, H, FPS = 1920, 1080, 30
TOTAL = 33.4
TR = 0.32          # duración de las transiciones


def shadow(ctx, x, y, w=120, a=0.18):
    ctx.save(); ctx.translate(x, y); ctx.scale(w, w * 0.15)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, a); ctx.fill()


def beat(lt, beats):
    """beats: [(desde, nombre_pose, {extras})] -> pose de la escena en lt."""
    cur = beats[0]
    for b in beats:
        if lt >= b[0]:
            cur = b
    return cur[1], cur[2] if len(cur) > 2 else {}


class Scene:
    t0 = 0.0
    t1 = 0.0
    trans = "whip"
    base = Pose()
    jager_screen = False      # Jager fuera de la cámara (encima del decorado)
    beats = [(0, "reposo")]

    def cam(self, lt):
        return 960, 540, 1.0, (0.0, 0.0)

    def bg(self, ctx, lt):
        pass

    def mid(self, ctx, lt):
        pass

    def fg(self, ctx, lt):
        pass

    def ui(self, ctx, lt):
        pass

    def jager(self, lt):
        name, kw = beat(lt, self.beats)
        return pose(name, self.base, **kw)


# ---------------------------------------------------------------------------
class Boston(Scene):
    t0, t1, trans = 0.0, 5.85, "open"
    base = Pose(x=600, ground=860, scale=1.9)
    beats = [(0, "senalar", dict(expr="picaro")), (2.4, "explicar", dict(expr="neutral")),
             (4.35, "encogerse", dict(expr="triste"))]

    def cam(self, lt):
        z = lerp(1.22, 1.0, ease_out(win(lt, 0, 0.5))) + 0.06 * ease(win(lt, 0.5, 5.8))
        return lerp(960, 1000, ease(win(lt, 0, 5.8))), 540, z, shake_offset(lt, 7 * win(lt, 4.75, 4.8) * (1 - win(lt, 4.8, 5.1)))

    def bg(self, ctx, lt):
        F.boston(ctx, lt)

    def mid(self, ctx, lt):
        paying = lt > 4.3
        p = Pose(x=1560, ground=860, scale=1.75, facing=-1, expr="enfadado")
        if paying:
            p = pose("senalar_izq", p, hand_l="abierta", expr="enfadado")
        else:
            p = pose("jarras", p)
        draw_extra(ctx, p, "puritano")
        F.edict(ctx, 1010, 95, win(lt, 1.5, 2.5), lt)

    def fg(self, ctx, lt):
        coins_arc(ctx, lt, 4.45, (640, 690), (1470, 620), n=7, dur=0.75, height=200)
        F.boston_fg(ctx, lt)

    def ui(self, ctx, lt):
        chip(ctx, "BOSTON, 1659", "colonia de Massachusetts", 60, 60, win(lt, 0.2, 1.0))
        stamp(ctx, "MULTA", 1180, 860, win(lt, 4.75, 5.5), 110, RED, -9, "5 chelines")


class Islandia(Scene):
    t0, t1, trans = 5.85, 10.4, "whip"
    base = Pose(x=560, ground=900, scale=1.9)
    beats = [(0, "explicar", dict(look_x=0.6)), (1.5, "miedo", dict(look_x=1.0)),
             (3.3, "senalarse", dict(expr="nervioso", look_y=0.8))]

    def _cat(self, lt):
        rise = ease_out(win(lt, 0.3, 1.5))
        eyes = win(lt, 1.4, 1.6)
        if 3.4 < lt < 3.55:
            eyes = 0.1                                       # parpadeo del gato
        lunge = back(win(lt, 2.35, 2.75)) * (1 - 0.6 * win(lt, 3.3, 4.2))
        return rise, eyes, -6 * lunge, 1 + 0.28 * lunge

    def cam(self, lt):
        sh = 16 * win(lt, 2.35, 2.45) * (1 - win(lt, 2.45, 3.1))
        return 960, 540, 1.0 + 0.05 * ease(win(lt, 0, 4.5)), shake_offset(lt, sh, 3)

    def bg(self, ctx, lt):
        rise, eyes, lean, sc = self._cat(lt)
        F.islandia(ctx, lt, rise, eyes, lean, sc)

    def fg(self, ctx, lt):
        ctx.set_source_rgba(0.04, 0.06, 0.22, 0.22)      # luz de noche sobre Jager
        ctx.paint()
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt):
        chip(ctx, "ISLANDIA", "Jólakötturinn · el Gato de Navidad", 60, 60, win(lt, 0.2, 1.0), 700)
        pop_text(ctx, "¡ÑAM!", 1500, 260, win(lt, 2.45, 3.2), 120, GOLD, 12, -8)
        pop_text(ctx, "¿ROPA NUEVA?", 560, 210, win(lt, 3.35, 4.0), 64, (1, 1, 1), 10, 4)


class Santa(Scene):
    t0, t1, trans = 10.4, 12.7, "zoom"
    base = Pose(x=520, ground=900, scale=1.9)
    beats = [(0, "presentar", dict(expr="picaro", look_x=0.8)),
             (1.6, "flipando", dict(look_x=0.8))]

    def cam(self, lt):
        return lerp(960, 1050, ease(win(lt, 0, 2.3))), 540, 1.0 + 0.08 * ease(win(lt, 0, 2.3)), (0, 0)

    def bg(self, ctx, lt):
        F.escenario_rojo(ctx, lt)

    def mid(self, ctx, lt):
        xray = lt > 1.65
        p = Pose(x=1300, ground=900, scale=2.0, expr="feliz")
        p = pose("saludo_doble" if not xray else "sorpresa", p)
        wave = math.sin(lt * 10) * 18
        p = p.copy(arm_r_lo=p.arm_r_lo + wave, arm_l_lo=p.arm_l_lo - wave)
        if xray:
            ctx.save()
            ctx.set_source_rgba(0.1, 0.9, 0.6, 0.18 + 0.1 * math.sin(lt * 30))
            ctx.rectangle(1040, 300, 520, 620); ctx.fill()
            ctx.restore()
            draw_extra(ctx, p, "esqueleto")
        else:
            draw_extra(ctx, p, "santa")

    def ui(self, ctx, lt):
        chip(ctx, "PAPÁ NOEL", "el señor gordo de rojo", 60, 60, win(lt, 0.15, 0.9))
        pop_text(ctx, "¡JO, JO, JO!", 1300, 250, win(lt, 0.3, 1.0) * (lt < 1.6), 72, (1, 1, 1), 10, 5)
        if lt > 1.65:
            pop_text(ctx, "RAYOS X", 1300, 230, win(lt, 1.65, 2.0), 64, (0.4, 1, 0.75), 10, -4)
        flash(ctx, W, H, 0.7 * (1 - win(lt, 1.62, 1.85)) * (lt > 1.62), (0.6, 1, 0.8))


class Mapa(Scene):
    t0, t1, trans = 12.7, 14.7, "whip"
    base = Pose(x=1720, ground=1050, scale=1.25)
    jager_screen = True
    beats = [(0, "senalar_izq", dict(expr="sorprendido"))]

    def cam(self, lt):
        u = ease(win(lt, 0.25, 1.85))
        x, y, _ = F.route_at(win(lt, 0.25, 1.85))
        return lerp(1150, x, 0.6) if u > 0 else 1150, lerp(560, y, 0.5), 1.35, (0, 0)

    def bg(self, ctx, lt):
        F.mapa(ctx, lt, ease(win(lt, 0.25, 1.85)), (win(lt, 0.0, 0.6), win(lt, 1.5, 2.0)))

    def ui(self, ctx, lt):
        chip(ctx, "DE MYRA A BARI", "los restos viajan en barco", 60, 60, win(lt, 0.1, 0.8))
        stamp(ctx, "1087", 1660, 200, win(lt, 0.5, 1.2), 100, RED, 8, "el gran robo")


class Cripta(Scene):
    t0, t1, trans = 14.7, 18.05, "whip"
    base = Pose(x=430, ground=870, scale=1.9)
    beats = [(0, "flipando", dict(look_x=1.0)), (2.37, "encogerse", dict(expr="chulo"))]

    def cam(self, lt):
        z = 1.0 + 0.04 * ease(win(lt, 0, 2.3))
        if lt > 2.37:                                       # zoom golpe en «Literal»
            k = ease_out(win(lt, 2.37, 2.55))
            j = world_joints(self.jager(lt))["head"]
            return lerp(960, j[0] + 120, k), lerp(540, j[1] + 60, k), lerp(z, 1.75, k), \
                shake_offset(lt, 8 * (1 - win(lt, 2.4, 2.8)))
        return 960, 540, z, (0, 0)

    def bg(self, ctx, lt):
        F.cripta(ctx, lt, 1.0)

    def mid(self, ctx, lt):
        ph = lt * 0.9
        x = 1500 - walk_offset(ph, scale=1.6)
        front = walk(Pose(x=x, ground=870, scale=1.6), ph, -1)
        back_ = walk(Pose(x=x + 230, ground=870, scale=1.6), ph + 0.5, -1)
        front = front.copy(arm_l_up=40, arm_l_lo=10, arm_r_up=40, arm_r_lo=10, expr="neutral")
        back_ = back_.copy(arm_l_up=-40, arm_l_lo=-10, arm_r_up=-40, arm_r_lo=-10)
        jf, jb = world_joints(front), world_joints(back_)
        draw_extra(ctx, back_, "marinero2")
        carry_box(ctx, jf["hand_r"], jb["hand_l"])
        draw_extra(ctx, front, "marinero")

    def ui(self, ctx, lt):
        chip(ctx, "BARI, ITALIA", "basílica de San Nicolás", 60, 60, win(lt, 0.15, 0.9))
        pop_text(ctx, "shhh...", 1250, 420, win(lt, 0.6, 1.2) * (lt < 2.3), 54, (1, 1, 1), 8, -6)
        stamp(ctx, "LITERAL.", 1350, 560, win(lt, 2.4, 3.0), 120, RED, -6)


class Insta(Scene):
    t0, t1, trans = 18.05, 21.95, "whip_left"
    base = Pose(x=560, ground=900, scale=1.9)
    beats = [(0, "presentar", dict(expr="feliz", look_x=0.9)),
             (2.5, "encogerse", dict(expr="picaro"))]

    def cam(self, lt):
        return 960, 540, 1.0 + 0.05 * ease(win(lt, 0, 3.9)), (0, 0)

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)
        F.phone(ctx, lt, 0, likes=int(1200 + 9800 * ease(win(lt, 0.2, 3.6))))

    def ui(self, ctx, lt):
        chip(ctx, "LA NAVIDAD «PERFECTA»", "con filtro", 60, 60, win(lt, 0.15, 0.9), 720)


class InstaReal(Scene):
    t0, t1, trans = 21.95, 23.65, "glitch"
    base = Pose(x=560, ground=900, scale=1.9)
    beats = [(0, "senalarse", dict(expr="picaro"))]

    def cam(self, lt):
        return 960, 540, 1.05, shake_offset(lt, 5 * (1 - win(lt, 0, 0.6)), 9)

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 1)
        F.phone(ctx, lt, 1, likes=0)

    def ui(self, ctx, lt):
        pop_text(ctx, "LA DE VERDAD", 560, 170, win(lt, 0.15, 0.6), 96, RED, 12, -5)


class Plato(Scene):
    t0, t1, trans = 23.65, 27.45, "whip"
    base = Pose(x=640, ground=900, scale=2.0)
    beats = [(0, "contar", dict(expr="hablando")), (1.5, "explicar", dict()),
             (3.0, "miedo", dict(look_x=0.8))]

    def number(self, lt):
        return 10 - int(9 * win(lt, 0.35, 2.0) - 1e-6) if lt > 0.35 else 10

    def cam(self, lt):
        return 960, 540, 1.0 + 0.06 * ease(win(lt, 0, 3.8)), shake_offset(lt, 6 * win(lt, 3.0, 3.1) * (1 - win(lt, 3.1, 3.6)), 4)

    def bg(self, ctx, lt):
        F.plato(ctx, lt, ease(win(lt, 1.55, 3.45)), self.number(lt))

    def ui(self, ctx, lt):
        pop_text(ctx, "10 SECRETOS OSCUROS", 960, 140, win(lt, 0.15, 0.6), 96, GOLD, 12, -2)


class Calendario(Scene):
    t0, t1, trans = 27.45, TOTAL, "flash"
    base = Pose(x=560, ground=900, scale=2.0)
    beats = [(0, "senalar_arriba", dict(expr="picaro")), (1.0, "senalar", dict(expr="hablando")),
             (3.55, "chulo", dict(expr="chulo"))]

    def cam(self, lt):
        if lt > 4.4:                                         # se acerca a la cara de Jager
            k = ease(win(lt, 4.4, 5.6))
            j = world_joints(self.jager(lt))["head"]
            return lerp(960, j[0] + 60, k), lerp(540, j[1] + 40, k), lerp(1.0, 2.3, k), (0, 0)
        sh = 12 * win(lt, 1.5, 1.6) * (1 - win(lt, 1.6, 2.1)) + 10 * win(lt, 3.65, 3.75) * (1 - win(lt, 3.75, 4.3))
        return 960, 540, 1.0, shake_offset(lt, sh, 5)

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, win(lt, 3.6, 4.4))
        y = lerp(-520, 470, back(win(lt, 0.95, 1.55), 1.3))
        F.calendar(ctx, 1330, y, 1.0, lt, win(lt, 1.9, 2.7), win(lt, 3.65, 4.3))

    def ui(self, ctx, lt):
        stamp(ctx, "Nº 1", 1640, 160, win(lt, 2.0, 2.6), 90, RED, 10)
        vignette(ctx, W, H, 0.35 + 0.5 * win(lt, 3.6, 5.4))
        if lt > 5.55:
            a = win(lt, 5.55, 5.75)
            ctx.set_source_rgba(0, 0, 0, a); ctx.paint()
            pop_text(ctx, "NO TE VA A GUSTAR...", 960, 540, win(lt, 5.6, 5.9), 92, RED, 0)


SCENES = [Boston(), Islandia(), Santa(), Mapa(), Cripta(), Insta(), InstaReal(), Plato(),
          Calendario()]


# ---------------------------------------------------------------------------
def scene_at(t):
    for i, s in enumerate(SCENES):
        if s.t0 <= t < s.t1:
            return i
    return len(SCENES) - 1


def render(sc, lt, jp, surf):
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    cx, cy, z, sh = sc.cam(lt)
    ctx.save()
    camera(ctx, W, H, cx, cy, z, 0, sh)
    sc.bg(ctx, lt)
    sc.mid(ctx, lt)
    if not sc.jager_screen:
        shadow(ctx, world_joints(jp)["hip"][0], jp.ground + 4, 120 * jp.scale / 1.9)
        draw_jager(ctx, jp)
    sc.fg(ctx, lt)
    ctx.restore()
    if sc.jager_screen:
        glow(ctx, jp.x, jp.ground - 150, 260, (1, 1, 1), 0.5)
        draw_jager(ctx, jp)
    sc.ui(ctx, lt)


def build_audio(path):
    ev = []
    add = lambda t, s, g=1.0: ev.append((t, s, g))  # noqa: E731
    add(0.0, sfx.whoosh(0.4), 0.7); add(0.25, sfx.pop(), 0.6); add(1.5, sfx.whoosh(0.5, False), 0.35)
    add(4.45, sfx.coins(7), 0.9); add(4.75, sfx.stamp_hit(), 0.9)
    add(5.7, sfx.whoosh(), 0.8); add(6.05, sfx.pop(), 0.6); add(6.4, sfx.cat_growl(), 0.8)
    add(8.2, sfx.boom(), 0.9); add(8.3, sfx.pop(300, 900, 0.12), 0.6); add(9.2, sfx.pop(700, 1500), 0.5)
    add(9.3, sfx.riser(1.1), 0.6); add(10.4, sfx.boom(0.9), 0.5); add(10.55, sfx.pop(), 0.6)
    add(10.7, sfx.pop(600, 1600), 0.5); add(12.05, sfx.glitch_sfx(0.35), 0.8)
    add(12.55, sfx.whoosh(), 0.8); add(13.2, sfx.stamp_hit(), 0.9); add(14.2, sfx.pop(), 0.5)
    add(14.55, sfx.whoosh(), 0.8); add(14.85, sfx.pop(), 0.6); add(15.3, sfx.pop(900, 400), 0.4)
    add(17.07, sfx.stamp_hit(), 1.0); add(17.07, sfx.boom(0.8), 0.6)
    add(17.9, sfx.whoosh(0.4, False), 0.8); add(18.2, sfx.pop(), 0.6)
    for k in range(6):
        add(18.6 + k * 0.5, sfx.pop(1200, 1800, 0.05), 0.25)
    add(21.95, sfx.glitch_sfx(0.45), 1.0); add(22.1, sfx.boom(0.9), 0.6); add(22.15, sfx.pop(), 0.6)
    add(23.5, sfx.whoosh(), 0.8); add(23.8, sfx.pop(), 0.6)
    for k in range(9):
        add(24.0 + k * 0.185, sfx.tick(), 0.8)
    add(25.2, sfx.riser(2.1), 0.7); add(26.65, sfx.boom(0.9), 0.6)
    add(27.3, sfx.whoosh(), 0.8); add(28.4, sfx.whoosh(0.5, False), 0.7); add(29.0, sfx.boom(), 1.0)
    add(29.35, sfx.whoosh(0.5), 0.3); add(29.45, sfx.stamp_hit(), 0.7)
    add(31.1, sfx.boom(), 1.0); add(31.1, sfx.glitch_sfx(0.5), 0.7); add(32.95, sfx.boom(1.4), 0.9)
    beds = [(5.85, sfx.drone(4.6, 49), 1.0), (21.95, sfx.drone(1.7, 41), 1.0),
            (27.45, sfx.drone(5.9, 44), 1.0)]
    return sfx.mix(VOICE, ev, path, TOTAL, music=sfx.music_box(TOTAL), beds=beds)


def main():
    wav = os.path.splitext(OUT)[0] + "_mezcla.wav"
    build_audio(wav)
    track = mouth_track(VOICE, FPS)
    anim = Animador()
    last = {}
    cur = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    prev = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    vw = VideoWriter(OUT, W, H, FPS, audio=wav)
    frames = range(0, int(TOTAL * FPS), 10 if PREVIEW else 1)
    last_i = -1
    for f in frames:
        t = f / FPS
        i = scene_at(t)
        sc = SCENES[i]
        lt = t - sc.t0
        if i != last_i:
            anim.cut()
            last_i = i
        m = float(track[f]) if f < len(track) else 0.0
        jp = anim.step(sc.jager(lt).copy(mouth_open=m), 1 / FPS)
        last[i] = jp
        render(sc, lt, jp, cur)
        out = vw.context()
        if lt < TR and sc.trans != "open" and i > 0:
            ps = SCENES[i - 1]
            render(ps, t - ps.t0, last.get(i - 1, jp), prev)
            u = lt / TR
            if sc.trans == "whip":
                whip(out, prev, cur, u, W, 1)
            elif sc.trans == "whip_left":
                whip(out, prev, cur, u, W, -1)
            elif sc.trans == "zoom":
                zoom_through(out, prev, cur, u, W, H)
            elif sc.trans == "glitch":
                glitch(out, cur if u > 0.5 else prev, t, 1 - abs(u - 0.5) * 2 + 0.3, W, H, f)
            elif sc.trans == "flash":
                out.set_source_surface(cur if u > 0.5 else prev, 0, 0); out.paint()
                flash(out, W, H, 1 - abs(u - 0.5) * 2)
        else:
            out.set_source_surface(cur, 0, 0)
            out.paint()
            if sc.trans == "open" and lt < 0.25:
                out.set_source_rgba(0, 0, 0, 1 - lt / 0.25); out.paint()
        vw.write()
    vw.close()
    print("ok", OUT)


if __name__ == "__main__":
    main()
