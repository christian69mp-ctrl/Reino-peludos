"""Short nativo 23 · Secuela de Krampus: el gong farmer. Anuncia el vídeo 10 (Trabajos asquerosos, 02-01, 19:00)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import v7 as V7
from jager import v10 as V
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st

MUSIC = "polka_asco"
INK = (0.1, 0.09, 0.1)
POO = (0.42, 0.28, 0.14)


def carro(ctx, x, ground, lt, s=1.0):
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ctx.rectangle(-200, -230, 400, 140); ctx.set_source_rgb(0.45, 0.30, 0.18); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k in range(3):
        ctx.rectangle(-170 + k * 120, -300, 100, 80); ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.translate(-120 + k * 120, -300); ctx.scale(1, 0.25); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*POO); ctx.fill()
    for wx in (-120, 120):
        ctx.save(); ctx.translate(wx, -60); ctx.rotate(lt * 2)
        ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.set_source_rgb(0.35, 0.22, 0.12); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        for a in range(4):
            ctx.move_to(0, 0); ctx.line_to(60 * math.cos(a * math.pi / 2), 60 * math.sin(a * math.pi / 2)); ctx.stroke()
        ctx.restore()
    ctx.move_to(200, -150); ctx.line_to(330, -120); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    V.stink(ctx, x, ground - 320 * s, lt, 4, (0.45, 0.65, 0.25), 140 * s)
    V.flies(ctx, x, ground - 330 * s, lt, 6, 90)


def gong(ctx, x, ground, lt, s=1.2, facing=1, expr="feliz", name="saludo"):
    V7.pirate(ctx, x, ground, lt, s, facing, expr, name, hat=False)


def reloj(ctx, x, y, r, u=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -r * 0.6); ctx.move_to(0, 0); ctx.line_to(r * 0.45, r * 0.2)
    ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def tablas(ctx, x, y, w, rot=0.0):
    for k in range(4):
        ctx.save(); ctx.translate(x - w / 2 + 30 + k * (w - 60) / 3, y); ctx.rotate(rot * (1 if k % 2 else -1) * (k + 1) / 2)
        ctx.rectangle(-60, -12, 120, 24); ctx.set_source_rgb(0.55, 0.38, 0.2); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()


def monedas(ctx, lt, x0, x1, n=12):
    for k in range(n):
        t = lt - k * 0.09
        if t <= 0:
            continue
        x = x0 + (x1 - x0) * ((k * 37) % n) / n
        y = min(860, 120 + 900 * t * t)
        V.coin(ctx, x, y, 34, "$")


def j(name, x=820, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def escenas(tm):
    def noche(c, lt):
        V.calle_victoriana(c, lt, night=True, fog=0.6)

    def hook_mid(c, lt, jp):
        carro(c, lerp(1450, 1150, ease_out(win(lt, 0.0, 1.6))), 900, lt, 0.75)

    hook = dict(cam=(1010, 560, 1.05), bg=noche, jag=j("stop", 800, 900, 1.35, "asco"), mid=hook_mid)

    def pozo_bg(c, lt):
        V.calle_victoriana(c, lt, night=True, fog=0.2)
        V.cesspit(c, 1080, 880, 420, 200, 0.7, lt)

    def cubos(c, lt, jp):
        n = int(6 * ease_out(win(lt, 0.0, 1.2))) + 1
        for k in range(n):
            V.bucket(c, 900 + (k % 3) * 150, 860 - (k // 3) * 140, 0.9)
        V.stink(c, 1050, 560, lt, 3)
        V.flies(c, 1050, 600, lt, 6, 110)

    def caida(c, lt, jp):
        V.gas_cloud(c, 1080, 900, lt, ease_out(win(lt, 0.0, 1.0)))
        V.flies(c, 1080, 820, lt, 5, 120)

    def richard_bg(c, lt):
        V.calle_victoriana(c, lt, night=True, fog=0.3)
        V.cesspit(c, 1010, 880, 420, 200, 0.7, lt)
        tablas(c, 1010, 870 + 60 * ease_out(win(lt, 0.4, 0.9)), 420, 0.5 * ease_out(win(lt, 0.4, 0.9)))
        text_center(c, "1326", 1010, 470, 140, YEL, "Inter Display", outline=12,
                    alpha=ease_out(win(lt, 0.0, 0.4)))

    def dinero(c, lt, jp):
        monedas(c, lt, 900, 1250)

    def dilema(c, lt, jp):
        V.bucket(c, 1130, 860, 1.0)
        V.stink(c, 1130, 760, lt, 3)
        V.coin(c, 1240, 600, 70 * back(win(lt, 0.2, 0.6)), "$")

    return [
        esc(tm, 0.0, "Era el", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Era el", "Su trabajo:", (1010, 560, 1.05), noche, None,
            mid=lambda c, lt, jp: (gong(c, 940, 900, lt, 1.5, 1, "feliz", "saludo"), V.lantern(c, 1130, 640, 1.0, lt),
                                   V.stink(c, 960, 520, lt, 3), V.flies(c, 960, 560, lt))),
        esc(tm, "Su trabajo:", "A cubos.", (1010, 650, 1.05), pozo_bg, j("facepalm", 800, 880, 1.3, "asco")),
        esc(tm, "A cubos.", "Solo le", (1010, 560, 1.05), noche, None, mid=cubos),
        esc(tm, "Solo le", "Y caerse", (1010, 560, 1.05), noche, None,
            mid=lambda c, lt, jp: (reloj(c, 1010, 420, 110, back(win(lt, 0.0, 0.4))),
                                   gong(c, lerp(1250, 900, win(lt, 0.0, 3.5)), 900, lt, 1.0, -1, "feliz", "saludo"),
                                   V.lantern(c, lerp(1170, 820, win(lt, 0.0, 3.5)), 660, 0.8, lt))),
        esc(tm, "Y caerse", "en mil", (1010, 650, 1.05), pozo_bg, j("miedo", 800, 880, 1.3, "asustado"), mid=caida),
        esc(tm, "en mil", "Eso sí,", (1010, 650, 1.05), richard_bg, None),
        esc(tm, "Eso sí,", "¿Tú", (1010, 560, 1.05), noche, None,
            mid=lambda c, lt, jp: (gong(c, 880, 900, lt, 1.5, 1, "riendo", "pulgar_arriba"), dinero(c, lt, jp))),
        esc(tm, "¿Tú", "Así que", (1010, 560, 1.05), noche, j("senalar", 790, ex="picaro"), mid=dilema),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Era el"), st("NO ABRAS LA VENTANA", 540, 280, 88, WHITE, -3, RED)),
        (T("Era el"), T("Su trabajo:"), st("EL GONG FARMER", 540, 300, 110, YEL, 3)),
        (T("Su trabajo:"), T("A cubos."), st("VACIABA POZOS NEGROS", 540, 300, 80, WHITE, -3, DARK)),
        (T("A cubos."), T("Solo le"), st("A CUBOS", 540, 300, 140, YEL, 3)),
        (T("Solo le"), T("Y caerse"), st("SOLO DE NOCHE", 540, 300, 110, WHITE, -3, DARK)),
        (T("Y caerse"), T("en mil"), st("CAERSE ERA FÁCIL", 540, 300, 96, YEL, 3, DARK)),
        (T("en mil"), T("Eso sí,"), st("SE AHOGÓ EN SU POZO", 540, 300, 86, WHITE, -3, RED)),
        (T("Eso sí,"), T("¿Tú"), st("COBRABA MUY BIEN", 540, 300, 96, YEL, 3)),
    ] + cierre_estreno(T, end, ["¿LO HARÍAS POR", "MUCHO DINERO?"], "¿Tú", "Los diez", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("MÁNDASELO A QUIEN SE QUEJA DE SU TRABAJO", 540, 1600, 42, YEL, 2, DARK)),
        (T("Así que"), end, st("NO ABRAS LA VENTANA", 540, 280, 88, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Era el"), S.pop(), 0.6), (T("A cubos."), S.stamp_hit(), 0.5), (T("en mil"), S.boom(0.5), 0.5),
            (T("Eso sí,"), S.pop(900, 1800, 0.08), 0.6), (T("¿Tú"), S.pop(), 0.7)]
