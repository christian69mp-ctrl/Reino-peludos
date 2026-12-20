"""Short nativo 21 · Secuela de Krampus: el oso de las cavernas. Anuncia el vídeo 8 (Prehistoria, 28-12, 19:00)."""
import math

from jager import Pose, pose
from jager import audio as S
from jager import props as P
from jager import v8 as V
from jager.fx import back, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, YEL
from sn_kit import DARK, WHITE, cierre_estreno, esc, st

MUSIC = "tribal_hielo"
INK = (0.1, 0.09, 0.1)
FUR = (0.42, 0.28, 0.17)
FUR_D = (0.30, 0.19, 0.11)
BONE = (0.93, 0.89, 0.78)


def oso(ctx, x, ground, s=1.0, lt=0.0, facing=1, stand=0.0, sleep=False, roar=0.0):
    """Oso de las cavernas: a cuatro patas (stand=0) o de pie (stand=1)."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s * facing, s)
    breathe = 1 + 0.03 * math.sin(lt * (1.5 if sleep else 3))
    if sleep:                                                # tumbado, enroscado
        ctx.save(); ctx.scale(1, breathe)
        ctx.move_to(-230, 0); ctx.curve_to(-250, -190, 150, -210, 220, -40); ctx.line_to(220, 0); ctx.close_path()
        ctx.restore()
        ctx.set_source_rgb(*FUR); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        hx, hy = 200, -60
        ctx.arc(hx, hy, 70, 0, 2 * math.pi); ctx.set_source_rgb(*FUR); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
        for ex in (-40, 40):
            ctx.arc(hx + ex * 0.7, hy - 62, 22, 0, 2 * math.pi); ctx.set_source_rgb(*FUR_D); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(hx + 15, hy - 10); ctx.line_to(hx + 40, hy - 10); ctx.move_to(hx - 30, hy - 10); ctx.line_to(hx - 5, hy - 10)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(hx + 60, hy + 20, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.restore()
        return
    u = stand
    # patas traseras
    for lx in (-70, 40):
        ctx.move_to(lx, -120); ctx.line_to(lx, 0); ctx.set_source_rgb(*FUR_D); ctx.set_line_width(56); ctx.set_line_cap(1); ctx.stroke()
    # cuerpo: de horizontal a vertical
    ctx.save(); ctx.translate(-10, -150); ctx.rotate(-u * 1.35)
    ctx.save(); ctx.scale(1, 0.62 * breathe); ctx.arc(60, 0, 190, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*FUR); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.62); ctx.arc(90, 20, 120, 0, 2 * math.pi); ctx.restore()     # tripa
    ctx.set_source_rgba(0.62, 0.45, 0.30, 0.5); ctx.fill()
    # patas delanteras (a 4 patas apoyan; de pie, garras arriba)
    for k, ly in enumerate((-40, 40)):
        if u < 0.5:
            ctx.move_to(170 + k * 30, 40); ctx.line_to(170 + k * 30, 150)
        else:
            ctx.move_to(200, ly * 1.6); ctx.line_to(250 + 60 * math.sin(lt * 6 + k), ly * 3.2)
        ctx.set_source_rgb(*FUR_D); ctx.set_line_width(46); ctx.set_line_cap(1); ctx.stroke()
        if u >= 0.5:
            for c in range(3):
                px, py = 250 + 60 * math.sin(lt * 6 + k) + 28, ly * 3.2 + (c - 1) * 14
                ctx.move_to(px, py); ctx.line_to(px + 26, py + 6); ctx.set_source_rgb(*BONE); ctx.set_line_width(6); ctx.stroke()
    # cabeza
    hx, hy = 250, -60
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(u * 1.35)
    for ex in (-48, 48):
        ctx.arc(ex * 0.7, -70, 26, 0, 2 * math.pi); ctx.set_source_rgb(*FUR_D); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(0, 0, 85, 0, 2 * math.pi); ctx.set_source_rgb(*FUR); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.translate(55, 22); ctx.scale(1, 0.75); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore()     # hocico
    ctx.set_source_rgb(0.62, 0.45, 0.30); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(92, 10, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for ex in (-20, 25):
        ctx.arc(ex, -25, 11, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(ex + 3, -25, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(ex - 14, -44); ctx.line_to(ex + 14, -36); ctx.set_line_width(5); ctx.stroke()
    if roar > 0:
        ctx.save(); ctx.translate(60, 50); ctx.scale(1, roar)
        ctx.arc(0, 0, 34, 0, math.pi); ctx.restore()
        ctx.set_source_rgb(0.55, 0.08, 0.08); ctx.fill()
        for tx in (40, 80):
            ctx.move_to(tx - 6, 48); ctx.line_to(tx, 48 + 22 * roar); ctx.line_to(tx + 6, 48); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    ctx.restore()
    ctx.restore()


def entrada_cueva(ctx, x, ground, lt, eyes=0.0, warm=1.0):
    ctx.move_to(x - 420, ground); ctx.curve_to(x - 380, ground - 520, x + 380, ground - 560, x + 440, ground)
    ctx.close_path(); ctx.set_source_rgb(0.48, 0.44, 0.42); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(x - 200, ground); ctx.curve_to(x - 190, ground - 330, x + 190, ground - 330, x + 200, ground); ctx.close_path()
    ctx.set_source_rgb(0.12, 0.08, 0.05); ctx.fill()
    glow(ctx, x, ground - 80, 260, (1, 0.6, 0.25), 0.35 * warm * (1 + 0.1 * math.sin(lt * 9)))
    ctx.move_to(x - 380, ground - 300); ctx.curve_to(x - 200, ground - 470, x + 200, ground - 490, x + 400, ground - 300)
    ctx.set_source_rgb(0.97, 0.98, 1); ctx.set_line_width(26); ctx.stroke()            # nieve encima
    if eyes > 0:
        for ex in (-40, 40):
            glow(ctx, x + ex, ground - 250, 40, (1, 0.8, 0.2), 0.7 * eyes)
            ctx.save(); ctx.translate(x + ex, ground - 250); ctx.scale(1, eyes); ctx.arc(0, 0, 13, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(1, 0.85, 0.2); ctx.fill()


def ventisca(ctx, lt, n=90, alpha=0.9):
    for k in range(n):
        x0 = (k * 211) % 1920
        y = (k * 137 + lt * (260 + (k % 5) * 40)) % 1080
        x = (x0 - lt * 300 - y * 0.5) % 1920
        ctx.arc(x, y, 3 + k % 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()


def zzz(ctx, x, y, lt):
    for k in range(3):
        u = (lt * 0.6 + k / 3) % 1
        text_center(ctx, "Z", x + 40 * u + k * 10, y - 160 * u, 40 + 30 * u, WHITE, "Inter Display", alpha=1 - u, outline=6)


def craneo_oso(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-90, -10); ctx.curve_to(-90, -80, 40, -90, 90, -30); ctx.line_to(120, 0); ctx.line_to(90, 20)
    ctx.curve_to(40, 40, -60, 50, -90, -10); ctx.close_path()
    ctx.set_source_rgb(*BONE); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(10, -30, 20, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for tx in (70, 95):
        ctx.move_to(tx - 6, 15); ctx.line_to(tx, 40); ctx.line_to(tx + 6, 15); ctx.set_source_rgb(*BONE); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def dragon(ctx, x, y, s=1.0, lt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sgn in (-1, 1):                                       # alas
        f = 0.2 * math.sin(lt * 6)
        ctx.move_to(0, -20); ctx.line_to(sgn * 170, -150 - 40 * f); ctx.line_to(sgn * 120, -60); ctx.line_to(sgn * 170, -40 + 30 * f)
        ctx.close_path(); ctx.set_source_rgb(0.18, 0.55, 0.30); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.7); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.22, 0.65, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.move_to(40, -30); ctx.line_to(130, -80); ctx.line_to(150, -50); ctx.line_to(60, 0); ctx.close_path()
    ctx.set_source_rgb(0.22, 0.65, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.arc(120, -68, 6, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.2); ctx.fill()
    P.fire(ctx, 190, -40, 70, 60, lt, 1.0)
    ctx.restore()


def termometro(ctx, x, y, u=1.0):
    ctx.rectangle(x - 26, y - 300, 52, 300); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x, y + 20, 46, 0, 2 * math.pi); ctx.set_source_rgb(0.2, 0.5, 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    h = lerp(220, 30, u)
    ctx.rectangle(x - 14, y - h, 28, h + 10); ctx.set_source_rgb(0.2, 0.5, 0.95); ctx.fill()


def cav(name, x=840, g=900, s=1.45, ex="hablando"):
    return lambda lt: pose(name, Pose(x=x, ground=g, scale=s), expr=ex)


def capa(ctx, lt, jp):
    V.fur_cape(ctx, jp)


def escenas(tm):
    def hook_bg(c, lt):
        V.tundra(c, lt, 1.0)
        entrada_cueva(c, 1110, 900, lt, eyes=ease_out(win(lt, 1.8, 2.2)))
        ventisca(c, lt)

    hook = dict(cam=(1010, 560, 1.05), bg=hook_bg, jag=cav("miedo", 790, 900, 1.35, "asustado"), front=capa)

    def dormido(c, lt, jp):
        oso(c, 1130, 900, 0.9, lt, -1, sleep=True)
        zzz(c, 1020, 700, lt)

    def de_pie(c, lt, jp):
        u = ease_out(win(lt, 0.1, 0.8))
        oso(c, 1130, 900, 1.05, lt, -1, stand=u, roar=win(lt, 0.8, 1.2))
        if u > 0.9:
            c.move_to(1290, 900); c.line_to(1290, 300); c.set_source_rgb(*YEL); c.set_line_width(8); c.stroke()
            for yy in (900, 300):
                c.move_to(1265, yy); c.line_to(1315, yy); c.stroke()

    def invierno(c, lt, jp):
        oso(c, 1000, 900, 0.95, lt, 1, sleep=True)
        zzz(c, 1200, 700, lt)

    def huesos_bg(c, lt):
        V.cueva_interior(c, lt, 0.8, 1000, 600)

    def huesos(c, lt, jp):
        n = int(26 * ease_out(win(lt, 0.0, 2.5)))
        for k in range(n):
            x = 740 + (k * 83) % 520
            y = 860 + (k * 37) % 120
            if k % 4 == 0:
                craneo_oso(c, x, y - 20, 0.5, 0.3 * math.sin(k))
            else:
                P.bone(c, x, y, k * 0.7, 0.8)

    def dragon_mid(c, lt, jp):
        craneo_oso(c, 1110, 840, 0.9 * back(win(lt, 0.0, 0.4)), -0.15)
        u = back(win(lt, 1.0, 1.5))
        if u > 0:
            c.save(); c.translate(1050, 380); c.scale(u, u)
            c.arc(0, 0, 150, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            c.restore()
            for k, r in enumerate((22, 14)):
                c.arc(960 - k * 30, 560 + k * 40, r * u, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
            dragon(c, 1030, 410, 0.55 * u, lt)

    def cueva_dragon_bg(c, lt):
        V.tundra(c, lt, 0.4)
        entrada_cueva(c, 1060, 900, lt, warm=0.5)

    def cartel(c, lt, jp):
        u = back(win(lt, 0.0, 0.5))
        c.save(); c.translate(1060, 520); c.scale(u, u); c.rotate(-0.04)
        c.rectangle(-210, -50, 420, 100); c.set_source_rgb(0.55, 0.38, 0.2); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.restore()
        if u > 0.5:
            text_center(c, "DRACHENHÖHLE", 1060, 520, 46, WHITE, "Inter Display", outline=6)

    def frio_bg(c, lt):
        V.tundra(c, lt, 1.0)
        ventisca(c, lt, 140)

    def frio_mid(c, lt, jp):
        termometro(c, 1170, 800, ease_out(win(lt, 0.0, 1.4)))

    def dilema_bg(c, lt):
        V.tundra(c, lt, 0.8)
        entrada_cueva(c, 1110, 900, lt, eyes=1.0)
        ventisca(c, lt, 60, 0.7)

    return [
        esc(tm, 0.0, "Seguramente", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "Seguramente", "De pie", (1010, 560, 1.05), lambda c, lt: V.cueva_interior(c, lt, 0.6, 900, 600),
            cav("shh", 800, 900, 1.35, "nervioso"), mid=dormido, front=capa),
        esc(tm, "De pie", "Y allí", (1010, 520, 1.05), lambda c, lt: V.cueva_interior(c, lt, 0.8, 900, 600),
            cav("miedo", 790, 900, 1.1, "gritando"), mid=de_pie, front=capa),
        esc(tm, "Y allí", "En una", (1000, 560, 1.05), lambda c, lt: V.cueva_interior(c, lt, 0.5, 1000, 600), None, mid=invierno),
        esc(tm, "En una", "Tantos,", (1000, 560, 1.05), huesos_bg, None, mid=huesos),
        esc(tm, "Tantos,", "Por eso", (1000, 560, 1.05), lambda c, lt: V.cueva_interior(c, lt, 0.8, 1000, 600),
            cav("pensando", 800, 900, 1.3, "pensativo"), mid=dragon_mid, front=capa),
        esc(tm, "Por eso", "Y fuera,", (1000, 560, 1.05), cueva_dragon_bg, None, mid=cartel),
        esc(tm, "Y fuera,", "¿Tú", (1000, 560, 1.05), frio_bg, cav("encogerse", 900, 900, 1.35, "triste"), mid=frio_mid, front=capa),
        esc(tm, "¿Tú", "Así que", (1010, 560, 1.05), dilema_bg, cav("encogerse", 830, 900, 1.35, "nervioso"), front=capa),
        esc(tm, "Así que", tm.end + 1, **hook),
    ]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Seguramente"), st("NO ENTRES", 540, 280, 130, WHITE, -3, RED)),
        (T("Seguramente"), T("De pie"), st("OSO DE LAS CAVERNAS", 540, 300, 84, YEL, 3)),
        (T("De pie"), T("Y allí"), st("3 METROS · 500 KG", 540, 300, 92, WHITE, -3, DARK)),
        (T("Y allí"), T("En una"), st("TODO EL INVIERNO", 540, 300, 96, YEL, 3)),
        (T("En una"), T("Tantos,"), st("MILES DE OSOS", 540, 300, 110, WHITE, -3, DARK)),
        (T("Tantos,"), T("Por eso"), st("¿CALAVERAS DE DRAGÓN?", 540, 300, 78, YEL, 3, DARK)),
        (T("Por eso"), T("Y fuera,"), st("LA CUEVA DEL DRAGÓN", 540, 300, 84, WHITE, -3, RED)),
        (T("Y fuera,"), T("¿Tú"), st("-30 °C", 540, 300, 150, WHITE, 3, DARK)),
    ] + cierre_estreno(T, end, ["¿CUEVA", "O FUERA?"], "¿Tú", "Si aguantarías", "Así que", "VÍDEO COMPLETO: HOY 19:00") + [
        (T("Comenta."), T("Así que"), st("MÁNDASELO A QUIEN SIEMPRE TIENE FRÍO", 540, 1600, 46, YEL, 2, DARK)),
        (T("Así que"), end, st("NO ENTRES", 540, 280, 130, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("De pie"), S.boom(0.6), 0.6), (T("En una"), S.pop(), 0.5), (T("Y fuera,"), S.whoosh(0.8, False), 0.5),
            (T("¿Tú"), S.pop(), 0.7)]
