"""Short nativo 20 · Secuela de Krampus: el Kraken. Anuncia el vídeo 7 (Piratas, 26-12, 19:00)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import v7 as V7
from jager import v11 as V11
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st
from sn_n02_krampus import krampus

MUSIC = "vals_oscuro"
INK = (0.1, 0.09, 0.1)
SQ = (0.78, 0.30, 0.24)        # piel del calamar
SQ_D = (0.55, 0.18, 0.15)
ALGA = (0.22, 0.36, 0.22)


def tentacle(ctx, x, y, length, ang, lt, w=34, ph=0.0, col=SQ):
    """Tentáculo ondulante que sale de (x, y) en dirección ang."""
    pts = []
    n = 14
    for k in range(n + 1):
        u = k / n
        a = ang + 0.5 * math.sin(lt * 2.2 + ph + u * 4) * u
        if k == 0:
            px, py = x, y
        else:
            px, py = pts[-1][0] + math.cos(a) * length / n, pts[-1][1] + math.sin(a) * length / n
        pts.append((px, py))
    for k in range(n):
        ww = w * (1 - k / n) + 4
        ctx.move_to(*pts[k]); ctx.line_to(*pts[k + 1])
        ctx.set_source_rgb(*INK); ctx.set_line_width(ww + 8); ctx.set_line_cap(1); ctx.stroke()
    for k in range(n):
        ww = w * (1 - k / n) + 4
        ctx.move_to(*pts[k]); ctx.line_to(*pts[k + 1])
        ctx.set_source_rgb(*col); ctx.set_line_width(ww); ctx.set_line_cap(1); ctx.stroke()
    for k in range(2, n, 2):                                 # ventosas
        ctx.arc(pts[k][0], pts[k][1], max(3, w * (1 - k / n) * 0.22), 0, 2 * math.pi)
        ctx.set_source_rgb(0.98, 0.85, 0.80); ctx.fill()


def eye(ctx, x, y, r, open_=1.0, look=(0.0, 0.0)):
    if open_ <= 0.02:
        ctx.move_to(x - r, y); ctx.line_to(x + r, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, open_)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.92, 0.55); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(look[0] * r * 0.3, look[1] * r * 0.3, r * 0.55, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(look[0] * r * 0.3 - r * 0.2, look[1] * r * 0.3 - r * 0.2, r * 0.14, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def squid(ctx, x, y, s=1.0, lt=0.0, ang=0.0, eyes=1.0):
    """Calamar gigante de perfil (cabeza hacia la izquierda en ang=0)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for k in range(8):                                       # brazos
        tentacle(ctx, -150, -30 + k * 9, 260, math.pi + (k - 3.5) * 0.09, lt, 26, k * 0.7)
    for k in (0, 1):                                         # los dos tentáculos largos
        tentacle(ctx, -150, -10 + 20 * k, 560, math.pi + (k - 0.5) * 0.25, lt, 18, 2 + k)
    ctx.move_to(-170, -80); ctx.curve_to(0, -130, 300, -90, 420, 0); ctx.curve_to(300, 90, 0, 130, -170, 80)
    ctx.close_path(); ctx.set_source_rgb(*SQ); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(330, -40); ctx.line_to(470, -110); ctx.line_to(420, 0); ctx.line_to(470, 110); ctx.line_to(330, 40)   # aletas
    ctx.close_path(); ctx.set_source_rgb(*SQ_D); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k in range(9):
        ctx.arc(-40 + k * 40, -30 + (k % 3) * 25, 7, 0, 2 * math.pi); ctx.set_source_rgba(0.4, 0.08, 0.08, 0.5); ctx.fill()
    eye(ctx, -110, -20, 46, eyes, (-1, 0))
    ctx.restore()


def isla_kraken(ctx, x, y, w=900, lt=0.0, eyes=0.0, palm=True):
    """Lomo del Kraken que parece una isla: algas, rocas y… ojos."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(lt * 1.3))
    ctx.move_to(-w / 2, 0); ctx.curve_to(-w / 3, -230, w / 3, -230, w / 2, 0); ctx.close_path()
    ctx.set_source_rgb(0.42, 0.38, 0.28); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k in range(9):                                       # algas
        ax = -w / 2.6 + k * w / 11
        ctx.move_to(ax, -150 + abs(ax) * 0.25)
        ctx.curve_to(ax + 10, -110 + abs(ax) * 0.25, ax - 12, -80 + abs(ax) * 0.25, ax + 6, -40)
        ctx.set_source_rgb(*ALGA); ctx.set_line_width(14); ctx.stroke()
    for k in range(5):
        ctx.arc(-w / 3 + k * w / 6, -60 - 30 * (k % 2), 18, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    if palm:
        ctx.move_to(60, -165); ctx.curve_to(70, -260, 50, -320, 80, -380); ctx.set_source_rgb(0.5, 0.35, 0.2); ctx.set_line_width(14); ctx.stroke()
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.6
            ctx.move_to(80, -380); ctx.curve_to(80 + math.cos(ang) * 70, -400, 80 + math.cos(ang) * 120, -370, 80 + math.cos(ang) * 140, -345)
            ctx.set_source_rgb(0.2, 0.55, 0.3); ctx.set_line_width(12); ctx.stroke()
    if eyes > 0:
        glow(ctx, -170, -95, 120, (1, 0.9, 0.3), 0.35 * eyes)
        glow(ctx, -40, -110, 120, (1, 0.9, 0.3), 0.35 * eyes)
        eye(ctx, -170, -95, 44, eyes, (-1, 0.3))
        eye(ctx, -40, -110, 44, eyes, (-1, 0.3))
    ctx.restore()


def mar_noche(ctx, lt, storm=0.5):
    V7.caribe(ctx, lt, night=True, storm=storm)


def olas_delante(ctx, lt, y=900):
    for k in range(3):
        yy = y + k * 60
        ctx.move_to(0, yy)
        for xx in range(0, 1921, 40):
            ctx.line_to(xx, yy + 16 * math.sin(xx / 110 + lt * (1.8 + k * 0.3) + k * 2))
        ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path()
        ctx.set_source_rgb(*((0.06, 0.13, 0.27), (0.05, 0.10, 0.22), (0.04, 0.08, 0.18))[k]); ctx.fill()


def bote(ctx, x, y, lt, s=1.0):
    """Bote de remos donde va Jager."""
    ctx.save(); ctx.translate(x, y + 8 * math.sin(lt * 1.6)); ctx.rotate(0.03 * math.sin(lt * 1.3)); ctx.scale(s, s)
    ctx.move_to(-260, -40); ctx.line_to(260, -40); ctx.line_to(200, 50); ctx.line_to(-200, 50); ctx.close_path()
    ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-250, -40, 500, 16); ctx.set_source_rgb(0.62, 0.42, 0.22); ctx.fill()
    ctx.restore()


def remolino(ctx, cx, cy, lt, u=1.0):
    for k in range(9):
        r = 60 + k * 55
        a0 = lt * (3.5 - k * 0.25) + k
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.32)
        ctx.arc(0, 0, r, a0, a0 + 4.2)
        ctx.restore()
        ctx.set_source_rgba(0.75, 0.88, 1, 0.55 * u * (1 - k / 10)); ctx.set_line_width(10 - k * 0.6); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.32); ctx.arc(0, 0, 50 * u, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.01, 0.02, 0.05); ctx.fill()


def camara_foto(ctx, x, y, s=1.0, flash=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-110, -70, 220, 140); ctx.set_source_rgb(0.85, 0.82, 0.2); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(0, 0, 52, 0, 2 * math.pi); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.5, 0.8); ctx.fill()
    ctx.rectangle(50, -100, 50, 30); ctx.set_source_rgb(0.9, 0.9, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()
    if flash > 0:
        glow(ctx, x + 75 * s, y - 85 * s, 700, (1, 1, 1), 0.9 * flash)


def balon(ctx, x, y, r):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for k in range(6):
        a = k * 2 * math.pi / 5
        px, py = (x, y) if k == 5 else (x + math.cos(a - 1.57) * r * 0.72, y + math.sin(a - 1.57) * r * 0.72)
        rr = r * (0.28 if k == 5 else 0.2)
        ctx.new_path()
        for j in range(5):
            b = j * 2 * math.pi / 5 - 1.57
            ctx.line_to(px + math.cos(b) * rr, py + math.sin(b) * rr)
        ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()


def jag(name, x=820, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    def hook_bg(c, lt):
        mar_noche(c, lt, 0.5)
        isla_kraken(c, 1240, 860, 760, lt, eyes=ease_out(win(lt, 1.6, 2.0)))
        olas_delante(c, lt, 880)

    def hook_front(c, lt, jp):
        bote(c, 800, 905, lt, 1.0)

    hook = dict(cam=(1010, 560, 1.05), bg=hook_bg, jag=jag("miedo", 800, 870, 1.35, "asustado"), front=hook_front)

    def surge(c, lt):                                         # «Puede ser el Kraken.»
        mar_noche(c, lt, 0.8)
        u = ease_out(win(lt, 0.0, 0.8))
        for k, (tx, ph) in enumerate(((760, 0), (900, 1.3), (1180, 2.1), (1270, 0.6))):
            tentacle(c, tx, 980, 420 * u + 40, -math.pi / 2 + (0.3 if k % 2 else -0.3), lt, 46, ph)
        isla_kraken(c, 1240, 860, 760, lt, eyes=1.0)
        olas_delante(c, lt, 880)

    def isla_marineros(c, lt):
        V7.caribe(c, lt, storm=0.2)
        isla_kraken(c, 980, 900, 1300, lt, eyes=ease_out(win(lt, 3.2, 3.8)), palm=True)

    def isla_mid(c, lt, jp):
        bob = 6 * math.sin(lt * 1.3)
        V7.pirate(c, 800, 760 + bob, lt, 1.1, 1, "feliz", "saludo")
        V7.pirate(c, 1120, 760 + bob, lt + 0.4, 1.1, -1, "riendo", "pulgar_arriba", patch=True)
        V7.barrel(c, 960, 770 + bob, 0.6)

    def hundimiento(c, lt):
        mar_noche(c, lt, 0.9)
        remolino(c, 960, 860, lt, 1.0)

    def hund_mid(c, lt, jp):
        u = ease_out(win(lt, 0.3, 3.0))
        c.save(); c.translate(960 + 260 * math.cos(lt * 2.4) * (1 - u), 860 + 70 * math.sin(lt * 2.4) * (1 - u) + 160 * u)
        c.rotate(0.6 * u * math.sin(lt * 3))
        V7.ship_side(c, 0, 0, 0.55 * (1 - 0.6 * u), lt)
        c.restore()
        for k in range(2):
            tentacle(c, 780 + 360 * k, 1000, 360, -math.pi / 2 + (0.5 if k else -0.5), lt, 40, k)

    def fondo(c, lt):
        V11.fondo_mar(c, lt)

    def foto_mid(c, lt, jp):
        squid(c, 1080, 600, 0.62, lt, -math.pi / 2, 1.0)
        fl = max(0.0, 1 - abs(lt - 1.6) * 4) + max(0.0, 1 - abs(lt - 3.0) * 4)
        camara_foto(c, 830, 820, 0.7, fl)
        if lt > 1.6:
            c.rectangle(0, 0, 1920, 1080); c.set_source_rgba(1, 1, 1, 0.35 * max(0.0, 1 - (lt - 1.6) * 3)); c.fill()

    def gigante_mid(c, lt, jp):
        squid(c, 960, lerp(1400, 640, ease_out(win(lt, 0.0, 1.4))), 0.7, lt, -math.pi / 2 + 0.05 * math.sin(lt * 2))

    def metros_mid(c, lt, jp):
        squid(c, 1110, 600, 0.6, lt, -math.pi / 2)
        u = ease_out(win(lt, 0.0, 0.9))
        y0, y1 = 1020, lerp(1020, 300, u)
        c.move_to(960, y0); c.line_to(960, y1); c.set_source_rgb(*YEL); c.set_line_width(10); c.stroke()
        for yy in (y0, y1):
            c.move_to(930, yy); c.line_to(990, yy); c.stroke()
        if u > 0.9:
            text_center(c, "13 m", 840, 560, 76, YEL, "Inter Display", outline=10)

    def ojo_bg(c, lt):
        V11.fondo_mar(c, lt)
        glow(c, 990, 500, 420, (1, 0.9, 0.4), 0.3)
        eye(c, 990, 500, 200, ease_out(win(lt, 0.0, 0.5)) if lt < 2.0 else 1.0, (math.sin(lt * 1.5) * 0.6, 0))

    def ojo_mid(c, lt, jp):
        balon(c, 860, 840 - 20 * abs(math.sin(lt * 4)), 110 * back(win(lt, 0.6, 1.0)))

    return [
        esc(tm, 0.0, "Puede ser", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Puede ser", "Los marineros", (1010, 560, 1.05), surge, jag("miedo", 760, 870, 1.35, "gritando"),
            front=lambda c, lt, jp: bote(c, 760, 905, lt, 1.0)),
        esc(tm, "Los marineros", "Y cuando", (960, 560, 1.05), isla_marineros, None, mid=isla_mid),
        esc(tm, "Y cuando", "¿Leyenda?", (960, 600, 1.05), hundimiento, None, mid=hund_mid),
        esc(tm, "¿Leyenda?", "En dos", (1000, 560, 1.05), lambda c, lt: V7.cubierta(c, lt, night=True), jag("pensando", 900, ex="pensativo")),
        esc(tm, "En dos", "el calamar", (960, 560, 1.05), fondo, None, mid=foto_mid),
        esc(tm, "el calamar", "Trece", (960, 560, 1.05), fondo, None, mid=gigante_mid),
        esc(tm, "Trece", "Y unos", (1000, 560, 1.05), fondo, jag("flipando", 830, 900, 0.75, "flipando"), mid=metros_mid),
        esc(tm, "Y unos", "¿Tú", (960, 560, 1.05), ojo_bg, None, mid=ojo_mid),
        esc(tm, "¿Tú", "Así que", (1000, 560, 1.05), lambda c, lt: V7.cubierta(c, lt, night=True), jag("senalar", 790, ex="picaro"),
            mid=lambda c, lt, jp: (krampus(c, pose("jarras", Pose(x=1030, ground=900, scale=1.05, facing=-1, expr="enfadado")), lt, 0.3),
                                   tentacle(c, 1210, 1000, 520, -math.pi / 2 + 0.15, lt, 44, 0),
                                   tentacle(c, 1280, 1000, 460, -math.pi / 2 - 0.2, lt, 40, 1.5))),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Puede ser"), st("NO BAJES DEL BARCO", 540, 280, 92, WHITE, -3, RED)),
        (T("Puede ser"), T("Los marineros"), st("EL KRAKEN", 540, 300, 140, YEL, 3)),
        (T("Los marineros"), T("Y cuando"), st("LO CONFUNDÍAN CON UNA ISLA", 540, 300, 64, WHITE, -3, DARK)),
        (T("Y cuando"), T("¿Leyenda?"), st("SE TRAGABA EL BARCO", 540, 300, 84, RED, 3, DARK)),
        (T("¿Leyenda?"), T("En dos"), st("¿LEYENDA?", 540, 300, 120, WHITE, -3)),
        (T("En dos"), T("el calamar"), st("2004: FOTO DE UNO VIVO", 540, 300, 76, YEL, 3, DARK)),
        (T("el calamar"), T("Trece"), st("CALAMAR GIGANTE", 540, 300, 100, WHITE, -3, DARK)),
        (T("Trece"), T("Y unos"), st("13 METROS", 540, 300, 130, YEL, 3)),
        (T("Y unos"), T("¿Tú"), st("OJOS COMO UN BALÓN", 540, 300, 90, WHITE, -3, DARK)),
    ] + cierre_estreno(T, end, ["¿KRAMPUS O", "EL KRAKEN?"], "¿Tú", "Por qué", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("MÁNDASELO A QUIEN NO TEME AL MAR", 540, 1600, 50, YEL, 2, DARK)),
        (T("Así que"), end, st("NO BAJES DEL BARCO", 540, 280, 92, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Puede ser"), S.boom(0.6), 0.6), (T("Y cuando"), S.whoosh(0.8, False), 0.5),
            (T("fotografiaron"), S.pop(900, 2000, 0.05), 0.7), (T("¿Tú"), S.pop(), 0.7)]
