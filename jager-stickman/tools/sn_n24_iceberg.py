"""Short nativo 24 · Secuela de Krampus: el iceberg que apagaba las estrellas. Anuncia el vídeo 11 (Titanic, 05-01, 19:00)."""
import math
import random

from jager import Pose, pose
from jager import audio as S
from jager import props as P
from jager import v11 as V
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st

MUSIC = "vals_titanic"
INK = (0.1, 0.09, 0.1)


def cielo(ctx, lt, hide=0.0, hx=1180):
    """Océano de noche; las estrellas cerca de hx se apagan según hide (una masa negra las tapa)."""
    V.oceano_noche(ctx, lt, stars=False)
    rnd = random.Random(14)
    for _ in range(170):
        x, y = rnd.uniform(0, 1920), rnd.uniform(0, 590)
        off = hide > 0 and abs(x - hx) < 260 * hide and y > 600 - 420 * hide
        if off:
            continue
        ctx.arc(x, y, rnd.uniform(1.2, 3.0), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.5 + 0.5 * abs(math.sin(lt + rnd.random() * 9))); ctx.fill()
    if hide > 0:                                               # silueta negra del iceberg
        ctx.move_to(hx - 260 * hide, 600); ctx.line_to(hx - 120 * hide, 600 - 300 * hide); ctx.line_to(hx, 600 - 420 * hide)
        ctx.line_to(hx + 150 * hide, 600 - 260 * hide); ctx.line_to(hx + 260 * hide, 600); ctx.close_path()
        ctx.set_source_rgb(0.01, 0.015, 0.04); ctx.fill()


def cofa_front(ctx, lt, jp):
    ctx.rectangle(640, 800, 640, 200); ctx.set_source_rgb(0.35, 0.26, 0.16); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(640, 800); ctx.line_to(1280, 800); ctx.set_source_rgb(0.85, 0.85, 0.80); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(960, 1000); ctx.line_to(960, 1200); ctx.set_source_rgb(0.30, 0.22, 0.14); ctx.set_line_width(40); ctx.stroke()


def prismaticos(ctx, x, y, s=1.0, tachado=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx in (-45, 45):
        ctx.rectangle(dx - 32, -50, 64, 110); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(dx, 70, 34, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.5, 0.8); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.rectangle(-15, -20, 30, 40); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill()
    if tachado:
        ctx.arc(0, 10, 140, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.set_line_width(18); ctx.stroke()
        ctx.move_to(-100, -90); ctx.line_to(100, 110); ctx.stroke()
    ctx.restore()


def llave(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.arc(-80, 0, 45, 0, 2 * math.pi); ctx.arc_negative(-80, 0, 20, 2 * math.pi, 0)
    ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-36, -10, 150, 20); ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    for tx in (80, 104):
        ctx.rectangle(tx, 10, 14, 26); ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()


def armario(ctx, x, ground, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-120, -320, 240, 320); ctx.set_source_rgb(0.50, 0.34, 0.20); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(0, -320); ctx.line_to(0, 0); ctx.stroke()
    ctx.rectangle(-30, -190, 60, 70); ctx.set_source_rgb(0.75, 0.6, 0.2); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.arc(0, -165, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def jag(name, x=820, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    def hook_bg(c, lt):
        cielo(c, lt, ease_out(win(lt, 0.8, 3.5)), 1150)

    hook = dict(cam=(1010, 560, 1.05), bg=hook_bg, jag=jag("senalar", 860, 940, 1.45, "asustado"), front=cofa_front)

    def revela(c, lt):
        cielo(c, lt, 1.0 - ease_out(win(lt, 0.2, 1.0)), 1150)
        V.iceberg(c, 1100, 640, 1.1 * ease_out(win(lt, 0.2, 1.0)) + 0.01, lt, False)

    def barco(c, lt, jp):
        u = win(lt, 0.0, 3.0)
        V.titanic(c, lerp(880, 940, u), 650, 0.38, lt, 1.0)
        V.iceberg(c, 1240, 650, 0.7, lt, False)

    def sin_prism(c, lt):
        cielo(c, lt, 0.0)

    def llave_mid(c, lt, jp):
        armario(c, 900, 900, 1.0)
        u = ease_out(win(lt, 0.3, 2.5))
        llave(c, lerp(1020, 1180, u), lerp(620, 440, u), 0.9, lt * 2)

    def distancia(c, lt, jp):
        V.titanic(c, 860, 650, 0.26, lt, 1.0)
        V.iceberg(c, 1220, 650, 0.6, lt, False)
        u = ease_out(win(lt, 0.0, 0.8))
        x0, x1 = 980, lerp(980, 1140, u)
        c.move_to(x0, 590); c.line_to(x1, 590); c.set_source_rgb(*YEL); c.set_line_width(8); c.stroke()
        if u > 0.9:
            text_center(c, "400 m", 1060, 540, 60, YEL, "Inter Display", outline=8)

    def cuenta(c, lt, jp):
        n = max(0, 37 - int(lt * 14))
        text_center(c, str(n), 1110, 520, 240, RED if n < 10 else WHITE, "Inter Display", outline=16)

    def bajo_agua(c, lt):
        V.fondo_mar(c, lt)
        c.rectangle(0, 0, 1920, 300); c.set_source_rgb(0.03, 0.05, 0.12); c.fill()
        c.move_to(0, 300); c.line_to(1920, 300); c.set_source_rgba(0.6, 0.8, 1, 0.6); c.set_line_width(4); c.stroke()
        V.iceberg(c, 1010, 300, 1.0, lt, True)

    def raja(c, lt, jp):
        u = ease_out(win(lt, 0.0, 1.5))
        V.titanic(c, lerp(820, 900, u), 650, 0.4, lt, 1.0, tilt=-0.05 * u)
        V.iceberg(c, 1220, 660, 0.75, lt, False)
        if lt > 0.8:
            P.sparks(c, 1100, 650, win(lt, 0.8, 1.8), 14, 4)

    def dilema(c, lt):
        V.cubierta_noche(c, lt, 0.0)
        V.iceberg(c, 1200, 640, 0.6, lt, False)

    return [
        esc(tm, 0.0, "Es un", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Es un", "Eso vieron", (1010, 560, 1.05), revela, jag("miedo", 860, 940, 1.45, "gritando"), front=cofa_front),
        esc(tm, "Eso vieron", "Los vigías", (1010, 560, 1.05), lambda c, lt: V.oceano_noche(c, lt), None, mid=barco),
        esc(tm, "Los vigías", "la llave", (1010, 560, 1.05), sin_prism, jag("mirar_lejos", 860, 940, 1.45, "nervioso"),
            mid=lambda c, lt, jp: prismaticos(c, 1160, 440, 0.8 * back(win(lt, 0.2, 0.6)) + 0.01), front=cofa_front),
        esc(tm, "la llave", "Lo vieron", (1010, 560, 1.05), lambda c, lt: V.camarote(c, lt), None, mid=llave_mid),
        esc(tm, "Lo vieron", "Tuvieron", (1010, 560, 1.05), lambda c, lt: V.oceano_noche(c, lt), None, mid=distancia),
        esc(tm, "Tuvieron", "Y casi", (1010, 560, 1.05), lambda c, lt: V.oceano_noche(c, lt), mid=cuenta, jag=jag("miedo", 860, 900, 1.45, "gritando")),
        esc(tm, "Y casi", "Giraron", (1010, 560, 1.05), bajo_agua, None),
        esc(tm, "Giraron", "¿Tú", (1010, 560, 1.05), lambda c, lt: V.oceano_noche(c, lt), None, mid=raja,
            sfx=[(0.8, S.boom(0.8), 0.6)]),
        esc(tm, "¿Tú", "Así que", (1010, 560, 1.05), dilema, jag("senalar", 860, ex="picaro")),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Es un"), st("NO SIGAS RECTO", 540, 280, 110, WHITE, -3, RED)),
        (T("Es un"), T("Eso vieron"), st("ES UN ICEBERG", 540, 300, 110, YEL, 3)),
        (T("Eso vieron"), T("Los vigías"), st("TITANIC · 1912", 540, 300, 110, WHITE, -3, DARK)),
        (T("Los vigías"), T("la llave"), st("SIN PRISMÁTICOS", 540, 300, 100, YEL, 3, DARK)),
        (T("la llave"), T("Lo vieron"), st("LA LLAVE SE QUEDÓ EN TIERRA", 540, 300, 70, WHITE, -3, DARK)),
        (T("Lo vieron"), T("Tuvieron"), st("A 400 METROS", 540, 300, 110, YEL, 3)),
        (T("Tuvieron"), T("Y casi"), st("37 SEGUNDOS", 540, 300, 116, WHITE, -3, RED)),
        (T("Y casi"), T("Giraron"), st("CASI TODO BAJO EL AGUA", 540, 1560, 70, YEL, 3, DARK)),
        (T("Giraron"), T("¿Tú"), st("LE RAJÓ EL COSTADO", 540, 300, 90, WHITE, -3, RED)),
    ] + cierre_estreno(T, end, ["¿GIRAR O CHOCAR", "DE FRENTE?"], "¿Tú", "Si sobrevivirías", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("MÁNDASELO A QUIEN SIEMPRE PIERDE LAS LLAVES", 540, 1600, 40, YEL, 2, DARK)),
        (T("Así que"), end, st("NO SIGAS RECTO", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Es un"), S.boom(0.6), 0.6), (T("Lo vieron"), S.pop(), 0.5), (T("Tuvieron"), S.stamp_hit(), 0.5),
            (T("¿Tú"), S.pop(), 0.7)]
