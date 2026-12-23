"""Short c1 · DESPUÉS (motor 2) · ¿Por qué se te arrugan los dedos en el agua?

Prueba de «antes y después» pedida por Christian vía Muse (23-12): montaje mejor hecho con código, 0 créditos.
Misma voz, mismos tiempos y mismos rótulos que c1_dedos (lo entregado no se toca). Lo nuevo:
- Cámara que VIAJA por un mundo continuo: arranca pegada a la mano y se abre de golpe; sube al cerebro y baja
  siguiendo el rayo hasta la yema; luego se abre a las canicas.
- Paralaje entre capas: pared del fondo (se mueve al 45 %), suelo y bañera (100 %), botes, vapor y burbujas en primer
  plano (160 %). Al empujar la cámara, cada capa se desplaza distinto y el baño tiene profundidad.
- Impactos: sacudida de pantalla, líneas de velocidad, salpicadura con gotas estiradas, corona de espuma y ondas en
  el agua, chispas del rayo, canicas que rebotan.
- Jager actúa: salto hacia atrás en el fotograma 0, respiración, parpadeo, cabeceo al hablar, salto de alegría.
- Cifras contadas con golpe de escala y «tic» en cada salto.
Uso: MOD=sn_c1v2_dedos OUT=salida/shorts/c1v2_dedos.mp4 python3 tools/shorts_nativos.py c1_dedos
"""
import math
import random

from jager import Pose, pose
from jager.fx import ease, ease_out, lerp, text_center
from jager.poses import blink_at, breathe
from sn_c1_dedos import overlays, sfx as sfx_base  # noqa: F401  (mismos rótulos que el original)
from sn_cuerpo import R, CAM, MUSIC, RED, WHITE, YEL, S, V, esc, pop, win  # noqa: F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18

HX, HY = 1135, 440                   # la mano gigante, sobre la bañera
WATER_Y = 758                        # superficie del agua de la bañera
BRAIN = (860, 250)
_SHAKES = []                         # (t, amplitud px, duración s), se rellena en escenas()


def SACUDIDA(t):
    dx = dy = rot = 0.0
    for t0, amp, dur in _SHAKES:
        u = t - t0
        if 0 <= u < dur:
            d = (1 - u / dur) ** 2 * amp
            dx += d * math.sin(u * 83 + t0); dy += d * math.cos(u * 71 + 2 * t0); rot += d * 0.0009 * math.sin(u * 57)
    return dx, dy, rot


def _k(t, a, b):
    return ease(win(t, a, b))


def _ruta(keys):
    """Cámara por fotogramas clave [(t, (cx, cy, z))], con transición suave entre cada par."""
    def f(t):
        if t <= keys[0][0]:
            return keys[0][1]
        for (ta, a), (tb, b) in zip(keys, keys[1:]):
            if ta <= t < tb:
                u = ease((t - ta) / max(1e-6, tb - ta))
                return tuple(lerp(x, y, u) for x, y in zip(a, b))
        return keys[-1][1]
    return f


# --- capas -----------------------------------------------------------------------------------------------------
def pared(c, t):
    """Fondo lejano (paralaje 0,45): azulejos, ventana con la luna, espejo y estante."""
    c.rectangle(-600, -400, 3200, 1300)
    g = __import__("cairo").LinearGradient(0, -400, 0, 900); g.add_color_stop_rgb(0, 0.80, 0.90, 0.97); g.add_color_stop_rgb(1, 0.66, 0.80, 0.90)
    c.set_source(g); c.fill()
    for i in range(-600, 2600, 110):
        for j in range(-400, 900, 110):
            c.rectangle(i + 4, j + 4, 102, 102); c.set_source_rgba(1, 1, 1, 0.33); c.fill()
    # ventana con noche
    c.rectangle(560, 120, 300, 260); c.set_source_rgb(0.10, 0.12, 0.28); c.fill_preserve()
    c.set_source_rgb(0.18, 0.18, 0.22); c.set_line_width(10); c.stroke()
    c.arc(790, 180, 34, 0, 6.3); c.set_source_rgb(0.98, 0.95, 0.8); c.fill()
    for sx, sy in ((620, 160), (700, 300), (640, 340), (820, 320)):
        c.arc(sx, sy, 4 + 2 * math.sin(t * 3 + sx), 0, 6.3); c.set_source_rgb(1, 1, 0.9); c.fill()
    c.move_to(710, 120); c.line_to(710, 380); c.move_to(560, 250); c.line_to(860, 250); c.stroke()
    # espejo redondo y estante con toallas
    c.arc(1500, 280, 80, 0, 6.3); c.set_source_rgb(0.86, 0.9, 0.95); c.fill_preserve(); c.set_source_rgb(0.18, 0.18, 0.22); c.set_line_width(8); c.stroke()
    c.rectangle(1300, 520, 300, 18); c.set_source_rgb(0.55, 0.38, 0.25); c.fill()
    for k, col in enumerate(((0.95, 0.45, 0.45), (0.45, 0.7, 0.95), (0.98, 0.85, 0.4))):
        c.rectangle(1320 + k * 92, 452, 80, 68); c.set_source_rgb(*col); c.fill()


def suelo(c, t):
    """Capa del mundo (paralaje 1): suelo, alfombrilla y bañera."""
    c.rectangle(-600, 860, 3200, 500); c.set_source_rgb(0.55, 0.62, 0.70); c.fill()
    for i in range(-600, 2600, 140):
        c.move_to(i, 860); c.line_to(i - 120, 1200); c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(3); c.stroke()
    c.move_to(-600, 860); c.line_to(2600, 860); c.set_source_rgb(0.18, 0.18, 0.22); c.set_line_width(4); c.stroke()
    c.save(); c.translate(860, 915); c.scale(1, 0.25); c.arc(0, 0, 150, 0, 6.3); c.restore()
    c.set_source_rgb(0.4, 0.75, 0.6); c.fill()
    V.tina(c, 1180, 900, 0.75, t)


def primer_plano(c, t):
    """Capa cercana (paralaje 1,6): botes de champú, vapor y burbujas que flotan."""
    for x, h, col in ((735, 170, (0.95, 0.4, 0.55)), (790, 120, (0.35, 0.75, 0.95))):
        c.save(); c.translate(x, 1080)
        c.rectangle(-28, -h, 56, h); c.set_source_rgb(*col); c.fill()
        c.rectangle(-12, -h - 26, 24, 26); c.set_source_rgb(0.95, 0.95, 0.97); c.fill()
        c.rectangle(-18, -h + 30, 36, 40); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
        c.restore()
    for i in range(9):                                     # burbujas de jabón (bokeh)
        u = (t * 0.08 + i * 0.113) % 1
        x = 740 + (i * 71) % 560 + 30 * math.sin(t * 0.9 + i)
        y = 1100 - 1150 * u
        r = 14 + (i % 4) * 8
        c.arc(x, y, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.16); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(2.5); c.stroke()
        c.arc(x - r * 0.35, y - r * 0.35, r * 0.18, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    for k in range(3):                                     # vapor que sube de la bañera
        u = (t * 0.22 + k / 3) % 1
        x = 1100 + k * 70 + 25 * math.sin(t + k)
        c.move_to(x, 740 - 380 * u); c.curve_to(x - 35, 680 - 380 * u, x + 35, 630 - 380 * u, x, 580 - 380 * u)
        c.set_source_rgba(1, 1, 1, 0.35 * math.sin(math.pi * u)); c.set_line_width(22); c.stroke()


# --- partículas ----------------------------------------------------------------------------------------------------
def salpicadura(c, t, t0, x, n=22, spd=1000, seed=1):
    u = t - t0
    if not 0 <= u < 1.1:
        return
    rnd = random.Random(seed)
    for _ in range(n):
        a = -math.pi / 2 + rnd.uniform(-0.95, 0.95)
        v = spd * rnd.uniform(0.55, 1.1)
        vx, vy = math.cos(a) * v, math.sin(a) * v
        px, py = x + vx * u, WATER_Y + vy * u + 1500 * u * u
        if py > WATER_Y + 20:
            continue
        sy = vy + 3000 * u                                  # gota estirada en la dirección en la que va
        ln = max(1.0, math.hypot(vx, sy) / 900)
        r = rnd.uniform(7, 15) * (1 - 0.5 * u / 1.1)
        c.save(); c.translate(px, py); c.rotate(math.atan2(sy, vx) - math.pi / 2); c.scale(1, ln)
        c.arc(0, 0, r, 0, 6.3); c.restore()
        c.set_source_rgba(*V.WATER, 0.95 * (1 - u / 1.1)); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.6 * (1 - u / 1.1)); c.set_line_width(2); c.stroke()
    # corona de espuma y ondas en el agua
    if u < 0.45:
        w = u / 0.45
        for i in range(9):
            a = math.pi + i * math.pi / 8
            c.move_to(x + 120 * w * math.cos(a), WATER_Y)
            c.line_to(x + (150 * w + 20) * math.cos(a), WATER_Y - 90 * math.sin(math.pi * w) * abs(math.sin(a)) - 10)
            c.set_source_rgba(1, 1, 1, 0.9 * (1 - w)); c.set_line_width(9); c.stroke()
    for k in range(3):
        w = (u - 0.1 * k) / 0.9
        if 0 < w < 1:
            c.save(); c.translate(x, WATER_Y + 4); c.scale(1, 0.18); c.arc(0, 0, 40 + 230 * w, 0, 6.3); c.restore()
            c.set_source_rgba(1, 1, 1, 0.7 * (1 - w)); c.set_line_width(5); c.stroke()


def chispas(c, t, t0, x, y, n=16, seed=3, col=(1, 0.88, 0.25)):
    u = t - t0
    if not 0 <= u < 0.55:
        return
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(500, 1100)
        r0, r1 = v * u, v * u + 40 * (1 - u / 0.55)
        c.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a) + 400 * u * u)
        c.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a) + 400 * u * u)
        c.set_source_rgba(*col, 1 - u / 0.55); c.set_line_width(7); c.stroke()
    c.arc(x, y, 30 + 160 * u, 0, 6.3); c.set_source_rgba(1, 1, 0.8, 0.5 * (1 - u / 0.55)); c.set_line_width(10); c.stroke()


def lineas_velocidad(c, t, t0, x, y, dur=0.3, n=18):
    u = t - t0
    if not 0 <= u < dur:
        return
    for i in range(n):
        a = i * 2 * math.pi / n + 0.2 * math.sin(i * 7)
        r0 = 240 + 60 * (i % 3) + 300 * u
        c.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a))
        c.line_to(x + (r0 + 220) * math.cos(a), y + (r0 + 220) * math.sin(a))
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - u / dur)); c.set_line_width(8); c.stroke()


def rayo(c, x0, y0, x1, y1, v, t, seed=5):
    """Rayo dentado del cerebro a la yema; v = cuánto ha avanzado (0..1)."""
    if v <= 0:
        return
    rnd = random.Random(seed + int(t * 24))
    n = 10
    pts = [(x0, y0)]
    for i in range(1, n + 1):
        f = i / n * v
        px, py = lerp(x0, x1, f), lerp(y0, y1, f)
        if i < n:
            px += rnd.uniform(-26, 26); py += rnd.uniform(-18, 18)
        pts.append((px, py))
    for w, col in ((34, (1, 0.9, 0.3, 0.25)), (16, (1, 0.85, 0.2, 0.9)), (6, (1, 1, 0.9, 1))):
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.set_source_rgba(*col); c.set_line_width(w); c.set_line_join(1); c.stroke()
    return pts[-1]


def cifra(c, s, x, y, size, col, kick):
    """Cifra con golpe de escala (kick 0..1) cada vez que cambia."""
    k = 1 + 0.28 * kick
    c.save(); c.translate(x, y); c.scale(k, k)
    text_center(c, s, 0, 0, size, col, "Inter Display", outline=12)
    c.restore()


# --- el Short ----------------------------------------------------------------------------------------------------
def escenas(tm):
    T = R(tm)
    t_no, t_si, t_es, t_ci, t_en = T("No es"), T("si el"), T("Es tu"), T("cierra"), T("En dos")
    t_los, t_como, t_otro, t_dis = T("los dedos arrugados"), T("Como"), T("Otro"), T("¿Diseño")
    t_y, t_loop, t_doce, t_pl = T("Y mándaselo"), T(("por qué se te arrugan", 1)), T("un doce"), T("y la piel")
    t_cort = T("cortado")
    end = tm.end
    CAMW = (1010, 560, 1.05)
    CAMH = (1120, 470, 1.75)                               # metida en la mano
    CAMB = (875, 320, 1.5)                                 # el cerebro sobre la cabeza de Jager

    cam = _ruta([(0.0, (HX, 520, 2.4)), (0.55, CAMW), (2.4, (1030, 560, 1.12)),
                 (t_si - 0.1, (1030, 560, 1.12)), (t_si + 0.35, CAMH), (t_es - 0.1, CAMH),
                 (t_es + 0.35, CAMB), (t_es + 0.55, CAMB), (t_ci + 0.05, CAMH), (t_en - 0.15, CAMH),
                 (t_en + 0.35, (1000, 600, 1.15)), (t_como - 0.1, (1040, 580, 1.08)), (t_como + 0.3, CAMW),
                 (end, CAMW), (end + 0.6, (HX, 520, 2.4))])

    _SHAKES[:] = [(0.0, 34, 0.45), (t_ci + 0.02, 22, 0.35), (t_en + 0.72, 14, 0.25), (t_doce + 0.6, 16, 0.3),
                  (t_otro + 0.55, 12, 0.25), (end - 0.3, 20, 0.35)]

    def jag(t):
        if t < t_no:
            name, ex = "sorpresa", "flipando"
        elif t < t_si:
            name, ex = "stop", "sorprendido"
        elif t < t_cort + 0.3:
            name, ex = "senalar", "sorprendido"
        elif t < t_es:
            name, ex = "encogerse", "asustado"
        elif t < t_en:
            name, ex = "senalar_arriba", "flipando"
        elif t < t_los:
            name, ex = "agachado", "pensativo"
        elif t < t_como:
            name, ex = "celebrar", "estrella"
        elif t < t_otro:
            name, ex = "mirar_lejos", "sorprendido"
        elif t < t_dis:
            name, ex = "encogerse", "pensativo"
        elif t < t_y:
            name, ex = "pensando", "pensativo"
        elif t < t_loop:
            name, ex = "senalar", "picaro"
        else:
            name, ex = "sorpresa", "flipando"
        # salto hacia atrás del susto (fotograma 0) y salto de alegría con el +12 %
        hop = 0.0
        x = 840.0
        if t < 0.6:
            u = t / 0.6
            hop = 110 * math.sin(math.pi * u); x = 840 - 40 * math.sin(math.pi * u * 0.5)
        for a in (t_es, t_doce + 0.6):
            u = (t - a) / 0.4
            if 0 <= u < 1:
                hop = max(hop, 55 * math.sin(math.pi * u))
        p = pose(name, Pose(x=x, ground=900 - hop, scale=1.45), expr=ex)
        nod = 3.5 * math.sin(t * 7.3) * (0.5 + 0.5 * math.sin(t * 1.7))   # cabeceo mientras habla
        p = breathe(p, t).copy(head=p.head + nod, blink=blink_at(t, 3.1, 0.13, 0.9))
        return p

    def hand_y(t):
        up = 1 - math.exp(-9 * t) * math.cos(10 * t) if t < 1.2 else 1.0
        return HY + 320 * (1 - up) + 400 * _k(t, end - 0.45, end + 0.25)

    def wrinkle(t):
        if t_si <= t < t_es:
            return 1 - _k(t, t_si + 0.9, t_si + 1.5)
        if t_es <= t < t_en:
            return _k(t, t_ci, t_ci + 2.0)
        return 1.0

    def mid(c, t, jp):
        if t_en <= t < t_otro:                              # canicas al cuenco, con rebote
            V.cuenco(c, 990, 880, 0.75, 3 + int(5 * _k(t, t_en, t_como)))
            if t < t_como:
                for i in range(2):
                    u = ((t - t_en) * 0.9 + i / 2) % 1
                    y = 800 - 170 * math.sin(math.pi * u) + (25 * abs(math.sin(9 * u)) * (1 - u) if u > 0.8 else 0)
                    V.canica(c, lerp(1150, 990, u), y, 20, ((0.3, 0.6, 0.95), (0.95, 0.4, 0.3))[i])

    def front(c, t, jp):
        if t_como <= t < t_otro:                            # lluvia con salpicones en el suelo
            for i in range(30):
                x = 730 + (i * 53) % 570; y = (i * 97 + t * 1500) % 1100
                c.move_to(x, y); c.line_to(x - 8, y + 44); c.set_source_rgba(0.6, 0.8, 1, 0.75); c.set_line_width(4); c.stroke()
                if y > 1000:
                    c.arc(x, 900, 10 * (1100 - y) / 100, math.pi, 0); c.set_source_rgba(0.6, 0.8, 1, 0.6); c.set_line_width(3); c.stroke()
            V.rueda(c, 910, 340, 0.5 * pop(t - t_como), t, 1.0)
        hy = hand_y(t)
        cut = _k(t, t_si + 0.4, t_si + 0.8) if t_si <= t < t_es else 0.0
        lineas_velocidad(c, t, 0.0, HX, hy - 40, 0.35)
        V.mano(c, HX, hy, 0.6, wrinkle(t), -0.12 + 0.05 * math.sin(t * 2.1), 1.0 if t_si <= t < t_es else 0.0, cut)
        salpicadura(c, t, 0.0, HX, 26, 1150, 1)
        salpicadura(c, t, end - 0.35, HX, 16, 700, 2)
        if t_no <= t < t_si:                                # gotas que resbalan y caen al agua
            for i in range(5):
                u = ((t - t_no) * 1.2 + i / 5) % 1
                c.save(); c.translate(HX - 90 + i * 45, hy - 120 + 300 * u); c.scale(1, 1 + 0.6 * u)
                c.arc(0, 0, 10, 0, 6.3); c.restore(); c.set_source_rgba(*V.WATER, 1 - u); c.fill()
        if t_es <= t < t_en:                                # el cerebro manda la orden: rayo que viaja
            u = pop(t - t_es)
            V.cerebro(c, BRAIN[0], BRAIN[1], 0.42 * u, 0.0, t)
            v = _k(t, t_es + 0.55, t_ci + 0.02)
            rayo(c, 930, 270, HX - 20, hy - 60, v, t)
            chispas(c, t, t_ci + 0.02, HX - 20, hy - 60, 18, 3)
            if t >= t_ci:                                   # la yema encoge: pulso
                w = (t - t_ci) % 0.8 / 0.8
                c.arc(HX - 20, hy - 60, 60 + 120 * w, 0, 6.3); c.set_source_rgba(1, 0.85, 0.2, 0.6 * (1 - w)); c.set_line_width(8); c.stroke()
        if t_en <= t < t_los:                               # 1990 → 2013, contado con golpe
            uu = _k(t, t_en, t_en + 0.7)
            n = int(lerp(1990, 2013, uu))
            kick = 1 - ((t - t_en) * 34 % 1) if uu < 1 else max(0.0, 1 - (t - t_en - 0.7) / 0.25)
            cifra(c, str(n), 880, 330, 90, WHITE, kick)
            chispas(c, t, t_en + 0.72, 880, 330, 12, 7, (1, 1, 1))
        if t_doce - 0.1 <= t < t_dis and not (t_como <= t < t_otro):
            uu = _k(t, t_doce - 0.1, t_doce + 0.6)
            n = int(round(12 * uu))
            kick = 1 - ((t - t_doce) * 18 % 1) if uu < 1 else max(0.0, 1 - (t - t_doce - 0.6) / 0.3)
            cifra(c, f"+{n} %", 880, 330, 90, YEL, kick)
            chispas(c, t, t_doce + 0.6, 880, 330, 14, 9)
            if t >= t_otro:
                u = _k(t, t_otro + 0.3, t_otro + 0.6)
                c.move_to(780, 270); c.line_to(780 + 260 * u, 270 + 110 * u)
                c.set_source_rgb(*RED); c.set_line_width(18); c.stroke()

    sc = esc(tm, 0.0, end + 1, cam, suelo, jag, mid=mid, front=front, sfx=[])
    sc.lejos = [(0.45, pared)]
    sc.cerca = [(1.6, primer_plano)]
    return [sc]


def sfx(tm):
    T = R(tm)
    t_en, t_doce, t_ci = T("En dos"), T("un doce"), T("cierra")
    ev = [(0.0, S.boom(0.9), 0.8), (0.0, S.whoosh(0.5), 0.7), (0.05, S.clink(1800, 0.3), 0.3),
          (T("Es tu") + 0.55, S.riser(0.5), 0.35), (t_ci, S.glitch_sfx(0.35), 0.45), (t_ci + 0.02, S.boom(0.6), 0.5)]
    ev += [(t_en + i * 0.1, S.tick(), 0.35) for i in range(7)]
    ev += [(t_doce - 0.1 + i * 0.07, S.tick(), 0.3) for i in range(10)]
    ev += [(t_doce + 0.6, S.stamp_hit(), 0.5)]
    ev += [(t_en + 0.9 * k + 0.85, S.clink(), 0.3) for k in range(3)]
    return sfx_base(tm) + ev
