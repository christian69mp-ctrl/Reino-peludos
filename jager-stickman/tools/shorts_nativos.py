"""Shorts NATIVOS verticales (1080x1920), hechos desde cero (no cortes de los largos).

Fórmula de cada Short:
- Gancho en el segundo 0: la primera frase ya es el dato más bestia, con imagen potente y sin fundido.
- Un cambio visual cada 1,5-3 s (corte con zoom de golpe + destello + whoosh) para que no se haga scroll.
- Subtítulos palabra a palabra con los tiempos reales de ElevenLabs.
- Pegatinas con los datos clave (cifras, nombres) que saltan cuando se dicen.
- Pregunta para comentarios con tarjeta propia y aviso de «vídeo completo en el canal».
- Bucle perfecto: la última frase queda a medias y se completa con la primera.
  Sin barra de progreso y sin cierre: el final engancha con el principio.

Las escenas usan el mundo de 1920x1080 de los vídeos largos; la cámara vertical
encuadra una ventana de 607x1080 (zoom 1) y la amplía a pantalla completa.

Uso: python3 tools/shorts_nativos.py n01_gato [--stills]
"""
from __future__ import annotations

import importlib
import json

import math
import os
import re
import subprocess
import sys
import wave

import cairo
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from jager import audio as A  # noqa: E402
from jager.fx import check_texto  # noqa: E402
from jager.anim import VideoWriter  # noqa: E402
from jager.fisica import Animador  # noqa: E402
from jager.fx import back, ease_out, rounded, text_center, win  # noqa: E402
from jager.montaje import Scene, shadow  # noqa: E402
from jager.rig import draw_jager, world_joints  # noqa: E402
from jager.voz import mouth_track  # noqa: E402

W, H, FPS = 1080, 1920, 30
K = H / 1080                     # escala mundo -> pantalla con zoom 1
YEL = (1.0, 0.86, 0.15)
RED = (0.92, 0.12, 0.16)
WHITE = (1, 1, 1)
INK = (0.06, 0.06, 0.07)
CAP_Y = 1230                     # subtítulos (por encima de la interfaz de YouTube)
PUNCH = 0.30


# -----------------------------------------------------------------------------
class Timing:
    """Tiempos por palabra (ElevenLabs) y utilidades para colocar escenas."""

    def __init__(self, sid):
        d = json.load(open("guiones/shorts_nativos/_tiempos.json"))[sid]
        self.words = [check_texto(w) for w in open(f"guiones/shorts_nativos/{sid}.txt").read().split()]
        self.starts = d["starts"]
        self.end = d["end"]
        assert len(self.words) == len(self.starts), sid

    @staticmethod
    def _norm(w):
        return re.sub(r"[^\wáéíóúñü]", "", w.lower())

    def at(self, phrase, nth=0):
        """Inicio de la primera palabra de `phrase` (n-ésima aparición)."""
        ws = [self._norm(w) for w in phrase.split()]
        hits = 0
        for i in range(len(self.words) - len(ws) + 1):
            if [self._norm(w) for w in self.words[i:i + len(ws)]] == ws:
                if hits == nth:
                    return self.starts[i]
                hits += 1
        raise KeyError(phrase)

    def word_spans(self):
        out = []
        for i, w in enumerate(self.words):
            a = self.starts[i]
            nxt = self.starts[i + 1] if i + 1 < len(self.words) else self.end
            b = min(nxt, a + 0.12 + 0.075 * len(w)) if i + 1 < len(self.words) else self.end
            out.append((a, max(b, a + 0.1), w))
        return out


def caption_groups(spans, maxw=3):
    gs, cur = [], []
    for s in spans:
        if cur and (len(cur) >= maxw or s[0] - cur[-1][1] > 0.35):
            gs.append(cur); cur = []
        cur.append(s)
        if s[2][-1] in ",.:;…?!":
            gs.append(cur); cur = []
    if cur:
        gs.append(cur)
    return gs


# -----------------------------------------------------------------------------
CAP_MODE = os.environ.get("CAP", "grupo")        # "palabra": una palabra cada vez, grande y centrada
RITMO = os.environ.get("RITMO") == "1"            # 1: cambio de plano en cada frase (y cada ~2,2 s como mucho)


def palabra_groups(spans):
    out = []
    for i, (a, b, w) in enumerate(spans):
        nxt = spans[i + 1][0] if i + 1 < len(spans) else b
        out.append([(a, max(b, min(nxt, a + 0.9)), w)])
    return out


def beats(spans, maxlen=2.2):
    """Inicios de frase (tras , . : ; … ? !) y cortes extra si una frase dura más de maxlen."""
    bs = [spans[0][0]] if spans else []
    for i, (a, b, w) in enumerate(spans[1:], 1):
        if spans[i - 1][2][-1] in ",.:;…?!" or a - bs[-1] > maxlen:
            bs.append(a)
    return bs


CLAVES = None                                     # tanda 3: palabras clave (amarillo y grande); el resto en blanco


def draw_caption(ctx, g, t):
    size = 150 if CAP_MODE == "palabra" else 96
    clave = None
    if CLAVES is not None:
        clave = re.sub(r"[^\wáéíóúñü0-9.]", "", g[0][2].lower()).strip(".") in CLAVES or any(ch.isdigit() for ch in g[0][2])
        size = 160 if clave else 112
    ctx.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    texts = [w[2].upper().strip("¿¡") for w in g]
    texts = [re.sub(r"[,.:;…]+$", "", s) for s in texts]

    def measure(sz):
        ctx.set_font_size(sz)
        ws = [ctx.text_extents(s).x_advance * 1.12 + 18 for s in texts]
        return ws, sum(ws) + 26 * (len(ws) - 1)

    widths, total = measure(size)
    if total > W - 140:
        size = int(size * (W - 140) / total)
        widths, total = measure(size)
    x = W / 2 - total / 2
    k_in = back(win(t, g[0][0], g[0][0] + 0.12))
    for (a, b, _), s, w in zip(g, texts, widths):
        cur = a <= t < b + 0.04
        sc = (1.14 if cur else 1.0) * (0.82 + 0.18 * k_in)
        ctx.save(); ctx.translate(x + w / 2, CAP_Y); ctx.scale(sc, sc)
        col = (YEL if clave else WHITE) if clave is not None else (YEL if cur else WHITE)
        text_center(ctx, s, 0, 0, size, col, "Inter Display", outline=17, outline_color=INK)
        ctx.restore()
        x += w + 26


def sticker(ctx, text, x, y, u, size=110, color=YEL, rot=-4, bg=None):
    """Pegatina que entra con rebote (u = tiempo desde que aparece)."""
    k = back(min(1.0, u / 0.22))
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot)); ctx.scale(k, k)
    if bg is not None:
        ctx.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
        w = ctx.text_extents(text).x_advance + 70
        rounded(ctx, -w / 2, -size * 0.78, w, size * 1.45, 28); ctx.set_source_rgb(*bg); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        text_center(ctx, text, 0, 0, size, color, "Inter Display")
    else:
        text_center(ctx, text, 0, 0, size, color, "Inter Display", outline=20, outline_color=INK)
    ctx.restore()


def comment_card(ctx, lines, u):
    """Tarjeta de pregunta para comentarios (bocadillo + texto)."""
    k = back(min(1.0, u / 0.25))
    ctx.save(); ctx.translate(W / 2, 420); ctx.scale(k, k); ctx.rotate(math.radians(-2))
    w, h = 900, 120 + 92 * len(lines)
    rounded(ctx, -w / 2, -h / 2, w, h, 40); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-120, h / 2 - 4); ctx.line_to(-60, h / 2 + 70); ctx.line_to(-20, h / 2 - 4); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.rectangle(-140, h / 2 - 14, 140, 12); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    rounded(ctx, -150, -h / 2 - 38, 300, 76, 38); ctx.set_source_rgb(*RED); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    text_center(ctx, "COMENTA", 0, -h / 2, 46, WHITE, "Inter Display")
    for i, s in enumerate(lines):
        text_center(ctx, s, 0, -h / 2 + 105 + i * 92, 72, INK, "Inter Display")
    ctx.restore()


def cta_pill(ctx, u, text="VÍDEO COMPLETO EN EL CANAL", size=40):
    a = min(1.0, u / 0.2)
    k = back(min(1.0, u / 0.3))
    ctx.save(); ctx.translate(W / 2, 1420); ctx.scale(k, k)
    rounded(ctx, -360, -48, 720, 96, 48); ctx.set_source_rgba(*RED, 0.96 * a); ctx.fill()
    ctx.move_to(-300, -20); ctx.line_to(-268, 0); ctx.line_to(-300, 20); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    text_center(ctx, text, 22, 0, size, WHITE, "Inter Display", alpha=a)
    ctx.restore()


# -----------------------------------------------------------------------------
class VScene(Scene):
    """Escena vertical: cam() devuelve (cx, cy, zoom) en coordenadas del mundo."""
    trans = "punch"

    def cam(self, lt):
        return 960, 540, 1.0

    def ui(self, ctx, lt, jp):
        pass


PAR_BASE = (1010, 560)                                       # centro del encuadre de reposo (CAM)


def _capa(ctx, cx, cy, z, f, shake):
    """Transformación de una capa con paralaje f (1 = mundo; <1 = lejos, se mueve menos; >1 = cerca, se mueve más)."""
    bx, by = PAR_BASE
    pcx, pcy, pz = bx + (cx - bx) * f, by + (cy - by) * f, max(0.2, 1 + (z - 1) * f)
    ctx.translate(W / 2 + shake[0], H / 2 + shake[1]); ctx.rotate(shake[2])
    ctx.scale(K * pz, K * pz); ctx.translate(-pcx, -pcy)


_CAPAS = {}


def _img_capa(ruta, gradua=False):
    """PNG de Blender → superficie cairo (en caché). El fondo se gradúa como en la prueba D-087: contraste, color,
    calidez y viñeta suave, para que el 2D de Jager y la foto compartan paleta."""
    if ruta in _CAPAS:
        return _CAPAS[ruta]
    from PIL import Image, ImageEnhance
    im = Image.open(ruta).convert("RGBA").resize((W, H), Image.LANCZOS)
    if gradua:
        a = im.getchannel("A"); im = im.convert("RGB")
        im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.22)).enhance(1.12)
        r, g, b = im.split(); im = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.04))), g, b.point(lambda v: int(v * 0.96))))
        im.putalpha(a)
    raw = bytearray(im.tobytes("raw", "BGRA"))
    if not gradua or im.getchannel("A").getextrema()[0] < 255:   # cairo quiere alfa premultiplicado
        import numpy as _np
        arr = _np.frombuffer(raw, dtype=_np.uint8).reshape(-1, 4).astype(_np.uint16)
        arr[:, :3] = arr[:, :3] * arr[:, 3:4] // 255; raw = bytearray(arr.astype(_np.uint8).tobytes())
    srf = cairo.ImageSurface.create_for_data(raw, cairo.FORMAT_ARGB32, W, H, W * 4)
    _CAPAS[ruta] = (srf, raw)
    return _CAPAS[ruta]


def _vineta(ctx):
    g = cairo.RadialGradient(W / 2, H / 2, 520, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.42); ctx.set_source(g); ctx.paint()


def sombra_contacto(ctx, x, y, rx, a=0.42):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, rx * 0.17); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(0.6, 0, 0, 0, a * 0.5); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill(); ctx.restore()


class PlacaVideo:
    """Placa de vídeo real (banco libre) como fondo: se lee en orden con ffmpeg, recortada a 9:16 que cubra el cuadro.
    v = dict(src=ruta, t=segundo de entrada, zoom=1.0, cx=0.5, cy=0.5, vel=1.0). Una instancia por escena."""

    def __init__(self, v):
        self.v = v; self.p = None; self.n = 0; self.buf = None

    def frame(self, lt):
        v = self.v; want = int(lt * FPS)
        if self.p is None:
            z = v.get("zoom", 1.0); cx, cy = v.get("cx", 0.5), v.get("cy", 0.5)
            vf = (f"setpts=PTS/{v.get('vel', 1.0)},fps={FPS},scale={int(W * z)}:{int(H * z)}:force_original_aspect_ratio=increase,"
                  f"crop={W}:{H}:(iw-{W})*{cx}:(ih-{H})*{cy},eq=contrast=1.08:saturation=1.1,format=bgra")
            self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-ss", str(v.get("t", 0)), "-i", v["src"],
                                       "-vf", vf, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
            self.n = -1
        while self.n < want:
            b = self.p.stdout.read(W * H * 4)
            if len(b) < W * H * 4:
                break
            self.buf = bytearray(b); self.n += 1
        return cairo.ImageSurface.create_for_data(self.buf, cairo.FORMAT_ARGB32, W, H, W * 4)

    def close(self):
        if self.p:
            self.p.kill(); self.p = None


def render_cine(sc, lt, jp, surf, punch=1.0, shake=(0.0, 0.0, 0.0)):
    """D-087: fondo realista de Blender (capas fondo/frente en pantalla 1080×1920) + Jager 2D. Aquí el «mundo» es la
    pantalla: cam() devuelve (fx, fy, zoom) con el punto al que se acerca la cámara; zoom ≥ 1."""
    ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_BEST)
    fx, fy, z = sc.cam(lt)[:3]; z = max(1.0, z * punch)
    if getattr(sc, "deriva", True):                         # cámara «en mano»: nunca queda clavada
        tt = sc.t0 + lt
        fx += 9 * math.sin(tt * 0.83) + 5 * math.sin(tt * 1.97 + 1.3); fy += 7 * math.sin(tt * 0.71 + 0.4) + 4 * math.sin(tt * 2.3)
        z *= 1.035 + 0.008 * math.sin(tt * 0.5)
    bar = getattr(sc, "barrido", 0)                          # barrido de entrada (whip pan): ±1 = dirección
    if bar and lt < 0.22:
        fx += bar * 700 * (1 - ease_out(lt / 0.22)) ** 2
    vw, vh = W / z, H / z
    fx = min(max(fx, vw / 2), W - vw / 2); fy = min(max(fy, vh / 2), H - vh / 2)

    def tr(f=1.0):
        zz = max(0.2, 1 + (z - 1) * f)
        ctx.translate(W / 2 + shake[0], H / 2 + shake[1]); ctx.rotate(shake[2]); ctx.scale(zz, zz)
        ctx.translate(-(W / 2 + (fx - W / 2) * f), -(H / 2 + (fy - H / 2) * f))
    if getattr(sc, "video", None):
        if getattr(sc, "_placa", None) is None:
            sc._placa = PlacaVideo(sc.video)
        base = sc._placa.frame(lt)
    else:
        base = _img_capa(f"{sc.capas}/fondo.png", True)[0]
    lej = f"{sc.capas}/lejos.png" if getattr(sc, "capas", None) else ""
    if lej and os.path.exists(lej):                          # capa lejana (cielo, colinas): se mueve menos
        ctx.save(); tr(0.8); ctx.scale(1.06, 1.06); ctx.translate(-W * 0.03, -H * 0.03)
        ctx.set_source_surface(_img_capa(lej, True)[0], 0, 0); ctx.paint(); ctx.restore()
    ctx.save(); tr(); ctx.set_source_surface(base, 0, 0); ctx.paint()
    sc.bg(ctx, lt)
    sc.mid(ctx, lt, jp)
    if sc.show_jager:
        sombra_contacto(ctx, world_joints(jp)["hip"][0], jp.ground + 6, 95 * jp.scale / 1.9 / (1 + jp.hip_lift / 150))
        draw_jager(ctx, jp)
    sc.front(ctx, lt, jp)
    ctx.restore()
    fr = f"{sc.capas}/frente.png" if sc.capas else ""
    if fr and os.path.exists(fr):
        ctx.save(); tr(getattr(sc, "par_frente", 1.3)); ctx.set_source_surface(_img_capa(fr, True)[0], 0, 0); ctx.paint(); ctx.restore()
    ctx.save(); tr(); sc.fg(ctx, lt); ctx.restore()
    if bar and lt < 0.22:                                     # desenfoque de movimiento del barrido
        k = (1 - lt / 0.22); cp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(cp)
        c2.set_source_surface(surf, 0, 0); c2.paint()
        for i in range(1, 6):
            ctx.set_source_surface(cp, bar * i * 34 * k, 0); ctx.paint_with_alpha(0.32 * k)
    _vineta(ctx)
    sc.ui(ctx, lt, jp)


def render_v(sc, lt, jp, surf, punch=1.0, shake=(0.0, 0.0, 0.0)):
    if getattr(sc, "capas", None) or getattr(sc, "video", None):
        return render_cine(sc, lt, jp, surf, punch, shake)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.paint()
    cx, cy, z = sc.cam(lt)[:3]
    z *= punch
    vw, vh = W / (K * z), H / (K * z)                      # ventana visible del mundo
    cx = min(max(cx, vw / 2), 1920 - vw / 2)
    cy = min(max(cy, vh / 2), 1080 - vh / 2)
    lejos = getattr(sc, "lejos", None)                      # motor 2: capas con paralaje (opcionales)
    if lejos:
        for f, fn in lejos:
            ctx.save(); _capa(ctx, cx, cy, z, f, shake); fn(ctx, lt); ctx.restore()
    ctx.save()
    _capa(ctx, cx, cy, z, 1.0, shake)
    sc.bg(ctx, lt)
    sc.mid(ctx, lt, jp)
    if sc.show_jager:
        shadow(ctx, world_joints(jp)["hip"][0], jp.ground + 4, 120 * jp.scale / 1.9 / (1 + jp.hip_lift / 150))
        draw_jager(ctx, jp)
    sc.front(ctx, lt, jp)
    sc.fg(ctx, lt)
    ctx.restore()
    for f, fn in getattr(sc, "cerca", None) or ():
        ctx.save(); _capa(ctx, cx, cy, z, f, shake); fn(ctx, lt); ctx.restore()
    sc.ui(ctx, lt, jp)


def build_audio(voice, events, total, out_wav, music_style, gain=1.0):
    mus = A.music(music_style, total + 1.0) * gain
    # bucle: la música del final se funde con la del principio
    n = int(total * A.SR); xf = int(0.6 * A.SR)
    mus = np.asarray(mus, dtype=np.float64)[: n + xf].copy()
    if len(mus) >= n + xf:
        tail = mus[n:n + xf]
        mus[:xf] = mus[:xf] * np.linspace(0, 1, xf) + tail * np.linspace(1, 0, xf)
    A.mix(voice, events, out_wav, total, music=mus[:n])


def montar(mod, sid, frames=None, out=None):
    global CAP_MODE, RITMO
    if getattr(mod, "FORMATO", None) == "palabra":           # formato aprobado el 22-12 (D-ESTUDIO-038)
        CAP_MODE, RITMO = "palabra", True
    global CLAVES
    t3 = getattr(mod, "T3", False)                            # tanda 3 (2D mejorado): ver guiones/REELS_T3_propuesta.md
    if t3:
        CLAVES = {w.lower() for w in getattr(mod, "CLAVES", ())}
        from jager import rig as _rig
        _rig.JERSEY_NAME = ""                                 # personaje original: espalda solo con el 69
    tm = Timing(sid)
    voice = f"salida/voz_shorts/{sid}.mp3"
    scenes = mod.escenas(tm)
    total = tm.end + 0.02
    scenes[-1].t1 = max(scenes[-1].t1, total)
    track = mouth_track(voice, FPS)
    spans = tm.word_spans()
    gs = palabra_groups(spans) if CAP_MODE == "palabra" else caption_groups(spans)
    bts = beats(spans) if RITMO else []
    overlays = mod.overlays(tm)              # [(t0, t1, fn(ctx, u))]
    golpes = sorted(mod.golpes(tm)) if hasattr(mod, "golpes") else []      # remates: punch-in sostenido + destello
    pill = getattr(mod, "PILL", "PARTE 1 EN EL PERFIL ↑")
    if t3 and pill:
        overlays.append((total - 1.0, total + 1, lambda ctx, u: cta_pill(ctx, u, pill, 46)))
    variado = getattr(mod, "VARIADO", False)                 # Christian 29-12: «no repitas tantos sonidos y efectos, alterna más»
    events = [(0.0, A.boom(0.8), 0.7)]
    CORTES = [lambda: (A.whoosh(0.3), 0.5), lambda: None, lambda: (A.pop(300, 700, 0.07), 0.35), lambda: (A.whoosh(0.5, False), 0.3),
              lambda: None, lambda: (A.tick(), 0.4), lambda: (A.whoosh(0.22), 0.4)]
    for k, sc in enumerate(scenes[1:]):
        if variado:
            c = CORTES[k % len(CORTES)]()
            if c:
                events.append((sc.t0 - 0.08, c[0], c[1]))
        else:
            events.append((sc.t0 - 0.1, A.whoosh(0.3), 0.55))
    for sc in scenes:
        for t, s, g in sc.sfx():
            events.append((sc.t0 + t, s, g))
    events += mod.sfx(tm)
    for k, g in enumerate(golpes):
        if variado and k % 2:
            events += [(g, A.boom(0.6), 0.6), (g + 0.05, A.clink(1800, 0.3), 0.35)]
        else:
            events.append((g, A.stamp_hit(), 0.65))
    out = out or f"salida/shorts/{sid}.mp4"
    os.makedirs("salida/shorts", exist_ok=True)
    wav = out[:-4] + "_mezcla.wav"
    if frames is None:
        build_audio(voice, events, total, wav, mod.MUSIC, getattr(mod, "MUSIC_GAIN", 1.0))
    vw = VideoWriter(out[:-4] + "_v.mp4", W, H, FPS, audio=None) if frames is None else None
    anim = Animador()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    last_i = -1
    rng = frames or range(int(round(total * FPS)))
    shots = []
    for f in rng:
        t = f / FPS
        i = next((k for k, s in enumerate(scenes) if s.t0 <= t < s.t1), len(scenes) - 1)
        sc = scenes[i]; lt = t - sc.t0
        if i != last_i:
            anim.cut(); last_i = i
        target, exact = sc.jager(lt)
        m = float(track[f]) if f < len(track) else 0.0
        jp = anim.step(target.copy(mouth_open=m), 1 / FPS, exact)
        punch = 1.0 + 0.12 * (1 - ease_out(min(1.0, lt / PUNCH))) if i > 0 or f > 0 else 1.0
        lb = None
        if bts:
            k = max((j for j, x in enumerate(bts) if x <= t), default=0)
            if bts[k] > sc.t0 + 0.25:                       # cambio de plano dentro de la escena
                lb = t - bts[k]
                punch = (1.0 + 0.10 * (1 - ease_out(min(1.0, lb / PUNCH)))) * (1.16 if k % 2 else 1.0)
        sh = mod.SACUDIDA(t) if hasattr(mod, "SACUDIDA") else (0.0, 0.0, 0.0)
        gp = [g for g in golpes if sc.t0 <= g <= t]                         # remate: zoom del 15 % en 4 fotogramas, se queda
        if gp:
            lg = t - gp[-1]; punch *= 1.0 + 0.15 * len(gp) * back(min(1.0, lg / 0.13)) / max(1, len(gp))
            if lg < 0.35:
                a = 6 * (1 - lg / 0.35); sh = (sh[0] + a * math.sin(lg * 90), sh[1] + a * math.cos(lg * 77), sh[2])
        render_v(sc, lt, jp, surf, punch, sh)
        ctx = cairo.Context(surf)
        if lb is not None and lb < 0.07 and (not variado or k % 3 == 0):
            ctx.set_source_rgba(1, 1, 1, 0.3 * (1 - lb / 0.07)); ctx.paint()
        if golpes and any(0 <= t - g < 0.06 for g in golpes):
            ctx.set_source_rgba(1, 1, 1, 0.45); ctx.paint()
        if i > 0 and lt < 0.09 and (not variado or i % 3 == 1):   # destello del corte (con VARIADO, uno de cada tres)
            ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.09)); ctx.paint()
        for (a, b, fn) in overlays:
            if a <= t < b:
                fn(ctx, t - a)
        for g in gs:
            if g[0][0] - 0.02 <= t < g[-1][1] + 0.08:
                draw_caption(ctx, g, t); break
        if vw:
            c = vw.context(); c.set_source_surface(surf, 0, 0); c.paint(); vw.write()
        else:
            shots.append((t, bytes(surf.get_data())))
    if vw:
        vw.close()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out[:-4] + "_v.mp4", "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-t", f"{total:.3f}", "-movflags", "+faststart", out], check=True)
        os.remove(out[:-4] + "_v.mp4"); os.remove(wav)
        print("ok", out, round(total, 2), "s")
    return shots


def stills(mod, sid, times, out_png):
    from PIL import Image
    shots = []
    for t in times:
        f0 = int(t * FPS)
        s = montar(mod, sid, frames=list(range(max(0, f0 - 20), f0 + 1)))
        shots.append(s[-1][1])
    th = (270, 480)
    cols = 6
    rows = (len(shots) + cols - 1) // cols
    c = Image.new("RGB", (th[0] * cols, th[1] * rows), "white")
    for k, b in enumerate(shots):
        im = Image.frombuffer("RGBA", (W, H), b, "raw", "BGRA", 0, 1).convert("RGB").resize(th)
        c.paste(im, ((k % cols) * th[0], (k // cols) * th[1]))
    c.save(out_png)
    print("stills", out_png)


if __name__ == "__main__":
    sid = sys.argv[1]
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    mod = importlib.import_module(os.environ.get("MOD") or "sn_" + sid)
    if "--stills" in sys.argv:
        tm = Timing(sid)
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1:]] or [i * tm.end / 18 for i in range(18)]
        stills(mod, sid, ts, f"salida/shorts/_stills_{sid}.png")
    else:
        montar(mod, sid, out=os.environ.get("OUT"))
