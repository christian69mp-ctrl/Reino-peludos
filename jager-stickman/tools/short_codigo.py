"""Reel vertical «Código → vídeo»: arriba se escribe el código a toda velocidad y,
abajo, la escena se construye en directo con cada línea que se ejecuta.

Uso: python3 tools/short_codigo.py              → salida/short_codigo_resultado.mp4
     python3 tools/short_codigo.py --still 3,8 out.png
"""
import math
import os
import random
import re
import subprocess
import sys
import wave
from multiprocessing import Pool

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import short_editor as SE  # noqa: E402  (fija el directorio de trabajo y comparte piezas)
from jager import audio as A  # noqa: E402
from jager.fx import back, ease, ease_out, glow, lerp, pop_text, rounded, stamp, text_center, win  # noqa: E402

W, H, FPS = 1080, 1920, 30
MONO = "JetBrains Mono"
INK, WHITE, GOLD, GREEN, RED = SE.INK, SE.WHITE, SE.GOLD, SE.GREEN, SE.RED
BLUE = (0.35, 0.7, 1.0)

T_CODE = 2.0
CPS = 50.0
T_RENDER_LEN = 1.2
CLIP_LEN = 3.3
CTA_LEN = 1.5

CODE = [
    ("from jager import Escena, Jager, fx", None),
    ("", None),
    ("# 1 · escenario", None),
    ('escena = Escena("rayos_x", fps=30)', None),
    ("escena.fondo(zapateria(luz=0.9))", "BG"),
    ("escena.add(fluoroscopio(on=True))", "MID"),
    ("", None),
    ("# 2 · protagonista", None),
    ('jager = Jager(pose="celebrar", ojos="estrella")', "JAGER"),
    ("escena.add(jager.salta(alto=12))", None),
    ("", None),
    ("# 3 · textos y efectos", None),
    ('escena.texto("¡VEO MIS HUESOS!", efecto="pop")', "TITLE"),
    ("escena.hud(ranking=3, peligro=0.7)", "HUD"),
    ('escena.sfx("whoosh", "pop", "boom")', "SFX"),
    ('escena.musica("minueto_moda", vol=0.55)', "MUSIC"),
    ("", None),
    ("# 4 · acabado", None),
    ('escena.color(lut="jager", contraste=1.2)', "COLOR"),
    ('escena.render("video_final.mp4")', "RENDER"),
]

# ----------------------------------------------------------------------------- horario de tecleo
SCHED = []          # (t0, t1, texto, tag, t_ejecución)
_t = T_CODE
for _s, _tag in CODE:
    d = 0.06 if not _s else len(_s) / (CPS * (1.6 if _s.startswith("#") else 1.0))
    SCHED.append((_t, _t + d, _s, _tag, _t + d + 0.05 if _tag else None))
    _t += d + (0.32 if _tag else 0.07)
T_CODE_END = _t
T_RENDER = T_CODE_END
T_CLIP = T_RENDER + T_RENDER_LEN + 0.25
T_CTA = T_CLIP + CLIP_LEN - 0.9
TOTAL = T_CLIP + CLIP_LEN + CTA_LEN - 0.9
EXEC = {tag: te for (_, _, _, tag, te) in SCHED if tag}
BEAM = 0.3          # lo que tarda el rayo en llegar abajo
ARR = {k: v + BEAM for k, v in EXEC.items()}

# la escena compartida aparece cuando llega cada rayo
SE.L_BG, SE.L_MID, SE.L_JAGER = ARR["BG"], ARR["MID"], ARR["JAGER"]
SE.L_TITLE, SE.L_CHIP, SE.L_HUD = ARR["TITLE"], ARR["HUD"], ARR["HUD"] + 0.15
SE.COLOR_W0, SE.COLOR_W1 = ARR["COLOR"], ARR["COLOR"] + 0.6

# ----------------------------------------------------------------------------- geometría
CODE_WIN = (30, 236, 1050, 1046)
GUT = 78
LX = CODE_WIN[0] + GUT + 16
LY0 = CODE_WIN[1] + 76
LH = 36
FS = 25
CW = None


def char_w():
    global CW
    if CW is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c = cairo.Context(s)
        c.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(FS)
        CW = c.text_extents("M" * 10).x_advance / 10
    return CW


RES_WIN = (30, 1090, 1050, 1708)
RX, RY = RES_WIN[0], RES_WIN[1] + 44
RW = RES_WIN[2] - RES_WIN[0]
RH = RW * 9 / 16
RS = RW / 1920
TARGET = {"BG": (960, 540), "MID": (700, 580), "JAGER": (1300, 560), "TITLE": (1250, 150),
          "HUD": (260, 990), "SFX": (960, 540), "MUSIC": (960, 540), "COLOR": (960, 540), "RENDER": (960, 540)}


def rpt(x, y):
    return RX + x * RS, RY + y * RS


def line_y(i):
    return LY0 + i * LH


# ----------------------------------------------------------------------------- resaltado de sintaxis
COL = {"kw": (1.0, 0.45, 0.65), "str": (0.6, 0.9, 0.45), "num": (1.0, 0.65, 0.3), "com": (0.45, 0.48, 0.56),
       "fn": (0.45, 0.75, 1.0), "arg": (1.0, 0.8, 0.4), "txt": (0.88, 0.9, 0.95), "pun": (0.65, 0.68, 0.75)}
TOK = re.compile(r'(?P<com>#.*)|(?P<str>"[^"]*"?)|(?P<num>\b\d+(\.\d+)?\b)|(?P<kw>\b(from|import|True|False)\b)'
                 r'|(?P<id>[A-Za-z_áéíóúñ][\wáéíóúñ]*)|(?P<pun>[^\w\s])|(?P<sp>\s+)')


def tokens(s):
    out = []
    for m in TOK.finditer(s):
        k = m.lastgroup
        v = m.group()
        if k == "id":
            rest = s[m.end():]
            k = "fn" if rest.startswith("(") else ("arg" if rest.startswith("=") and not rest.startswith("==") and "(" in s[:m.start()] else "txt")
        elif k == "sp":
            k = "txt"
        out.append((v, k))
    return out


def draw_code_line(ctx, i, s, n):
    """Dibuja los n primeros caracteres de la línea i; devuelve la x del cursor."""
    x = LX
    y = line_y(i)
    ctx.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(FS)
    left = n
    for v, k in tokens(s):
        if left <= 0:
            break
        v = v[:left]
        left -= len(v)
        ctx.move_to(x, y + 9); ctx.set_source_rgb(*COL[k]); ctx.show_text(v)
        x += len(v) * char_w()
    return x


# ----------------------------------------------------------------------------- ventanas
def window(ctx, box, title, accent):
    x0, y0, x1, y1 = box
    rounded(ctx, x0 + 8, y0 + 14, x1 - x0, y1 - y0, 22); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    rounded(ctx, x0, y0, x1 - x0, y1 - y0, 22); ctx.set_source_rgb(0.075, 0.08, 0.1); ctx.fill_preserve()
    ctx.set_source_rgba(*accent, 0.8); ctx.set_line_width(3); ctx.stroke()
    for i, c in enumerate(((1, 0.37, 0.34), (1, 0.75, 0.2), (0.3, 0.8, 0.35))):
        ctx.arc(x0 + 30 + i * 24, y0 + 24, 8, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill()
    SE.txt(ctx, title, (x0 + x1) / 2, y0 + 24, 18, (0.7, 0.72, 0.78), align="c")


def draw_code(ctx, t):
    window(ctx, CODE_WIN, "escena.py  —  CÓDIGO", BLUE)
    x0, y0, x1, y1 = CODE_WIN
    ctx.rectangle(x0 + 2, y0 + 48, GUT, y1 - y0 - 50); ctx.set_source_rgb(0.06, 0.065, 0.08); ctx.fill()
    caret = None
    for i, (t0, t1, s, tag, te) in enumerate(SCHED):
        if t < t0 and i > 0:
            break
        n = len(s) if t >= t1 else int(len(s) * win(t, t0, t1))
        yy = line_y(i)
        SE.txt(ctx, str(i + 1), x0 + GUT - 12, yy, 18, (0.4, 0.42, 0.5), False, align="r")
        if te and t >= te:
            f = 1 - win(t, te, te + 0.5)
            if f > 0:
                ctx.rectangle(x0 + GUT + 4, yy - LH / 2 + 2, x1 - x0 - GUT - 8, LH - 4)
                ctx.set_source_rgba(0.3, 0.95, 0.55, 0.28 * f); ctx.fill()
        cx = draw_code_line(ctx, i, s, n)
        if t0 <= t < t1 + 0.4 or (i == len(SCHED) - 1 and t >= t0):
            caret = (cx, yy)
        if te and t >= te:
            k = back(win(t, te, te + 0.2))
            ex = LX + len(s) * char_w() + 22
            if k > 0 and ex + 70 < x1:
                ctx.save(); ctx.translate(ex + 34, yy); ctx.scale(k, k)
                rounded(ctx, -34, -14, 68, 28, 14); ctx.set_source_rgb(*GREEN); ctx.fill()
                ctx.move_to(-18, 0); ctx.line_to(-10, 8); ctx.line_to(2, -7); ctx.set_source_rgb(*INK); ctx.set_line_width(3.5); ctx.stroke()
                SE.txt(ctx, "OK", 18, 0, 14, INK, align="c")
                ctx.restore()
        # autocompletado a mitad de las líneas que se ejecutan
        if tag and t0 + (t1 - t0) * 0.35 <= t < t0 + (t1 - t0) * 0.75:
            m = re.search(r"\.(\w+)\(|^(\w+) = (\w+)\(", s)
            name = (m.group(1) or m.group(3)) if m else "add"
            u = back(win(t, t0 + (t1 - t0) * 0.35, t0 + (t1 - t0) * 0.45))
            px, py = cx, yy + 22
            ctx.save(); ctx.translate(px, py); ctx.scale(1, max(0.01, u))
            rounded(ctx, 0, 0, 330, 112, 10); ctx.set_source_rgb(0.14, 0.15, 0.19); ctx.fill_preserve()
            ctx.set_source_rgb(0.3, 0.32, 0.4); ctx.set_line_width(2); ctx.stroke()
            for j, opt in enumerate((name, name + "_rapido", name + "_auto")):
                if j == 0:
                    rounded(ctx, 4, 4, 322, 34, 6); ctx.set_source_rgba(*BLUE, 0.35); ctx.fill()
                ctx.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(19)
                ctx.move_to(14, 28 + j * 36); ctx.set_source_rgb(*COL["fn"]); ctx.show_text("ƒ " + opt + "()")
            ctx.restore()
    if caret and int(t * 4) % 2 == 0 or (caret and t < T_CODE_END):
        cx, cy = caret
        glow(ctx, cx + 6, cy, 30, BLUE, 0.35)
        ctx.rectangle(cx + 1, cy - 16, 4, 32); ctx.set_source_rgb(0.9, 0.95, 1); ctx.fill()
    if t < T_CODE:
        if int(t * 3) % 2 == 0:
            ctx.rectangle(LX, line_y(0) - 16, 4, 32); ctx.set_source_rgb(0.9, 0.95, 1); ctx.fill()


def draw_result(ctx, t):
    window(ctx, RES_WIN, "video_final.mp4  —  RESULTADO", GREEN)
    ctx.save(); ctx.rectangle(RX, RY, RW, RH); ctx.clip()
    ctx.set_source_rgb(0.02, 0.02, 0.03); ctx.paint()
    if t < SE.L_BG:
        for i in range(16):
            for j in range(9):
                if (i + j) % 2 == 0:
                    ctx.rectangle(RX + i * RW / 16, RY + j * RH / 9, RW / 16, RH / 9)
        ctx.set_source_rgb(0.06, 0.06, 0.075); ctx.fill()
        SE.txt(ctx, "ESPERANDO CÓDIGO…", RX + RW / 2, RY + RH / 2, 28, (0.4, 0.42, 0.5), align="c")
    else:
        ctx.save(); ctx.translate(RX, RY); ctx.scale(RS, RS)
        SE.draw_scene(ctx, t)
        effects_scene(ctx, t)
        ctx.restore()
    for tag, ta in ARR.items():
        f = 1 - win(t, ta, ta + 0.18)
        if 0 < f < 1 or (t >= ta and f > 0):
            ctx.set_source_rgba(1, 1, 1, 0.35 * f); ctx.paint()
    draw_render_bar(ctx, t)
    ctx.restore()


def burst(ctx, x, y, u, col, n=16, r=260, seed=0):
    if not 0 < u < 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        a = k / n * 2 * math.pi + rnd.uniform(-0.2, 0.2)
        d = r * ease_out(u) * rnd.uniform(0.6, 1.0)
        s = 16 * (1 - u)
        ctx.arc(x + math.cos(a) * d, y + math.sin(a) * d, max(0.5, s), 0, 2 * math.pi)
        ctx.set_source_rgba(*col, 1 - u); ctx.fill()
    ctx.arc(x, y, r * 0.9 * ease_out(u), 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.6 * (1 - u))
    ctx.set_line_width(14 * (1 - u) + 1); ctx.stroke()


BURST_COL = {"BG": BLUE, "MID": GREEN, "JAGER": (0.8, 0.6, 1.0), "TITLE": GOLD, "HUD": RED, "SFX": (1, 0.6, 0.3),
             "MUSIC": (1, 0.5, 0.8), "COLOR": (0.3, 0.9, 1.0), "RENDER": GREEN}


def effects_scene(ctx, t):
    for i, (tag, ta) in enumerate(ARR.items()):
        x, y = TARGET[tag]
        if tag not in ("SFX", "MUSIC", "COLOR", "RENDER"):
            burst(ctx, x, y, win(t, ta, ta + 0.5), BURST_COL[tag], seed=i)
    # ondas de sonido
    ta = ARR["SFX"]
    for k, (lab, dt) in enumerate((("WHOOSH", 0.0), ("POP", 0.22), ("BOOM", 0.44))):
        u = win(t, ta + dt, ta + dt + 0.9)
        if 0 < u < 1:
            x = 560 + k * 400
            for r in range(3):
                rr = (u * 3 - r * 0.4)
                if 0 < rr < 1.5:
                    ctx.arc(x, 520, 60 + 220 * rr, 0, 2 * math.pi)
                    ctx.set_source_rgba(1, 0.6, 0.3, max(0, 0.8 - rr * 0.55)); ctx.set_line_width(12); ctx.stroke()
            pop_text(ctx, lab, x, 520, min(1, u * 4) * (1 - win(u, 0.75, 1.0)), 90, (1, 0.7, 0.35), 10)
    # notas musicales
    ta = ARR["MUSIC"]
    for k in range(9):
        u = win(t, ta + k * 0.07, ta + k * 0.07 + 1.3)
        if 0 < u < 1:
            x = 300 + k * 170 + 40 * math.sin(u * 7 + k)
            y = 950 - 760 * ease_out(u)
            ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(k + u * 5)); ctx.scale(2.2, 2.2)
            ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.rectangle(10, -62, 6, 62); ctx.rectangle(10, -62, 26, 10)
            ctx.set_source_rgba(1, 0.5, 0.8, 1 - u); ctx.fill()
            ctx.restore()


def draw_render_bar(ctx, t):
    u = win(t, T_RENDER, T_RENDER + 0.2)
    if u <= 0:
        return
    p = ease(win(t, T_RENDER + 0.1, T_RENDER + T_RENDER_LEN - 0.15))
    ctx.set_source_rgba(0, 0, 0, 0.45 * u); ctx.rectangle(RX, RY, RW, RH); ctx.fill()
    cx, cy = RX + RW / 2, RY + RH / 2
    k = back(u)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    done = p >= 1
    SE.txt(ctx, "¡LISTO!" if done else "RENDERIZANDO…", 0, -70, 44, GREEN if done else WHITE, align="c")
    rounded(ctx, -380, -22, 760, 44, 22); ctx.set_source_rgb(0.2, 0.21, 0.25); ctx.fill()
    rounded(ctx, -380, -22, max(44, 760 * p), 44, 22); ctx.set_source_rgb(*(GREEN if done else BLUE)); ctx.fill()
    SE.txt(ctx, f"{int(p * 100)} %", 0, 64, 34, WHITE, align="c")
    ctx.restore()


def draw_beams(ctx, t):
    for i, (t0, t1, s, tag, te) in enumerate(SCHED):
        if not te or not (te <= t < te + BEAM + 0.25):
            continue
        sx_, sy_ = LX + len(s) * char_w() + 10, line_y(i)
        sx_ = min(sx_, CODE_WIN[2] - 40)
        tx, ty = rpt(*TARGET[tag])
        c1 = (sx_ + 120, sy_ + 160)
        c2 = (tx + 160, ty - 260)
        col = BURST_COL[tag]
        u = ease_out(win(t, te, te + BEAM))
        fade = 1 - win(t, te + BEAM, te + BEAM + 0.25)

        def pt(v):
            a = (1 - v) ** 3; b = 3 * (1 - v) ** 2 * v; c = 3 * (1 - v) * v ** 2; d = v ** 3
            return (a * sx_ + b * c1[0] + c * c2[0] + d * tx, a * sy_ + b * c1[1] + c * c2[1] + d * ty)
        steps = 40
        for w_, al in ((22, 0.18), (10, 0.45), (4, 1.0)):
            ctx.move_to(*pt(max(0, u - 0.45)))
            for k in range(1, steps + 1):
                v = max(0, u - 0.45) + (u - max(0, u - 0.45)) * k / steps
                ctx.line_to(*pt(v))
            ctx.set_source_rgba(*col, al * fade); ctx.set_line_width(w_); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        hx, hy = pt(u)
        glow(ctx, hx, hy, 70, col, 0.8 * fade)
        ctx.arc(hx, hy, 11, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, fade); ctx.fill()


# ----------------------------------------------------------------------------- cabecera y pie
def chip(ctx, x, y, w, h, title, value, col, u):
    if u <= 0:
        return
    k = back(min(1, u))
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(k, k); ctx.translate(-w / 2, -h / 2)
    rounded(ctx, 0, 0, w, h, 22); ctx.set_source_rgba(0.1, 0.105, 0.125, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*col, 0.9); ctx.set_line_width(3); ctx.stroke()
    SE.txt(ctx, title, w / 2, 34, 22, (0.75, 0.77, 0.82), align="c")
    text_center(ctx, value, w / 2, 104, 66, col, "Inter Display")
    ctx.restore()


def draw_header(ctx, t, a=1.0):
    u = win(t, T_CODE, T_CODE + 0.3) * a
    lines = sum(1 for (t0, t1, s, _, _) in SCHED if t >= t1 and s)
    tot = sum(1 for (_, _, s, _, _) in SCHED if s)
    chip(ctx, 36, 52, 480, 160, "LÍNEAS DE CÓDIGO", f"{lines}/{tot}", GOLD, u)
    s = min(max(0.0, t - T_CODE), T_CLIP - 0.25 - T_CODE)
    chip(ctx, 564, 52, 480, 160, "TIEMPO", f"00:{int(s):02d}.{int((s % 1) * 10)}", GREEN, win(t, T_CODE + 0.1, T_CODE + 0.4) * a)


def draw_footer(ctx, t, a=1.0):
    if a <= 0:
        return
    ctx.push_group()
    tags = list(EXEC)
    for i, tag in enumerate(tags):
        x = 60 + i * 120
        done = t >= ARR[tag]
        ctx.arc(x, 1770, 26, 0, 2 * math.pi)
        ctx.set_source_rgb(*(BURST_COL[tag] if done else (0.18, 0.19, 0.22))); ctx.fill()
        if done:
            k = back(win(t, ARR[tag], ARR[tag] + 0.25))
            ctx.save(); ctx.translate(x, 1770); ctx.scale(k, k)
            ctx.move_to(-11, 0); ctx.line_to(-3, 9); ctx.line_to(12, -9); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
    cur = None
    for (t0, t1, s, tag, te) in SCHED:
        if t0 <= t and "(" in s:
            cur = s
    if t < T_CODE:
        st = "> esperando…"
    elif t >= T_RENDER + T_RENDER_LEN - 0.15:
        st = "> vídeo listo ✓"
    else:
        m = re.match(r"(\w+(\.\w+)?)\(|(\w+) = (\w+)\(", cur or "")
        st = "> ejecutando " + ((m.group(1) or m.group(4)) + "()" if m else "…")
    ctx.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(34)
    ctx.move_to(40, 1866); ctx.set_source_rgb(*(GREEN if "listo" in st else GOLD)); ctx.show_text(st)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def draw_hook(ctx, t):
    if t >= T_CODE + 0.3:
        return
    out = win(t, T_CODE, T_CODE + 0.3)
    ctx.save()
    a = 1 - out
    # resalta la ventana de la que se habla
    ctx.set_source_rgba(0, 0, 0, 0.75 * a)
    ctx.rectangle(0, 0, W, H); ctx.fill()
    ctx.translate(0, -700 * ease(out))
    pop_text(ctx, "YO ESCRIBO ESTO…", 540, 560, win(t, 0.05, 0.35), 92, BLUE, 12)
    pop_text(ctx, "…Y SALE ESTO", 540, 1300, win(t, 0.95, 1.25), 100, GREEN, 12)
    stamp(ctx, "EN SEGUNDOS", 540, 1480, win(t, 1.45, 1.85), 110, GOLD, -6)
    ctx.restore()


# ----------------------------------------------------------------------------- final
def draw_final(ctx, t):
    ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.paint()
    glow(ctx, 540, 960, 900, (0.25, 0.6, 1.0), 0.22)
    vy, vh = (H - 608) / 2, 608
    fr = SE.clip_frame(int((t - T_CLIP) * FPS))
    ctx.save(); ctx.translate(0, vy); ctx.scale(W / fr.get_width(), vh / fr.get_height())
    ctx.set_source_surface(fr, 0, 0); ctx.paint(); ctx.restore()
    cta = win(t, T_CTA, T_CTA + 0.3)
    if cta > 0:
        ctx.rectangle(0, vy, W, vh); ctx.set_source_rgba(0, 0, 0, 0.5 * cta); ctx.fill()
    ctx.rectangle(0, vy - 4, W, 4); ctx.set_source_rgb(*BLUE); ctx.fill()
    ctx.rectangle(0, vy + vh, W, 4); ctx.set_source_rgb(*GREEN); ctx.fill()
    pop_text(ctx, f"{sum(1 for c, _ in CODE if c)} LÍNEAS", 540, 260, win(t, T_CLIP + 0.05, T_CLIP + 0.35), 110, BLUE, 12)
    pop_text(ctx, "= 1 VÍDEO", 540, 420, win(t, T_CLIP + 0.45, T_CLIP + 0.75), 130, GREEN, 14, -3)
    if cta <= 0:
        pop_text(ctx, "ASÍ EDITA", 540, 1440, win(t, T_CLIP + 1.0, T_CLIP + 1.3), 90, WHITE, 12)
        pop_text(ctx, "MI AGENTE", 540, 1580, win(t, T_CLIP + 1.4, T_CLIP + 1.7), 130, GOLD, 14, -3)
    else:
        stamp(ctx, "¿LO HACES TÚ A MANO?", 540, 960, win(t, T_CTA + 0.05, T_CTA + 0.5), 78, GOLD, -5)
        k = back(win(t, T_CTA + 0.6, T_CTA + 0.9)) * (1 + 0.04 * math.sin(t * 8))
        if k > 0:
            ctx.save(); ctx.translate(540, 1500); ctx.scale(k, k)
            rounded(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgb(*RED); ctx.fill()
            text_center(ctx, "SÍGUEME PARA MÁS", 0, 0, 56, WHITE, "Inter Display")
            ctx.restore()


# ----------------------------------------------------------------------------- fotograma
def punch(t):
    z, dx, dy = 1.0, 0.0, 0.0
    for tag, ta in ARR.items():
        d = t - ta
        if 0 <= d < 0.25:
            f = 1 - d / 0.25
            z += 0.03 * f
            dx += 7 * f * math.sin(ta * 77 + d * 90)
            dy += 7 * f * math.cos(ta * 31 + d * 110)
    return z, dx, dy


def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    if t >= T_CLIP:
        draw_final(ctx, t)
        fl = 1 - win(t, T_CLIP, T_CLIP + 0.25)
        if fl > 0:
            ctx.set_source_rgba(1, 1, 1, 0.85 * fl); ctx.paint()
        return s
    ctx.set_source_rgb(0.03, 0.03, 0.045); ctx.paint()
    glow(ctx, 540, 640, 700, BLUE, 0.16)
    glow(ctx, 540, 1400, 700, GREEN, 0.12)
    z, dx, dy = punch(t)
    # transición final: la ventana de resultado se centra y crece
    tr = ease(win(t, T_CLIP - 0.45, T_CLIP))
    cx, cy = 540, 960
    tz = lerp(1.0, W / RW, tr)
    ty = lerp(0, 960 - (RY + RH / 2), tr)
    ctx.save()
    ctx.translate(cx + dx, cy + dy + ty); ctx.scale(z * tz, z * tz); ctx.translate(-cx, -cy)
    if tr < 1:
        ctx.push_group(); draw_code(ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - tr)
    draw_result(ctx, t)
    draw_beams(ctx, t)
    ctx.restore()
    draw_header(ctx, t, 1 - tr)
    draw_footer(ctx, t, 1 - tr)
    draw_hook(ctx, t)
    fl = win(t, T_CODE - 0.05, T_CODE) * (1 - win(t, T_CODE, T_CODE + 0.2))
    if fl > 0:
        ctx.set_source_rgba(1, 1, 1, 0.7 * fl); ctx.paint()
    return s


def frame_bytes(i):
    return bytes(frame(i / FPS).get_data())


# ----------------------------------------------------------------------------- audio
PENTA = [0, 2, 4, 7, 9, 12, 14, 16, 19]


def build_audio(out_wav):
    n = int(TOTAL * A.SR)
    sfx = np.zeros(n + A.SR)
    mus = np.zeros(n + A.SR)
    # gancho
    A._place(sfx, A.pop(500, 1200) * 0.8, 0.05)
    A._place(sfx, A.pop(700, 1500) * 0.8, 0.95)
    A._place(sfx, A.stamp_hit() * 0.9, 1.45)
    A._place(sfx, A.riser(1.0) * 1.4, T_CODE - 1.0)
    A._place(sfx, A.boom(1.2) * 0.9, T_CODE)
    A._place(mus, SE.beat(T_CODE, T_RENDER + T_RENDER_LEN, 128), T_CODE)
    # tecleo
    rnd = random.Random(5)
    for (t0, t1, s, tag, te) in SCHED:
        nch = len(s)
        for c in range(0, nch, 2):
            tt = t0 + (t1 - t0) * c / max(1, nch)
            A._place(sfx, SE.key_click(rnd.randrange(9999)) * rnd.uniform(0.5, 0.9), tt)
        if s:
            A._place(sfx, SE.key_click(77) * 1.2, t1)      # «enter»
    # ejecuciones
    for i, (tag, te) in enumerate(EXEC.items()):
        ta = te + BEAM
        A._place(sfx, A.whoosh(0.3) * 0.6, te)
        A._place(sfx, SE.snap("V2 JAGER") * 0.8, ta)
        A._place(sfx, A._pluck(A._midi(72 + PENTA[i]), 0.5, 0.7) * 0.55, ta)
        if tag == "JAGER":
            A._place(sfx, A.boom(0.6) * 0.5, ta)
        if tag == "SFX":
            A._place(sfx, A.whoosh(0.35) * 0.9, ta)
            A._place(sfx, A.pop() * 1.0, ta + 0.22)
            A._place(sfx, A.boom(0.8) * 0.8, ta + 0.44)
        if tag == "MUSIC":
            for k, m in enumerate((72, 76, 79, 84, 88)):
                A._place(sfx, A._bell(A._midi(m), 0.6) * 0.25, ta + k * 0.07)
        if tag == "COLOR":
            A._place(sfx, A.whoosh(0.6) * 0.8, ta)
    A._place(sfx, A.riser(T_RENDER_LEN) * 1.3, T_RENDER)
    for k in range(8):
        A._place(sfx, A.tick() * 0.5, T_RENDER + 0.1 + k * 0.12)
    A._place(sfx, A.coins(8, 0.05) * 0.8, T_RENDER + T_RENDER_LEN - 0.15)
    A._place(sfx, A.whoosh(0.5) * 0.9, T_CLIP - 0.45)
    clip = A.load("salida/_short_clip.wav")[: int(CLIP_LEN * A.SR)]
    clip = clip / (np.sqrt(np.mean(clip[np.abs(clip) > 0.02] ** 2)) + 1e-6) * 0.16
    A._place(sfx, A.boom(1.0) * 0.6, T_CLIP + 0.05)
    A._place(sfx, A.pop(700, 1500) * 0.8, T_CLIP + 0.45)
    A._place(sfx, A.stamp_hit() * 0.8, T_CTA + 0.05)
    A._place(sfx, A.pop(600, 1400) * 0.8, T_CTA + 0.6)
    A._place(mus, SE.beat(0, CTA_LEN + 0.5, 128) * 0.8, T_CTA)
    out = mus[:n] * 0.55 + sfx[:n] * 0.6
    st = int(T_CLIP * A.SR)
    e = min(n, st + len(clip))
    fade = np.ones(e - st)
    fade[-2000:] = np.linspace(1, 0, 2000)
    out[st:e] *= 0.25
    out[st:e] += clip[:e - st] * fade
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    out *= 0.95 / max(0.95, np.abs(out).max())
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(A.SR)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())


def main():
    SE.prepare_clip()
    if len(sys.argv) > 1 and sys.argv[1] == "--still":
        ts = [float(x) for x in sys.argv[2].split(",")]
        cols = min(4, len(ts)); rows = (len(ts) + cols - 1) // cols
        g = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * W // 3, rows * H // 3); gc = cairo.Context(g)
        for i, t in enumerate(ts):
            gc.save(); gc.translate((i % cols) * W // 3, (i // cols) * H // 3); gc.scale(1 / 3, 1 / 3)
            gc.set_source_surface(frame(t), 0, 0); gc.paint(); gc.restore()
        g.write_to_png(sys.argv[3])
        print("TOTAL", round(TOTAL, 2), "CODE_END", round(T_CODE_END, 2), EXEC)
        return
    wav = "salida/_short2_audio.wav"
    build_audio(wav)
    silent = "salida/_short2_video.mp4"
    nfr = int(TOTAL * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(frame_bytes, range(nfr), chunksize=4):
            ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
    out = "salida/short_codigo_resultado.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-shortest", "-movflags", "+faststart", out],
                   check=True)
    os.remove(silent)
    print("ok", out, round(TOTAL, 2))


if __name__ == "__main__":
    main()
