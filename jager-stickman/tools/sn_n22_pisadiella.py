"""Short nativo 22 · Secuela de Krampus: la Pisadiella (parálisis del sueño). Anuncia el vídeo 9 (Sin dormir, 30-12, 19:00)."""
import math

from jager import Pose, draw_jager, pose
from jager import audio as S
from jager import props as P
from jager import v9 as V9
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st

MUSIC = "lofi_insomnio"
INK = (0.1, 0.09, 0.1)
HAG = (0.13, 0.11, 0.16)


def cuarto(ctx, lt, dark=0.0):
    g = __import__("cairo").LinearGradient(0, 0, 0, 1080)
    g.add_color_stop_rgb(0, 0.10, 0.12, 0.24); g.add_color_stop_rgb(1, 0.05, 0.06, 0.13)
    ctx.set_source(g); ctx.paint()
    P.window(ctx, 1180, 420, 240, 240, night=True)
    glow(ctx, 1180, 420, 300, (0.7, 0.8, 1), 0.25)
    ctx.rectangle(0, 900, 1920, 180); ctx.set_source_rgb(0.12, 0.09, 0.08); ctx.fill()
    if dark > 0:
        ctx.rectangle(0, 0, 1920, 1080); ctx.set_source_rgba(0, 0, 0, dark); ctx.fill()


def cama(ctx, x, ground, w=460):
    ctx.rectangle(x - w / 2, ground - 150, w, 110); ctx.set_source_rgb(0.45, 0.30, 0.18); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x - w / 2 - 20, ground - 260, 40, 260); ctx.set_source_rgb(0.40, 0.26, 0.15); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.stroke()
    for lx in (x - w / 2 + 20, x + w / 2 - 20):
        ctx.rectangle(lx - 12, ground - 40, 24, 40); ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.fill()
    ctx.rectangle(x - w / 2 + 10, ground - 190, w - 20, 50); ctx.set_source_rgb(0.92, 0.92, 0.96); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def manta(ctx, x, ground, w=460):
    ctx.move_to(x - w / 2 + 150, ground - 200); ctx.curve_to(x, ground - 240, x + w / 3, ground - 225, x + w / 2, ground - 195)
    ctx.line_to(x + w / 2, ground - 140); ctx.line_to(x - w / 2 + 140, ground - 140); ctx.close_path()
    ctx.set_source_rgb(0.25, 0.40, 0.70); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def tumbado(ctx, x, ground, s=0.9, expr="asustado"):
    """Jager tumbado boca arriba, cabeza a la izquierda."""
    p = pose("reposo", Pose(x=0, ground=0, scale=s), expr=expr)
    ctx.save(); ctx.translate(x, ground); ctx.rotate(-math.pi / 2)
    draw_jager(ctx, p)
    ctx.restore()


def escena_cama(ctx, lt, x=1000, ground=900, expr="asustado"):
    cama(ctx, x, ground)
    tumbado(ctx, x + 175, ground - 190, 1.15, expr)
    manta(ctx, x, ground)


def bicho(ctx, x, y, s=1.0, lt=0.0, eyes=1.0, alpha=1.0):
    """La Pisadiella: bulto oscuro encorvado, brazos largos y ojos que brillan."""
    ctx.save(); ctx.translate(x, y + 4 * math.sin(lt * 2)); ctx.scale(s, s)
    ctx.push_group()
    ctx.move_to(-110, 0); ctx.curve_to(-140, -160, -60, -280, 0, -280); ctx.curve_to(80, -280, 140, -170, 110, 0); ctx.close_path()
    ctx.set_source_rgb(*HAG); ctx.fill()
    for sgn in (-1, 1):                                       # brazos y dedos largos
        ctx.move_to(sgn * 70, -170); ctx.curve_to(sgn * 170, -120, sgn * 180, -40, sgn * 150, 20)
        ctx.set_source_rgb(*HAG); ctx.set_line_width(22); ctx.set_line_cap(1); ctx.stroke()
        for f in (-1, 0, 1):
            ctx.move_to(sgn * 150, 20); ctx.line_to(sgn * (150 + 18 * f), 60)
            ctx.set_line_width(8); ctx.stroke()
    ctx.arc(0, -250, 70, 0, 2 * math.pi); ctx.set_source_rgb(*HAG); ctx.fill()      # cabeza
    for k in range(9):                                        # pelo enmarañado
        a = math.pi + k * math.pi / 8
        ctx.move_to(math.cos(a) * 60, -250 + math.sin(a) * 60)
        ctx.line_to(math.cos(a) * 110 + 8 * math.sin(lt * 3 + k), -250 + math.sin(a) * 100 + 60)
        ctx.set_line_width(10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if eyes > 0:
        for ex in (-26, 26):
            glow(ctx, ex, -255, 50, (1, 0.25, 0.2), 0.6 * eyes * alpha)
            ctx.save(); ctx.translate(ex, -255); ctx.scale(1, eyes); ctx.arc(0, 0, 11, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(1, 0.3, 0.2, alpha); ctx.fill()
    ctx.restore()


def pesa(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, 80); ctx.line_to(-60, -60); ctx.line_to(60, -60); ctx.line_to(90, 80); ctx.close_path()
    ctx.set_source_rgb(0.25, 0.25, 0.28); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(0, -80, 30, math.pi, 2 * math.pi); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    text_center(ctx, "1000 kg", x, y + 20 * s, 34 * s, WHITE, "Inter Display", outline=5)


def onoff(ctx, x, y, label, on, u=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    ctx.rectangle(-110, -40, 220, 80); ctx.set_source_rgb(*((0.2, 0.75, 0.3) if on else (0.85, 0.2, 0.2))); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    if u > 0.5:
        text_center(ctx, label, x, y, 40, WHITE, "Inter Display", outline=5)


def personitas(ctx, x0, y, n, hi, u=1.0):
    for k in range(n):
        if k / n > u:
            break
        x = x0 + k * 58
        col = RED if k == hi else (0.85, 0.85, 0.9)
        ctx.arc(x, y - 90, 18, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()
        ctx.move_to(x, y - 70); ctx.line_to(x, y - 30); ctx.move_to(x - 18, y - 55); ctx.line_to(x + 18, y - 55)
        ctx.move_to(x, y - 30); ctx.line_to(x - 14, y); ctx.move_to(x, y - 30); ctx.line_to(x + 14, y)
        ctx.set_source_rgb(*col); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()


def jag(name, x=820, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    def hook_bg(c, lt):
        cuarto(c, lt)
        u = ease_out(win(lt, 1.0, 1.8))
        bicho(c, lerp(1300, 1170, u), 770, 0.9, lt, eyes=win(lt, 1.4, 1.8), alpha=u)
        escena_cama(c, lt, 1010, 900, "asustado")

    hook = dict(cam=(1010, 470, 1.05), bg=hook_bg)

    def encima(c, lt):
        cuarto(c, lt, 0.2)
        escena_cama(c, lt, 1010, 900, "asustado")
        u = ease_out(win(lt, 0.0, 0.7))
        bicho(c, 1080, lerp(420, 640, u), 0.7, lt, 1.0)

    def primer_plano(c, lt):
        cuarto(c, lt, 0.4)
        bicho(c, 1010, 980, 1.6 * back(win(lt, 0.0, 0.5)) + 0.01, lt, 1.0)

    def pesada(c, lt):
        cuarto(c, lt)
        escena_cama(c, lt, 1010, 900, "gritando")
        u = ease_out(win(lt, 0.2, 0.7))
        pesa(c, 1060, lerp(80, 620, u), 1.1)

    def cerebro(c, lt):
        cuarto(c, lt)
        escena_cama(c, lt, 1010, 900, "asustado")
        V9.brain(c, 900, 420, 0.9, glow_amyg=0.6 + 0.4 * math.sin(lt * 5), lt=lt)
        onoff(c, 900, 250, "ON", True, back(win(lt, 0.3, 0.7)))
        onoff(c, 1130, 560, "OFF", False, back(win(lt, 1.2, 1.6)))

    def paralisis(c, lt):
        cuarto(c, lt, 0.3)
        escena_cama(c, lt, 1010, 900, "asustado")
        P.chains(c, 760, 640, 1260, 760, lt, 12)                # cadenas: no te mueves
        P.chains(c, 760, 760, 1260, 640, lt, 12)

    def diez(c, lt):
        cuarto(c, lt, 0.5)
        personitas(c, 750, 900, 10, 6, ease_out(win(lt, 0.0, 1.2)))
        if lt > 1.4:
            bicho(c, 750 + 6 * 58, 780, 0.3, lt, 1.0)

    def dilema(c, lt):
        cuarto(c, lt)
        cama(c, 1110, 900)
        bicho(c, 1170, 730, 0.55, lt, 1.0)
        manta(c, 1110, 900)

    return [
        esc(tm, 0.0, "Sientes", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Sientes", "En Asturias", (1010, 470, 1.05), encima),
        esc(tm, "En Asturias", "Y de", (1010, 560, 1.05), primer_plano),
        esc(tm, "Y de", "¿Qué es", (1010, 470, 1.05), pesada),
        esc(tm, "¿Qué es", "Tu cerebro", (1000, 560, 1.05), cuarto, jag("pensando", 900, ex="pensativo")),
        esc(tm, "Tu cerebro", "Se llama", (1000, 470, 1.05), cerebro),
        esc(tm, "Se llama", "Y casi", (1010, 470, 1.05), paralisis),
        esc(tm, "Y casi", "¿Tú", (1010, 560, 1.05), diez),
        esc(tm, "¿Tú", "Así que", (1010, 560, 1.05), dilema, jag("senalar", 790, ex="picaro")),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Sientes"), st("NO ABRAS LOS OJOS", 540, 280, 92, WHITE, -3, RED)),
        (T("Sientes"), T("En Asturias"), st("ALGO EN TU PECHO", 540, 300, 100, YEL, 3)),
        (T("En Asturias"), T("Y de"), st("LA PISADIELLA", 540, 300, 120, WHITE, -3, DARK)),
        (T("Y de"), T("¿Qué es"), st("PESADILLA = PESADO", 540, 300, 92, YEL, 3, DARK)),
        (T("¿Qué es"), T("Tu cerebro"), st("¿QUÉ ES DE VERDAD?", 540, 300, 96, WHITE, -3)),
        (T("Tu cerebro"), T("Se llama"), st("CEREBRO DESPIERTO, CUERPO DORMIDO", 540, 300, 54, YEL, 3, DARK)),
        (T("Se llama"), T("Y casi"), st("PARÁLISIS DEL SUEÑO", 540, 300, 86, WHITE, -3, RED)),
        (T("Y casi"), T("¿Tú"), st("1 DE CADA 10", 540, 300, 130, YEL, 3)),
    ] + cierre_estreno(T, end, ["¿GRITAR O HACERTE", "EL DORMIDO?"], "¿Tú", "Lo que", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("MÁNDASELO A QUIEN DUERME FATAL", 540, 1600, 50, YEL, 2, DARK)),
        (T("Así que"), end, st("NO ABRAS LOS OJOS", 540, 280, 92, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Sientes"), S.boom(0.6), 0.6), (T("Y de"), S.stamp_hit(), 0.5), (T("Se llama"), S.whoosh(0.6, False), 0.5),
            (T("¿Tú"), S.pop(), 0.7)]
