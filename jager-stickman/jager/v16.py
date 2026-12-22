"""Objetos y decorados del L1 «8 cosas RARAS que hace tu cuerpo» (vídeo 16 y Shorts c1-c8)."""
from __future__ import annotations

import math
import random

from .fondos import _grad
from .fx import GOLD, RED, glow, rounded, text_center

INK = (0.10, 0.10, 0.11)
W, H = 1920, 1080
SKIN = (1.0, 0.86, 0.72)
SKIN_D = (0.90, 0.70, 0.56)
WATER = (0.55, 0.80, 0.95)
WHITE = (1, 1, 1)
BLUE = (0.25, 0.55, 0.95)


def _o(ctx, w=4.0, col=INK):
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# =============================================================================
# Decorados
# =============================================================================
def bano(ctx, lt, steam=0.4):
    """Cuarto de baño: azulejos, bañera llena y vapor."""
    _grad(ctx, (0.86, 0.93, 0.97), (0.74, 0.86, 0.93), 0, 860)
    for i in range(0, W, 120):
        for j in range(0, 860, 120):
            ctx.rectangle(i + 3, j + 3, 114, 114); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.55, 0.62, 0.70); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)
    ctx.arc(1600, 300, 60, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.87, 0.9); ctx.fill_preserve(); _o(ctx, 4)   # espejo
    for k in range(4):
        u = (lt * 0.25 + k / 4) % 1
        x = 600 + k * 220 + 30 * math.sin(lt + k)
        ctx.move_to(x, 760 - 300 * u); ctx.curve_to(x - 30, 700 - 300 * u, x + 30, 660 - 300 * u, x, 620 - 300 * u)
        ctx.set_source_rgba(1, 1, 1, steam * (1 - u)); ctx.set_line_width(14); ctx.stroke()


def tina(ctx, x, ground, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.move_to(-300, -200); ctx.line_to(300, -200); ctx.curve_to(300, -30, 260, 0, 200, 0); ctx.line_to(-200, 0)
    ctx.curve_to(-260, 0, -300, -30, -300, -200); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 5)
    _ell(ctx, 0, -198, 296, 26); ctx.set_source_rgb(*WATER); ctx.fill_preserve(); _o(ctx, 3)
    for k in range(7):
        ctx.arc(-240 + k * 80, -200, 16 + 5 * math.sin(lt * 3 + k), math.pi, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    for fx in (-230, 230):
        ctx.move_to(fx, 0); ctx.line_to(fx - 14 * (1 if fx < 0 else -1), 30); _o(ctx, 9)
    ctx.restore()


def cocina(ctx, lt):
    _grad(ctx, (1.0, 0.95, 0.85), (0.95, 0.86, 0.72), 0, 860)
    for k in range(5):
        ctx.rectangle(120 + k * 360, 110, 300, 220); ctx.set_source_rgb(0.98, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 3)
        ctx.arc(270 + k * 360, 230, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.rectangle(0, 640, W, 50); ctx.set_source_rgb(0.40, 0.42, 0.46); ctx.fill_preserve(); _o(ctx, 4)
    ctx.rectangle(0, 690, W, 170); ctx.set_source_rgb(0.98, 0.75, 0.45); ctx.fill_preserve(); _o(ctx, 3)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.62, 0.50, 0.40); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def laboratorio(ctx, lt):
    """Fondo de «explicación»: azul con cuadrícula, como una pizarra de anatomía."""
    _grad(ctx, (0.12, 0.22, 0.42), (0.06, 0.12, 0.26), 0, H)
    ctx.set_line_width(1.5)
    for i in range(0, W, 80):
        ctx.move_to(i, 0); ctx.line_to(i, H); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.stroke()
    for j in range(0, H, 80):
        ctx.move_to(0, j); ctx.line_to(W, j); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.stroke()
    ctx.rectangle(0, 900, W, 180); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()


def terraza_noche(ctx, lt):
    _grad(ctx, (0.07, 0.07, 0.20), (0.25, 0.18, 0.35), 0, 860)
    rnd = random.Random(5)
    for _ in range(40):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1, 2.5), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, 0.8); ctx.fill()
    for k in range(9):                                       # guirnalda de bombillas
        x = 120 + k * 210; y = 180 + 40 * math.sin(k * 0.9)
        glow(ctx, x, y, 60, (1.0, 0.85, 0.4), 0.35)
        ctx.arc(x, y, 12, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.9, 0.5); ctx.fill()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.45, 0.32, 0.25); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)


def dormitorio(ctx, lt, night=0.0):
    _grad(ctx, (0.80, 0.85, 0.98), (0.70, 0.75, 0.92), 0, 860)
    ctx.rectangle(1300, 160, 360, 300); ctx.set_source_rgb(0.25 + 0.5 * (1 - night), 0.35 + 0.5 * (1 - night), 0.6); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(1480, 160); ctx.line_to(1480, 460); ctx.move_to(1300, 310); ctx.line_to(1660, 310); _o(ctx, 4)
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.55, 0.45, 0.60); ctx.fill()
    ctx.move_to(0, 860); ctx.line_to(W, 860); _o(ctx, 4)
    if night > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.02, 0.1, 0.5 * night); ctx.fill()


def concierto(ctx, lt):
    _grad(ctx, (0.10, 0.04, 0.18), (0.30, 0.08, 0.30), 0, 860)
    for k in range(5):
        a = -0.5 + k * 0.25 + 0.15 * math.sin(lt * 1.5 + k)
        ctx.move_to(960, -40); ctx.line_to(960 + 1400 * math.sin(a) - 120, 900); ctx.line_to(960 + 1400 * math.sin(a) + 120, 900); ctx.close_path()
        ctx.set_source_rgba(*((1.0, 0.4, 0.8), (0.4, 0.8, 1.0), (1.0, 0.9, 0.4))[k % 3], 0.16); ctx.fill()
    ctx.rectangle(0, 860, W, 220); ctx.set_source_rgb(0.12, 0.08, 0.14); ctx.fill()


def agua(ctx, lt):
    """Fondo bajo el agua (para el renacuajo)."""
    _grad(ctx, (0.25, 0.65, 0.75), (0.05, 0.25, 0.40), 0, H)
    for k in range(14):
        u = (lt * 0.15 + k / 14) % 1
        ctx.arc(100 + k * 135 + 20 * math.sin(lt + k), H - u * H, 6 + k % 4 * 3, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    for k in range(8):
        x = 80 + k * 260
        ctx.move_to(x, H); ctx.curve_to(x + 40 * math.sin(lt + k), H - 120, x - 40, H - 200, x + 20 * math.sin(lt * 1.3 + k), H - 300)
        ctx.set_source_rgb(0.15, 0.45, 0.25); ctx.set_line_width(14); ctx.stroke()


# =============================================================================
# Objetos
# =============================================================================
def mano(ctx, x, y, s=1.0, wrinkle=0.0, ang=0.0, nerve=0.0, cut=0.0, col=SKIN):
    """Mano grande abierta (palma hacia nosotros). wrinkle: arrugas en las yemas. nerve: nervio dibujado. cut: tachado del nervio."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    fingers = [(-105, -40, 0.85, -0.22), (-38, -70, 1.05, -0.07), (32, -72, 1.1, 0.05), (100, -50, 0.95, 0.18), (150, 60, 0.8, 0.95)]
    for fx, fy, L, a in fingers:
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(a)
        rounded(ctx, -32, -230 * L, 64, 250 * L, 32); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 5)
        if wrinkle > 0:
            for k in range(5):
                yy = -230 * L + 22 + k * 15
                ctx.move_to(-24, yy); ctx.curve_to(-8, yy - 8 * wrinkle, 8, yy + 8 * wrinkle, 24, yy)
                ctx.set_source_rgba(0.50, 0.30, 0.28, wrinkle); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    _ell(ctx, 0, 40, 135, 130); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(-80, 20); ctx.curve_to(-20, 60, 60, 50, 110, 0); ctx.set_source_rgba(0.6, 0.4, 0.35, 0.5); ctx.set_line_width(4); ctx.stroke()
    if nerve > 0:
        ctx.move_to(0, 180); ctx.curve_to(10, 60, -30, -60, -30, -280 * nerve)
        ctx.set_source_rgb(1.0, 0.85, 0.2); ctx.set_line_width(9); ctx.stroke()
        if cut > 0:
            ctx.move_to(-70, -20); ctx.line_to(30, 30); ctx.move_to(-70, 30); ctx.line_to(30, -20)
            ctx.set_source_rgba(*RED, cut); ctx.set_line_width(16); ctx.stroke()
    ctx.rectangle(-90, 160, 200, 120); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill_preserve(); _o(ctx, 5)   # manga negra de Jager
    ctx.restore()


def yema(ctx, x, y, s=1.0, shrink=0.0, lt=0.0):
    """Corte de la yema del dedo: piel por fuera, vasos que se cierran por dentro (la piel se pliega)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    n = 9
    ctx.move_to(-200, 160)
    for k in range(n + 1):
        a = math.pi + k * math.pi / n
        r = 200 - 22 * shrink * (k % 2)
        ctx.line_to(r * math.cos(a), r * math.sin(a) * 1.15)
    ctx.line_to(200, 160); ctx.close_path(); ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); _o(ctx, 6)
    for k, (vx, w0) in enumerate(((-80, 22), (0, 26), (80, 22))):
        w = w0 * (1 - 0.75 * shrink)
        ctx.move_to(vx, 160); ctx.curve_to(vx, 60, vx * 0.6, -40, vx * 0.4, -110)
        ctx.set_source_rgb(0.85, 0.15, 0.2); ctx.set_line_width(w); ctx.stroke()
    ctx.restore()


def canica(ctx, x, y, r=26, col=(0.3, 0.6, 0.95), wet=True):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.28, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    if wet:
        ctx.move_to(x + r * 0.5, y + r * 0.9); ctx.curve_to(x + r * 0.3, y + r * 1.3, x + r * 0.7, y + r * 1.5, x + r * 0.5, y + r * 1.6)
        ctx.set_source_rgb(*WATER); ctx.set_line_width(5); ctx.stroke()


def cuenco(ctx, x, y, s=1.0, n=6, label=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rnd = random.Random(n)
    for k in range(n):
        canica(ctx, -70 + (k % 4) * 46, -20 - (k // 4) * 36, 24, ((0.3, 0.6, 0.95), (0.95, 0.4, 0.3), (0.4, 0.85, 0.4), (0.95, 0.8, 0.2))[k % 4], False)
    ctx.move_to(-130, -30); ctx.curve_to(-120, 60, 120, 60, 130, -30); ctx.close_path()
    ctx.set_source_rgb(0.92, 0.92, 0.96); ctx.fill_preserve(); _o(ctx, 5)
    if label:
        text_center(ctx, label, 0, 30, 34, INK, "Inter Display", outline=0)
    ctx.restore()


def rueda(ctx, x, y, s=1.0, lt=0.0, rain=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(lt * 2)
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(0.18, 0.18, 0.2); ctx.fill_preserve(); _o(ctx, 5)
    for k in range(18):
        a = k * 2 * math.pi / 18
        ctx.move_to(130 * math.cos(a), 130 * math.sin(a)); ctx.line_to(150 * math.cos(a + 0.08), 150 * math.sin(a + 0.08))
        ctx.set_source_rgb(0.4, 0.4, 0.45); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.set_source_rgb(0.75, 0.76, 0.8); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(5):
        a = k * 2 * math.pi / 5
        ctx.arc(45 * math.cos(a), 45 * math.sin(a), 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    if rain > 0:
        for k in range(14):
            u = (lt * 1.5 + k / 14) % 1
            ctx.move_to(x - 260 + k * 40, y - 260 + 520 * u); ctx.line_to(x - 268 + k * 40, y - 230 + 520 * u)
            ctx.set_source_rgba(*WATER, rain); ctx.set_line_width(4); ctx.stroke()


def movil(ctx, x, y, s=1.0, lt=0.0, wave=1.0, label="AUDIO 0:07", col=(0.2, 0.85, 0.45)):
    """Móvil grande reproduciendo un audio (barras que bailan)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -150, -280, 300, 560, 40); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -130, -250, 260, 500, 26); ctx.set_source_rgb(0.95, 0.97, 1.0); ctx.fill()
    rounded(ctx, -110, -40, 220, 90, 40); ctx.set_source_rgb(*col); ctx.fill()
    ctx.move_to(-90, -18); ctx.line_to(-90, 28); ctx.line_to(-60, 5); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    for k in range(9):
        h = 8 + 26 * wave * abs(math.sin(lt * 9 + k * 1.3))
        ctx.rectangle(-40 + k * 15, 5 - h / 2, 8, h); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    text_center(ctx, label, 0, 110, 30, INK, "Inter Display", outline=0)
    ctx.restore()


def cabeza_perfil(ctx, x, y, s=1.0, lt=0.0, bone=1.0, air=1.0):
    """Cabeza de perfil con cráneo visible: ondas por el aire (fuera) y por el hueso (dentro, más graves)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 200); ctx.curve_to(-200, 0, -170, -200, 0, -220); ctx.curve_to(170, -220, 200, -60, 180, 10)
    ctx.line_to(220, 60); ctx.line_to(180, 80); ctx.curve_to(190, 140, 150, 180, 90, 200); ctx.close_path()
    ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); _o(ctx, 6)
    ctx.move_to(-110, 150); ctx.curve_to(-150, 0, -130, -170, 0, -180); ctx.curve_to(130, -180, 160, -60, 140, 20)
    ctx.set_source_rgba(1, 1, 1, 0.95 * bone); ctx.set_line_width(18); ctx.stroke()
    _ell(ctx, -60, 0, 40, 55); ctx.set_source_rgb(*SKIN_D); ctx.fill_preserve(); _o(ctx, 4)            # oreja
    ctx.arc(-60, 0, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for k in range(3):                                         # boca → hueso → oído (graves, rojas)
        u = (lt * 0.9 + k / 3) % 1
        ctx.arc(150, 90, 40 + 160 * u, math.pi * 0.9, math.pi * 1.35)
        ctx.set_source_rgba(0.95, 0.3, 0.2, bone * (1 - u)); ctx.set_line_width(10); ctx.stroke()
    for k in range(3):                                         # boca → aire → fuera (azules, finas)
        u = (lt * 1.2 + k / 3) % 1
        ctx.arc(200, 80, 30 + 220 * u, -0.6, 0.6)
        ctx.set_source_rgba(*BLUE, air * (1 - u)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def cebolla_cortada(ctx, x, y, s=1.0, cut=1.0, gas=0.0, lt=0.0):
    """Cebolla partida en dos sobre la tabla; gas que sube."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -260, 40, 520, 50, 14); ctx.set_source_rgb(0.80, 0.60, 0.38); ctx.fill_preserve(); _o(ctx, 4)
    for side in (-1, 1):
        dx = side * 40 * cut
        ctx.save(); ctx.translate(dx, 0)
        ctx.move_to(0, -110); ctx.curve_to(side * 120, -80, side * 120, 40, 0, 40); ctx.close_path()
        ctx.set_source_rgb(0.80, 0.48, 0.60); ctx.fill_preserve(); _o(ctx, 4)
        for r in (30, 55, 80):
            ctx.move_to(0, 40 - r * 0.2); ctx.curve_to(side * r, 30, side * r, -60, 0, -100 + (80 - r))
            ctx.set_source_rgba(0.95, 0.85, 0.9, 0.9); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    for k in range(10):
        u = (lt * 0.5 + k / 10) % 1
        gx = 30 * math.sin(lt * 2 + k) + (k - 5) * 18
        _ell(ctx, gx, -120 - 420 * u, 22 + 30 * u, 16 + 20 * u)
        ctx.set_source_rgba(0.85, 0.95, 0.55, 0.55 * gas * (1 - u)); ctx.fill()
    ctx.restore()


def cuchillo(ctx, x, y, s=1.0, ang=0.0, sharp=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rounded(ctx, 0, -18, 120, 36, 10); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill_preserve(); _o(ctx, 4)
    ctx.move_to(0, -24); ctx.line_to(-260, -6 if sharp else -14); ctx.line_to(-250, 18); ctx.line_to(0, 18); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.87, 0.92); ctx.fill_preserve(); _o(ctx, 4)
    if sharp:
        ctx.move_to(-220, 10); ctx.line_to(-200, 4); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def gafas_buceo(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-130, 0); ctx.line_to(130, 0); ctx.set_source_rgb(0.95, 0.4, 0.2); ctx.set_line_width(14); ctx.stroke()
    for dx in (-60, 60):
        rounded(ctx, dx - 55, -40, 110, 80, 30); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.7); ctx.fill_preserve(); _o(ctx, 8, (0.95, 0.4, 0.2))
    ctx.restore()


def celula_cajones(ctx, x, y, s=1.0, mix=0.0, lt=0.0):
    """Dos «cajones» dentro de la célula; con mix se rompen y se mezclan (sale el gas)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -260, -170, 520, 340, 60); ctx.set_source_rgb(0.95, 0.85, 0.92); ctx.fill_preserve(); _o(ctx, 6)
    a = (0.95, 0.75, 0.25); b = (0.45, 0.70, 0.95)
    for side, col, lab in ((-1, a, "A"), (1, b, "B")):
        dx = side * 120 * (1 - 0.8 * mix)
        rounded(ctx, dx - 90, -100, 180, 200, 24); ctx.set_source_rgba(*col, 1 - 0.6 * mix); ctx.fill_preserve(); _o(ctx, 4)
        text_center(ctx, lab, dx, 0, 80, INK, "Inter Display", outline=0, alpha=1 - mix)
    if mix > 0.5:
        for k in range(6):
            u = (lt * 0.8 + k / 6) % 1
            _ell(ctx, (k - 2.5) * 40, -170 - 200 * u, 26, 18); ctx.set_source_rgba(0.85, 0.95, 0.55, (mix - 0.5) * 2 * (1 - u)); ctx.fill()
    ctx.restore()


def cerebro(ctx, x, y, s=1.0, temp=0.0, lt=0.0):
    """Cerebro: temp>0 rojo y con calor; temp<0 azul y con escarcha."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    hot = max(0.0, temp); cold = max(0.0, -temp)
    col = (0.98 - 0.1 * cold, 0.70 - 0.4 * hot + 0.1 * cold, 0.75 - 0.4 * hot + 0.25 * cold)
    _ell(ctx, 0, 0, 200, 140); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 6)
    for k in range(6):
        ctx.move_to(-160 + k * 60, -90); ctx.curve_to(-130 + k * 60, -30, -190 + k * 60, 30, -150 + k * 60, 90)
        ctx.set_source_rgba(0.6, 0.3, 0.35, 0.6); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(0, -140); ctx.line_to(0, 140); ctx.set_source_rgba(0.6, 0.3, 0.35, 0.6); ctx.stroke()
    if hot > 0:
        for k in range(3):
            u = (lt * 0.8 + k / 3) % 1
            ctx.move_to(-60 + k * 60, -160 - 120 * u); ctx.curve_to(-80 + k * 60, -190 - 120 * u, -40 + k * 60, -210 - 120 * u, -60 + k * 60, -240 - 120 * u)
            ctx.set_source_rgba(1, 0.4, 0.2, hot * (1 - u)); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def bolsa_frio(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -130, -80, 260, 160, 40); ctx.set_source_rgb(0.65, 0.85, 1.0); ctx.fill_preserve(); _o(ctx, 5)
    for k in range(5):
        a = k * math.pi / 2.5
        for d in (0, 1):
            ctx.move_to(0, 0); ctx.line_to(55 * math.cos(a + d * math.pi), 55 * math.sin(a + d * math.pi))
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def cara(ctx, x, y, r=70, yawn=0.0, col=SKIN, hair=(0.3, 0.2, 0.12), eyes=1.0):
    """Cara sencilla de amigo/familiar que bosteza (yawn 0..1)."""
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill_preserve(); _o(ctx, 4)
    ctx.arc(x, y - r * 0.15, r, math.pi * 1.1, math.pi * 1.9); ctx.set_source_rgb(*hair); ctx.set_line_width(r * 0.3); ctx.stroke()
    e = max(0.08, (1 - yawn) * eyes)
    for dx in (-0.35, 0.35):
        _ell(ctx, x + dx * r, y - 0.1 * r, 0.1 * r, 0.13 * r * e); ctx.set_source_rgb(*INK); ctx.fill()
    _ell(ctx, x, y + 0.42 * r, 0.18 * r + 0.1 * r * yawn, 0.05 * r + 0.32 * r * yawn); ctx.set_source_rgb(0.45, 0.1, 0.12); ctx.fill_preserve(); _o(ctx, 3)


def ojo_corte(ctx, x, y, s=1.0, push=0.0, lt=0.0, spark=0.0):
    """Ojo en corte: córnea delante, retina al fondo. push: el dedo aprieta y la retina «brilla»."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 230, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 6)
    ctx.arc(0, 0, 214, math.pi * 0.55, math.pi * 1.45); ctx.set_source_rgb(0.95, 0.35, 0.40); ctx.set_line_width(22); ctx.stroke()   # retina
    _ell(ctx, 232, 0, 30, 110); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.8); ctx.fill_preserve(); _o(ctx, 4)                  # córnea
    _ell(ctx, 180, 0, 26, 70); ctx.set_source_rgb(0.30, 0.55, 0.35); ctx.fill()                                            # iris
    ctx.move_to(-230, 0); ctx.line_to(-380, 30); ctx.set_source_rgb(1.0, 0.85, 0.2); ctx.set_line_width(16); ctx.stroke()   # nervio óptico
    if push > 0:
        rounded(ctx, -60, -420 + 150 * push, 90, 200, 40); ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); _o(ctx, 5)   # dedo desde arriba
    if spark > 0:
        for k in range(10):
            a = math.pi * 0.6 + k * math.pi * 0.08
            r = 214
            glow(ctx, r * math.cos(a), r * math.sin(a), 40, (1.0, 0.95, 0.5), 0.6 * spark * (0.5 + 0.5 * math.sin(lt * 10 + k)))
        for k in range(4):
            u = (lt * 1.2 + k / 4) % 1
            ctx.arc(-230 - 150 * u, 15 * u, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.6, spark * (1 - u)); ctx.fill()
    ctx.restore()


def fosfenos(ctx, x, y, s=1.0, lt=0.0, a=1.0):
    """Lucecitas: espirales, estrellas y puntitos de colores sobre negro."""
    rnd = random.Random(11)
    cols = ((1.0, 0.4, 0.8), (0.4, 0.9, 1.0), (1.0, 0.9, 0.3), (0.5, 1.0, 0.5))
    for k in range(26):
        px = x + rnd.uniform(-500, 500) * s; py = y + rnd.uniform(-300, 300) * s
        c = cols[k % 4]; tw = 0.5 + 0.5 * math.sin(lt * 6 + k)
        glow(ctx, px, py, 40 * s, c, 0.5 * a * tw)
        ctx.arc(px, py, 6 * s, 0, 2 * math.pi); ctx.set_source_rgba(*c, a); ctx.fill()
    for k in range(3):
        cx = x + (k - 1) * 320 * s; cy = y + (k % 2) * 120 * s - 60 * s
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(lt * (1 + k * 0.4))
        for i in range(80):
            t = i / 80 * 4 * math.pi; r = t * 9 * s
            ctx.line_to(r * math.cos(t), r * math.sin(t))
        ctx.set_source_rgba(*cols[k], 0.8 * a); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()


def mosquito(ctx, x, y, s=1.0, lt=0.0, facing=1, blood=0.0):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(lt * 20)); ctx.scale(s * facing, s)
    for k, a in enumerate((-0.6, -0.2)):
        _ell(ctx, -10, -30, 60, 18 + 6 * math.sin(lt * 60 + k)); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.6); ctx.fill_preserve(); _o(ctx, 2)
    _ell(ctx, -40, 0, 55, 16); ctx.set_source_rgb(*((0.25, 0.22, 0.20) if blood < 0.5 else (0.75, 0.15, 0.15))); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(30, -6, 20, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.22, 0.20); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(38, -12, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.3, 0.3); ctx.fill()
    ctx.move_to(48, -2); ctx.line_to(110, 18); _o(ctx, 3)
    for k in range(3):
        ctx.move_to(-20 + k * 22, 10); ctx.line_to(-40 + k * 30, 60); _o(ctx, 3)
    ctx.restore()


def media_nailon(ctx, x, y, s=1.0, ang=0.0, smell=0.0, lt=0.0, label=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-50, -220); ctx.line_to(50, -220); ctx.line_to(60, 120); ctx.curve_to(70, 200, -10, 220, -50, 170); ctx.line_to(-50, -220); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.72, 0.62, 0.9); ctx.fill_preserve(); _o(ctx, 4)
    for k in range(3):
        u = (lt * 0.6 + k / 3) % 1
        ctx.move_to(70, -80 + k * 60); ctx.curve_to(110 + 40 * u, -100 + k * 60, 140 + 60 * u, -60 + k * 60, 180 + 80 * u, -80 + k * 60)
        ctx.set_source_rgba(0.55, 0.85, 0.35, smell * (1 - u)); ctx.set_line_width(7); ctx.stroke()
    if label:
        text_center(ctx, label, 0, 280, 44, WHITE, "Inter Display", outline=8)
    ctx.restore()


def brazo(ctx, x, y, s=1.0, goose=0.0, lt=0.0):
    """Brazo en primer plano con pelos; goose levanta los pelos y salen los bultitos."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded(ctx, -420, -90, 840, 180, 90); ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); _o(ctx, 6)
    rnd = random.Random(2)
    for k in range(26):
        hx = -380 + k * 30 + rnd.uniform(-8, 8); hy = -90 + rnd.uniform(5, 40)
        if goose > 0:
            ctx.arc(hx, hy + 6, 6 * goose, 0, 2 * math.pi); ctx.set_source_rgba(*SKIN_D, 1); ctx.fill_preserve(); _o(ctx, 2)
        ang = -math.pi / 2 * goose - (1 - goose) * 0.15 + 0.03 * math.sin(lt * 8 + k) * goose
        L = 40 + 10 * (k % 3)
        ctx.move_to(hx, hy); ctx.line_to(hx + L * math.cos(ang - 0.0) * (1 if goose > 0.3 else 1), hy + L * math.sin(ang))
        ctx.set_source_rgb(0.35, 0.25, 0.15); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def pelo_musculo(ctx, x, y, s=1.0, pull=0.0):
    """Corte de piel: folículo con su musculito; pull lo contrae y el pelo se pone de punta."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-300, 0, 600, 260); ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); _o(ctx, 5)
    ctx.move_to(-300, 0); ctx.line_to(300, 0); ctx.set_source_rgb(0.9, 0.6, 0.5); ctx.set_line_width(10); ctx.stroke()
    ang = math.radians(-45 - 45 * pull)
    ctx.save(); ctx.translate(0, 120); ctx.rotate(ang + math.pi / 2)
    rounded(ctx, -18, -10, 36, 140, 18); ctx.set_source_rgb(*SKIN_D); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()
    ctx.move_to(0, 120); ctx.line_to(320 * math.cos(ang), 120 + 320 * math.sin(ang))
    ctx.set_source_rgb(0.30, 0.20, 0.12); ctx.set_line_width(9); ctx.stroke()
    mx = 90 - 40 * pull
    ctx.move_to(40, 100); ctx.curve_to(mx, 140, 140, 120, 170, 30); ctx.set_source_rgb(0.85, 0.25, 0.25); ctx.set_line_width(16 + 10 * pull); ctx.stroke()
    if pull > 0.3:
        ctx.arc(150, -10, 30 * pull, math.pi, 2 * math.pi); ctx.set_source_rgb(*SKIN); ctx.fill_preserve(); _o(ctx, 4)
    ctx.restore()


def gato_erizado(ctx, x, ground, s=1.0, puff=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    r = 120 + 60 * puff
    ctx.move_to(-r, -r * 0.9)
    for k in range(40):
        a = math.pi + k * math.pi / 39
        rr = r + (22 * puff) * (k % 2)
        ctx.line_to(rr * math.cos(a), -r * 0.9 + rr * math.sin(a) * 0.9)
    ctx.line_to(r, 0); ctx.line_to(-r, 0); ctx.close_path(); ctx.set_source_rgb(0.25, 0.22, 0.24); ctx.fill_preserve(); _o(ctx, 5)
    hx = r * 0.85
    ctx.arc(hx, -r * 1.2, 70, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.22, 0.24); ctx.fill_preserve(); _o(ctx, 5)
    for dx in (-35, 35):
        ctx.move_to(hx + dx - 25, -r * 1.2 - 50); ctx.line_to(hx + dx, -r * 1.2 - 110); ctx.line_to(hx + dx + 25, -r * 1.2 - 50); ctx.close_path()
        ctx.set_source_rgb(0.25, 0.22, 0.24); ctx.fill_preserve(); _o(ctx, 4)
        ctx.arc(hx + dx, -r * 1.2 - 8, 16, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.85, 0.2); ctx.fill()
        ctx.arc(hx + dx, -r * 1.2 - 8, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(hx - 30, -r * 1.2 + 30); ctx.line_to(hx - 10, -r * 1.2 + 20); ctx.line_to(hx + 10, -r * 1.2 + 30); ctx.line_to(hx + 30, -r * 1.2 + 20)
    _o(ctx, 4, (1, 1, 1))
    ctx.move_to(-r, -r * 0.6); ctx.curve_to(-r - 120, -r, -r - 60, -r * 2 - 40 * puff, -r - 30, -r * 2.2 - 40 * puff)
    ctx.set_source_rgb(0.25, 0.22, 0.24); ctx.set_line_width(30 + 20 * puff); ctx.stroke()
    ctx.restore()


def torso_diafragma(ctx, x, y, s=1.0, jerk=0.0, glottis=0.0, lt=0.0):
    """Torso transparente: pulmones, diafragma (cúpula) y la «tapita» de la garganta (glotis)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-230, -300); ctx.curve_to(-260, 0, -240, 220, -200, 320); ctx.line_to(200, 320); ctx.curve_to(240, 220, 260, 0, 230, -300); ctx.close_path()
    ctx.set_source_rgba(1, 0.9, 0.8, 0.5); ctx.fill_preserve(); _o(ctx, 5)
    rounded(ctx, -30, -460, 60, 170, 20); ctx.set_source_rgba(1, 0.9, 0.8, 0.6); ctx.fill_preserve(); _o(ctx, 4)   # cuello
    infl = 1 + 0.15 * jerk
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * 100, -60); ctx.scale(infl, infl)
        _ell(ctx, 0, 0, 90, 170); ctx.set_source_rgb(0.98, 0.55, 0.60); ctx.fill_preserve(); _o(ctx, 4)
        ctx.restore()
    ctx.move_to(0, -300); ctx.line_to(0, -180); ctx.move_to(0, -180); ctx.line_to(-80, -120); ctx.move_to(0, -180); ctx.line_to(80, -120)
    _o(ctx, 8, (0.9, 0.85, 0.9))
    dy = 70 * jerk
    ctx.move_to(-230, 180 + dy); ctx.curve_to(-120, 60 + dy * 1.6, 120, 60 + dy * 1.6, 230, 180 + dy)
    ctx.set_source_rgb(0.85, 0.25, 0.25); ctx.set_line_width(22); ctx.stroke()
    gy = -400
    ctx.save(); ctx.translate(-30, gy); ctx.rotate(-1.2 * (1 - glottis))
    ctx.rectangle(0, -6, 60, 12); ctx.set_source_rgb(*RED); ctx.fill_preserve(); _o(ctx, 3)
    ctx.restore()
    ctx.restore()


def renacuajo(ctx, x, y, s=1.0, lt=0.0, gill=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = math.sin(lt * 8)
    ctx.move_to(-80, 0); ctx.curve_to(-180, -40 * w, -260, 40 * w, -340, -20 * w)
    ctx.curve_to(-260, 60 * w + 30, -180, 30, -80, 30); ctx.close_path()
    ctx.set_source_rgb(0.25, 0.30, 0.22); ctx.fill_preserve(); _o(ctx, 4)
    _ell(ctx, 0, 10, 110, 85); ctx.set_source_rgb(0.30, 0.38, 0.26); ctx.fill_preserve(); _o(ctx, 5)
    ctx.arc(50, -20, 20, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); _o(ctx, 3)
    ctx.arc(56, -20, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(80, 30, 14, 0, math.pi); _o(ctx, 4)
    if gill > 0:
        for k in range(3):
            ctx.move_to(-20 + k * 16, 40); ctx.curve_to(-30 + k * 16, 70, -10 + k * 16, 80, -20 + k * 16, 100)
            ctx.set_source_rgba(0.95, 0.4, 0.45, gill); ctx.set_line_width(7); ctx.stroke()
        for k in range(4):
            u = (lt * 1.0 + k / 4) % 1
            ctx.arc(100 - 160 * u, 40 + 30 * u, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, gill * (1 - u)); ctx.fill()
    ctx.restore()


def tripa_bebe(ctx, x, y, s=1.0, lt=0.0, hic=0.0):
    """Barriga en corte con un bebé dentro; hic: el bebé da un saltito con «hic»."""
    from .v14 import baby
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 260, 230); ctx.set_source_rgb(1.0, 0.75, 0.75); ctx.fill_preserve(); _o(ctx, 6)
    _ell(ctx, 0, 0, 200, 175); ctx.set_source_rgb(1.0, 0.88, 0.86); ctx.fill_preserve(); _o(ctx, 3)
    jump = -24 * abs(math.sin(lt * 6)) * hic
    ctx.save(); ctx.translate(0, jump - 40); baby(ctx, 0, 0, 2.0, lt, True); ctx.restore()
    if hic > 0:
        text_center(ctx, "¡hic!", 140, -150 + jump, 60, RED, "Inter Display", outline=8, alpha=hic * abs(math.sin(lt * 6)))
    ctx.restore()


def numero(ctx, n, x, y, u, size=220, col=GOLD):
    """Rótulo grande de «número N» para las entradas de bloque."""
    if u <= 0:
        return
    k = 0.6 + 0.4 * min(1.0, u * 1.4)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-0.05)
    rounded(ctx, -size * 0.75, -size * 0.65, size * 1.5, size * 1.3, 40); ctx.set_source_rgb(*RED); ctx.fill_preserve(); _o(ctx, 8)
    text_center(ctx, str(n), 0, 0, size, col, "Inter Display", outline=14)
    ctx.restore()
