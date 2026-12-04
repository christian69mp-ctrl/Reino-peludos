"""Shorts verticales de alta retención (1080x1920), montados desde los bloques de los vídeos largos.

- Arranque en frío: el primer trozo es el remate más fuerte; después se cuenta la historia.
- Bucle: el último trozo enlaza con el primero, así el Short se repite sin corte.
- Sin pausas muertas (trozos ajustados a la voz), corte con flash + zoom de golpe + whoosh.
- Subtítulos palabra a palabra (la palabra que se dice, en amarillo y con rebote).
- Barra de progreso y gancho grande al principio que se queda arriba en pequeño.

Uso: python3 tools/shorts_v2.py [id ...]
"""
import math
import os
import subprocess
import sys
import wave

import cairo
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from jager import audio as A  # noqa: E402
from jager import voz  # noqa: E402
from jager.fx import back, ease_out, rounded, text_center, win  # noqa: E402

W, H, FPS = 1080, 1920, 30
VW, VH = 1080, 608
YEL = (1.0, 0.86, 0.15)
WHITE = (1, 1, 1)
INK = (0.06, 0.06, 0.07)

SHORTS = {
    "s04a_vaca": dict(block="v4_b01", voice="salida/voz4/b01.mp3", text="guiones/bloques_v4/01.txt",
                      segs=[(35.0, 39.5), (10.55, 12.95), (13.15, 17.95), (21.1, 26.3), (26.6, 33.2), (33.35, 34.95)],
                      hook=["DORMÍAS", "CON LA VACA"], small="EDAD MEDIA · DORMÍAS CON LA VACA"),
    "s04b_cerdo": dict(block="v4_b06", voice="salida/voz4/b06.mp3", text="guiones/bloques_v4/06.txt",
                       segs=[(18.2, 26.35), (0.95, 6.6), (26.4, 33.05), (33.1, 40.1), (6.8, 18.15)],
                       hook=["JUZGARON", "A UN CERDO"], small="EDAD MEDIA · JUICIO A UN CERDO"),
    "s05a_esponja": dict(block="v5_b04", voice="salida/voz5/b04.mp3", text="guiones/bloques_v5/04.txt",
                         segs=[(26.7, 36.2), (0.0, 16.1), (21.45, 26.55)],
                         hook=["LA ESPONJA", "ERA DE TODOS"], small="ANTIGUA ROMA · LA ESPONJA COMPARTIDA"),
    "s05b_orina": dict(block="v5_b02", voice="salida/voz5/b02.mp3", text="guiones/bloques_v5/02.txt",
                       segs=[(26.9, 30.6), (31.0, 42.8), (9.2, 16.7), (20.7, 26.9), (18.4, 20.55)],
                       hook=["DIENTES", "CON PIS"], small="ANTIGUA ROMA · EL NEGOCIO DEL PIS"),
}


# -----------------------------------------------------------------------------
def words_timeline(cfg):
    """[(t_out_ini, t_out_fin, palabra, idx_frase_global)] en tiempo del Short."""
    tr = voz.mouth_track(cfg["voice"])
    sents = voz.align(open(cfg["text"]).read(), tr)
    fixed = []
    for i, (a, b, s) in enumerate(sents):
        a, b = float(a), float(b)
        nxt = float(sents[i + 1][0]) if i + 1 < len(sents) else a + 10
        if b <= a + 0.2:
            b = max(a + 0.3 * len(s.split()), min(nxt, a + 0.35 * len(s.split())))
        fixed.append((a, b, s))
    out, off, sid = [], 0.0, 0
    for (s0, s1) in cfg["segs"]:
        for a, b, s in fixed:
            if b <= s0 + 0.05 or a >= s1 - 0.05:
                continue
            ws = s.split()
            tot = sum(len(w) + 1 for w in ws)
            t = a
            for w in ws:
                d = (b - a) * (len(w) + 1) / tot
                c = t + d / 2
                if s0 - 0.02 <= c <= s1 + 0.02:
                    out.append((off + max(0, t - s0), off + min(s1, t + d) - s0, w, sid))
                t += d
            sid += 1
        off += s1 - s0
    return out, off


def groups(words, maxw=3):
    """Agrupa palabras en bloques de ≤3 que se muestran juntos; corta en puntuación y en cambio de frase."""
    gs, cur = [], []
    for w in words:
        if cur and (len(cur) >= maxw or cur[-1][3] != w[3]):
            gs.append(cur); cur = []
        cur.append(w)
        if w[2][-1] in ",.:;…?!":
            gs.append(cur); cur = []
    if cur:
        gs.append(cur)
    return gs


# -----------------------------------------------------------------------------
def decode(cfg):
    """Fotogramas de los trozos (1080x608 BGRA) concatenados."""
    frames = []
    for s0, s1 in cfg["segs"]:
        n = int(round((s1 - s0) * FPS))
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s0), "-i", f"salida/{cfg['block']}.mp4", "-frames:v", str(n),
                              "-vf", f"scale={VW}:{VH}", "-f", "rawvideo", "-pix_fmt", "bgra", "-"], capture_output=True, check=True).stdout
        arr = np.frombuffer(raw, np.uint8).reshape(-1, VH, VW, 4)
        frames.extend(list(arr))
        while len(frames) < sum(int(round((b - a) * FPS)) for a, b in cfg["segs"][:cfg["segs"].index((s0, s1)) + 1]):
            frames.append(frames[-1])
    return frames


def build_audio(cfg, out_wav, total):
    mix = A.load(f"salida/{cfg['block']}_mezcla.wav") if os.path.exists(f"salida/{cfg['block']}_mezcla.wav") else None
    if mix is None:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"salida/{cfg['block']}.mp4", "-vn", "-ac", "1", "-ar", str(A.SR), "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        mix = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    out = np.zeros(int(total * A.SR) + A.SR)
    off = 0.0
    fade = int(0.025 * A.SR)
    for k, (s0, s1) in enumerate(cfg["segs"]):
        seg = mix[int(s0 * A.SR):int(s1 * A.SR)].astype(np.float64).copy()
        seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        st = int(off * A.SR)
        out[st:st + len(seg)] += seg
        if k > 0:
            A._place(out, A.whoosh(0.25) * 0.35, off - 0.12)
        off += s1 - s0
    A._place(out, A.boom(0.8) * 0.25, 0.0)
    out = out[:int(total * A.SR)]
    out *= 0.95 / max(0.95, np.abs(out).max())
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(A.SR)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())


# -----------------------------------------------------------------------------
def word_box(ctx, text, x, y, size, col, scale=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    text_center(ctx, text, 0, 0, size, col, "Inter Display", outline=16, outline_color=INK)
    ctx.restore()


def draw_caption(ctx, g, t):
    """Bloque de ≤3 palabras centrado; la palabra que suena, amarilla y algo más grande."""
    size = 104
    ctx.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    texts = [w[2].upper() for w in g]
    widths = [ctx.text_extents(s).x_advance * 1.13 + 20 for s in texts]
    gap = 30
    total = sum(widths) + gap * (len(texts) - 1)
    if total > W - 100:
        f = (W - 100) / total
        size = int(size * f); ctx.set_font_size(size)
        widths = [ctx.text_extents(s).x_advance * 1.13 + 20 for s in texts]; total = sum(widths) + gap * (len(texts) - 1)
    x = W / 2 - total / 2
    y = 1400
    k_in = back(win(t, g[0][0], g[0][0] + 0.12))
    for (a, b, _, _), s, w in zip(g, texts, widths):
        cur = a <= t < b + 0.02
        sc = (1.12 if cur else 1.0) * (0.85 + 0.15 * k_in)
        word_box(ctx, s, x + w / 2, y, size, YEL if cur else WHITE, sc)
        x += w + gap


def frame(ctx, t, img, cut_times, gs, total, cfg, small_bg):
    # fondo: el propio fotograma muy ampliado y oscurecido (desenfoque barato)
    ctx.save(); ctx.scale(W / small_bg.get_width() * 1.0, H / small_bg.get_height())
    ctx.set_source_surface(small_bg, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.55); ctx.paint()
    # vídeo con zoom de golpe tras cada corte y leve deriva
    last = max([c for c in cut_times if c <= t] or [0])
    punch = 1.0 + 0.10 * (1 - ease_out(win(t, last, last + 0.35)))
    drift = 1.0 + 0.02 * ((t - last) % 6) / 6
    z = 1.12 * punch * drift
    ctx.save(); ctx.translate(W / 2, 900); ctx.scale(z, z); ctx.translate(-VW / 2, -VH / 2)
    rounded(ctx, 0, 0, VW, VH, 0); ctx.clip()
    ctx.set_source_surface(img, 0, 0); ctx.paint()
    ctx.restore()
    for c in cut_times:                                   # flash en cada corte
        f = 1 - win(t, c, c + 0.12)
        if c > 0 and 0 < f < 1:
            ctx.set_source_rgba(1, 1, 1, 0.55 * f); ctx.paint()
    # gancho: grande los 2,5 primeros segundos, luego pequeño y fijo arriba
    if t < 2.6:
        k = back(win(t, 0.0, 0.25))
        for i, line in enumerate(cfg["hook"]):
            ctx.save(); ctx.translate(W / 2, 250 + i * 135); ctx.scale(k, k); ctx.rotate(math.radians(-3))
            text_center(ctx, line, 0, 0, 128, YEL if i == len(cfg["hook"]) - 1 else WHITE, "Inter Display", outline=20, outline_color=INK)
            ctx.restore()
    else:
        a = win(t, 2.6, 2.9)
        rounded(ctx, 60, 150, W - 120, 90, 45); ctx.set_source_rgba(0, 0, 0, 0.6 * a); ctx.fill()
        text_center(ctx, cfg["small"], W / 2, 195, 40, YEL, "Inter Display", alpha=a)
    # subtítulos
    for g in gs:
        if g[0][0] <= t < (g[-1][1] + 0.05):
            draw_caption(ctx, g, t)
            break
    # llamada al vídeo completo en los últimos 4 s (sin congelar imagen)
    if t > total - 4.0:
        a = win(t, total - 4.0, total - 3.7)
        k = back(win(t, total - 4.0, total - 3.6))
        ctx.save(); ctx.translate(W / 2, 1660); ctx.scale(k, k)
        rounded(ctx, -330, -50, 660, 100, 50); ctx.set_source_rgba(0.9, 0.1, 0.12, 0.95 * a); ctx.fill()
        text_center(ctx, "VÍDEO COMPLETO EN EL CANAL", 0, 0, 40, WHITE, "Inter Display", alpha=a)
        ctx.restore()
    text_center(ctx, "JAGER STICKMAN", W / 2, 1790, 36, WHITE, "Inter Display", outline=5, outline_color=INK, alpha=0.85)
    # barra de progreso
    ctx.rectangle(0, H - 14, W, 14); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    ctx.rectangle(0, H - 14, W * t / total, 14); ctx.set_source_rgb(*YEL); ctx.fill()


def build(sid, cfg):
    os.makedirs("salida/shorts", exist_ok=True)
    words, total = words_timeline(cfg)
    gs = groups(words)
    cuts, off = [], 0.0
    for s0, s1 in cfg["segs"]:
        cuts.append(off); off += s1 - s0
    frames = decode(cfg)
    nfr = int(total * FPS)
    wav = f"salida/shorts/_{sid}.wav"
    build_audio(cfg, wav, total)
    silent = f"salida/shorts/_{sid}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for i in range(nfr):
        t = i / FPS
        arr = np.array(frames[min(i, len(frames) - 1)], copy=True)
        img = cairo.ImageSurface.create_for_data(memoryview(arr).cast("B"), cairo.FORMAT_ARGB32, VW, VH, VW * 4)
        small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 34, 60)
        sc = cairo.Context(small); sc.scale(60 / VH, 60 / VH); sc.translate(-(VW - 34 * VH / 60) / 2, 0)
        sc.set_source_surface(img, 0, 0); sc.paint()
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
        frame(ctx, t, img, cuts, gs, total, cfg, small)
        ff.stdin.write(bytes(s.get_data()))
    ff.stdin.close(); ff.wait()
    out = f"salida/shorts/{sid}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(silent); os.remove(wav)
    print("ok", out, round(total, 1), "s")


if __name__ == "__main__":
    for sid in (sys.argv[1:] or list(SHORTS)):
        build(sid, SHORTS[sid])
