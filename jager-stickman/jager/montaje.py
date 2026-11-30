"""Motor de montaje: escenas -> vídeo con voz, transiciones, efectos y música.

Cada bloque del vídeo define una lista de Scene (con t0/t1 en segundos del
audio del bloque) y llama a montar(...)."""
from __future__ import annotations

import math
import os

import cairo

from . import audio as sfx
from .anim import VideoWriter
from .fisica import Animador
from .fx import camera, flash, glitch, whip, zoom_through
from .rig import Pose, draw_jager, world_joints
from .voz import mouth_track

W, H, FPS = 1920, 1080, 30
TR = 0.32
MUSIC = "caja_musica"   # estilo de música del vídeo (ver audio.MUSICAS)


def shadow(ctx, x, y, w=120, a=0.18):
    ctx.save(); ctx.translate(x, y); ctx.scale(w, w * 0.15)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, a); ctx.fill()


class Scene:
    t0 = t1 = 0.0
    trans = "whip"        # open | whip | whip_left | zoom | glitch | flash | cut
    show_jager = True

    def cam(self, lt):
        return 960, 540, 1.0, (0.0, 0.0)

    def bg(self, ctx, lt): pass
    def mid(self, ctx, lt, jp): pass
    def front(self, ctx, lt, jp): pass
    def fg(self, ctx, lt): pass
    def ui(self, ctx, lt, jp): pass

    def jager(self, lt):
        return Pose(), ()

    def sfx(self):
        """[(t_local, señal, ganancia)]"""
        return []


def render(sc, lt, jp, surf):
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    cx, cy, z, sh = sc.cam(lt)
    ctx.save()
    camera(ctx, W, H, cx, cy, z, 0, sh)
    sc.bg(ctx, lt)
    sc.mid(ctx, lt, jp)
    if sc.show_jager:
        shadow(ctx, world_joints(jp)["hip"][0], jp.ground + 4,
               120 * jp.scale / 1.9 / (1 + jp.hip_lift / 150))
        draw_jager(ctx, jp)
    sc.front(ctx, lt, jp)
    sc.fg(ctx, lt)
    ctx.restore()
    sc.ui(ctx, lt, jp)


def build_audio(voice, scenes, total, out_wav, extra_beds=()):
    ev = []
    for sc in scenes:
        if sc.trans in ("whip", "whip_left", "zoom") and sc.t0 > 0:
            ev.append((sc.t0 - 0.15, sfx.whoosh(0.4, sc.trans != "whip_left"), 0.7))
        elif sc.trans == "glitch":
            ev.append((sc.t0, sfx.glitch_sfx(0.4), 0.8))
        elif sc.trans == "flash":
            ev.append((sc.t0, sfx.boom(0.8), 0.5))
        for t, s, g in sc.sfx():
            ev.append((sc.t0 + t, s, g))
    return sfx.mix(voice, ev, out_wav, total, music=sfx.music(MUSIC, total), beds=list(extra_beds))


def montar(scenes, voice, out, total=None, frames=None, beds=()):
    """Renderiza el bloque. frames: iterable opcional de fotogramas (pruebas)."""
    track = mouth_track(voice, FPS)
    total = total or len(track) / FPS + 0.4
    scenes[-1].t1 = max(scenes[-1].t1, total)
    wav = os.path.splitext(out)[0] + "_mezcla.wav"
    build_audio(voice, scenes, total, wav, beds)
    anim = Animador()
    last = {}
    cur = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    prev = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    vw = VideoWriter(out, W, H, FPS, audio=wav)
    last_i = -1
    for f in (frames or range(int(total * FPS))):
        t = f / FPS
        i = next((k for k, s in enumerate(scenes) if s.t0 <= t < s.t1), len(scenes) - 1)
        sc = scenes[i]
        lt = t - sc.t0
        if i != last_i:
            anim.cut()
            last_i = i
        target, exact = sc.jager(lt)
        m = float(track[f]) if f < len(track) else 0.0
        jp = anim.step(target.copy(mouth_open=m), 1 / FPS, exact)
        last[i] = jp
        render(sc, lt, jp, cur)
        out_ctx = vw.context()
        if lt < TR and sc.trans not in ("open", "cut") and i > 0:
            ps = scenes[i - 1]
            render(ps, t - ps.t0, last.get(i - 1, jp), prev)
            u = lt / TR
            if sc.trans == "whip":
                whip(out_ctx, prev, cur, u, W, 1)
            elif sc.trans == "whip_left":
                whip(out_ctx, prev, cur, u, W, -1)
            elif sc.trans == "zoom":
                zoom_through(out_ctx, prev, cur, u, W, H)
            elif sc.trans == "glitch":
                glitch(out_ctx, cur if u > 0.5 else prev, t, 1 - abs(u - 0.5) * 2 + 0.3, W, H, f)
            elif sc.trans == "flash":
                out_ctx.set_source_surface(cur if u > 0.5 else prev, 0, 0); out_ctx.paint()
                flash(out_ctx, W, H, 1 - abs(u - 0.5) * 2)
        else:
            out_ctx.set_source_surface(cur, 0, 0)
            out_ctx.paint()
            if sc.trans == "open" and lt < 0.25:
                out_ctx.set_source_rgba(0, 0, 0, 1 - lt / 0.25); out_ctx.paint()
        vw.write()
    vw.close()
    return out


def stills(scenes, voice, times, out_png, thumb=(640, 360), cols=3):
    """Fotogramas sueltos para revisar (con física calentada 1 s antes)."""
    from PIL import Image
    track = mouth_track(voice, FPS)
    ims = []
    for t in times:
        i = next((k for k, s in enumerate(scenes) if s.t0 <= t < s.t1), len(scenes) - 1)
        sc = scenes[i]
        lt = t - sc.t0
        an = Animador()
        n = int(min(lt, 1.0) * FPS) + 1
        jp = None
        for k in range(n):
            tt = max(0.0, lt - (n - 1 - k) / FPS)
            tg, ex = sc.jager(tt)
            sc.mid(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), tt, tg)
            fi = int((sc.t0 + tt) * FPS)
            jp = an.step(tg.copy(mouth_open=float(track[fi]) if fi < len(track) else 0), 1 / FPS, ex)
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        render(sc, lt, jp, s)
        buf = bytes(s.get_data())
        im = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).convert("RGB")
        ims.append(im.resize(thumb))
    rows = (len(ims) + cols - 1) // cols
    c = Image.new("RGB", (thumb[0] * cols, thumb[1] * rows), "white")
    for k, im in enumerate(ims):
        c.paste(im, ((k % cols) * thumb[0], (k // cols) * thumb[1]))
    c.save(out_png)
