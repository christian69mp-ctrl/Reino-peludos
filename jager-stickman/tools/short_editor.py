"""Reel vertical: «Mira cómo edita mi agente» (todo generado por código).

Un editor de vídeo se monta solo en directo: varios cursores con nombre colocan
clips, textos, efectos, música y color a toda velocidad, mientras la vista previa
de una escena de Jager se construye capa a capa. Al final se reproduce el
resultado real (vídeo 12) con su audio.

Uso: python3 tools/short_editor.py          → salida/short_agente_editor.mp4
     python3 tools/short_editor.py --still 8.5 out.png
"""
import math
import os
import random
import subprocess
import sys
import wave
from dataclasses import dataclass
from multiprocessing import Pool

import cairo
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(ROOT)

from jager import audio as A  # noqa: E402
from jager import draw_jager, world_joints  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager.fx import back, ease, ease_out, glow, lerp, rounded, text_center, win  # noqa: E402

W, H, FPS = 1080, 1920, 30
FONT_D = "Inter Display"
INK = (0.08, 0.08, 0.1)
WHITE = (1, 1, 1)
GOLD = (1.0, 0.8, 0.2)
GREEN = (0.35, 0.95, 0.55)
RED = (1.0, 0.3, 0.3)
BLUE_SEL = (0.3, 0.65, 1.0)

T_BUILD, T_DONE, T_CLIP, CLIP_LEN = 2.6, 17.6, 18.0, 5.5
T_CTA = T_CLIP + CLIP_LEN
TOTAL = T_CTA + 3.0
CLIP_SRC, CLIP_SS = "salida/v12_n03.mp4", 14.03
FRAMES_DIR = "salida/_short_frames"
SCENE_LT0 = 13.4

# ----------------------------------------------------------------------------- geometría del editor
PANEL = (24, 300, 1032, 1250)
BIN = (40, 368, 320, 430)
PREV = (376, 368, 640, 360)
PS = PREV[2] / 1920
TL_Y0, TL_X0, TL_X1 = 812, 170, 1005
TRACKS = ["V4 COLOR", "V3 TEXTO", "V2 JAGER", "V1 FONDO", "A1 VOZ", "A2 SFX", "A3 MÚSICA"]
TRACK_COL = {"V4 COLOR": (0.3, 0.85, 0.95), "V3 TEXTO": (1.0, 0.8, 0.25), "V2 JAGER": (0.7, 0.5, 1.0),
             "V1 FONDO": (0.35, 0.6, 1.0), "A1 VOZ": (0.35, 0.9, 0.5), "A2 SFX": (1.0, 0.55, 0.3),
             "A3 MÚSICA": (1.0, 0.45, 0.75)}
LANE_H = 92
LANE0 = TL_Y0 + 52


def lane_y(track):
    return LANE0 + TRACKS.index(track) * LANE_H


def sx(s):
    return TL_X0 + s * (TL_X1 - TL_X0) / 48.0


CURSORS = {"importar": (0.35, 0.65, 1.0), "cortes": (1.0, 0.42, 0.35), "animación": (0.72, 0.52, 1.0),
           "animación 2": (0.85, 0.6, 1.0), "textos": (1.0, 0.8, 0.2), "sfx": (0.3, 0.92, 0.6),
           "sfx 2": (0.55, 1.0, 0.45), "música": (1.0, 0.5, 0.8), "color": (0.3, 0.85, 0.95)}

FILES = [("voz_gancho.wav", "A1 VOZ"), ("voz_n03.wav", "A1 VOZ"), ("jager_chulo.anim", "V2 JAGER"),
         ("jager_celebrar.anim", "V2 JAGER"), ("zapateria_bg.svg", "V1 FONDO"), ("fluoroscopio.svg", "V1 FONDO"),
         ("titulo_huesos.txt", "V3 TEXTO"), ("chip_ranking.txt", "V3 TEXTO"), ("whoosh_01.wav", "A2 SFX"),
         ("pop_02.wav", "A2 SFX"), ("stamp_hit.wav", "A2 SFX"), ("riser_03.wav", "A2 SFX"),
         ("minueto_moda.wav", "A3 MÚSICA"), ("lut_jager.cube", "V4 COLOR")]


def bin_row(i):
    return BIN[0] + 14, BIN[1] + 48 + i * 27


# ----------------------------------------------------------------------------- eventos
@dataclass
class Ev:
    t: float                 # momento en que se suelta
    cursor: str
    kind: str                # clip | row | cut | key | prev
    track: str = ""
    s0: float = 0.0
    s1: float = 0.0
    label: str = ""
    src: tuple = (0, 0)
    dst: tuple = (0, 0)
    drag: float = 0.22
    note: int = 0


def build_events():
    rnd = random.Random(7)
    ev = []

    def src_for(track):
        idx = [i for i, (_, tr) in enumerate(FILES) if tr == track]
        x, y = bin_row(rnd.choice(idx))
        return (x + 120, y)

    # importar: filas del panel de medios
    for i in range(len(FILES)):
        x, y = bin_row(i)
        ev.append(Ev(2.75 + i * 0.1, "importar", "row", src=(x + 300, y + 60), dst=(x + 140, y), drag=0.08, note=i))
    # voz
    for i, (a, b) in enumerate(((0, 9.5), (9.8, 21), (21.3, 33), (33.4, 46))):
        ev.append(Ev(3.75 + i * 0.3, "cortes" if i % 2 else "importar", "clip", "A1 VOZ", a, b, f"voz_{i + 1}",
                     src_for("A1 VOZ"), (sx((a + b) / 2), lane_y("A1 VOZ") + 36)))
    for i, s in enumerate((5, 14, 17.5, 26, 38)):
        ev.append(Ev(4.95 + i * 0.15, "cortes", "cut", "A1 VOZ", s, s, src=(sx(s), lane_y("A1 VOZ") - 30),
                     dst=(sx(s), lane_y("A1 VOZ") + 36), drag=0.1))
    # fondo + capas de la escena
    for i, (a, b) in enumerate(((0, 15), (15.2, 31), (31.2, 46))):
        ev.append(Ev(5.1 + i * 0.35, "animación", "clip", "V1 FONDO", a, b, ["zapatería", "zapatería 2", "zapatería 3"][i],
                     src_for("V1 FONDO"), (sx((a + b) / 2), lane_y("V1 FONDO") + 36)))
    cuts = [0, 6, 13, 20, 28, 37, 46]
    for i in range(6):
        a, b = cuts[i] + 0.15, cuts[i + 1]
        ev.append(Ev(5.95 + i * 0.28, "animación 2", "clip", "V2 JAGER", a, b, ["chulo", "presentar", "celebrar", "miedo", "facepalm", "sorpresa"][i],
                     src_for("V2 JAGER"), (sx((a + b) / 2), lane_y("V2 JAGER") + 36)))
    ev.append(Ev(6.5, "animación", "prev", label="mid", src=src_for("V1 FONDO"), dst=pv(700, 600), drag=0.3))
    # textos
    tx = [(1, 4), (5, 8), (9.5, 12.5), (14, 16), (18, 22), (24, 27), (29.5, 33), (35, 38), (40, 44)]
    tl = ["Nº 3", "AÑOS 20-50", "FLUOROSCOPIO", "¡HUESOS!", "RADIACIÓN", "SIN PROTECCIÓN", "PROHIBIDAS", "MILLONES", "QUEDAN 2"]
    for i, (a, b) in enumerate(tx):
        ev.append(Ev(7.45 + i * 0.27, "textos", "clip", "V3 TEXTO", a, b, tl[i], src_for("V3 TEXTO"),
                     (sx((a + b) / 2), lane_y("V3 TEXTO") + 36), drag=0.16))
    # efectos (dos cursores alternos)
    used = []
    for i in range(18):
        a = 0.5 + i * 2.55 + rnd.uniform(-0.3, 0.3)
        b = a + rnd.uniform(0.9, 1.5)
        used.append((a, b))
        ev.append(Ev(9.05 + i * 0.165, "sfx" if i % 2 == 0 else "sfx 2", "clip", "A2 SFX", a, b, "", src_for("A2 SFX"),
                     (sx((a + b) / 2), lane_y("A2 SFX") + 36), drag=0.14, note=i))
    # música + puntos de volumen
    ev.append(Ev(12.3, "música", "clip", "A3 MÚSICA", 0, 46, "minueto_moda.wav", src_for("A3 MÚSICA"),
                 (sx(23), lane_y("A3 MÚSICA") + 36), drag=0.35))
    for k, s in enumerate((4, 9, 15, 22, 30, 41)):
        ev.append(Ev(12.65 + k * 0.11, "música", "key", "A3 MÚSICA", s, s, src=(sx(s), lane_y("A3 MÚSICA") + 20),
                     dst=(sx(s), lane_y("A3 MÚSICA") + (22 if k % 2 else 50)), drag=0.06, note=k))
    # color
    ev.append(Ev(13.3, "color", "clip", "V4 COLOR", 0, 46, "LUT · ajuste", src_for("V4 COLOR"),
                 (sx(23), lane_y("V4 COLOR") + 36), drag=0.3))
    ev.append(Ev(14.0, "color", "prev", label="color", src=(BIN[0] + 160, BIN[1] + 200), dst=pv(960, 540), drag=0.5))
    return sorted(ev, key=lambda e: e.t)


def pv(x, y):
    """Punto de la escena (1920x1080) → lienzo."""
    return PREV[0] + x * PS, PREV[1] + y * PS


EVENTS = build_events()
CLIPS = [e for e in EVENTS if e.kind == "clip"]
BY_CURSOR = {}
for _e in EVENTS:
    BY_CURSOR.setdefault(_e.cursor, []).append(_e)
STEPS_T = [e.t for e in EVENTS]

# momentos en que aparecen las capas de la vista previa
L_BG = 5.1
L_JAGER = 5.95
L_MID = 6.5
L_CHIP, L_TITLE, L_HUD = 7.45, 7.99, 8.8
COLOR_W0, COLOR_W1 = 14.0, 14.7

PHASES = [("IMPORTAR", 2.6, 3.9, "IMPORTANDO 14 ARCHIVOS"), ("VOZ Y CORTES", 3.6, 5.8, "CORTANDO LA VOZ"),
          ("ANIMACIÓN", 5.0, 7.6, "ANIMANDO A JAGER"), ("TEXTOS", 7.4, 9.7, "COLOCANDO TEXTOS"),
          ("EFECTOS", 9.0, 12.1, "SINCRONIZANDO 18 EFECTOS"), ("MÚSICA", 12.1, 13.3, "MEZCLANDO LA MÚSICA"),
          ("COLOR", 13.2, 14.9, "CORRIGIENDO EL COLOR"), ("EXPORTAR", 15.0, T_DONE, "EXPORTANDO")]

CAM_KEYS = [(0.0, 540, 920, 1.0), (2.6, 540, 920, 1.0), (2.9, 330, 640, 1.3), (3.6, 330, 640, 1.3),
            (3.95, 590, 1150, 1.12), (7.15, 590, 1150, 1.12), (7.45, 696, 590, 1.3), (8.95, 696, 590, 1.3),
            (9.25, 590, 1210, 1.2), (12.9, 590, 1210, 1.2), (13.2, 540, 900, 1.0), (17.2, 540, 900, 1.0),
            (T_CLIP, PREV[0] + PREV[2] / 2, PREV[1] + PREV[3] / 2, W / PREV[2])]


def cam(t):
    for (t0, x0, y0, z0), (t1, x1, y1, z1) in zip(CAM_KEYS, CAM_KEYS[1:]):
        if t <= t1:
            u = ease(win(t, t0, t1))
            return lerp(x0, x1, u), lerp(y0, y1, u), lerp(z0, z1, u)
    return CAM_KEYS[-1][1:]


def shake(t):
    dx = dy = 0.0
    for e in EVENTS:
        d = t - e.t
        if 0 <= d < 0.12 and e.kind in ("clip", "cut", "prev"):
            a = 5 * (1 - d / 0.12)
            dx += a * math.sin(e.t * 91 + d * 120)
            dy += a * math.cos(e.t * 37 + d * 140)
    return dx, dy


# ----------------------------------------------------------------------------- cursores
def cursor_pos(name, t):
    evs = BY_CURSOR[name]
    park = (W + 80, 1500 + 60 * list(CURSORS).index(name)) if name != "importar" else (W + 80, 500)
    prev = None
    for e in evs:
        tp = e.t - e.drag
        if t < tp:
            if prev is None:
                u = ease(win(t, tp - 0.45, tp))
                return lerp(park[0], e.src[0], u), lerp(park[1], e.src[1], u), False
            u = ease(win(t, prev.t, tp))
            return lerp(prev.dst[0], e.src[0], u), lerp(prev.dst[1], e.src[1], u), False
        if t <= e.t:
            u = ease_out(win(t, tp, e.t))
            return lerp(e.src[0], e.dst[0], u), lerp(e.src[1], e.dst[1], u), True
        prev = e
    w = 6 * math.sin(t * 3 + len(name))
    return prev.dst[0] + w, prev.dst[1] + w * 0.5, False


def draw_cursor(ctx, x, y, col, label, pressed, alpha=1.0):
    ctx.save(); ctx.translate(x, y)
    s = 0.88 if pressed else 1.0
    ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 34); ctx.line_to(9, 26); ctx.line_to(16, 41); ctx.line_to(22, 38)
    ctx.line_to(15, 23); ctx.line_to(26, 23); ctx.close_path()
    ctx.set_source_rgba(*col, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.set_line_width(2.5); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    ctx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(17)
    e = ctx.text_extents(label)
    rounded(ctx, 22, 40, e.width + 22, 28, 14); ctx.set_source_rgba(*col, alpha); ctx.fill()
    ctx.move_to(33 - e.x_bearing, 54 - e.height / 2 - e.y_bearing); ctx.set_source_rgba(*INK, alpha); ctx.show_text(label)
    ctx.restore()


# ----------------------------------------------------------------------------- piezas del editor
def txt(ctx, s, x, y, size, col=WHITE, bold=True, alpha=1.0, align="l"):
    ctx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(s)
    dx = {"l": 0, "c": -e.width / 2, "r": -e.width}[align]
    ctx.move_to(x + dx - e.x_bearing, y - e.height / 2 - e.y_bearing)
    ctx.set_source_rgba(*col, alpha); ctx.show_text(s)
    return e.width


def clip_shape(ctx, x0, x1, y, col, label, kind, alpha=1.0, seed=0, h=72):
    w = max(8, x1 - x0)
    rounded(ctx, x0, y, w, h, 9); ctx.set_source_rgba(*col, alpha); ctx.fill()
    rounded(ctx, x0, y, w, 16, 8); ctx.set_source_rgba(1, 1, 1, 0.25 * alpha); ctx.fill()
    if kind == "audio":
        rnd = random.Random(seed)
        ctx.set_source_rgba(*INK, 0.55 * alpha); ctx.set_line_width(2)
        n = int(w / 5)
        for k in range(n):
            a = rnd.uniform(0.15, 1.0) * (0.5 + 0.5 * math.sin(k * 0.4 + seed))
            xx = x0 + 3 + k * 5
            ctx.move_to(xx, y + 44 - 20 * a); ctx.line_to(xx, y + 44 + 20 * a)
        ctx.stroke()
    if label and w > 40:
        ctx.save(); ctx.rectangle(x0, y, w, h); ctx.clip()
        txt(ctx, label, x0 + 8, y + 9, 13, INK, alpha=alpha)
        ctx.restore()


def clip_kind(track):
    return "audio" if track.startswith("A") else "video"


def draw_bin(ctx, t):
    x, y, w, h = BIN
    rounded(ctx, x, y, w, h, 12); ctx.set_source_rgb(0.13, 0.135, 0.155); ctx.fill()
    txt(ctx, "MEDIOS", x + 14, y + 22, 16, (0.7, 0.72, 0.78))
    n = sum(1 for e in EVENTS if e.kind == "row" and e.t <= t)
    txt(ctx, f"{n} archivos", x + w - 14, y + 22, 14, (0.5, 0.52, 0.58), False, align="r")
    for e in EVENTS:
        if e.kind != "row" or t < e.t - e.drag:
            continue
        name, tr = FILES[e.note]
        rx, ry = bin_row(e.note)
        u = win(t, e.t - e.drag, e.t)
        k = back(win(t, e.t, e.t + 0.25))
        ox = lerp(80, 0, ease_out(u))
        ctx.save(); ctx.translate(rx + ox, ry)
        if t - e.t < 0.3:
            rounded(ctx, -6, -12, w - 16, 25, 6); ctx.set_source_rgba(*BLUE_SEL, 0.35 * (1 - win(t, e.t, e.t + 0.3))); ctx.fill()
        ctx.rectangle(0, -7, 14 * max(0.3, k), 14); ctx.set_source_rgb(*TRACK_COL[tr]); ctx.fill()
        txt(ctx, name, 24, 0, 15, (0.88, 0.9, 0.94), False, alpha=min(1, u * 2))
        ctx.restore()


def draw_wheels(ctx, t):
    u = win(t, 13.35, 13.7) * (1 - win(t, 15.0, 15.3))
    if u <= 0:
        return
    x, y, w, h = BIN
    rounded(ctx, x, y, w, h, 12); ctx.set_source_rgba(0.1, 0.105, 0.12, 0.96 * min(1, u * 2)); ctx.fill()
    txt(ctx, "COLOR", x + 14, y + 22, 16, (0.7, 0.72, 0.78), alpha=u)
    for i, lab in enumerate(("SOMBRAS", "MEDIOS", "LUCES")):
        cx, cy, r = x + 58 + i * 102, y + 150, 42
        k = back(win(t, 13.4 + i * 0.12, 13.7 + i * 0.12))
        if k <= 0:
            continue
        for a in range(24):
            ang = a / 24 * 2 * math.pi
            col = (0.5 + 0.5 * math.cos(ang), 0.5 + 0.5 * math.cos(ang - 2.1), 0.5 + 0.5 * math.cos(ang + 2.1))
            ctx.move_to(cx, cy); ctx.arc(cx, cy, r * k, ang, ang + 2 * math.pi / 24 + 0.02)
            ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
        ctx.arc(cx, cy, r * k * 0.35, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.6); ctx.fill()
        a = 1.2 + i + 2.5 * ease(win(t, 13.6 + i * 0.2, 14.4 + i * 0.2))
        ctx.arc(cx + math.cos(a) * r * 0.55 * k, cy + math.sin(a) * r * 0.55 * k, 7, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
        txt(ctx, lab, cx, cy + 66, 12, (0.7, 0.72, 0.78), align="c", alpha=u)
    for i, lab in enumerate(("CONTRASTE", "SATURACIÓN", "TEMPERATURA")):
        yy = y + 260 + i * 52
        txt(ctx, lab, x + 14, yy, 13, (0.7, 0.72, 0.78), alpha=u)
        ctx.rectangle(x + 14, yy + 16, w - 28, 4); ctx.set_source_rgba(0.3, 0.31, 0.35, u); ctx.fill()
        v = lerp(0.5, (0.72, 0.85, 0.62)[i], ease(win(t, 13.7 + i * 0.25, 14.4 + i * 0.25)))
        ctx.arc(x + 14 + (w - 28) * v, yy + 18, 8, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, u); ctx.fill()


# ----------------------------------------------------------------------------- vista previa (escena real)
_SC = None


def scene():
    global _SC
    if _SC is None:
        import v12_escenas as E
        _SC = E.S03a()
    return _SC


def layer(ctx, u, draw, rise=0.0):
    if u <= 0:
        return
    ctx.push_group()
    draw()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1.0, u))


def draw_scene(ctx, t, full_ui=False):
    sc = scene()
    lt = SCENE_LT0 + max(0, t - 5.0) * 0.5
    jp, _ = sc.jager(lt)
    # fondo con barrido
    u_bg = ease(win(t, L_BG, L_BG + 0.4))
    if u_bg > 0:
        ctx.save(); ctx.rectangle(0, 0, 1920 * u_bg, 1080); ctx.clip(); sc.bg(ctx, lt); ctx.restore()
    layer(ctx, win(t, L_MID, L_MID + 0.25), lambda: sc.mid(ctx, lt, jp))

    def jag():
        M.shadow(ctx, world_joints(jp)["hip"][0], jp.ground + 4, 120 * jp.scale / 1.9)
        draw_jager(ctx, jp)
    uj = win(t, L_JAGER, L_JAGER + 0.25)
    if uj > 0:
        ctx.save(); ctx.translate(0, -120 * (1 - ease_out(uj))); layer(ctx, uj, jag); ctx.restore()
    layer(ctx, 1.0 if t >= L_JAGER else 0, lambda: sc.front(ctx, lt, jp))
    # textos y HUD por zonas
    zones = [(L_CHIP, (0, 0, 560, 170)), (L_TITLE, (560, 0, 1360, 320)), (L_HUD, (0, 900, 760, 180))]
    for t0, (x, y, w, h) in zones:
        u = 1.0 if full_ui else win(t, t0, t0 + 0.2)
        if u <= 0:
            continue
        k = back(win(t, t0, t0 + 0.3))
        cx, cy = x + w / 2, y + h / 2
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
        ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy)
        layer(ctx, u, lambda: sc.ui(ctx, lt, jp))
        ctx.restore()
    # corrección de color: antes, imagen «en bruto» (desaturada y plana)
    wx = 1920 * ease(win(t, COLOR_W0, COLOR_W1))
    if wx < 1920:
        ctx.save(); ctx.rectangle(wx, 0, 1920 - wx, 1080); ctx.clip()
        ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.set_source_rgb(0.5, 0.5, 0.5); ctx.paint_with_alpha(0.75)
        ctx.set_operator(cairo.OPERATOR_OVER); ctx.set_source_rgba(0.5, 0.5, 0.52, 0.18); ctx.paint()
        ctx.restore()
        if wx > 0:
            ctx.rectangle(wx - 3, 0, 6, 1080); ctx.set_source_rgb(1, 1, 1); ctx.fill()


SEL_BOXES = [(L_BG, (8, 8, 1904, 1064)), (L_JAGER, (1110, 330, 380, 590)), (L_MID, (420, 260, 640, 640)),
             (L_CHIP, (40, 30, 320, 100)), (L_TITLE, (830, 90, 840, 130)), (L_HUD, (120, 950, 420, 80))]


def draw_preview(ctx, t):
    x, y, w, h = PREV
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_source_rgb(0.02, 0.02, 0.03); ctx.paint()
    if t < L_BG:
        for i in range(0, 16):
            for j in range(0, 9):
                if (i + j) % 2 == 0:
                    ctx.rectangle(x + i * w / 16, y + j * h / 9, w / 16, h / 9)
        ctx.set_source_rgb(0.06, 0.06, 0.075); ctx.fill()
        txt(ctx, "SIN CLIPS", x + w / 2, y + h / 2, 22, (0.4, 0.42, 0.5), align="c")
    else:
        ctx.save(); ctx.translate(x, y); ctx.scale(PS, PS)
        draw_scene(ctx, t)
        for t0, (bx, by, bw, bh) in SEL_BOXES:
            d = t - t0
            if 0 <= d < 0.6:
                a = 1 - win(t, t0 + 0.35, t0 + 0.6)
                ctx.rectangle(bx, by, bw, bh); ctx.set_source_rgba(*BLUE_SEL, a); ctx.set_line_width(7); ctx.stroke()
                for hx, hy in ((bx, by), (bx + bw, by), (bx, by + bh), (bx + bw, by + bh)):
                    ctx.rectangle(hx - 12, hy - 12, 24, 24); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
        ctx.restore()
    ctx.restore()
    rounded(ctx, x, y, w, h, 4); ctx.set_source_rgb(0.25, 0.26, 0.3); ctx.set_line_width(2); ctx.stroke()


def timecode(t):
    f = max(0.0, (t - T_BUILD)) * 2.9
    return f"00:00:{int(f) % 60:02d}:{int((f % 1) * 30):02d}"


def draw_transport(ctx, t):
    x, y = PREV[0], PREV[1] + PREV[3] + 8
    txt(ctx, timecode(t), x + 6, y + 24, 20, (1.0, 0.55, 0.3))
    cx = x + PREV[2] / 2
    for i, dx in enumerate((-70, -24, 24, 70)):
        ctx.arc(cx + dx, y + 24, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.18, 0.19, 0.22); ctx.fill()
    ctx.move_to(cx - 30, y + 14); ctx.line_to(cx - 30, y + 34); ctx.line_to(cx - 16, y + 24); ctx.close_path()
    ctx.set_source_rgb(0.9, 0.9, 0.95); ctx.fill()
    txt(ctx, "1080p · 30 fps", x + PREV[2] - 6, y + 24, 15, (0.55, 0.57, 0.63), False, align="r")


def playhead_s(t):
    if t < T_BUILD:
        return 0.0
    if t < 15.0:
        return 2 + 40 * (0.5 + 0.5 * math.sin((t - T_BUILD) * 1.3 - 1.4)) ** 1.2
    return lerp(0, 46, ease(win(t, 15.0, T_DONE - 0.3)))


def draw_timeline(ctx, t):
    x0, y0, x1 = 40, TL_Y0, 1016
    rounded(ctx, x0, y0, x1 - x0, LANE0 - y0 + LANE_H * len(TRACKS) + 6, 12); ctx.set_source_rgb(0.115, 0.12, 0.14); ctx.fill()
    # regla
    for s in range(0, 49, 2):
        xx = sx(s)
        ctx.move_to(xx, y0 + 30); ctx.line_to(xx, y0 + (44 if s % 10 == 0 else 38))
        if s % 10 == 0:
            txt(ctx, f"00:{s:02d}", xx + 4, y0 + 18, 13, (0.55, 0.57, 0.63), False)
    ctx.set_source_rgb(0.4, 0.42, 0.48); ctx.set_line_width(1.5); ctx.stroke()
    for i, tr in enumerate(TRACKS):
        ly = LANE0 + i * LANE_H
        ctx.rectangle(TL_X0 - 4, ly - 4, TL_X1 - TL_X0 + 8, LANE_H - 6); ctx.set_source_rgb(0.145, 0.15, 0.175); ctx.fill()
        rounded(ctx, x0 + 8, ly - 4, 118, LANE_H - 6, 8); ctx.set_source_rgb(0.17, 0.175, 0.2); ctx.fill()
        ctx.rectangle(x0 + 8, ly - 4, 6, LANE_H - 6); ctx.set_source_rgb(*TRACK_COL[tr]); ctx.fill()
        txt(ctx, tr.split()[0], x0 + 22, ly + 22, 17, WHITE)
        txt(ctx, tr.split()[1], x0 + 22, ly + 50, 12, (0.62, 0.64, 0.7), False)
    # clips colocados
    for e in CLIPS:
        if t < e.t:
            continue
        k = back(win(t, e.t, e.t + 0.16))
        x_a, x_b = sx(e.s0), sx(e.s1)
        cx, cy = (x_a + x_b) / 2, lane_y(e.track) + 36
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, lerp(1.25, 1.0, k) if k < 1 else 1); ctx.translate(-cx, -cy)
        clip_shape(ctx, x_a, x_b, lane_y(e.track), TRACK_COL[e.track], e.label, clip_kind(e.track), seed=int(e.s0 * 10))
        ctx.restore()
        fl = 1 - win(t, e.t, e.t + 0.22)
        if fl > 0:
            rounded(ctx, x_a - 3, lane_y(e.track) - 3, x_b - x_a + 6, 78, 10)
            ctx.set_source_rgba(1, 1, 1, fl); ctx.set_line_width(3); ctx.stroke()
    # cortes
    for e in EVENTS:
        if e.kind == "cut" and t >= e.t:
            xx = sx(e.s0); ly = lane_y(e.track)
            ctx.rectangle(xx - 2.5, ly - 2, 5, 76); ctx.set_source_rgb(0.115, 0.12, 0.14); ctx.fill()
            fl = 1 - win(t, e.t, e.t + 0.25)
            if fl > 0:
                ctx.move_to(xx, ly - 14); ctx.line_to(xx, ly + 88); ctx.set_source_rgba(1, 0.42, 0.35, fl)
                ctx.set_line_width(4); ctx.stroke()
    # puntos de volumen de la música
    keys = [e for e in EVENTS if e.kind == "key" and t >= e.t]
    if keys:
        pts = [(sx(0), lane_y("A3 MÚSICA") + 50)] + [e.dst for e in keys]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(2.5); ctx.stroke()
        for e in keys:
            r = 7 * back(win(t, e.t, e.t + 0.15))
            ctx.arc(e.dst[0], e.dst[1], max(0.1, r), 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.3); ctx.fill()
    # cabezal
    px = sx(playhead_s(t))
    ctx.move_to(px, y0 + 26); ctx.line_to(px, LANE0 + LANE_H * len(TRACKS) - 8)
    ctx.set_source_rgb(1, 0.3, 0.3); ctx.set_line_width(2.5); ctx.stroke()
    ctx.move_to(px - 10, y0 + 22); ctx.line_to(px + 10, y0 + 22); ctx.line_to(px, y0 + 36); ctx.close_path(); ctx.fill()


def draw_dragged(ctx, t):
    for e in EVENTS:
        if e.kind != "clip" or not (e.t - e.drag <= t < e.t):
            continue
        x, y, _ = cursor_pos(e.cursor, t)
        w = min(260, sx(e.s1) - sx(e.s0))
        ctx.save(); ctx.translate(x - w / 2, y - 30)
        rounded(ctx, 6, 10, w, 72, 9); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
        clip_shape(ctx, 0, w, 0, TRACK_COL[e.track], e.label, clip_kind(e.track), 0.92, int(e.s0 * 10))
        ctx.restore()


def draw_editor(ctx, t):
    x, y, x1, y1 = PANEL
    rounded(ctx, x, y, x1 - x, y1 - y, 22); ctx.set_source_rgb(0.085, 0.09, 0.105); ctx.fill_preserve()
    ctx.set_source_rgb(0.2, 0.21, 0.25); ctx.set_line_width(2); ctx.stroke()
    for i, c in enumerate(((1, 0.37, 0.34), (1, 0.75, 0.2), (0.3, 0.8, 0.35))):
        ctx.arc(x + 30 + i * 24, y + 26, 8, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill()
    txt(ctx, "Jager_modas_peligrosas  ·  Timeline 1", (x + x1) / 2, y + 26, 17, (0.7, 0.72, 0.78), align="c")
    draw_bin(ctx, t)
    draw_wheels(ctx, t)
    draw_preview(ctx, t)
    draw_transport(ctx, t)
    draw_timeline(ctx, t)
    draw_dragged(ctx, t)
    if t < 15.2:
        a = 1 - win(t, 14.9, 15.2)
        for name, col in CURSORS.items():
            cx, cy, pressed = cursor_pos(name, t)
            draw_cursor(ctx, cx, cy, col, name, pressed, a)
    draw_export(ctx, t)


def draw_export(ctx, t):
    u = win(t, 15.0, 15.25) * (1 - win(t, T_DONE - 0.1, T_DONE + 0.1))
    if u <= 0:
        return
    k = back(win(t, 15.0, 15.3))
    cx, cy = 528, 980
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rounded(ctx, -360, -150, 720, 300, 24); ctx.set_source_rgba(0.1, 0.105, 0.125, 0.97); ctx.fill_preserve()
    ctx.set_source_rgb(*BLUE_SEL); ctx.set_line_width(3); ctx.stroke()
    p = ease(win(t, 15.15, 17.25))
    done = t >= 17.3
    txt(ctx, "¡LISTO!" if done else "EXPORTANDO…", 0, -90, 40, GREEN if done else WHITE, align="c")
    rounded(ctx, -300, -20, 600, 40, 20); ctx.set_source_rgb(0.2, 0.21, 0.25); ctx.fill()
    if p > 0:
        rounded(ctx, -300, -20, max(40, 600 * p), 40, 20); ctx.set_source_rgb(*(GREEN if done else BLUE_SEL)); ctx.fill()
    txt(ctx, f"{int(p * 100)} %", 0, 60, 30, WHITE, align="c")
    txt(ctx, "video_final.mp4  ·  1080p  ·  " + ("9:23 min" if p > 0.5 else "…"), 0, 112, 18, (0.6, 0.62, 0.68), False, align="c")
    ctx.restore()


# ----------------------------------------------------------------------------- capas fijas (arriba / abajo)
def card(ctx, x, y, w, h, title, value, col, u, strike=0.0):
    if u <= 0:
        return
    k = back(min(1, u))
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(k, k); ctx.translate(-w / 2, -h / 2)
    rounded(ctx, 0, 0, w, h, 22); ctx.set_source_rgba(0.1, 0.105, 0.125, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*col, 0.9); ctx.set_line_width(3); ctx.stroke()
    txt(ctx, title, w / 2, 40, 24, (0.75, 0.77, 0.82), align="c")
    text_center(ctx, value, w / 2, 112, 70, col, FONT_D)
    if strike > 0:
        ctx.move_to(40, 112); ctx.line_to(40 + (w - 80) * strike, 100)
        ctx.set_source_rgb(*RED); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def agent_clock(t):
    s = min(max(0.0, t - T_BUILD), T_DONE - T_BUILD)
    return f"00:{int(s):02d}.{int((s % 1) * 10)}"


def draw_top(ctx, t, a=1.0):
    u = win(t, T_BUILD, T_BUILD + 0.3) * a
    card(ctx, 36, 70, 480, 170, "EDITOR HUMANO", "+5 HORAS", RED, u, ease(win(t, 3.0, 3.4)))
    card(ctx, 564, 70, 480, 170, "MI AGENTE", agent_clock(t), GREEN, win(t, T_BUILD + 0.15, T_BUILD + 0.45) * a)


def draw_bottom(ctx, t, a=1.0):
    if a <= 0:
        return
    ctx.save(); ctx.rectangle(0, 1560, W, 360); ctx.clip()
    ctx.push_group()
    ctx.set_source_rgba(0.04, 0.04, 0.05, 0.92); ctx.rectangle(0, 1560, W, 360); ctx.fill()
    for i, (name, t0, t1, _) in enumerate(PHASES):
        cx, cy = 36 + (i % 4) * 254, 1590 + (i // 4) * 88
        done = t >= t1
        act = t0 <= t < t1
        rounded(ctx, cx, cy, 240, 72, 16)
        ctx.set_source_rgb(*((0.12, 0.3, 0.18) if done else (0.16, 0.17, 0.2))); ctx.fill_preserve()
        if act:
            ctx.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(t * 14)); ctx.set_line_width(3); ctx.stroke()
        else:
            ctx.new_path()
        txt(ctx, name, cx + 18, cy + 36, 19, WHITE if (done or act) else (0.55, 0.57, 0.63))
        if done:
            k = back(win(t, t1, t1 + 0.25))
            ctx.arc(cx + 212, cy + 36, 16 * k, 0, 2 * math.pi); ctx.set_source_rgb(*GREEN); ctx.fill()
            ctx.move_to(cx + 204, cy + 36); ctx.line_to(cx + 210, cy + 43); ctx.line_to(cx + 221, cy + 29)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        elif act:
            ctx.arc(cx + 212, cy + 36, 13, t * 9, t * 9 + 4.2); ctx.set_source_rgb(*GOLD); ctx.set_line_width(4); ctx.stroke()
    cur = [p for p in PHASES if p[1] <= t < p[2]]
    if t < T_BUILD:
        status = "ESPERANDO…"
    elif t >= T_DONE:
        status = "VÍDEO TERMINADO"
    else:
        status = cur[-1][3] + "." * (1 + int(t * 6) % 3) if cur else "PREPARANDO…"
    txt(ctx, "> " + status, 40, 1806, 34, GOLD if t < T_DONE else GREEN)
    steps = sum(1 for s in STEPS_T if s <= t)
    txt(ctx, f"{steps} pasos", 1040, 1806, 30, (0.75, 0.77, 0.82), align="r")
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def draw_hook(ctx, t):
    if t >= T_BUILD + 0.35:
        return
    out = win(t, T_BUILD, T_BUILD + 0.35)
    ctx.set_source_rgba(0, 0, 0, 0.72 * (1 - out)); ctx.paint()
    dy = -900 * ease(out)
    from jager.fx import pop_text, stamp
    ctx.save(); ctx.translate(0, dy)
    pop_text(ctx, "ESTO A UN EDITOR", 540, 560, win(t, 0.05, 0.35), 86, WHITE, 12)
    pop_text(ctx, "LE LLEVA", 540, 680, win(t, 0.4, 0.7), 86, WHITE, 12)
    stamp(ctx, "+5 HORAS", 540, 850, win(t, 0.75, 1.25), 150, RED, -6)
    pop_text(ctx, "MI AGENTE…", 540, 1080, win(t, 1.6, 1.9), 96, GOLD, 12)
    pop_text(ctx, "MIRA ESTO", 540, 1210, win(t, 2.05, 2.3), 110, GREEN, 14, -4)
    # reloj que gira a toda velocidad
    k = back(win(t, 0.75, 1.1))
    if k > 0:
        cx, cy, r = 540, 1460, 110 * k
        ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        for a, ln, wd in ((t * 25, 0.8, 6), (t * 2.2, 0.55, 10)):
            ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(a) * r * ln, cy - math.cos(a) * r * ln)
            ctx.set_line_width(wd); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


# ----------------------------------------------------------------------------- final
_FRAME_CACHE = {}


def clip_frame(i):
    i = max(0, min(int(CLIP_LEN * FPS) - 1, i))
    p = os.path.join(FRAMES_DIR, f"f{i + 1:04d}.png")
    if not os.path.exists(p):
        p = sorted(os.listdir(FRAMES_DIR))[-1]
        p = os.path.join(FRAMES_DIR, p)
    if p not in _FRAME_CACHE:
        _FRAME_CACHE.clear()
        _FRAME_CACHE[p] = cairo.ImageSurface.create_from_png(p)
    return _FRAME_CACHE[p]


def draw_final(ctx, t):
    ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.paint()
    glow(ctx, 540, 960, 900, (0.2, 0.9, 0.5), 0.25)
    vy, vh = (H - 608) / 2, 608
    fr = clip_frame(int((t - T_CLIP) * FPS))
    cta = win(t, T_CTA, T_CTA + 0.3)
    ctx.save(); rounded(ctx, 0, vy, W, vh, 0); ctx.clip()
    ctx.scale(W / fr.get_width(), vh / fr.get_height()) if False else None
    ctx.translate(0, vy); ctx.scale(W / fr.get_width(), vh / fr.get_height())
    ctx.set_source_surface(fr, 0, 0); ctx.paint()
    ctx.restore()
    if cta > 0:
        ctx.rectangle(0, vy, W, vh); ctx.set_source_rgba(0, 0, 0, 0.55 * cta); ctx.fill()
    ctx.rectangle(0, vy - 4, W, 4); ctx.rectangle(0, vy + vh, W, 4); ctx.set_source_rgb(*GREEN); ctx.fill()
    from jager.fx import pop_text, stamp
    # arriba: +5 HORAS tachado → 15 SEGUNDOS
    pop_text(ctx, "+5 HORAS", 540, 250, win(t, T_CLIP + 0.1, T_CLIP + 0.4), 110, RED, 12)
    s = ease(win(t, T_CLIP + 0.6, T_CLIP + 0.9))
    if s > 0:
        ctx.move_to(250, 262); ctx.line_to(250 + 580 * s, 238); ctx.set_source_rgb(1, 1, 1)
        ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    pop_text(ctx, f"{T_DONE - T_BUILD:.0f} SEGUNDOS", 540, 420, win(t, T_CLIP + 1.0, T_CLIP + 1.3), 120, GREEN, 14, -3)
    if cta <= 0:
        pop_text(ctx, "MIRA CÓMO EDITA", 540, 1430, win(t, T_CLIP + 1.8, T_CLIP + 2.1), 84, WHITE, 12)
        pop_text(ctx, "MI AGENTE", 540, 1570, win(t, T_CLIP + 2.3, T_CLIP + 2.6), 130, GOLD, 14, -3)
    else:
        stamp(ctx, "¿Y TÚ CUÁNTO TARDAS?", 540, 960, win(t, T_CTA + 0.1, T_CTA + 0.6), 80, GOLD, -5)
        k = back(win(t, T_CTA + 0.9, T_CTA + 1.2)) * (1 + 0.04 * math.sin(t * 8))
        if k > 0:
            ctx.save(); ctx.translate(540, 1500); ctx.scale(k, k)
            rounded(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgb(*RED); ctx.fill()
            text_center(ctx, "SÍGUEME PARA MÁS", 0, 0, 56, WHITE, FONT_D)
            ctx.restore()
        pop_text(ctx, "MIRA CÓMO EDITA MI AGENTE", 540, 1700, win(t, T_CTA + 1.3, T_CTA + 1.6), 54, WHITE, 10)


# ----------------------------------------------------------------------------- fotograma
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    if t >= T_CLIP:
        draw_final(ctx, t)
        fl = 1 - win(t, T_CLIP, T_CLIP + 0.25)
        if fl > 0:
            ctx.set_source_rgba(1, 1, 1, 0.8 * fl); ctx.paint()
        return s
    ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.paint()
    glow(ctx, 540, 900, 900, (0.25, 0.35, 0.9), 0.18)
    cx, cy, z = cam(t)
    dx, dy = shake(t)
    ctx.save()
    ctx.translate(W / 2 + dx, H / 2 + dy); ctx.scale(z, z); ctx.translate(-cx, -cy)
    draw_editor(ctx, t)
    ctx.restore()
    fade = 1 - win(t, T_DONE, T_DONE + 0.25)
    draw_top(ctx, t, fade)
    draw_bottom(ctx, t, fade)
    draw_hook(ctx, t)
    fl = win(t, T_BUILD - 0.05, T_BUILD) * (1 - win(t, T_BUILD, T_BUILD + 0.2))
    if fl > 0:
        ctx.set_source_rgba(1, 1, 1, 0.7 * fl); ctx.paint()
    return s


def frame_bytes(i):
    s = frame(i / FPS)
    return bytes(s.get_data())


# ----------------------------------------------------------------------------- audio
def kick():
    t = A._t(0.32)
    f = 45 + 110 * np.exp(-t * 28)
    return 0.95 * np.sin(2 * np.pi * np.cumsum(f) / A.SR) * np.exp(-t * 9)


def hat(open_=False):
    t = A._t(0.12 if open_ else 0.035)
    rng = np.random.default_rng(11)
    x = rng.standard_normal(len(t))
    x = x - A._lowpass(x, 6000.0)
    return 0.22 * x * np.exp(-t * (25 if open_ else 110))


def clap():
    t = A._t(0.18)
    rng = np.random.default_rng(12)
    x = rng.standard_normal(len(t))
    x = A._lowpass(x, 3200.0) - A._lowpass(x, 900.0)
    env = sum(np.exp(-np.maximum(0, t - d) * 60) * (t >= d) for d in (0, 0.012, 0.024)) * 0.5 + np.exp(-t * 18) * 0.5
    return 0.8 * x * env / (np.abs(x).max() + 1e-9)


def bass(m, d=0.22):
    t = A._t(d)
    f = A._midi(m)
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return 0.45 * x * np.minimum(1, t / 0.005) * np.exp(-t * 6)


def beat(t0, t1, bpm=120):
    n = int((t1 - t0) * A.SR) + A.SR
    out = np.zeros(n)
    b = 60 / bpm
    k, kk, cc = kick(), clap(), hat()
    prog = [45, 45, 48, 50]
    i = 0
    while i * b / 2 < t1 - t0:
        tt = i * b / 2
        if i % 2 == 0:
            A._place(out, k, tt)
            if (i // 2) % 4 in (1, 3):
                A._place(out, kk * 0.6, tt)
        A._place(out, cc * (0.6 if i % 2 == 0 else 1.0), tt)
        if i % 2 == 1:
            A._place(out, bass(prog[(i // 8) % 4] + (12 if i % 4 == 3 else 0)), tt)
        i += 1
    return out


def snap(track, note=0):
    base = {"V4 COLOR": 1300, "V3 TEXTO": 1100, "V2 JAGER": 760, "V1 FONDO": 560, "A1 VOZ": 640,
            "A2 SFX": 900, "A3 MÚSICA": 500}[track]
    x = A.pop(base * 0.8, base * 1.6, 0.06)
    t = A._t(0.025)
    rng = np.random.default_rng(int(base))
    click = rng.standard_normal(len(t)) * np.exp(-t * 300) * 0.5
    x[:len(click)] += click
    return x


def snip():
    t = A._t(0.05)
    rng = np.random.default_rng(21)
    x = rng.standard_normal(len(t))
    x = x - A._lowpass(x, 3000.0)
    y = np.zeros(int(A.SR * 0.12))
    y[:len(x)] += 0.6 * x * np.exp(-t * 90)
    y[int(0.06 * A.SR):int(0.06 * A.SR) + len(x)] += 0.5 * x * np.exp(-t * 90)
    return y


def key_click(seed):
    t = A._t(0.03)
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(len(t)) * np.exp(-t * 220)
    return 0.35 * (x - A._lowpass(x, 1500.0)) + 0.2 * np.sin(2 * np.pi * rng.uniform(1800, 2600) * t) * np.exp(-t * 200)


PENTA = [0, 2, 4, 7, 9]


def build_audio(out_wav):
    n = int(TOTAL * A.SR)
    sfx = np.zeros(n + A.SR)
    mus = np.zeros(n + A.SR)
    # gancho: reloj + subida
    for i in range(int(T_BUILD / 0.25)):
        A._place(sfx, A.tick() * (0.7 if i % 2 else 1.0), i * 0.25)
    A._place(sfx, A.riser(1.3) * 1.6, T_BUILD - 1.3)
    A._place(sfx, A.stamp_hit() * 0.8, 0.75)
    A._place(sfx, A.boom(1.2) * 0.9, T_BUILD)
    # base durante el montaje
    A._place(mus, beat(T_BUILD, T_DONE), T_BUILD)
    # eventos
    rnd = random.Random(3)
    for e in EVENTS:
        if e.kind == "row":
            A._place(sfx, A.pop(400 + e.note * 60, 900 + e.note * 90, 0.07) * 0.7, e.t)
        elif e.kind == "clip":
            A._place(sfx, A.tick() * 0.35, e.t - e.drag)
            A._place(sfx, snap(e.track) * 0.9, e.t)
            if e.track == "A2 SFX":
                m = 72 + 12 * (e.note // 5) + PENTA[e.note % 5]
                A._place(sfx, A._pluck(A._midi(m), 0.4, 0.7) * 0.5, e.t)
            if e.track == "V3 TEXTO":
                for k in range(4):
                    A._place(sfx, key_click(rnd.randrange(999)) * 0.8, e.t + 0.03 + k * 0.045)
            if e.drag >= 0.3:
                A._place(sfx, A.whoosh(0.35) * 0.7, e.t - e.drag)
        elif e.kind == "cut":
            A._place(sfx, snip() * 0.9, e.t - 0.03)
        elif e.kind == "key":
            A._place(sfx, A.clink(2200 + e.note * 180, 0.2) * 0.8, e.t)
        elif e.kind == "prev":
            A._place(sfx, A.whoosh(0.4) * 0.8, e.t - 0.3)
    for name, t0, t1, _ in PHASES[:-1]:
        A._place(sfx, A.clink(3000, 0.3) * 0.7, t1)
    A._place(sfx, A.whoosh(0.7) * 0.9, COLOR_W0 - 0.1)
    # exportar
    A._place(sfx, A.riser(2.2) * 1.4, 15.1)
    for k in range(10):
        A._place(sfx, A.tick() * 0.5, 15.15 + k * 0.21)
    A._place(sfx, A.boom(1.4), 17.3)
    A._place(sfx, A.coins(8, 0.05) * 0.8, 17.3)
    A._place(sfx, A.whoosh(0.5) * 0.9, T_DONE)
    # final: clip real con su audio + golpes de texto
    clip = A.load("salida/_short_clip.wav")
    clip = clip / (np.sqrt(np.mean(clip[np.abs(clip) > 0.02] ** 2)) + 1e-6) * 0.16
    A._place(sfx, A.boom(1.0) * 0.6, T_CLIP + 0.1)
    A._place(sfx, A.stamp_hit() * 0.6, T_CLIP + 0.6)
    A._place(sfx, A.pop(700, 1500) * 0.8, T_CLIP + 1.0)
    A._place(sfx, A.stamp_hit() * 0.8, T_CTA + 0.1)
    A._place(sfx, A.pop(600, 1400) * 0.8, T_CTA + 0.9)
    A._place(mus, beat(0, 3.0) * 0.8, T_CTA)
    out = mus[:n] * 0.55 + sfx[:n] * 0.6
    st = int(T_CLIP * A.SR)
    e = min(n, st + len(clip))
    out[st:e] *= 0.25
    out[st:e] += clip[:e - st]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    out *= 0.95 / max(0.95, np.abs(out).max())
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(A.SR)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())


# ----------------------------------------------------------------------------- main
def prepare_clip():
    os.makedirs(FRAMES_DIR, exist_ok=True)
    if not os.path.exists(os.path.join(FRAMES_DIR, "f0001.png")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(CLIP_SS), "-t", str(CLIP_LEN), "-i", CLIP_SRC,
                        "-vf", "scale=1080:608", os.path.join(FRAMES_DIR, "f%04d.png")], check=True)
    if not os.path.exists("salida/_short_clip.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(CLIP_SS), "-t", str(CLIP_LEN), "-i", CLIP_SRC,
                        "-vn", "-ac", "1", "-ar", str(A.SR), "salida/_short_clip.wav"], check=True)


def main():
    prepare_clip()
    if len(sys.argv) > 1 and sys.argv[1] == "--still":
        ts = [float(x) for x in sys.argv[2].split(",")]
        out = sys.argv[3]
        cols = min(4, len(ts))
        rows = (len(ts) + cols - 1) // cols
        g = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * W // 3, rows * H // 3)
        gc = cairo.Context(g)
        for i, t in enumerate(ts):
            gc.save(); gc.translate((i % cols) * W // 3, (i // cols) * H // 3); gc.scale(1 / 3, 1 / 3)
            gc.set_source_surface(frame(t), 0, 0); gc.paint(); gc.restore()
        g.write_to_png(out)
        return
    wav = "salida/_short_audio.wav"
    build_audio(wav)
    silent = "salida/_short_video.mp4"
    nfr = int(TOTAL * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, b in enumerate(pool.imap(frame_bytes, range(nfr), chunksize=4)):
            ff.stdin.write(b)
            if k % 60 == 0:
                print(f"{k}/{nfr}", flush=True)
    ff.stdin.close(); ff.wait()
    out = "salida/short_agente_editor.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-shortest", "-movflags", "+faststart", out],
                   check=True)
    os.remove(silent)
    print("ok", out)


if __name__ == "__main__":
    main()
