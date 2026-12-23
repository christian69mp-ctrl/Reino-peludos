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

# --- MOTOR 2 (D-ESTUDIO-042/043): opcional, se activa con MOTOR2 = True (o la variable de entorno MOTOR2=1) ----------
# Ningún plano quieto > 4 s: cada escena se parte en tomas de ~4-6 s (cortadas en las pausas de la voz) con encuadres
# distintos (general / cerca de Jager / al otro lado), cambio rápido con desenfoque de movimiento y whoosh; deriva lenta
# continua dentro de cada toma; capa de polvo en primer plano con paralaje; sacudida en los impactos; rótulo de
# re-gancho cinético y marcador de progreso.
MOTOR2 = os.environ.get("MOTOR2") == "1"
MOTOR3D = os.environ.get("MOTOR3D") == "1"   # cámara 3D real sobre las capas (jager/motor3d.py); implica MOTOR2
SHOT = 4.2              # duración objetivo de cada toma (s)
MOVE = 0.24             # duración del cambio de encuadre (s)
REHOOKS = []            # [(t_bloque, texto)]: rótulo de re-gancho cinético
ETIQUETA = None         # marcador fijo, p. ej. "TOP 10 · Nº 7"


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


def render(sc, lt, jp, surf, cam2=None):
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    cx, cy, z, sh = sc.cam(lt)
    if cam2 is not None:
        cx, cy, z, sh = cam2(cx, cy, z, sh, jp)
        ctx.set_source_rgb(0.05, 0.05, 0.07); ctx.paint()
        if getattr(cam2, "pose3d", None):
            from .motor3d import render3d
            render3d(sc, lt, jp, surf, cx, cy, z, sh, *cam2.pose3d, draw_jager, shadow, world_joints, camera)
            ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_BEST)
            _polvo(ctx, cx, cy, z, lt + sc.t0)
            sc.ui(ctx, lt, jp)
            return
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
    if cam2 is not None:
        _polvo(ctx, cx, cy, z, lt + sc.t0)
    sc.ui(ctx, lt, jp)


# ---------------------------------------------------------------------------------------------------- motor 2
def _pausas(track):
    """Fotogramas donde la voz calla (para cortar tomas en las pausas)."""
    q = [i for i in range(2, len(track) - 2) if max(track[i - 2:i + 3]) < 0.06]
    return q


def _tomas(scenes, track):
    """Para cada escena, lista de (t_inicio_global, encuadre) con encuadre 0 general, 1 cerca de Jager, 2 al otro lado."""
    pz = _pausas(track)
    out = []
    for k, sc in enumerate(scenes):
        d = sc.t1 - sc.t0
        n = max(1, math.ceil(d / SHOT - 0.15))
        cuts = [sc.t0]
        for j in range(1, n):
            ideal = sc.t0 + d * j / n
            near = [f / FPS for f in pz if abs(f / FPS - ideal) < 1.0]
            cuts.append(min(near, key=lambda x: abs(x - ideal)) if near else ideal)
        kinds = [0]
        for j in range(1, len(cuts)):                       # cada toma con un encuadre distinto del anterior
            kinds.append((kinds[-1] + 1 + (k + j) % 2) % 3)
        out.append(list(zip(cuts, kinds)))
    return out


def _encuadre(kind, cx, cy, z, jp, seed):
    if kind == 0:
        return cx, cy, z
    hx, hy = world_joints(jp)["head"] if jp is not None else (cx, cy)
    vis = 0 < hx < 1920 and 0 < hy < 1080
    if kind == 1 and vis:                                   # cerca de Jager (cabeza y torso)
        return cx + (hx - cx) * 0.75, cy + (hy + 130 - cy) * 0.75, z * 1.3
    side = -1 if (vis and hx > cx) else 1                   # al otro lado: lo que acompaña a Jager
    return cx + side * 220 / z, cy - 20, z * 1.15


def _clamp(cx, cy, z):
    z = max(z, 1.0)
    hw, hh = W / (2 * z), H / (2 * z)
    return min(max(cx, hw), 1920 - hw), min(max(cy, hh), 1080 - hh), z


def _polvo(ctx, cx, cy, z, t):
    """Motas de polvo en primer plano: se mueven 1,6 veces más que el mundo (paralaje)."""
    for i in range(16):
        bx = (i * 397 + 40 * math.sin(t * 0.3 + i)) % 2400
        by = (i * 211 + t * (12 + i % 5 * 4)) % 1300
        x = (bx - (cx - 960) * 1.6 * z) % 2400 - 240
        y = (by - (cy - 540) * 1.6 * z) % 1300 - 110
        r = 3 + (i % 4) * 3
        ctx.arc(x, y, r * (1.2 if i % 3 == 0 else 1), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 0.95, 0.10 + 0.05 * (i % 3)); ctx.fill()
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 0.95)   # viñeta
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.32)
    ctx.set_source(g); ctx.paint()


def _ui2(ctx, t):
    """Rótulo de re-gancho cinético y marcador de progreso."""
    from .fx import RED, back, rounded, text_center
    if ETIQUETA:
        ctx.save(); rounded(ctx, 34, 980, 330, 62, 16); ctx.set_source_rgba(0.05, 0.05, 0.08, 0.72); ctx.fill(); ctx.restore()
        text_center(ctx, ETIQUETA, 199, 1022, 34, (1, 0.85, 0.2), outline=0)
    for t0, txt in REHOOKS:
        u = t - t0
        if 0 <= u < 3.0:
            a = back(min(1.0, u / 0.35)) if u < 2.6 else max(0.0, 1 - (u - 2.6) / 0.4)
            x = -700 + 1660 * min(1.0, back(min(1.0, u / 0.35))) if u < 0.35 else 960
            ctx.save(); ctx.translate(x, 860); ctx.rotate(-0.03); s = 0.9 + 0.1 * min(1.0, u / 0.35)
            ctx.scale(s, s)
            ctx.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(58)
            tw = ctx.text_extents(txt).width
            rounded(ctx, -tw / 2 - 34, -52, tw + 68, 96, 20); ctx.set_source_rgba(*RED, 0.95 * max(0.0, min(1.0, a))); ctx.fill()
            text_center(ctx, txt, 0, 20, 58, (1, 1, 1), outline=0, alpha=max(0.0, min(1.0, a)))
            ctx.restore()


_CORTES2 = []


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
    for t in _CORTES2:
        ev.append((t - 0.08, sfx.whoosh(0.25), 0.22))
    for t0, _ in (REHOOKS if (MOTOR2 or MOTOR3D) else ()):
        ev.append((t0, sfx.whoosh(0.35), 0.5)); ev.append((t0 + 0.3, sfx.stamp_hit(), 0.4))
    return sfx.mix(voice, ev, out_wav, total, music=sfx.music(MUSIC, total), beds=list(extra_beds))


def montar(scenes, voice, out, total=None, frames=None, beds=()):
    """Renderiza el bloque. frames: iterable opcional de fotogramas (pruebas)."""
    track = mouth_track(voice, FPS)
    total = total or len(track) / FPS + 0.4
    scenes[-1].t1 = max(scenes[-1].t1, total)
    m2 = MOTOR2 or MOTOR3D
    tomas = _tomas(scenes, track) if m2 else None
    _CORTES2[:] = [c for ts in (tomas or []) for c, k in ts[1:]]
    golpes = []
    if m2:                                                   # sacudida en los impactos (efectos fuertes)
        for sc in scenes:
            if sc.trans in ("flash", "glitch") and sc.t0 > 0:
                golpes.append((sc.t0, 14))
            for tt, sg, g in sc.sfx():
                if g >= 0.6:
                    golpes.append((sc.t0 + tt, 10))
    wav = os.path.splitext(out)[0] + "_mezcla.wav"
    build_audio(voice, scenes, total, wav, beds)
    anim = Animador()
    last = {}
    cur = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    prev = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    vw = VideoWriter(out, W, H, FPS, audio=wav)
    last_i = -1
    blur = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H) if m2 else None

    def cam2_for(i, t):
        if not m2:
            return None, 0.0
        ts = tomas[i]
        j = max(k for k, (c, _) in enumerate(ts) if c <= t + 1e-6)
        c0, kind = ts[j]
        c1 = ts[j + 1][0] if j + 1 < len(ts) else scenes[i].t1
        pkind = ts[j - 1][1] if j > 0 else kind
        mv = min(1.0, (t - c0) / MOVE) if j > 0 else 1.0
        e = 1 - (1 - mv) ** 3
        prog = (t - c0) / max(0.5, c1 - c0)
        amp = sum(a * (1 - (t - g0) / 0.3) ** 2 for g0, a in golpes if 0 <= t - g0 < 0.3)

        def f(cx, cy, z, sh, jp):
            ax, ay, az = _encuadre(pkind, cx, cy, z, jp, j)
            bx, by, bz = _encuadre(kind, cx, cy, z, jp, j)
            x, y, zz = ax + (bx - ax) * e, ay + (by - ay) * e, az + (bz - az) * e
            if not MOTOR3D:                              # deriva lenta 2D (en 3D la hace la cámara)
                zz *= 1 + 0.07 * prog
                x += 18 * math.sin(prog * 2.2 + i) / zz
            x, y, zz = _clamp(x, y, zz)
            shx, shy = sh
            if amp:
                shx += amp * math.sin(t * 83); shy += amp * math.cos(t * 71)
            return x, y, zz, (shx, shy)
        if MOTOR3D:                                      # tipo de movimiento 3D de la toma y su progreso
            f.pose3d = ((i * 3 + j) % 4, prog, 1 if (i + j) % 2 else -1)
        return f, (1 - mv) if j > 0 else 0.0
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
        c2, moving = cam2_for(i, t)
        render(sc, lt, jp, cur, c2)
        out_ctx = vw.context()
        if lt < TR and sc.trans not in ("open", "cut") and i > 0:
            ps = scenes[i - 1]
            pc2, _ = cam2_for(i - 1, t - 1e-3) if m2 else (None, 0)
            render(ps, t - ps.t0, last.get(i - 1, jp), prev, pc2)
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
        if m2:
            if moving > 0.05:                                   # desenfoque de movimiento en el cambio de encuadre
                out_ctx.set_source_surface(blur, 0, 0); out_ctx.paint_with_alpha(0.45 * moving)
            _ui2(out_ctx, t)
            bc = cairo.Context(blur); bc.set_source_surface(vw.surface if hasattr(vw, "surface") else cur, 0, 0); bc.paint()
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
