"""Vídeo 16 · «8 cosas RARAS que hace tu cuerpo (y nadie te explica por qué)» · L1 cuerpo.

Escenas declarativas: cada escena va de una frase a la siguiente (tiempos de ElevenLabs en guiones/bloques_v16/_tiempos).
Running gag: el cuerpo de Jager hace cosas sin pedirle permiso.
Uso: python3 tools/v16_escenas.py gancho|b01..b08|b99|fin [--stills t1,t2 out.png]
"""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from v3_comun import S, Scene, main  # noqa: E402
from jager import Pose, pose, world_joints  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager import v10 as V10, v12 as V12, v13 as V13, v15 as V15, v16 as V, v3  # noqa: E402
from jager.fx import GOLD, RED, back, ease, lerp, pop_text, rounded, stamp, text_center, win  # noqa: E402

M.MUSIC = "ragtime_inventos"
WHITE = (1, 1, 1)
INK = (0.1, 0.1, 0.11)
DARKC = (0.08, 0.08, 0.1)
HAIRS = ((0.3, 0.2, 0.12), (0.85, 0.65, 0.25), (0.12, 0.1, 0.1), (0.6, 0.3, 0.15))
DIR = "guiones/bloques_v16/_tiempos"


# =============================================================================
# Tiempos por frase
# =============================================================================
class T:
    def __init__(self, b):
        d = json.load(open(f"{DIR}/{b}.json"))
        self.words = [w["text"] for w in d["words"]]
        self.starts = [w["start"] for w in d["words"]]
        self.end = d["end"]

    @staticmethod
    def _n(w):
        return re.sub(r"[^\wáéíóúñü]", "", w.lower())

    def __call__(self, phrase, nth=0):
        if isinstance(phrase, (int, float)):
            return float(phrase)
        if isinstance(phrase, tuple):
            phrase, nth = phrase
        ws = [self._n(w) for w in phrase.split()]
        hits = 0
        for i in range(len(self.words) - len(ws) + 1):
            if [self._n(w) for w in self.words[i:i + len(ws)]] == ws:
                if hits == nth:
                    return max(0.0, self.starts[i] - 0.05)
                hits += 1
        raise KeyError(phrase)


def J(name, ex="hablando", x=480, g=960, s=2.0, facing=1):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s, facing=facing), expr=ex)


def E(tm, a, b, bg, jag=None, mid=None, front=None, label=None, lcol=GOLD, cam=None, trans="whip", sfx=None, ui=None,
      lx=None, ly=130, lsize=72):
    """Escena de la frase a a la frase b. label: rótulo grande arriba (aparece con rebote)."""
    t0, t1 = tm(a), (tm(b) if not isinstance(b, float) else b)

    class X(Scene):
        show_jager = jag is not None

        def __init__(self):
            self.t0, self.t1, self.trans = t0, t1, trans

        def cam(self, lt):
            if cam is None:
                return 960, 540, 1.0 + 0.015 * min(lt, 4) / 4, (0.0, 0.0)
            c = cam(lt) if callable(cam) else cam
            return (*c, (0.0, 0.0)) if len(c) == 3 else c

        def jager(self, lt):
            if jag is None:
                return pose("reposo", Pose(x=-3000, ground=900, scale=1.0), expr="neutral"), ()
            return jag(lt), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def mid(self, ctx, lt, jp):
            if mid:
                mid(ctx, lt, jp)

        def front(self, ctx, lt, jp):
            if front:
                front(ctx, lt, jp)

        def ui(self, ctx, lt, jp):
            if label:
                x = lx if lx is not None else (1250 if jag is not None else 960)
                pop_text(ctx, label, x, ly, win(lt, 0.05, 0.4), lsize, lcol, 10, -2)
            if ui:
                ui(ctx, lt, jp)

        def sfx(self):
            return list(sfx or [])
    return X()


def chain(tm, items, end):
    """items: [(frase, kwargs)] consecutivos; la última termina en `end`."""
    out = []
    for k, (a, kw) in enumerate(items):
        b = items[k + 1][0] if k + 1 < len(items) else end
        out.append(E(tm, a, b, **kw))
    return out


# --- fondos -------------------------------------------------------------------
def lab(c, lt):
    V.laboratorio(c, lt)


def bano(c, lt):
    V.bano(c, lt)
    V.tina(c, 1350, 960, 1.0, lt)


def bano_solo(c, lt):
    V.bano(c, lt)


def cocina(c, lt):
    V.cocina(c, lt)


def cuarto(c, lt):
    V.dormitorio(c, lt)


def terraza(c, lt):
    V.terraza_noche(c, lt)


def concierto(c, lt):
    V.concierto(c, lt)


def negro(c, lt):
    c.set_source_rgb(0.02, 0.02, 0.05); c.paint()


def luces(c, lt):
    negro(c, lt); V.fosfenos(c, 960, 480, 1.2, lt)


def agua(c, lt):
    V.agua(c, lt)


def consulta(c, lt):
    V10.consulta(c, lt)


# --- piezas reutilizables -------------------------------------------------------
def pop(lt, a=0.0, b=0.45):
    return back(win(lt, a, b)) + 0.001


def numero(n):
    def ui(c, lt, jp):
        u = win(lt, 0.0, 0.35) * (1 - win(lt, 2.6, 2.9))
        V.numero(c, n, 1600, 300, u, 200)
    return ui


def iconos(c, lt, x0=510, y0=330, dx=300, dy=330, appear=None, s=1.0):
    """Las 8 cosas en miniatura (2 filas × 4). appear: lista de instantes de aparición."""
    ap = appear or [0.0] * 8
    draws = [
        lambda x, y, k: V.mano(c, x, y + 20, 0.32 * k, 1.0),
        lambda x, y, k: V.movil(c, x, y, 0.38 * k, lt),
        lambda x, y, k: V.cebolla_cortada(c, x, y + 20, 0.45 * k, 1.0, 0.8, lt),
        lambda x, y, k: V.cara(c, x, y, 70 * k, abs(math.sin(lt * 1.2))),
        lambda x, y, k: (c.arc(x, y, 95 * k, 0, 6.3), c.set_source_rgb(0.02, 0.02, 0.05), c.fill(), V.fosfenos(c, x, y, 0.15 * k, lt)),
        lambda x, y, k: V.mosquito(c, x, y, 1.0 * k, lt),
        lambda x, y, k: V.brazo(c, x, y, 0.28 * k, 1.0, lt),
        lambda x, y, k: V.renacuajo(c, x + 40, y, 0.6 * k, lt, 0.0),
    ]
    for i, f in enumerate(draws):
        u = back(win(lt, ap[i], ap[i] + 0.35))
        if u <= 0.01:
            continue
        x = x0 + (i % 4) * dx; y = y0 + (i // 4) * dy
        rounded(c, x - 130 * s, y - 130 * s, 260 * s, 260 * s, 30); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
        f(x, y, u * s)
        text_center(c, str(i + 1), x - 105 * s, y - 105 * s, 44 * u, GOLD, "Inter Display", outline=6)


def mano_w(x=1350, y=520, s=1.0, a=0.2, b=1.6, ang=0.0):
    return lambda c, lt, jp: V.mano(c, x, y, s, ease(win(lt, a, b)), ang)


def cuenco_d(c, lt, jp):
    V.cuenco(c, 1150, 700, 1.4, 8, "SECO")
    V.cuenco(c, 1600, 700, 1.4, 3, "META")
    for k in range(3):
        x = lerp(1150, 1600, ((lt * 0.7) + k / 3) % 1)
        V.canica(c, x, 560 - 50 * math.sin(math.pi * (((lt * 0.7) + k / 3) % 1)), 26, ((0.3, 0.6, 0.95), (0.95, 0.4, 0.3), (0.4, 0.85, 0.4))[k])


def yema_d(c, lt, jp):
    V.yema(c, 1350, 560, 1.3, ease(win(lt, 0.3, 2.5)), lt)


def nervio_d(c, lt, jp):
    V.mano(c, 1350, 560, 1.0, 0.0, 0, 1.0, win(lt, 0.8, 1.2))


def cerebro_orden(c, lt, jp):
    V.cerebro(c, 1350, 330, 0.75 * pop(lt))
    u = win(lt, 0.4, 1.4)
    c.move_to(1350, 440); c.line_to(1350, 440 + 380 * u); c.set_source_rgb(1, 0.85, 0.2); c.set_line_width(12); c.stroke()
    V.mano(c, 1350, 900, 0.45, ease(win(lt, 1.0, 2.0)))


def cabeza(air, bone):
    return lambda c, lt, jp: V.cabeza_perfil(c, 1300, 520, 1.25, lt, bone, air)


def graves(c, lt, jp):
    for k in range(8):
        h = (420 - k * 42) * min(1, lt * 2)
        c.rectangle(1000 + k * 95, 820 - h, 70, h); c.set_source_rgb(*((0.95, 0.3, 0.2) if k < 3 else (0.6, 0.65, 0.75))); c.fill()
    text_center(c, "GRAVES", 1120, 870, 46, WHITE, "Inter Display", outline=6)
    text_center(c, "AGUDOS", 1600, 870, 46, WHITE, "Inter Display", outline=6)


def rayos(c, lt, jp):
    for k in range(10):
        a = k * 0.628 + lt * 0.6
        c.move_to(480, 600); c.line_to(480 + 1600 * math.cos(a), 600 + 1600 * math.sin(a))
        c.set_source_rgba(1, 0.85, 0.3, 0.16); c.set_line_width(90); c.stroke()


def movil_d(x=1350, y=520, s=1.2, label="AUDIO 0:07"):
    return lambda c, lt, jp: V.movil(c, x, y, s * pop(lt, 0, 0.3), lt, 1.0, label)


def subs_btn(c, lt, jp, x=1350, y=540):
    """Botón de suscribirse que se pulsa (cursor) y pasa a «SUSCRITO»."""
    k = pop(lt, 0.1, 0.5)
    done = lt > 2.2
    c.save(); c.translate(x, y); c.scale(k * (0.94 if 2.0 < lt < 2.3 else 1.0), k * (0.94 if 2.0 < lt < 2.3 else 1.0))
    rounded(c, -300, -80, 600, 160, 80); c.set_source_rgb(*((0.35, 0.35, 0.38) if done else (0.85, 0.1, 0.1))); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    text_center(c, "SUSCRITO ✓" if done else "SUSCRIBIRSE", 0, 0, 64, WHITE, "Inter Display", outline=0)
    c.restore()
    cx, cy = lerp(x + 420, x + 60, ease(win(lt, 0.8, 1.9))), lerp(y + 260, y + 30, ease(win(lt, 0.8, 1.9)))
    c.move_to(cx, cy); c.line_to(cx, cy + 70); c.line_to(cx + 18, cy + 52); c.line_to(cx + 34, cy + 86); c.line_to(cx + 46, cy + 80)
    c.line_to(cx + 30, cy + 46); c.line_to(cx + 54, cy + 46); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()


def celula(mix0, mix1=None):
    def f(c, lt, jp):
        m = mix0 if mix1 is None else lerp(mix0, mix1, win(lt, 0.3, 1.8))
        V.celula_cajones(c, 1300, 540, 1.3, m, lt)
        if mix1 is not None:
            V.cuchillo(c, 1600 - 420 * win(lt, 0.3, 1.8), 260 + 180 * win(lt, 0.3, 1.8), 1.1, 0.5)
    return f


def ojo_gas(c, lt, jp):
    V12.big_eye(c, 1350, 480, 1.6, 0.3)
    for k in range(10):
        u = (lt * 0.6 + k / 10) % 1
        V._ell(c, 1150 + k * 40, 900 - 420 * u, 40, 26); c.set_source_rgba(0.85, 0.95, 0.55, 0.6 * (1 - u)); c.fill()
    for k in range(4):
        u = (lt * 1.2 + k / 4) % 1
        c.arc(1120 + k * 150, 640 + 260 * u, 18, 0, 6.3); c.set_source_rgba(*V.WATER, 1 - u); c.fill()


def bichos(c, lt, jp):
    V.cebolla_cortada(c, 1350, 700, 1.6, 0.0, 1.0 if lt > 1.0 else 0.0, lt)
    for k in range(4):
        x = 1050 + k * 200 + 40 * math.sin(lt * 2 + k)
        V15.bedbug(c, x, 520 - 30 * math.sin(lt * 3 + k) - 60 * win(lt, 1.0, 2.0) * (k % 2 * 2 - 1) * 3, 4.0, lt)


def nevera(c, lt, jp):
    x, y = 1400, 560
    rounded(c, x - 220, y - 380, 440, 760, 30); c.set_source_rgb(0.92, 0.95, 0.98); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(x - 220, y - 100); c.line_to(x + 220, y - 100); c.stroke()
    rounded(c, x + 160, y - 60, 20, 140, 8); c.set_source_rgb(0.6, 0.6, 0.65); c.fill()
    V13.onion(c, x - 40, y + 140, 1.6)
    v3.flakes(c, lt, 20, x - 200, x + 200, y - 360, y + 360, seed=2, alpha=0.7, size=0.8, fall=40)


def gafas_on(c, lt, jp):
    hx, hy = world_joints(jp)["head"]
    V.gafas_buceo(c, hx, hy - 8, 0.75 * jp.scale / 2.0)


def cadena(c, lt, x0=1000, y=420, n=4, speed=1.3, r=90, dx=190):
    for k in range(n):
        u = max(0.0, min(1.0, lt * speed - k * 0.5))
        V.cara(c, x0 + k * dx, y + (k % 2) * 80, r, math.sin(u * math.pi), hair=HAIRS[k % 4])


def familia(c, lt, jp):
    text_center(c, "FAMILIA Y AMIGOS", 1050, 260, 48, WHITE, "Inter Display", outline=6)
    text_center(c, "DESCONOCIDOS", 1550, 260, 48, WHITE, "Inter Display", outline=6)
    for k in range(3):
        V.cara(c, 1050, 400 + k * 190, 80, abs(math.sin(lt * 1.5 + k)), hair=HAIRS[k])
        V.cara(c, 1550, 400 + k * 190, 80, 0.0, hair=HAIRS[(k + 2) % 4])
    c.move_to(1300, 240); c.line_to(1300, 960); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(5); c.stroke()


def contador(n):
    def ui(c, lt, jp):
        rounded(c, 1450, 820, 360, 130, 30); c.set_source_rgb(*DARKC); c.fill()
        text_center(c, f"BOSTEZOS: {n}", 1630, 885, 54, GOLD, "Inter Display", outline=0)
    return ui


def ojo(push, spark=0.0, warn=False):
    def f(c, lt, jp):
        V.ojo_corte(c, 1300, 560, 1.25, min(1.0, lt * 1.5) if push == "anim" else push, lt, spark)
        if warn:
            c.arc(1590, 560, 160, 0, 6.3); c.set_source_rgba(*RED, 0.25 + 0.2 * abs(math.sin(lt * 5))); c.fill()
    return f


def enjambre(c, lt, cx, cy, n=4, r=140, s=1.0):
    for k in range(n):
        a = lt * 2.5 + k * 6.28 / n
        V.mosquito(c, cx + r * math.cos(a), cy + 0.5 * r * math.sin(a), s, lt + k, 1 if math.sin(a) > 0 else -1)


def picaduras(c, lt, jp):
    enjambre(c, lt, 480, 560, 5, 200, 1.0)
    for k in range(9):
        c.arc(420 + (k * 37) % 120, 640 + (k * 53) % 220, 11, 0, 6.3); c.set_source_rgb(0.95, 0.35, 0.35); c.fill()
    V.cara(c, 1250, 520, 90); V.cara(c, 1550, 520, 90, hair=HAIRS[1])
    text_center(c, "20", 480, 260, 110, RED, "Inter Display", outline=10)
    text_center(c, "0", 1400, 300, 110, WHITE, "Inter Display", outline=10)


def medias(n=3, swarm=False):
    def f(c, lt, jp):
        for k in range(n):
            V.media_nailon(c, 1100 + k * 260, 560, 1.1, 0.0, 1.0, lt + k)
        if swarm:
            enjambre(c, lt, 1360, 250, 6, 260, 0.9)
    return f


def cien(c, lt, jp):
    V.media_nailon(c, 1150, 580, 1.1, 0.0, 1.0, lt)
    V.media_nailon(c, 1600, 580, 1.1, 0.0, 0.1, lt)
    enjambre(c, lt, 1150, 520, 9, 180, 0.8)
    text_center(c, "x100", 1150, 900, 100, GOLD, "Inter Display", outline=10)
    text_center(c, "x1", 1600, 900, 90, WHITE, "Inter Display", outline=10)


def acidos(c, lt, jp):
    V.media_nailon(c, 1250, 560, 1.3, 0.0, 1.0, lt)
    for k in range(7):
        u = (lt * 0.5 + k / 7) % 1
        x = 1380 + 300 * u; y = 360 + k * 70
        V._ell(c, x, y, 54, 32); c.set_source_rgba(0.55, 0.85, 0.35, 0.9 * (1 - u)); c.fill()
        text_center(c, "ÁCIDO", x, y, 24, (0.1, 0.2, 0.05), "Inter Display", outline=0, alpha=1 - u)


def iman(c, lt, jp):
    c.save(); c.translate(1350, 480); k = pop(lt); c.scale(k * 1.4, k * 1.4)
    c.arc(0, 0, 90, math.pi, 0); c.set_source_rgb(*RED); c.set_line_width(60); c.stroke()
    for dx in (-90, 90):
        c.rectangle(dx - 30, 0, 60, 70); c.set_source_rgb(*RED); c.fill()
        c.rectangle(dx - 30, 50, 60, 30); c.set_source_rgb(0.85, 0.85, 0.9); c.fill()
    c.restore()
    enjambre(c, lt, 1350, 520, 6, 260, 0.8)


def peludo(c, lt, jp):
    for k in range(90):
        a = k * 0.37
        r = 90 + (k % 7) * 26
        c.move_to(1350 + r * math.cos(a), 520 + r * math.sin(a))
        c.line_to(1350 + (r + 60) * math.cos(a + 0.1 * math.sin(lt * 4 + k)), 520 + (r + 60) * math.sin(a))
        c.set_source_rgb(0.45, 0.30, 0.18); c.set_line_width(10); c.stroke()
    c.arc(1350, 520, 100 * pop(lt), 0, 6.3); c.set_source_rgb(*RED); c.fill()


def brazo_d(goose, x=1300, y=520, s=1.0, frost=False):
    def f(c, lt, jp):
        g = min(1.0, max(0.0, (lt - 0.3) * 1.5)) if goose == "anim" else goose
        V.brazo(c, x, y, s, g, lt)
        if frost:
            c.rectangle(x - 400 * s, y - 210 * s, 800 * s, 60 * s); c.set_source_rgba(1, 0.6, 0.3, 0.35); c.fill()
            v3.flakes(c, lt, 40, 800, 1900, 0, 1000, seed=3, alpha=0.8, size=1.3)
    return f


def hipo_j(x=480, ex="sorprendido", s=2.0):
    def f(lt):
        hop = 50 * max(0.0, math.sin(lt * 5.2)) ** 8
        return pose("sorpresa", Pose(x=x, ground=960 - hop, scale=s), expr=ex)
    return f


def hic(x=1350, y=360):
    def f(c, lt, jp):
        a = max(0.0, math.sin(lt * 5.2)) ** 6
        text_center(c, "¡HIC!", x, y - 30 * a, 120 + 40 * a, GOLD, "Inter Display", outline=14, alpha=0.3 + 0.7 * a)
    return f


def torso(jerk, gl, s=1.0):
    def f(c, lt, jp):
        jj = max(0.0, math.sin(lt * 4)) ** 4 if jerk == "anim" else jerk
        g = win(lt, 0.3, 0.6) if gl == "anim" else gl
        V.torso_diafragma(c, 1350, 600, s, jj, g, lt)
    return f


def comment(lines):
    def f(c, lt, jp):
        k = back(min(1.0, lt / 0.3))
        c.save(); c.translate(1300, 380); c.scale(k, k); c.rotate(-0.02)
        w, h = 1000, 110 + 90 * len(lines)
        rounded(c, -w / 2, -h / 2, w, h, 40); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        rounded(c, -150, -h / 2 - 36, 300, 72, 36); c.set_source_rgb(*RED); c.fill()
        text_center(c, "COMENTA", 0, -h / 2, 44, WHITE, "Inter Display", outline=0)
        for i, s in enumerate(lines):
            text_center(c, s, 0, -h / 2 + 100 + i * 90, 66, INK, "Inter Display", outline=0)
        c.restore()
    return f


# =============================================================================
# BLOQUES
# =============================================================================
def gancho():
    tm = T("00_gancho")
    ap = [tm("por qué odias") - tm("Hoy vas") + k * 0 for k in range(1)]
    t_h = tm("Hoy vas")
    appear = [0.3, tm("por qué odias") - t_h, tm("por qué lloras") - t_h, 3.4, 3.7, tm("por qué los mosquitos") - t_h, 4.0,
              tm("y una que") - t_h]
    del ap
    return chain(tm, [
        (0.0, dict(bg=bano, jag=J("agachado", "sorprendido", 700), front=mano_w(1350, 480, 0.9, 0.3, 2.5), label="5 MINUTOS EN EL AGUA",
                   trans="open", lx=1350, sfx=[(0.0, S.boom(0.6), 0.5)])),
        ("Arrugados.", dict(bg=bano_solo, mid=mano_w(960, 600, 1.4, 0.0, 0.3), label="DEDOS DE PASA", lcol=WHITE, trans="zoom")),
        ("Y no, no", dict(bg=lab, jag=J("stop", "sorprendido"), mid=mano_w(1350, 560, 1.0, 0, 0.1), label="NO ES EL AGUA")),
        ("Si a alguien", dict(bg=lab, mid=nervio_d, label="NERVIO CORTADO = SIN ARRUGAS", lcol=WHITE, sfx=[(1.0, S.stamp_hit(), 0.6)])),
        ("Es tu cerebro.", dict(bg=lab, jag=J("senalar_arriba", "flipando"), mid=cerebro_orden, label="UNA ORDEN DE TU CEREBRO")),
        ("Y no es", dict(bg=lab, jag=J("flipando", "flipando", 960), label="…Y NO ES LA ÚNICA", lx=960)),
        ("Hoy vas", dict(bg=lab, mid=lambda c, lt, jp: iconos(c, lt, appear=appear), label="8 COSAS QUE HACE SIN PERMISO")),
        ("Yo soy", dict(bg=bano, jag=J("saludo", "feliz", 700), front=mano_w(1350, 480, 0.8, 0, 0.1),
                        ui=lambda c, lt, jp: pop_text(c, "JAGER", 1350, 150, win(lt, 0.1, 0.4), 120, GOLD, 12, -4))),
        ("Empezamos.", dict(bg=lab, jag=J("celebrar", "estrella", 960), sfx=[(0.0, S.pop(), 0.6)])),
    ], tm.end + 0.5)


def b01():
    tm = T("01")
    return chain(tm, [
        (0.0, dict(bg=bano_solo, mid=mano_w(1000, 560, 1.2, 0, 0.1), label="DEDOS DE PASA", ui=numero(1), trans="flash")),
        ("Durante años", dict(bg=lab, jag=J("pensando", "pensativo"), mid=lambda c, lt, jp: (V.mano(c, 1350, 560, 0.9, 1.0),
                              stamp(c, "¿ESPONJA?", 1350, 300, win(lt, 0.8, 1.1), 90, RED, -6)), label="LA TEORÍA DE SIEMPRE")),
        ("Pero en los", dict(bg=consulta, jag=J("explicar", "sorprendido"), mid=lambda c, lt, jp: V.mano(c, 1350, 560, 0.9, 0.0, 0, 1.0, win(lt, 1.5, 1.9)),
                             label="AÑOS 30 · NERVIO DAÑADO")),
        ("Así que no", dict(bg=lab, jag=J("senalar", "chulo"), label="NO ES UNA ESPONJA: ES UNA ORDEN", lsize=58)),
        ("Tu sistema", dict(bg=lab, mid=yema_d, label="LOS VASOS SE CIERRAN · LA YEMA ENCOGE", lsize=54)),
        ("¿Y para", dict(bg=lab, jag=J("pensando", "pensativo", 960), label="¿Y PARA QUÉ?", lx=960)),
        ("En dos mil", dict(bg=cocina, mid=cuenco_d, label="2013 · INGLATERRA · CANICAS MOJADAS", lsize=56)),
        ("Con los dedos", dict(bg=cocina, jag=J("celebrar", "estrella"), mid=mano_w(1350, 520, 0.9, 0, 0.1),
                               ui=lambda c, lt, jp: pop_text(c, "+12 %", 1350, 200, win(lt, 0.3, 0.7), 160, GOLD, 14, -4))),
        ("Como las", dict(bg=lab, mid=lambda c, lt, jp: V.rueda(c, 1300, 540, 2.0, lt, 1.0), label="COMO RUEDAS DE LLUVIA")),
        ("Pero ojo:", dict(bg=lab, jag=J("encogerse", "pensativo"), label="2014: OTRO EQUIPO LO REPITE…",
                           ui=lambda c, lt, jp: stamp(c, "NO SALIÓ", 1300, 520, win(lt, 2.2, 2.5), 130, RED, -8), sfx=[(2.2, S.stamp_hit(), 0.6)])),
        ("Así que de", dict(bg=lab, jag=J("explicar_uno", "pensativo"), label="DE MOMENTO: UNA TEORÍA")),
        ("Prueba en", dict(bg=bano, jag=J("doble_pulgar", "feliz", 600), mid=lambda c, lt, jp: V.cuenco(c, 1000, 900, 1.0, 6),
                           label="PRUEBA EN CASA", lx=1300)),
    ], tm.end + 0.4)


def b02():
    tm = T("02")
    return chain(tm, [
        (0.0, dict(bg=cuarto, mid=movil_d(1000, 540, 1.3), label="TU VOZ GRABADA", ui=numero(2), trans="flash")),
        ("Te mandas", dict(bg=cuarto, jag=J("miedo", "asustado"), mid=movil_d(1350, 540, 1.1), label="¿QUIÉN ES ESTE SEÑOR?",
                           sfx=[(2.5, S.stamp_hit(), 0.4)])),
        ("Tranquilo,", dict(bg=cuarto, jag=J("calma", "sonrisa", 960), label="LE PASA A TODO EL MUNDO", lx=960)),
        ("Cuando hablas,", dict(bg=cuarto, mid=cabeza(1.0, 0.0), label="CAMINO 1: POR EL AIRE")),
        ("Y otro,", dict(bg=cuarto, mid=cabeza(0.25, 1.0), label="CAMINO 2: POR EL HUESO", lcol=WHITE, sfx=[(0.2, S.boom(0.5), 0.4)])),
        ("Y el hueso", dict(bg=lab, mid=graves, label="EL HUESO SUBE LOS GRAVES")),
        ("Por eso", dict(bg=lab, jag=J("biceps", "estrella"), mid=rayos, label="VERSIÓN ÉPICA")),
        ("La grabación", dict(bg=cuarto, mid=movil_d(1300, 540, 1.3, "SOLO AIRE"), label="LO QUE OYE TODO EL MUNDO")),
        ("Lo siento,", dict(bg=cuarto, jag=J("facepalm", "triste"), label="ESA ES TU VOZ DE VERDAD", lcol=WHITE)),
        ("Prueba:", dict(bg=cuarto, jag=J("shh", "pensativo"), label="TÁPATE LOS OÍDOS Y HABLA")),
        ("Y ahora", dict(bg=agua, mid=lambda c, lt, jp: (V.renacuajo(c, 1350, 540, 1.6, lt), text_center(c, "?", 1350, 540, 260, WHITE, "Inter Display", outline=12)),
                         label="LA Nº 8 AÚN SE DISCUTE")),
        ("Si no", dict(bg=lab, jag=J("senalar", "picaro"), mid=subs_btn, label="UNA LÍNEA, PROMETIDO", sfx=[(2.1, S.pop(), 0.8)])),
    ], tm.end + 0.4)


def b03():
    tm = T("03")
    return chain(tm, [
        (0.0, dict(bg=cocina, mid=lambda c, lt, jp: V.cebolla_cortada(c, 1000, 640, 1.8, 1.0, 1.0, lt), label="LA CEBOLLA", ui=numero(3), trans="flash")),
        ("Estás cortando", dict(bg=cocina, jag=J("llorar", "llorando"), mid=lambda c, lt, jp: V.cebolla_cortada(c, 1350, 700, 1.3, 1.0, 1.0, lt),
                                label="LLORAS… COMO EN UNA PELI")),
        ("Y no estás", dict(bg=cocina, jag=J("llorar", "llorando"), ui=lambda c, lt, jp: stamp(c, "TE ESTÁN ATACANDO", 1300, 400, win(lt, 1.2, 1.5), 90, RED, -6),
                            sfx=[(1.2, S.stamp_hit(), 0.6)])),
        ("La cebolla guarda", dict(bg=lab, mid=celula(0.0), label="DOS INGREDIENTES, CADA UNO EN SU CAJÓN", lsize=54)),
        ("Pero cuando", dict(bg=lab, mid=celula(0.0, 1.0), label="EL CUCHILLO LOS MEZCLA = GAS")),
        ("Ese gas", dict(bg=lab, mid=ojo_gas, label="ACTIVA LOS NERVIOS DEL OJO")),
        ("No es contra", dict(bg=cocina, mid=bichos, label="SU DEFENSA CONTRA LOS BICHOS")),
        ("Tú solo", dict(bg=cocina, jag=J("encogerse", "triste", 960), label="DAÑO COLATERAL", lx=960)),
        ("Trucos que", dict(bg=cocina, jag=J("senalar", "chulo"), mid=lambda c, lt, jp: V.cuchillo(c, 1500, 500, 1.6 * pop(lt), -0.3), label="TRUCO 1: CUCHILLO AFILADO")),
        ("y meter", dict(bg=cocina, jag=J("presentar", "feliz"), mid=nevera, label="TRUCO 2: A LA NEVERA")),
        ("Y si no,", dict(bg=cocina, jag=J("jarras", "chulo", 960), front=gafas_on, label="ELEGANCIA ANTE TODO", lx=960)),
    ], tm.end + 0.4)


def b04():
    tm = T("04")
    return chain(tm, [
        (0.0, dict(bg=cuarto, mid=lambda c, lt, jp: cadena(c, lt, 700, 520, 4, 1.4, 110, 200), label="EL BOSTEZO", ui=numero(4), trans="flash")),
        ("Y te aviso:", dict(bg=cuarto, jag=J("bostezar", "bostezo", 960), label="NO ES CULPA MÍA… BUENO, UN POCO", lx=960, lsize=56)),
        ("Lo curioso", dict(bg=lab, jag=J("encogerse", "pensativo", 960), label="NADIE LO SABE DEL TODO", lx=960)),
        ("Una idea", dict(bg=lab, mid=lambda c, lt, jp: V.cerebro(c, 1300, 560, 1.5 * pop(lt), 1.0, lt), label="IDEA 1: ENFRIAR EL CEREBRO")),
        ("en un experimento,", dict(bg=lab, mid=lambda c, lt, jp: (V.cerebro(c, 1300, 600, 1.3, -1.0, lt), V.bolsa_frio(c, 1300, 360, 1.2 * pop(lt))),
                                    label="BOLSA FRÍA = MENOS CONTAGIO")),
        ("Pero eso", dict(bg=cuarto, mid=lambda c, lt, jp: cadena(c, lt, 700, 520, 4, 1.6, 110, 200), label="¿Y EL CONTAGIO?", lcol=WHITE)),
        ("Para eso", dict(bg=cuarto, jag=J("enamorado", "enamorado"), mid=lambda c, lt, jp: V13.heart(c, 1350, 520, 2.6 * pop(lt) + 0.01),
                          label="IDEA 2: EMPATÍA")),
        ("Un estudio", dict(bg=lab, mid=familia)),
        ("Cuanto más", dict(bg=cuarto, jag=J("bostezar", "bostezo"), mid=lambda c, lt, jp: V.cara(c, 1350, 520, 130, abs(math.sin(lt * 1.3))),
                            label="MÁS TE IMPORTA = MÁS LO COPIAS")),
        ("Así que si", dict(bg=cuarto, jag=J("brazos_cruzados", "enfadado"), mid=lambda c, lt, jp: V.cara(c, 1350, 520, 130, abs(math.sin(lt * 1.3))),
                            label="TENÉIS QUE HABLAR")),
        ("Cuéntame", dict(bg=cuarto, jag=J("bostezar", "bostezo"), mid=comment(["¿CUÁNTAS VECES", "HAS BOSTEZADO YA?"]), ui=contador(3))),
    ], tm.end + 0.4)


def b05():
    tm = T("05")
    return chain(tm, [
        (0.0, dict(bg=luces, label="LAS LUCECITAS", ui=numero(5), trans="flash")),
        ("Te frotas", dict(bg=luces, jag=J("llorar", "dormido", 960), label="UN ESPECTÁCULO GRATIS", lx=960)),
        ("Pero ahí", dict(bg=negro, jag=J("encogerse", "sorprendido", 960), label="AHÍ NO HAY NINGUNA LUZ", lx=960)),
        ("Lo que pasa", dict(bg=lab, mid=ojo("anim"), label="APRIETAS → EMPUJAS LA RETINA")),
        ("Sus células", dict(bg=lab, mid=ojo(1.0, 1.0), label="SEÑAL DE LUZ… SIN LUZ", sfx=[(0.1, S.pop(), 0.5)])),
        ("Y tu cerebro", dict(bg=negro, mid=lambda c, lt, jp: (V.fosfenos(c, 1300, 560, 1.0, lt), V.cerebro(c, 1300, 520, 1.0 * pop(lt))),
                              label="TU CEREBRO SE LO CREE")),
        ("Esas lucecitas", dict(bg=luces, ui=lambda c, lt, jp: pop_text(c, "FOSFENOS", 960, 540, win(lt, 0.8, 1.2), 200, GOLD, 16, -3),
                                sfx=[(0.8, S.boom(0.5), 0.5)])),
        ("Ahora, dos", dict(bg=lab, jag=J("explicar_uno", "pensativo"), label="DOS AVISOS SERIOS", lcol=WHITE)),
        ("Frotarse fuerte", dict(bg=lab, mid=ojo(0.0, 0.0, True), label="FROTAR FUERTE DAÑA LA CÓRNEA", lcol=WHITE)),
        ("Y si alguna", dict(bg=consulta, jag=J("stop", "asustado"), label="DESTELLOS SIN FROTAR → OCULISTA, YA", lcol=WHITE, lsize=56,
                             sfx=[(0.3, S.stamp_hit(), 0.5)])),
    ], tm.end + 0.4)


def b06():
    tm = T("06")
    return chain(tm, [
        (0.0, dict(bg=terraza, mid=lambda c, lt, jp: enjambre(c, lt, 960, 540, 6, 300, 1.4), label="LOS MOSQUITOS", ui=numero(6), trans="flash")),
        ("Estás en", dict(bg=terraza, jag=J("rascarse", "enfadado"), front=picaduras, label="¿POR QUÉ A MÍ?")),
        ("¿Sangre dulce?", dict(bg=lab, jag=J("stop", "chulo"), label="SANGRE DULCE: SIN PRUEBAS")),
        ("Lo que sí", dict(bg=lab, jag=J("presentar", "feliz"), label="2022 · NUEVA YORK · CELL")),
        ("Pidieron", dict(bg=lab, mid=medias(3), label="MEDIAS DE NAILON CON TU OLOR")),
        ("Luego soltaron", dict(bg=lab, mid=medias(3, True), label="¿A CUÁL VAN?")),
        ("Y una persona", dict(bg=lab, mid=cien, label="¡100 VECES MÁS!", lcol=WHITE, sfx=[(0.3, S.boom(0.5), 0.5)])),
        ("Los imanes", dict(bg=lab, mid=acidos, label="MÁS ÁCIDOS GRASOS EN LA PIEL")),
        ("Y lo peor:", dict(bg=terraza, jag=J("triste", "triste"), mid=iman, label="AÑOS DESPUÉS… SEGUÍAN SIENDO IMANES", lsize=54)),
        ("Eso sí,", dict(bg=lab, jag=J("explicar_uno", "pensativo"), mid=lambda c, lt, jp: V.mosquito(c, 1400, 480, 2.0, lt),
                         label="1 TIPO DE MOSQUITO · POCOS VOLUNTARIOS", lcol=WHITE, lsize=52)),
        ("Pero si", dict(bg=terraza, jag=J("senalarse", "picaro"), mid=lambda c, lt, jp: V.media_nailon(c, 1400, 560, 1.2, 0.0, 1.0, lt),
                         label="NO ES TU SANGRE: ES TU OLOR")),
    ], tm.end + 0.4)


def b07():
    tm = T("07")
    return chain(tm, [
        (0.0, dict(bg=concierto, mid=brazo_d("anim", 960, 560, 1.4), label="LA PIEL DE GALLINA", ui=numero(7), trans="flash")),
        ("Hace frío,", dict(bg=concierto, jag=J("celebrar", "flipando"), front=brazo_d("anim", 1350, 400, 0.8), label="SE TE LEVANTAN LOS PELOS")),
        ("Eso es", dict(bg=lab, mid=peludo, label="UN BOTÓN DE CUANDO ÉRAMOS PELUDOS", lsize=56)),
        ("Cada pelo", dict(bg=lab, mid=lambda c, lt, jp: V.pelo_musculo(c, 1300, 440, 1.3, 0.5 - 0.5 * math.cos(min(lt, 4.0) * 1.6)),
                           label="UN MUSCULITO POR PELO")),
        ("Con frío,", dict(bg=lab, mid=brazo_d(1.0, 1300, 560, 1.1, True), label="FRÍO: ABRIGO DE AIRE")),
        ("Y con miedo,", dict(bg=cuarto, jag=J("miedo", "asustado"), label="MIEDO: PARECER MÁS GRANDE")),
        ("Mira a", dict(bg=cuarto, mid=lambda c, lt, jp: V.gato_erizado(c, 1300, 960, 1.3, min(1.0, lt * 2), lt), label="UNA BOLA DE PELOS CON MALA LECHE",
                        lsize=56, sfx=[(0.2, S.cat_growl(0.9), 0.5)])),
        ("Nosotros", dict(bg=lab, jag=J("encogerse", "triste"), front=brazo_d(0.0, 1350, 400, 0.7), label="SIN ABRIGO… PERO CON BOTÓN")),
        ("Así que con", dict(bg=concierto, jag=J("celebrar", "estrella"), front=brazo_d("anim", 1350, 400, 0.7), label="INTENTANDO INFLARSE. SIN ÉXITO", lsize=56)),
        ("Dime en", dict(bg=concierto, jag=J("pensando", "pensativo"), mid=comment(["¿QUÉ CANCIÓN TE PONE", "LA PIEL DE GALLINA?"]))),
    ], tm.end + 0.4)


def b08():
    tm = T("08")
    return chain(tm, [
        (0.0, dict(bg=cuarto, jag=hipo_j(), mid=hic(), label="LA MÁS RARA: EL HIPO", ui=numero(8), trans="flash")),
        ("Primero,", dict(bg=lab, mid=torso("anim", 0.0), label="EL DIAFRAGMA DA UN TIRÓN")),
        ("Tú tragas", dict(bg=lab, mid=torso(1.0, "anim"), label="Y LA TAPITA DE LA GARGANTA SE CIERRA", lsize=54)),
        ("Ese portazo", dict(bg=lab, mid=torso(1.0, 1.0, 0.8), ui=lambda c, lt, jp: pop_text(c, "¡HIC!", 960, 200, win(lt, 0.1, 0.4), 200, GOLD, 16, -4),
                             sfx=[(0.1, S.pop(220, 120, 0.3), 0.8)])),
        ("¿Y para", dict(bg=lab, jag=J("pensando", "pensativo", 960), label="AQUÍ VIENE LO RARO", lx=960)),
        ("Hay una", dict(bg=agua, mid=lambda c, lt, jp: V.renacuajo(c, 1300, 540, 2.0, lt, 0.0), label="TEORÍA: UN RESTO DE CUANDO VIVÍAMOS EN EL AGUA",
                         lsize=50)),
        ("Los renacuajos", dict(bg=agua, mid=lambda c, lt, jp: V.renacuajo(c, 1300, 540, 2.2, lt, win(lt, 0.5, 1.0)), label="TRAGAN AGUA Y CIERRAN = HIPO")),
        ("No está", dict(bg=lab, jag=J("encogerse", "pensativo"), ui=lambda c, lt, jp: stamp(c, "NO DEMOSTRADO", 1300, 450, win(lt, 0.2, 0.5), 120, RED, -6),
                         sfx=[(0.2, S.stamp_hit(), 0.6)])),
        ("Pero hay", dict(bg=lab, mid=lambda c, lt, jp: V.tripa_bebe(c, 1300, 540, 1.6, lt, 1.0), label="HIPO ANTES DE RESPIRAR AIRE")),
        ("O sea,", dict(bg=agua, jag=hipo_j(480, "picaro"), mid=lambda c, lt, jp: V.renacuajo(c, 1350, 480, 1.4, lt, 1.0), label="EL PEZ QUE LLEVAS DENTRO")),
    ], tm.end + 0.4)


def b99():
    tm = T("99_veredicto")
    t0 = tm("Tu cuerpo")
    appear = [tm(p) - t0 for p in ("arruga tus", "te esconde", "llora por", "copia los", "te pone", "atrae mosquitos", "intenta inflarse", "hace de")]
    return chain(tm, [
        (0.0, dict(bg=lab, jag=J("contar", "pensativo", 960), label="HAGAMOS CUENTAS", lx=960, trans="flash")),
        ("Tu cuerpo", dict(bg=lab, mid=lambda c, lt, jp: iconos(c, lt, appear=appear), label="LO QUE HACE TU CUERPO")),
        ("Y todo", dict(bg=lab, jag=J("jarras", "chulo", 960), ui=lambda c, lt, jp: stamp(c, "SIN PEDIRTE PERMISO", 960, 170, win(lt, 0.2, 0.5), 110, RED, -6),
                        sfx=[(0.2, S.stamp_hit(), 0.6)])),
        ("Dime en", dict(bg=lab, jag=J("pensando", "pensativo"), mid=comment(["¿CUÁL DE LAS 8 TE HA", "SORPRENDIDO MÁS?"]))),
        ("Yo voto", dict(bg=agua, jag=hipo_j(480, "asustado"), mid=lambda c, lt, jp: V.renacuajo(c, 1350, 520, 1.6, lt, 1.0), label="YO VOTO: Nº 8")),
        ("Si te ha", dict(bg=lab, jag=J("pulgar_arriba", "feliz"), mid=subs_btn, label="LIKE + SUSCRÍBETE", sfx=[(2.1, S.pop(), 0.8)])),
        ("Yo soy", dict(bg=bano, jag=J("rascarse", "aburrido", 700), front=lambda c, lt, jp: (mano_w(1350, 480, 0.8, 0, 0.1)(c, lt, jp),
                                                                                           enjambre(c, lt, 700, 520, 3, 160, 0.9)),
                        label="UN DÍA NORMAL", lx=1350)),
    ], tm.end + 0.6)


def fin():
    """Pantalla final de 12 s sin voz: huecos para 2 vídeos y el botón de suscribirse de YouTube."""
    class Fin(Scene):
        t0, t1, trans = 0.0, 12.0, "cut"

        def jager(self, lt):
            return pose("saludo" if lt % 4 < 2 else "senalar", Pose(x=960, ground=1000, scale=1.5), expr="feliz"), ()

        def bg(self, ctx, lt):
            V.laboratorio(ctx, lt)

        def mid(self, ctx, lt, jp):
            for x in (170, 1150):
                rounded(ctx, x, 300, 600, 338, 24); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill_preserve()
                ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.stroke()

        def ui(self, ctx, lt, jp):
            pop_text(ctx, "¿OTRA COSA RARA?", 960, 130, win(lt, 0.2, 0.6), 84, GOLD, 12, -2)
            text_center(ctx, "MIRA ESTE ▼", 470, 700, 44, WHITE, "Inter Display", outline=6)
            text_center(ctx, "O ESTE ▼", 1450, 700, 44, WHITE, "Inter Display", outline=6)
            if lt > 11.0:
                ctx.set_source_rgba(0, 0, 0, win(lt, 11.0, 12.0)); ctx.paint()
    return [Fin()]


BLOQUES = {
    "gancho": ("salida/voz_v16/00_gancho.mp3", "salida/v16_gancho.mp4", gancho()),
    "b01": ("salida/voz_v16/01.mp3", "salida/v16_b01.mp4", b01()),
    "b02": ("salida/voz_v16/02.mp3", "salida/v16_b02.mp4", b02()),
    "b03": ("salida/voz_v16/03.mp3", "salida/v16_b03.mp4", b03()),
    "b04": ("salida/voz_v16/04.mp3", "salida/v16_b04.mp4", b04()),
    "b05": ("salida/voz_v16/05.mp3", "salida/v16_b05.mp4", b05()),
    "b06": ("salida/voz_v16/06.mp3", "salida/v16_b06.mp4", b06()),
    "b07": ("salida/voz_v16/07.mp3", "salida/v16_b07.mp4", b07()),
    "b08": ("salida/voz_v16/08.mp3", "salida/v16_b08.mp4", b08()),
    "b99": ("salida/voz_v16/99_veredicto.mp3", "salida/v16_b99.mp4", b99()),
    "fin": ("salida/voz_v16/_silencio12.mp3", "salida/v16_fin.mp4", fin()),
}

if __name__ == "__main__":
    main(BLOQUES)
